import PyPDF2
from gtts import gTTS
import os

def main_function():
    pdf_path = input("Enter full PDF path: ").strip()

    try:
        with open(pdf_path, 'rb') as file:
            reader = PyPDF2.PdfReader(file)

            print("✅ PDF loaded successfully!")
            print(f"📄 Total pages: {len(reader.pages)}\n")

            full_text = ""

            for i, page in enumerate(reader.pages):
                page_text = page.extract_text()

                if page_text:
                    full_text += page_text
                    print(f"✅ Extracted text from page {i + 1}")
                else:
                    print(f"⚠️ No text found on page {i + 1}")

            print("\n--- Preview ---\n")
            print(full_text[:300])

            # Convert text to speech
            if full_text.strip():
                print("\n🔊 Converting to speech...")

                def split_text(text, max_length=5000):
                    chunks = []
                    while len(text) > max_length:
                        split_index = text.rfind(' ', 0, max_length)
                        chunks.append(text[:split_index])
                        text = text[split_index:]
                    chunks.append(text)
                    return chunks

                chunks = split_text(full_text)
                audio_files = []

                for i, chunk in enumerate(chunks):
                    filename = f"output_{i}.mp3"
                    tts = gTTS(text=chunk, lang='en')
                    tts.save(filename)
                    audio_files.append(filename)

                print("🔊 All chunks converted!")

                # 🔗 Merge files into one
                with open("final_output.mp3", "wb") as final_audio:
                    for file in audio_files:
                        with open(file, "rb") as f:
                            final_audio.write(f.read())

                print("✅ Merged into final_output.mp3")

                # 🧹 Clean up temporary files
                for file in audio_files:
                    os.remove(file)

                print("🧹 Temporary files removed")

                print("✅ Audio saved as final_output.mp3")
            else:
                print("❌ No text to convert.")

    except FileNotFoundError:
        print("❌ File not found. Check the path.")

    except PermissionError:
        print("❌ Permission denied.")

    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    main_function()