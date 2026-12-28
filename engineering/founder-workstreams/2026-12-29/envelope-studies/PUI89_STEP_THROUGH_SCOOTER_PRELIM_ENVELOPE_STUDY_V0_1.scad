// PUI89 Step-Through Scooter — preliminary package envelope study v0.1
// Units: mm. PRELIMINARY STUDY ONLY / NOT FOR MANUFACTURE.
// Source: existing Global Manufacturing Design Brief v1.0.
// Range midpoints are visualization defaults, NOT approved design dimensions.
L_MIN=1950; L_MAX=2050; L=(L_MIN+L_MAX)/2;
W_MIN=700; W_MAX=760; W=(W_MIN+W_MAX)/2; // handlebar width
H_MIN=1150; H_MAX=1250; H=(H_MIN+H_MAX)/2;
WB_MIN=1350; WB_MAX=1420; WB=(WB_MIN+WB_MAX)/2;
SEAT_MIN=760; SEAT_MAX=800; SEAT=(SEAT_MIN+SEAT_MAX)/2;
GC_MIN=150; GC_MAX=180; GC=(GC_MIN+GC_MAX)/2;
PAYLOAD_TARGET=150; // kg including rider/passenger/cargo; study target only, not a rating
T=10;
module outer_envelope_cage(){
  color([0.12,0.35,0.62,0.18]) difference(){
    cube([L,W,H]);
    translate([T,T,T]) cube([L-2*T,W-2*T,H-2*T]);
  }
}
module axle_reference(x){
  // Full-width reference plane; actual overhang split, wheel diameter and hardpoints TBD.
  color([0.90,0.55,0.10,0.35]) translate([x-3,0,0]) cube([6,W,H]);
}
module seat_height_datum(){
  // Horizontal datum sheet only; not a seat or rider-contact geometry.
  color([0.1,0.65,0.3,0.22]) translate([0,0,SEAT]) cube([L,W,3]);
}
module ground_clearance_datum(){
  color([0.1,0.3,0.85,0.22]) translate([0,0,GC]) cube([L,W,3]);
}
outer_envelope_cage();
axle_reference((L-WB)/2);
axle_reference((L+WB)/2);
seat_height_datum();
ground_clearance_datum();
// Not modeled: wheels/tyres, frame, engine, motor-generator, transmission, fuel tank,
// battery, suspension, rider ergonomics, brakes, exhaust, guards or manufacturing features.
// Petrol-primary non-plug-in MHEV; rider retains all steering/throttle/brake authority.
// 200 mm water exposure remains an unvalidated target, not a water rating.
