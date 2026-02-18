#Agregando modificaciones para un feature nuevo.

import os
import pyaudio
import wave
import time
from ShazamAPI import Shazam
import re

def play_wav_file(filename, duration):
    wf = wave.open(filename, 'rb')
    #print(f"Reproduciendo {filename}...")
    wf.close()
    #print("Reproducción completada.")

def recognize_song(mp3_file_content_to_recognize):
    shazam = Shazam(mp3_file_content_to_recognize)
    try:
        recognize_generator = shazam.recognizeSong()
        response = next(recognize_generator)
        return response
    except Exception as e:
        print("Error en la ShazamAPI:", e)
        return None

def parse_shazam_response(response):
    data = str(response)
    match = re.search(r"@Shazam: (.+?)\.", data)

    if match:
        artist_and_title = match.group(1)
        artist, title = artist_and_title.split(" – ")

        release_year = "Desconocido"
        year_pattern = r'Выпущено\', \'text\': \'(\d{4})\''
        year_match = re.search(year_pattern, data)
        if year_match:
            release_year = year_match.group(1)

        return artist, title, release_year
    else:
        return None, None, None

if __name__ == "__main__":
    script_directory = os.path.dirname(__file__)
    wav_folder = script_directory
    duration = 30

    # Obtener la lista de archivos WAV en la carpeta
    wav_files = [filename for filename in os.listdir(wav_folder) if filename.endswith(".wav")]

    processed_files = []  # Lista para rastrear los archivos procesados correctamente

    for filename in wav_files:
        try:
            if filename in processed_files:
                continue  # Saltar archivos ya procesados

            wav_path = os.path.join(wav_folder, filename)
            play_wav_file(wav_path, duration)

            mp3_file_content_to_recognize = open(wav_path, 'rb').read()
            recognized_value = recognize_song(mp3_file_content_to_recognize)

            artist, song, year = parse_shazam_response(recognized_value)
            if artist and song:
                new_filename = f"{artist} - {song} - {year}.wav"
                os.rename(wav_path, os.path.join(wav_folder, new_filename))
                processed_files.append(new_filename)
                print(f"Archivo procesado correctamente: {new_filename}")
            else:
                print(f"No se encontró la información de Shazam para: {filename}")

            time.sleep(10)  # Esperar 10 segundos antes de procesar el siguiente archivo

        except Exception as e:
            print("Ocurrió un error:", e)
            print("Continuando con el siguiente archivo...")
            continue

    print("Todos los archivos han sido procesados.")
