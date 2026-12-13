import Foundation
import PDFKit
import AppKit
let url=URL(fileURLWithPath:CommandLine.arguments[1])
let doc=PDFDocument(url:url)!
print("Pages: \(doc.pageCount)")
for i in 0..<doc.pageCount {
 let page=doc.page(at:i)!
 let image=page.thumbnail(of:NSSize(width:595,height:842),for:.mediaBox)
 let rep=NSBitmapImageRep(data:image.tiffRepresentation!)!
 try! rep.representation(using:.png,properties:[:])!.write(to:URL(fileURLWithPath:"tmp/pdfs/page-\(i+1).png"))
 print("Page \(i+1): \((page.string ?? "").count) chars")
}
