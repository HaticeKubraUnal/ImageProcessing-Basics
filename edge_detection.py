import cv2

# Kamerayı başlatma
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret: break

    # Görüntüyü gri tona çevirme (Sinyal işleme adımı)
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Canny Edge Detection
    # Bu algoritma görüntüdeki kenarları bulur
    edges = cv2.Canny(gray, 75, 150)

    # Sonuçlar
    cv2.imshow('Original Frame', frame)
    cv2.imshow('Edge Detection', edges)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()