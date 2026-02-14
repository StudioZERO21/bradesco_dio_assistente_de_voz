Célula de código <HLYyUc3tEqaZ>
# %% [code]
language = 'pt'

Célula de código <qxVXXKARE5nT>
# %% [code]
# 1. Importações necessárias
import base64
from IPython.display import HTML, Javascript, display
from google.colab import output

# 2. String contendo a lógica em JavaScript para criar a interface e capturar áudio
JS_CODE = """
    async function recordAudio() {
        // Criar elementos de interface simples
        const div = document.createElement('div');
        div.style.padding = '20px';
        div.style.border = '1px solid #ccc';
        div.style.borderRadius = '8px';
        div.style.textAlign = 'center';
        div.style.background = '#f9f9f9';

        const status = document.createElement('p');
        status.textContent = 'Status: Aguardando...';
        status.style.fontWeight = 'bold';

        const startBtn = document.createElement('button');
        const stopBtn = document.createElement('button');

        startBtn.textContent = '⏺ Iniciar Gravação';
        stopBtn.textContent = '⏹ Parar e Salvar';

        // Estilização básica
        startBtn.style.margin = '5px';
        startBtn.style.padding = '10px';
        startBtn.style.cursor = 'pointer';
        stopBtn.style.margin = '5px';
        stopBtn.style.padding = '10px';
        stopBtn.style.cursor = 'pointer';
        stopBtn.disabled = true;

        div.appendChild(status);
        div.appendChild(startBtn);
        div.appendChild(stopBtn);
        document.body.appendChild(div);

        // Acesso ao microfone
        const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
        const recorder = new MediaRecorder(stream);
        const chunks = [];

        recorder.ondataavailable = (e) => chunks.push(e.data);

        // Lógica dos botões
        startBtn.onclick = () => {
            recorder.start();
            status.textContent = 'Status: GRAVANDO...';
            status.style.color = 'red';
            startBtn.disabled = true;
            stopBtn.disabled = false;
        };

        // Retorna uma Promise que só resolve quando o usuário clica em parar
        const audioPromise = new Promise((resolve) => {
            stopBtn.onclick = () => {
                recorder.stop();
                status.textContent = 'Status: Processando áudio...';
                status.style.color = 'green';
                stopBtn.disabled = true;
            };

            recorder.onstop = () => {
                const blob = new Blob(chunks, { type: 'audio/wav' });
                const reader = new FileReader();
                reader.readAsDataURL(blob);
                reader.onloadend = () => {
                    div.remove(); // Limpa a interface após terminar
                    resolve(reader.result);
                };
            };
        });

        return await audioPromise;
    }
"""

def executar_desafio_gravacao(nome_arquivo='audio_dio.wav'):
    print("Prepare seu microfone...")

    # Injeta o JavaScript no ambiente do Colab
    display(Javascript(JS_CODE))

    # Chama a função JS e captura o retorno (Base64 do áudio)
    try:
        audio_base64 = output.eval_js('recordAudio()')

        # O formato base64 vem como "data:audio/wav;base64,..." - precisamos apenas dos dados
        audio_bytes = base64.b64decode(audio_base64.split(',')[1])

        # Salva o arquivo no diretório do Colab
        with open(nome_arquivo, 'wb') as f:
            f.write(audio_bytes)

        print(f" Sucesso! Arquivo '{nome_arquivo}' salvo com sucesso.")
        print("Agora você pode prosseguir com o reconhecimento de fala ou processamento.")

    except Exception as e:
        print(f" Erro ao capturar áudio: {e}")

# --- Execução do Desafio ---
executar_desafio_gravacao()

Célula de código <-D45rusdJ0oU>
# %% [code]


Célula de texto <YVtxLeSEGEqE>
# %% [markdown]
# 2. Reconhecimento de Fala com Whisper (OpenAI) 🧠

Célula de código <B0L7dwnuGMSj>
# %% [code]
!pip install git+https://github.com/openai/whisper.git -q

Célula de código <H18caD49dzQ_>
# %% [code]
import whisper

# Selecione o modelo do Whisper que melhor atenda às suas necessidades:
# https://github.com/openai/whisper#available-models-and-languages
model = whisper.load_model("small")

# Transcreve o audio gravado anteriormente.
result = model.transcribe("audio_dio.wav", fp16=False, language=language)
transcription = result["text"]
print(transcription)

Célula de texto <TalupqHJRxir>
# %% [markdown]
# 3. Integração com a API do ChatGPT 💬

Célula de código <y_GodW9JR3R->
# %% [code]
!pip install openai

Célula de código <YfQYt9oUhL8a>
# %% [code]
import os

# Documentação Oficial da API OpenAI: https://platform.openai.com/docs/api-reference/introduction
# Informações sobre o Período Gratuito: https://help.openai.com/en/articles/4936830

# Para gerar uma API Key:
# 1. Crie uma conta na OpenAI
# 2. Acesse a seção "API Keys"
# 3. Clique em "Create API Key"
# Link direto: https://platform.openai.com/account/api-keys

# Substitua o texto "TODO" por sua API Key da OpenAI, ela será salva como uma variável de ambiente.
os.environ['OPENAI_API_KEY'] = 'TODO'

Célula de código <7wt7K280SSNp>
# %% [code]
import openai

# Configura a chave de API da OpenAI usando a variável de ambiente 'OPENAI_API_KEY'
openai.api_key = os.environ.get('OPENAI_API_KEY')

# Envia uma requisição à API do ChatCompletion usando o modelo GPT-3.5 Turbo
# Lembrando que, a variável 'transcription' contém a transcrição do nosso áudio.
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[ { "role": "user", "content": transcription } ]
)

# Obtém a resposta gerada pelo ChatGPT
chatgpt_response = response.choices[0].message.content
print(chatgpt_response)

Célula de texto <w3mRPF-Ka-et>
# %% [markdown]
# 4. Sintetizando a Resposta do ChatGPT Como Voz (gTTS) 🔊

Célula de código <ztyl4KSGbP5E>
# %% [code]
!pip install gTTS

Célula de código <bAPhZQChbjfb>
# %% [code]
from gtts import  gTTS

# Cria um objeto gTTS com a resposta gerada pelo ChatGPT e a língua que será sintetizada em voz (variável "language").
gtts_object = gTTS(text=chatgpt_response, lang=language, slow=False)

# Salva o áudio da resposta no arquivo especificado (pasta padrão do Google Colab)
response_audio = "/content/response_audio.wav"
gtts_object.save(response_audio)

# Reproduz o áudio da resposta salvo no arquivo
display(Audio(response_audio, autoplay=True))
