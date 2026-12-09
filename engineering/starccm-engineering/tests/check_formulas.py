#!/usr/bin/env python3
"""Synthetic algebra, dimensions and sign checks ONLY; no CFD/API/experimental validation."""
import math

def near(a,b,tol=2e-9):
    assert math.isfinite(a) and math.isfinite(b) and abs(a-b)<=tol*max(1.,abs(a),abs(b)), (a,b)

def rotate(v,p):
    c,s=math.cos(p),math.sin(p);return (c*v[0]-s*v[1],s*v[0]+c*v[1])

def solve3(a,b):
    m=[list(x)+[y] for x,y in zip(a,b)]
    for k in range(3):
        pivot=max(range(k,3),key=lambda j:abs(m[j][k]));assert abs(m[pivot][k])>1e-12
        m[k],m[pivot]=m[pivot],m[k];z=m[k][k];m[k]=[v/z for v in m[k]]
        for j in range(3):
            if j!=k:
                z=m[j][k];m[j]=[x-z*y for x,y in zip(m[j],m[k])]
    return [m[k][3] for k in range(3)]

def harmonic(phases,loads,weights=None):
    weights=weights or [1.]*len(phases);x=[[1.,math.sin(p),math.cos(p)] for p in phases]
    return solve3([[sum(w*r[i]*r[j] for r,w in zip(x,weights)) for j in range(3)] for i in range(3)],
                  [sum(w*r[i]*y for r,w,y in zip(x,weights,loads)) for i in range(3)])

def prime(u,v,rho,L):
    U=math.hypot(u,v)
    if U==0:raise ValueError('zero-speed normalization is undefined')
    return U,.5*rho*L*L,.5*rho*L**3

def run_checks():
    passed=[]
    # Independent synthetic values; none represent a measured vessel or a suggested setup.
    rho,L,u,beta=997.,7.3,2.4,.17;v=u*math.tan(beta);U,KF,KN=prime(u,v,rho,L)
    near(math.atan2(v,u),beta);near(U,u/math.cos(beta))
    flow=(-U,0.);body=rotate((-flow[0],-flow[1]),beta)
    near(body[0],u);near(body[1],v);assert U>u
    passed.append('axial_total_speed_and_beta_frame')
    a1,a2,b1,b2=-.064,-.021,.013,-.009
    for vv in [v,-v]:
        speed,kf,kn=prime(u,vv,rho,L);vp=vv/speed
        y=kf*speed**2*(a1*vp+a2*abs(vp)*vp);n=kn*speed**2*(b1*vp+b2*abs(vp)*vp)
        near(y,kf*(a1*speed*vv+a2*abs(vv)*vv));near(n,kn*(b1*speed*vv+b2*abs(vv)*vv))
    for speed in [1.7,3.8]:
        vp=.13;vv=speed*vp;y=KF*speed**2*(a1*vp+a2*abs(vp)*vp)
        near(y,(KF*speed*a1)*vv+(KF*a2)*abs(vv)*vv)
    try:prime(0,0,rho,L)
    except ValueError:pass
    else:raise AssertionError('zero-speed division guard lost')
    eps=1e-5;load_at_fixed_u=lambda vv:KF*(a1*math.hypot(u,vv)*vv+a2*abs(vv)*vv)
    tangent=KF*(a1*(U+v*v/U)+2*a2*abs(v))
    near((load_at_fixed_u(v+eps)-load_at_fixed_u(v-eps))/(2*eps),tangent)
    assert abs(tangent-KF*U*a1)>1.
    passed.append('Prime_I_roundtrip_cross_speed_and_zero_guard')
    # M,L,T exponents: the force/moment normalizers and acceleration scales are dimensionally consistent.
    add=lambda *xs:tuple(sum(x[i] for x in xs) for i in range(3))
    power=lambda x,n:tuple(n*a for a in x)
    density=(1,-3,0);length=(0,1,0);speed=(0,1,-1);force=(1,1,-2);moment=(1,2,-2)
    def near_dim(x,y):assert x==y,(x,y)
    near_dim(add(density,power(length,2),power(speed,2)),force)
    near_dim(add(density,power(length,3),power(speed,2)),moment)
    near_dim(add(length,(0,1,-2),power(speed,-2)),(0,0,0))
    near_dim(add(power(length,2),(0,0,-2),power(speed,-2)),(0,0,0))
    near_dim(add(moment,(0,0,2)),(1,2,0));near_dim(add(moment,(0,0,1)),(1,2,-1))
    passed.append('Prime_I_acceleration_and_dynamic_coefficient_dimensions')
    Qp,Qm=-13.,12.;even=(Qp+Qm)/2;odd=(Qp-Qm)/2
    near(even+odd,Qp);near(even-odd,Qm);assert even!=0
    passed.append('paired_load_even_odd_algebra')
    F=(31.,-17.);N=8.;xg,yg=.7,-.2;uo,vo,r=.8,-.4,.3
    Ng=N-xg*F[1]+yg*F[0];ug,vg=uo-r*yg,vo+r*xg
    near(F[0]*uo+F[1]*vo+N*r,F[0]*ug+F[1]*vg+Ng*r)
    p=.41;Fb=rotate(F,-p);Vb=rotate((uo,vo),-p)
    near(F[0]*uo+F[1]*vo,Fb[0]*Vb[0]+Fb[1]*Vb[1])
    passed.append('moment_shift_and_frame_power_invariance')
    A,w=.12,.71;t=.37;h=1e-5
    psi=lambda z:A*math.sin(w*z);rate=lambda z:A*w*math.cos(w*z)
    near((psi(t+h)-psi(t-h))/(2*h),rate(t))
    near((rate(t+h)-rate(t-h))/(2*h),-A*w*w*math.sin(w*t))
    ramp_phi=lambda z:.2*z*z+.1*z**3;qp=lambda z:.4*z+.3*z*z;ap=lambda z:.4+.6*z
    ramp_psi=lambda z:A*math.sin(ramp_phi(z));ramp_r=lambda z:A*math.cos(ramp_phi(z))*qp(z)
    near((ramp_psi(t+h)-ramp_psi(t-h))/(2*h),ramp_r(t))
    near((ramp_r(t+h)-ramp_r(t-h))/(2*h),A*(-math.sin(ramp_phi(t))*qp(t)**2+math.cos(ramp_phi(t))*ap(t)))
    origin,phi0=2.3,.24;phase=lambda clock:w*(clock-origin)+phi0
    near(phase(7.6),phase(5.2)+w*(7.6-5.2))
    d=lambda z:(.2*math.sin(.4*z),.3*math.cos(.6*z));dd=lambda z:(.08*math.cos(.4*z),-.18*math.sin(.6*z))
    q=(1.1,-.8);point=lambda z:tuple(a+b for a,b in zip(d(z),rotate(q,psi(z))))
    rq=rotate(q,psi(t));velocity=(dd(t)[0]-rate(t)*rq[1],dd(t)[1]+rate(t)*rq[0])
    for k in range(2):near((point(t+h)[k]-point(t-h)[k])/(2*h),velocity[k])
    passed.append('continuous_phase_derivatives_and_ALE_material_point')
    # A rotating open vertical boundary with LAB fluid velocity zero has nonzero relative flow.
    flux=[]
    for rr in [.2,-.2]:
        normal=rotate((0.,1.),p);x=rotate((1.3,.5),p);grid=(-rr*x[1],rr*x[0])
        flux.append(-sum(a*b for a,b in zip(grid,normal)))
    near(flux[0],-flux[1]);assert abs(flux[0])>.1
    passed.append('LAB_zero_not_moving_wall_relative_flux')
    J,damp,dc=3.7,1.9,.4;S=J*A*w*w;C=-damp*A*w;n=1024
    phases=[2*math.pi*i/n for i in range(n)]
    signal=lambda p:dc+S*math.sin(p)+C*math.cos(p)
    fitted=harmonic(phases,[signal(p) for p in phases]);near(fitted[0],dc);near(fitted[1],S);near(fitted[2],C)
    near(-fitted[1]/(A*w*w),-J);near(fitted[2]/(A*w),-damp)
    near(fitted[1]/(A*w*w),J);near(-fitted[2]/(A*w),damp)
    phase_r=math.atan2(-S,C);H=math.hypot(S,C)
    for p0 in [.1,1.8,4.2]:near(signal(p0)-dc,H*math.cos(p0+phase_r))
    passed.append('orthogonal_harmonic_RHS_added_mass_damping_and_phase_signs')
    irregular=[2*math.pi*(i/79)**1.17 for i in range(79)];weights=[.5+(i%7)/11 for i in range(79)]
    fit=harmonic(irregular,[signal(p) for p in irregular],weights)
    for got,expected in zip(fit,[dc,S,C]):near(got,expected)
    passed.append('nonuniform_phase_weighted_fit_algebra')
    full=phases+[2*math.pi];power=[signal(p)*A*w*math.cos(p) for p in full];dt=2*math.pi/w/n
    work=sum(.5*dt*(a+b) for a,b in zip(power,power[1:]));near(work,math.pi*A*C);near(-work,math.pi*damp*A*A*w)
    # Component coefficients and work add; amplitudes need not.
    s1,c1=.3,-.4;s2,c2=-.2,.7
    assert abs(math.hypot(s1+s2,c1+c2)-math.hypot(s1,c1)-math.hypot(s2,c2))>.1
    near(math.pi*A*(c1+c2),math.pi*A*c1+math.pi*A*c2)
    passed.append('complete_cycle_work_and_component_additivity')
    R=A*w;d1,d2=1.2,.8;deff=d1+8*d2*R/(3*math.pi);alternate_d2=.2
    alternate_d1=deff-8*alternate_d2*R/(3*math.pi)
    near(d1+8*d2*R/(3*math.pi),alternate_d1+8*alternate_d2*R/(3*math.pi))
    assert alternate_d1!=d1
    nonlinear=[-d1*R*math.cos(p)-d2*abs(R*math.cos(p))*R*math.cos(p) for p in phases]
    near(-harmonic(phases,nonlinear)[2]/R,deff)
    passed.append('single_amplitude_fundamental_damping_nonuniqueness')
    return passed

if __name__=='__main__':
    checks=run_checks();print(f'PASS SYMBOL/SYNTHETIC ONLY: {len(checks)} algebra/dimension/sign groups. Not CFD, native/API or LLM behavior validation.')
