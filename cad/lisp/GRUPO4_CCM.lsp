;;; ============================================================
;;; GRUPO4_CCM.lsp  -  Concentradora Andina, CA-E-001_Unifilar
;;; Grupo 4: CCM 480 V (15 interruptores, 14 motores, textos y cables)
;;; Uso:  APPLOAD -> cargar este archivo -> escribir GRUPO4 + Enter
;;; - No duplica: si un bloque/linea/texto ya existe en su punto, lo salta.
;;; - Todo queda en un solo paso de deshacer (Ctrl+Z lo revierte entero).
;;; ============================================================
(vl-load-com)

;; Busca un bloque existente con esos valores de atributo y devuelve
;; la lista de TAGs en el mismo orden de los valores (o nil).
(defun g4:attmap (blk vals / ss i obj atts res)
  (if (setq ss (ssget "_X" (list '(0 . "INSERT") (cons 2 blk) '(66 . 1))))
    (progn
      (setq i 0)
      (while (and (not res) (< i (sslength ss)))
        (setq obj  (vlax-ename->vla-object (ssname ss i))
              atts (vlax-invoke obj 'GetAttributes))
        (if (vl-every
              '(lambda (v)
                 (vl-some '(lambda (a) (= (strcase (vla-get-TextString a)) (strcase v))) atts))
              vals)
          (setq res
                 (mapcar
                   '(lambda (v)
                      (vla-get-TagString
                        (vl-some '(lambda (a) (if (= (strcase (vla-get-TextString a)) (strcase v)) a)) atts)))
                   vals)))
        (setq i (1+ i)))))
  res)

;; Inserta bloque si no existe ya en ese punto. Devuelve 1 si inserto, 0 si no.
(defun g4:ins (blk x y vals tags lay / obj atts)
  (if (ssget "_X" (list '(0 . "INSERT") (cons 2 blk) (list 10 (float x) (float y) 0.0)))
    0
    (progn
      (setq obj (vla-InsertBlock *g4ms* (vlax-3d-point (list (float x) (float y) 0.0)) blk 1.0 1.0 1.0 0.0))
      (vla-put-Layer obj lay)
      (setq atts (vlax-invoke obj 'GetAttributes))
      (if (not tags) (setq tags (mapcar 'vla-get-TagString atts)))
      (mapcar
        '(lambda (tg v)
           (foreach a atts
             (if (= (strcase (vla-get-TagString a)) (strcase tg)) (vla-put-TextString a v))))
        tags vals)
      1)))

;; Linea si no existe ya.
(defun g4:line (x1 y1 x2 y2 lay / obj)
  (if (ssget "_X" (list '(0 . "LINE")
                        (list 10 (float x1) (float y1) 0.0)
                        (list 11 (float x2) (float y2) 0.0)))
    0
    (progn
      (setq obj (vla-AddLine *g4ms*
                  (vlax-3d-point (list (float x1) (float y1) 0.0))
                  (vlax-3d-point (list (float x2) (float y2) 0.0))))
      (vla-put-Layer obj lay)
      1)))

;; Texto si no existe ya.
(defun g4:text (str x y h lay / obj)
  (if (ssget "_X" (list '(0 . "TEXT") (cons 1 str)))
    0
    (progn
      (setq obj (vla-AddText *g4ms* str (vlax-3d-point (list (float x) (float y) 0.0)) h))
      (vla-put-Layer obj lay)
      1)))

(defun c:GRUPO4 (/ doc lays data tq tm nq nm nl nt col x)
  (setq doc    (vla-get-ActiveDocument (vlax-get-acad-object))
        *g4ms* (vla-get-ModelSpace doc))
  (cond
    ((not (tblsearch "BLOCK" "INTERRUPTOR")) (princ "\nERROR: no existe el bloque INTERRUPTOR."))
    ((not (tblsearch "BLOCK" "MOTOR"))       (princ "\nERROR: no existe el bloque MOTOR."))
    (T
     (vla-StartUndoMark doc)
     (setq lays (vla-get-Layers doc))
     (vla-Add lays "E-BT-EQUIPOS")
     (vla-Add lays "E-CABLES")

     ;; Detectar los TAGs reales usando bloques ya correctos del Grupo 1
     (setq tq (g4:attmap "INTERRUPTOR" '("Q2" "INT"))
           tm (g4:attmap "MOTOR" '("MT-01" "1500" "4160")))
     (if (not tm) (setq tm (g4:attmap "MOTOR" '("CCM-01" "110" "480"))))

     ;; x  interruptor  motor  kW
     (setq data '((40  "Q11" "CCM-01" "110") (70  "Q12" "CCM-02" "90")
                  (100 "Q13" "CCM-03" "55")  (130 "Q14" "CCM-04" "75")
                  (160 "Q15" "CCM-05" "37")  (190 "Q16" "CCM-06" "75")
                  (220 "Q17" "CCM-07" "75")  (250 "Q18" "CCM-08" "55")
                  (280 "Q19" "CCM-09" "45")  (310 "Q20" "CCM-10" "30")
                  (340 "Q21" "CCM-11" "15")  (370 "Q22" "CCM-12" "22")
                  (400 "Q23" "CCM-13" "30")  (430 "Q24" "CCM-14" "45")
                  (460 "Q25" nil nil)))
     (setq nq 0 nm 0 nl 0 nt 0)
     (foreach col data
       (setq x (car col))
       (setq nq (+ nq (g4:ins "INTERRUPTOR" x 40 (list (cadr col) "INT") tq "E-BT-EQUIPOS")))
       (if (caddr col)
         (progn
           (setq nm (+ nm (g4:ins "MOTOR" x 20 (list (caddr col) (cadddr col) "480") tm "E-BT-EQUIPOS")))
           (setq nl (+ nl (g4:line x 34 x 26 "E-CABLES"))))))
     ;; T2 a barra B2
     (setq nl (+ nl (g4:line 290 60 290 40 "E-CABLES")))
     ;; Textos
     (setq nt (+ nt (g4:text "ALUMBRADO Y SERVICIOS 60 kW" 450 18 2.5 "E-BT-EQUIPOS")))
     (setq nt (+ nt (g4:text "STAND-BY" 212 10 2.5 "E-BT-EQUIPOS")))

     (vla-EndUndoMark doc)
     (vla-Regen doc acActiveViewport)
     (princ "\n===== GRUPO 4 TERMINADO =====")
     (princ (strcat "\nInterruptores nuevos: " (itoa nq) " | Motores nuevos: " (itoa nm)
                    " | Lineas nuevas: " (itoa nl) " | Textos nuevos: " (itoa nt)))
     (princ (strcat "\nTAGs INTERRUPTOR: " (if tq (vl-princ-to-string tq) "por orden (no detectados)")))
     (princ (strcat "\nTAGs MOTOR: " (if tm (vl-princ-to-string tm) "por orden (no detectados)")))))
  (princ))

(princ "\nGRUPO4_CCM cargado. Escribe GRUPO4 y Enter.")
(princ)
