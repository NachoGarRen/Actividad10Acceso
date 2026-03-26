import cv2
import time
from datetime import datetime
from HandTrackingModule import HandDetector
from VolumeHandControl import VolumeController
from dao.mongodb_dao import MongoDAO
from models.session import Session
from models.volume_event import VolumeEvent

def main():
    # 1. Inicialización de componentes
    cap = cv2.VideoCapture(0)
    detector = HandDetector(detection_con=0.7)
    volume_ctrl = VolumeController()
    dao = MongoDAO()
    
    # 2. Registrar inicio de sesión
    start_time = datetime.now()
    current_session = Session(start_time)
    
    # Verificamos conexión inicial a DB para el indicador visual
    db_status = "OK" if dao.check_connection() else "--"
    
    p_time = 0 # Para calcular FPS

    print("--- Aplicación Iniciada. Pulsa 'q' para salir ---")

    while True:
        success, img = cap.read()
        if not success:
            break

        # 3. Detección de manos
        img = detector.find_hands(img)
        lm_list = detector.find_position(img, draw=False)
        fingers = detector.fingers_up()

        # 4. Lógica de volumen y guardado de eventos
        changed, vol_per, distance = volume_ctrl.calculate_volume(img, lm_list, fingers)
        
        if changed:
            # Si el volumen cambió (meñique abajo), guardamos el evento en MongoDB
            event = VolumeEvent(vol_per, distance)
            dao.insert_volume_event(event.to_dict())

        # 5. Interfaz Visual (UI)
        volume_ctrl.draw_ui(img)
        
        # Mostrar FPS
        c_time = time.time()
        fps = 1 / (c_time - p_time)
        p_time = c_time
        cv2.putText(img, f'FPS: {int(fps)}', (40, 50), cv2.FONT_HERSHEY_COMPLEX, 
                    1, (255, 0, 0), 2)
        
        # INDICADOR DE BASE DE DATOS (Requisito para el 10)
        color_db = (0, 255, 0) if db_status == "OK" else (0, 0, 255)
        cv2.putText(img, f'DB: {db_status}', (450, 50), cv2.FONT_HERSHEY_COMPLEX, 
                    1, color_db, 2)

        # 6. Mostrar ventana
        cv2.imshow("Control de Volumen - Practica M6", img)
        
        # Salir con la tecla 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # 7. Finalizar sesión y guardar en MongoDB
    end_time = datetime.now()
    current_session.end_time = end_time
    current_session.duration = (end_time - start_time).total_seconds()
    
    print(f"Guardando sesión... Duración: {current_session.duration}s")
    dao.insert_session(current_session.to_dict())
    
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()