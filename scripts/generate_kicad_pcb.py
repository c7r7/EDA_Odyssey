def generate_kicad_pcb(output_path="boards/ai_generated_layout.kicad_pcb"):
    """
    Programmatically generates a KiCAD PCB layout file (.kicad_pcb).
    KiCAD uses S-expressions for its file formats. This script demonstrates
    how an AI can directly construct standardized, open-source PCB designs,
    define stackups, layers, design rules, and write custom trace routing.
    """
    kicad_s_expr = """(kicad_pcb (version 20211014) (generator pcbnew)
  (general
    (thickness 1.6)
  )
  (paper "A4")
  (layers
    (0 "F.Cu" signal)
    (31 "B.Cu" signal)
    (32 "B.Adhes" user)
    (33 "F.Adhes" user)
    (34 "B.Paste" user)
    (35 "F.Paste" user)
    (36 "B.SilkS" user)
    (37 "F.SilkS" user)
    (38 "B.Mask" user)
    (39 "F.Mask" user)
    (40 "Dwgs.User" user)
    (41 "Cmts.User" user)
    (42 "Eco1.User" user)
    (43 "Eco2.User" user)
    (44 "Edge.Cuts" user)
    (45 "Margin" user)
    (46 "B.CrtYd" user)
    (47 "F.CrtYd" user)
    (48 "B.Fab" user)
    (49 "F.Fab" user)
  )
  (setup
    (pad_to_mask_clearance 0.05)
    (pcbplotparams
      (layerselection 0x00010fc_ffffffff)
      (disableapertmacros false)
      (macromidcoordinates false)
      (scaleselection 1)
      (outputformat 1)
      (mirror false)
      (drillshape 1)
      (scaleselection 1)
      (outputformat 1)
    )
  )
  (net 0 "")
  (net 1 "GND")
  (net 2 "VCC")
  (net 3 "DATA")
  (net_class "Default" "This is the default net class."
    (clearance 0.2)
    (trace_width 0.25)
    (via_dia 0.8)
    (via_drill 0.4)
    (microvia_dia 0.3)
    (microvia_drill 0.1)
  )
  
  (segment (start 100 100) (end 120 100) (width 0.25) (layer "F.Cu") (net 1))
  (segment (start 120 100) (end 125 105) (width 0.25) (layer "F.Cu") (net 1))
  
  (segment (start 100 110) (end 115 110) (width 0.5) (layer "B.Cu") (net 2))
  (via (at 115 110) (size 0.8) (drill 0.4) (layers "F.Cu" "B.Cu") (net 2))
)
"""
    
    with open(output_path, "w") as f:
        f.write(kicad_s_expr)
        
    print(f"KiCAD PCB layout successfully generated: {output_path}")

if __name__ == "__main__":
    import os
    # Ensure directory exists if run directly
    os.makedirs(os.path.dirname(os.path.abspath(__file__)) + "/../boards", exist_ok=True)
    out_dir = os.path.join(os.path.dirname(__file__), "..", "boards")
    out_path = os.path.join(out_dir, "ai_generated_layout.kicad_pcb")
    generate_kicad_pcb(out_path)
