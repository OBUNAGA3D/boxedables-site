#include <math.h>
#include <stdlib.h>
// v: screen xyz (z = depth, larger nearer), n normals per corner, c color per face
void rast(int nf,const float*v,const float*n,const float*c,int W,int H,float*zb,float*img){
 float L[3]={-.45f,.55f,.70f};float l=sqrtf(L[0]*L[0]+L[1]*L[1]+L[2]*L[2]);for(int i=0;i<3;i++)L[i]/=l;
 for(int f=0;f<nf;f++){const float*a=v+9*f,*b=a+3,*d=a+6;const float*N=n+9*f;const float*C=c+3*f;
  float A=(b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0]);if(fabsf(A)<1e-9)continue;
  int x0=fmaxf(0,floorf(fminf(a[0],fminf(b[0],d[0])))),x1=fminf(W-1,ceilf(fmaxf(a[0],fmaxf(b[0],d[0]))));
  int y0=fmaxf(0,floorf(fminf(a[1],fminf(b[1],d[1])))),y1=fminf(H-1,ceilf(fmaxf(a[1],fmaxf(b[1],d[1]))));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){
   float w1=((x-a[0])*(d[1]-a[1])-(y-a[1])*(d[0]-a[0]))/A,w2=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/A,w0=1-w1-w2;
   if(w0<0||w1<0||w2<0)continue;float z=w0*a[2]+w1*b[2]+w2*d[2];int k=y*W+x;if(z<=zb[k])continue;zb[k]=z;
   float m[3];for(int i=0;i<3;i++)m[i]=w0*N[i]+w1*N[3+i]+w2*N[6+i];float q=sqrtf(m[0]*m[0]+m[1]*m[1]+m[2]*m[2])+1e-9;
   float s=(m[0]*L[0]+m[1]*L[1]+m[2]*L[2])/q;if(s<0)s=0;float e=.42f+.62f*s+.08f*m[1]/q;
   float hz=(L[2]+1),hs=(m[0]*L[0]+m[1]*L[1]+m[2]*hz)/q/sqrtf(L[0]*L[0]+L[1]*L[1]+hz*hz);float sp=hs>0?powf(hs,40)*.12f:0;
   for(int i=0;i<3;i++)img[3*k+i]=fminf(1,C[i]*e+sp);}}}
