;;; ============================================================
;;; RELES.lsp  -  Concentradora Andina, CA-E-001_Unifilar
;;; Ajusta el texto de funcion ANSI (50/51, 50N/51N, 87T, 27/59)
;;; para que quepa dentro del circulo de cada bloque RELE y lo centra.
;;; Uso: APPLOAD -> cargar -> escribir RELES + Enter
;;; Ojo: un ATTSYNC posterior sobre RELE devolveria el tamano original.
;;; Un Ctrl+Z deshace todo.
;;; ============================================================
(vl-load-com)

(defun rl:bbox (obj / mn mx)
  (vla-GetBoundingBox obj 'mn 'mx)
  (list (vlax-safearray->list mn) (vlax-safearray->list mx)))

(defun c:RELES (/ doc bdef rad cen ss i blk ip sc cx cy allow atts bb w ratio wf h bc n)
  (setq doc (vla-get-ActiveDocument (vlax-get-acad-object)) rad 0.0 n 0)
  (if (not (tblsearch "BLOCK" "RELE"))
    (princ "\nERROR: no existe el bloque RELE.")
    (progn
      ;; circulo mas grande de la definicion del bloque
      (setq bdef (vla-item (vla-get-Blocks doc) "RELE"))
      (vlax-for o bdef
        (if (and (= (vla-get-ObjectName o) "AcDbCircle") (> (vla-get-Radius o) rad))
          (setq rad (vla-get-Radius o) cen (vlax-get o 'Center))))
      (if (= rad 0.0)
        (princ "\nERROR: el bloque RELE no tiene circulo.")
        (progn
          (vla-StartUndoMark doc)
          (if (setq ss (ssget "_X" '((0 . "INSERT") (2 . "RELE") (66 . 1))))
            (progn
              (setq i 0)
              (while (< i (sslength ss))
                (setq blk   (vlax-ename->vla-object (ssname ss i))
                      ip    (vlax-get blk 'InsertionPoint)
                      sc    (abs (vla-get-XScaleFactor blk))
                      cx    (+ (car ip)  (* sc (car cen)))
                      cy    (+ (cadr ip) (* sc (cadr cen)))
                      allow (* 1.6 rad sc)            ; 80 % del diametro
                      atts  (vlax-invoke blk 'GetAttributes))
                (foreach a atts
                  (if (wcmatch (vla-get-TextString a) "#*")   ; funcion ANSI: empieza con numero
                    (progn
                      (setq bb (rl:bbox a)
                            w  (- (car (cadr bb)) (car (car bb))))
                      (if (> w allow)
                        (progn
                          (setq ratio (/ allow w)
                                wf    (vla-get-ScaleFactor a)
                                h     (vla-get-Height a))
                          (if (>= ratio 0.75)
                            (vla-put-ScaleFactor a (* wf ratio))
                            (progn
                              (vla-put-ScaleFactor a (* wf 0.75))
                              (vla-put-Height a (* h (/ ratio 0.75)))))
                          (setq n (1+ n))))
                      ;; centrar en el circulo
                      (setq bb (rl:bbox a)
                            bc (list (/ (+ (car (car bb)) (car (cadr bb))) 2.0)
                                     (/ (+ (cadr (car bb)) (cadr (cadr bb))) 2.0)
                                     0.0))
                      (vla-Move a (vlax-3d-point bc) (vlax-3d-point (list cx cy 0.0))))))
                (setq i (1+ i)))))
          (vla-EndUndoMark doc)
          (vla-Regen doc acActiveViewport)
          (princ (strcat "\n===== RELES TERMINADO ===== Textos achicados: " (itoa n)))))))
  (princ))

(princ "\nRELES cargado. Escribe RELES y Enter.")
(princ)
