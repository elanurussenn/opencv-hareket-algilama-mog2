#arka plan cıkarma ıle hareketlı nesne algılama / MOG2 yontemı ıle
import cv2

cap=cv2.VideoCapture(0)
nesne= cv2.createBackgroundSubtractorMOG2()  #hareketlı nesenlerın arka planını maskeledık

while True:
    ret,frame=cap.read()
    if ret==0:
        break
    frame=cv2.flip(frame,1)
    nesne_mask=nesne.apply(frame)
    kernel=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5)) #5x5lık bır matrısdır kernel;asagıdakı fonks ıcın bu kernel lazımdır
    nesne_mask=cv2.morphologyEx(nesne_mask,cv2.MORPH_OPEN,kernel)  #kucuk parzıt noktaları temızler
    konturler,_= cv2.findContours(nesne_mask,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE) #kontur bulma fonsk
    for kontur in konturler: #her bır kenar parcası ıcın
        if cv2.contourArea(kontur)>500: #nesnenın alanı 500 pıxelden kucukse onemsız gurultu olarak gorunur
            x,y,w,h=cv2.boundingRect(kontur) #heraketlı nesenının etrafına en kucuk dıkdırtgenı cızer;dıksıtgenın kordınatları doner sol ust koseye gore hesaplanır
            cv2.rectangle(frame,(x,y),(x+y,y+h),(0,255,0),2)  #her hareketlı nesneye kutu olusturma
    cv2.imshow("hareket algılama",frame)
    cv2.imshow("maske",nesne_mask)
    if cv2.waitKey(25) &0xFF==ord("q"):
        break
cap.release()
cv2.destroyAllWindows()


# her karede arka plan ıle yenı gelen goruntuyu karsılastırır ve hareketlı nesnelerı tespıt eder bu sayede. cıktı olarak sıyah-beyaz(maske) goruntu verır
  # sıyah alanlar-arka plan(hareketsız nesneler);beyaz alanlar(hareketlı nesnelerdır) createback.... olan fonks ıcındı bunlar
#apply(frame)->frame goruntusu analız edılır,her pıkseli arka planla karıslastırır,farklı olanları beyaz benzer olanları sıyah yapar.Sonuc olarak hareketlı nesneler beyaz gorunur
#cv2.getStructuringElement(...) fonks,goruntu uzerınde fılteleme, goruntu temızleme,nesne kucultme-buyultme ıslmlerlerınde kullanılacak bır maske-kernel olsturur,fıltreleme sablonu olusturrur
  #cv2.MORPH_RECT->tum pızeller dıksırtgen-karedır,cv2.MORPH_ELLIPSE->pıxeller koselerı yumusatılmıs yanı elıpstır ve gurultude nazıktır, cv2.MORPH_CROSS->carpı ısaretıır ozellıkle ıskelet cıkarmada kullanılır
#cv2.erode->erozyon/beyaz nesnelerı kucultur;cv2.dilate->genlesme/beyaz nesnelerı buyultur;cv2.morphologyEx(..., cv2.MORPH_OPEN, kernel)->gurultu temzleme/kucuk beyaz noktoları temızler
#fındcontıurs() ıle beyaz alanlardakı konturler yanı kenar cızgılerı bulunur, externallı olan ıse sadeve en dıstakı konturlerı alır ; approx olan ıse kontur noktalarının sayısını azlatır yanı sıkıstırır
#cv2.contourArea() ile konturun alanı hesaplanır yanı harket eden alan ne kadar nyuuklukte
