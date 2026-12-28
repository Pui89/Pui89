// PUI89 Global SUV — preliminary package envelope study v0.1
// Units: mm. PRELIMINARY STUDY ONLY / NOT FOR MANUFACTURE.
// Source: existing Global Manufacturing Design Brief v1.0.
// Range midpoints are visualization defaults, NOT approved design dimensions.
L_MIN=4800; L_MAX=4950; L=(L_MIN+L_MAX)/2;
W_MIN=1900; W_MAX=1980; W=(W_MIN+W_MAX)/2; // body width, mirrors excluded
H_MIN=1750; H_MAX=1850; H=(H_MIN+H_MAX)/2;
WB_MIN=2850; WB_MAX=2950; WB=(WB_MIN+WB_MAX)/2;
GC_MIN=220; GC_MAX=250; GC=(GC_MIN+GC_MAX)/2;
GVWR_TARGET=2700; PAYLOAD_TARGET=500; // kg, preliminary only; not ratings
T=12;

module outer_envelope_cage(){
  color([0.15,0.35,0.60,0.18]) difference(){
    cube([L,W,H]);
    translate([T,T,T]) cube([L-2*T,W-2*T,H-2*T]);
  }
}
module axle_reference(x){
  // Full-width reference plane. Symmetric axle placement is a visualization aid only;
  // actual front/rear overhang split, track and wheel/tire geometry remain TBD.
  color([0.90,0.55,0.10,0.35]) translate([x-4,0,0]) cube([8,W,H]);
}
module ground_clearance_datum(){
  // Datum sheet only; not an underbody, frame or skid plate.
  color([0.1,0.65,0.3,0.25]) translate([0,0,GC]) cube([L,W,4]);
}
module centerline(){color([0.8,0.1,0.1,0.35]) translate([0,W/2-2,H/2]) cube([L,4,4]);}
outer_envelope_cage();
axle_reference((L-WB)/2);
axle_reference((L+WB)/2);
ground_clearance_datum();
centerline();
// Not modeled: track width, tires, suspension, H-points, seating, engine, HEV motor,
// transmission, HV battery, cooling, crash structure, body surfaces or manufacturing features.
// 700 mm wading is a separate unvalidated target, NOT ground clearance or a safe-crossing instruction.
