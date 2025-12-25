
## LIBRARIES

from os import path
from sys import argv
from time import gmtime, strftime, time
from whisper import load_model



## PARAMETERS

verb_flag = False                                                # verbose flag to print transcription on terminal while processing
audio_file = "Prometeo.mp3"
audio_lang = 'Italian'                                           # audio file language (use None for auto-detection)
whisp_model = 'base'                                             # whisper model ('tiny', 'base', 'small', 'medium', 'large' or 'turbo')
text_extens = '.log'


## PROCESSING & RESULTS

str_time = time()
# get audio file from terminal argument
if len(argv) != 2 :
  raise Exception('Invalid number of inout arguments!')
audio_file = str(argv[1])
print('\n1. Processing "' + audio_file + '"...')
# define whisper model
print('\n2. Defining model "' + whisp_model + '"...')
whisper_model = load_model(whisp_model)
# perform transcription
print('\n3. Transcribing from language "' + audio_lang + '"...')
txt_struct = whisper_model.transcribe(audio_file, language=audio_lang, fp16=False, verbose=verb_flag)
# store result to text file
file_extens = path.splitext(audio_file)[1]
text_file = audio_file[ : -len(file_extens)] + text_extens
with open(text_file, 'w', encoding='utf-8') as fid :
  fid.write(txt_struct["text"])
# estimate execution time
end_time = time()
elapsed_time_s = end_time - str_time
# print stats
print('\n4. Execution completed in ' + strftime("%Hh:%Mm:%Ss", gmtime(elapsed_time_s)) + ' (#' + str(len(txt_struct["segments"])) + ' segments detected)')



## NOTES

# 1. Setup:
#    - upgrade pip >> pip install --upgrade pip
#    - whisper library >> pip install -U openai-whisper
#    - ffmpeg library (wrapper) >> pip install ffmpeg-python
#    - rust library >> pip install setuptools-rust
#    - download ffmpeg binaries (win64.zip) >> https://github.com/BtbN/FFmpeg-Builds/releases
#    - extract .zip content, rename folder as "ffmpeg" and move that to "C:\"
#    - add "C:\ffmpeg\bin" to environmental variables path.

# 2. How to use tool:
#    - invoke script with audio file as argument
#    - e.g. "cls && python audio_transcriber.py Prometeo.mp3"

# 3. For further info about whisper module see reference:
#    - https://github.com/openai/whisper#python-usage

# X. @todo:
# - force GPU processing (instead of CPU)
