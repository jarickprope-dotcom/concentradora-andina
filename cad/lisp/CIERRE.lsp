;;; ============================================================
;;; CIERRE.lsp  -  Concentradora Andina, CA-E-001_Unifilar
;;; 1) MT-02 exacto en 170,90   2) Q3 exacto en 170,110
;;; 3) Cajetin: "UNIFILAR GENERAL MT" -> "UNIFILAR GENERAL MT/BT"
;;;             fecha 21/11/2026 -> 23/11/2026
;;; Uso: APPLOAD -> cargar -> escribir CIERRE + Enter. Un Ctrl+Z deshace todo.
;;; ============================================================
(vl-load-com)

;; Mueve el bloque 'blk' cuyo atributo ID = idv al punto exacto (x y)
(defun ci:fix (blk idv x y / ss i obj ip ok)
  (if (setq ss (ssget "_X" (list '(0 . "INSERT") (cons 2 blk) '(66 . 1))))
    (progn
      (setq i 0)
      (while (< i (sslength ss))
        (setq obj (vlax-ename->vla-object (ssname ss i)))
        (foreach a (vlax-invoke obj 'GetAttributes)
          (if (and (= (strcase (vla-get-TagString a)) "ID")
                   (= (strcase (vla-get-TextString a)) (strcase idv)))
            (progn
              (setq ip (vlax-get obj 'InsertionPoint))
              (vla-Move obj (vlax-3d-point ip) (vlax-3d-point (list (float x) (float y) (caddr ip))))
              (princ (strcat "\n" idv ": estaba en "
                             (rtos (car ip) 2 3) "," (rtos (cadr ip) 2 3)
                             " -> ahora " (itoa x) "," (itoa y)))
              (setq ok T))))
        (setq i (1+ i)))))
  (if (not ok) (princ (strcat "\nNo encontre " idv))))

;; Reemplaza valores de atributo en cualquier bloque (cajetin)
(defun ci:rep (old new / ss i n)
  (setq n 0)
  (if (setq ss (ssget "_X" '((0 . "INSERT") (66 . 1))))
    (progn
      (setq i 0)
      (while (< i (sslength ss))
        (foreach a (vlax-invoke (vlax-ename->vla-object (ssname ss i)) 'GetAttributes)
          (if (= (strcase (vla-get-TextString a)) (strcase old))
            (progn (vla-put-TextString a new) (setq n (1+ n)))))
        (setq i (1+ i)))))
  (princ (strcat "\n\"" old "\" -> \"" new "\": " (itoa n) " cambio(s)")))

(defun c:CIERRE (/ doc)
  (setq doc (vla-get-ActiveDocument (vlax-get-acad-object)))
  (vla-StartUndoMark doc)
  (ci:fix "MOTOR" "MT-02" 170 90)
  (ci:fix "INTERRUPTOR" "Q3" 170 110)
  (ci:rep "UNIFILAR GENERAL MT" "UNIFILAR GENERAL MT/BT")
  (ci:rep "21/11/2026" "23/11/2026")
  (vla-EndUndoMark doc)
  (vla-Regen doc acAllViewports)
  (princ "\n===== CIERRE TERMINADO =====")
  (princ))

(princ "\nCIERRE cargado. Escribe CIERRE y Enter.")
(princ)
