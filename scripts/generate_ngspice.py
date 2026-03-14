def generate_ngspice_netlist(output_path="circuits/rc_transient_sim.cir"):
    """
    Programmatically generates an Ngspice/SPICE netlist (.cir or .sp).
    This simulates an automated AI workflow where a circuit simulation
    is dynamically constructed to test an RC filter's transient response.
    Can be loaded directly into standard SPICE simulators (e.g., Ngspice, Qucs-s).
    """
    netlist_content = """* AI Generated RC Transient Response Circuit
* This file can be run with: ngspice rc_transient_sim.cir

* --- Components ---
* Voltage Source: V1 between node 'in' and '0' (GND)
* Produces a 5V step pulse
V1 in 0 PULSE(0 5 1m 1u 1u 10m 20m)

* Resistor: R1 between 'in' and 'out' nodes
R1 in out 1k

* Capacitor: C1 between 'out' and '0' (GND)
C1 out 0 1u

* --- Simulation Commands ---
* Transient analysis: step size 0.1ms, stop time 30ms
.tran 0.1m 30m

* --- Control Block for ngspice (optional, for plotting in CLI) ---
.control
run
* setcolor 0 white
* setcolor 1 black
plot v(in) v(out)
.endc

.end
"""
    
    with open(output_path, "w") as f:
        f.write(netlist_content)
        
    print(f"Ngspice netlist successfully generated: {output_path}")

if __name__ == "__main__":
    import os
    # Ensure directory exists if run directly
    os.makedirs(os.path.dirname(os.path.abspath(__file__)) + "/../circuits", exist_ok=True)
    out_dir = os.path.join(os.path.dirname(__file__), "..", "circuits")
    out_path = os.path.join(out_dir, "rc_transient_sim.cir")
    generate_ngspice_netlist(out_path)
