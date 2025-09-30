import cv2
# Carregar imagem
img = cv2.imread("dl.jpg")
# Exibir imagem em uma janela
cv2.imshow("Dying Light", img)
# Espera até pressionar uma tecla
cv2.waitKey(0)
cv2.destroyAllWindows()