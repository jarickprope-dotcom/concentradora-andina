;;; ===================================================================
;;; CA_FINAL.lsp  -  Concentradora Andina. Rev A 08/12/2026 (Claude)
;;; Correcciones de la auditoría del DXF del 08/12/2026:
;;;   1. Alarga la barra B1 hacia la izquierda para que Q8 (banco) quede conectado.
;;;   2. Sube Q7 7,1 mm para que su borne inferior toque B1 (hoy sobresale debajo).
;;;   3. Borra la línea 60,150 - 60,112,6 que cruza TC2 y Q7 (los símbolos ya se tocan).
;;;   4. La conexión en trazos TC2 -> R3 termina ahora en el círculo de R3.
;;;   5. Agrega la NGR (bloque NRG) a la leyenda.
;;;   6. Grosor 0,25 mm a la capa E-PROT-CONEX.
;;; Segundo comando, CA_PLANTILLA (para plantilla_A3_electrica.dwt):
;;;   borra el cajetín duplicado de Layout1 y crea las capas E-BT-BARRAS y E-PROT-CONEX.
;;; Independiente de los otros scripts. Uso: APPLOAD -> CA_FINAL. Deshacer: U.
;;; ===================================================================

(defun cf:linea (p1 p2 / ss i e ed a b res)
  (if (setq ss (ssget "_X" '((0 . "LINE"))))
    (progn (setq i 0)
      (while (and (not res) (< i (sslength ss)))
        (setq e (ssname ss i) ed (entget e) a (cdr (assoc 10 ed)) b (cdr (assoc 11 ed)))
        (if (or (and (< (distance a p1) 0.3) (< (distance b p2) 0.3))
                (and (< (distance a p2) 0.3) (< (distance b p1) 0.3)))
          (setq res e))
        (setq i (1+ i)))))
  res)

(defun cf:ins (blk pt / ss i e res)
  (if (setq ss (ssget "_X" (list '(0 . "INSERT") (cons 2 blk))))
    (progn (setq i 0)
      (while (and (not res) (< i (sslength ss)))
        (setq e (ssname ss i))
        (if (< (distance (cdr (assoc 10 (entget e))) pt) 0.3) (setq res e))
        (setq i (1+ i)))))
  res)

;;; Polilínea de una capa cuyo primer vértice está cerca de pt
(defun cf:pline (capa pt / ss i e res)
  (if (setq ss (ssget "_X" (list '(0 . "LWPOLYLINE") (cons 8 capa))))
    (progn (setq i 0)
      (while (and (not res) (< i (sslength ss)))
        (setq e (ssname ss i))
        (if (< (distance (cdr (assoc 10 (entget e))) pt) 0.5) (setq res e))
        (setq i (1+ i)))))
  res)

(defun c:CA_FINAL (/ old e ed v1 nv q7 n)
  (setq old (list (getvar "CMDECHO") (getvar "OSMODE") (getvar "ATTREQ") (getvar "CLAYER")))
  (setvar "CMDECHO" 0) (setvar "OSMODE" 0) (setvar "ATTREQ" 0)
  (command "_.UNDO" "_BE")
  (setq n 0)
  ;; 1. B1 desde x = 35
  (if (setq e (cf:pline "E-MT-BARRAS" '(60.0 114.1)))
    (progn (setq ed (entget e) v1 (assoc 10 ed))
           (entmod (subst (list 10 35.0 (caddr v1)) v1 ed)) (setq n (1+ n))
           (princ "\n1. B1 alargada hasta x = 35 (Q8 conectado)."))
    (princ "\n1. Aviso: no encontré B1 (polilínea en E-MT-BARRAS que empiece en 60,114.1)."))
  ;; 2. Q7 sube 7,1 mm
  (if (setq q7 (cf:ins "INTERRUPTOR" '(60.0 130.0)))
    (progn (command "_.MOVE" q7 "" '(0.0 0.0) '(0.0 7.1)) (setq n (1+ n))
           (princ "\n2. Q7 subido 7,1 mm: su borne inferior toca B1."))
    (princ "\n2. Aviso: no encontré Q7 en 60,130."))
  ;; 3. Línea que cruza TC2 y Q7
  (if (setq e (cf:linea '(60.0 150.0) '(60.0 112.6)))
    (progn (entdel e) (setq n (1+ n)) (princ "\n3. Línea 60,150 - 60,112.6 borrada."))
    (princ "\n3. Aviso: no encontré la línea 60,150 - 60,112.6."))
  ;; 4. TC2 -> R3 termina en el círculo de R3 (centro 95,4 169,6; radio 4)
  (if (setq e (cf:pline "E-PROT-CONEX" '(60.0 146.0)))
    (progn
      (setq ed (vl-remove-if '(lambda (x) (= (car x) 10)) (entget e)))
      (setq nv '((60.0 146.0) (105.0 146.0) (105.0 169.6) (99.4 169.6)))
      (setq ed (subst (cons 90 4) (assoc 90 ed) ed))
      (entmod (append ed (mapcar '(lambda (p) (cons 10 p)) nv)))
      (setq n (1+ n)) (princ "\n4. Conexión TC2 -> R3 llega al círculo de R3."))
    (princ "\n4. Aviso: no encontré la polilínea TC2 -> R3."))
  ;; 5. NGR en la leyenda (leyenda en 20,-15: columna 2, fila 5)
  (if (and (tblsearch "BLOCK" "NRG") (tblsearch "LAYER" "E-ANOTACION"))
    (progn
      (setvar "CLAYER" "E-ANOTACION")
      (command "_.-INSERT" "NRG" "_S" 0.4 "_R" 0 '(91.0 -67.0 0.0))
      (setq e (entnext (entlast)))
      (setq e (entlast) ed (entnext e))
      (while (and ed (= (cdr (assoc 0 (entget ed))) "ATTRIB"))
        (entmod (subst (cons 1 "") (assoc 1 (entget ed)) (entget ed))) (setq ed (entnext ed)))
      (entupd e)
      (entmake (list '(0 . "TEXT") '(8 . "E-ANOTACION") '(10 101.0 -73.0 0.0) '(40 . 2.5)
                     '(1 . "Resistencia de neutro (NGR)")))
      (setq n (1+ n)) (princ "\n5. NGR agregada a la leyenda."))
    (princ "\n5. Aviso: no encontré el bloque NRG."))
  (command "_.-LAYER" "_LW" "0.25" "E-PROT-CONEX" "")
  (command "_.UNDO" "_E")
  (setvar "CMDECHO" (nth 0 old)) (setvar "OSMODE" (nth 1 old)) (setvar "ATTREQ" (nth 2 old)) (setvar "CLAYER" (nth 3 old))
  (princ (strcat "\nListo: " (itoa n) " de 5 correcciones. Revisa B1 y la leyenda y manda captura."))
  (princ))

(defun c:CA_PLANTILLA (/ ss i e lst borr ed v)
  (setvar "CMDECHO" 0)
  (command "_.UNDO" "_BE")
  ;; cajetines en espacio papel (todas las presentaciones)
  (if (setq ss (ssget "_X" '((0 . "INSERT") (2 . "CAJETIN_A3") (67 . 1))))
    (progn (setq i 0)
      (repeat (sslength ss) (setq lst (cons (ssname ss i) lst) i (1+ i)))))
  (princ (strcat "\nCajetines en espacio papel: " (itoa (length lst))))
  (if (> (length lst) 1)
    (progn
      ;; borra el que tiene un tabulador en PROYECTO; si no hay, el último insertado
      (foreach e lst
        (setq v (entnext e))
        (while (and v (= (cdr (assoc 0 (setq ed (entget v)))) "ATTRIB"))
          (if (and (= (cdr (assoc 2 ed)) "PROYECTO") (vl-string-search "\t" (cdr (assoc 1 ed)))) (setq borr e))
          (setq v (entnext v))))
      (if (not borr) (setq borr (car lst)))
      (entdel borr)
      (princ "\nCajetín duplicado borrado.")))
  (if (not (tblsearch "LTYPE" "DASHED"))
    (vl-catch-all-apply 'vla-load (list (vla-get-linetypes (vla-get-activedocument (vlax-get-acad-object))) "DASHED" "acadiso.lin")))
  (command "_.-LAYER" "_M" "E-BT-BARRAS" "_C" "30" "E-BT-BARRAS" "_LW" "0.50" "E-BT-BARRAS" "")
  (command "_.-LAYER" "_M" "E-PROT-CONEX" "_C" "3" "E-PROT-CONEX" "_LT" "DASHED" "E-PROT-CONEX" "_LW" "0.25" "E-PROT-CONEX" "")
  (command "_.-LAYER" "_S" "0" "")
  (command "_.UNDO" "_E")
  (princ "\nCapas E-BT-BARRAS y E-PROT-CONEX creadas. Guarda con Ctrl+S (sigue siendo .dwt).")
  (princ))

(vl-load-com)
(princ "\nCA_FINAL cargado. Escribe CA_FINAL (unifilar) o CA_PLANTILLA (plantilla).")
(princ)
