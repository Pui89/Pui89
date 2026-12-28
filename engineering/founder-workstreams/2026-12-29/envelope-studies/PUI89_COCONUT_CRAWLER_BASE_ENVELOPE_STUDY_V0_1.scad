// PUI89 Coconut Harvest AI — crawler base and stabilizer envelope study v0.1
// Units: mm. PRELIMINARY STUDY ONLY / NOT FOR MANUFACTURE.
// Source: existing Global Manufacturing Design Brief v1.0.
// Range midpoints are visualization defaults, NOT approved design dimensions.
L_MIN=2400; L_MAX=2800; L=(L_MIN+L_MAX)/2;
W_MIN=1350; W_MAX=1600; W=(W_MIN+W_MAX)/2; // stowed transport envelope width
H_MIN=1650; H_MAX=1950; H=(H_MIN+H_MAX)/2; // stowed transport envelope height
TRACK_MIN=250; TRACK_MAX=350; TRACK=(TRACK_MIN+TRACK_MAX)/2; // contact width per track
GC_MIN=350; GC_MAX=500; GC=(GC_MIN+GC_MAX)/2;
STAB_MIN=2800; STAB_MAX=3600; STAB=(STAB_MIN+STAB_MAX)/2; // deployed width datum only
T=12;
module transport_envelope_cage(){
  color([0.15,0.35,0.60,0.18]) difference(){
    cube([L,W,H]);
    translate([T,T,T]) cube([L-2*T,W-2*T,H-2*T]);
  }
}
module track_contact_reference(y){
  // Thin datum band; track centre spacing, sprockets and idlers are not defined.
  color([0.2,0.2,0.2,0.45]) translate([0,y,0]) cube([L,TRACK,18]);
}
module ground_clearance_datum(){
  color([0.1,0.65,0.3,0.22]) translate([0,0,GC]) cube([L,W,4]);
}
module deployed_stabilizer_width_datum(){
  // A width gauge only. It is NOT an outrigger, support beam or load-bearing structure.
  color([0.9,0.55,0.1,0.45]) translate([L/2-10,(W-STAB)/2,0]) cube([20,STAB,20]);
}
transport_envelope_cage();
track_contact_reference(0);
track_contact_reference(W-TRACK);
ground_clearance_datum();
deployed_stabilizer_width_datum();
// No boom is modeled. Existing brief: 8–12 m first practical reach-sizing study;
// 0–20 m is a later target and 20–30 m is long-term research, not initial machine scope.
// Founder-requested 15 m vs 20 m comparison must be evaluated against orchard measurements.
// 5–7 m orchard spacing is an access context, not a reach specification.
// Not modeled: chassis structure, powertrain, boom sections, joints, actuators, cutter,
// bunch retention, hydraulic/electrical power, soil pads or load-bearing stabilizers.
