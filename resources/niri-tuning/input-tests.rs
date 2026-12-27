#[path = "niri-26.04/src/input/win_corner.rs"]
mod win_corner;
#[test]
fn scaled_external_output() {
    let local = |(x,y): (f64,f64)| (x - 1707.,1439.-y.floor());
    let mut count = 0;
    for (p,q,win) in [
        ((1800.,1200.),(1707.,1439.99),true),
        ((1707.,1439.99),(1707.,1439.),true),
        ((1707.,1439.),(1707.,0.),true),
        ((1707.,0.),(1707.,1439.),false)
    ] { win_corner::enter(local(p),local(q),win,||count+=1); }
    assert_eq!(count,1);
}
#[path="niri-26.04/src/input/side_wheel.rs"] mod side_wheel;
use side_wheel::{Direction::*,SideWheel};
fn button(f:bool)->SideWheel<u8>{SideWheel::new("mouse".into(),if f {276}else{275},1,f)}
#[test]fn directions(){
 for (f,up,down) in [(true,Left,Right),(false,Up,Down)]{
 let mut s=button(f);
 assert_eq!(s.scroll(-120.),(up,1));assert_eq!(s.scroll(240.),(down,2));
 assert!(!s.click(1));
 }
}
#[test]fn ordinary_click(){
 for f in [true,false]{let s=button(f);assert!(s.click(1));assert!(!s.click(2));}
}
#[test]fn hi_res(){
 for (f,up,down) in [(true,Left,Right),(false,Up,Down)]{
 let mut s=button(f);
 assert_eq!(s.scroll(-15.),(up,1));assert!(!s.click(1));
 for _ in 0..7 {assert_eq!(s.scroll(-15.),(up,0));}
 assert_eq!(s.scroll(-15.),(up,1));
 assert_eq!(s.scroll(15.),(down,1));
 assert_eq!(s.scroll(105.),(down,0));
 assert_eq!(s.scroll(120.),(down,1));
 }
}
