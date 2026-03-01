import ollama
import whisper
import os

# 1. Initialize the 'Ears' (Whisper)
model_stt = whisper.load_model("base") 

def assistant_loop():
    # 2. Listen (Simplified: assumes you have an audio file 'input.wav')
    print("Listening...")
    result = model_stt.transcribe("input.wav")
    user_text = result['text']
    
    # 3. Think (Ollama)
    print(f"You said: {user_text}")
    response = ollama.chat(model='llama3', messages=[
        {'role': 'user', 'content': user_text},
    ])
    reply = response['message']['content']
    
    # 4. Speak (Piper)
    print(f"Assistant: {reply}")
    os.system(f'echo "{reply}" | piper --model en_US-lessac-medium.onnx --output_file output.wav')
    # Play output.wav here...

assistant_loop()