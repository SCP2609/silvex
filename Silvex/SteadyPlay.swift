// SPDX-License-Identifier: GPL-3.0-or-later
import Foundation

/// How far Silvex goes to keep a warm Mac at one speed while the game runs.
enum Steadiness: String, Codable, CaseIterable, Hashable {
    case off, balanced, coolest
    var name: String { switch self { case .off: "Off"; case .balanced: "Balanced"; case .coolest: "Coolest" } }
    var detail: String {
        switch self {
        case .off: "Nothing changes while you play"
        case .balanced: "Spares a Mac without a fan from the first minute, so it slows down less. Lighter when memory runs out"
        case .coolest: "The same with fewer made frames. A little quicker to respond, less smooth"
        }
    }
}

/// Decides, from one reading a second, how much of the world to give up. The engine reads the answer from a small
/// file (SILVEX_LIVE) once a second, so nothing needs a restart. It only ever goes below the player's own settings,
/// and level 0 is exactly those. What it cannot change during play: render size, output size and picture fixes.
struct SteadyPlay: Equatable {
    struct World: Equatable { var view, traffic, crowds: Int }
    struct Reading {
        var real: Double
        var heat: ProcessInfo.ThermalState
        /// The percentage of memory macOS still counts as free, and whether it asks apps to give some back.
        var free: Int?
        var pressed = false
    }
    let mode: Steadiness
    let own: World
    /// The frame limit the game started with, and whether 4x fills the screen.
    let limit: Int?
    let fills: Bool
    private(set) var level = 0
    private(set) var memoryLow = false
    private(set) var heat = ProcessInfo.ThermalState.nominal
    private var recent = [Double]()
    private var sinceChange = 0, calm = 0, patience = 120

    init(mode: Steadiness, own: World, limit: Int?, fills: Bool, fanless: Bool) {
        self.mode = mode; self.own = own; self.limit = limit; self.fills = fills
        least = mode != .off && fanless ? 1 : 0
        level = least
    }

    static let highest = 2
    /// Without a fan the heat of the first minute is what all later ones pay for, so level 1 is the start there.
    /// Measured on a MacBook Air M5 from a cool start, 4 minutes each: a limit of 15 gave 15 rendered frames a second,
    /// then 7 to 8 from the second minute on; level 1's world and limit gave 12, then 9 to 10. A limit of 10 was no better.
    private let least: Int
    /// Level 0 is the player's own. Each next one is lighter, and none is ever heavier than theirs.
    var world: World {
        let step = [own,World(view:35,traffic:15,crowds:15),World(view:25,traffic:5,crowds:5)][level]
        return World(view:min(own.view,step.view),traffic:min(own.traffic,step.traffic),crowds:min(own.crowds,step.crowds))
    }
    /// Only where 4x fills the screen: five pictures for each of 12 frames are 60 a second. At 2x it would show 24.
    var rate: Int? { level > 0 && fills ? min(limit ?? 12,12) : nil }
    /// The most pictures for one real frame, the real one among them. None: as many as the screen has room for.
    var made: Int? {
        // Balanced never touches them. A test that cut them to four on a warm Mac took the screen from 58 to 35 pictures
        // a second for one more rendered frame, and the player saw it at once as lag.
        guard mode == .coolest, level > 0, fills else { return nil }
        return [0,4,3][level]
    }

    /// Returns true when the file has to be written again.
    mutating func read(_ now: Reading) -> Bool {
        guard mode != .off else { return false }
        let before = file
        heat = now.heat
        // Two edges, so that memory near one of them does not switch this on and off. 13 % is usual in the game.
        if now.pressed || (now.free.map { $0 < 7 } ?? false) { memoryLow = true }
        else if now.free.map({ $0 > 10 }) ?? true { memoryLow = false }
        sinceChange += 1
        if now.real > 0 { recent.append(now.real); if recent.count > 15 { recent.removeFirst() } }
        guard recent.count == 15 else { return file != before }
        let mean = recent.reduce(0,+) / 15, goal = Double(rate ?? limit ?? 30)
        let hot = now.heat != .nominal
        // Much too slow while hot, or short of memory: one step lighter, then time to see what it did.
        if level < Self.highest, sinceChange >= 25, memoryLow || (hot && mean < goal * 0.6) {
            level += 1; sinceChange = 0; calm = 0; recent = []
            patience = min(960,patience * 2)
        } else if level > least, !memoryLow, mean > goal * (hot ? 0.75 : 0.6), !(hot && level == 1) {
            // Good minutes give one step back, never one good moment, and more of them each time it had to step in.
            // The player's own settings only come back on a cool Mac: they are what made it slow.
            calm += 1
            if calm >= patience { level -= 1; sinceChange = 0; calm = 0; recent = [] }
        } else { calm = 0 }
        return file != before
    }

    /// The few words the counter in the game has room for.
    var note: String {
        guard mode != .off else { return "" }
        let state = memoryLow ? "Memory low" : heat == .nominal ? "Cool" : heat == .fair ? "Warm" : "Hot"
        return state + (level > 0 ? "  Saver \(level)" : "")
    }
    /// What the engine reads. A line that is not there means: as the game was started.
    var file: String {
        guard mode != .off else { return "" }
        var lines = [String]()
        func part(_ percent: Int) -> String { String(format:"%.2f",locale:Locale(identifier:"en_US_POSIX"),Double(percent)/100) }
        if world != own { lines += ["draw=" + part(max(20,world.view)),"traffic=" + part(world.traffic),"crowd=" + part(world.crowds)] }
        if let rate, rate != limit { lines.append("rate=\(rate)") }
        if let made { lines.append("made=\(made)") }
        return (lines + ["note=" + note]).joined(separator:"\n") + "\n"
    }
    /// For the log: what changed, in words.
    var story: String {
        level == 0 ? "your own settings" : "level \(level), view \(world.view) %, traffic \(world.traffic) %, crowds \(world.crowds) %"
            + (rate.map { ", limit \($0)" } ?? "") + (made.map { ", up to \($0)x" } ?? "")
    }
}
