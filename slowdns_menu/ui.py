# Protected module (slowdns_menu.ui) — Script by Foridul
import base64 as _b, hashlib as _h, hmac as _m, sys as _s, zlib as _z

_S = _b.b85decode("7tCW%mcPK~L>E<ah63J_")
_A = _b.b85decode("LCh`xC)I`gd^(OtsFFeb")
_B = _b.b85decode("ErVqWgVG%G;{!cXEjw}m")
_M = _b.b85decode("L!So7sSIke6>bZaLvIO`S6x+l)u*8s>7Fnlz$S(x")
_P = _b.b85decode(
    "CE^>iuq3h=hmGdYe1motjALRv87rCrb3jRGETo)`sLE*^{-<2uk1?kK#M4{bn9HRt!@xTRROl33*1Er!7|GM<a!f{TNU#{|_fLKO"
    ")hAjfi5>+D4ISg{cnw2=nZpBP@?of?+#TrPQi`XK^N|pLOcA8eT0%F^yUSqTeq^V}xv<lJ3WpWStvKzhlV@v&9O1ae=(vp?*i$Kb"
    "<`^v+@Ye&mSbT<r=M;PESdWly5Thjdvy*I7HKdew(Z_$XOwTr-r1h=BS&`<kSF($iD_32xi*8Ib!tRwa%r#Kf#-<a_%QO&v02U;6"
    "+xcQ>e-n}~CAfjbz&YR@MbD9_p$T93WFDAwFz2jYgnOgnr?#56SSno=%T&QX@%${XcHBuu2V6q;>I3fAG)Q1Q_~y`B$-Kl_&S)=N"
    "p9#mryPd|dF86kPJaWHgTU5QLd0!i@%gGS_SuE(32^A}(KT3eOhwwV)H7n#>NzM|1dX9)9_1t-DCsJT670G^x0R-01!q%ua&U_=E"
    "LsY2Dr`<S<r#|oF5t()XT0!3b>J6Sr?S$M{xl+QvWXG4P)(se?!jcNFrgR=*@$wWOFaW~JfR>RXI^kYc9&X2fGd5R+2$EY%Akp@T"
    "N0jIZ*bZ!BW(xP(u`sK=eXBlOKmUvC><mf61ye&RXhqDIdNF%9y=Is|L3De!85ORttCoL~5hqqWi#x}5J&vWHQf5aH;PNWB6(4Rl"
    "wA=3`FSOJ#Q#D3}>G<`>DiCG+1i{Y>R?}K*h?3tLN~5^GwdCi=w+xj#4gp190`I(hU6WF|>6Pzndv&y^E1e{l`X^&Ih)K*X8ED3|"
    ">cmJ3Jvtcv%%acgHhG*z6WC$gKlmx|&M&PJ%!gzL6@gIuaSQa9L|c(0`&_k3%ISGszV&>4dQL}gUvv3u@AYlGbDE~c{V<~XO}Nyc"
    "YFNtyZ4t2Dt&D$Ib*(q`kB1Z;Esaef-t=>-e-urww~G>c7Nkv;-X{FccD1l_t82xhDonjABw1I$JCA{YxVh!jcSD1_Nv*BHFukpV"
    "Xl3B=04S>>-joq%xJt+GEV+(RA(-b^ZdfSo9apq^UAX<CT3qB{G6JL)Bl;b|DP`nCYBE8l(fQI@{HF@36_Wo{j%s{^um1@@C{lcX"
    "^A$Y3Nx6yJ<E+HPGKOjuZZ}6HRXNNG3O0E2x=xl5?NV4blm_~|ERTXio>ZtMA~9?;m|BzZyrnn~EkAe&5Q@6PHwxqLTdIloSmDbC"
    "7}6Dbpt_|?$X4E3b1KLibFEH1H}mfak=g<EG~E!8dN5liY})(=k9LU;4%)vr3}<&&gV2|3xg0*6v*DRGZyoUl!b(Qyc|u#jvhVx$"
    "lZ<&^?qESS=8kR$=%E1Nup3@j6Y`b-5<9rt6jPX%{-;2cK_^kTv>3rG$imlq21eLPSAUV~k;zthKJ@<KA3wLzFz5)0)CwCew?Wi5"
    "%stpb9Dzq6c$}~vAz|)SK&H;EX@C%d9hXzhtkAe9P+jAI>*#RBwAlmHDsel48v2tL%dtyK0oxAL=zg`XX!Sq`)v_dk4Pf2V!d!Y2"
    "gFFNt2@2*C+Lo!)PJHoaDR+?%7+P%jGy$X5mo=Sr+1tuwuYAlSNcqksh<KtQ^I8}rte33%hue@KShvqzb8%i}wYfAzI4>1eI}7o}"
    "CK%6kG95k7lxrS(6&xv<V&a&8XuJoqMc@tsWRvb{>p2mT>2~7aHa8{D7Fp8#s{b9(#ZCO^D(`{!L|#yitCl4r0n04p5$@+@qV0wB"
    "G!EvaY6qDx>NseOf6KfQQ|$pfacW+Ism~eYKskKk6~smi4Vgu4YN7qK@QG-(T?3}fhUiJw>4#$mb(TJ*#ctxZrS|_3pGZ<#-=NG8"
    "1qGtE?B-Vmq{e+Na?;6Fiq*?%Sewdsru_0M+W^%c{hiMf-%PwHw8#rV=7+t}tOhUN8d%y;OcMl&ByA?VH|+{~l1zR<0T!Y#R5M)r"
    "IQ_gtIPDI2mGOeyn&zOqtsB@gjO<9cVIUN+F5{r%Nwbx+gEZO{OUIJLj_w>%OQy_Hqh{!VASH=5!whd75xi~OP)5ee<>s3_BP>!h"
    "WqMd9rH`zc<91h%qfEI`4d-dsCs=8B)8_NOeFpCbbtTjaFr!~}!S?x!fXq2Y)pdGLFT6fJd0NIh49tzGX3M!EJv0DXB0-_(N!Y&*"
    "JE3m6u|Qo99hN78vMo5TE7}ze1UC>8)X(+qiiq_J<Q^DfOf{5oo8n2M{8_UjX9L5NXWdHckY7E0Xz~Ks*49m|8}XpekotU7qZrsz"
    "TCem=rAVG)wCCNIaX%XOgcbap7VpDQIt?rR>EhB`8G!~?JmD%xwEk=}nRkCCyLX|~0~jEzdYw2rzCcPJV<eIp9wA>A8uUi$HkS_%"
    "qxLSPlT-676<o_rF4(qI+8jymLp;8F`!&t*??pA~_w0ij!G7DCXWi7Jn{zFQ+iSts`*Vq`Mg7jXmLI>nXJ3uCqFC;IgfSv|?i<I#"
    "xl(VP>pB<_7|9j137UVU{kh1)S15Q`io@Me9}~=uo2Kka1S=NZyQgt|3AIVN6v);yX*S90tv>iPK)6t&Vn3v>M9QxAri;#W%3ciM"
    "pFX#91y05`+{iwdjahZgBi<tUDa<Y?Ks7Y$rnx4YxJFGJp9OhdPIdOsNfT;57#(Ot<@;5B&6>NXJO-&9jX{46q=U4GD)j$LRvA+s"
    "QIU=y{X!INc8WzpV;8eQEA@xnPc<xGPwR+=Vp@$*BkFZ`HbKYTKy{`T_Eqml`eNh?9dF=$*>HXd=Y9XjVZ-6US6?;6;vc4F#tsuF"
    "t7%*{bkLatCWJRZk=JNVxIF(nVA`OAahw^OU0?+)%NiKz9`qpF$_tgIS`jvp5CN}g5iS*YI4^{*+A~RcL`kJlf~EtqMbtxNsw!bI"
    "WU507(PjMQ2^T1E%HQkY^^j!+A>{_Po5(1G;8y$CaD3MDkC4!3H)0m!L5BlNeHWOYQc>uu*qfj<#d)7G{@>f}>VhkD@i{Z*Mug%7"
    "efC7#XZ-xB&VyMp%A13V<O0oBozaIYMA%sSvdKXvG83o($!b!o{tm#y6UG^SHy(2i`0+|`S}<(<by7f7jGR3j=E@Iv&X(najLoOd"
    "Iq3C3Y_Za-T5^Thz|d{$4?A}(Jb9|5p97Fy0*4Vv734L%+Qhf_{O6dKK{614@nqP3nY@c8Z2kRFE(%4WCOS94rLh=jNO;>1;~G(q"
    "bj&dSEFNO>`a;>|Eg~J>_zYOiPj)tOGhi-~z}r%{jIb@z%GrjvB+;q!c7C_*&i~Ndi|Se69a6TW@rSC#p>P~5Zm53%Ome(JNEv<f"
    "xo|H-bE{ddVmEl<#%%Npd2)z_NX`mNUAPg=`??i>r3Lu4H66Y~p4(1P!`lC~ux~d%gDE{bbK7fV6U-$F$oDIwGuS+uIp+BBJK7$w"
    "{2-c0B@)rl6We@Jp4pCRhjwR+m`ITdcP64~oV*MPZm1GQ)}<G4XYX+pLU|HbAA3sSS>Q1?Gq|#>Ox~e>kJ68YTwcy-i0Mbgf_`sh"
    "iZFvJf3!_Zi2m-G9gQ)1=MxX(>4~-FNa%<D)3+THjibMdcq{A9Vv|*GVeGtA%O0ATAe-b1k^{Vxe^GO}RaE*|DH+weM&r*?B!J)*"
    "Cg^#6JO0~*!Z+Jdo`}B?YW@Z#bsVM0oqp^*MN-O?8>HWNwb*qr3N+T)!j=kw8<_T}1GwuuJ|W+JMwy^h8=G)1WH|YiBI3^)lO&jN"
    "--)x%Dr(8hU_x#w+iG_2st5q^>K0$Eow;>JYJPr6z^vwVSq3#Eh@P7e)k6i}asm)caxW(^>&uA5G^Glex|8M|-4f4vj-^f0vkQvX"
    "ue6l!edVBPDoLZ`Pw#>YUdyC4xy`B>PaCXI@Ml#?KMg|_s{P991WcaPM8e%_EO<ahUD(LtjO~h%*b|Kt?3}T~9wjhn-_I-`8mz+m"
    "jVbM(eo*o>1||Q*Tqw=79Y=ddJ22?0MVdPdHj5H{SWJlk$So=w-RY6U%ZiD?(!=XhVDZ`3#&qsihv)fMC@@`4wd#v<TQc%H9Y9ec"
    "BXItIOPXiL&DO9@-_xMFx!=+0w#x2Yv9QqV)tomGA%z){xIf?m@^QgDlDhanB`P0g9e5X1V9$*G(<Ff5Is9&r&Xv|@FRRm6-00yw"
    ";%_T-7M-x`lcSux_qkx6>>lcYj3JNPjFIKCB=R1u;QM@n%o3ILDb1g7BXW$2I7ki^N6k^l1`%7rqWVCRC(9;M9FfcPiD=@<8nCH>"
    "RQl$q2bBYz6qkPm{INVJM76b>3a*LPuiLQFJ~auSZhtfb9$yu`DRn@Kd1tm5r#MF#+*;t9GHk6R<s>TDVWZ<3!Mq^+ms<cA<Hz`J"
    "O=|RL=%WUG^>i8Z<-xY^Q#U=331kpQPlOWsjP;YaP$GTv^yOP)DQ8~w_mdejie0I!d_x_K9%QU?*UsXvl<J);Qd9-r;7a{H)*UZS"
    "LB8b}-77rs?CRC=$&f^K;4ZwK6kKYu-^I$R1!1x@0bEX@B!NV>hHpa}e#_vrUqc1O(dRKI4In<!T$CjmnW<DQh}p=6FKq)4^OS#!"
    "kp$*n=pHYb0mGokI(zw`U+|$$0ACLr<YGJ^>C*6sK0%*=RI5Y#7=$B>^DaFVxA;O_)=HpWvOXQFt#4?E3Q`a@4c9#tgi#RkSZBvA"
    "Gt8!3Yx_6foJx$^p<K(xv@tG_9HkR&x&L@p{|+KSNp{^$RGz0(<`epea8F0RiZ16DOSNUoE3+)4zg0Ki`_1?bwyx$!!gC;5gg7#m"
    "K;WdVs=8)qjFT2Z?I~NoYu1h?TaS?^E6*3o0#X+P=g)~{0Dz6iqh$bl7HsjEECIxQo6HBjvrJY*#ldCA9^v;B|Fv*eFy6o^NzN5^"
    "alhGiW1zW=Ui6p8JWBo?hj>b=rdip`lbqZ|Wq0{8l-Hl_2jAN-7&VW1k??RO2<ZHCsJe_SqEKlLx@Y?GAaeW2``T-RU#=xjkCGFR"
    "^7U=`q=0wwJYmYOD$IK;{GO$83g+-<-==DcH9^D>C;7;b;|H7;wA{~wu0qJL=-tL-5u)TEm$wIMf599LPO^Dzd%*%RTcTOxrrgIM"
    "i;h}e09>A%CXnwrlvQ$bv>l_3td1I8yHcj|j(_WtHN?>x7&@iru0N&Bus%RTlyx<|rb3bk2MHE&lT94N4UC8QfB%yCNBCYvS#nE)"
    "Wpyiz8cx<h_YZl8I$wOwBtrHegv$yBSK4@WM92GID2^8gW-UCnBRcmfE)=vy`{xA4FqXJy#at1C38<EdmnCsW7(8u=opkz8B+iXD"
    "f062t>31V^6bz|HJ4r`&dM(qQqrGRlJFmo;!AHg^Sh)iu%h|zu{Y>%W(VYb5byo_`d!u+N2u0jV%hO@71M$|{Plo*1tOg!2d9r_c"
    "f&*`dX6G{EV3~h;VN~PM?Ve9}IS=ZDG#_uTgxNEGqvEPcYf}jTXtsChFAK?~dzmymr%QRW4@5CPklXh7Qi0b;Z#^g}LQJ+b0&QPa"
    "<;E-%O;R^NXmpr$^pBfG^3+L6hA?{|{EM;9sKuyu4JN#`LA#jK$j9k?_G8=RXK0>v<r?<zlMCp1$Ej?foU}aq^dL!AQ2am`3phNw"
    ">#*2>)7cbu4ywkQfFKaL{uj`FuVVG+PCp_nJ~7?_o&Xap3pM!R*?f)|!_53ezD4}y?5ac_l_bG0bxD|aebwN)@A{NQ1KkN~mnvD!"
    "V20+2`};B0#t2}67uS@X)Cod|PWNDfq}h58R95*Wm0Z?~RQG-inZAu)T|pn%@hXdAUZ$pa9%Tq1ILEy2&IfxXeQAeRVM-~RyLLT+"
    "jmIryy;IY@aPxe%ROLk8H7!338UXzx|F7ZJQNT>DEp;3g+Al4l6QOj^YqRsRg$h;9#x>i|ZcacLaOkdyHRx<j8atj6v-IeB4z8gY"
    "HM1!iuY5&ZO;v}^Y1xh7d$RcSj`Yck(%VKow<w6n#>2NxR!JqN>8$swi)@A|68)C=<b3i>#5AoSDMvZo(<Afy&e%4F`d?>5GvdfX"
    "IFSu@&8#^^)S3U)0GhDtR~}TgC4V{4tIs2=G!Hkd$8lqlEH$Me4qvdSbILP;D}-pFDLG}2Qx5|UQj;k|(7>%4uE1z0_u343Q%5}0"
    ")FxJ{PFiPI6PyPf4hU*!bJ|_H&ltl?&7$6?U4{HAW6{3>`)X+K-*p{_AJwVTU@}RP{E>;o(zGc>9jjVWEac$tAP<$A=eB0_@s`26"
    "?i46w3thR$Q8JZye+JoXJ*vV*-l4aOjjZA#RPFqrcT~}Ipnnu`;oR_!%Y=&7X;@EE8U|ZD4Nq#>3rLg{OltVNO~>G*wTfOY3@_G1"
    "T0J4aB4Ym<mDnMnt?_lZ0^Yz>HL3YWhu^Ib!qVp-8X>}Hg%y4@^Cec(LNfp!>f}ABUtm4?rLws)?tb$"
)

def _boot():
    _k = _h.pbkdf2_hmac("sha256", _A + b"Script by Foridul" + _B, _S, 20000, dklen=32)
    if not _m.compare_digest(_m.new(_k, _S + _P, _h.sha256).digest(), _M):
        _s.stderr.write("Integrity check failed: unauthorized modification.\n")
        _s.exit(1)
    _ks = bytearray()
    _i = 0
    while len(_ks) < len(_P):
        _ks.extend(_h.sha256(_k + _i.to_bytes(4, "big")).digest())
        _i += 1
    _src = _z.decompress(bytes(_x ^ _y for _x, _y in zip(_P, _ks[:len(_P)]))).decode("utf-8")
    if "Foridul" not in _src:
        _s.stderr.write("Integrity check failed: missing attribution.\n")
        _s.exit(1)
    exec(compile(_src, "<slowdns_menu.ui>", "exec"), globals())

_boot()
del _boot, _S, _A, _B, _M, _P