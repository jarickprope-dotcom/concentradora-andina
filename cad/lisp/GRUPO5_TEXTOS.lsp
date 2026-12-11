;;; ============================================================
;;; GRUPO5_TEXTOS.lsp  -  Concentradora Andina, CA-E-001_Unifilar
;;; Grupo 5: 3 textos (altura 3) + tabla de cargas en E-ANOTACION
;;; Uso:  APPLOAD -> cargar -> escribir GRUPO5 + Enter
;;; No duplica textos ni tablas. Un Ctrl+Z deshace todo.
;;; ============================================================
(vl-load-com)

(defun g5:text (ms str x y h lay / obj)
  (if (ssget "_X" (list '(0 . "TEXT") (cons 1 str)))
    0
    (progn
      (setq obj (vla-AddText ms str (vlax-3d-point (list (float x) (float y) 0.0)) h))
      (vla-put-Layer obj lay)
      1)))

(defun c:GRUPO5 (/ doc ms nt tbl data r row c widths)
  (setq doc (vla-get-ActiveDocument (vlax-get-acad-object))
        ms  (vla-get-ModelSpace doc))
  (vla-StartUndoMark doc)
  (vla-Add (vla-get-Layers doc) "E-ANOTACION")

  ;; ---- Textos ----
  (setq nt 0)
  (setq nt (+ nt (g5:text ms "RED 23 kV - 60 Hz - Pcc 250 MVA" 65 248 3.0 "E-ANOTACION")))
  (setq nt (+ nt (g5:text ms "B1 - BARRA MT 4.16 kV"           180 114 3.0 "E-ANOTACION")))
  (setq nt (+ nt (g5:text ms "B2 - BARRA CCM 480 V"             30 44 3.0 "E-ANOTACION")))

  ;; ---- Tabla de cargas ----
  (if (ssget "_X" '((0 . "ACAD_TABLE")))
    (princ "\nYa existe una tabla en el dibujo: no se crea otra.")
    (progn
      (setq data
        '(("MT-01"  "Molino SAG"              "1500" "4160")
          ("MT-02"  "Molino de bolas"         "1500" "4160")
          ("MT-03"  "Bomba de pulpa"          "400"  "4160")
          ("MT-04"  "Bomba de pulpa"          "400"  "4160")
          ("CCM-01" "Motor CCM"               "110"  "480")
          ("CCM-02" "Motor CCM"               "90"   "480")
          ("CCM-03" "Motor CCM"               "55"   "480")
          ("CCM-04" "Motor CCM"               "75"   "480")
          ("CCM-05" "Motor CCM"               "37"   "480")
          ("CCM-06" "Motor CCM"               "75"   "480")
          ("CCM-07" "Motor CCM (stand-by)"    "75"   "480")
          ("CCM-08" "Motor CCM"               "55"   "480")
          ("CCM-09" "Motor CCM"               "45"   "480")
          ("CCM-10" "Motor CCM"               "30"   "480")
          ("CCM-11" "Motor CCM"               "15"   "480")
          ("CCM-12" "Motor CCM"               "22"   "480")
          ("CCM-13" "Motor CCM"               "30"   "480")
          ("CCM-14" "Motor CCM"               "45"   "480")
          ("CCM-15" "Alumbrado y servicios"   "60"   "480")))
      ;; filas: titulo + encabezado + 19 datos = 21 ; 4 columnas
      (setq tbl (vla-AddTable ms (vlax-3d-point '(330.0 245.0 0.0)) 21 4 6.0 25.0))
      (vla-put-RegenerateTableSuppressed tbl :vlax-true)
      (vla-put-Layer tbl "E-ANOTACION")
      (vla-SetTextHeight tbl acTitleRow 3.0)
      (vla-SetTextHeight tbl acHeaderRow 2.5)
      (vla-SetTextHeight tbl acDataRow 2.5)
      (setq widths '(22.0 50.0 18.0 18.0) c 0)
      (foreach w widths (vla-SetColumnWidth tbl c w) (setq c (1+ c)))
      (vla-SetText tbl 0 0 "TABLA DE CARGAS")
      (setq c 0)
      (foreach h '("ID" "Descripcion" "kW" "V") (vla-SetText tbl 1 c h) (setq c (1+ c)))
      (setq r 2)
      (foreach row data
        (setq c 0)
        (foreach v row (vla-SetText tbl r c v) (setq c (1+ c)))
        (setq r (1+ r)))
      (vla-put-RegenerateTableSuppressed tbl :vlax-false)
      (princ "\nTabla de cargas creada (19 filas).")))

  (vla-EndUndoMark doc)
  (vla-Regen doc acActiveViewport)
  (princ "\n===== GRUPO 5 TERMINADO =====")
  (princ (strcat "\nTextos nuevos: " (itoa nt)))
  (princ))

(princ "\nGRUPO5_TEXTOS cargado. Escribe GRUPO5 y Enter.")
(princ)
