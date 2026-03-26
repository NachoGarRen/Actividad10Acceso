import cv2
import numpy as np
import math
from pycaw.pycaw import AudioUtilities

class VolumeController:
    def __init__(self):
        # 1. Obtenemos el dispositivo de altavoces directamente
        device = AudioUtilities.GetSpeakers()
        
        # 2. NUEVA API DE PYCAW: Acceso directo al volumen (¡Adiós Activate y Cast!)
        self.volume = device.EndpointVolume
        
        # 3. Obtenemos el rango (típicamente de -65.25 a 0.0)
        self.vol_range = self.volume.GetVolumeRange()
        self.min_vol = self.vol_range[0]
        self.max_vol = self.vol_range[1]
        
        self.vol_bar = 400
        self.vol_per = 0

    def calculate_volume(self, img, lm_list, fingers):
        """Calcula la distancia entre pulgar e índice y ajusta el volumen"""
        if len(lm_list) != 0:
            # Puntos 4 (Pulgar) y 8 (Índice)
            x1, y1 = lm_list[4][1], lm_list[4][2]
            x2, y2 = lm_list[8][1], lm_list[8][2]
            cx, cy = (x1 + x2) // 2, (y1 + y2) // 2

            cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), 10, (255, 0, 255), cv2.FILLED)
            cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 3)
            cv2.circle(img, (cx, cy), 8, (255, 0, 255), cv2.FILLED)

            length = math.hypot(x2 - x1, y2 - y1)

            # Mapeo
            vol = np.interp(length, [50, 250], [self.min_vol, self.max_vol])
            self.vol_bar = np.interp(length, [50, 250], [400, 150])
            self.vol_per = np.interp(length, [50, 250], [0, 100])

            # GESTO: Solo si el meñique (dedo 4 en la lista) está bajado
            if fingers[4] == 0:
                self.volume.SetMasterVolumeLevel(vol, None)
                cv2.circle(img, (cx, cy), 11, (0, 255, 0), cv2.FILLED)
                return True, self.vol_per, length
            
        return False, self.vol_per, 0

    def draw_ui(self, img):
        """Dibuja la barra de volumen en la pantalla"""
        cv2.rectangle(img, (50, 150), (85, 400), (255, 0, 0), 3)
        cv2.rectangle(img, (50, int(self.vol_bar)), (85, 400), (255, 0, 0), cv2.FILLED)
        cv2.putText(img, f'{int(self.vol_per)} %', (40, 450), cv2.FONT_HERSHEY_COMPLEX,
                    1, (255, 0, 0), 3)