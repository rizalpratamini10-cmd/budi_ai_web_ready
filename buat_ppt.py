from pptx import Presentation

def buat_ppt_dari_teks(teks, nama_file="output_ai.pptx"):
    prs = Presentation()
    slides = teks.strip().split("\n\n")

    for slide in slides:
        baris = slide.strip().split("\n")
        if not baris:
            continue
        title = baris[0].replace("Slide", "").strip(": ")
        content = "\n".join(baris[1:])

        slide_layout = prs.slide_layouts[1]
        slide_obj = prs.slides.add_slide(slide_layout)
        slide_obj.shapes.title.text = title
        slide_obj.placeholders[1].text = content

    prs.save(nama_file)
    print(f"✅ PPT berhasil disimpan sebagai: {nama_file}")
    return nama_file

# Hilangkan bagian ini agar tidak auto-jalan saat diimport:
# teks_ai = ...
# buat_ppt_dari_teks(teks_ai)
