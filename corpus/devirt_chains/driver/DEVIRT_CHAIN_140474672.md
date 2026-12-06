# Devirtualized pseudocode — chain driver_140474672

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140474672` |
| seed | `0x71a43b8b5157b606` |
| insns_emulated | `3984` |
| expected_insns | `1284` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a64` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1227 |
| raw mem_writes | 6583 |
| stmts after lifting | 2692 |
| constant-only writes before fold | 1314 |
| constant-only writes after fold  | 1314 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 742 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a66
```

## CSE common sub-expressions

```
    t1 = concat(v3666, v3667, v3668, v3669, v3670, v3671, v3672, v3833)
    t2 = (v4392 - v4411)
    t3 = (v4427 - v4411)
    t4 = (v4434 - v4421)
    t5 = (v4450 + v4442)
    t6 = (v4421 + v4411)
    t7 = (v4468 + v4460)
    t8 = zext<?>(v4626)
    t9 = zext<?>(v4631)
   t10 = (v4639 >> 0x1d)
   t11 = concat(0x0, ((v4668 == 1) ? 0x1 : 0x0))
   t12 = zext<?>(v4676)
   t13 = (v4685 << 0x1d)
   t14 = (v4632 | v4687)
   t15 = (v4701 >> 0x3a)
   t16 = concat(extract<63:8>(v4677), ((v4715 == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, (((v4668 == 1) ? 0x1 : 0x0) & ((v4715 == 1) ? 0x1 : 0x0)))
   t18 = concat(0x0, ((((v4668 == 1) ? 0x1 : 0x0) & ((v4715 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4703)))
   t19 = (v4694 & v4734)
   t20 = zext<?>(v4744)
   t21 = (v4745 << 0x3a)
   t22 = (v4736 | v4747)
   t23 = (v4761 - v4754)
   t24 = (v4782 + v4754)
   t25 = (v4907 - v4786)
   t26 = (v4805 + v4909)
   t27 = (v4934 - v4786)
   t28 = (v4936 + v4927)
   t29 = (v4786 + v4963)
   t30 = (v4944 - v4963)
   t31 = (v4994 + v4986)
   t32 = (v5531 ^ v5527)
   t33 = (v5533 * v5527)
   t34 = (v5544 >> 0x3c)
   t35 = (v5553 >> 0x20)
   t36 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
   t37 = (v5562 ^ v5540)
   t38 = (v5577 * v5527)
   t39 = (v5590 ^ v5588)
   t40 = (v5592 * v5588)
   t41 = (v5603 >> 0x3c)
   t42 = (v5612 >> 0x20)
   t43 = (v5614 >> (zext<64>(extract<7:0>(v5605)) & 0x3f))
   t44 = (v5621 ^ v5599)
   t45 = (v5628 * v5588)
   t46 = (v5635 ^ v5584)
   t47 = (v5646 + v5639)
   t48 = (v5658 ^ v5656)
   t49 = (v5660 * v5656)
   t50 = (v5671 >> 0x3c)
   t51 = (v5680 >> 0x20)
   t52 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t53 = (v5689 ^ v5667)
   t54 = (v5696 * v5656)
   t55 = (v5703 ^ v5584)
   t56 = (v5716 ^ v5714)
   t57 = (v5718 * v5714)
   t58 = (v5729 >> 0x3c)
   t59 = (v5738 >> 0x20)
   t60 = (v5740 >> (zext<64>(extract<7:0>(v5731)) & 0x3f))
   t61 = (v5754 ^ v5707)
   t62 = (v5747 ^ v5725)
   t63 = (v5763 * v5714)
   t64 = (v5770 ^ v5584)
   t65 = (v5781 ^ v5774)
   t66 = (v5783 | v5756)
   t67 = concat(0x0, ((v5802 == 1) ? 0x1 : 0x0))
   t68 = (v5529 ^ v5806)
   t69 = (v5808 * v5806)
   t70 = (v5819 >> 0x3c)
   t71 = (v5828 >> 0x20)
   t72 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
   t73 = (v5837 ^ v5815)
   t74 = (v5844 * v5806)
   t75 = (v5851 ^ v5584)
   t76 = concat(0x0, ((v5877 == 1) ? 0x1 : 0x0))
   t77 = (v5887 ^ v5883)
   t78 = (v5889 * v5883)
   t79 = (v5900 >> 0x3c)
   t80 = (v5909 >> 0x20)
   t81 = (v5911 >> (zext<64>(extract<7:0>(v5902)) & 0x3f))
   t82 = zext<?>(v5925)
   t83 = (v5918 ^ v5896)
   t84 = (v5944 * v5883)
   t85 = (v5957 ^ v5955)
   t86 = (v5959 * v5955)
   t87 = (v5970 >> 0x3c)
   t88 = (v5979 >> 0x20)
   t89 = (v5981 >> (zext<64>(extract<7:0>(v5972)) & 0x3f))
   t90 = (v5988 ^ v5966)
   t91 = (v5995 * v5955)
   t92 = (v5648 * v5926)
   t93 = (v6032 - v6006)
   t94 = (v6002 ^ v5951)
   t95 = concat(0x0, ((v6061 == 1) ? 0x1 : 0x0))
   t96 = (v6071 ^ v6069)
   t97 = (v6075 * v6069)
   t98 = (v6086 >> 0x3c)
   t99 = (v6095 >> 0x20)
  t100 = (v6097 >> (zext<64>(extract<7:0>(v6088)) & 0x3f))
  t101 = (v6104 ^ v6082)
  t102 = (v6111 * v6069)
  t103 = (v6118 ^ v5951)
  t104 = concat(0x0, ((v6144 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6148)
  t106 = (v6160 ^ v6158)
  t107 = (v6164 * v6158)
  t108 = (v6175 >> 0x3c)
  t109 = (v6184 >> 0x20)
  t110 = (v6186 >> (zext<64>(extract<7:0>(v6177)) & 0x3f))
  t111 = (v6193 ^ v6171)
  t112 = (v6200 * v6158)
  t113 = zext<?>(v6211)
  t114 = concat(extract<63:8>(v6212), (((v6061 == 1) ? 0x1 : 0x0) & ((v6144 == 1) ? 0x1 : 0x0)))
  t115 = concat(extract<63:8>(v6212), ((((v6061 == 1) ? 0x1 : 0x0) & ((v6144 == 1) ? 0x1 : 0x0)) & 0x1))
  t116 = (v6207 ^ v5951)
  t117 = concat(0x0, ((v6250 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6254)
  t119 = (v6266 ^ v6264)
  t120 = (v6268 * v6264)
  t121 = (v6279 >> 0x3c)
  t122 = (v6288 >> 0x20)
  t123 = (v6290 >> (zext<64>(extract<7:0>(v6281)) & 0x3f))
  t124 = (v6297 ^ v6275)
  t125 = (v6304 * v6264)
  t126 = (v6311 ^ v5951)
  t127 = (v6042 + v6006)
  t128 = (v6341 - v6333)
  t129 = (v6351 + v6343)
  t130 = zext<?>(v6362)
  t131 = zext<?>(v6365)
  t132 = (v6353 * v6366)
  t133 = (v6384 + v6333)
  t134 = (v6513 - v6430)
  t135 = concat(extract<63:8>(v6162), 0x0)
  t136 = (v6833 - v6430)
  t137 = (v6835 - v6536)
  t138 = (v6855 ^ v6851)
  t139 = (v6857 * v6851)
  t140 = (v6868 >> 0x3c)
  t141 = (v6877 >> 0x20)
  t142 = (v6879 >> (zext<64>(extract<7:0>(v6870)) & 0x3f))
  t143 = (v6893 + v6843)
  t144 = (v6886 ^ v6864)
  t145 = (v6903 * v6851)
  t146 = (v6916 ^ v6914)
  t147 = (v6918 * v6914)
  t148 = (v6929 >> 0x3c)
  t149 = (v6938 >> 0x20)
  t150 = (v6940 >> (zext<64>(extract<7:0>(v6931)) & 0x3f))
  t151 = (v6947 ^ v6925)
  t152 = (v6954 * v6914)
  t153 = (v7000 + v6430)
  t154 = (v7010 - v7002)
  t155 = (v6961 ^ v6910)
  t156 = concat(0x0, ((v7052 == 1) ? 0x1 : 0x0))
  t157 = (v7062 ^ v7060)
  t158 = (v7064 * v7060)
  t159 = (v7075 >> 0x3c)
  t160 = (v7084 >> 0x20)
  t161 = (v7086 >> (zext<64>(extract<7:0>(v7077)) & 0x3f))
  t162 = (v7093 ^ v7071)
  t163 = (v7100 * v7060)
  t164 = (v7107 ^ v6910)
  t165 = concat(0x0, ((v7133 == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7137)
  t167 = (v7149 ^ v7147)
  t168 = (v7151 * v7147)
  t169 = (v7162 >> 0x3c)
  t170 = (v7171 >> 0x20)
  t171 = (v7173 >> (zext<64>(extract<7:0>(v7164)) & 0x3f))
  t172 = (v7180 ^ v7158)
  t173 = (v7187 * v7147)
  t174 = zext<?>(v7198)
  t175 = concat(extract<63:8>(v7199), (((v7052 == 1) ? 0x1 : 0x0) & ((v7133 == 1) ? 0x1 : 0x0)))
  t176 = concat(extract<63:8>(v7199), ((((v7052 == 1) ? 0x1 : 0x0) & ((v7133 == 1) ? 0x1 : 0x0)) & 0x1))
  t177 = (v7194 ^ v6910)
  t178 = concat(0x0, ((v7237 == 1) ? 0x1 : 0x0))
  t179 = (v6853 ^ v7241)
  t180 = (v7243 * v7241)
  t181 = (v7254 >> 0x3c)
  t182 = (v7263 >> 0x20)
  t183 = (v7265 >> (zext<64>(extract<7:0>(v7256)) & 0x3f))
  t184 = (v7272 ^ v7250)
  t185 = (v7279 * v7241)
  t186 = (v7286 ^ v6910)
  t187 = (v7308 - v6430)
  t188 = (v7310 - v6536)
  t189 = (v7326 - v7033)
  t190 = (v7342 + v7334)
  t191 = (v7002 + v2911)
  t192 = (v7352 + v7033)
  t193 = (v7368 + v7360)
  t194 = zext<?>(v7379)
  t195 = zext<?>(v7382)
  t196 = (v7344 * v7383)
  t197 = (v7370 + v7390)
  t198 = (v7413 * v7415)
  t199 = (v7415 - v7421)
  t200 = (v7431 | v6014)
  t201 = (v7433 | v5926)
  t202 = (v7458 * v7451)
  t203 = (v7421 + v7460)
  t204 = -(v7475)
  t205 = (v7460 + v7495)
  t206 = (v7423 - v7499)
  t207 = (v7417 - v7475)
  t208 = (v7581 - v7495)
  t209 = (v7495 + v7475)
  t210 = (v7619 * v7383)
  t211 = (v7627 + v7646)
  t212 = (v7742 * v7744)
  t213 = (v7744 + v7708)
  t214 = (v7758 * v7750)
  t215 = (v7764 - v7760)
  t216 = (v7750 - v7760)
  t217 = (v7778 - v7774)
  t218 = (v7794 + v7708)
  t219 = (v7796 - v7760)
  t220 = (v7804 - v7774)
  t221 = (v7746 + v7708)
  t222 = (v7820 - v7760)
  t223 = (v7828 - v7774)
  t224 = (v7760 + v7723)
  t225 = (v7844 + v7774)
  t226 = (v7874 - v7890)
  t227 = (v7882 + v7890)
  t228 = (v7894 * v7383)
  t229 = (v7902 + v7910)
  t230 = zext<?>(v7991)
  t231 = concat(extract<63:8>(v7992), (((v6250 == 1) ? 0x1 : 0x0) & v4779))
  t232 = concat(extract<63:8>(v7992), ((((v6250 == 1) ? 0x1 : 0x0) & v4779) & ((v6061 == 1) ? 0x1 : 0x0)))
  t233 = zext<?>(v8009)
  t234 = zext<?>(v8012)
  t235 = zext<?>(v8015)
  t236 = concat(0x0, (((v7237 == 1) ? 0x1 : 0x0) & ((v7052 == 1) ? 0x1 : 0x0)))
  t237 = concat(0x0, ((((v7237 == 1) ? 0x1 : 0x0) & ((v7052 == 1) ? 0x1 : 0x0)) & 0x1))
  t238 = zext<?>(v8040)
  t239 = zext<?>(v8043)
  t240 = zext<?>(v8046)
  t241 = zext<?>(v8054)
  t242 = zext<?>(v8096)
  t243 = zext<?>(v8111)
  t244 = (v8112 * v7946)
  t245 = extract<127:64>((zext<?>(v8112) * 0x8857616faa649112))
  t246 = (v8123 + v4130)
  t247 = ((v8128 + v4149) + zext<?>(v8138))
  t248 = zext<?>(v8180)
  t249 = zext<?>(v8188)
  t250 = (v8203 + v8201)
  t251 = (v8207 * v8205)
  t252 = (v7690 - v8209)
  t253 = (v8205 - v8209)
  t254 = (v8236 - v8221)
  t255 = zext<?>(v8258)
  t256 = zext<?>(v8261)
  t257 = zext<?>(v8269)
  t258 = (v8291 >> 0x1f)
  t259 = zext<?>(v8300)
  t260 = zext<?>(v8303)
  t261 = zext<?>(v8311)
  t262 = zext<?>(v8314)
  t263 = concat(0x0, (((~(v8348) & ~(v8352)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v8366)
  t265 = zext<?>(v8382)
  t266 = zext<?>(v8391)
  t267 = (v8383 << 0x1f)
  t268 = (v8178 >> 0x3e)
  t269 = concat(0x0, extract<7:0>(v8422))
  t270 = concat(extract<63:8>(v8304), 0x0)
  t271 = concat(extract<63:8>(v8539), (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v8554)
  t273 = zext<?>(v8563)
  t274 = concat(extract<63:8>(v8564), ((v8577 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, ((((~(v8348) & ~(v8352)) == 1) ? 0x1 : 0x0) & ((v8577 == 1) ? 0x1 : 0x0)))
  t276 = concat(0x0, (((((~(v8348) & ~(v8352)) == 1) ? 0x1 : 0x0) & ((v8577 == 1) ? 0x1 : 0x0)) | (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0)))
  t277 = concat(0x0, ((((((~(v8348) & ~(v8352)) == 1) ? 0x1 : 0x0) & ((v8577 == 1) ? 0x1 : 0x0)) | (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8422)))
  t278 = concat(0x0, (extract<7:0>(v8422) - ((((((~(v8348) & ~(v8352)) == 1) ? 0x1 : 0x0) & ((v8577 == 1) ? 0x1 : 0x0)) | (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8422))))
  t279 = (v8627 & v8406)
  t280 = zext<?>(v8637)
  t281 = (v8638 << 0x3e)
  t282 = (v8647 - v8209)
  t283 = (v8649 - v8657)
  t284 = (v8629 + v8667)
  t285 = (v8675 + v8640)
  t286 = (v8691 * v3101)
  t287 = (v8693 + v8667)
  t288 = (v8209 + v7723)
  t289 = (v8705 + v8657)
  t290 = (v8697 - v8729)
  t291 = (v8721 + v8729)
  t292 = (v8733 * v8749)
  t293 = (v8741 + v8751)
  t294 = -(v8782)
  t295 = (v8792 * v8794)
  t296 = (v8782 + v8796)
  t297 = (v8808 - v8800)
  t298 = (v8796 + v8820)
  t299 = (v8784 - v8835)
  t300 = (v8851 * v8853)
  t301 = (v8794 * v8861)
  t302 = (v8892 - v8873)
  t303 = (v8869 + v8902)
  t304 = (v8861 - v8917)
  t305 = (v8981 * v5926)
  t306 = (v8987 + v8983)
  t307 = (v8989 * v7433)
  t308 = (v8983 - v8997)
  t309 = (v9009 + v9001)
  t310 = (v9001 - v9019)
  t311 = (v9041 + v9033)
  t312 = -(v8800)
  t313 = (v9068 - v9064)
  t314 = (v9076 - v9084)
  t315 = (v9084 + v8800)
  t316 = (v9094 + v9064)
  t317 = (v9086 * v8749)
  t318 = (v9102 + v9110)
  t319 = -(v9137)
  t320 = (v8855 - v9137)
  t321 = (v9137 + v9155)
  t322 = (v9139 - v9155)
  t323 = (v9147 - v9155)
  t324 = (v9181 + v9205)
  t325 = (v9197 - v9205)
  t326 = (v9219 * v8749)
  t327 = (v9227 + v9211)
  t328 = (v8955 + v7290)
  t329 = (v9266 + v9258)
  t330 = (v9268 * v8749)
  t331 = (v9286 + v9294)
  t332 = (v9317 + v6315)
  t333 = (v9319 * v6366)
  t334 = (v9345 + v9327)
  t335 = (v9372 * v5926)
  t336 = (v9386 + v9378)
  t337 = (v9378 - v9396)
  t338 = (v9408 + v9400)
  t339 = (v9410 * v8749)
  t340 = (v9374 + v9333)
  t341 = (v9422 + v8997)
  t342 = (v9430 + v9019)
  t343 = (v9446 + v9396)
  t344 = (v9454 + v9418)
  t345 = (v9470 + v9462)
  t346 = (v9472 + v7394)
  t347 = zext<?>(v9544)
  t348 = (v9657 * v9655)
  t349 = (v9663 >> 0x20)
  t350 = (v9672 >> 0x3c)
  t351 = (v9665 >> (zext<64>(extract<7:0>(v9674)) & 0x3f))
  t352 = (v9681 ^ v9659)
  t353 = (v9690 * v9655)
  t354 = (v9697 ^ v9651)
  t355 = (v9653 << 0x30)
  t356 = (v9708 | v9547)
  t357 = (v9722 * v9701)
  t358 = -(v9724)
  t359 = (v9740 * v9701)
  t360 = (v9746 ^ v9651)
  t361 = (v9748 ^ v9742)
  t362 = (v9762 * v9701)
  t363 = (v9768 - v9764)
  t364 = extract<63:56>(v2048)
  t365 = extract<55:48>(v2048)
  t366 = extract<47:40>(v2048)
  t367 = extract<39:32>(v2048)
  t368 = extract<31:24>(v2048)
  t369 = extract<23:16>(v2048)
  t370 = extract<15:8>(v2048)
  t371 = extract<63:56>(v2050)
  t372 = extract<55:48>(v2050)
  t373 = extract<47:40>(v2050)
  t374 = extract<39:32>(v2050)
  t375 = extract<31:24>(v2050)
  t376 = extract<23:16>(v2050)
  t377 = extract<15:8>(v2050)
  t378 = extract<63:56>(v2054)
  t379 = extract<55:48>(v2054)
  t380 = extract<47:40>(v2054)
  t381 = extract<39:32>(v2054)
  t382 = extract<31:24>(v2054)
  t383 = extract<23:16>(v2054)
  t384 = extract<15:8>(v2054)
  t385 = extract<63:56>(v2058)
  t386 = extract<55:48>(v2058)
  t387 = extract<47:40>(v2058)
  t388 = extract<39:32>(v2058)
  t389 = extract<31:24>(v2058)
  t390 = extract<23:16>(v2058)
  t391 = extract<15:8>(v2058)
  t392 = extract<63:56>(v2056)
  t393 = extract<55:48>(v2056)
  t394 = extract<47:40>(v2056)
  t395 = extract<39:32>(v2056)
  t396 = extract<31:24>(v2056)
  t397 = extract<23:16>(v2056)
  t398 = extract<15:8>(v2056)
  t399 = extract<63:56>(v2051)
  t400 = extract<55:48>(v2051)
  t401 = extract<47:40>(v2051)
  t402 = extract<39:32>(v2051)
  t403 = extract<31:24>(v2051)
  t404 = extract<23:16>(v2051)
  t405 = extract<15:8>(v2051)
  t406 = extract<63:56>(v2053)
  t407 = extract<55:48>(v2053)
  t408 = extract<47:40>(v2053)
  t409 = extract<39:32>(v2053)
  t410 = extract<31:24>(v2053)
  t411 = extract<23:16>(v2053)
  t412 = extract<15:8>(v2053)
  t413 = extract<63:56>(v2055)
  t414 = extract<55:48>(v2055)
  t415 = extract<47:40>(v2055)
  t416 = extract<39:32>(v2055)
  t417 = extract<31:24>(v2055)
  t418 = extract<23:16>(v2055)
  t419 = extract<15:8>(v2055)
  t420 = extract<63:56>(v2057)
  t421 = extract<55:48>(v2057)
  t422 = extract<47:40>(v2057)
  t423 = extract<39:32>(v2057)
  t424 = extract<31:24>(v2057)
  t425 = extract<23:16>(v2057)
  t426 = extract<15:8>(v2057)
  t427 = extract<63:56>(v2403)
  t428 = extract<55:48>(v2403)
  t429 = extract<47:40>(v2403)
  t430 = extract<39:32>(v2403)
  t431 = extract<31:24>(v2403)
  t432 = extract<23:16>(v2403)
  t433 = extract<15:8>(v2403)
  t434 = extract<63:56>(v2059)
  t435 = extract<55:48>(v2059)
  t436 = extract<47:40>(v2059)
  t437 = extract<39:32>(v2059)
  t438 = extract<31:24>(v2059)
  t439 = extract<23:16>(v2059)
  t440 = extract<15:8>(v2059)
  t441 = extract<63:56>(v2049)
  t442 = extract<55:48>(v2049)
  t443 = extract<47:40>(v2049)
  t444 = extract<39:32>(v2049)
  t445 = extract<31:24>(v2049)
  t446 = extract<23:16>(v2049)
  t447 = extract<15:8>(v2049)
  t448 = extract<63:56>(v2970)
  t449 = extract<55:48>(v2970)
  t450 = extract<47:40>(v2970)
  t451 = extract<39:32>(v2970)
  t452 = extract<31:24>(v2970)
  t453 = extract<23:16>(v2970)
  t454 = extract<15:8>(v2970)
  t455 = extract<63:56>(v3010)
  t456 = extract<55:48>(v3010)
  t457 = extract<47:40>(v3010)
  t458 = extract<39:32>(v3010)
  t459 = extract<31:24>(v3010)
  t460 = extract<23:16>(v3010)
  t461 = extract<15:8>(v3010)
  t462 = extract<63:56>(v3023)
  t463 = extract<55:48>(v3023)
  t464 = extract<47:40>(v3023)
  t465 = extract<39:32>(v3023)
  t466 = extract<31:24>(v3023)
  t467 = extract<23:16>(v3023)
  t468 = extract<15:8>(v3023)
  t469 = extract<63:56>(v3036)
  t470 = extract<55:48>(v3036)
  t471 = extract<47:40>(v3036)
  t472 = extract<39:32>(v3036)
  t473 = extract<31:24>(v3036)
  t474 = extract<23:16>(v3036)
  t475 = extract<15:8>(v3036)
  t476 = extract<63:56>(v3101)
  t477 = extract<55:48>(v3101)
  t478 = extract<47:40>(v3101)
  t479 = extract<39:32>(v3101)
  t480 = extract<31:24>(v3101)
  t481 = extract<23:16>(v3101)
  t482 = extract<15:8>(v3101)
  t483 = extract<63:56>(v3127)
  t484 = extract<55:48>(v3127)
  t485 = extract<47:40>(v3127)
  t486 = extract<39:32>(v3127)
  t487 = extract<31:24>(v3127)
  t488 = extract<23:16>(v3127)
  t489 = extract<15:8>(v3127)
  t490 = extract<63:56>(v3140)
  t491 = extract<55:48>(v3140)
  t492 = extract<47:40>(v3140)
  t493 = extract<39:32>(v3140)
  t494 = extract<31:24>(v3140)
  t495 = extract<23:16>(v3140)
  t496 = extract<15:8>(v3140)
  t497 = extract<63:56>(v3153)
  t498 = extract<55:48>(v3153)
  t499 = extract<47:40>(v3153)
  t500 = extract<39:32>(v3153)
  t501 = extract<31:24>(v3153)
  t502 = extract<23:16>(v3153)
  t503 = extract<15:8>(v3153)
  t504 = extract<63:56>(v3166)
  t505 = extract<55:48>(v3166)
  t506 = extract<47:40>(v3166)
  t507 = extract<39:32>(v3166)
  t508 = extract<31:24>(v3166)
  t509 = extract<23:16>(v3166)
  t510 = extract<15:8>(v3166)
  t511 = extract<63:56>(v3663)
  t512 = extract<55:48>(v3663)
  t513 = extract<47:40>(v3663)
  t514 = extract<39:32>(v3663)
  t515 = extract<31:24>(v3663)
  t516 = extract<23:16>(v3663)
  t517 = extract<15:8>(v3663)
  t518 = extract<63:56>(v4472)
  t519 = extract<55:48>(v4472)
  t520 = extract<47:40>(v4472)
  t521 = extract<39:32>(v4472)
  t522 = extract<31:24>(v4472)
  t523 = extract<23:16>(v4472)
  t524 = extract<15:8>(v4472)
  t525 = extract<31:0>((0x20 + v3974))
  t526 = (v4626 & 0x1fffffff)
  t527 = (v4631 - 0x20)
  t528 = (extract<31:0>(v4652) + extract<31:0>(v4674))
  t529 = (v4676 & 0x1fffffff)
  t530 = ((((v4668 == 1) ? 0x1 : 0x0) & ((v4715 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4703))
  t531 = zext<?>(v4743)
  t532 = extract<63:56>(v4967)
  t533 = extract<55:48>(v4967)
  t534 = extract<47:40>(v4967)
  t535 = extract<39:32>(v4967)
  t536 = extract<31:24>(v4967)
  t537 = extract<23:16>(v4967)
  t538 = extract<15:8>(v4967)
  t539 = (v5855 - v5862)
  t540 = (extract<31:0>(v5881) & extract<31:0>(v5804))
  t541 = extract<63:56>(v5926)
  t542 = extract<55:48>(v5926)
  t543 = extract<47:40>(v5926)
  t544 = extract<39:32>(v5926)
  t545 = extract<31:24>(v5925)
  t546 = extract<23:16>(v5925)
  t547 = extract<15:8>(v5925)
  t548 = (v6046 - v6053)
  t549 = ((v6061 == 1) ? 0x1 : 0x0)
  t550 = (v6122 - v6129)
  t551 = extract<31:0>(v6146)
  t552 = ((v6144 == 1) ? 0x1 : 0x0)
  t553 = extract<31:0>(v6063)
  t554 = (v6228 - v6235)
  t555 = extract<31:0>(v6252)
  t556 = ((v6250 == 1) ? 0x1 : 0x0)
  t557 = extract<63:56>(v6315)
  t558 = extract<55:48>(v6315)
  t559 = extract<47:40>(v6315)
  t560 = extract<39:32>(v6315)
  t561 = extract<31:24>(v6315)
  t562 = extract<23:16>(v6315)
  t563 = extract<15:8>(v6315)
  t564 = ((((v6061 == 1) ? 0x1 : 0x0) & ((v6144 == 1) ? 0x1 : 0x0)) & 0x1)
  t565 = zext<?>(v6361)
  t566 = (v6362 & v6254)
  t567 = extract<63:56>(v6366)
  t568 = extract<55:48>(v6366)
  t569 = extract<47:40>(v6366)
  t570 = extract<39:32>(v6366)
  t571 = extract<31:24>(v6365)
  t572 = extract<23:16>(v6365)
  t573 = extract<15:8>(v6365)
  t574 = (v7037 - v7044)
  t575 = ((v7052 == 1) ? 0x1 : 0x0)
  t576 = (v7111 - v7118)
  t577 = extract<31:0>(v7135)
  t578 = ((v7133 == 1) ? 0x1 : 0x0)
  t579 = extract<31:0>(v7054)
  t580 = (v7215 - v7222)
  t581 = extract<63:56>(v7290)
  t582 = extract<55:48>(v7290)
  t583 = extract<47:40>(v7290)
  t584 = extract<39:32>(v7290)
  t585 = extract<31:24>(v7290)
  t586 = extract<23:16>(v7290)
  t587 = extract<15:8>(v7290)
  t588 = ((((v7052 == 1) ? 0x1 : 0x0) & ((v7133 == 1) ? 0x1 : 0x0)) & 0x1)
  t589 = zext<?>(v7378)
  t590 = (v7379 & extract<31:0>(v7239))
  t591 = extract<63:56>(v7394)
  t592 = extract<55:48>(v7394)
  t593 = extract<47:40>(v7394)
  t594 = extract<39:32>(v7394)
  t595 = extract<31:24>(v7394)
  t596 = extract<23:16>(v7394)
  t597 = extract<15:8>(v7394)
  t598 = extract<63:56>(v7433)
  t599 = extract<55:48>(v7433)
  t600 = extract<47:40>(v7433)
  t601 = extract<39:32>(v7433)
  t602 = extract<31:24>(v7433)
  t603 = extract<23:16>(v7433)
  t604 = extract<15:8>(v7433)
  t605 = extract<63:56>(v7451)
  t606 = extract<55:48>(v7451)
  t607 = extract<47:40>(v7451)
  t608 = extract<39:32>(v7451)
  t609 = extract<31:24>(v7451)
  t610 = extract<23:16>(v7451)
  t611 = extract<15:8>(v7451)
  t612 = extract<63:56>(v7383)
  t613 = extract<55:48>(v7383)
  t614 = extract<47:40>(v7383)
  t615 = extract<39:32>(v7383)
  t616 = extract<31:24>(v7382)
  t617 = extract<23:16>(v7382)
  t618 = extract<15:8>(v7382)
  t619 = extract<63:56>(v7650)
  t620 = extract<55:48>(v7650)
  t621 = extract<47:40>(v7650)
  t622 = extract<39:32>(v7650)
  t623 = extract<31:24>(v7650)
  t624 = extract<23:16>(v7650)
  t625 = extract<15:8>(v7650)
  t626 = ((((v6250 == 1) ? 0x1 : 0x0) & v4779) & ((v6061 == 1) ? 0x1 : 0x0))
  t627 = zext<?>(v8008)
  t628 = (v8012 & v8009)
  t629 = ((((v7237 == 1) ? 0x1 : 0x0) & ((v7052 == 1) ? 0x1 : 0x0)) & 0x1)
  t630 = zext<?>(v8039)
  t631 = (v8043 & v8040)
  t632 = (v8046 | v8015)
  t633 = (0x1 | v5925)
  t634 = (v8096 | v8054)
  t635 = extract<63:56>(v8136)
  t636 = extract<55:48>(v8136)
  t637 = extract<47:40>(v8136)
  t638 = extract<39:32>(v8136)
  t639 = extract<31:24>(v8136)
  t640 = extract<23:16>(v8136)
  t641 = extract<15:8>(v8136)
  t642 = extract<63:56>(v8155)
  t643 = extract<55:48>(v8155)
  t644 = extract<47:40>(v8155)
  t645 = extract<39:32>(v8155)
  t646 = extract<31:24>(v8155)
  t647 = extract<23:16>(v8155)
  t648 = extract<15:8>(v8155)
  t649 = extract<31:0>(v8178)
  t650 = extract<63:56>(v8221)
  t651 = extract<55:48>(v8221)
  t652 = extract<47:40>(v8221)
  t653 = extract<39:32>(v8221)
  t654 = extract<31:24>(v8221)
  t655 = extract<23:16>(v8221)
  t656 = extract<15:8>(v8221)
  t657 = (v8258 & 0x7fffffff)
  t658 = (v8188 & 0x7fffffff)
  t659 = extract<31:0>(v8293)
  t660 = (v8300 & 0x7fffffff)
  t661 = -(v8269)
  t662 = (v8311 & 0x7fffffff)
  t663 = -(extract<31:0>(v8354))
  t664 = (0x7fffffff & v8382)
  t665 = (v8391 - v8366)
  t666 = extract<63:56>(v8489)
  t667 = extract<55:48>(v8489)
  t668 = extract<47:40>(v8489)
  t669 = extract<39:32>(v8489)
  t670 = extract<31:24>(v8489)
  t671 = extract<23:16>(v8489)
  t672 = extract<15:8>(v8489)
  t673 = extract<63:56>(v8502)
  t674 = extract<55:48>(v8502)
  t675 = extract<47:40>(v8502)
  t676 = extract<39:32>(v8502)
  t677 = extract<31:24>(v8502)
  t678 = extract<23:16>(v8502)
  t679 = extract<15:8>(v8502)
  t680 = extract<63:56>(v7914)
  t681 = extract<55:48>(v7914)
  t682 = extract<47:40>(v7914)
  t683 = extract<39:32>(v7914)
  t684 = extract<31:24>(v7914)
  t685 = extract<23:16>(v7914)
  t686 = extract<15:8>(v7914)
  t687 = extract<63:56>(v8526)
  t688 = extract<55:48>(v8526)
  t689 = extract<47:40>(v8526)
  t690 = extract<39:32>(v8526)
  t691 = extract<31:24>(v8526)
  t692 = extract<23:16>(v8526)
  t693 = extract<15:8>(v8526)
  t694 = extract<63:56>(v8539)
  t695 = extract<55:48>(v8539)
  t696 = extract<47:40>(v8539)
  t697 = extract<39:32>(v8539)
  t698 = extract<31:24>(v8539)
  t699 = extract<23:16>(v8539)
  t700 = extract<15:8>(v8539)
  t701 = (v8314 + extract<31:0>(v8354))
  t702 = -(v8554)
  t703 = (v8563 & 0x7fffffff)
  t704 = (extract<7:0>(v8422) - ((((((~(v8348) & ~(v8352)) == 1) ? 0x1 : 0x0) & ((v8577 == 1) ? 0x1 : 0x0)) | (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8422)))
  t705 = zext<?>(v8636)
  t706 = extract<63:56>(v8755)
  t707 = extract<55:48>(v8755)
  t708 = extract<47:40>(v8755)
  t709 = extract<39:32>(v8755)
  t710 = extract<31:24>(v8755)
  t711 = extract<23:16>(v8755)
  t712 = extract<15:8>(v8755)
  t713 = extract<63:56>(v8820)
  t714 = extract<55:48>(v8820)
  t715 = extract<47:40>(v8820)
  t716 = extract<39:32>(v8820)
  t717 = extract<31:24>(v8820)
  t718 = extract<23:16>(v8820)
  t719 = extract<15:8>(v8820)
  t720 = extract<63:56>(v8873)
  t721 = extract<55:48>(v8873)
  t722 = extract<47:40>(v8873)
  t723 = extract<39:32>(v8873)
  t724 = extract<31:24>(v8873)
  t725 = extract<23:16>(v8873)
  t726 = extract<15:8>(v8873)
  t727 = extract<63:56>(v8902)
  t728 = extract<55:48>(v8902)
  t729 = extract<47:40>(v8902)
  t730 = extract<39:32>(v8902)
  t731 = extract<31:24>(v8902)
  t732 = extract<23:16>(v8902)
  t733 = extract<15:8>(v8902)
  t734 = extract<63:56>(v9114)
  t735 = extract<55:48>(v9114)
  t736 = extract<47:40>(v9114)
  t737 = extract<39:32>(v9114)
  t738 = extract<31:24>(v9114)
  t739 = extract<23:16>(v9114)
  t740 = extract<15:8>(v9114)
  t741 = extract<63:56>(v9231)
  t742 = extract<55:48>(v9231)
  t743 = extract<47:40>(v9231)
  t744 = extract<39:32>(v9231)
  t745 = extract<31:24>(v9231)
  t746 = extract<23:16>(v9231)
  t747 = extract<15:8>(v9231)
  t748 = extract<63:56>(v9298)
  t749 = extract<55:48>(v9298)
  t750 = extract<47:40>(v9298)
  t751 = extract<39:32>(v9298)
  t752 = extract<31:24>(v9298)
  t753 = extract<23:16>(v9298)
  t754 = extract<15:8>(v9298)
  t755 = extract<63:56>(v9353)
  t756 = extract<55:48>(v9353)
  t757 = extract<47:40>(v9353)
  t758 = extract<39:32>(v9353)
  t759 = extract<31:24>(v9353)
  t760 = extract<23:16>(v9353)
  t761 = extract<15:8>(v9353)
  t762 = concat(v8529, v8530, v8531, v8532, v8533, v8534, v8535, v8536, v8542, v8543, v8544, v8545, v8546, v8547, v8548, v8549)
  t763 = extract<63:56>(v9528)
  t764 = extract<55:48>(v9528)
  t765 = extract<47:40>(v9528)
  t766 = extract<39:32>(v9528)
  t767 = extract<31:24>(v9528)
  t768 = extract<23:16>(v9528)
  t769 = extract<15:8>(v9528)
  t770 = extract<63:56>(v9536)
  t771 = extract<55:48>(v9536)
  t772 = extract<47:40>(v9536)
  t773 = extract<39:32>(v9536)
  t774 = extract<31:24>(v9536)
  t775 = extract<23:16>(v9536)
  t776 = extract<15:8>(v9536)
  t777 = extract<63:56>(v9569)
  t778 = extract<55:48>(v9569)
  t779 = extract<47:40>(v9569)
  t780 = extract<39:32>(v9569)
  t781 = extract<31:24>(v9569)
  t782 = extract<23:16>(v9569)
  t783 = extract<15:8>(v9569)
  t784 = extract<63:56>(v9567)
  t785 = extract<55:48>(v9567)
  t786 = extract<47:40>(v9567)
  t787 = extract<39:32>(v9567)
  t788 = extract<31:24>(v9567)
  t789 = extract<23:16>(v9567)
  t790 = extract<15:8>(v9567)
  t791 = extract<7:0>(v9715)
  t792 = (0x2 * extract<7:0>(v9715))
  t793 = (0x3 * extract<7:0>(v9715))
  t794 = (0x4 * extract<7:0>(v9715))
  t795 = (0x5 * extract<7:0>(v9715))
  t796 = (0x6 * extract<7:0>(v9715))
  t797 = (0x7 * extract<7:0>(v9715))
  t798 = (0x8 * extract<7:0>(v9715))
  t799 = (0x9 * extract<7:0>(v9715))
  t800 = (0xa * extract<7:0>(v9715))
  t801 = (0xb * extract<7:0>(v9715))
  t802 = (0xc * extract<7:0>(v9715))
  t803 = (0xd * extract<7:0>(v9715))
  t804 = (0xe * extract<7:0>(v9715))
  t805 = (0xf * extract<7:0>(v9715))
  t806 = (0x10 * extract<7:0>(v9715))
  t807 = (0x11 * extract<7:0>(v9715))
  t808 = (0x12 * extract<7:0>(v9715))
  t809 = (0x13 * extract<7:0>(v9715))
  t810 = (0x14 * extract<7:0>(v9715))
  t811 = (0x15 * extract<7:0>(v9715))
  t812 = (0x16 * extract<7:0>(v9715))
  t813 = (0x17 * extract<7:0>(v9715))
  t814 = (0x18 * extract<7:0>(v9715))
  t815 = (0x19 * extract<7:0>(v9715))
  t816 = (0x1a * extract<7:0>(v9715))
  t817 = (0x1b * extract<7:0>(v9715))
  t818 = (0x1c * extract<7:0>(v9715))
  t819 = (0x1d * extract<7:0>(v9715))
  t820 = (0x1e * extract<7:0>(v9715))
  t821 = (0x1f * extract<7:0>(v9715))
  t822 = (0x20 * extract<7:0>(v9715))
  t823 = (0x21 * extract<7:0>(v9715))
  t824 = (0x22 * extract<7:0>(v9715))
  t825 = (0x23 * extract<7:0>(v9715))
  t826 = (0x24 * extract<7:0>(v9715))
  t827 = (0x25 * extract<7:0>(v9715))
  t828 = (0x26 * extract<7:0>(v9715))
  t829 = (0x27 * extract<7:0>(v9715))
  t830 = (0x28 * extract<7:0>(v9715))
  t831 = (0x29 * extract<7:0>(v9715))
  t832 = (0x2a * extract<7:0>(v9715))
  t833 = (0x2b * extract<7:0>(v9715))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141b21aba: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140918e2f: mov rbp, rsp
    rbp = v2770;

    // 0x140918e4f: mov r11, r14
    r11 = v2792;

    // 0x140918e75: mov rax, r14
    rax = v2792;

    // 0x140918e84: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140918ea3: or r8, rax
    r8 = v2935;

    // 0x140918ea6: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140918ec2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140918ed2: mov rcx, rdx
    rcx = v2983;

    // 0x140918ed8: imul rcx, r10
    rcx = v2987;

    // 0x140918ee0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140918eec: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140918ef8: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140918f04: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140918f10: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x140918f3d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140918f4c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140918f58: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140918f64: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140918f70: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140918f7c: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140918fa2: mov r12, r15
    r12 = v3179;

    // 0x140918fb5: mov rcx, r12
    rcx = v3229;

    // 0x140918fbc: or rax, rcx
    rax = v3185;

    // 0x140918fde: or rax, rcx
    rax = v3293;

    // 0x140918fe4: imul rdx, r10
    rdx = v3307;

    // 0x140919001: mov r15, rdi
    r15 = v3319;

    // 0x14091902d: mov r13, rdi
    r13 = v3319;

    // 0x14091907d: mov rax, rbx
    rax = v3505;

    // 0x140919083: imul rax, r10
    rax = v3509;

    // 0x1409190ab: mov rdx, rax
    rdx = v3564;

    // 0x1409190e6: mov rax, rbx
    rax = v3505;

    // 0x1409190ec: imul rax, r10
    rax = v3651;

    // 0x1409190f0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3127;

    // 0x14091911b: mov rsi, rcx
    rsi = v3714;

    // 0x14091915a: mov rcx, rbx
    rcx = v3505;

    // 0x140919160: imul rcx, r10
    rcx = v3803;

    // 0x140919170: mov rax, rbx
    rax = v3505;

    // 0x140919176: imul rax, r10
    rax = v3838;

    // 0x14091917a: mov rax, qword ptr [rax + r14]
    rax = t1;

    // 0x140919194: mov rdx, r11
    rdx = v3889;

    // 0x1409191b7: or rax, rcx
    rax = v3946;

    // 0x1409191ba: mov rcx, rbx
    rcx = v3505;

    // 0x1409191c0: imul rcx, r10
    rcx = v3962;

    // 0x1409191c4: mov r12, qword ptr [rcx + rax]
    r12 = t1;

    // 0x1409191c8: mov rax, qword ptr [rbp - 0x18]
    rax = v2995;

    // 0x1409191cc: mov rax, qword ptr [rax + r8]
    rax = t1;

    // 0x1409191dd: mov r13, qword ptr [rbp - 0x20]
    r13 = v3049;

    // 0x1409191e4: mov rdx, rbx
    rdx = v3991;

    // 0x1409191f7: imul rsi, r10
    rsi = v4011;

    // 0x14091921c: mov rcx, rbx
    rcx = v3991;

    // 0x14091922f: imul rdx, r10
    rdx = v4073;

    // 0x140919298: mov rdx, rbx
    rdx = v3991;

    // 0x1409192ab: imul rax, r10
    rax = v4216;

    // 0x1409192af: mov r15, r10
    r15 = v2968;

    // 0x1409192e6: imul rdx, r11
    rdx = v4276;

    // 0x140919324: imul rsi, r10
    rsi = v4334;

    // 0x14091934d: mov r8, qword ptr [rbp - 0x68]
    r8 = v3140;

    // 0x140919351: sub rcx, r8
    rcx = t2;

    // 0x140919354: imul rcx, r11
    rcx = v4413;

    // 0x140919365: sub rdx, r8
    rdx = t3;

    // 0x140919368: sub rdx, rcx
    rdx = t4;

    // 0x140919375: add rsi, rdx
    rsi = t5;

    // 0x140919378: add rcx, r8
    rcx = t6;

    // 0x14091937b: imul rsi, r10
    rsi = v4452;

    // 0x14091937f: add rsi, rcx
    rsi = t7;

    // 0x14091939d: mov rcx, rbx
    rcx = v3991;

    // 0x1409193bd: mov r14, r9
    r14 = v2949;

    // 0x1409193c0: mov r8, qword ptr [rbp - 0x88]
    r8 = v3062;

    // 0x1409193c7: mov rsi, r8
    rsi = v4533;

    // 0x1409193d0: imul rdx, r15
    rdx = v4514;

    // 0x1409193ed: imul rcx, r10
    rcx = v4575;

    // 0x140919406: lea eax, [r12 + 0x20]
    rax = t8;

    // 0x140919410: and eax, edx
    rax = t9;

    // 0x140919412: mov rdx, r12
    rdx = v3974;

    // 0x14091941c: shr rdx, 0x1d
    rdx = t10;

    // 0x140919425: setb cl
    rcx = t11;

    // 0x140919428: add edx, ecx
    rdx = t12;

    // 0x14091942a: mov rsi, rdx
    rsi = v4677;

    // 0x14091942d: shl rsi, 0x1d
    rsi = t13;

    // 0x140919431: or rax, rsi
    rax = t14;

    // 0x140919434: mov rsi, r12
    rsi = v3974;

    // 0x140919437: shr rsi, 0x3a
    rsi = t15;

    // 0x140919441: sete dl
    rdx = t16;

    // 0x140919444: and cl, dl
    rcx = t17;

    // 0x140919446: add cl, sil
    rcx = t18;

    // 0x140919453: and rax, rdx
    rax = t19;

    // 0x140919456: movzx ecx, cl
    rcx = t20;

    // 0x140919459: shl rcx, 0x3a
    rcx = t21;

    // 0x14091945d: or rax, rcx
    rax = t22;

    // 0x140919467: sub r9, rax
    r9 = t23;

    // 0x140919471: imul r9, r15
    r9 = v4763;

    // 0x140919475: add r9, rax
    r9 = t24;

    // 0x1409194af: imul rdx, r15
    rdx = v4832;

    // 0x1409194c6: mov r15, rdx
    r15 = v4844;

    // 0x1409194e0: mov rbx, r13
    rbx = v3989;

    // 0x1409194e3: sub rbx, r9
    rbx = t25;

    // 0x1409194e6: add rax, rbx
    rax = t26;

    // 0x1409194f6: mov rdx, r8
    rdx = v4533;

    // 0x1409194f9: sub rdx, r9
    rdx = t27;

    // 0x1409194fc: add rdx, rcx
    rdx = t28;

    // 0x140919503: imul rax, r11
    rax = v4917;

    // 0x140919507: add r9, rax
    r9 = t29;

    // 0x14091950e: sub rdx, rax
    rdx = t30;

    // 0x14091951b: add r9, rdx
    r9 = t31;

    // 0x14091952b: imul rcx, r11
    rcx = v5006;

    // 0x140919542: imul rdx, r10
    rdx = v5028;

    // 0x140919552: mov rax, qword ptr [rbp - 0x80]
    rax = v3114;

    // 0x140919556: mov r13, rax
    r13 = v5069;

    // 0x14091955c: mov r12, rax
    r12 = v5069;

    // 0x14091956d: mov rcx, rdi
    rcx = v5096;

    // 0x14091957b: mov rdx, r15
    rdx = v5109;

    // 0x140919589: add rdx, r11
    rdx = v5122;

    // 0x14091958c: mov r14, rdx
    r14 = v5126;

    // 0x14091958f: add rdx, rcx
    rdx = v5102;

    // 0x1409195af: add rbx, rbx
    rbx = v5162;

    // 0x1409195bc: add rdx, rcx
    rdx = v5177;

    // 0x1409195bf: mov r8, rdx
    r8 = v5179;

    // 0x1409195c2: sub rdx, rbx
    rdx = v5179;

    // 0x1409195f2: mov r12, r10
    r12 = v4305;

    // 0x1409195fc: imul r9, r10
    r9 = v4996;

    // 0x14091960d: mov r10, rsi
    r10 = v5153;

    // 0x14091964a: mov rax, qword ptr [rbp - 0x20]
    rax = v4967;

    // 0x140919664: mov rax, r10
    rax = v5425;

    // 0x140919667: mov rdx, rcx
    rdx = v5408;

    // 0x140919671: sub rax, rcx
    rax = v5443;

    // 0x140919674: imul rax, qword ptr [rbp - 0x18]
    rax = v5458;

    // 0x140919683: mov r15, qword ptr [rbp - 0x28]
    r15 = v4531;

    // 0x140919691: sub rcx, rdx
    rcx = v5481;

    // 0x1409196a4: add rax, rdx
    rax = v5466;

    // 0x1409196a7: imul rsi, r12
    rsi = v5507;

    // 0x1409196b5: mov r10, qword ptr [rbp - 0x30]
    r10 = v3036;

    // 0x1409196b9: mov r8, r10
    r8 = v5529;

    // 0x1409196bc: xor r8, rdi
    r8 = t32;

    // 0x1409196bf: imul r8, rdi
    r8 = t33;

    // 0x1409196c3: mov rcx, r8
    rcx = v5540;

    // 0x1409196c6: shr rcx, 0x3c
    rcx = t34;

    // 0x1409196ca: mov rdx, r8
    rdx = v5540;

    // 0x1409196cd: shr rdx, 0x20
    rdx = t35;

    // 0x1409196d1: shr rdx, cl
    rdx = t36;

    // 0x1409196d7: xor rdx, r8
    rdx = t37;

    // 0x1409196da: imul rdx, rdi
    rdx = t38;

    // 0x1409196e8: mov rdi, r10
    rdi = v5529;

    // 0x1409196eb: xor rdi, rax
    rdi = t39;

    // 0x1409196ee: imul rdi, rax
    rdi = t40;

    // 0x1409196f2: mov rcx, rdi
    rcx = v5599;

    // 0x1409196f5: shr rcx, 0x3c
    rcx = t41;

    // 0x1409196f9: mov r8, rdi
    r8 = v5599;

    // 0x1409196fc: shr r8, 0x20
    r8 = t42;

    // 0x140919700: shr r8, cl
    r8 = t43;

    // 0x140919703: xor r8, rdi
    r8 = t44;

    // 0x140919706: imul r8, rax
    r8 = t45;

    // 0x14091970a: xor r8, rdx
    r8 = t46;

    // 0x140919717: add rax, r8
    rax = t47;

    // 0x140919724: mov r9, r10
    r9 = v5529;

    // 0x140919727: xor r9, r8
    r9 = t48;

    // 0x14091972a: imul r9, r8
    r9 = t49;

    // 0x14091972e: mov rcx, r9
    rcx = v5667;

    // 0x140919731: shr rcx, 0x3c
    rcx = t50;

    // 0x140919735: mov rdi, r9
    rdi = v5667;

    // 0x140919738: shr rdi, 0x20
    rdi = t51;

    // 0x14091973c: shr rdi, cl
    rdi = t52;

    // 0x14091973f: xor rdi, r9
    rdi = t53;

    // 0x140919742: imul rdi, r8
    rdi = t54;

    // 0x140919746: xor rdi, rdx
    rdi = t55;

    // 0x140919753: mov r9, r10
    r9 = v5529;

    // 0x140919756: xor r9, r8
    r9 = t56;

    // 0x140919759: imul r9, r8
    r9 = t57;

    // 0x14091975d: mov rcx, r9
    rcx = v5725;

    // 0x140919760: shr rcx, 0x3c
    rcx = t58;

    // 0x140919764: mov r11, r9
    r11 = v5725;

    // 0x140919767: shr r11, 0x20
    r11 = t59;

    // 0x14091976b: shr r11, cl
    r11 = t60;

    // 0x140919778: xor rcx, rdi
    rcx = t61;

    // 0x14091977b: xor r11, r9
    r11 = t62;

    // 0x14091977e: imul r11, r8
    r11 = t63;

    // 0x140919782: xor r11, rdx
    r11 = t64;

    // 0x14091978f: xor rdi, r11
    rdi = t65;

    // 0x140919795: or rdi, rcx
    rdi = t66;

    // 0x140919798: sete r8b
    r8 = t67;

    // 0x1409197a6: xor r10, rdi
    r10 = t68;

    // 0x1409197a9: imul r10, rdi
    r10 = t69;

    // 0x1409197ad: mov rcx, r10
    rcx = v5815;

    // 0x1409197b0: shr rcx, 0x3c
    rcx = t70;

    // 0x1409197b4: mov r9, r10
    r9 = v5815;

    // 0x1409197b7: shr r9, 0x20
    r9 = t71;

    // 0x1409197bb: shr r9, cl
    r9 = t72;

    // 0x1409197be: xor r9, r10
    r9 = t73;

    // 0x1409197c1: imul r9, rdi
    r9 = t74;

    // 0x1409197c5: xor r9, rdx
    r9 = t75;

    // 0x1409197d7: sete dl
    rdx = t76;

    // 0x1409197da: mov r10, rdx
    r10 = v5879;

    // 0x1409197e7: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3166;

    // 0x1409197ee: mov r9, r11
    r9 = v5885;

    // 0x1409197f1: xor r9, rdx
    r9 = t77;

    // 0x1409197f4: imul r9, rdx
    r9 = t78;

    // 0x1409197f8: mov rcx, r9
    rcx = v5896;

    // 0x1409197fb: shr rcx, 0x3c
    rcx = t79;

    // 0x1409197ff: mov rdi, r9
    rdi = v5896;

    // 0x140919802: shr rdi, 0x20
    rdi = t80;

    // 0x140919806: shr rdi, cl
    rdi = t81;

    // 0x140919809: and r10d, r8d
    r10 = t82;

    // 0x140919810: xor rdi, r9
    rdi = t83;

    // 0x140919813: imul rdi, rdx
    rdi = t84;

    // 0x140919821: mov r8, r11
    r8 = v5885;

    // 0x140919824: xor r8, rdx
    r8 = t85;

    // 0x140919827: imul r8, rdx
    r8 = t86;

    // 0x14091982b: mov rcx, r8
    rcx = v5966;

    // 0x14091982e: shr rcx, 0x3c
    rcx = t87;

    // 0x140919832: mov r9, r8
    r9 = v5966;

    // 0x140919835: shr r9, 0x20
    r9 = t88;

    // 0x140919839: shr r9, cl
    r9 = t89;

    // 0x14091983c: xor r9, r8
    r9 = t90;

    // 0x14091983f: imul r9, rdx
    r9 = t91;

    // 0x140919843: imul rax, r10
    rax = t92;

    // 0x14091984a: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4228;

    // 0x140919862: sub rdx, rax
    rdx = t93;

    // 0x140919865: imul rdx, rcx
    rdx = v6034;

    // 0x140919869: xor r9, rdi
    r9 = t94;

    // 0x140919879: sete r12b
    r12 = t95;

    // 0x14091988b: mov r9, r11
    r9 = v5885;

    // 0x14091988e: mov rbx, r11
    rbx = v5885;

    // 0x140919891: xor r9, r8
    r9 = t96;

    // 0x140919894: imul r9, r8
    r9 = t97;

    // 0x140919898: mov rcx, r9
    rcx = v6082;

    // 0x14091989b: shr rcx, 0x3c
    rcx = t98;

    // 0x14091989f: mov r11, r9
    r11 = v6082;

    // 0x1409198a2: shr r11, 0x20
    r11 = t99;

    // 0x1409198a6: shr r11, cl
    r11 = t100;

    // 0x1409198a9: xor r11, r9
    r11 = t101;

    // 0x1409198ac: imul r11, r8
    r11 = t102;

    // 0x1409198b0: xor r11, rdi
    r11 = t103;

    // 0x1409198c3: sete r8b
    r8 = t104;

    // 0x1409198c7: mov r13d, r8d
    r13 = t105;

    // 0x1409198db: mov r9, rbx
    r9 = v6073;

    // 0x1409198de: mov r14, rbx
    r14 = v6073;

    // 0x1409198e1: xor r9, r8
    r9 = t106;

    // 0x1409198e4: imul r9, r8
    r9 = t107;

    // 0x1409198e8: mov rcx, r9
    rcx = v6171;

    // 0x1409198eb: shr rcx, 0x3c
    rcx = t108;

    // 0x1409198ef: mov r11, r9
    r11 = v6171;

    // 0x1409198f2: shr r11, 0x20
    r11 = t109;

    // 0x1409198f6: shr r11, cl
    r11 = t110;

    // 0x1409198f9: xor r11, r9
    r11 = t111;

    // 0x1409198fc: imul r11, r8
    r11 = t112;

    // 0x140919900: mov ebx, r12d
    rbx = t113;

    // 0x140919903: and bl, r13b
    rbx = t114;

    // 0x140919906: and bl, r10b
    rbx = t115;

    // 0x140919909: xor r11, rdi
    r11 = t116;

    // 0x14091991c: sete r8b
    r8 = t117;

    // 0x140919920: mov r11d, r8d
    r11 = t118;

    // 0x140919934: mov r9, r14
    r9 = v6162;

    // 0x140919937: xor r9, r8
    r9 = t119;

    // 0x14091993a: imul r9, r8
    r9 = t120;

    // 0x14091993e: mov rcx, r9
    rcx = v6275;

    // 0x140919941: shr rcx, 0x3c
    rcx = t121;

    // 0x140919945: mov r10, r9
    r10 = v6275;

    // 0x140919948: shr r10, 0x20
    r10 = t122;

    // 0x14091994c: shr r10, cl
    r10 = t123;

    // 0x14091994f: xor r10, r9
    r10 = t124;

    // 0x140919952: imul r10, r8
    r10 = t125;

    // 0x140919956: xor r10, rdi
    r10 = t126;

    // 0x140919960: add rdx, rax
    rdx = t127;

    // 0x140919963: mov rax, r10
    rax = v6315;

    // 0x140919966: sub rax, rdx
    rax = t128;

    // 0x140919973: add r13, rax
    r13 = t129;

    // 0x140919976: movzx eax, bl
    rax = t130;

    // 0x140919979: and eax, r11d
    rax = t131;

    // 0x140919983: imul r13, rax
    r13 = t132;

    // 0x140919991: mov r10, qword ptr [rbp - 0x80]
    r10 = v3114;

    // 0x140919995: mov r8, r10
    r8 = v6390;

    // 0x140919998: xor r8, rax
    r8 = v6388;

    // 0x14091999f: mov rcx, r8
    rcx = v6401;

    // 0x1409199a6: mov r9, r8
    r9 = v6401;

    // 0x1409199b0: add r13, rdx
    r13 = t133;

    // 0x1409199c4: mov r8, r10
    r8 = v6390;

    // 0x1409199c7: mov rdi, r10
    rdi = v6390;

    // 0x1409199ca: xor r8, rdx
    r8 = v6449;

    // 0x1409199d1: mov rcx, r8
    rcx = v6462;

    // 0x1409199d8: mov rax, r8
    rax = v6462;

    // 0x1409199ec: mov r10, qword ptr [rbp - 0x18]
    r10 = v4247;

    // 0x1409199fd: sub r8, r13
    r8 = t134;

    // 0x140919a07: imul r8, rcx
    r8 = v6515;

    // 0x140919a32: mov r9, rdi
    r9 = v6453;

    // 0x140919a35: xor r9, rdx
    r9 = v6575;

    // 0x140919a3c: mov rcx, r9
    rcx = v6586;

    // 0x140919a43: mov r11, r9
    r11 = v6586;

    // 0x140919a64: sete r14b
    r14 = t135;

    // 0x140919a76: mov r9, rdi
    r9 = v6453;

    // 0x140919a79: xor r9, rdx
    r9 = v6649;

    // 0x140919a80: mov rcx, r9
    rcx = v6660;

    // 0x140919a87: mov r11, r9
    r11 = v6660;

    // 0x140919ac5: mov r11, rdi
    r11 = v6453;

    // 0x140919ac8: xor r11, r9
    r11 = v6749;

    // 0x140919acf: mov rcx, r11
    rcx = v6760;

    // 0x140919ad6: mov rdi, r11
    rdi = v6760;

    // 0x140919aea: mov r10, qword ptr [rbp - 0x38]
    r10 = v5048;

    // 0x140919b03: mov rax, rdi
    rax = v6815;

    // 0x140919b06: sub rax, r13
    rax = t136;

    // 0x140919b09: sub rax, r8
    rax = t137;

    // 0x140919b16: mov r12, qword ptr [rbp - 0x60]
    r12 = v3153;

    // 0x140919b1a: mov r11, r12
    r11 = v6853;

    // 0x140919b1d: xor r11, r10
    r11 = t138;

    // 0x140919b20: imul r11, r10
    r11 = t139;

    // 0x140919b24: mov rcx, r11
    rcx = v6864;

    // 0x140919b27: shr rcx, 0x3c
    rcx = t140;

    // 0x140919b2b: mov r9, r11
    r9 = v6864;

    // 0x140919b2e: shr r9, 0x20
    r9 = t141;

    // 0x140919b32: shr r9, cl
    r9 = t142;

    // 0x140919b3f: add rdi, rax
    rdi = t143;

    // 0x140919b42: xor r9, r11
    r9 = t144;

    // 0x140919b45: imul r9, r10
    r9 = t145;

    // 0x140919b53: mov r10, r12
    r10 = v6853;

    // 0x140919b56: xor r10, rax
    r10 = t146;

    // 0x140919b59: imul r10, rax
    r10 = t147;

    // 0x140919b5d: mov rcx, r10
    rcx = v6925;

    // 0x140919b60: shr rcx, 0x3c
    rcx = t148;

    // 0x140919b64: mov r14, r10
    r14 = v6925;

    // 0x140919b67: shr r14, 0x20
    r14 = t149;

    // 0x140919b6b: shr r14, cl
    r14 = t150;

    // 0x140919b6e: xor r14, r10
    r14 = t151;

    // 0x140919b71: imul r14, rax
    r14 = t152;

    // 0x140919b88: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4305;

    // 0x140919b92: lea r10, [r8 + rdi]
    r10 = v6536;

    // 0x140919b96: add r10, r13
    r10 = t153;

    // 0x140919ba3: sub r11, r10
    r11 = t154;

    // 0x140919bad: imul r11, rax
    r11 = v7012;

    // 0x140919bb1: xor r14, r9
    r14 = t155;

    // 0x140919bc1: sete bl
    rbx = t156;

    // 0x140919bd1: mov rdx, r12
    rdx = v6853;

    // 0x140919bd4: xor rdx, rax
    rdx = t157;

    // 0x140919bd7: imul rdx, rax
    rdx = t158;

    // 0x140919bdb: mov rcx, rdx
    rcx = v7071;

    // 0x140919bde: shr rcx, 0x3c
    rcx = t159;

    // 0x140919be2: mov r14, rdx
    r14 = v7071;

    // 0x140919be5: shr r14, 0x20
    r14 = t160;

    // 0x140919be9: shr r14, cl
    r14 = t161;

    // 0x140919bec: xor r14, rdx
    r14 = t162;

    // 0x140919bef: imul r14, rax
    r14 = t163;

    // 0x140919bf3: xor r14, r9
    r14 = t164;

    // 0x140919c05: sete cl
    rcx = t165;

    // 0x140919c08: mov edx, ecx
    rdx = t166;

    // 0x140919c1a: mov r14, r12
    r14 = v6853;

    // 0x140919c1d: xor r14, rax
    r14 = t167;

    // 0x140919c20: imul r14, rax
    r14 = t168;

    // 0x140919c24: mov rcx, r14
    rcx = v7158;

    // 0x140919c27: shr rcx, 0x3c
    rcx = t169;

    // 0x140919c2b: mov r15, r14
    r15 = v7158;

    // 0x140919c2e: shr r15, 0x20
    r15 = t170;

    // 0x140919c32: shr r15, cl
    r15 = t171;

    // 0x140919c35: xor r15, r14
    r15 = t172;

    // 0x140919c38: imul r15, rax
    r15 = t173;

    // 0x140919c3c: mov r14d, ebx
    r14 = t174;

    // 0x140919c3f: and r14b, dl
    r14 = t175;

    // 0x140919c42: and r14b, sil
    r14 = t176;

    // 0x140919c45: xor r15, r9
    r15 = t177;

    // 0x140919c57: sete dl
    rdx = t178;

    // 0x140919c64: xor r12, r15
    r12 = t179;

    // 0x140919c67: imul r12, r15
    r12 = t180;

    // 0x140919c6b: mov rcx, r12
    rcx = v7250;

    // 0x140919c6e: shr rcx, 0x3c
    rcx = t181;

    // 0x140919c72: mov rsi, r12
    rsi = v7250;

    // 0x140919c75: shr rsi, 0x20
    rsi = t182;

    // 0x140919c79: shr rsi, cl
    rsi = t183;

    // 0x140919c7c: xor rsi, r12
    rsi = t184;

    // 0x140919c7f: imul rsi, r15
    rsi = t185;

    // 0x140919c83: xor rsi, r9
    rsi = t186;

    // 0x140919c8d: mov rcx, rsi
    rcx = v7290;

    // 0x140919c90: sub rcx, r13
    rcx = t187;

    // 0x140919c93: sub rcx, r8
    rcx = t188;

    // 0x140919c96: sub rcx, rdi
    rcx = v7318;

    // 0x140919c99: sub rcx, r11
    rcx = t189;

    // 0x140919ca6: add rsi, rcx
    rsi = t190;

    // 0x140919ca9: add r10, qword ptr [rbp - 0x90]
    r10 = t191;

    // 0x140919cb0: add r10, r11
    r10 = t192;

    // 0x140919cbd: add rcx, r10
    rcx = t193;

    // 0x140919cc0: movzx r11d, r14b
    r11 = t194;

    // 0x140919cc4: and r11d, edx
    r11 = t195;

    // 0x140919cc7: imul rsi, r11
    rsi = t196;

    // 0x140919ccb: add rcx, rsi
    rcx = t197;

    // 0x140919cdc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2970;

    // 0x140919ce0: imul rsi, rdi
    rsi = t198;

    // 0x140919ce4: mov r9, qword ptr [rbp - 0x48]
    r9 = v3850;

    // 0x140919ce8: sub rdi, r9
    rdi = t199;

    // 0x140919ceb: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6366;

    // 0x140919cf2: or rbx, qword ptr [rbp - 0x58]
    rbx = t200;

    // 0x140919cfd: or rbx, qword ptr [rbp - 0x30]
    rbx = t201;

    // 0x140919d01: mov rcx, rdi
    rcx = v7423;

    // 0x140919d04: imul rcx, rbx
    rcx = t202;

    // 0x140919d0c: add r9, rcx
    r9 = t203;

    // 0x140919d0f: mov rax, qword ptr [rbp - 0xd8]
    rax = v5408;

    // 0x140919d16: sub rax, r9
    rax = t204;

    // 0x140919d19: mov r15, qword ptr [rbp - 0x78]
    r15 = v6523;

    // 0x140919d1d: imul rax, r15
    rax = v7485;

    // 0x140919d21: add rcx, rax
    rcx = t205;

    // 0x140919d24: sub rdi, rcx
    rdi = t206;

    // 0x140919d27: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6967;

    // 0x140919d32: mov r10, qword ptr [rbp - 0x28]
    r10 = v4531;

    // 0x140919d3f: mov r8, qword ptr [rbp - 0x10]
    r8 = v4613;

    // 0x140919d46: sub r8, r9
    r8 = t204;

    // 0x140919d49: sub r8, rdi
    r8 = v7549;

    // 0x140919d4f: sub rsi, r9
    rsi = t207;

    // 0x140919d52: sub rsi, rdi
    rsi = v7573;

    // 0x140919d55: sub rsi, rax
    rsi = t208;

    // 0x140919d58: add rax, r9
    rax = t209;

    // 0x140919d5b: add rax, rdi
    rax = v7597;

    // 0x140919d5e: mov r12, qword ptr [rbp - 0x38]
    r12 = v7020;

    // 0x140919d66: sub rsi, r8
    rsi = v7589;

    // 0x140919d69: add rax, r8
    rax = v7605;

    // 0x140919d73: imul rsi, r11
    rsi = t210;

    // 0x140919d77: add rax, rsi
    rax = t211;

    // 0x140919d8e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4372;

    // 0x140919daf: mov r14, rsi
    r14 = v7700;

    // 0x140919dd1: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3010;

    // 0x140919dd8: imul rcx, rsi
    rcx = t212;

    // 0x140919ddc: add rsi, r14
    rsi = t213;

    // 0x140919ddf: mov r10, rbx
    r10 = v7451;

    // 0x140919de2: imul r10, rsi
    r10 = t214;

    // 0x140919de6: mov rdi, r9
    rdi = v7690;

    // 0x140919de9: sub rdi, r10
    rdi = t215;

    // 0x140919dec: imul rdi, r15
    rdi = v7766;

    // 0x140919df0: sub rsi, r10
    rsi = t216;

    // 0x140919df3: sub rsi, rdi
    rsi = t217;

    // 0x140919df6: mov r8, qword ptr [rbp - 0x68]
    r8 = v3140;

    // 0x140919dfa: add r8, r14
    r8 = t218;

    // 0x140919dfd: sub r8, r10
    r8 = t219;

    // 0x140919e00: sub r8, rdi
    r8 = t220;

    // 0x140919e03: add rcx, r14
    rcx = t221;

    // 0x140919e06: sub rcx, r10
    rcx = t222;

    // 0x140919e09: sub rcx, rdi
    rcx = t223;

    // 0x140919e0c: add r10, rax
    r10 = t224;

    // 0x140919e0f: add r10, rdi
    r10 = t225;

    // 0x140919e16: mov r14, r13
    r14 = v7515;

    // 0x140919e19: sub r8, rsi
    r8 = v7812;

    // 0x140919e1c: sub rcx, rsi
    rcx = v7836;

    // 0x140919e1f: add r10, rsi
    r10 = v7852;

    // 0x140919e22: imul r8, r12
    r8 = v7866;

    // 0x140919e26: sub rcx, r8
    rcx = t226;

    // 0x140919e29: add r10, r8
    r10 = t227;

    // 0x140919e2c: imul rcx, r11
    rcx = t228;

    // 0x140919e30: add r10, rcx
    r10 = t229;

    // 0x140919e33: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3088;

    // 0x140919e4b: mov r8, qword ptr [rbp - 0x150]
    r8 = v3075;

    // 0x140919e6f: mov r15, qword ptr [rbp - 0x18]
    r15 = v4247;

    // 0x140919e82: mov esi, dword ptr [rbp - 0xa0]
    rsi = t230;

    // 0x140919e88: and sil, byte ptr [rbp - 0xc0]
    rsi = t231;

    // 0x140919e8f: and sil, byte ptr [rbp - 3]
    rsi = t232;

    // 0x140919e93: movzx esi, sil
    rsi = t233;

    // 0x140919e97: mov edi, dword ptr [rbp - 0xa4]
    rdi = t234;

    // 0x140919e9d: and edi, esi
    rdi = t235;

    // 0x140919e9f: and dl, byte ptr [rbp - 1]
    rdx = t236;

    // 0x140919ea2: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4305;

    // 0x140919ea9: and dl, sil
    rdx = t237;

    // 0x140919eac: movzx eax, dl
    rax = t238;

    // 0x140919eaf: mov edx, dword ptr [rbp - 0x94]
    rdx = t239;

    // 0x140919eb5: and edx, eax
    rdx = t240;

    // 0x140919eb7: or edx, edi
    rdx = t241;

    // 0x140919ebb: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4531;

    // 0x140919ecb: or eax, dword ptr [rbp - 0x30]
    rax = t242;

    // 0x140919ece: or eax, ebx
    rax = t242;

    // 0x140919ed0: or eax, edx
    rax = t243;

    // 0x140919ed6: mul rcx
    rax = t244;
    rdx = t245;

    // 0x140919ed9: add rdx, r8
    rdx = v8124;

    // 0x140919edc: add rax, qword ptr [rbp - 0x128]
    rax = t246;

    // 0x140919ee7: adc rdx, qword ptr [rbp - 0x130]
    rdx = t247;

    // 0x140919ef2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4613;

    // 0x140919ef8: mov r13, qword ptr [rbp - 0x158]
    r13 = v3023;

    // 0x140919eff: or eax, r13d
    rax = t248;

    // 0x140919f02: lea r11d, [rdi + r13]
    r11 = t249;

    // 0x140919f06: mov ecx, r11d
    rcx = t249;

    // 0x140919f0c: mov rax, qword ptr [rbp - 0xe8]
    rax = v3101;

    // 0x140919f13: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7700;

    // 0x140919f17: lea r15, [rdx + rax]
    r15 = t250;

    // 0x140919f1b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7451;

    // 0x140919f1f: imul rbx, r15
    rbx = t251;

    // 0x140919f23: sub r9, rbx
    r9 = t252;

    // 0x140919f26: imul r9, qword ptr [rbp - 0x78]
    r9 = v8213;

    // 0x140919f2f: sub r15, rbx
    r15 = t253;

    // 0x140919f32: sub r15, r9
    r15 = t254;

    // 0x140919f3f: mov edx, r13d
    rdx = t255;

    // 0x140919f42: and edx, r8d
    rdx = t256;

    // 0x140919f45: and ecx, r8d
    rcx = t257;

    // 0x140919f4f: mov rax, r13
    rax = v8178;

    // 0x140919f52: shr rax, 0x1f
    rax = t258;

    // 0x140919f56: mov r12d, eax
    r12 = t259;

    // 0x140919f59: and r12d, r8d
    r12 = t260;

    // 0x140919f5c: lea r14d, [rdi + rax]
    r14 = t261;

    // 0x140919f60: or eax, edi
    rax = t262;

    // 0x140919f6f: seta dl
    rdx = t263;

    // 0x140919f72: add r14d, esi
    r14 = t261;

    // 0x140919f75: mov r9d, r14d
    r9 = t261;

    // 0x140919f78: and r9d, r8d
    r9 = t264;

    // 0x140919f7e: sub r14d, edx
    r14 = t265;

    // 0x140919f81: and r8d, r14d
    r8 = t266;

    // 0x140919f84: shl r14, 0x1f
    r14 = t267;

    // 0x140919f88: or r11, r14
    r11 = v8399;

    // 0x140919f8b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4613;

    // 0x140919f93: shr r13, 0x3e
    r13 = t268;

    // 0x140919f9a: or r14b, r13b
    r14 = t269;

    // 0x140919fa0: seta r12b
    r12 = t270;

    // 0x140919fb9: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x140919fc0: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7394;

    // 0x140919fc8: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v7650;

    // 0x140919fd9: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8155;

    // 0x140919fe5: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8136;

    // 0x140919ff1: seta dil
    rdi = t271;

    // 0x140919ff5: add eax, edx
    rax = t272;

    // 0x140919ff7: neg eax
    rax = t273;

    // 0x140919ffe: sete al
    rax = t274;

    // 0x14091a001: add cl, r13b
    rcx = t269;

    // 0x14091a004: add cl, sil
    rcx = t269;

    // 0x14091a007: and dl, al
    rdx = t275;

    // 0x14091a009: or dl, dil
    rdx = t276;

    // 0x14091a00c: add dl, r14b
    rdx = t277;

    // 0x14091a00f: sub cl, dl
    rcx = t278;

    // 0x14091a01b: and rax, r11
    rax = t279;

    // 0x14091a01e: movzx ecx, cl
    rcx = t280;

    // 0x14091a021: shl rcx, 0x3e
    rcx = t281;

    // 0x14091a025: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7700;

    // 0x14091a029: sub rdx, rbx
    rdx = t282;

    // 0x14091a02c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8221;

    // 0x14091a030: sub rdx, rsi
    rdx = t283;

    // 0x14091a033: sub rdx, r15
    rdx = v8659;

    // 0x14091a036: add rax, rdx
    rax = t284;

    // 0x14091a039: add rax, rcx
    rax = t285;

    // 0x14091a046: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t286;

    // 0x14091a04e: add rcx, rdx
    rcx = t287;

    // 0x14091a051: add rbx, qword ptr [rbp - 0x70]
    rbx = t288;

    // 0x14091a055: add rbx, rsi
    rbx = t289;

    // 0x14091a058: add rbx, r15
    rbx = v8713;

    // 0x14091a05b: imul rax, qword ptr [rbp - 0x38]
    rax = v8683;

    // 0x14091a060: sub rcx, rax
    rcx = t290;

    // 0x14091a063: add rbx, rax
    rbx = t291;

    // 0x14091a066: mov r9, qword ptr [rbp - 0xf0]
    r9 = v7383;

    // 0x14091a06d: imul rcx, r9
    rcx = t292;

    // 0x14091a071: add rbx, rcx
    rbx = t293;

    // 0x14091a086: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3114;

    // 0x14091a08e: mov r10, qword ptr [rbp - 0x138]
    r10 = v3974;

    // 0x14091a095: sub rcx, r10
    rcx = t294;

    // 0x14091a098: mov rdx, rcx
    rdx = v8784;

    // 0x14091a09b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7451;

    // 0x14091a09f: imul rdx, rsi
    rdx = t295;

    // 0x14091a0a3: add r10, rdx
    r10 = t296;

    // 0x14091a0a6: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5425;

    // 0x14091a0aa: sub rdi, r10
    rdi = t297;

    // 0x14091a0ad: mov r14, qword ptr [rbp - 0x78]
    r14 = v6523;

    // 0x14091a0b1: imul rdi, r14
    rdi = v8810;

    // 0x14091a0b9: add rdx, rdi
    rdx = t298;

    // 0x14091a0bc: sub rcx, rdx
    rcx = t299;

    // 0x14091a0c9: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3166;

    // 0x14091a0d0: imul rdx, rdi
    rdx = t300;

    // 0x14091a0d4: mov r11, qword ptr [rbp - 0x10]
    r11 = v4613;

    // 0x14091a0d8: sub rdi, r11
    rdi = v8853;

    // 0x14091a0db: imul rsi, rdi
    rsi = t301;

    // 0x14091a0df: add r11, rsi
    r11 = v8869;

    // 0x14091a0e6: mov r8, qword ptr [rbp - 0x40]
    r8 = v4392;

    // 0x14091a0ea: sub r8, r11
    r8 = t302;

    // 0x14091a0ed: imul r8, r14
    r8 = v8894;

    // 0x14091a0f5: add rsi, r8
    rsi = t303;

    // 0x14091a0f8: sub rdi, rsi
    rdi = t304;

    // 0x14091a10d: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2911;

    // 0x14091a135: imul r11, qword ptr [rbp - 0x30]
    r11 = t305;

    // 0x14091a144: add r13, r11
    r13 = t306;

    // 0x14091a147: imul r13, qword ptr [rbp - 0x100]
    r13 = t307;

    // 0x14091a14f: sub r11, r13
    r11 = t308;

    // 0x14091a15c: add r12, r11
    r12 = t309;

    // 0x14091a15f: imul r12, r14
    r12 = v9011;

    // 0x14091a163: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6967;

    // 0x14091a172: sub r11, r12
    r11 = t310;

    // 0x14091a17f: add r15, r11
    r15 = t311;

    // 0x14091a186: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7020;

    // 0x14091a18a: or r14, rsi
    r14 = v9055;

    // 0x14091a18d: imul rcx, r14
    rcx = v8843;

    // 0x14091a191: sub rax, r10
    rax = t312;

    // 0x14091a194: sub rax, rcx
    rax = t313;

    // 0x14091a197: mov r14, qword ptr [rbp - 0x20]
    r14 = v8820;

    // 0x14091a19b: sub rax, r14
    rax = t314;

    // 0x14091a19e: add r14, r10
    r14 = t315;

    // 0x14091a1a1: add r14, rcx
    r14 = t316;

    // 0x14091a1a4: imul rax, r9
    rax = t317;

    // 0x14091a1a8: add r14, rax
    r14 = t318;

    // 0x14091a1ab: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2673;

    // 0x14091a1b9: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5408;

    // 0x14091a1c0: mov rax, qword ptr [rbp - 0x10]
    rax = v8873;

    // 0x14091a1c4: sub rcx, rax
    rcx = t319;

    // 0x14091a1c7: sub rdx, rax
    rdx = t320;

    // 0x14091a1ca: mov r14, qword ptr [rbp - 0x40]
    r14 = v8902;

    // 0x14091a1ce: add rax, r14
    rax = t321;

    // 0x14091a1d1: sub rcx, r14
    rcx = t322;

    // 0x14091a1d4: sub rdx, r14
    rdx = t323;

    // 0x14091a1d7: add rax, rdi
    rax = v9157;

    // 0x14091a1da: sub rcx, rdi
    rcx = v9165;

    // 0x14091a1dd: sub rdx, rdi
    rdx = v9173;

    // 0x14091a1e0: imul rcx, rsi
    rcx = v9189;

    // 0x14091a1e4: mov r14, rsi
    r14 = v9055;

    // 0x14091a1e7: add rax, rcx
    rax = t324;

    // 0x14091a1ea: sub rdx, rcx
    rdx = t325;

    // 0x14091a1ed: imul rdx, r9
    rdx = t326;

    // 0x14091a1f1: add rdx, rax
    rdx = t327;

    // 0x14091a1fb: add rbx, qword ptr [rbp - 0x108]
    rbx = t328;

    // 0x14091a202: sub rbx, r8
    rbx = v9250;

    // 0x14091a20f: add rax, rbx
    rax = t329;

    // 0x14091a212: add r8, qword ptr [rbp - 0x28]
    r8 = v8935;

    // 0x14091a223: imul rax, r9
    rax = t330;

    // 0x14091a227: add rcx, rax
    rcx = t331;

    // 0x14091a23b: add rax, qword ptr [rbp - 0x118]
    rax = t332;

    // 0x14091a242: imul rax, qword ptr [rbp - 0xc8]
    rax = t333;

    // 0x14091a24a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2911;

    // 0x14091a251: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3062;

    // 0x14091a268: add rcx, rax
    rcx = t334;

    // 0x14091a27c: imul rax, qword ptr [rbp - 0x30]
    rax = t335;

    // 0x14091a281: sub r11, r15
    r11 = v9033;

    // 0x14091a28e: add rcx, r11
    rcx = t336;

    // 0x14091a291: imul rcx, r14
    rcx = v9388;

    // 0x14091a295: sub r11, rcx
    r11 = t337;

    // 0x14091a2a2: add rdx, r11
    rdx = t338;

    // 0x14091a2a5: imul rdx, r9
    rdx = t339;

    // 0x14091a2a9: add rax, rsi
    rax = t340;

    // 0x14091a2ac: add rax, r13
    rax = t341;

    // 0x14091a2af: add rax, r12
    rax = t342;

    // 0x14091a2b2: add rax, r15
    rax = v9438;

    // 0x14091a2b5: add rax, rcx
    rax = t343;

    // 0x14091a2b8: add rax, rdx
    rax = t344;

    // 0x14091a2c5: add rcx, rax
    rcx = t345;

    // 0x14091a2c8: add rcx, qword ptr [rbp - 0x60]
    rcx = t346;

    // 0x14091a2cc: mov r12, r10
    r12 = v9122;

    // 0x14091a2d6: pop rbp
    rbp = v2057;

    // 0x140415a4c: mov rsp, r12
    rsp = v9488;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8502;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7914;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t347;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8755;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9114;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9231;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9522;

    // 0x14014ff7b: mov rax, rcx
    rax = v9516;

    // 0x14014ff88: mov r10, rsi
    r10 = v9651;

    // 0x14014ff8b: imul r10, r8
    r10 = t348;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9659;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t349;

    // 0x14014ff96: mov rcx, r10
    rcx = v9659;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t350;

    // 0x14014ff9d: shr rbx, cl
    rbx = t351;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9573;

    // 0x14014ffa3: xor rbx, r10
    rbx = t352;

    // 0x14014ffa6: imul rbx, r8
    rbx = t353;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t354;

    // 0x14014ffad: shl rax, 0x30
    rax = t355;

    // 0x14014ffb1: or rax, r9
    rax = t356;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t357;

    // 0x14014ffc9: neg rcx
    rcx = t358;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t359;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t360;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t361;

    // 0x14014fff8: imul rdx, rbx
    rdx = t362;

    // 0x140150003: sub r9, rdx
    r9 = t363;

    // 0x140150006: mov rdx, rax
    rdx = v9715;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t378;
    *(uint8_t*)0x7fff001fee96 = t379;
    *(uint8_t*)0x7fff001fee95 = t380;
    *(uint8_t*)0x7fff001fee94 = t381;
    *(uint8_t*)0x7fff001fee93 = t382;
    *(uint8_t*)0x7fff001fee92 = t383;
    *(uint8_t*)0x7fff001fee91 = t384;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t385;
    *(uint8_t*)0x7fff001feece = t386;
    *(uint8_t*)0x7fff001feecd = t387;
    *(uint8_t*)0x7fff001feecc = t388;
    *(uint8_t*)0x7fff001feecb = t389;
    *(uint8_t*)0x7fff001feeca = t390;
    *(uint8_t*)0x7fff001feec9 = t391;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t399;
    *(uint8_t*)0x7fff001fef2e = t400;
    *(uint8_t*)0x7fff001fef2d = t401;
    *(uint8_t*)0x7fff001fef2c = t402;
    *(uint8_t*)0x7fff001fef2b = t403;
    *(uint8_t*)0x7fff001fef2a = t404;
    *(uint8_t*)0x7fff001fef29 = t405;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t406;
    *(uint8_t*)0x7fff001fef3e = t407;
    *(uint8_t*)0x7fff001fef3d = t408;
    *(uint8_t*)0x7fff001fef3c = t409;
    *(uint8_t*)0x7fff001fef3b = t410;
    *(uint8_t*)0x7fff001fef3a = t411;
    *(uint8_t*)0x7fff001fef39 = t412;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t413;
    *(uint8_t*)0x7fff001fef46 = t414;
    *(uint8_t*)0x7fff001fef45 = t415;
    *(uint8_t*)0x7fff001fef44 = t416;
    *(uint8_t*)0x7fff001fef43 = t417;
    *(uint8_t*)0x7fff001fef42 = t418;
    *(uint8_t*)0x7fff001fef41 = t419;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t427;
    *(uint8_t*)0x7fff001fef96 = t428;
    *(uint8_t*)0x7fff001fef95 = t429;
    *(uint8_t*)0x7fff001fef94 = t430;
    *(uint8_t*)0x7fff001fef93 = t431;
    *(uint8_t*)0x7fff001fef92 = t432;
    *(uint8_t*)0x7fff001fef91 = t433;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t434;
    *(uint8_t*)0x7fff001fef9e = t435;
    *(uint8_t*)0x7fff001fef9d = t436;
    *(uint8_t*)0x7fff001fef9c = t437;
    *(uint8_t*)0x7fff001fef9b = t438;
    *(uint8_t*)0x7fff001fef9a = t439;
    *(uint8_t*)0x7fff001fef99 = t440;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140474689: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141b21acb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141b21adc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140918e2e: push rbp
    *(uint8_t*)0x7fff001fee37 = t420;
    *(uint8_t*)0x7fff001fee36 = t421;
    *(uint8_t*)0x7fff001fee35 = t422;
    *(uint8_t*)0x7fff001fee34 = t423;
    *(uint8_t*)0x7fff001fee33 = t424;
    *(uint8_t*)0x7fff001fee32 = t425;
    *(uint8_t*)0x7fff001fee31 = t426;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140918e5b: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x38;

    // 0x140918e7c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x140918e80: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140918e88: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xd2;
    *(uint8_t*)0x7fff001feda6 = 0x59;
    *(uint8_t*)0x7fff001feda5 = 0x41;
    *(uint8_t*)0x7fff001feda4 = 0x8c;
    *(uint8_t*)0x7fff001feda3 = 0xb8;
    *(uint8_t*)0x7fff001feda2 = 0x73;
    *(uint8_t*)0x7fff001feda1 = 0x20;
    *(uint64_t*)0x7fff001feda0 = v2911;

    // 0x140918ebb: cmp r9, rax
    *(bytes<0>*)<sym> = 0x72ea2ee10bf87f5a;

    // 0x140918ec7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t448;
    *(uint8_t*)0x7fff001fede6 = t449;
    *(uint8_t*)0x7fff001fede5 = t450;
    *(uint8_t*)0x7fff001fede4 = t451;
    *(uint8_t*)0x7fff001fede3 = t452;
    *(uint8_t*)0x7fff001fede2 = t453;
    *(uint8_t*)0x7fff001fede1 = t454;
    *(uint64_t*)0x7fff001fede0 = v2970;

    // 0x140918edc: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2995;

    // 0x140918ee5: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t455;
    *(uint8_t*)0x7fff001fecf6 = t456;
    *(uint8_t*)0x7fff001fecf5 = t457;
    *(uint8_t*)0x7fff001fecf4 = t458;
    *(uint8_t*)0x7fff001fecf3 = t459;
    *(uint8_t*)0x7fff001fecf2 = t460;
    *(uint8_t*)0x7fff001fecf1 = t461;
    *(uint64_t*)0x7fff001fecf0 = v3010;

    // 0x140918ef1: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t462;
    *(uint8_t*)0x7fff001fecde = t463;
    *(uint8_t*)0x7fff001fecdd = t464;
    *(uint8_t*)0x7fff001fecdc = t465;
    *(uint8_t*)0x7fff001fecdb = t466;
    *(uint8_t*)0x7fff001fecda = t467;
    *(uint8_t*)0x7fff001fecd9 = t468;
    *(uint64_t*)0x7fff001fecd8 = v3023;

    // 0x140918f00: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t469;
    *(uint8_t*)0x7fff001fee06 = t470;
    *(uint8_t*)0x7fff001fee05 = t471;
    *(uint8_t*)0x7fff001fee04 = t472;
    *(uint8_t*)0x7fff001fee03 = t473;
    *(uint8_t*)0x7fff001fee02 = t474;
    *(uint8_t*)0x7fff001fee01 = t475;
    *(uint64_t*)0x7fff001fee00 = v3036;

    // 0x140918f0c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3049;

    // 0x140918f18: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3062;

    // 0x140918f27: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3075;

    // 0x140918f36: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3088;

    // 0x140918f45: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t476;
    *(uint8_t*)0x7fff001fed4e = t477;
    *(uint8_t*)0x7fff001fed4d = t478;
    *(uint8_t*)0x7fff001fed4c = t479;
    *(uint8_t*)0x7fff001fed4b = t480;
    *(uint8_t*)0x7fff001fed4a = t481;
    *(uint8_t*)0x7fff001fed49 = t482;
    *(uint64_t*)0x7fff001fed48 = v3101;

    // 0x140918f54: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3114;

    // 0x140918f60: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t483;
    *(uint8_t*)0x7fff001fedf6 = t484;
    *(uint8_t*)0x7fff001fedf5 = t485;
    *(uint8_t*)0x7fff001fedf4 = t486;
    *(uint8_t*)0x7fff001fedf3 = t487;
    *(uint8_t*)0x7fff001fedf2 = t488;
    *(uint8_t*)0x7fff001fedf1 = t489;
    *(uint64_t*)0x7fff001fedf0 = v3127;

    // 0x140918f6c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t490;
    *(uint8_t*)0x7fff001fedce = t491;
    *(uint8_t*)0x7fff001fedcd = t492;
    *(uint8_t*)0x7fff001fedcc = t493;
    *(uint8_t*)0x7fff001fedcb = t494;
    *(uint8_t*)0x7fff001fedca = t495;
    *(uint8_t*)0x7fff001fedc9 = t496;
    *(uint64_t*)0x7fff001fedc8 = v3140;

    // 0x140918f78: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t497;
    *(uint8_t*)0x7fff001fedd6 = t498;
    *(uint8_t*)0x7fff001fedd5 = t499;
    *(uint8_t*)0x7fff001fedd4 = t500;
    *(uint8_t*)0x7fff001fedd3 = t501;
    *(uint8_t*)0x7fff001fedd2 = t502;
    *(uint8_t*)0x7fff001fedd1 = t503;
    *(uint64_t*)0x7fff001fedd0 = v3153;

    // 0x140918f84: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t504;
    *(uint8_t*)0x7fff001fed66 = t505;
    *(uint8_t*)0x7fff001fed65 = t506;
    *(uint8_t*)0x7fff001fed64 = t507;
    *(uint8_t*)0x7fff001fed63 = t508;
    *(uint8_t*)0x7fff001fed62 = t509;
    *(uint8_t*)0x7fff001fed61 = t510;
    *(uint64_t*)0x7fff001fed60 = v3166;

    // 0x140918f9b: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140918fac: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140918fc3: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14091900f: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0xe0000010;

    // 0x140919034: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x140919087: mov qword ptr [rax + r12], rcx
    *(uint64_t*)0x7fff001fecc0 = v3497;

    // 0x14091909e: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409190b5: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409190c2: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409190f4: mov qword ptr [rax + r12], rcx
    *(uint8_t*)0x7fff001fecc7 = t511;
    *(uint8_t*)0x7fff001fecc6 = t512;
    *(uint8_t*)0x7fff001fecc5 = t513;
    *(uint8_t*)0x7fff001fecc4 = t514;
    *(uint8_t*)0x7fff001fecc3 = t515;
    *(uint8_t*)0x7fff001fecc2 = t516;
    *(uint8_t*)0x7fff001fecc1 = t517;
    *(uint64_t*)0x7fff001fecc0 = v3663;

    // 0x140919109: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140919125: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140919135: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14091917e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = v3666;
    *(uint8_t*)0x7fff001fedee = v3667;
    *(uint8_t*)0x7fff001feded = v3668;
    *(uint8_t*)0x7fff001fedec = v3669;
    *(uint8_t*)0x7fff001fedeb = v3670;
    *(uint8_t*)0x7fff001fedea = v3671;
    *(uint8_t*)0x7fff001fede9 = v3672;
    *(uint64_t*)0x7fff001fede8 = v3850;

    // 0x14091918b: cmp eax, 8
    *(bytes<0>*)<sym> = 0x400;

    // 0x14091919e: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x14091920b: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001fecc7 = v3666;
    *(uint8_t*)0x7fff001fecc6 = v3667;
    *(uint8_t*)0x7fff001fecc5 = v3668;
    *(uint8_t*)0x7fff001fecc4 = v3669;
    *(uint8_t*)0x7fff001fecc3 = v3670;
    *(uint8_t*)0x7fff001fecc2 = v3671;
    *(uint8_t*)0x7fff001fecc1 = v3672;
    *(uint64_t*)0x7fff001fecc0 = v3978;

    // 0x140919246: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x43;
    *(uint8_t*)0x7fff001fed16 = 0x4b;
    *(uint8_t*)0x7fff001fed15 = 0x5;
    *(uint8_t*)0x7fff001fed14 = 0x1f;
    *(uint8_t*)0x7fff001fed13 = 0x42;
    *(uint8_t*)0x7fff001fed12 = 0xbe;
    *(uint8_t*)0x7fff001fed11 = 0xc6;
    *(uint64_t*)0x7fff001fed10 = v4103;

    // 0x14091925c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x77;
    *(uint8_t*)0x7fff001fed0e = 0xa8;
    *(uint8_t*)0x7fff001fed0d = 0x9e;
    *(uint8_t*)0x7fff001fed0c = 0x90;
    *(uint8_t*)0x7fff001fed0b = 0x55;
    *(uint8_t*)0x7fff001fed0a = 0x9b;
    *(uint8_t*)0x7fff001fed09 = 0x6e;
    *(uint64_t*)0x7fff001fed08 = v4130;

    // 0x140919267: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v4149;

    // 0x140919286: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint8_t*)0x7fff001fecc8 = 0xff;
    *(uint8_t*)0x7fff001fecc7 = 0x77;
    *(uint8_t*)0x7fff001fecc6 = 0xa8;
    *(uint8_t*)0x7fff001fecc5 = 0x9e;
    *(uint8_t*)0x7fff001fecc4 = 0x90;
    *(uint8_t*)0x7fff001fecc3 = 0x55;
    *(uint8_t*)0x7fff001fecc2 = 0x9b;
    *(uint8_t*)0x7fff001fecc1 = 0x6e;
    *(uint128_t*)0x7fff001fecc0 = 0xffffffffffffffff77a89e90559b6eee;

    // 0x1409192bf: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x4ff13226327e5088;

    // 0x1409192f7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2ae9cc5ca5ad7c3e;

    // 0x140919338: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4372;

    // 0x140919349: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4392;

    // 0x14091938c: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff157 = t518;
    *(uint8_t*)0x7fff001ff156 = t519;
    *(uint8_t*)0x7fff001ff155 = t520;
    *(uint8_t*)0x7fff001ff154 = t521;
    *(uint8_t*)0x7fff001ff153 = t522;
    *(uint8_t*)0x7fff001ff152 = t523;
    *(uint8_t*)0x7fff001ff151 = t524;
    *(uint64_t*)0x7fff001ff150 = v4472;

    // 0x140919402: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4613;

    // 0x140919406: lea eax, [r12 + 0x20]
    *(bytes<0>*)<sym> = t525;

    // 0x140919410: and eax, edx
    *(bytes<0>*)<sym> = t526;

    // 0x140919415: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = v3666;
    *(uint8_t*)0x7fff001fecfe = v3667;
    *(uint8_t*)0x7fff001fecfd = v3668;
    *(uint8_t*)0x7fff001fecfc = v3669;
    *(uint8_t*)0x7fff001fecfb = v3670;
    *(uint8_t*)0x7fff001fecfa = v3671;
    *(uint8_t*)0x7fff001fecf9 = v3672;
    *(uint64_t*)0x7fff001fecf8 = v3974;

    // 0x140919422: cmp eax, 0x20
    *(bytes<0>*)<sym> = t527;

    // 0x140919428: add edx, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x14091943b: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t529;

    // 0x140919456: movzx ecx, cl
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x14091946a: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4228;

    // 0x1409194d6: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v4531;

    // 0x1409194ff: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4247;

    // 0x14091950a: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t532;
    *(uint8_t*)0x7fff001fee16 = t533;
    *(uint8_t*)0x7fff001fee15 = t534;
    *(uint8_t*)0x7fff001fee14 = t535;
    *(uint8_t*)0x7fff001fee13 = t536;
    *(uint8_t*)0x7fff001fee12 = t537;
    *(uint8_t*)0x7fff001fee11 = t538;
    *(uint64_t*)0x7fff001fee10 = v4967;

    // 0x140919549: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5048;

    // 0x1409195f5: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4305;

    // 0x140919617: cmp r11, r14
    *(bytes<0>*)<sym> = v5122;

    // 0x14091961e: cmp rsi, r14
    *(bytes<0>*)<sym> = v5153;

    // 0x14091963b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140919644: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140919660: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5425;

    // 0x14091966a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5408;

    // 0x1409197d4: cmp r9, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x140919809: and r10d, r8d
    *(bytes<0>*)<sym> = t540;

    // 0x14091980c: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t541;
    *(uint8_t*)0x7fff001fee06 = t542;
    *(uint8_t*)0x7fff001fee05 = t543;
    *(uint8_t*)0x7fff001fee04 = t544;
    *(uint8_t*)0x7fff001fee03 = t545;
    *(uint8_t*)0x7fff001fee02 = t546;
    *(uint8_t*)0x7fff001fee01 = t547;
    *(uint64_t*)0x7fff001fee00 = v5926;

    // 0x140919854: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6014;

    // 0x140919876: cmp r9, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x14091987d: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = t549;
    *(uint8_t*)0x7fff001fee2d = t549;

    // 0x1409198c0: cmp r11, rcx
    *(bytes<0>*)<sym> = t550;

    // 0x1409198c7: mov r13d, r8d
    *(bytes<0>*)<sym> = t551;

    // 0x1409198ca: mov dword ptr [rbp - 0xa4], r8d
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = t552;
    *(uint32_t*)0x7fff001fed8c = t551;

    // 0x140919900: mov ebx, r12d
    *(bytes<0>*)<sym> = t553;

    // 0x140919919: cmp r11, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x140919920: mov r11d, r8d
    *(bytes<0>*)<sym> = t555;

    // 0x140919923: mov dword ptr [rbp - 0xa0], r8d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t556;
    *(uint32_t*)0x7fff001fed90 = t555;

    // 0x140919959: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t557;
    *(uint8_t*)0x7fff001fed1e = t558;
    *(uint8_t*)0x7fff001fed1d = t559;
    *(uint8_t*)0x7fff001fed1c = t560;
    *(uint8_t*)0x7fff001fed1b = t561;
    *(uint8_t*)0x7fff001fed1a = t562;
    *(uint8_t*)0x7fff001fed19 = t563;
    *(uint64_t*)0x7fff001fed18 = v6315;

    // 0x140919976: movzx eax, bl
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x140919979: and eax, r11d
    *(bytes<0>*)<sym> = t566;

    // 0x14091997c: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t567;
    *(uint8_t*)0x7fff001fed6e = t568;
    *(uint8_t*)0x7fff001fed6d = t569;
    *(uint8_t*)0x7fff001fed6c = t570;
    *(uint8_t*)0x7fff001fed6b = t571;
    *(uint8_t*)0x7fff001fed6a = t572;
    *(uint8_t*)0x7fff001fed69 = t573;
    *(uint64_t*)0x7fff001fed68 = v6366;

    // 0x140919a03: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6523;

    // 0x140919a1a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9d4ea7cac24127a6;

    // 0x140919a22: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x140919a61: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4d4bbb9f1307a49c;

    // 0x140919a68: mov byte ptr [rbp - 2], r14b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140919aaf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc0e8b60143dbfa55;

    // 0x140919ab5: mov dword ptr [rbp - 0x98], ebx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140919aee: mov qword ptr [rcx + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5569;

    // 0x140919afc: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x24;
    *(uint8_t*)0x7fff001fed26 = 0x3a;
    *(uint8_t*)0x7fff001fed25 = 0x4f;
    *(uint8_t*)0x7fff001fed24 = 0xba;
    *(uint8_t*)0x7fff001fed23 = 0x66;
    *(uint8_t*)0x7fff001fed22 = 0xed;
    *(uint8_t*)0x7fff001fed21 = 0xb5;
    *(uint64_t*)0x7fff001fed20 = v6815;

    // 0x140919b7a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6967;

    // 0x140919ba9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7020;

    // 0x140919bbe: cmp r14, rax
    *(bytes<0>*)<sym> = t574;

    // 0x140919bc4: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t575;
    *(uint8_t*)0x7fff001fee2f = t575;

    // 0x140919c02: cmp r14, rax
    *(bytes<0>*)<sym> = t576;

    // 0x140919c08: mov edx, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x140919c0a: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t578;
    *(uint32_t*)0x7fff001fed9c = t577;

    // 0x140919c3c: mov r14d, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x140919c54: cmp r15, rcx
    *(bytes<0>*)<sym> = t580;

    // 0x140919c86: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t581;
    *(uint8_t*)0x7fff001fed2e = t582;
    *(uint8_t*)0x7fff001fed2d = t583;
    *(uint8_t*)0x7fff001fed2c = t584;
    *(uint8_t*)0x7fff001fed2b = t585;
    *(uint8_t*)0x7fff001fed2a = t586;
    *(uint8_t*)0x7fff001fed29 = t587;
    *(uint64_t*)0x7fff001fed28 = v7290;

    // 0x140919cc0: movzx r11d, r14b
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x140919cc4: and r11d, edx
    *(bytes<0>*)<sym> = t590;

    // 0x140919cce: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t591;
    *(uint8_t*)0x7fff001fedd6 = t592;
    *(uint8_t*)0x7fff001fedd5 = t593;
    *(uint8_t*)0x7fff001fedd4 = t594;
    *(uint8_t*)0x7fff001fedd3 = t595;
    *(uint8_t*)0x7fff001fedd2 = t596;
    *(uint8_t*)0x7fff001fedd1 = t597;
    *(uint64_t*)0x7fff001fedd0 = v7394;

    // 0x140919cf6: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t598;
    *(uint8_t*)0x7fff001fed36 = t599;
    *(uint8_t*)0x7fff001fed35 = t600;
    *(uint8_t*)0x7fff001fed34 = t601;
    *(uint8_t*)0x7fff001fed33 = t602;
    *(uint8_t*)0x7fff001fed32 = t603;
    *(uint8_t*)0x7fff001fed31 = t604;
    *(uint64_t*)0x7fff001fed30 = v7433;

    // 0x140919d08: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t605;
    *(uint8_t*)0x7fff001fede6 = t606;
    *(uint8_t*)0x7fff001fede5 = t607;
    *(uint8_t*)0x7fff001fede4 = t608;
    *(uint8_t*)0x7fff001fede3 = t609;
    *(uint8_t*)0x7fff001fede2 = t610;
    *(uint8_t*)0x7fff001fede1 = t611;
    *(uint64_t*)0x7fff001fede0 = v7451;

    // 0x140919d6c: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t612;
    *(uint8_t*)0x7fff001fed46 = t613;
    *(uint8_t*)0x7fff001fed45 = t614;
    *(uint8_t*)0x7fff001fed44 = t615;
    *(uint8_t*)0x7fff001fed43 = t616;
    *(uint8_t*)0x7fff001fed42 = t617;
    *(uint8_t*)0x7fff001fed41 = t618;
    *(uint64_t*)0x7fff001fed40 = v7383;

    // 0x140919d7a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t619;
    *(uint8_t*)0x7fff001fed3e = t620;
    *(uint8_t*)0x7fff001fed3d = t621;
    *(uint8_t*)0x7fff001fed3c = t622;
    *(uint8_t*)0x7fff001fed3b = t623;
    *(uint8_t*)0x7fff001fed3a = t624;
    *(uint8_t*)0x7fff001fed39 = t625;
    *(uint64_t*)0x7fff001fed38 = v7650;

    // 0x140919db2: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x78;
    *(uint8_t*)0x7fff001fedee = 0x97;
    *(uint8_t*)0x7fff001feded = 0x23;
    *(uint8_t*)0x7fff001fedec = 0x70;
    *(uint8_t*)0x7fff001fedeb = 0x93;
    *(uint8_t*)0x7fff001fedea = 0x6c;
    *(uint8_t*)0x7fff001fede9 = 0x71;
    *(uint64_t*)0x7fff001fede8 = v7700;

    // 0x140919dc3: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x87;
    *(uint8_t*)0x7fff001fedc6 = 0x68;
    *(uint8_t*)0x7fff001fedc5 = 0xdc;
    *(uint8_t*)0x7fff001fedc4 = 0x8f;
    *(uint8_t*)0x7fff001fedc3 = 0x6c;
    *(uint8_t*)0x7fff001fedc2 = 0x93;
    *(uint8_t*)0x7fff001fedc1 = 0x8e;
    *(uint64_t*)0x7fff001fedc0 = v7723;

    // 0x140919e82: mov esi, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t555;

    // 0x140919e93: movzx esi, sil
    *(bytes<0>*)<sym> = t626;
    *(bytes<0>*)<sym> = t627;

    // 0x140919e97: mov edi, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t551;

    // 0x140919e9d: and edi, esi
    *(bytes<0>*)<sym> = t628;

    // 0x140919eac: movzx eax, dl
    *(bytes<0>*)<sym> = t629;
    *(bytes<0>*)<sym> = t630;

    // 0x140919eaf: mov edx, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t577;

    // 0x140919eb5: and edx, eax
    *(bytes<0>*)<sym> = t631;

    // 0x140919eb7: or edx, edi
    *(bytes<0>*)<sym> = t632;

    // 0x140919ecb: or eax, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t633;

    // 0x140919ed0: or eax, edx
    *(bytes<0>*)<sym> = t634;

    // 0x140919ee3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t635;
    *(uint8_t*)0x7fff001fee1e = t636;
    *(uint8_t*)0x7fff001fee1d = t637;
    *(uint8_t*)0x7fff001fee1c = t638;
    *(uint8_t*)0x7fff001fee1b = t639;
    *(uint8_t*)0x7fff001fee1a = t640;
    *(uint8_t*)0x7fff001fee19 = t641;
    *(uint64_t*)0x7fff001fee18 = v8136;

    // 0x140919eee: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t642;
    *(uint8_t*)0x7fff001fedce = t643;
    *(uint8_t*)0x7fff001fedcd = t644;
    *(uint8_t*)0x7fff001fedcc = t645;
    *(uint8_t*)0x7fff001fedcb = t646;
    *(uint8_t*)0x7fff001fedca = t647;
    *(uint8_t*)0x7fff001fedc9 = t648;
    *(uint64_t*)0x7fff001fedc8 = v8155;

    // 0x140919eff: or eax, r13d
    *(bytes<0>*)<sym> = t649;

    // 0x140919f02: lea r11d, [rdi + r13]
    *(bytes<0>*)<sym> = t649;

    // 0x140919f2b: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t650;
    *(uint8_t*)0x7fff001fedde = t651;
    *(uint8_t*)0x7fff001feddd = t652;
    *(uint8_t*)0x7fff001feddc = t653;
    *(uint8_t*)0x7fff001feddb = t654;
    *(uint8_t*)0x7fff001fedda = t655;
    *(uint8_t*)0x7fff001fedd9 = t656;
    *(uint64_t*)0x7fff001fedd8 = v8221;

    // 0x140919f3f: mov edx, r13d
    *(bytes<0>*)<sym> = t649;

    // 0x140919f42: and edx, r8d
    *(bytes<0>*)<sym> = t657;

    // 0x140919f45: and ecx, r8d
    *(bytes<0>*)<sym> = t658;

    // 0x140919f56: mov r12d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x140919f59: and r12d, r8d
    *(bytes<0>*)<sym> = t660;

    // 0x140919f5c: lea r14d, [rdi + rax]
    *(bytes<0>*)<sym> = t659;

    // 0x140919f60: or eax, edi
    *(bytes<0>*)<sym> = t659;

    // 0x140919f64: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140919f6c: cmp r11d, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x140919f78: and r9d, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x140919f7e: sub r14d, edx
    *(bytes<0>*)<sym> = t663;

    // 0x140919f81: and r8d, r14d
    *(bytes<0>*)<sym> = t664;

    // 0x140919f9d: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140919fa6: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140919fb6: cmp r8d, r9d
    *(bytes<0>*)<sym> = t665;

    // 0x140919fc4: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t666;
    *(uint8_t*)0x7fff001fee46 = t667;
    *(uint8_t*)0x7fff001fee45 = t668;
    *(uint8_t*)0x7fff001fee44 = t669;
    *(uint8_t*)0x7fff001fee43 = t670;
    *(uint8_t*)0x7fff001fee42 = t671;
    *(uint8_t*)0x7fff001fee41 = t672;
    *(uint64_t*)0x7fff001fee40 = v8489;

    // 0x140919fcf: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t673;
    *(uint8_t*)0x7fff001fee4e = t674;
    *(uint8_t*)0x7fff001fee4d = t675;
    *(uint8_t*)0x7fff001fee4c = t676;
    *(uint8_t*)0x7fff001fee4b = t677;
    *(uint8_t*)0x7fff001fee4a = t678;
    *(uint8_t*)0x7fff001fee49 = t679;
    *(uint64_t*)0x7fff001fee48 = v8502;

    // 0x140919fd4: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t680;
    *(uint8_t*)0x7fff001fee76 = t681;
    *(uint8_t*)0x7fff001fee75 = t682;
    *(uint8_t*)0x7fff001fee74 = t683;
    *(uint8_t*)0x7fff001fee73 = t684;
    *(uint8_t*)0x7fff001fee72 = t685;
    *(uint8_t*)0x7fff001fee71 = t686;
    *(uint64_t*)0x7fff001fee70 = v7914;

    // 0x140919fdd: mov qword ptr [r12 + 0xe0], rdi
    *(uint8_t*)0x7fff001fef27 = t687;
    *(uint8_t*)0x7fff001fef26 = t688;
    *(uint8_t*)0x7fff001fef25 = t689;
    *(uint8_t*)0x7fff001fef24 = t690;
    *(uint8_t*)0x7fff001fef23 = t691;
    *(uint8_t*)0x7fff001fef22 = t692;
    *(uint8_t*)0x7fff001fef21 = t693;
    *(uint64_t*)0x7fff001fef20 = v8526;

    // 0x140919fe9: mov qword ptr [r12 + 0xd8], rdi
    *(uint8_t*)0x7fff001fef1f = t694;
    *(uint8_t*)0x7fff001fef1e = t695;
    *(uint8_t*)0x7fff001fef1d = t696;
    *(uint8_t*)0x7fff001fef1c = t697;
    *(uint8_t*)0x7fff001fef1b = t698;
    *(uint8_t*)0x7fff001fef1a = t699;
    *(uint8_t*)0x7fff001fef19 = t700;
    *(uint64_t*)0x7fff001fef18 = v8539;

    // 0x140919ff5: add eax, edx
    *(bytes<0>*)<sym> = t701;

    // 0x140919ff7: neg eax
    *(bytes<0>*)<sym> = t702;

    // 0x140919ff9: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t703;

    // 0x14091a01e: movzx ecx, cl
    *(bytes<0>*)<sym> = t704;
    *(bytes<0>*)<sym> = t705;

    // 0x14091a074: mov qword ptr [r12 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t706;
    *(uint8_t*)0x7fff001fef2e = t707;
    *(uint8_t*)0x7fff001fef2d = t708;
    *(uint8_t*)0x7fff001fef2c = t709;
    *(uint8_t*)0x7fff001fef2b = t710;
    *(uint8_t*)0x7fff001fef2a = t711;
    *(uint8_t*)0x7fff001fef29 = t712;
    *(uint64_t*)0x7fff001fef28 = v8755;

    // 0x14091a0b5: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t713;
    *(uint8_t*)0x7fff001fee16 = t714;
    *(uint8_t*)0x7fff001fee15 = t715;
    *(uint8_t*)0x7fff001fee14 = t716;
    *(uint8_t*)0x7fff001fee13 = t717;
    *(uint8_t*)0x7fff001fee12 = t718;
    *(uint8_t*)0x7fff001fee11 = t719;
    *(uint64_t*)0x7fff001fee10 = v8820;

    // 0x14091a0e2: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t720;
    *(uint8_t*)0x7fff001fee26 = t721;
    *(uint8_t*)0x7fff001fee25 = t722;
    *(uint8_t*)0x7fff001fee24 = t723;
    *(uint8_t*)0x7fff001fee23 = t724;
    *(uint8_t*)0x7fff001fee22 = t725;
    *(uint8_t*)0x7fff001fee21 = t726;
    *(uint64_t*)0x7fff001fee20 = v8873;

    // 0x14091a0f1: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t727;
    *(uint8_t*)0x7fff001fedf6 = t728;
    *(uint8_t*)0x7fff001fedf5 = t729;
    *(uint8_t*)0x7fff001fedf4 = t730;
    *(uint8_t*)0x7fff001fedf3 = t731;
    *(uint8_t*)0x7fff001fedf2 = t732;
    *(uint8_t*)0x7fff001fedf1 = t733;
    *(uint64_t*)0x7fff001fedf0 = v8902;

    // 0x14091a109: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x49;
    *(uint8_t*)0x7fff001fee0e = 0x19;
    *(uint8_t*)0x7fff001fee0d = 0xbc;
    *(uint8_t*)0x7fff001fee0c = 0xac;
    *(uint8_t*)0x7fff001fee0b = 0xf0;
    *(uint8_t*)0x7fff001fee0a = 0x57;
    *(uint8_t*)0x7fff001fee09 = 0xbb;
    *(uint64_t*)0x7fff001fee08 = v8935;

    // 0x14091a1b2: mov qword ptr [r10 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t734;
    *(uint8_t*)0x7fff001fef36 = t735;
    *(uint8_t*)0x7fff001fef35 = t736;
    *(uint8_t*)0x7fff001fef34 = t737;
    *(uint8_t*)0x7fff001fef33 = t738;
    *(uint8_t*)0x7fff001fef32 = t739;
    *(uint8_t*)0x7fff001fef31 = t740;
    *(uint64_t*)0x7fff001fef30 = v9114;

    // 0x14091a1f4: mov qword ptr [r10 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t741;
    *(uint8_t*)0x7fff001fefb6 = t742;
    *(uint8_t*)0x7fff001fefb5 = t743;
    *(uint8_t*)0x7fff001fefb4 = t744;
    *(uint8_t*)0x7fff001fefb3 = t745;
    *(uint8_t*)0x7fff001fefb2 = t746;
    *(uint8_t*)0x7fff001fefb1 = t747;
    *(uint64_t*)0x7fff001fefb0 = v9231;

    // 0x14091a22a: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t748;
    *(uint8_t*)0x7fff001fefde = t749;
    *(uint8_t*)0x7fff001fefdd = t750;
    *(uint8_t*)0x7fff001fefdc = t751;
    *(uint8_t*)0x7fff001fefdb = t752;
    *(uint8_t*)0x7fff001fefda = t753;
    *(uint8_t*)0x7fff001fefd9 = t754;
    *(uint64_t*)0x7fff001fefd8 = v9298;

    // 0x14091a26b: mov qword ptr [r10 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t755;
    *(uint8_t*)0x7fff001fefe6 = t756;
    *(uint8_t*)0x7fff001fefe5 = t757;
    *(uint8_t*)0x7fff001fefe4 = t758;
    *(uint8_t*)0x7fff001fefe3 = t759;
    *(uint8_t*)0x7fff001fefe2 = t760;
    *(uint8_t*)0x7fff001fefe1 = t761;
    *(uint64_t*)0x7fff001fefe0 = v9353;

    // 0x140415a4f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x140415a54;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t762;

    // 0x140415a5c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x140415a60;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t763;
    *(uint8_t*)0x7fff001feff6 = t764;
    *(uint8_t*)0x7fff001feff5 = t765;
    *(uint8_t*)0x7fff001feff4 = t766;
    *(uint8_t*)0x7fff001feff3 = t767;
    *(uint8_t*)0x7fff001feff2 = t768;
    *(uint8_t*)0x7fff001feff1 = t769;
    *(uint64_t*)0x7fff001feff0 = v9528;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t770;
    *(uint8_t*)0x7fff001fefee = t771;
    *(uint8_t*)0x7fff001fefed = t772;
    *(uint8_t*)0x7fff001fefec = t773;
    *(uint8_t*)0x7fff001fefeb = t774;
    *(uint8_t*)0x7fff001fefea = t775;
    *(uint8_t*)0x7fff001fefe9 = t776;
    *(uint64_t*)0x7fff001fefe8 = v9536;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t777;
    *(uint8_t*)0x7fff001fefe6 = t778;
    *(uint8_t*)0x7fff001fefe5 = t779;
    *(uint8_t*)0x7fff001fefe4 = t780;
    *(uint8_t*)0x7fff001fefe3 = t781;
    *(uint8_t*)0x7fff001fefe2 = t782;
    *(uint8_t*)0x7fff001fefe1 = t783;
    *(uint64_t*)0x7fff001fefe0 = v9569;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t784;
    *(uint8_t*)0x7fff001fefde = t785;
    *(uint8_t*)0x7fff001fefdd = t786;
    *(uint8_t*)0x7fff001fefdc = t787;
    *(uint8_t*)0x7fff001fefdb = t788;
    *(uint8_t*)0x7fff001fefda = t789;
    *(uint8_t*)0x7fff001fefd9 = t790;
    *(uint64_t*)0x7fff001fefd8 = v9567;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;
```
