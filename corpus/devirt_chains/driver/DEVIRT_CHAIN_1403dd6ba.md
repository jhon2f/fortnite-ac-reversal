# Devirtualized pseudocode — chain driver_1403dd6ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dd6ba` |
| seed | `0x56399ddb39d23c6b` |
| insns_emulated | `3778` |
| expected_insns | `1106` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c1d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1101 |
| raw mem_writes | 6390 |
| stmts after lifting | 2467 |
| constant-only writes before fold | 1290 |
| constant-only writes after fold  | 1290 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 715 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c1f
```

## CSE common sub-expressions

```
    t1 = (v3449 & v3432)
    t2 = (v3634 + v3634)
    t3 = (v3632 + v3432)
    t4 = (v3649 - v3641)
    t5 = (v3674 >> 0x21)
    t6 = (v3432 >> 0x21)
    t7 = zext<?>(v3690)
    t8 = (v3714 & v3712)
    t9 = (v3664 & v3712)
   t10 = (v3741 >> 0x22)
   t11 = (v3750 >> 0x22)
   t12 = zext<?>(v3778)
   t13 = (v3666 & v3712)
   t14 = zext<?>(v3802)
   t15 = (v3803 << 0x22)
   t16 = (v3811 | v3787)
   t17 = (v3632 - v3818)
   t18 = (v3844 + v3818)
   t19 = (v4650 ^ v4646)
   t20 = (v4652 * v4646)
   t21 = (v4663 >> 0x3c)
   t22 = (v4672 >> 0x20)
   t23 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t24 = (v4681 ^ v4659)
   t25 = (v4697 ^ v4695)
   t26 = (v4699 * v4695)
   t27 = (v4710 >> 0x3c)
   t28 = (v4719 >> 0x20)
   t29 = (v4721 >> (zext<64>(extract<7:0>(v4712)) & 0x3f))
   t30 = (v4688 * v4646)
   t31 = (v4728 ^ v4706)
   t32 = (v4739 * v4695)
   t33 = (v4735 ^ v4746)
   t34 = (v4780 ^ v4778)
   t35 = (v4782 * v4778)
   t36 = (v4793 >> 0x3c)
   t37 = (v4802 >> 0x20)
   t38 = (v4804 >> (zext<64>(extract<7:0>(v4795)) & 0x3f))
   t39 = (v4820 + v4771)
   t40 = (v4811 ^ v4789)
   t41 = (v4847 * v4778)
   t42 = (v4854 ^ v4746)
   t43 = (v4865 ^ v4858)
   t44 = (v4876 ^ v4874)
   t45 = (v4878 * v4874)
   t46 = (v4889 >> 0x3c)
   t47 = (v4898 >> 0x20)
   t48 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t49 = (v4907 ^ v4885)
   t50 = (v4914 * v4874)
   t51 = (v4921 ^ v4746)
   t52 = (v4932 ^ v4925)
   t53 = (v4934 | v4867)
   t54 = concat(0x0, ((v5035 == 1) ? 0x1 : 0x0))
   t55 = (v4648 ^ v5041)
   t56 = (v5043 * v5041)
   t57 = (v5054 >> 0x3c)
   t58 = (v5063 >> 0x20)
   t59 = (v5065 >> (zext<64>(extract<7:0>(v5056)) & 0x3f))
   t60 = (v5072 ^ v5050)
   t61 = (v5088 * v5041)
   t62 = (v5095 ^ v4746)
   t63 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v5169)
   t65 = (v5361 * v5177)
   t66 = -(v5363)
   t67 = (v5408 + v5400)
   t68 = (v5400 + v5614)
   t69 = (v5632 - v5418)
   t70 = (v5642 + v5634)
   t71 = (v5400 + v5723)
   t72 = (v5745 - v5418)
   t73 = (v5763 + v5755)
   t74 = (v5790 - v5777)
   t75 = (v5792 - v5773)
   t76 = (v5808 + v5800)
   t77 = (v5400 + v6210)
   t78 = (v6228 - v5418)
   t79 = (v6244 - v5773)
   t80 = (v6252 - v5946)
   t81 = (v6268 + v6260)
   t82 = (v6280 + v5363)
   t83 = (v6288 + v5777)
   t84 = (v6296 + v5773)
   t85 = (v6304 + v5946)
   t86 = (v6322 + v6320)
   t87 = zext<?>(v6359)
   t88 = zext<?>(v6362)
   t89 = zext<?>(v6370)
   t90 = zext<?>(v6379)
   t91 = zext<?>(v6384)
   t92 = zext<?>(v6392)
   t93 = zext<?>(v6401)
   t94 = zext<?>(v6404)
   t95 = zext<?>(v6413)
   t96 = (v6421 >> 0x15)
   t97 = (v6430 >> 0x14)
   t98 = zext<?>(v6439)
   t99 = concat(0x0, ((v6456 == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v6481)
  t102 = zext<?>(v6499)
  t103 = zext<?>(v6504)
  t104 = zext<?>(v6513)
  t105 = (v6514 << 0x15)
  t106 = (v6414 | v6524)
  t107 = zext<?>(v6538)
  t108 = zext<?>(v6546)
  t109 = (v6554 >> 0x2a)
  t110 = (v6563 >> 0x29)
  t111 = zext<?>(v6572)
  t112 = concat(0x0, ((v6589 == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, ((v6609 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v6613)
  t115 = zext<?>(v6616)
  t116 = zext<?>(v6624)
  t117 = concat(0x0, (((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6649)
  t119 = zext<?>(v6657)
  t120 = concat(0x0, ((v6678 == 1) ? 0x1 : 0x0))
  t121 = zext<?>(v6682)
  t122 = (v6691 & v6531)
  t123 = zext<?>(v6700)
  t124 = zext<?>(v6703)
  t125 = zext<?>(v6711)
  t126 = zext<?>(v6721)
  t127 = zext<?>(v6726)
  t128 = zext<?>(v6734)
  t129 = zext<?>(v6743)
  t130 = zext<?>(v6752)
  t131 = (v6744 << 0x2a)
  t132 = (v6693 | v6760)
  t133 = (v6774 >> 0x3f)
  t134 = (v6357 >> 0x3e)
  t135 = zext<?>(v6790)
  t136 = concat(0x0, (((v6609 == 1) ? 0x1 : 0x0) & v6494))
  t137 = concat(0x0, (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))
  t138 = concat(extract<63:8>(v6776), ((v6817 == 1) ? 0x1 : 0x0))
  t139 = concat(extract<63:8>(v6776), (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494))))
  t140 = concat(extract<63:8>(v6683), ((v6830 == 1) ? 0x1 : 0x0))
  t141 = concat(extract<63:8>(v6683), (((v6830 == 1) ? 0x1 : 0x0) | (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))))
  t142 = concat(extract<63:8>(v6683), ((((v6830 == 1) ? 0x1 : 0x0) | (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))) ^ extract<7:0>(v6790)))
  t143 = concat(0x0, (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))))
  t145 = zext<?>(v6866)
  t146 = zext<?>(v6875)
  t147 = concat(extract<63:8>(v6776), ((v6889 == 1) ? 0x1 : 0x0))
  t148 = concat(extract<63:8>(v6776), (((v6889 == 1) ? 0x1 : 0x0) & ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0)))))
  t149 = concat(0x0, (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, ((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) | (((v6889 == 1) ? 0x1 : 0x0) & ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))))))
  t151 = concat(0x0, (((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) | (((v6889 == 1) ? 0x1 : 0x0) & ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))))) ^ ((((v6830 == 1) ? 0x1 : 0x0) | (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))) ^ extract<7:0>(v6790))))
  t152 = zext<?>(v6925)
  t153 = (v6926 << 0x3f)
  t154 = ((extract<0:0>((v6767 >> 0x3f)) == 0) ? v6767 : (v6767 & (v6767 - 0x8000000000000000)))
  t155 = (v6936 | v6928)
  t156 = (v6958 - v6938)
  t157 = (v6968 * v6951)
  t158 = -(v6938)
  t159 = (v6976 - v6970)
  t160 = (v6960 - v6970)
  t161 = (v6970 + v6938)
  t162 = (v7000 + v7012)
  t163 = (v6992 - v7012)
  t164 = (v6984 - v7012)
  t165 = (v7016 + v7051)
  t166 = (v7032 - v7051)
  t167 = (v7024 - v7051)
  t168 = (v7068 + v7094)
  t169 = (v7084 - v7094)
  t170 = (v7130 * v7132)
  t171 = (v7147 | v6945)
  t172 = (v7167 * v7132)
  t173 = (v7175 * v7173)
  t174 = (v7177 + v7134)
  t175 = (v7169 * v7128)
  t176 = (v7214 * v7132)
  t177 = (v7132 * v7173)
  t178 = (v7216 + v2792)
  t179 = (v7224 + v7189)
  t180 = (v7206 + v7232)
  t181 = (v7189 - v7248)
  t182 = (v7252 + v7220)
  t183 = (v7270 + v7232)
  t184 = (v7181 + v7248)
  t185 = (v7277 - v7248)
  t186 = (v7293 - v7303)
  t187 = (v7315 + v7307)
  t188 = (v7285 + v7303)
  t189 = (v7260 - v7303)
  t190 = (v7325 + v7343)
  t191 = (v7333 - v7343)
  t192 = (v7384 - v7377)
  t193 = (v7394 + v7386)
  t194 = concat(extract<63:8>(v7343), 0x0)
  t195 = concat(extract<63:8>(v7435), 0x1)
  t196 = concat(extract<63:8>(v7435), 0x0)
  t197 = (v7512 - v7499)
  t198 = (v7528 + v7520)
  t199 = (v7396 - v7499)
  t200 = (v7499 + v7377)
  t201 = (v7538 - v7554)
  t202 = (v7546 + v7554)
  t203 = (v7574 + v7566)
  t204 = (v7704 * v7706)
  t205 = (v7706 - v7712)
  t206 = (v7708 - v7712)
  t207 = (v7739 - v7735)
  t208 = (v7755 + v7735)
  t209 = (v7712 + v7759)
  t210 = -(v7759)
  t211 = (v7792 + v7767)
  t212 = (v7815 | v6951)
  t213 = (v7817 | v7726)
  t214 = (v7824 | v7488)
  t215 = (v7845 - v6938)
  t216 = (v7847 * v7838)
  t217 = (v7855 + v6938)
  t218 = (v7777 | v7149)
  t219 = (v7884 | v7726)
  t220 = (v7891 | v7488)
  t221 = (v7907 * v3374)
  t222 = (v7946 - v7939)
  t223 = (v7956 + v7948)
  t224 = (v6951 * v7958)
  t225 = (v7939 + v7966)
  t226 = (v7978 - v7970)
  t227 = (v7988 + v7980)
  t228 = (v7966 + v7998)
  t229 = (v7958 - v8002)
  t230 = (v8024 - v7970)
  t231 = (v8026 - v7998)
  t232 = (v8034 - v8020)
  t233 = (v8052 + v8050)
  t234 = (v7998 + v7970)
  t235 = (v8010 - v8020)
  t236 = (v8062 + v8020)
  t237 = (v8070 - v8086)
  t238 = (v8078 + v8086)
  t239 = (v8106 + v8098)
  t240 = (v8282 * v5170)
  t241 = -(v8290)
  t242 = (v8302 + v8294)
  t243 = (v8294 - v8312)
  t244 = (v8324 + v8316)
  t245 = (v8346 + v8338)
  t246 = (v8338 - v8356)
  t247 = (v8368 + v8360)
  t248 = (v8360 - v8378)
  t249 = (v8392 + v8390)
  t250 = (v8408 + v8290)
  t251 = (v8416 + v8312)
  t252 = (v8432 + v8356)
  t253 = (v8440 + v8378)
  t254 = (v8456 + v6336)
  t255 = (v8472 + v8464)
  t256 = (v8717 * v8715)
  t257 = (v8723 >> 0x20)
  t258 = (v8732 >> 0x3c)
  t259 = (v8725 >> (zext<64>(extract<7:0>(v8734)) & 0x3f))
  t260 = (v8741 ^ v8719)
  t261 = (v8748 * v8715)
  t262 = (v8755 ^ v8709)
  t263 = (v8766 * v8759)
  t264 = (v8772 ^ v8768)
  t265 = (v8774 * v8707)
  t266 = (v8785 * v8759)
  t267 = -(v8787)
  t268 = (v8803 * v8759)
  t269 = -(v8805)
  t270 = (v8821 * v8759)
  t271 = (v8827 ^ v8709)
  t272 = (v8829 ^ v8823)
  t273 = (v8711 * v8759)
  t274 = (v8863 - v8859)
  t275 = extract<63:56>(v2048)
  t276 = extract<55:48>(v2048)
  t277 = extract<47:40>(v2048)
  t278 = extract<39:32>(v2048)
  t279 = extract<31:24>(v2048)
  t280 = extract<23:16>(v2048)
  t281 = extract<15:8>(v2048)
  t282 = extract<63:56>(v2050)
  t283 = extract<55:48>(v2050)
  t284 = extract<47:40>(v2050)
  t285 = extract<39:32>(v2050)
  t286 = extract<31:24>(v2050)
  t287 = extract<23:16>(v2050)
  t288 = extract<15:8>(v2050)
  t289 = extract<63:56>(v2054)
  t290 = extract<55:48>(v2054)
  t291 = extract<47:40>(v2054)
  t292 = extract<39:32>(v2054)
  t293 = extract<31:24>(v2054)
  t294 = extract<23:16>(v2054)
  t295 = extract<15:8>(v2054)
  t296 = extract<63:56>(v2058)
  t297 = extract<55:48>(v2058)
  t298 = extract<47:40>(v2058)
  t299 = extract<39:32>(v2058)
  t300 = extract<31:24>(v2058)
  t301 = extract<23:16>(v2058)
  t302 = extract<15:8>(v2058)
  t303 = extract<63:56>(v2056)
  t304 = extract<55:48>(v2056)
  t305 = extract<47:40>(v2056)
  t306 = extract<39:32>(v2056)
  t307 = extract<31:24>(v2056)
  t308 = extract<23:16>(v2056)
  t309 = extract<15:8>(v2056)
  t310 = extract<63:56>(v2051)
  t311 = extract<55:48>(v2051)
  t312 = extract<47:40>(v2051)
  t313 = extract<39:32>(v2051)
  t314 = extract<31:24>(v2051)
  t315 = extract<23:16>(v2051)
  t316 = extract<15:8>(v2051)
  t317 = extract<63:56>(v2053)
  t318 = extract<55:48>(v2053)
  t319 = extract<47:40>(v2053)
  t320 = extract<39:32>(v2053)
  t321 = extract<31:24>(v2053)
  t322 = extract<23:16>(v2053)
  t323 = extract<15:8>(v2053)
  t324 = extract<63:56>(v2055)
  t325 = extract<55:48>(v2055)
  t326 = extract<47:40>(v2055)
  t327 = extract<39:32>(v2055)
  t328 = extract<31:24>(v2055)
  t329 = extract<23:16>(v2055)
  t330 = extract<15:8>(v2055)
  t331 = extract<63:56>(v2057)
  t332 = extract<55:48>(v2057)
  t333 = extract<47:40>(v2057)
  t334 = extract<39:32>(v2057)
  t335 = extract<31:24>(v2057)
  t336 = extract<23:16>(v2057)
  t337 = extract<15:8>(v2057)
  t338 = extract<63:56>(v2403)
  t339 = extract<55:48>(v2403)
  t340 = extract<47:40>(v2403)
  t341 = extract<39:32>(v2403)
  t342 = extract<31:24>(v2403)
  t343 = extract<23:16>(v2403)
  t344 = extract<15:8>(v2403)
  t345 = extract<63:56>(v2059)
  t346 = extract<55:48>(v2059)
  t347 = extract<47:40>(v2059)
  t348 = extract<39:32>(v2059)
  t349 = extract<31:24>(v2059)
  t350 = extract<23:16>(v2059)
  t351 = extract<15:8>(v2059)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v3374)
  t360 = extract<55:48>(v3374)
  t361 = extract<47:40>(v3374)
  t362 = extract<39:32>(v3374)
  t363 = extract<31:24>(v3374)
  t364 = extract<23:16>(v3374)
  t365 = extract<15:8>(v3374)
  t366 = extract<63:56>(v3406)
  t367 = extract<55:48>(v3406)
  t368 = extract<47:40>(v3406)
  t369 = extract<39:32>(v3406)
  t370 = extract<31:24>(v3406)
  t371 = extract<23:16>(v3406)
  t372 = extract<15:8>(v3406)
  t373 = extract<63:56>(v3419)
  t374 = extract<55:48>(v3419)
  t375 = extract<47:40>(v3419)
  t376 = extract<39:32>(v3419)
  t377 = extract<31:24>(v3419)
  t378 = extract<23:16>(v3419)
  t379 = extract<15:8>(v3419)
  t380 = extract<63:56>(v3436)
  t381 = extract<55:48>(v3436)
  t382 = extract<47:40>(v3436)
  t383 = extract<39:32>(v3436)
  t384 = extract<31:24>(v3436)
  t385 = extract<23:16>(v3436)
  t386 = extract<15:8>(v3436)
  t387 = extract<63:56>(v3451)
  t388 = extract<55:48>(v3451)
  t389 = extract<47:40>(v3451)
  t390 = extract<39:32>(v3451)
  t391 = extract<31:24>(v3451)
  t392 = extract<23:16>(v3451)
  t393 = extract<15:8>(v3451)
  t394 = extract<63:56>(v3464)
  t395 = extract<55:48>(v3464)
  t396 = extract<47:40>(v3464)
  t397 = extract<39:32>(v3464)
  t398 = extract<31:24>(v3464)
  t399 = extract<23:16>(v3464)
  t400 = extract<15:8>(v3464)
  t401 = extract<63:56>(v3432)
  t402 = extract<55:48>(v3432)
  t403 = extract<47:40>(v3432)
  t404 = extract<39:32>(v3432)
  t405 = extract<31:24>(v3432)
  t406 = extract<23:16>(v3432)
  t407 = extract<15:8>(v3432)
  t408 = (extract<31:0>(v3676) & extract<31:0>(v3683))
  t409 = extract<63:56>(v3632)
  t410 = extract<55:48>(v3632)
  t411 = extract<47:40>(v3632)
  t412 = extract<39:32>(v3632)
  t413 = extract<31:24>(v3632)
  t414 = extract<23:16>(v3632)
  t415 = extract<15:8>(v3632)
  t416 = (v3723 - v3716)
  t417 = ((extract<31:0>(v3763) + extract<31:0>(v3743)) + zext<?>(v3772))
  t418 = (v3723 - v3787)
  t419 = (v3778 - (v3690 + zext<?>(v3796)))
  t420 = extract<63:56>(v3818)
  t421 = extract<55:48>(v3818)
  t422 = extract<47:40>(v3818)
  t423 = extract<39:32>(v3818)
  t424 = extract<31:24>(v3818)
  t425 = extract<23:16>(v3818)
  t426 = extract<15:8>(v3818)
  t427 = extract<63:56>(v3850)
  t428 = extract<55:48>(v3850)
  t429 = extract<47:40>(v3850)
  t430 = extract<39:32>(v3850)
  t431 = extract<31:24>(v3850)
  t432 = extract<23:16>(v3850)
  t433 = extract<15:8>(v3850)
  t434 = extract<63:56>(v4828)
  t435 = extract<55:48>(v4828)
  t436 = extract<47:40>(v4828)
  t437 = extract<39:32>(v4828)
  t438 = extract<31:24>(v4828)
  t439 = extract<23:16>(v4828)
  t440 = extract<15:8>(v4828)
  t441 = (v5099 - v5106)
  t442 = (extract<31:0>(v5125) & extract<31:0>(v5039))
  t443 = extract<63:56>(v5170)
  t444 = extract<55:48>(v5170)
  t445 = extract<47:40>(v5170)
  t446 = extract<39:32>(v5170)
  t447 = extract<31:24>(v5169)
  t448 = extract<23:16>(v5169)
  t449 = extract<15:8>(v5169)
  t450 = extract<63:56>(v5363)
  t451 = extract<55:48>(v5363)
  t452 = extract<47:40>(v5363)
  t453 = extract<39:32>(v5363)
  t454 = extract<31:24>(v5363)
  t455 = extract<23:16>(v5363)
  t456 = extract<15:8>(v5363)
  t457 = extract<63:56>(v5777)
  t458 = extract<55:48>(v5777)
  t459 = extract<47:40>(v5777)
  t460 = extract<39:32>(v5777)
  t461 = extract<31:24>(v5777)
  t462 = extract<23:16>(v5777)
  t463 = extract<15:8>(v5777)
  t464 = extract<63:56>(v6336)
  t465 = extract<55:48>(v6336)
  t466 = extract<47:40>(v6336)
  t467 = extract<39:32>(v6336)
  t468 = extract<31:24>(v6336)
  t469 = extract<23:16>(v6336)
  t470 = extract<15:8>(v6336)
  t471 = extract<31:0>(v6357)
  t472 = (v6359 & 0xcfac7)
  t473 = (v6362 + v6362)
  t474 = extract<31:0>((v6357 + v6355))
  t475 = (v6379 & 0x1fffff)
  t476 = -(v6370)
  t477 = extract<31:0>((v6357 + v6393))
  t478 = (v6401 + 0xcfac7)
  t479 = (v6404 & 0x1fffff)
  t480 = (extract<31:0>(v6432) & 0x10d91e)
  t481 = (v6384 - 0xcfac7)
  t482 = (v6413 - v6384)
  t483 = (extract<31:0>(v6423) + extract<31:0>(v6462))
  t484 = extract<31:0>(v6462)
  t485 = extract<31:0>((v6482 + v6497))
  t486 = (v6499 - v6439)
  t487 = (v6504 - extract<31:0>(v6479))
  t488 = (v6499 & 0x1fffff)
  t489 = (v6513 & 0x1fffff)
  t490 = (extract<31:0>(v6565) & 0x1dd8cb)
  t491 = (v6538 - 0x186c8f)
  t492 = (v6481 & 0x1fffff)
  t493 = extract<31:0>(v6611)
  t494 = (v6613 & extract<31:0>(v6462))
  t495 = (v6616 | extract<31:0>(v6595))
  t496 = (v6546 - v6538)
  t497 = (v6439 | extract<31:0>(v6479))
  t498 = -(v6649)
  t499 = (v6657 & 0x1fffff)
  t500 = (v6624 + extract<31:0>(v6556))
  t501 = extract<31:0>(v6680)
  t502 = (v6700 & extract<31:0>(v6479))
  t503 = (v6703 | extract<31:0>(v6647))
  t504 = extract<31:0>((v6683 + v6719))
  t505 = (v6721 & 0x1fffff)
  t506 = (v6721 - v6572)
  t507 = (v6734 - v6711)
  t508 = (0x1fffff & v6743)
  t509 = (extract<31:0>(v6783) ^ extract<31:0>(v6776))
  t510 = (v6682 & 0x1fffff)
  t511 = (v6726 - 0x1eec65)
  t512 = (v6711 + v6572)
  t513 = -(v6866)
  t514 = (v6875 & 0x1fffff)
  t515 = (v6752 - v6726)
  t516 = (((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) | (((v6889 == 1) ? 0x1 : 0x0) & ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))))) ^ ((((v6830 == 1) ? 0x1 : 0x0) | (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))) ^ extract<7:0>(v6790)))
  t517 = zext<?>(v6924)
  t518 = extract<63:56>(v7149)
  t519 = extract<55:48>(v7149)
  t520 = extract<47:40>(v7149)
  t521 = extract<39:32>(v7149)
  t522 = extract<31:24>(v7149)
  t523 = extract<23:16>(v7149)
  t524 = extract<15:8>(v7149)
  t525 = extract<63:56>(v7435)
  t526 = extract<55:48>(v7435)
  t527 = extract<47:40>(v7435)
  t528 = extract<39:32>(v7435)
  t529 = extract<31:24>(v7435)
  t530 = extract<23:16>(v7435)
  t531 = extract<15:8>(v7435)
  t532 = extract<63:56>(v7120)
  t533 = extract<55:48>(v7120)
  t534 = extract<47:40>(v7120)
  t535 = extract<39:32>(v7120)
  t536 = extract<31:24>(v7120)
  t537 = extract<23:16>(v7120)
  t538 = extract<15:8>(v7120)
  t539 = extract<63:56>(v7367)
  t540 = extract<55:48>(v7367)
  t541 = extract<47:40>(v7367)
  t542 = extract<39:32>(v7367)
  t543 = extract<31:24>(v7367)
  t544 = extract<23:16>(v7367)
  t545 = extract<15:8>(v7367)
  t546 = extract<63:56>(v7588)
  t547 = extract<55:48>(v7588)
  t548 = extract<47:40>(v7588)
  t549 = extract<39:32>(v7588)
  t550 = extract<31:24>(v7588)
  t551 = extract<23:16>(v7588)
  t552 = extract<15:8>(v7588)
  t553 = extract<63:56>(v7796)
  t554 = extract<55:48>(v7796)
  t555 = extract<47:40>(v7796)
  t556 = extract<39:32>(v7796)
  t557 = extract<31:24>(v7796)
  t558 = extract<23:16>(v7796)
  t559 = extract<15:8>(v7796)
  t560 = extract<63:56>(v7859)
  t561 = extract<55:48>(v7859)
  t562 = extract<47:40>(v7859)
  t563 = extract<39:32>(v7859)
  t564 = extract<31:24>(v7859)
  t565 = extract<23:16>(v7859)
  t566 = extract<15:8>(v7859)
  t567 = extract<63:56>(v7918)
  t568 = extract<55:48>(v7918)
  t569 = extract<47:40>(v7918)
  t570 = extract<39:32>(v7918)
  t571 = extract<31:24>(v7918)
  t572 = extract<23:16>(v7918)
  t573 = extract<15:8>(v7918)
  t574 = extract<63:56>(v8120)
  t575 = extract<55:48>(v8120)
  t576 = extract<47:40>(v8120)
  t577 = extract<39:32>(v8120)
  t578 = extract<31:24>(v8120)
  t579 = extract<23:16>(v8120)
  t580 = extract<15:8>(v8120)
  t581 = extract<63:56>(v8544)
  t582 = extract<55:48>(v8544)
  t583 = extract<47:40>(v8544)
  t584 = extract<39:32>(v8544)
  t585 = extract<31:24>(v8544)
  t586 = extract<23:16>(v8544)
  t587 = extract<15:8>(v8544)
  t588 = extract<63:56>(v8520)
  t589 = extract<55:48>(v8520)
  t590 = extract<47:40>(v8520)
  t591 = extract<39:32>(v8520)
  t592 = extract<31:24>(v8520)
  t593 = extract<23:16>(v8520)
  t594 = extract<15:8>(v8520)
  t595 = extract<63:56>(v8542)
  t596 = extract<55:48>(v8542)
  t597 = extract<47:40>(v8542)
  t598 = extract<39:32>(v8542)
  t599 = extract<31:24>(v8542)
  t600 = extract<23:16>(v8542)
  t601 = extract<15:8>(v8542)
  t602 = extract<63:56>(v8528)
  t603 = extract<55:48>(v8528)
  t604 = extract<47:40>(v8528)
  t605 = extract<39:32>(v8528)
  t606 = extract<31:24>(v8528)
  t607 = extract<23:16>(v8528)
  t608 = extract<15:8>(v8528)
  t609 = extract<63:56>(v8560)
  t610 = extract<55:48>(v8560)
  t611 = extract<47:40>(v8560)
  t612 = extract<39:32>(v8560)
  t613 = extract<31:24>(v8560)
  t614 = extract<23:16>(v8560)
  t615 = extract<15:8>(v8560)
  t616 = extract<63:56>(v8550)
  t617 = extract<55:48>(v8550)
  t618 = extract<47:40>(v8550)
  t619 = extract<39:32>(v8550)
  t620 = extract<31:24>(v8550)
  t621 = extract<23:16>(v8550)
  t622 = extract<15:8>(v8550)
  t623 = extract<63:56>(v8558)
  t624 = extract<55:48>(v8558)
  t625 = extract<47:40>(v8558)
  t626 = extract<39:32>(v8558)
  t627 = extract<31:24>(v8558)
  t628 = extract<23:16>(v8558)
  t629 = extract<15:8>(v8558)
  t630 = extract<63:56>(v8564)
  t631 = extract<55:48>(v8564)
  t632 = extract<47:40>(v8564)
  t633 = extract<39:32>(v8564)
  t634 = extract<31:24>(v8564)
  t635 = extract<23:16>(v8564)
  t636 = extract<15:8>(v8564)
  t637 = extract<7:0>(v8865)
  t638 = (0x2 * extract<7:0>(v8865))
  t639 = (0x3 * extract<7:0>(v8865))
  t640 = (0x4 * extract<7:0>(v8865))
  t641 = (0x5 * extract<7:0>(v8865))
  t642 = (0x6 * extract<7:0>(v8865))
  t643 = (0x7 * extract<7:0>(v8865))
  t644 = (0x8 * extract<7:0>(v8865))
  t645 = (0x9 * extract<7:0>(v8865))
  t646 = (0xa * extract<7:0>(v8865))
  t647 = (0xb * extract<7:0>(v8865))
  t648 = (0xc * extract<7:0>(v8865))
  t649 = (0xd * extract<7:0>(v8865))
  t650 = (0xe * extract<7:0>(v8865))
  t651 = (0xf * extract<7:0>(v8865))
  t652 = (0x10 * extract<7:0>(v8865))
  t653 = (0x11 * extract<7:0>(v8865))
  t654 = (0x12 * extract<7:0>(v8865))
  t655 = (0x13 * extract<7:0>(v8865))
  t656 = (0x14 * extract<7:0>(v8865))
  t657 = (0x15 * extract<7:0>(v8865))
  t658 = (0x16 * extract<7:0>(v8865))
  t659 = (0x17 * extract<7:0>(v8865))
  t660 = (0x18 * extract<7:0>(v8865))
  t661 = (0x19 * extract<7:0>(v8865))
  t662 = (0x1a * extract<7:0>(v8865))
  t663 = (0x1b * extract<7:0>(v8865))
  t664 = (0x1c * extract<7:0>(v8865))
  t665 = (0x1d * extract<7:0>(v8865))
  t666 = (0x1e * extract<7:0>(v8865))
  t667 = (0x1f * extract<7:0>(v8865))
  t668 = (0x20 * extract<7:0>(v8865))
  t669 = (0x21 * extract<7:0>(v8865))
  t670 = (0x22 * extract<7:0>(v8865))
  t671 = (0x23 * extract<7:0>(v8865))
  t672 = (0x24 * extract<7:0>(v8865))
  t673 = (0x25 * extract<7:0>(v8865))
  t674 = (0x26 * extract<7:0>(v8865))
  t675 = (0x27 * extract<7:0>(v8865))
  t676 = (0x28 * extract<7:0>(v8865))
  t677 = (0x29 * extract<7:0>(v8865))
  t678 = (0x2a * extract<7:0>(v8865))
  t679 = (0x2b * extract<7:0>(v8865))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427f3b4d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412d2bdd: mov rbp, rsp
    rbp = v2770;

    // 0x1412d2be7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1412d2bef: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1412d2c1e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1412d2c4d: mov r11, rsi
    r11 = v2840;

    // 0x1412d2c5e: mov r9, rax
    r9 = v2882;

    // 0x1412d2c61: mov rbx, rax
    rbx = v2882;

    // 0x1412d2c64: xor r9, r8
    r9 = v2897;

    // 0x1412d2c6b: mov rcx, r9
    rcx = v2910;

    // 0x1412d2c72: mov rax, r9
    rax = v2910;

    // 0x1412d2c9a: mov r8, rbx
    r8 = v2901;

    // 0x1412d2c9d: xor r8, rdi
    r8 = v2960;

    // 0x1412d2ca4: mov rcx, r8
    rcx = v2971;

    // 0x1412d2cab: mov r9, r8
    r9 = v2971;

    // 0x1412d2cbf: mov r14, r9
    r14 = v3007;

    // 0x1412d2cd9: mov rdi, rbx
    rdi = v2901;

    // 0x1412d2cdc: mov r13, rbx
    r13 = v2901;

    // 0x1412d2ce3: xor rdi, rax
    rdi = v3029;

    // 0x1412d2cea: mov rcx, rdi
    rcx = v3053;

    // 0x1412d2cf1: mov r9, rdi
    r9 = v3053;

    // 0x1412d2d1d: mov rdi, r10
    rdi = v2792;

    // 0x1412d2d25: or rcx, r8
    rcx = v3022;

    // 0x1412d2d35: mov r9, r13
    r9 = v3033;

    // 0x1412d2d38: xor r9, r8
    r9 = v3148;

    // 0x1412d2d3f: mov rcx, r9
    rcx = v3159;

    // 0x1412d2d46: mov r10, r9
    r10 = v3159;

    // 0x1412d2d84: imul rsi, r10
    rsi = v2941;

    // 0x1412d2d8f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2827;

    // 0x1412d2d93: imul rcx, r14
    rcx = v3260;

    // 0x1412d2daa: mov r8, rsi
    r8 = v3291;

    // 0x1412d2dd1: mov r13, rax
    r13 = v3120;

    // 0x1412d2dd7: imul rsi, r8
    rsi = v3333;

    // 0x1412d2df3: add rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1412d2e02: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1412d2e0d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412d2e19: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412d2e25: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1412d2e2d: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412d2e35: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1412d2e44: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1412d2e4c: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1412d2e5b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1412d2e86: mov rdi, rdx
    rdi = v3434;

    // 0x1412d2ea7: mov rax, r13
    rax = v3341;

    // 0x1412d2eba: imul r9, r10
    r9 = v3543;

    // 0x1412d2ec1: imul rsi, r14
    rsi = v3583;

    // 0x1412d2ec5: mov rdx, r14
    rdx = v3268;

    // 0x1412d2ee8: mov rcx, r11
    rcx = v3449;

    // 0x1412d2eeb: and r11, rbx
    r11 = t1;

    // 0x1412d2eee: add r11, r11
    r11 = t2;

    // 0x1412d2ef1: lea r9, [rcx + rbx]
    r9 = t3;

    // 0x1412d2ef5: mov r13, rbx
    r13 = v3432;

    // 0x1412d2efc: mov r10, r9
    r10 = v3649;

    // 0x1412d2eff: sub r9, r11
    r9 = t4;

    // 0x1412d2f02: mov r11, rcx
    r11 = v3632;

    // 0x1412d2f05: shr r11, 0x21
    r11 = t5;

    // 0x1412d2f09: shr rbx, 0x21
    rbx = t6;

    // 0x1412d2f0d: and r11d, ebx
    r11 = t7;

    // 0x1412d2f13: mov rax, qword ptr [rbp - 0x30]
    rax = v3291;

    // 0x1412d2f17: imul r8, rax
    r8 = v3624;

    // 0x1412d2f25: mov r14, r13
    r14 = v3651;

    // 0x1412d2f28: and r14, rbx
    r14 = t8;

    // 0x1412d2f2b: and r10, rbx
    r10 = t9;

    // 0x1412d2f35: mov r12, r13
    r12 = v3651;

    // 0x1412d2f38: shr r12, 0x22
    r12 = t10;

    // 0x1412d2f3c: mov r13, rcx
    r13 = v3632;

    // 0x1412d2f46: shr r13, 0x22
    r13 = t11;

    // 0x1412d2f4d: adc r13d, r12d
    r13 = t12;

    // 0x1412d2f50: and r9, rbx
    r9 = t13;

    // 0x1412d2f56: sbb r13d, r11d
    r13 = t14;

    // 0x1412d2f59: shl r13, 0x22
    r13 = t15;

    // 0x1412d2f5d: or r13, r9
    r13 = t16;

    // 0x1412d2f67: sub rcx, r13
    rcx = t17;

    // 0x1412d2f6a: imul rcx, rax
    rcx = v3836;

    // 0x1412d2f6e: mov r11, rax
    r11 = v3706;

    // 0x1412d2f71: add rcx, r13
    rcx = t18;

    // 0x1412d2f85: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3514;

    // 0x1412d2f89: mov r8, rcx
    r8 = v3878;

    // 0x1412d2fac: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3220;

    // 0x1412d2fb0: imul r9, rbx
    r9 = v3892;

    // 0x1412d2fb7: mov r12, rdx
    r12 = v3595;

    // 0x1412d2fba: imul r8, rdx
    r8 = v3924;

    // 0x1412d3027: imul r9, r11
    r9 = v3965;

    // 0x1412d302b: mov rsi, rax
    rsi = v4023;

    // 0x1412d302e: imul rsi, r11
    rsi = v4056;

    // 0x1412d3032: mov r14, r11
    r14 = v3848;

    // 0x1412d305d: mov r9, rcx
    r9 = v3878;

    // 0x1412d3080: imul r10, rbx
    r10 = v4125;

    // 0x1412d3087: imul r9, r12
    r9 = v4155;

    // 0x1412d30ae: imul r10, r11
    r10 = v4194;

    // 0x1412d30c3: mov r8, rcx
    r8 = v3878;

    // 0x1412d30e6: imul r9, rbx
    r9 = v4246;

    // 0x1412d30ea: mov r10, rbx
    r10 = v3918;

    // 0x1412d3100: imul r8, r12
    r8 = v4278;

    // 0x1412d3128: mov rax, rcx
    rax = v3878;

    // 0x1412d312b: mov r8, rcx
    r8 = v3878;

    // 0x1412d315b: mov rax, qword ptr [rbp - 0x70]
    rax = v2840;

    // 0x1412d3166: mov rbx, rax
    rbx = v4404;

    // 0x1412d3169: add r13, rdi
    r13 = v4346;

    // 0x1412d317c: imul r9, r10
    r9 = v4394;

    // 0x1412d3183: imul rcx, r12
    rcx = v4447;

    // 0x1412d31ae: imul r8, r11
    r8 = v4486;

    // 0x1412d31df: imul rdi, r12
    rdi = v4550;

    // 0x1412d3217: imul r8, r11
    r8 = v4589;

    // 0x1412d322c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3432;

    // 0x1412d3230: mov rdi, rdx
    rdi = v4648;

    // 0x1412d3233: xor rdi, r8
    rdi = t19;

    // 0x1412d3236: imul rdi, r8
    rdi = t20;

    // 0x1412d323a: mov rcx, rdi
    rcx = v4659;

    // 0x1412d323d: shr rcx, 0x3c
    rcx = t21;

    // 0x1412d3241: mov r9, rdi
    r9 = v4659;

    // 0x1412d3244: shr r9, 0x20
    r9 = t22;

    // 0x1412d3248: shr r9, cl
    r9 = t23;

    // 0x1412d324b: xor r9, rdi
    r9 = t24;

    // 0x1412d3258: mov r11, rdx
    r11 = v4648;

    // 0x1412d325b: xor r11, r10
    r11 = t25;

    // 0x1412d325e: imul r11, r10
    r11 = t26;

    // 0x1412d3262: mov rcx, r11
    rcx = v4706;

    // 0x1412d3265: shr rcx, 0x3c
    rcx = t27;

    // 0x1412d3269: mov rdi, r11
    rdi = v4706;

    // 0x1412d326c: shr rdi, 0x20
    rdi = t28;

    // 0x1412d3270: shr rdi, cl
    rdi = t29;

    // 0x1412d3273: imul r9, r8
    r9 = t30;

    // 0x1412d3277: xor rdi, r11
    rdi = t31;

    // 0x1412d327a: imul rdi, r10
    rdi = t32;

    // 0x1412d3288: mov r8, rbx
    r8 = v4415;

    // 0x1412d328b: mov r12, rbx
    r12 = v4415;

    // 0x1412d3299: xor r9, rdi
    r9 = t33;

    // 0x1412d32a6: mov r11, rdx
    r11 = v4648;

    // 0x1412d32a9: xor r11, r10
    r11 = t34;

    // 0x1412d32ac: imul r11, r10
    r11 = t35;

    // 0x1412d32b0: mov rcx, r11
    rcx = v4789;

    // 0x1412d32b3: shr rcx, 0x3c
    rcx = t36;

    // 0x1412d32b7: mov rbx, r11
    rbx = v4789;

    // 0x1412d32ba: shr rbx, 0x20
    rbx = t37;

    // 0x1412d32be: shr rbx, cl
    rbx = t38;

    // 0x1412d32cb: add rax, r8
    rax = v4818;

    // 0x1412d32ce: add rax, r9
    rax = t39;

    // 0x1412d32d5: xor rbx, r11
    rbx = t40;

    // 0x1412d32d8: imul rbx, r10
    rbx = t41;

    // 0x1412d32dc: xor rbx, rdi
    rbx = t42;

    // 0x1412d32e9: xor r9, rbx
    r9 = t43;

    // 0x1412d32f6: mov r11, rdx
    r11 = v4648;

    // 0x1412d32f9: xor r11, r10
    r11 = t44;

    // 0x1412d32fc: imul r11, r10
    r11 = t45;

    // 0x1412d3300: mov rcx, r11
    rcx = v4885;

    // 0x1412d3303: shr rcx, 0x3c
    rcx = t46;

    // 0x1412d3307: mov rbx, r11
    rbx = v4885;

    // 0x1412d330a: shr rbx, 0x20
    rbx = t47;

    // 0x1412d330e: shr rbx, cl
    rbx = t48;

    // 0x1412d3311: xor rbx, r11
    rbx = t49;

    // 0x1412d3314: imul rbx, r10
    rbx = t50;

    // 0x1412d3318: xor rbx, rdi
    rbx = t51;

    // 0x1412d3325: xor rcx, rbx
    rcx = t52;

    // 0x1412d3328: mov rax, r14
    rax = v4062;

    // 0x1412d332b: imul rsi, r14
    rsi = v4336;

    // 0x1412d3372: or rcx, r9
    rcx = t53;

    // 0x1412d337d: sete bl
    rbx = t54;

    // 0x1412d338a: xor rdx, r11
    rdx = t55;

    // 0x1412d338d: imul rdx, r11
    rdx = t56;

    // 0x1412d3391: mov rcx, rdx
    rcx = v5050;

    // 0x1412d3394: shr rcx, 0x3c
    rcx = t57;

    // 0x1412d3398: mov r12, rdx
    r12 = v5050;

    // 0x1412d339b: shr r12, 0x20
    r12 = t58;

    // 0x1412d339f: shr r12, cl
    r12 = t59;

    // 0x1412d33a2: mov rax, qword ptr [rbp - 0x40]
    rax = v4307;

    // 0x1412d33aa: xor r12, rdx
    r12 = t60;

    // 0x1412d33ad: imul r12, r11
    r12 = t61;

    // 0x1412d33b1: xor r12, rdi
    r12 = t62;

    // 0x1412d33c3: sete cl
    rcx = t63;

    // 0x1412d33c6: mov r9, rcx
    r9 = v5123;

    // 0x1412d33d3: mov r11, qword ptr [rbp - 0x48]
    r11 = v3477;

    // 0x1412d33d7: mov rdi, r11
    rdi = v5129;

    // 0x1412d33da: xor rdi, rax
    rdi = v5127;

    // 0x1412d33e1: mov rcx, rdi
    rcx = v5140;

    // 0x1412d33e8: mov rsi, rdi
    rsi = v5140;

    // 0x1412d33f2: and r9d, ebx
    r9 = t64;

    // 0x1412d33f5: mov rdx, r9
    rdx = v5170;

    // 0x1412d340d: mov r9, r11
    r9 = v5129;

    // 0x1412d3410: xor r9, rdi
    r9 = v5201;

    // 0x1412d3417: mov rcx, r9
    rcx = v5212;

    // 0x1412d341e: mov rax, r9
    rax = v5212;

    // 0x1412d3425: shr rax, cl
    rax = v5227;

    // 0x1412d343f: mov rbx, rcx
    rbx = v5261;

    // 0x1412d3453: mov rdi, r11
    rdi = v5129;

    // 0x1412d3456: mov r12, r11
    r12 = v5129;

    // 0x1412d3459: xor rdi, rsi
    rdi = v5281;

    // 0x1412d3460: mov rcx, rdi
    rcx = v5294;

    // 0x1412d3467: mov r9, rdi
    r9 = v5294;

    // 0x1412d348f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4828;

    // 0x1412d3493: imul rdi, rdx
    rdi = t65;

    // 0x1412d349e: mov r14, qword ptr [rbp - 0x28]
    r14 = v2827;

    // 0x1412d34a9: sub r8, rdi
    r8 = t66;

    // 0x1412d34b6: add r11, r8
    r11 = t67;

    // 0x1412d34b9: imul r11, rcx
    r11 = v5410;

    // 0x1412d34bd: mov rcx, rbx
    rcx = v5268;

    // 0x1412d34d0: mov rdi, r12
    rdi = v5285;

    // 0x1412d34d3: xor rdi, rsi
    rdi = v5433;

    // 0x1412d34da: mov rcx, rdi
    rcx = v5444;

    // 0x1412d34e1: mov r9, rdi
    r9 = v5444;

    // 0x1412d34e8: shr r9, cl
    r9 = v5459;

    // 0x1412d34f5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4627;

    // 0x1412d3507: mov rdi, r14
    rdi = v5380;

    // 0x1412d3530: mov rbx, rdx
    rbx = v5543;

    // 0x1412d3541: mov rsi, r12
    rsi = v5285;

    // 0x1412d3544: xor rsi, rdx
    rsi = v5563;

    // 0x1412d354b: mov rcx, rsi
    rcx = v5574;

    // 0x1412d3552: mov r9, rsi
    r9 = v5574;

    // 0x1412d356d: lea rax, [r8 + r9]
    rax = t68;

    // 0x1412d3571: sub rax, r11
    rax = t69;

    // 0x1412d357e: add r10, rax
    r10 = t70;

    // 0x1412d3581: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3220;

    // 0x1412d3595: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2901;

    // 0x1412d3599: xor rsi, rax
    rsi = v5672;

    // 0x1412d35a0: mov rcx, rsi
    rcx = v5683;

    // 0x1412d35a7: mov rdi, rsi
    rdi = v5683;

    // 0x1412d35c4: lea rax, [r8 + rdi]
    rax = t71;

    // 0x1412d35c8: sub rax, r11
    rax = t72;

    // 0x1412d35cb: sub rax, r10
    rax = v5747;

    // 0x1412d35d8: add rdi, rax
    rdi = t73;

    // 0x1412d35db: imul rdi, rdx
    rdi = v5765;

    // 0x1412d35df: lea rcx, [r11 + r10]
    rcx = v5418;

    // 0x1412d35ea: mov rax, r8
    rax = v5400;

    // 0x1412d35ed: sub rax, rcx
    rax = t74;

    // 0x1412d35f0: sub rax, rdi
    rax = t75;

    // 0x1412d35fd: add r9, rax
    r9 = t76;

    // 0x1412d360a: mov r15, qword ptr [rbp - 0x70]
    r15 = v2840;

    // 0x1412d360e: mov rbx, r15
    rbx = v5820;

    // 0x1412d3611: xor rbx, rdx
    rbx = v5818;

    // 0x1412d3618: mov rcx, rbx
    rcx = v5831;

    // 0x1412d361f: mov rax, rbx
    rax = v5831;

    // 0x1412d3636: mov r14, r15
    r14 = v5820;

    // 0x1412d3639: xor r14, rbx
    r14 = v5867;

    // 0x1412d3640: mov rcx, r14
    rcx = v5878;

    // 0x1412d3647: mov r12, r14
    r12 = v5878;

    // 0x1412d365c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3291;

    // 0x1412d366c: imul r9, rcx
    r9 = v5810;

    // 0x1412d368f: mov r14, r15
    r14 = v5820;

    // 0x1412d3692: mov r13, r15
    r13 = v5820;

    // 0x1412d3695: xor r14, rbx
    r14 = v5976;

    // 0x1412d369c: mov rcx, r14
    rcx = v5989;

    // 0x1412d36a3: mov r12, r14
    r12 = v5989;

    // 0x1412d36d5: xor r15, r14
    r15 = v6062;

    // 0x1412d36dc: mov rcx, r15
    rcx = v6071;

    // 0x1412d36e3: mov r12, r15
    r12 = v6071;

    // 0x1412d36ea: shr r12, cl
    r12 = v6086;

    // 0x1412d370e: mov r12, rcx
    r12 = v6132;

    // 0x1412d371b: mov r14, r13
    r14 = v5980;

    // 0x1412d371e: xor r14, rbx
    r14 = v6141;

    // 0x1412d3725: mov rcx, r14
    rcx = v6152;

    // 0x1412d372c: mov r15, r14
    r15 = v6152;

    // 0x1412d374b: add r8, r15
    r8 = t77;

    // 0x1412d374e: sub r8, r11
    r8 = t78;

    // 0x1412d3751: sub r8, r10
    r8 = v6236;

    // 0x1412d3754: sub r8, rdi
    r8 = t79;

    // 0x1412d3757: sub r8, r9
    r8 = t80;

    // 0x1412d3764: add rax, r8
    rax = t81;

    // 0x1412d3767: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5008;

    // 0x1412d376b: add rcx, qword ptr [rbp - 0x90]
    rcx = v3393;

    // 0x1412d3772: add rcx, qword ptr [rbp - 0x10]
    rcx = t82;

    // 0x1412d3776: add rcx, qword ptr [rbp - 0x98]
    rcx = t83;

    // 0x1412d377d: add rcx, rdi
    rcx = t84;

    // 0x1412d3780: add rcx, r9
    rcx = t85;

    // 0x1412d3783: mov rdx, rcx
    rdx = v6312;

    // 0x1412d3790: add rcx, rdx
    rcx = t86;

    // 0x1412d3797: add rcx, rax
    rcx = v6324;

    // 0x1412d37a3: mov r8, qword ptr [rbp - 0x38]
    r8 = v3432;

    // 0x1412d37a7: mov eax, r8d
    rax = t87;

    // 0x1412d37aa: and eax, ecx
    rax = t88;

    // 0x1412d37ac: add eax, eax
    rax = t89;

    // 0x1412d37ae: lea edx, [r8 + rcx]
    rdx = t90;

    // 0x1412d37b8: and edx, r12d
    rdx = t91;

    // 0x1412d37bb: neg eax
    rax = t92;

    // 0x1412d37bd: lea r9d, [r8 + rax]
    r9 = t93;

    // 0x1412d37c1: add r9d, 0xcfac7
    r9 = t94;

    // 0x1412d37c8: and r9d, r12d
    r9 = t95;

    // 0x1412d37cb: mov rax, r8
    rax = v6357;

    // 0x1412d37ce: shr rax, 0x15
    rax = t96;

    // 0x1412d37d2: mov r14, r8
    r14 = v6357;

    // 0x1412d37d5: shr r14, 0x14
    r14 = t97;

    // 0x1412d37d9: and r14d, 0x10d91e
    r14 = t98;

    // 0x1412d37e5: setb r10b
    r10 = t99;

    // 0x1412d37ef: seta r13b
    r13 = t100;

    // 0x1412d37f3: add eax, r10d
    rax = t101;

    // 0x1412d37ff: lea esi, [rax + rcx]
    rsi = t102;

    // 0x1412d3802: mov edx, esi
    rdx = t102;

    // 0x1412d3804: sub esi, r14d
    rsi = t103;

    // 0x1412d3807: sub esi, r13d
    rsi = t104;

    // 0x1412d380a: mov ebx, esi
    rbx = t104;

    // 0x1412d380c: shl rsi, 0x15
    rsi = t105;

    // 0x1412d3810: or r9, rsi
    r9 = t106;

    // 0x1412d3813: and edx, r12d
    rdx = t107;

    // 0x1412d3816: and ebx, r12d
    rbx = t108;

    // 0x1412d3819: mov rsi, r8
    rsi = v6357;

    // 0x1412d381c: shr rsi, 0x2a
    rsi = t109;

    // 0x1412d3820: mov r15, r8
    r15 = v6357;

    // 0x1412d3823: shr r15, 0x29
    r15 = t110;

    // 0x1412d3827: and r15d, 0x1dd8cb
    r15 = t111;

    // 0x1412d3832: setb dil
    rdi = t112;

    // 0x1412d383e: sete r11b
    r11 = t113;

    // 0x1412d3842: mov ecx, r11d
    rcx = t114;

    // 0x1412d3845: and ecx, r10d
    rcx = t115;

    // 0x1412d3848: or ecx, edi
    rcx = t116;

    // 0x1412d384f: seta r10b
    r10 = t117;

    // 0x1412d3853: or r14d, r13d
    r14 = t118;

    // 0x1412d3856: neg r14d
    r14 = t119;

    // 0x1412d3862: sete dl
    rdx = t120;

    // 0x1412d3865: add ecx, esi
    rcx = t121;

    // 0x1412d3871: and r14, r9
    r14 = t122;

    // 0x1412d3874: mov r9d, edx
    r9 = t123;

    // 0x1412d3877: and r9d, r13d
    r9 = t124;

    // 0x1412d387a: or r9d, r10d
    r9 = t125;

    // 0x1412d3882: lea eax, [rcx + rbx]
    rax = t126;

    // 0x1412d3885: mov esi, eax
    rsi = t126;

    // 0x1412d3887: and esi, r12d
    rsi = t127;

    // 0x1412d388a: sub eax, r15d
    rax = t128;

    // 0x1412d388d: sub eax, r9d
    rax = t129;

    // 0x1412d3890: and r12d, eax
    r12 = t130;

    // 0x1412d3893: shl rax, 0x2a
    rax = t131;

    // 0x1412d3897: or r14, rax
    r14 = t132;

    // 0x1412d389a: mov rax, r8
    rax = v6357;

    // 0x1412d389d: shr rax, 0x3f
    rax = t133;

    // 0x1412d38a1: shr r8, 0x3e
    r8 = t134;

    // 0x1412d38a5: xor r8d, eax
    r8 = t135;

    // 0x1412d38a8: and r11b, byte ptr [rbp - 0x50]
    r11 = t136;

    // 0x1412d38ac: or dil, r11b
    rdi = t137;

    // 0x1412d38b5: sete al
    rax = t138;

    // 0x1412d38b8: and al, dil
    rax = t139;

    // 0x1412d38bd: setb cl
    rcx = t140;

    // 0x1412d38c0: or cl, al
    rcx = t141;

    // 0x1412d38c2: xor cl, r8b
    rcx = t142;

    // 0x1412d38c5: and dl, r13b
    rdx = t143;

    // 0x1412d38c8: or r10b, dl
    r10 = t144;

    // 0x1412d38cb: add r9d, r15d
    r9 = t145;

    // 0x1412d38ce: neg r9d
    r9 = t146;

    // 0x1412d38d8: sete al
    rax = t147;

    // 0x1412d38db: and al, r10b
    rax = t148;

    // 0x1412d38e1: seta dl
    rdx = t149;

    // 0x1412d38e4: or dl, al
    rdx = t150;

    // 0x1412d38e6: xor dl, cl
    rdx = t151;

    // 0x1412d38e8: movzx eax, dl
    rax = t152;

    // 0x1412d38eb: shl rax, 0x3f
    rax = t153;

    // 0x1412d38ef: btr r14, 0x3f
    r14 = t154;

    // 0x1412d38f4: or r14, rax
    r14 = t155;

    // 0x1412d38f7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5170;

    // 0x1412d38fb: mov r8, rdi
    r8 = v6945;

    // 0x1412d38fe: mov r9, qword ptr [rbp - 0x88]
    r9 = v4415;

    // 0x1412d3905: or r8, r9
    r8 = v6947;

    // 0x1412d3908: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3406;

    // 0x1412d390f: sub r11, r14
    r11 = t156;

    // 0x1412d3912: mov rax, r11
    rax = v6960;

    // 0x1412d3915: imul rax, r8
    rax = t157;

    // 0x1412d3919: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3477;

    // 0x1412d391d: sub rsi, r14
    rsi = t158;

    // 0x1412d3920: sub rsi, rax
    rsi = t159;

    // 0x1412d3923: sub r11, rax
    r11 = t160;

    // 0x1412d3926: add rax, r14
    rax = t161;

    // 0x1412d3929: mov rcx, rsi
    rcx = v6984;

    // 0x1412d392c: mov r12, qword ptr [rbp - 0x40]
    r12 = v5382;

    // 0x1412d3930: imul rcx, r12
    rcx = v7008;

    // 0x1412d3934: add rax, rcx
    rax = t162;

    // 0x1412d3937: sub r11, rcx
    r11 = t163;

    // 0x1412d393a: sub rsi, rcx
    rsi = t164;

    // 0x1412d393d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5543;

    // 0x1412d3941: or rdx, qword ptr [rbp - 0x20]
    rdx = v5654;

    // 0x1412d3945: mov rcx, r11
    rcx = v7024;

    // 0x1412d3948: imul rcx, rdx
    rcx = v7049;

    // 0x1412d394c: mov r13, rdx
    r13 = v7042;

    // 0x1412d3953: add rax, rcx
    rax = t165;

    // 0x1412d3956: sub rsi, rcx
    rsi = t166;

    // 0x1412d3959: sub r11, rcx
    r11 = t167;

    // 0x1412d395c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5933;

    // 0x1412d3960: imul rsi, rdx
    rsi = v7076;

    // 0x1412d3964: add rax, rsi
    rax = t168;

    // 0x1412d3967: sub r11, rsi
    r11 = t169;

    // 0x1412d396a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6181;

    // 0x1412d3972: add r11, rax
    r11 = v7098;

    // 0x1412d3983: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3419;

    // 0x1412d398a: imul r10, rbx
    r10 = t170;

    // 0x1412d3996: or rax, rdi
    rax = t171;

    // 0x1412d399d: mov rdi, rax
    rdi = v7149;

    // 0x1412d39a0: imul rdi, rbx
    rdi = t172;

    // 0x1412d39ae: mov rax, rdi
    rax = v7169;

    // 0x1412d39b1: imul rax, r9
    rax = t173;

    // 0x1412d39b5: add rax, r10
    rax = t174;

    // 0x1412d39b8: imul rdi, rcx
    rdi = t175;

    // 0x1412d39c6: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x1412d39de: imul r10, rbx
    r10 = t176;

    // 0x1412d39e2: imul rbx, r9
    rbx = t177;

    // 0x1412d39e6: add r10, qword ptr [rbp - 0x78]
    r10 = t178;

    // 0x1412d39ea: add r10, rdi
    r10 = t179;

    // 0x1412d39ed: add rcx, r10
    rcx = t180;

    // 0x1412d39f0: imul rcx, r12
    rcx = v7240;

    // 0x1412d39f4: sub rdi, rcx
    rdi = t181;

    // 0x1412d39f7: add rdi, rbx
    rdi = t182;

    // 0x1412d3a07: add r9, r10
    r9 = t183;

    // 0x1412d3a0a: add rax, rcx
    rax = t184;

    // 0x1412d3a0d: sub r9, rcx
    r9 = t185;

    // 0x1412d3a10: mov rcx, r13
    rcx = v7055;

    // 0x1412d3a13: imul rcx, rdi
    rcx = v7260;

    // 0x1412d3a17: sub r9, rcx
    r9 = t186;

    // 0x1412d3a24: add r10, r9
    r10 = t187;

    // 0x1412d3a27: add rax, rcx
    rax = t188;

    // 0x1412d3a2a: sub rdi, rcx
    rdi = t189;

    // 0x1412d3a2d: mov r13, rdx
    r13 = v7092;

    // 0x1412d3a30: imul r10, rdx
    r10 = v7317;

    // 0x1412d3a34: add rax, r10
    rax = t190;

    // 0x1412d3a37: sub rdi, r10
    rdi = t191;

    // 0x1412d3a3e: add rdi, rax
    rdi = v7347;

    // 0x1412d3a4e: mov rax, qword ptr [rbp - 0x100]
    rax = v3436;

    // 0x1412d3a55: sub rax, r9
    rax = t192;

    // 0x1412d3a62: add rcx, rax
    rcx = t193;

    // 0x1412d3a65: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5519;

    // 0x1412d3a78: mov r10b, byte ptr [rbp - 1]
    r10 = t194;

    // 0x1412d3a86: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1412d3a8d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6336;

    // 0x1412d3a9f: setne bl
    rbx = t195;

    // 0x1412d3aa2: or bl, r10b
    rbx = t195;

    // 0x1412d3aa5: and bl, al
    rbx = t196;

    // 0x1412d3aaa: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5654;

    // 0x1412d3ab0: mov rdi, rax
    rdi = v7490;

    // 0x1412d3ab3: imul rdi, rcx
    rdi = v7396;

    // 0x1412d3ac7: sub r10, rdi
    r10 = t197;

    // 0x1412d3ad4: add r11, r10
    r11 = t198;

    // 0x1412d3ad7: sub rcx, rdi
    rcx = t199;

    // 0x1412d3ada: add rdi, r9
    rdi = t200;

    // 0x1412d3add: imul r11, r13
    r11 = v7530;

    // 0x1412d3ae1: sub rcx, r11
    rcx = t201;

    // 0x1412d3ae4: add rdi, r11
    rdi = t202;

    // 0x1412d3af1: add r9, rdi
    r9 = t203;

    // 0x1412d3af8: add r9, rcx
    r9 = v7576;

    // 0x1412d3b03: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2840;

    // 0x1412d3b07: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3975;

    // 0x1412d3b1e: imul rax, rcx
    rax = v7621;

    // 0x1412d3b22: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4023;

    // 0x1412d3b3a: sub rcx, rdi
    rcx = v7643;

    // 0x1412d3b3d: add rax, rdi
    rax = v7659;

    // 0x1412d3b44: mov r15, rsi
    r15 = v7114;

    // 0x1412d3b47: add rax, rcx
    rax = v7679;

    // 0x1412d3b5c: mov rax, qword ptr [rbp - 0xf0]
    rax = v3818;

    // 0x1412d3b63: imul rcx, rax
    rcx = t204;

    // 0x1412d3b67: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3632;

    // 0x1412d3b6e: sub rax, r9
    rax = t205;

    // 0x1412d3b71: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5543;

    // 0x1412d3b75: mov rdi, rbx
    rdi = v7722;

    // 0x1412d3b78: mov r11, qword ptr [rbp - 0x40]
    r11 = v5382;

    // 0x1412d3b7c: or rdi, r11
    rdi = v7726;

    // 0x1412d3b7f: imul rdi, rax
    rdi = v7714;

    // 0x1412d3b83: sub rcx, r9
    rcx = t206;

    // 0x1412d3b86: sub rcx, rdi
    rcx = t207;

    // 0x1412d3b89: imul rcx, rdx
    rcx = v7747;

    // 0x1412d3b8d: add rcx, rdi
    rcx = t208;

    // 0x1412d3b90: add r9, rcx
    r9 = t209;

    // 0x1412d3b93: mov rax, rsi
    rax = v7114;

    // 0x1412d3b96: or rax, r13
    rax = v7341;

    // 0x1412d3b99: neg rcx
    rcx = t210;

    // 0x1412d3b9c: imul rcx, rax
    rcx = v7784;

    // 0x1412d3ba0: add rcx, r9
    rcx = t211;

    // 0x1412d3bab: mov rcx, rax
    rcx = v7777;

    // 0x1412d3bae: or rcx, r8
    rcx = t212;

    // 0x1412d3bb1: or rcx, r11
    rcx = t213;

    // 0x1412d3bb4: or rcx, rdx
    rcx = t214;

    // 0x1412d3bb7: or rcx, rbx
    rcx = v7831;

    // 0x1412d3bba: mov r9, qword ptr [rbp - 0x110]
    r9 = v3451;

    // 0x1412d3bc1: sub r9, r14
    r9 = t215;

    // 0x1412d3bc4: imul r9, rcx
    r9 = t216;

    // 0x1412d3bc8: add r9, r14
    r9 = t217;

    // 0x1412d3be5: or rax, qword ptr [rbp - 0x48]
    rax = t218;

    // 0x1412d3be9: or rax, r11
    rax = t219;

    // 0x1412d3bec: or rax, rdx
    rax = t220;

    // 0x1412d3bef: mov rdi, rdx
    rdi = v7488;

    // 0x1412d3bf2: or rax, rbx
    rax = v7898;

    // 0x1412d3bf5: imul rax, qword ptr [rbp - 0x128]
    rax = t221;

    // 0x1412d3bfd: add rax, rcx
    rax = v7914;

    // 0x1412d3c16: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3464;

    // 0x1412d3c1d: sub rsi, rcx
    rsi = t222;

    // 0x1412d3c2a: add rax, rsi
    rax = t223;

    // 0x1412d3c2d: imul r8, rax
    r8 = t224;

    // 0x1412d3c31: add rcx, r8
    rcx = t225;

    // 0x1412d3c34: mov r9, r10
    r9 = v7609;

    // 0x1412d3c37: sub r9, rcx
    r9 = t226;

    // 0x1412d3c44: add rsi, r9
    rsi = t227;

    // 0x1412d3c47: imul rsi, r11
    rsi = v7990;

    // 0x1412d3c4b: add r8, rsi
    r8 = t228;

    // 0x1412d3c4e: sub rax, r8
    rax = t229;

    // 0x1412d3c51: mov r8, qword ptr [rbp - 0x38]
    r8 = v7042;

    // 0x1412d3c55: imul r8, rax
    r8 = v8010;

    // 0x1412d3c59: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3984;

    // 0x1412d3c60: sub rdx, rcx
    rdx = t230;

    // 0x1412d3c63: sub rdx, rsi
    rdx = t231;

    // 0x1412d3c66: sub rdx, r8
    rdx = t232;

    // 0x1412d3c69: mov r9, rdx
    r9 = v8042;

    // 0x1412d3c76: add rdx, r9
    rdx = t233;

    // 0x1412d3c79: add rsi, rcx
    rsi = t234;

    // 0x1412d3c7c: sub rax, r8
    rax = t235;

    // 0x1412d3c7f: add rsi, r8
    rsi = t236;

    // 0x1412d3c82: imul rdx, r13
    rdx = v8054;

    // 0x1412d3c86: sub rax, rdx
    rax = t237;

    // 0x1412d3c89: add rsi, rdx
    rsi = t238;

    // 0x1412d3c96: add rcx, rsi
    rcx = t239;

    // 0x1412d3c9d: add rcx, rax
    rcx = v8108;

    // 0x1412d3cbd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5723;

    // 0x1412d3cc1: sub rdx, rax
    rdx = v8153;

    // 0x1412d3cd1: imul rcx, rdi
    rcx = v8165;

    // 0x1412d3cd5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6210;

    // 0x1412d3cd9: sub rdx, rax
    rdx = v8177;

    // 0x1412d3cdf: mov rsi, rdx
    rsi = v8187;

    // 0x1412d3cef: add rax, qword ptr [rbp - 0x90]
    rax = v3393;

    // 0x1412d3d0a: add rcx, rdx
    rcx = v8225;

    // 0x1412d3d27: mov r8, qword ptr [rbp - 0x88]
    r8 = v4415;

    // 0x1412d3d4a: add rax, r8
    rax = v8280;

    // 0x1412d3d4d: imul rax, qword ptr [rbp - 0x80]
    rax = t240;

    // 0x1412d3d52: sub r8, rax
    r8 = t241;

    // 0x1412d3d5f: add rcx, r8
    rcx = t242;

    // 0x1412d3d62: imul rcx, r11
    rcx = v8304;

    // 0x1412d3d66: sub r8, rcx
    r8 = t243;

    // 0x1412d3d73: add rdx, r8
    rdx = t244;

    // 0x1412d3d7a: sub r8, rdx
    r8 = v8316;

    // 0x1412d3d87: add rsi, r8
    rsi = t245;

    // 0x1412d3d8a: imul rsi, rdi
    rsi = v8348;

    // 0x1412d3d8e: sub r8, rsi
    r8 = t246;

    // 0x1412d3d9b: add rdi, r8
    rdi = t247;

    // 0x1412d3d9e: imul rdi, r13
    rdi = v8370;

    // 0x1412d3da2: sub r8, rdi
    r8 = t248;

    // 0x1412d3da5: mov r9, r8
    r9 = v8382;

    // 0x1412d3db2: add r8, r9
    r8 = t249;

    // 0x1412d3db9: mov r9, r10
    r9 = v8270;

    // 0x1412d3dbc: add r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x1412d3dc0: add r9, rax
    r9 = t250;

    // 0x1412d3dc3: add r9, rcx
    r9 = t251;

    // 0x1412d3dc6: add r9, rdx
    r9 = v8424;

    // 0x1412d3dc9: add r9, rsi
    r9 = t252;

    // 0x1412d3dcc: add r9, rdi
    r9 = t253;

    // 0x1412d3dcf: add r9, r8
    r9 = v8448;

    // 0x1412d3dd2: add r9, qword ptr [rbp - 0x10]
    r9 = t254;

    // 0x1412d3de0: add rax, r9
    rax = t255;

    // 0x1412d3dea: pop rbp
    rbp = v2057;

    // 0x1404592fc: mov rsp, r12
    rsp = v7433;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7120;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7367;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7588;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7685;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7796;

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
    rbx = v7859;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7918;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8120;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8538;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8514;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8508;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3850;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v8709;

    // 0x1401c0827: imul r8, rdx
    r8 = t256;

    // 0x1401c082b: mov r13, r8
    r13 = v8719;

    // 0x1401c082e: shr r13, 0x20
    r13 = t257;

    // 0x1401c0832: mov rcx, r8
    rcx = v8719;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t258;

    // 0x1401c0839: shr r13, cl
    r13 = t259;

    // 0x1401c083c: xor r13, r8
    r13 = t260;

    // 0x1401c083f: imul r13, rdx
    r13 = t261;

    // 0x1401c0843: xor r13, rbx
    r13 = t262;

    // 0x1401c0850: imul rcx, r13
    rcx = t263;

    // 0x1401c085e: xor r14, rcx
    r14 = t264;

    // 0x1401c0861: imul r14, rax
    r14 = t265;

    // 0x1401c086f: imul rax, r13
    rax = t266;

    // 0x1401c087a: neg rax
    rax = t267;

    // 0x1401c088b: imul rax, r13
    rax = t268;

    // 0x1401c0896: neg rax
    rax = t269;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t270;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t271;

    // 0x1401c08b8: xor rbp, rax
    rbp = t272;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8801;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t273;

    // 0x1401c08d0: sub rax, r12
    rax = t274;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8836;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t275;
    *(uint8_t*)0x7fff001fee4e = t276;
    *(uint8_t*)0x7fff001fee4d = t277;
    *(uint8_t*)0x7fff001fee4c = t278;
    *(uint8_t*)0x7fff001fee4b = t279;
    *(uint8_t*)0x7fff001fee4a = t280;
    *(uint8_t*)0x7fff001fee49 = t281;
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
    *(uint8_t*)0x7fff001fee77 = t282;
    *(uint8_t*)0x7fff001fee76 = t283;
    *(uint8_t*)0x7fff001fee75 = t284;
    *(uint8_t*)0x7fff001fee74 = t285;
    *(uint8_t*)0x7fff001fee73 = t286;
    *(uint8_t*)0x7fff001fee72 = t287;
    *(uint8_t*)0x7fff001fee71 = t288;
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
    *(uint8_t*)0x7fff001fee97 = t289;
    *(uint8_t*)0x7fff001fee96 = t290;
    *(uint8_t*)0x7fff001fee95 = t291;
    *(uint8_t*)0x7fff001fee94 = t292;
    *(uint8_t*)0x7fff001fee93 = t293;
    *(uint8_t*)0x7fff001fee92 = t294;
    *(uint8_t*)0x7fff001fee91 = t295;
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
    *(uint8_t*)0x7fff001feecf = t296;
    *(uint8_t*)0x7fff001feece = t297;
    *(uint8_t*)0x7fff001feecd = t298;
    *(uint8_t*)0x7fff001feecc = t299;
    *(uint8_t*)0x7fff001feecb = t300;
    *(uint8_t*)0x7fff001feeca = t301;
    *(uint8_t*)0x7fff001feec9 = t302;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t303;
    *(uint8_t*)0x7fff001fee26 = t304;
    *(uint8_t*)0x7fff001fee25 = t305;
    *(uint8_t*)0x7fff001fee24 = t306;
    *(uint8_t*)0x7fff001fee23 = t307;
    *(uint8_t*)0x7fff001fee22 = t308;
    *(uint8_t*)0x7fff001fee21 = t309;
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
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t310;
    *(uint8_t*)0x7fff001fef2e = t311;
    *(uint8_t*)0x7fff001fef2d = t312;
    *(uint8_t*)0x7fff001fef2c = t313;
    *(uint8_t*)0x7fff001fef2b = t314;
    *(uint8_t*)0x7fff001fef2a = t315;
    *(uint8_t*)0x7fff001fef29 = t316;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t317;
    *(uint8_t*)0x7fff001fef3e = t318;
    *(uint8_t*)0x7fff001fef3d = t319;
    *(uint8_t*)0x7fff001fef3c = t320;
    *(uint8_t*)0x7fff001fef3b = t321;
    *(uint8_t*)0x7fff001fef3a = t322;
    *(uint8_t*)0x7fff001fef39 = t323;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t324;
    *(uint8_t*)0x7fff001fef46 = t325;
    *(uint8_t*)0x7fff001fef45 = t326;
    *(uint8_t*)0x7fff001fef44 = t327;
    *(uint8_t*)0x7fff001fef43 = t328;
    *(uint8_t*)0x7fff001fef42 = t329;
    *(uint8_t*)0x7fff001fef41 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef97 = t338;
    *(uint8_t*)0x7fff001fef96 = t339;
    *(uint8_t*)0x7fff001fef95 = t340;
    *(uint8_t*)0x7fff001fef94 = t341;
    *(uint8_t*)0x7fff001fef93 = t342;
    *(uint8_t*)0x7fff001fef92 = t343;
    *(uint8_t*)0x7fff001fef91 = t344;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t345;
    *(uint8_t*)0x7fff001fef9e = t346;
    *(uint8_t*)0x7fff001fef9d = t347;
    *(uint8_t*)0x7fff001fef9c = t348;
    *(uint8_t*)0x7fff001fef9b = t349;
    *(uint8_t*)0x7fff001fef9a = t350;
    *(uint8_t*)0x7fff001fef99 = t351;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t352;
    *(uint8_t*)0x7fff001fefb6 = t353;
    *(uint8_t*)0x7fff001fefb5 = t354;
    *(uint8_t*)0x7fff001fefb4 = t355;
    *(uint8_t*)0x7fff001fefb3 = t356;
    *(uint8_t*)0x7fff001fefb2 = t357;
    *(uint8_t*)0x7fff001fefb1 = t358;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403dd6d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427f3b5e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427f3b6f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412d2bdc: push rbp
    *(uint8_t*)0x7fff001fee37 = t331;
    *(uint8_t*)0x7fff001fee36 = t332;
    *(uint8_t*)0x7fff001fee35 = t333;
    *(uint8_t*)0x7fff001fee34 = t334;
    *(uint8_t*)0x7fff001fee33 = t335;
    *(uint8_t*)0x7fff001fee32 = t336;
    *(uint8_t*)0x7fff001fee31 = t337;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412d2c01: cmp r15, rax
    *(bytes<0>*)<sym> = 0x54db6e7fecbfea13;

    // 0x1412d2c04: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412d2c14: cmp r15, rax
    *(bytes<0>*)<sym> = 0x54db6e7fecbfea14;

    // 0x1412d2c1a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x1412d2c37: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1412d2c50: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2840;

    // 0x1412d2cdf: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2901;

    // 0x1412d2d02: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3018;

    // 0x1412d2d64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d2d88: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3220;

    // 0x1412d2da3: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x222db56ecc7d2b8;

    // 0x1412d2dad: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3291;

    // 0x1412d2dde: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3355;

    // 0x1412d2dfb: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t359;
    *(uint8_t*)0x7fff001fed0e = t360;
    *(uint8_t*)0x7fff001fed0d = t361;
    *(uint8_t*)0x7fff001fed0c = t362;
    *(uint8_t*)0x7fff001fed0b = t363;
    *(uint8_t*)0x7fff001fed0a = t364;
    *(uint8_t*)0x7fff001fed09 = t365;
    *(uint64_t*)0x7fff001fed08 = v3374;

    // 0x1412d2e06: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x89;
    *(uint8_t*)0x7fff001feda6 = 0x33;
    *(uint8_t*)0x7fff001feda5 = 0xb5;
    *(uint8_t*)0x7fff001feda4 = 0xf2;
    *(uint8_t*)0x7fff001feda3 = 0x4d;
    *(uint8_t*)0x7fff001feda2 = 0x86;
    *(uint8_t*)0x7fff001feda1 = 0x98;
    *(uint64_t*)0x7fff001feda0 = v3393;

    // 0x1412d2e12: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t366;
    *(uint8_t*)0x7fff001fed76 = t367;
    *(uint8_t*)0x7fff001fed75 = t368;
    *(uint8_t*)0x7fff001fed74 = t369;
    *(uint8_t*)0x7fff001fed73 = t370;
    *(uint8_t*)0x7fff001fed72 = t371;
    *(uint8_t*)0x7fff001fed71 = t372;
    *(uint64_t*)0x7fff001fed70 = v3406;

    // 0x1412d2e1e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t373;
    *(uint8_t*)0x7fff001fed66 = t374;
    *(uint8_t*)0x7fff001fed65 = t375;
    *(uint8_t*)0x7fff001fed64 = t376;
    *(uint8_t*)0x7fff001fed63 = t377;
    *(uint8_t*)0x7fff001fed62 = t378;
    *(uint8_t*)0x7fff001fed61 = t379;
    *(uint64_t*)0x7fff001fed60 = v3419;

    // 0x1412d2e3d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t380;
    *(uint8_t*)0x7fff001fed36 = t381;
    *(uint8_t*)0x7fff001fed35 = t382;
    *(uint8_t*)0x7fff001fed34 = t383;
    *(uint8_t*)0x7fff001fed33 = t384;
    *(uint8_t*)0x7fff001fed32 = t385;
    *(uint8_t*)0x7fff001fed31 = t386;
    *(uint64_t*)0x7fff001fed30 = v3436;

    // 0x1412d2e54: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t387;
    *(uint8_t*)0x7fff001fed26 = t388;
    *(uint8_t*)0x7fff001fed25 = t389;
    *(uint8_t*)0x7fff001fed24 = t390;
    *(uint8_t*)0x7fff001fed23 = t391;
    *(uint8_t*)0x7fff001fed22 = t392;
    *(uint8_t*)0x7fff001fed21 = t393;
    *(uint64_t*)0x7fff001fed20 = v3451;

    // 0x1412d2e63: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t394;
    *(uint8_t*)0x7fff001fed16 = t395;
    *(uint8_t*)0x7fff001fed15 = t396;
    *(uint8_t*)0x7fff001fed14 = t397;
    *(uint8_t*)0x7fff001fed13 = t398;
    *(uint8_t*)0x7fff001fed12 = t399;
    *(uint8_t*)0x7fff001fed11 = t400;
    *(uint64_t*)0x7fff001fed10 = v3464;

    // 0x1412d2e6e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3477;

    // 0x1412d2e89: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3434;

    // 0x1412d2e90: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3514;

    // 0x1412d2ef8: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t401;
    *(uint8_t*)0x7fff001fedfe = t402;
    *(uint8_t*)0x7fff001fedfd = t403;
    *(uint8_t*)0x7fff001fedfc = t404;
    *(uint8_t*)0x7fff001fedfb = t405;
    *(uint8_t*)0x7fff001fedfa = t406;
    *(uint8_t*)0x7fff001fedf9 = t407;
    *(uint64_t*)0x7fff001fedf8 = v3432;

    // 0x1412d2f0d: and r11d, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1412d2f2e: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1412d2f3f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t409;
    *(uint8_t*)0x7fff001fed3e = t410;
    *(uint8_t*)0x7fff001fed3d = t411;
    *(uint8_t*)0x7fff001fed3c = t412;
    *(uint8_t*)0x7fff001fed3b = t413;
    *(uint8_t*)0x7fff001fed3a = t414;
    *(uint8_t*)0x7fff001fed39 = t415;
    *(uint64_t*)0x7fff001fed38 = v3632;

    // 0x1412d2f4a: cmp r10, r14
    *(bytes<0>*)<sym> = t416;

    // 0x1412d2f4d: adc r13d, r12d
    *(bytes<0>*)<sym> = t417;

    // 0x1412d2f53: cmp r10, r9
    *(bytes<0>*)<sym> = t418;

    // 0x1412d2f56: sbb r13d, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x1412d2f60: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t420;
    *(uint8_t*)0x7fff001fed46 = t421;
    *(uint8_t*)0x7fff001fed45 = t422;
    *(uint8_t*)0x7fff001fed44 = t423;
    *(uint8_t*)0x7fff001fed43 = t424;
    *(uint8_t*)0x7fff001fed42 = t425;
    *(uint8_t*)0x7fff001fed41 = t426;
    *(uint64_t*)0x7fff001fed40 = v3818;

    // 0x1412d2f74: mov qword ptr [r8 + rsi], rcx
    *(uint8_t*)0x7fff001ff03f = t427;
    *(uint8_t*)0x7fff001ff03e = t428;
    *(uint8_t*)0x7fff001ff03d = t429;
    *(uint8_t*)0x7fff001ff03c = t430;
    *(uint8_t*)0x7fff001ff03b = t431;
    *(uint8_t*)0x7fff001ff03a = t432;
    *(uint8_t*)0x7fff001ff039 = t433;
    *(uint64_t*)0x7fff001ff038 = v3850;

    // 0x1412d2ff8: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x25;
    *(uint8_t*)0x7fff001fed2e = 0xb1;
    *(uint8_t*)0x7fff001fed2d = 0xd3;
    *(uint8_t*)0x7fff001fed2c = 0xb4;
    *(uint8_t*)0x7fff001fed2b = 0xde;
    *(uint8_t*)0x7fff001fed2a = 0xd5;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3984;

    // 0x1412d3002: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x6e;
    *(uint8_t*)0x7fff001fed6e = 0x67;
    *(uint8_t*)0x7fff001fed6d = 0xed;
    *(uint8_t*)0x7fff001fed6c = 0xfb;
    *(uint8_t*)0x7fff001fed6b = 0x86;
    *(uint8_t*)0x7fff001fed6a = 0xfd;
    *(uint8_t*)0x7fff001fed69 = 0xd0;
    *(uint64_t*)0x7fff001fed68 = v3975;

    // 0x1412d3016: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x2b;
    *(uint8_t*)0x7fff001fed5e = 0x8a;
    *(uint8_t*)0x7fff001fed5d = 0x20;
    *(uint8_t*)0x7fff001fed5c = 0xba;
    *(uint8_t*)0x7fff001fed5b = 0xc9;
    *(uint8_t*)0x7fff001fed5a = 0xdb;
    *(uint8_t*)0x7fff001fed59 = 0xdb;
    *(uint64_t*)0x7fff001fed58 = v4023;

    // 0x1412d3042: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xd4;
    *(uint8_t*)0x7fff001fed56 = 0x75;
    *(uint8_t*)0x7fff001fed55 = 0xdf;
    *(uint8_t*)0x7fff001fed54 = 0x45;
    *(uint8_t*)0x7fff001fed53 = 0x36;
    *(uint8_t*)0x7fff001fed52 = 0x24;
    *(uint8_t*)0x7fff001fed51 = 0x24;
    *(uint64_t*)0x7fff001fed50 = v4066;

    // 0x1412d304c: mov qword ptr [r9 + r8], rsi
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4085;

    // 0x1412d30b2: mov qword ptr [r10 + r9], rsi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4085;

    // 0x1412d3107: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4307;

    // 0x1412d321e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4627;

    // 0x1412d328e: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4415;

    // 0x1412d32d1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
    *(uint64_t*)0x7fff001fee20 = v4828;

    // 0x1412d333c: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x83;
    *(uint8_t*)0x7fff001fedce = 0x98;
    *(uint8_t*)0x7fff001fedcd = 0x72;
    *(uint8_t*)0x7fff001fedcc = 0x4e;
    *(uint8_t*)0x7fff001fedcb = 0x56;
    *(uint8_t*)0x7fff001fedca = 0x29;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1412d336c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5008;

    // 0x1412d33a6: mov dword ptr [rsi + rax], r9d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x9;
    *(uint8_t*)0x7fff001ff021 = 0x27;
    *(uint8_t*)0x7fff001ff020 = 0xc0;
    *(uint32_t*)0x7fff001ff020 = 0x927c0;

    // 0x1412d33c0: cmp r12, rax
    *(bytes<0>*)<sym> = t441;

    // 0x1412d33f2: and r9d, ebx
    *(bytes<0>*)<sym> = t442;

    // 0x1412d33f8: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t443;
    *(uint8_t*)0x7fff001fedb6 = t444;
    *(uint8_t*)0x7fff001fedb5 = t445;
    *(uint8_t*)0x7fff001fedb4 = t446;
    *(uint8_t*)0x7fff001fedb3 = t447;
    *(uint8_t*)0x7fff001fedb2 = t448;
    *(uint8_t*)0x7fff001fedb1 = t449;
    *(uint64_t*)0x7fff001fedb0 = v5170;

    // 0x1412d3442: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe2;
    *(uint8_t*)0x7fff001fed86 = 0x81;
    *(uint8_t*)0x7fff001fed85 = 0xbf;
    *(uint8_t*)0x7fff001fed84 = 0xef;
    *(uint8_t*)0x7fff001fed83 = 0x3a;
    *(uint8_t*)0x7fff001fed82 = 0xc;
    *(uint8_t*)0x7fff001fed81 = 0x3e;
    *(uint64_t*)0x7fff001fed80 = v5261;

    // 0x1412d3488: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xf4;
    *(uint8_t*)0x7fff001fed8e = 0x1;
    *(uint8_t*)0x7fff001fed8d = 0x49;
    *(uint8_t*)0x7fff001fed8c = 0x13;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0xa8;
    *(uint8_t*)0x7fff001fed89 = 0x8c;
    *(uint64_t*)0x7fff001fed88 = v5343;

    // 0x1412d3497: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
    *(uint64_t*)0x7fff001fee20 = v5363;

    // 0x1412d34a5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5382;

    // 0x1412d34f9: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5475;

    // 0x1412d351c: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x56;
    *(uint8_t*)0x7fff001fed96 = 0x7b;
    *(uint8_t*)0x7fff001fed95 = 0x68;
    *(uint8_t*)0x7fff001fed94 = 0x49;
    *(uint8_t*)0x7fff001fed93 = 0x15;
    *(uint8_t*)0x7fff001fed92 = 0x6a;
    *(uint8_t*)0x7fff001fed91 = 0xf1;
    *(uint64_t*)0x7fff001fed90 = v5519;

    // 0x1412d3533: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5543;

    // 0x1412d3566: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x41;
    *(uint8_t*)0x7fff001fed7e = 0xd1;
    *(uint8_t*)0x7fff001fed7d = 0xa7;
    *(uint8_t*)0x7fff001fed7c = 0x65;
    *(uint8_t*)0x7fff001fed7b = 0xd4;
    *(uint8_t*)0x7fff001fed7a = 0x3f;
    *(uint8_t*)0x7fff001fed79 = 0x90;
    *(uint64_t*)0x7fff001fed78 = v5614;

    // 0x1412d3587: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5654;

    // 0x1412d35bc: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x85;
    *(uint8_t*)0x7fff001fee0e = 0x89;
    *(uint8_t*)0x7fff001fee0d = 0x1e;
    *(uint8_t*)0x7fff001fee0c = 0x5c;
    *(uint8_t*)0x7fff001fee0b = 0x6a;
    *(uint8_t*)0x7fff001fee0a = 0xa1;
    *(uint8_t*)0x7fff001fee09 = 0x26;
    *(uint64_t*)0x7fff001fee08 = v5723;

    // 0x1412d35e3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t457;
    *(uint8_t*)0x7fff001fed9e = t458;
    *(uint8_t*)0x7fff001fed9d = t459;
    *(uint8_t*)0x7fff001fed9c = t460;
    *(uint8_t*)0x7fff001fed9b = t461;
    *(uint8_t*)0x7fff001fed9a = t462;
    *(uint8_t*)0x7fff001fed99 = t463;
    *(uint64_t*)0x7fff001fed98 = v5777;

    // 0x1412d3668: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5933;

    // 0x1412d367f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6cd4088354dcc94f;

    // 0x1412d36c5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xce8e66ecd18b0014;

    // 0x1412d3701: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x59b03b037b5580a2;

    // 0x1412d3739: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6181;

    // 0x1412d3747: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0xaf;
    *(uint8_t*)0x7fff001fee06 = 0x61;
    *(uint8_t*)0x7fff001fee05 = 0xb5;
    *(uint8_t*)0x7fff001fee04 = 0xa6;
    *(uint8_t*)0x7fff001fee03 = 0x3c;
    *(uint8_t*)0x7fff001fee02 = 0xf4;
    *(uint8_t*)0x7fff001fee01 = 0xe1;
    *(uint64_t*)0x7fff001fee00 = v6210;

    // 0x1412d379a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t464;
    *(uint8_t*)0x7fff001fee26 = t465;
    *(uint8_t*)0x7fff001fee25 = t466;
    *(uint8_t*)0x7fff001fee24 = t467;
    *(uint8_t*)0x7fff001fee23 = t468;
    *(uint8_t*)0x7fff001fee22 = t469;
    *(uint8_t*)0x7fff001fee21 = t470;
    *(uint64_t*)0x7fff001fee20 = v6336;

    // 0x1412d37a7: mov eax, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x1412d37aa: and eax, ecx
    *(bytes<0>*)<sym> = t472;

    // 0x1412d37ac: add eax, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1412d37ae: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t474;

    // 0x1412d37b8: and edx, r12d
    *(bytes<0>*)<sym> = t475;

    // 0x1412d37bb: neg eax
    *(bytes<0>*)<sym> = t476;

    // 0x1412d37bd: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t477;

    // 0x1412d37c1: add r9d, 0xcfac7
    *(bytes<0>*)<sym> = t478;

    // 0x1412d37c8: and r9d, r12d
    *(bytes<0>*)<sym> = t479;

    // 0x1412d37d9: and r14d, 0x10d91e
    *(bytes<0>*)<sym> = t480;

    // 0x1412d37e3: cmp edx, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1412d37ec: cmp r9d, edx
    *(bytes<0>*)<sym> = t482;

    // 0x1412d37f3: add eax, r10d
    *(bytes<0>*)<sym> = t483;

    // 0x1412d37f6: mov dword ptr [rbp - 0x50], r10d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = t484;

    // 0x1412d37ff: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t485;

    // 0x1412d3804: sub esi, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x1412d3807: sub esi, r13d
    *(bytes<0>*)<sym> = t487;

    // 0x1412d3813: and edx, r12d
    *(bytes<0>*)<sym> = t488;

    // 0x1412d3816: and ebx, r12d
    *(bytes<0>*)<sym> = t489;

    // 0x1412d3827: and r15d, 0x1dd8cb
    *(bytes<0>*)<sym> = t490;

    // 0x1412d3830: cmp edx, ecx
    *(bytes<0>*)<sym> = t491;

    // 0x1412d3839: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t492;

    // 0x1412d3842: mov ecx, r11d
    *(bytes<0>*)<sym> = t493;

    // 0x1412d3845: and ecx, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x1412d3848: or ecx, edi
    *(bytes<0>*)<sym> = t495;

    // 0x1412d384d: cmp ebx, edx
    *(bytes<0>*)<sym> = t496;

    // 0x1412d3853: or r14d, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x1412d3856: neg r14d
    *(bytes<0>*)<sym> = t498;

    // 0x1412d385b: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t499;

    // 0x1412d3865: add ecx, esi
    *(bytes<0>*)<sym> = t500;

    // 0x1412d3874: mov r9d, edx
    *(bytes<0>*)<sym> = t501;

    // 0x1412d3877: and r9d, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x1412d387a: or r9d, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x1412d3882: lea eax, [rcx + rbx]
    *(bytes<0>*)<sym> = t504;

    // 0x1412d3887: and esi, r12d
    *(bytes<0>*)<sym> = t505;

    // 0x1412d388a: sub eax, r15d
    *(bytes<0>*)<sym> = t506;

    // 0x1412d388d: sub eax, r9d
    *(bytes<0>*)<sym> = t507;

    // 0x1412d3890: and r12d, eax
    *(bytes<0>*)<sym> = t508;

    // 0x1412d38a5: xor r8d, eax
    *(bytes<0>*)<sym> = t509;

    // 0x1412d38af: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t510;

    // 0x1412d38bb: cmp esi, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x1412d38cb: add r9d, r15d
    *(bytes<0>*)<sym> = t512;

    // 0x1412d38ce: neg r9d
    *(bytes<0>*)<sym> = t513;

    // 0x1412d38d1: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t514;

    // 0x1412d38de: cmp r12d, esi
    *(bytes<0>*)<sym> = t515;

    // 0x1412d38e8: movzx eax, dl
    *(bytes<0>*)<sym> = t516;
    *(bytes<0>*)<sym> = t517;

    // 0x1412d394f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7042;

    // 0x1412d3999: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t518;
    *(uint8_t*)0x7fff001fedee = t519;
    *(uint8_t*)0x7fff001feded = t520;
    *(uint8_t*)0x7fff001fedec = t521;
    *(uint8_t*)0x7fff001fedeb = t522;
    *(uint8_t*)0x7fff001fedea = t523;
    *(uint8_t*)0x7fff001fede9 = t524;
    *(uint64_t*)0x7fff001fede8 = v7149;

    // 0x1412d3a91: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t525;
    *(uint8_t*)0x7fff001fee46 = t526;
    *(uint8_t*)0x7fff001fee45 = t527;
    *(uint8_t*)0x7fff001fee44 = t528;
    *(uint8_t*)0x7fff001fee43 = t529;
    *(uint8_t*)0x7fff001fee42 = t530;
    *(uint8_t*)0x7fff001fee41 = t531;
    *(uint64_t*)0x7fff001fee40 = v7435;

    // 0x1412d3a95: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t532;
    *(uint8_t*)0x7fff001fee4e = t533;
    *(uint8_t*)0x7fff001fee4d = t534;
    *(uint8_t*)0x7fff001fee4c = t535;
    *(uint8_t*)0x7fff001fee4b = t536;
    *(uint8_t*)0x7fff001fee4a = t537;
    *(uint8_t*)0x7fff001fee49 = t538;
    *(uint64_t*)0x7fff001fee48 = v7120;

    // 0x1412d3a9a: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t539;
    *(uint8_t*)0x7fff001fee76 = t540;
    *(uint8_t*)0x7fff001fee75 = t541;
    *(uint8_t*)0x7fff001fee74 = t542;
    *(uint8_t*)0x7fff001fee73 = t543;
    *(uint8_t*)0x7fff001fee72 = t544;
    *(uint8_t*)0x7fff001fee71 = t545;
    *(uint64_t*)0x7fff001fee70 = v7367;

    // 0x1412d3afb: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v7588;

    // 0x1412d3b4a: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7685;

    // 0x1412d3ba3: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t553;
    *(uint8_t*)0x7fff001fef46 = t554;
    *(uint8_t*)0x7fff001fef45 = t555;
    *(uint8_t*)0x7fff001fef44 = t556;
    *(uint8_t*)0x7fff001fef43 = t557;
    *(uint8_t*)0x7fff001fef42 = t558;
    *(uint8_t*)0x7fff001fef41 = t559;
    *(uint64_t*)0x7fff001fef40 = v7796;

    // 0x1412d3bcb: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t560;
    *(uint8_t*)0x7fff001fef96 = t561;
    *(uint8_t*)0x7fff001fef95 = t562;
    *(uint8_t*)0x7fff001fef94 = t563;
    *(uint8_t*)0x7fff001fef93 = t564;
    *(uint8_t*)0x7fff001fef92 = t565;
    *(uint8_t*)0x7fff001fef91 = t566;
    *(uint64_t*)0x7fff001fef90 = v7859;

    // 0x1412d3c00: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t567;
    *(uint8_t*)0x7fff001fef9e = t568;
    *(uint8_t*)0x7fff001fef9d = t569;
    *(uint8_t*)0x7fff001fef9c = t570;
    *(uint8_t*)0x7fff001fef9b = t571;
    *(uint8_t*)0x7fff001fef9a = t572;
    *(uint8_t*)0x7fff001fef99 = t573;
    *(uint64_t*)0x7fff001fef98 = v7918;

    // 0x1412d3ca0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t574;
    *(uint8_t*)0x7fff001fefb6 = t575;
    *(uint8_t*)0x7fff001fefb5 = t576;
    *(uint8_t*)0x7fff001fefb4 = t577;
    *(uint8_t*)0x7fff001fefb3 = t578;
    *(uint8_t*)0x7fff001fefb2 = t579;
    *(uint8_t*)0x7fff001fefb1 = t580;
    *(uint64_t*)0x7fff001fefb0 = v8120;

    // 0x1412d3d0d: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8237;

    // 0x1404592ff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x93;
    *(uint64_t*)0x7fff001fee38 = 0x140459304;

    // 0x14045930c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x93;
    *(uint64_t*)0x7fff001feff8 = 0x140459310;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t581;
    *(uint8_t*)0x7fff001feff6 = t582;
    *(uint8_t*)0x7fff001feff5 = t583;
    *(uint8_t*)0x7fff001feff4 = t584;
    *(uint8_t*)0x7fff001feff3 = t585;
    *(uint8_t*)0x7fff001feff2 = t586;
    *(uint8_t*)0x7fff001feff1 = t587;
    *(uint64_t*)0x7fff001feff0 = v8544;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t588;
    *(uint8_t*)0x7fff001fefee = t589;
    *(uint8_t*)0x7fff001fefed = t590;
    *(uint8_t*)0x7fff001fefec = t591;
    *(uint8_t*)0x7fff001fefeb = t592;
    *(uint8_t*)0x7fff001fefea = t593;
    *(uint8_t*)0x7fff001fefe9 = t594;
    *(uint64_t*)0x7fff001fefe8 = v8520;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t595;
    *(uint8_t*)0x7fff001fefe6 = t596;
    *(uint8_t*)0x7fff001fefe5 = t597;
    *(uint8_t*)0x7fff001fefe4 = t598;
    *(uint8_t*)0x7fff001fefe3 = t599;
    *(uint8_t*)0x7fff001fefe2 = t600;
    *(uint8_t*)0x7fff001fefe1 = t601;
    *(uint64_t*)0x7fff001fefe0 = v8542;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8518;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t602;
    *(uint8_t*)0x7fff001fefd6 = t603;
    *(uint8_t*)0x7fff001fefd5 = t604;
    *(uint8_t*)0x7fff001fefd4 = t605;
    *(uint8_t*)0x7fff001fefd3 = t606;
    *(uint8_t*)0x7fff001fefd2 = t607;
    *(uint8_t*)0x7fff001fefd1 = t608;
    *(uint64_t*)0x7fff001fefd0 = v8528;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t609;
    *(uint8_t*)0x7fff001fefce = t610;
    *(uint8_t*)0x7fff001fefcd = t611;
    *(uint8_t*)0x7fff001fefcc = t612;
    *(uint8_t*)0x7fff001fefcb = t613;
    *(uint8_t*)0x7fff001fefca = t614;
    *(uint8_t*)0x7fff001fefc9 = t615;
    *(uint64_t*)0x7fff001fefc8 = v8560;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t616;
    *(uint8_t*)0x7fff001fefc6 = t617;
    *(uint8_t*)0x7fff001fefc5 = t618;
    *(uint8_t*)0x7fff001fefc4 = t619;
    *(uint8_t*)0x7fff001fefc3 = t620;
    *(uint8_t*)0x7fff001fefc2 = t621;
    *(uint8_t*)0x7fff001fefc1 = t622;
    *(uint64_t*)0x7fff001fefc0 = v8550;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t623;
    *(uint8_t*)0x7fff001fefbe = t624;
    *(uint8_t*)0x7fff001fefbd = t625;
    *(uint8_t*)0x7fff001fefbc = t626;
    *(uint8_t*)0x7fff001fefbb = t627;
    *(uint8_t*)0x7fff001fefba = t628;
    *(uint8_t*)0x7fff001fefb9 = t629;
    *(uint64_t*)0x7fff001fefb8 = v8558;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t630;
    *(uint8_t*)0x7fff001fef16 = t631;
    *(uint8_t*)0x7fff001fef15 = t632;
    *(uint8_t*)0x7fff001fef14 = t633;
    *(uint8_t*)0x7fff001fef13 = t634;
    *(uint8_t*)0x7fff001fef12 = t635;
    *(uint8_t*)0x7fff001fef11 = t636;
    *(uint64_t*)0x7fff001fef10 = v8564;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t637;
    *(uint8_t*)0xc7ac146427047829 = t637;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t638;
    *(uint8_t*)0xc7ac146427047829 = t638;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t639;
    *(uint8_t*)0xc7ac146427047829 = t639;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t640;
    *(uint8_t*)0xc7ac146427047829 = t640;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t641;
    *(uint8_t*)0xc7ac146427047829 = t641;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t642;
    *(uint8_t*)0xc7ac146427047829 = t642;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t643;
    *(uint8_t*)0xc7ac146427047829 = t643;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t644;
    *(uint8_t*)0xc7ac146427047829 = t644;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t645;
    *(uint8_t*)0xc7ac146427047829 = t645;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t646;
    *(uint8_t*)0xc7ac146427047829 = t646;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t647;
    *(uint8_t*)0xc7ac146427047829 = t647;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t648;
    *(uint8_t*)0xc7ac146427047829 = t648;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t649;
    *(uint8_t*)0xc7ac146427047829 = t649;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t650;
    *(uint8_t*)0xc7ac146427047829 = t650;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t651;
    *(uint8_t*)0xc7ac146427047829 = t651;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t652;
    *(uint8_t*)0xc7ac146427047829 = t652;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t653;
    *(uint8_t*)0xc7ac146427047829 = t653;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t654;
    *(uint8_t*)0xc7ac146427047829 = t654;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t655;
    *(uint8_t*)0xc7ac146427047829 = t655;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t656;
    *(uint8_t*)0xc7ac146427047829 = t656;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t657;
    *(uint8_t*)0xc7ac146427047829 = t657;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t658;
    *(uint8_t*)0xc7ac146427047829 = t658;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t659;
    *(uint8_t*)0xc7ac146427047829 = t659;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t660;
    *(uint8_t*)0xc7ac146427047829 = t660;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t661;
    *(uint8_t*)0xc7ac146427047829 = t661;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t662;
    *(uint8_t*)0xc7ac146427047829 = t662;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t663;
    *(uint8_t*)0xc7ac146427047829 = t663;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t664;
    *(uint8_t*)0xc7ac146427047829 = t664;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t665;
    *(uint8_t*)0xc7ac146427047829 = t665;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t666;
    *(uint8_t*)0xc7ac146427047829 = t666;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t667;
    *(uint8_t*)0xc7ac146427047829 = t667;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t668;
    *(uint8_t*)0xc7ac146427047829 = t668;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t669;
    *(uint8_t*)0xc7ac146427047829 = t669;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t670;
    *(uint8_t*)0xc7ac146427047829 = t670;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t671;
    *(uint8_t*)0xc7ac146427047829 = t671;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t672;
    *(uint8_t*)0xc7ac146427047829 = t672;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t673;
    *(uint8_t*)0xc7ac146427047829 = t673;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t674;
    *(uint8_t*)0xc7ac146427047829 = t674;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t675;
    *(uint8_t*)0xc7ac146427047829 = t675;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t676;
    *(uint8_t*)0xc7ac146427047829 = t676;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t677;
    *(uint8_t*)0xc7ac146427047829 = t677;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t678;
    *(uint8_t*)0xc7ac146427047829 = t678;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t679;
    *(uint8_t*)0xc7ac146427047829 = t679;
```
