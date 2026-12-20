import Foundation
import Translation

@main
struct Translator {
    static func main() async {
        let args = CommandLine.arguments
        guard args.count >= 3 else {
            fputs("usage: translate_cli <in.json> <out.json>\n", stderr)
            exit(1)
        }
        let inURL = URL(fileURLWithPath: args[1])
        let outURL = URL(fileURLWithPath: args[2])
        guard let inData = try? Data(contentsOf: inURL),
              let arr = try? JSONSerialization.jsonObject(with: inData) as? [String] else {
            fputs("bad input json\n", stderr); exit(1)
        }
        var results = [String?](repeating: nil, count: arr.count)
        if let old = try? Data(contentsOf: outURL),
           let oldArr = try? JSONSerialization.jsonObject(with: old) as? [String],
           oldArr.count == arr.count {
            for (i, v) in oldArr.enumerated() where !v.isEmpty { results[i] = v }
        }
        let src = Locale.Language(identifier: "en")
        let tgt = Locale.Language(identifier: "zh-Hans")
        let session = TranslationSession(installedSource: src, target: tgt)
        do { try await session.prepareTranslation() } catch { fputs("prepare: \(error)\n", stderr) }
        let chunk = 30
        var idx = 0
        func save() {
            let outArr = results.map { $0 ?? "" }
            if let d = try? JSONSerialization.data(withJSONObject: outArr, options: []) {
                try? d.write(to: outURL, options: .atomic)
            }
        }
        while idx < arr.count {
            let todo = (idx..<min(idx + chunk, arr.count)).filter { results[$0] == nil }
            if todo.isEmpty { idx += chunk; continue }
            let reqs = todo.map { TranslationSession.Request(sourceText: arr[$0], clientIdentifier: String($0)) }
            do {
                let resps = try await session.translations(from: reqs)
                for r in resps {
                    if let id = Int(r.clientIdentifier ?? "") { results[id] = r.targetText }
                }
            } catch {
                fputs("batch err at \(idx): \(error), fallback single\n", stderr)
                for i in todo where results[i] == nil {
                    do { results[i] = try await session.translate(arr[i]).targetText } catch {
                        fputs("single err \(i): \(error)\n", stderr)
                    }
                }
            }
            idx += chunk
            save()
            let done = results.compactMap { $0 }.count
            fputs("progress \(done)/\(arr.count)\n", stderr)
        }
        save()
        print("OK \(arr.count)")
    }
}
