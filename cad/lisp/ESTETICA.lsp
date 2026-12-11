;;; ============================================================
;;; ESTETICA.lsp  -  Concentradora Andina, CA-E-001_Unifilar
;;; 1) Baja los textos de MT-01..MT-04 bajo cada motor (libera R6, R7, R8)
;;; 2) Baja el texto STAND-BY debajo del motor CCM-07
;;; Uso: APPLOAD -> cargar -> escribir ESTETICA + Enter
;;; Si se ejecuta dos veces no vuelve a mover nada. Un Ctrl+Z lo deshace.
;;; ============================================================
(vl-load-com)

(defun c:ESTETICA (/ doc ss i blk bx atts idv nm ent obj)
  (setq doc (vla-get-ActiveDocument (vlax-get-acad-object)) nm 0)
  (vla-StartUndoMark doc)

  ;; ---- 1) Textos de motores de MT ----
  (if (setq ss (ssget "_X" '((0 . "INSERT") (2 . "MOTOR") (66 . 1))))
    (progn
      (setq i 0)
      (while (< i (sslength ss))
        (setq blk  (vlax-ename->vla-object (ssname ss i))
              bx   (car (vlax-get blk 'InsertionPoint))
              atts (vlax-invoke blk 'GetAttributes)
              idv  "")
        (foreach a atts
          (if (= (strcase (vla-get-TagString a)) "ID") (setq idv (vla-get-TextString a))))
        ;; solo MT-xx y solo si sus textos siguen a la derecha del motor
        (if (and (wcmatch (strcase idv) "MT-*")
                 (> (car (vlax-get (car atts) 'InsertionPoint)) (+ bx 2.0)))
          (progn
            (foreach a atts
              (vla-Move a (vlax-3d-point '(0.0 0.0 0.0)) (vlax-3d-point '(-13.0 -14.0 0.0))))
            (setq nm (1+ nm))))
        (setq i (1+ i)))))

  ;; ---- 2) Texto STAND-BY ----
  (if (setq ss (ssget "_X" '((0 . "TEXT") (1 . "STAND-BY"))))
    (progn
      (setq obj (vlax-ename->vla-object (ssname ss 0)))
      (if (> (cadr (vlax-get obj 'InsertionPoint)) -5.0)
        (progn
          (vla-Move obj (vlax-3d-point '(0.0 0.0 0.0)) (vlax-3d-point '(0.0 -18.0 0.0)))
          (princ "\nSTAND-BY movido debajo de CCM-07.")))))

  (vla-EndUndoMark doc)
  (vla-Regen doc acActiveViewport)
  (princ (strcat "\n===== ESTETICA TERMINADA ===== Motores MT corregidos: " (itoa nm)))
  (princ))

(princ "\nESTETICA cargado. Escribe ESTETICA y Enter.")
(princ)
