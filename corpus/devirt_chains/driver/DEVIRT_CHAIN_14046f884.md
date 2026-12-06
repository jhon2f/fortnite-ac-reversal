# Devirtualized pseudocode — chain driver_14046f884

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046f884` |
| seed | `0xbe048f863e7754cd` |
| insns_emulated | `3893` |
| expected_insns | `1177` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a84` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1116 |
| raw mem_writes | 6754 |
| stmts after lifting | 2720 |
| constant-only writes before fold | 1412 |
| constant-only writes after fold  | 1412 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 818 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a86
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3104)
    t2 = (v3158 * v3112)
    t3 = (v3426 - v3160)
    t4 = (v3160 + v3084)
    t5 = (v3456 - v3442)
    t6 = (v3479 + v3471)
    t7 = (v3442 + v3405)
    t8 = (v3634 * v3636)
    t9 = (v3650 - v3638)
   t10 = (v3638 + v3605)
   t11 = (v3693 - v3666)
   t12 = (v3695 + v3686)
   t13 = (v3723 + v3715)
   t14 = (v3733 + v3612)
   t15 = (v3793 * v3636)
   t16 = (v3801 - v3811)
   t17 = (v3811 + v3776)
   t18 = (v3676 - v3823)
   t19 = (v3840 + v3833)
   t20 = (v3868 + v3860)
   t21 = (v3823 + v3612)
   t22 = (v3940 * v3809)
   t23 = (v3921 + v3948)
   t24 = (v3954 - v3961)
   t25 = (v3977 + v3969)
   t26 = (v3987 - v3948)
   t27 = (v3961 + v3489)
   t28 = (v4414 * v4410)
   t29 = (v4412 * v4431)
   t30 = (v4455 + v4433)
   t31 = (v4457 + v4437)
   t32 = (v4612 ^ v4608)
   t33 = (v4614 * v4608)
   t34 = (v4625 >> 0x3c)
   t35 = (v4651 >> 0x18)
   t36 = zext<?>(v4662)
   t37 = (v4655 >> (zext<64>(extract<7:0>(v4627)) & 0x3f))
   t38 = (v4665 ^ v4621)
   t39 = (v4672 * v4608)
   t40 = (v4685 ^ v4683)
   t41 = (v4689 * v4683)
   t42 = (v4700 >> 0x3c)
   t43 = (v4709 >> 0x18)
   t44 = zext<?>(v4720)
   t45 = (v4713 >> (zext<64>(extract<7:0>(v4702)) & 0x3f))
   t46 = (v4723 ^ v4696)
   t47 = (v4730 * v4683)
   t48 = (v4679 ^ v4737)
   t49 = (v4748 ^ v4741)
   t50 = (v4772 ^ v4770)
   t51 = (v4774 * v4770)
   t52 = (v4785 >> 0x3c)
   t53 = (v4794 >> 0x18)
   t54 = zext<?>(v4805)
   t55 = (v4798 >> (zext<64>(extract<7:0>(v4787)) & 0x3f))
   t56 = (v4808 ^ v4781)
   t57 = (v4815 * v4770)
   t58 = (v4822 ^ v4737)
   t59 = (v4833 ^ v4826)
   t60 = (v4913 + v4905)
   t61 = (v4929 | v4842)
   t62 = concat(0x0, ((v4936 == 1) ? 0x1 : 0x0))
   t63 = (v4687 ^ v4940)
   t64 = (v4944 * v4940)
   t65 = (v4955 >> 0x3c)
   t66 = (v4964 >> 0x18)
   t67 = zext<?>(v4975)
   t68 = (v4968 >> (zext<64>(extract<7:0>(v4957)) & 0x3f))
   t69 = (v4978 ^ v4951)
   t70 = (v4985 * v4940)
   t71 = (v4992 ^ v4737)
   t72 = (v5010 ^ v5003)
   t73 = concat(0x0, ((v5024 == 1) ? 0x1 : 0x0))
   t74 = (v5043 ^ v5041)
   t75 = (v5045 * v5041)
   t76 = (v5056 >> 0x3c)
   t77 = (v5065 >> 0x18)
   t78 = zext<?>(v5076)
   t79 = (v5069 >> (zext<64>(extract<7:0>(v5058)) & 0x3f))
   t80 = (v5079 ^ v5052)
   t81 = (v5106 * v5041)
   t82 = (v5113 ^ v4737)
   t83 = (v5117 + v4905)
   t84 = (v5151 + v5143)
   t85 = (v5270 + v5197)
   t86 = (v4905 + v5647)
   t87 = (v5697 + v5689)
   t88 = (v5707 + v3208)
   t89 = (v5733 + v5745)
   t90 = (v5863 * v5842)
   t91 = (v6682 - v6690)
   t92 = (v6702 - v6690)
   t93 = (v6780 - v6782)
   t94 = (v6792 * v6784)
   t95 = (v6798 - v6782)
   t96 = (v6782 + v6794)
   t97 = (v6800 + v6818)
   t98 = (v6836 - v6794)
   t99 = (v6784 - v6794)
  t100 = -(v6944)
  t101 = (v6998 - v7000)
  t102 = (v6955 & v7033)
  t103 = (v6944 >> 0x28)
  t104 = zext<?>(v7067)
  t105 = zext<?>(v7083)
  t106 = zext<?>(v7107)
  t107 = (v7108 << 0x28)
  t108 = (v7130 - v7123)
  t109 = (v7167 * v7132)
  t110 = (v7174 + v7123)
  t111 = zext<?>(v7199)
  t112 = concat(extract<63:8>(v7237), (extract<7:0>(v3104) ^ 0x1))
  t113 = concat(extract<63:8>(v7051), 0x1)
  t114 = concat(extract<63:8>(v7140), 0xac)
  t115 = concat(extract<63:8>(v7140), 0xad)
  t116 = zext<?>(v7258)
  t117 = concat(extract<63:8>(v7261), (v7257 & 0xad))
  t118 = -(v7270)
  t119 = (v7300 | v4835)
  t120 = (v7302 | v4750)
  t121 = concat(0xcbfdd45602e63e, ((v7314 == 0) ? 0x1 : 0x0))
  t122 = concat(0xcbfdd45602e63e, (((v7314 == 0) ? 0x1 : 0x0) | 0x1))
  t123 = concat(0xcbfdd45602e63e, ((((v7314 == 0) ? 0x1 : 0x0) | 0x1) & (v7257 & 0xad)))
  t124 = zext<?>(v7350)
  t125 = zext<?>(v7353)
  t126 = (v7361 * v7274)
  t127 = (v7368 + v7270)
  t128 = (v6772 - v7391)
  t129 = (v7393 + v6818)
  t130 = (v7413 - v7391)
  t131 = (v7462 - v7464)
  t132 = (v7510 * v7197)
  t133 = (v7523 * v7197)
  t134 = (v7536 * v7530)
  t135 = (v7538 + v7512)
  t136 = (v7197 * v7534)
  t137 = (v7550 + v3549)
  t138 = (v7530 * v7508)
  t139 = (v7562 + v7554)
  t140 = (v7607 * v7588)
  t141 = zext<?>(v7626)
  t142 = zext<?>(v7629)
  t143 = zext<?>(v7637)
  t144 = zext<?>(v7648)
  t145 = zext<?>(v7653)
  t146 = zext<?>(v7661)
  t147 = zext<?>(v7670)
  t148 = zext<?>(v7673)
  t149 = zext<?>(v7682)
  t150 = (v7690 >> 0x15)
  t151 = (v7699 >> 0x14)
  t152 = zext<?>(v7708)
  t153 = concat(0x0, ((v7725 == 1) ? 0x1 : 0x0))
  t154 = concat(0x0, (((~(v7742) & ~(v7746)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7750)
  t156 = zext<?>(v7759)
  t157 = zext<?>(v7771)
  t158 = zext<?>(v7776)
  t159 = zext<?>(v7785)
  t160 = (v7786 << 0x15)
  t161 = (v7683 | v7796)
  t162 = zext<?>(v7812)
  t163 = zext<?>(v7820)
  t164 = (v7828 >> 0x2a)
  t165 = (v7837 >> 0x29)
  t166 = zext<?>(v7846)
  t167 = concat(0x0, ((v7866 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v7870)
  t169 = zext<?>(v7873)
  t170 = concat(0x0, ((v7890 == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v7898)
  t172 = concat(0x0, (((~(v7915) & ~(v7919)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v7940)
  t174 = zext<?>(v7949)
  t175 = concat(0x0, ((v7970 == 1) ? 0x1 : 0x0))
  t176 = zext<?>(v7974)
  t177 = (v7803 & v7983)
  t178 = zext<?>(v7992)
  t179 = zext<?>(v7995)
  t180 = zext<?>(v8003)
  t181 = zext<?>(v8013)
  t182 = zext<?>(v8020)
  t183 = zext<?>(v8028)
  t184 = zext<?>(v8037)
  t185 = zext<?>(v8046)
  t186 = (v8038 << 0x2a)
  t187 = (v7985 | v8061)
  t188 = (v8075 >> 0x3f)
  t189 = (v7624 >> 0x3e)
  t190 = zext<?>(v8091)
  t191 = concat(0x1c74, ((v8103 == 1) ? 0x1 : 0x0))
  t192 = concat(0x0, (((v7866 == 1) ? 0x1 : 0x0) & v7766))
  t193 = concat(0x0, (((v7890 == 1) ? 0x1 : 0x0) | (((v7866 == 1) ? 0x1 : 0x0) & v7766)))
  t194 = concat(extract<63:8>(v8077), ((v8130 == 1) ? 0x1 : 0x0))
  t195 = concat(extract<63:8>(v8077), (((v8130 == 1) ? 0x1 : 0x0) & (((v7890 == 1) ? 0x1 : 0x0) | (((v7866 == 1) ? 0x1 : 0x0) & v7766))))
  t196 = concat(extract<63:8>(v8077), ((((v8130 == 1) ? 0x1 : 0x0) & (((v7890 == 1) ? 0x1 : 0x0) | (((v7866 == 1) ? 0x1 : 0x0) & v7766))) | ((v8103 == 1) ? 0x1 : 0x0)))
  t197 = concat(extract<63:8>(v8077), (((((v8130 == 1) ? 0x1 : 0x0) & (((v7890 == 1) ? 0x1 : 0x0) | (((v7866 == 1) ? 0x1 : 0x0) & v7766))) | ((v8103 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8091)))
  t198 = concat(0x0, (((v7970 == 1) ? 0x1 : 0x0) & (((~(v7742) & ~(v7746)) == 1) ? 0x1 : 0x0)))
  t199 = concat(0x0, ((((~(v7915) & ~(v7919)) == 1) ? 0x1 : 0x0) | (((v7970 == 1) ? 0x1 : 0x0) & (((~(v7742) & ~(v7746)) == 1) ? 0x1 : 0x0))))
  t200 = zext<?>(v8169)
  t201 = zext<?>(v8177)
  t202 = concat(0x1c74, ((v8191 == 1) ? 0x1 : 0x0))
  t203 = concat(0x1c74, (((v8191 == 1) ? 0x1 : 0x0) & ((((~(v7915) & ~(v7919)) == 1) ? 0x1 : 0x0) | (((v7970 == 1) ? 0x1 : 0x0) & (((~(v7742) & ~(v7746)) == 1) ? 0x1 : 0x0)))))
  t204 = concat(extract<63:8>(v8342), (((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0))
  t205 = concat(extract<63:8>(v8342), ((((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0) | (((v8191 == 1) ? 0x1 : 0x0) & ((((~(v7915) & ~(v7919)) == 1) ? 0x1 : 0x0) | (((v7970 == 1) ? 0x1 : 0x0) & (((~(v7742) & ~(v7746)) == 1) ? 0x1 : 0x0))))))
  t206 = concat(extract<63:8>(v8342), (((((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0) | (((v8191 == 1) ? 0x1 : 0x0) & ((((~(v7915) & ~(v7919)) == 1) ? 0x1 : 0x0) | (((v7970 == 1) ? 0x1 : 0x0) & (((~(v7742) & ~(v7746)) == 1) ? 0x1 : 0x0))))) ^ (((((v8130 == 1) ? 0x1 : 0x0) & (((v7890 == 1) ? 0x1 : 0x0) | (((v7866 == 1) ? 0x1 : 0x0) & v7766))) | ((v8103 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8091))))
  t207 = zext<?>(v8383)
  t208 = (v8384 << 0x3f)
  t209 = ((extract<0:0>((v8068 >> 0x3f)) == 0) ? v8068 : (v8068 & (v8068 - 0x8000000000000000)))
  t210 = (v8394 | v8386)
  t211 = (v8405 - v8413)
  t212 = (v8427 - v8413)
  t213 = (v8708 * v8716)
  t214 = (v8724 * v8716)
  t215 = (v8736 + v8732)
  t216 = (v8758 + v8750)
  t217 = (v8780 + v8772)
  t218 = (v8804 + v8802)
  t219 = (v8718 + v8667)
  t220 = (v8858 + v8850)
  t221 = (v8860 + v8212)
  t222 = (v9042 * v9040)
  t223 = (v9048 >> 0x20)
  t224 = (v9057 >> 0x3c)
  t225 = (v9050 >> (zext<64>(extract<7:0>(v9059)) & 0x3f))
  t226 = (v9066 ^ v9044)
  t227 = (v9075 * v9040)
  t228 = (v9082 ^ v9036)
  t229 = (v9038 << 0x30)
  t230 = (v9093 | v8932)
  t231 = (v9107 * v9086)
  t232 = -(v9109)
  t233 = (v9125 * v9086)
  t234 = (v9131 ^ v9036)
  t235 = (v9133 ^ v9127)
  t236 = (v9147 * v9086)
  t237 = (v9153 - v9149)
  t238 = extract<63:56>(v2048)
  t239 = extract<55:48>(v2048)
  t240 = extract<47:40>(v2048)
  t241 = extract<39:32>(v2048)
  t242 = extract<31:24>(v2048)
  t243 = extract<23:16>(v2048)
  t244 = extract<15:8>(v2048)
  t245 = extract<63:56>(v2050)
  t246 = extract<55:48>(v2050)
  t247 = extract<47:40>(v2050)
  t248 = extract<39:32>(v2050)
  t249 = extract<31:24>(v2050)
  t250 = extract<23:16>(v2050)
  t251 = extract<15:8>(v2050)
  t252 = extract<63:56>(v2054)
  t253 = extract<55:48>(v2054)
  t254 = extract<47:40>(v2054)
  t255 = extract<39:32>(v2054)
  t256 = extract<31:24>(v2054)
  t257 = extract<23:16>(v2054)
  t258 = extract<15:8>(v2054)
  t259 = extract<63:56>(v2058)
  t260 = extract<55:48>(v2058)
  t261 = extract<47:40>(v2058)
  t262 = extract<39:32>(v2058)
  t263 = extract<31:24>(v2058)
  t264 = extract<23:16>(v2058)
  t265 = extract<15:8>(v2058)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2051)
  t274 = extract<55:48>(v2051)
  t275 = extract<47:40>(v2051)
  t276 = extract<39:32>(v2051)
  t277 = extract<31:24>(v2051)
  t278 = extract<23:16>(v2051)
  t279 = extract<15:8>(v2051)
  t280 = extract<63:56>(v2053)
  t281 = extract<55:48>(v2053)
  t282 = extract<47:40>(v2053)
  t283 = extract<39:32>(v2053)
  t284 = extract<31:24>(v2053)
  t285 = extract<23:16>(v2053)
  t286 = extract<15:8>(v2053)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2057)
  t295 = extract<55:48>(v2057)
  t296 = extract<47:40>(v2057)
  t297 = extract<39:32>(v2057)
  t298 = extract<31:24>(v2057)
  t299 = extract<23:16>(v2057)
  t300 = extract<15:8>(v2057)
  t301 = extract<63:56>(v2403)
  t302 = extract<55:48>(v2403)
  t303 = extract<47:40>(v2403)
  t304 = extract<39:32>(v2403)
  t305 = extract<31:24>(v2403)
  t306 = extract<23:16>(v2403)
  t307 = extract<15:8>(v2403)
  t308 = extract<63:56>(v2059)
  t309 = extract<55:48>(v2059)
  t310 = extract<47:40>(v2059)
  t311 = extract<39:32>(v2059)
  t312 = extract<31:24>(v2059)
  t313 = extract<23:16>(v2059)
  t314 = extract<15:8>(v2059)
  t315 = extract<63:56>(v2049)
  t316 = extract<55:48>(v2049)
  t317 = extract<47:40>(v2049)
  t318 = extract<39:32>(v2049)
  t319 = extract<31:24>(v2049)
  t320 = extract<23:16>(v2049)
  t321 = extract<15:8>(v2049)
  t322 = extract<63:56>(v3091)
  t323 = extract<55:48>(v3091)
  t324 = extract<47:40>(v3091)
  t325 = extract<39:32>(v3091)
  t326 = extract<31:24>(v3091)
  t327 = extract<23:16>(v3091)
  t328 = extract<15:8>(v3091)
  t329 = (extract<31:0>(v3091) >> 0x1f)
  t330 = extract<63:56>(v3105)
  t331 = extract<55:48>(v3105)
  t332 = extract<47:40>(v3105)
  t333 = extract<39:32>(v3105)
  t334 = extract<31:24>(v3104)
  t335 = extract<23:16>(v3104)
  t336 = extract<15:8>(v3104)
  t337 = extract<63:56>(v3221)
  t338 = extract<55:48>(v3221)
  t339 = extract<47:40>(v3221)
  t340 = extract<39:32>(v3221)
  t341 = extract<31:24>(v3221)
  t342 = extract<23:16>(v3221)
  t343 = extract<15:8>(v3221)
  t344 = extract<63:56>(v3234)
  t345 = extract<55:48>(v3234)
  t346 = extract<47:40>(v3234)
  t347 = extract<39:32>(v3234)
  t348 = extract<31:24>(v3234)
  t349 = extract<23:16>(v3234)
  t350 = extract<15:8>(v3234)
  t351 = extract<63:56>(v3260)
  t352 = extract<55:48>(v3260)
  t353 = extract<47:40>(v3260)
  t354 = extract<39:32>(v3260)
  t355 = extract<31:24>(v3260)
  t356 = extract<23:16>(v3260)
  t357 = extract<15:8>(v3260)
  t358 = extract<63:56>(v3273)
  t359 = extract<55:48>(v3273)
  t360 = extract<47:40>(v3273)
  t361 = extract<39:32>(v3273)
  t362 = extract<31:24>(v3273)
  t363 = extract<23:16>(v3273)
  t364 = extract<15:8>(v3273)
  t365 = extract<63:56>(v3299)
  t366 = extract<55:48>(v3299)
  t367 = extract<47:40>(v3299)
  t368 = extract<39:32>(v3299)
  t369 = extract<31:24>(v3299)
  t370 = extract<23:16>(v3299)
  t371 = extract<15:8>(v3299)
  t372 = extract<63:56>(v3325)
  t373 = extract<55:48>(v3325)
  t374 = extract<47:40>(v3325)
  t375 = extract<39:32>(v3325)
  t376 = extract<31:24>(v3325)
  t377 = extract<23:16>(v3325)
  t378 = extract<15:8>(v3325)
  t379 = extract<63:56>(v3338)
  t380 = extract<55:48>(v3338)
  t381 = extract<47:40>(v3338)
  t382 = extract<39:32>(v3338)
  t383 = extract<31:24>(v3338)
  t384 = extract<23:16>(v3338)
  t385 = extract<15:8>(v3338)
  t386 = extract<63:56>(v3351)
  t387 = extract<55:48>(v3351)
  t388 = extract<47:40>(v3351)
  t389 = extract<39:32>(v3351)
  t390 = extract<31:24>(v3351)
  t391 = extract<23:16>(v3351)
  t392 = extract<15:8>(v3351)
  t393 = extract<63:56>(v3364)
  t394 = extract<55:48>(v3364)
  t395 = extract<47:40>(v3364)
  t396 = extract<39:32>(v3364)
  t397 = extract<31:24>(v3364)
  t398 = extract<23:16>(v3364)
  t399 = extract<15:8>(v3364)
  t400 = extract<63:56>(v3377)
  t401 = extract<55:48>(v3377)
  t402 = extract<47:40>(v3377)
  t403 = extract<39:32>(v3377)
  t404 = extract<31:24>(v3377)
  t405 = extract<23:16>(v3377)
  t406 = extract<15:8>(v3377)
  t407 = extract<63:56>(v3755)
  t408 = extract<55:48>(v3755)
  t409 = extract<47:40>(v3755)
  t410 = extract<39:32>(v3755)
  t411 = extract<31:24>(v3755)
  t412 = extract<23:16>(v3755)
  t413 = extract<15:8>(v3755)
  t414 = extract<63:56>(v3900)
  t415 = extract<55:48>(v3900)
  t416 = extract<47:40>(v3900)
  t417 = extract<39:32>(v3900)
  t418 = extract<31:24>(v3900)
  t419 = extract<23:16>(v3900)
  t420 = extract<15:8>(v3900)
  t421 = extract<63:56>(v4035)
  t422 = extract<55:48>(v4035)
  t423 = extract<47:40>(v4035)
  t424 = extract<39:32>(v4035)
  t425 = extract<31:24>(v4035)
  t426 = extract<23:16>(v4035)
  t427 = extract<15:8>(v4035)
  t428 = extract<63:56>(v4416)
  t429 = extract<55:48>(v4416)
  t430 = extract<47:40>(v4416)
  t431 = extract<39:32>(v4416)
  t432 = extract<31:24>(v4416)
  t433 = extract<23:16>(v4416)
  t434 = extract<15:8>(v4416)
  t435 = extract<31:0>(v4627)
  t436 = extract<31:0>(v4702)
  t437 = extract<63:56>(v4750)
  t438 = extract<55:48>(v4750)
  t439 = extract<47:40>(v4750)
  t440 = extract<39:32>(v4750)
  t441 = extract<31:24>(v4750)
  t442 = extract<23:16>(v4750)
  t443 = extract<15:8>(v4750)
  t444 = extract<31:0>(v4787)
  t445 = extract<63:56>(v4835)
  t446 = extract<55:48>(v4835)
  t447 = extract<47:40>(v4835)
  t448 = extract<39:32>(v4835)
  t449 = extract<31:24>(v4835)
  t450 = extract<23:16>(v4835)
  t451 = extract<15:8>(v4835)
  t452 = extract<31:0>(v4957)
  t453 = extract<63:56>(v5019)
  t454 = extract<55:48>(v5019)
  t455 = extract<47:40>(v5019)
  t456 = extract<39:32>(v5019)
  t457 = extract<31:24>(v5019)
  t458 = extract<23:16>(v5019)
  t459 = extract<15:8>(v5019)
  t460 = extract<31:0>(v5058)
  t461 = extract<63:56>(v5755)
  t462 = extract<55:48>(v5755)
  t463 = extract<47:40>(v5755)
  t464 = extract<39:32>(v5755)
  t465 = extract<31:24>(v5755)
  t466 = extract<23:16>(v5755)
  t467 = extract<15:8>(v5755)
  t468 = extract<63:56>(v5842)
  t469 = extract<55:48>(v5842)
  t470 = extract<47:40>(v5842)
  t471 = extract<39:32>(v5842)
  t472 = extract<31:24>(v5842)
  t473 = extract<23:16>(v5842)
  t474 = extract<15:8>(v5842)
  t475 = extract<63:56>(v5863)
  t476 = extract<55:48>(v5863)
  t477 = extract<47:40>(v5863)
  t478 = extract<39:32>(v5863)
  t479 = extract<63:56>(v5881)
  t480 = extract<55:48>(v5881)
  t481 = extract<47:40>(v5881)
  t482 = extract<39:32>(v5881)
  t483 = extract<31:24>(v5881)
  t484 = extract<23:16>(v5881)
  t485 = extract<15:8>(v5881)
  t486 = extract<63:56>(v6751)
  t487 = extract<55:48>(v6751)
  t488 = extract<47:40>(v6751)
  t489 = extract<39:32>(v6751)
  t490 = extract<31:24>(v6751)
  t491 = extract<23:16>(v6751)
  t492 = extract<15:8>(v6751)
  t493 = extract<63:56>(v6888)
  t494 = extract<55:48>(v6888)
  t495 = extract<47:40>(v6888)
  t496 = extract<39:32>(v6888)
  t497 = extract<31:24>(v6888)
  t498 = extract<23:16>(v6888)
  t499 = extract<15:8>(v6888)
  t500 = extract<63:56>(v6979)
  t501 = extract<55:48>(v6979)
  t502 = extract<47:40>(v6979)
  t503 = extract<39:32>(v6979)
  t504 = extract<31:24>(v6979)
  t505 = extract<23:16>(v6979)
  t506 = extract<15:8>(v6979)
  t507 = extract<63:56>(v7014)
  t508 = extract<55:48>(v7014)
  t509 = extract<47:40>(v7014)
  t510 = extract<39:32>(v7014)
  t511 = extract<31:24>(v7014)
  t512 = extract<23:16>(v7014)
  t513 = extract<15:8>(v7014)
  t514 = extract<31:0>(v7051)
  t515 = (extract<31:0>(v7051) + zext<?>(v7077))
  t516 = (v7083 - (v7067 + zext<?>(v7101)))
  t517 = extract<63:56>(v7178)
  t518 = extract<55:48>(v7178)
  t519 = extract<47:40>(v7178)
  t520 = extract<39:32>(v7178)
  t521 = extract<31:24>(v7178)
  t522 = extract<23:16>(v7178)
  t523 = extract<15:8>(v7178)
  t524 = (extract<31:0>(v7197) * 0x2d7ba7)
  t525 = (extract<7:0>(v3104) ^ 0x1)
  t526 = zext<?>(v7257)
  t527 = ((((v7314 == 0) ? 0x1 : 0x0) | 0x1) & (v7257 & 0xad))
  t528 = zext<?>(v7349)
  t529 = (v7350 & 0x1)
  t530 = extract<63:56>(v7372)
  t531 = extract<55:48>(v7372)
  t532 = extract<47:40>(v7372)
  t533 = extract<39:32>(v7372)
  t534 = extract<31:24>(v7372)
  t535 = extract<23:16>(v7372)
  t536 = extract<15:8>(v7372)
  t537 = extract<63:56>(v7443)
  t538 = extract<55:48>(v7443)
  t539 = extract<47:40>(v7443)
  t540 = extract<39:32>(v7443)
  t541 = extract<31:24>(v7443)
  t542 = extract<23:16>(v7443)
  t543 = extract<15:8>(v7443)
  t544 = extract<63:56>(v7489)
  t545 = extract<55:48>(v7489)
  t546 = extract<47:40>(v7489)
  t547 = extract<39:32>(v7489)
  t548 = extract<31:24>(v7489)
  t549 = extract<23:16>(v7489)
  t550 = extract<15:8>(v7489)
  t551 = extract<63:56>(v7588)
  t552 = extract<55:48>(v7588)
  t553 = extract<47:40>(v7588)
  t554 = extract<39:32>(v7588)
  t555 = extract<31:24>(v7588)
  t556 = extract<23:16>(v7588)
  t557 = extract<15:8>(v7588)
  t558 = extract<63:56>(v7609)
  t559 = extract<55:48>(v7609)
  t560 = extract<47:40>(v7609)
  t561 = extract<39:32>(v7609)
  t562 = extract<31:24>(v7609)
  t563 = extract<23:16>(v7609)
  t564 = extract<15:8>(v7609)
  t565 = extract<31:0>(v7624)
  t566 = (v7626 & 0xe6a26)
  t567 = (v7629 + v7629)
  t568 = extract<31:0>((v7624 + v7646))
  t569 = (v7648 & 0x1fffff)
  t570 = -(v7637)
  t571 = extract<31:0>((v7624 + v7662))
  t572 = (v7670 + 0x1e6a26)
  t573 = (v7673 & 0x1fffff)
  t574 = (extract<31:0>(v7701) & 0x1d9b31)
  t575 = (v7653 - 0x1e6a26)
  t576 = (v7682 - v7653)
  t577 = (extract<31:0>(v7692) + extract<31:0>(v7731))
  t578 = extract<31:0>(v7731)
  t579 = extract<31:0>((v7751 + v7769))
  t580 = (v7771 - v7708)
  t581 = (v7776 - extract<31:0>(v7748))
  t582 = (v7771 & 0x1fffff)
  t583 = (v7785 & 0x1fffff)
  t584 = (extract<31:0>(v7839) & 0x18e884)
  t585 = (v7750 & 0x1fffff)
  t586 = extract<31:0>(v7868)
  t587 = (v7870 & v7759)
  t588 = (v7812 - 0xecd98)
  t589 = (v7873 | extract<31:0>(v7896))
  t590 = (v7820 - v7812)
  t591 = (v7708 + extract<31:0>(v7748))
  t592 = -(v7940)
  t593 = (v7949 & 0x1fffff)
  t594 = (v7898 + extract<31:0>(v7830))
  t595 = extract<31:0>(v7972)
  t596 = (v7992 & extract<31:0>(v7748))
  t597 = (v7995 | extract<31:0>(v7921))
  t598 = extract<31:0>((v7975 + v8011))
  t599 = (v8013 & 0x1fffff)
  t600 = (v8013 - v7846)
  t601 = (v8028 - v8003)
  t602 = (0x1fffff & v8037)
  t603 = extract<31:24>(v8046)
  t604 = extract<23:16>(v8046)
  t605 = extract<15:8>(v8046)
  t606 = (extract<31:0>(v8084) ^ extract<31:0>(v8077))
  t607 = (v8020 - 0x1c7442)
  t608 = (v7974 & 0x1fffff)
  t609 = (v8003 | v7846)
  t610 = -(v8169)
  t611 = (v8177 & 0x1fffff)
  t612 = (v8046 - v8020)
  t613 = extract<63:56>(v8212)
  t614 = extract<55:48>(v8212)
  t615 = extract<47:40>(v8212)
  t616 = extract<39:32>(v8212)
  t617 = extract<31:24>(v8212)
  t618 = extract<23:16>(v8212)
  t619 = extract<15:8>(v8212)
  t620 = extract<63:56>(v8225)
  t621 = extract<55:48>(v8225)
  t622 = extract<47:40>(v8225)
  t623 = extract<39:32>(v8225)
  t624 = extract<31:24>(v8225)
  t625 = extract<23:16>(v8225)
  t626 = extract<15:8>(v8225)
  t627 = extract<63:56>(v8238)
  t628 = extract<55:48>(v8238)
  t629 = extract<47:40>(v8238)
  t630 = extract<39:32>(v8238)
  t631 = extract<31:24>(v8238)
  t632 = extract<23:16>(v8238)
  t633 = extract<15:8>(v8238)
  t634 = extract<63:56>(v8264)
  t635 = extract<55:48>(v8264)
  t636 = extract<47:40>(v8264)
  t637 = extract<39:32>(v8264)
  t638 = extract<31:24>(v8264)
  t639 = extract<23:16>(v8264)
  t640 = extract<15:8>(v8264)
  t641 = extract<63:56>(v8277)
  t642 = extract<55:48>(v8277)
  t643 = extract<47:40>(v8277)
  t644 = extract<39:32>(v8277)
  t645 = extract<31:24>(v8277)
  t646 = extract<23:16>(v8277)
  t647 = extract<15:8>(v8277)
  t648 = extract<63:56>(v8290)
  t649 = extract<55:48>(v8290)
  t650 = extract<47:40>(v8290)
  t651 = extract<39:32>(v8290)
  t652 = extract<31:24>(v8290)
  t653 = extract<23:16>(v8290)
  t654 = extract<15:8>(v8290)
  t655 = extract<63:56>(v8316)
  t656 = extract<55:48>(v8316)
  t657 = extract<47:40>(v8316)
  t658 = extract<39:32>(v8316)
  t659 = extract<31:24>(v8316)
  t660 = extract<23:16>(v8316)
  t661 = extract<15:8>(v8316)
  t662 = extract<63:56>(v8329)
  t663 = extract<55:48>(v8329)
  t664 = extract<47:40>(v8329)
  t665 = extract<39:32>(v8329)
  t666 = extract<31:24>(v8329)
  t667 = extract<23:16>(v8329)
  t668 = extract<15:8>(v8329)
  t669 = extract<63:56>(v8342)
  t670 = extract<55:48>(v8342)
  t671 = extract<47:40>(v8342)
  t672 = extract<39:32>(v8342)
  t673 = extract<31:24>(v8342)
  t674 = extract<23:16>(v8342)
  t675 = extract<15:8>(v8342)
  t676 = extract<63:56>(v7578)
  t677 = extract<55:48>(v7578)
  t678 = extract<47:40>(v7578)
  t679 = extract<39:32>(v7578)
  t680 = extract<31:24>(v7578)
  t681 = extract<23:16>(v7578)
  t682 = extract<15:8>(v7578)
  t683 = (((((~(v8204) & ~(v8208)) == 1) ? 0x1 : 0x0) | (((v8191 == 1) ? 0x1 : 0x0) & ((((~(v7915) & ~(v7919)) == 1) ? 0x1 : 0x0) | (((v7970 == 1) ? 0x1 : 0x0) & (((~(v7742) & ~(v7746)) == 1) ? 0x1 : 0x0))))) ^ (((((v8130 == 1) ? 0x1 : 0x0) & (((v7890 == 1) ? 0x1 : 0x0) | (((v7866 == 1) ? 0x1 : 0x0) & v7766))) | ((v8103 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8091)))
  t684 = zext<?>(v8382)
  t685 = extract<63:56>(v8467)
  t686 = extract<55:48>(v8467)
  t687 = extract<47:40>(v8467)
  t688 = extract<39:32>(v8467)
  t689 = extract<31:24>(v8467)
  t690 = extract<23:16>(v8467)
  t691 = extract<15:8>(v8467)
  t692 = extract<63:56>(v8914)
  t693 = extract<55:48>(v8914)
  t694 = extract<47:40>(v8914)
  t695 = extract<39:32>(v8914)
  t696 = extract<31:24>(v8914)
  t697 = extract<23:16>(v8914)
  t698 = extract<15:8>(v8914)
  t699 = extract<63:56>(v8922)
  t700 = extract<55:48>(v8922)
  t701 = extract<47:40>(v8922)
  t702 = extract<39:32>(v8922)
  t703 = extract<31:24>(v8922)
  t704 = extract<23:16>(v8922)
  t705 = extract<15:8>(v8922)
  t706 = extract<63:56>(v8954)
  t707 = extract<55:48>(v8954)
  t708 = extract<47:40>(v8954)
  t709 = extract<39:32>(v8954)
  t710 = extract<31:24>(v8954)
  t711 = extract<23:16>(v8954)
  t712 = extract<15:8>(v8954)
  t713 = extract<63:56>(v8952)
  t714 = extract<55:48>(v8952)
  t715 = extract<47:40>(v8952)
  t716 = extract<39:32>(v8952)
  t717 = extract<31:24>(v8952)
  t718 = extract<23:16>(v8952)
  t719 = extract<15:8>(v8952)
  t720 = extract<7:0>(v9100)
  t721 = (0x2 * extract<7:0>(v9100))
  t722 = (0x3 * extract<7:0>(v9100))
  t723 = (0x4 * extract<7:0>(v9100))
  t724 = (0x5 * extract<7:0>(v9100))
  t725 = (0x6 * extract<7:0>(v9100))
  t726 = (0x7 * extract<7:0>(v9100))
  t727 = (0x8 * extract<7:0>(v9100))
  t728 = (0x9 * extract<7:0>(v9100))
  t729 = (0xa * extract<7:0>(v9100))
  t730 = (0xb * extract<7:0>(v9100))
  t731 = (0xc * extract<7:0>(v9100))
  t732 = (0xd * extract<7:0>(v9100))
  t733 = (0xe * extract<7:0>(v9100))
  t734 = (0xf * extract<7:0>(v9100))
  t735 = (0x10 * extract<7:0>(v9100))
  t736 = (0x11 * extract<7:0>(v9100))
  t737 = (0x12 * extract<7:0>(v9100))
  t738 = (0x13 * extract<7:0>(v9100))
  t739 = (0x14 * extract<7:0>(v9100))
  t740 = (0x15 * extract<7:0>(v9100))
  t741 = (0x16 * extract<7:0>(v9100))
  t742 = (0x17 * extract<7:0>(v9100))
  t743 = (0x18 * extract<7:0>(v9100))
  t744 = (0x19 * extract<7:0>(v9100))
  t745 = (0x1a * extract<7:0>(v9100))
  t746 = (0x1b * extract<7:0>(v9100))
  t747 = (0x1c * extract<7:0>(v9100))
  t748 = (0x1d * extract<7:0>(v9100))
  t749 = (0x1e * extract<7:0>(v9100))
  t750 = (0x1f * extract<7:0>(v9100))
  t751 = (0x20 * extract<7:0>(v9100))
  t752 = (0x21 * extract<7:0>(v9100))
  t753 = (0x22 * extract<7:0>(v9100))
  t754 = (0x23 * extract<7:0>(v9100))
  t755 = (0x24 * extract<7:0>(v9100))
  t756 = (0x25 * extract<7:0>(v9100))
  t757 = (0x26 * extract<7:0>(v9100))
  t758 = (0x27 * extract<7:0>(v9100))
  t759 = (0x28 * extract<7:0>(v9100))
  t760 = (0x29 * extract<7:0>(v9100))
  t761 = (0x2a * extract<7:0>(v9100))
  t762 = (0x2b * extract<7:0>(v9100))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423ff3f6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405a4e6c: mov rbp, rsp
    rbp = v2770;

    // 0x1405a4e76: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1405a4e7e: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1405a4e98: mov r8, rcx
    r8 = v2813;

    // 0x1405a4ea2: mov rcx, rdx
    rcx = v2792;

    // 0x1405a4ea5: mov r15, rdx
    r15 = v2792;

    // 0x1405a4ecc: mov rdx, r8
    rdx = v2815;

    // 0x1405a4fab: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1405a4fba: shr ecx, 0x1f
    rcx = t1;

    // 0x1405a4fbd: mov rax, rcx
    rax = v3105;

    // 0x1405a4fd2: mov rcx, r12
    rcx = v2673;

    // 0x1405a4fe6: imul r15, rax
    r15 = t2;

    // 0x1405a5014: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x1405a501e: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x1405a5026: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x1405a503c: mov rsi, qword ptr [rcx + 0x50]
    rsi = v2054;

    // 0x1405a5047: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x1405a5055: mov rax, qword ptr [rcx + 0xc0]
    rax = v2390;

    // 0x1405a5063: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1405a5071: mov rsi, qword ptr [rcx + 0xf0]
    rsi = v2406;

    // 0x1405a507c: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x1405a508a: mov rsi, qword ptr [rcx + 0x120]
    rsi = v2057;

    // 0x1405a5098: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x1405a50a6: mov rsi, qword ptr [rcx + 0x158]
    rsi = v2059;

    // 0x1405a50b4: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x1405a50c2: mov rax, qword ptr [rbp - 0x38]
    rax = v2897;

    // 0x1405a50ca: mov rcx, r14
    rcx = v2817;

    // 0x1405a50cd: mov rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1405a50db: sub r12, r15
    r12 = t3;

    // 0x1405a50de: add r15, r13
    r15 = t4;

    // 0x1405a50f2: sub rsi, r15
    rsi = t5;

    // 0x1405a50f5: sub rsi, r12
    rsi = v3463;

    // 0x1405a5102: add r10, rsi
    r10 = t6;

    // 0x1405a5105: mov r13, rax
    r13 = v3405;

    // 0x1405a5108: add r15, rax
    r15 = t7;

    // 0x1405a510b: add r15, r12
    r15 = v3491;

    // 0x1405a510e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2815;

    // 0x1405a5116: add r15, r10
    r15 = v3499;

    // 0x1405a5119: mov rax, qword ptr [rbp - 0x40]
    rax = v2943;

    // 0x1405a511d: mov rsi, qword ptr [rax + r14]
    rsi = v3390;

    // 0x1405a5125: mov rsi, qword ptr [r8 + r14]
    rsi = v3390;

    // 0x1405a512d: mov rax, qword ptr [r9 + r14]
    rax = v3390;

    // 0x1405a5135: mov rsi, qword ptr [r11 + r14]
    rsi = v3390;

    // 0x1405a5140: mov rsi, qword ptr [rdi + r14]
    rsi = v3390;

    // 0x1405a516a: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3286;

    // 0x1405a518c: mov rax, qword ptr [rbp - 0x50]
    rax = v3105;

    // 0x1405a5190: imul r11, rax
    r11 = t8;

    // 0x1405a519a: sub r8, r11
    r8 = t9;

    // 0x1405a519d: add r11, rsi
    r11 = t10;

    // 0x1405a51a0: mov rdi, r13
    rdi = v3489;

    // 0x1405a51b3: mov r10, rdi
    r10 = v3676;

    // 0x1405a51b6: sub r10, r11
    r10 = t11;

    // 0x1405a51b9: add r10, rsi
    r10 = t12;

    // 0x1405a51c0: sub r10, r8
    r10 = v3703;

    // 0x1405a51cd: add rsi, r10
    rsi = t13;

    // 0x1405a51d0: mov r10, r11
    r10 = v3666;

    // 0x1405a51d3: add r10, r9
    r10 = t14;

    // 0x1405a51d6: add r10, r8
    r10 = v3735;

    // 0x1405a51dd: add r10, rsi
    r10 = v3743;

    // 0x1405a5204: mov r14, rax
    r14 = v3636;

    // 0x1405a5207: imul r15, rax
    r15 = t15;

    // 0x1405a520b: sub r8, r15
    r8 = t16;

    // 0x1405a520e: add r15, rsi
    r15 = t17;

    // 0x1405a521e: sub rdi, r15
    rdi = t18;

    // 0x1405a5221: add rdi, rax
    rdi = t19;

    // 0x1405a5228: sub rdi, r8
    rdi = v3848;

    // 0x1405a5235: add rax, rdi
    rax = t20;

    // 0x1405a5238: add r15, r9
    r15 = t21;

    // 0x1405a523b: add r15, r8
    r15 = v3878;

    // 0x1405a5242: mov r11, rcx
    r11 = v3507;

    // 0x1405a5245: add r15, rax
    r15 = v3886;

    // 0x1405a5269: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3127;

    // 0x1405a5270: imul rcx, r14
    rcx = t22;

    // 0x1405a5281: add r8, rcx
    r8 = t23;

    // 0x1405a5284: sub rsi, r8
    rsi = t24;

    // 0x1405a5291: add rdi, rsi
    rdi = t25;

    // 0x1405a5298: sub rax, rcx
    rax = t26;

    // 0x1405a529f: sub rax, rdi
    rax = v3995;

    // 0x1405a52a2: add r8, r13
    r8 = t27;

    // 0x1405a52a5: add r8, rdi
    r8 = v4015;

    // 0x1405a52ac: add r8, rax
    r8 = v4023;

    // 0x1405a52d0: mov r14, rbx
    r14 = v2794;

    // 0x1405a52f3: mov rsi, rcx
    rsi = v4102;

    // 0x1405a52fa: mov r12, rdx
    r12 = v3195;

    // 0x1405a5307: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3590;

    // 0x1405a530b: mov r10, rbx
    r10 = v4120;

    // 0x1405a530e: xor r10, r8
    r10 = v4118;

    // 0x1405a5315: mov rdx, r10
    rdx = v4131;

    // 0x1405a5323: mov r9, r10
    r9 = v4131;

    // 0x1405a5330: add rsi, rdi
    rsi = v4110;

    // 0x1405a5344: mov r11, rbx
    r11 = v4120;

    // 0x1405a5347: xor r11, rsi
    r11 = v4200;

    // 0x1405a534e: mov rdx, r11
    rdx = v4211;

    // 0x1405a5355: mov rdi, r11
    rdi = v4211;

    // 0x1405a537a: mov r8, rbx
    r8 = v4120;

    // 0x1405a537d: xor r8, rsi
    r8 = v4266;

    // 0x1405a5384: mov rdx, r8
    rdx = v4277;

    // 0x1405a538b: mov r10, r8
    r10 = v4277;

    // 0x1405a53b9: mov r10, rbx
    r10 = v4120;

    // 0x1405a53bc: xor r10, rsi
    r10 = v4337;

    // 0x1405a53c3: mov rdx, r10
    rdx = v4348;

    // 0x1405a53ca: mov r11, r10
    r11 = v4348;

    // 0x1405a53ee: mov rsi, rcx
    rsi = v4401;

    // 0x1405a53fb: mov r10, qword ptr [rbp - 0x50]
    r10 = v3105;

    // 0x1405a53ff: mov rcx, r10
    rcx = v4412;

    // 0x1405a5402: imul rcx, rdx
    rcx = t28;

    // 0x1405a5414: imul r10, rdx
    r10 = t29;

    // 0x1405a542c: add rcx, r10
    rcx = t30;

    // 0x1405a542f: add rcx, r9
    rcx = t31;

    // 0x1405a5432: mov r13, rcx
    r13 = v4465;

    // 0x1405a5450: mov r8, rbx
    r8 = v4120;

    // 0x1405a5453: xor r8, rsi
    r8 = v4502;

    // 0x1405a545a: mov rdx, r8
    rdx = v4513;

    // 0x1405a5461: mov r15, r8
    r15 = v4513;

    // 0x1405a5497: mov rbx, rax
    rbx = v4588;

    // 0x1405a54a8: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3273;

    // 0x1405a54af: mov rdi, r9
    rdi = v4610;

    // 0x1405a54b2: xor rdi, rsi
    rdi = t32;

    // 0x1405a54b5: imul rdi, rsi
    rdi = t33;

    // 0x1405a54b9: mov rdx, rdi
    rdx = v4621;

    // 0x1405a54bc: shr rdx, 0x3c
    rdx = t34;

    // 0x1405a54c7: mov r8, rdi
    r8 = v4621;

    // 0x1405a54cc: shr r8, cl
    r8 = t35;

    // 0x1405a54cf: mov ecx, edx
    rcx = t36;

    // 0x1405a54d1: shr r8, cl
    r8 = t37;

    // 0x1405a54d4: xor r8, rdi
    r8 = t38;

    // 0x1405a54d7: imul r8, rsi
    r8 = t39;

    // 0x1405a54e5: mov r11, r9
    r11 = v4610;

    // 0x1405a54e8: mov r15, r9
    r15 = v4610;

    // 0x1405a54eb: xor r11, rsi
    r11 = t40;

    // 0x1405a54ee: imul r11, rsi
    r11 = t41;

    // 0x1405a54f2: mov rdx, r11
    rdx = v4696;

    // 0x1405a54f5: shr rdx, 0x3c
    rdx = t42;

    // 0x1405a54f9: mov rdi, r11
    rdi = v4696;

    // 0x1405a54fe: shr rdi, cl
    rdi = t43;

    // 0x1405a5501: mov ecx, edx
    rcx = t44;

    // 0x1405a5503: shr rdi, cl
    rdi = t45;

    // 0x1405a5506: xor rdi, r11
    rdi = t46;

    // 0x1405a5509: imul rdi, rsi
    rdi = t47;

    // 0x1405a550d: xor r8, rdi
    r8 = t48;

    // 0x1405a551a: xor rcx, r8
    rcx = t49;

    // 0x1405a551d: mov r9, rcx
    r9 = v4750;

    // 0x1405a5531: mov r8, r15
    r8 = v4687;

    // 0x1405a5534: xor r8, rsi
    r8 = t50;

    // 0x1405a5537: imul r8, rsi
    r8 = t51;

    // 0x1405a553b: mov rdx, r8
    rdx = v4781;

    // 0x1405a553e: shr rdx, 0x3c
    rdx = t52;

    // 0x1405a5542: mov r11, r8
    r11 = v4781;

    // 0x1405a5547: shr r11, cl
    r11 = t53;

    // 0x1405a554a: mov ecx, edx
    rcx = t54;

    // 0x1405a554c: shr r11, cl
    r11 = t55;

    // 0x1405a554f: xor r11, r8
    r11 = t56;

    // 0x1405a5552: imul r11, rsi
    r11 = t57;

    // 0x1405a5556: xor r11, rdi
    r11 = t58;

    // 0x1405a5563: xor rcx, r11
    rcx = t59;

    // 0x1405a5566: mov rdx, rcx
    rdx = v4835;

    // 0x1405a5584: mov rbx, r12
    rbx = v4116;

    // 0x1405a5590: sub r10, r13
    r10 = v4433;

    // 0x1405a559d: add rsi, r10
    rsi = t60;

    // 0x1405a55a4: mov r13, rsi
    r13 = v4923;

    // 0x1405a55a7: mov rcx, r9
    rcx = v4757;

    // 0x1405a55aa: or rcx, rdx
    rcx = t61;

    // 0x1405a55ad: sete sil
    rsi = t62;

    // 0x1405a55bb: mov r11, r15
    r11 = v4687;

    // 0x1405a55be: xor r15, r8
    r15 = t63;

    // 0x1405a55c1: imul r15, r8
    r15 = t64;

    // 0x1405a55c5: mov rdx, r15
    rdx = v4951;

    // 0x1405a55c8: shr rdx, 0x3c
    rdx = t65;

    // 0x1405a55cc: mov r12, r15
    r12 = v4951;

    // 0x1405a55d1: shr r12, cl
    r12 = t66;

    // 0x1405a55d4: mov ecx, edx
    rcx = t67;

    // 0x1405a55d6: shr r12, cl
    r12 = t68;

    // 0x1405a55d9: xor r12, r15
    r12 = t69;

    // 0x1405a55dc: imul r12, r8
    r12 = t70;

    // 0x1405a55e3: xor r12, rdi
    r12 = t71;

    // 0x1405a55f2: xor rdx, r12
    rdx = t72;

    // 0x1405a55fc: sete cl
    rcx = t73;

    // 0x1405a55ff: mov r9, rcx
    r9 = v5037;

    // 0x1405a560c: mov r8, r11
    r8 = v4942;

    // 0x1405a560f: xor r8, rsi
    r8 = t74;

    // 0x1405a5612: imul r8, rsi
    r8 = t75;

    // 0x1405a5616: mov rdx, r8
    rdx = v5052;

    // 0x1405a5619: shr rdx, 0x3c
    rdx = t76;

    // 0x1405a561d: mov r15, r8
    r15 = v5052;

    // 0x1405a5622: shr r15, cl
    r15 = t77;

    // 0x1405a5625: mov ecx, edx
    rcx = t78;

    // 0x1405a5627: shr r15, cl
    r15 = t79;

    // 0x1405a5637: xor r15, r8
    r15 = t80;

    // 0x1405a563a: imul r15, rsi
    r15 = t81;

    // 0x1405a563e: xor r15, rdi
    r15 = t82;

    // 0x1405a5641: add r15, r10
    r15 = t83;

    // 0x1405a564b: sub r15, r13
    r15 = v5124;

    // 0x1405a5658: add rax, r15
    rax = t84;

    // 0x1405a5666: add rax, r13
    rax = v4927;

    // 0x1405a566d: mov r8, r10
    r8 = v4905;

    // 0x1405a5670: sub r8, rax
    r8 = v5195;

    // 0x1405a567d: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3549;

    // 0x1405a5681: mov r12, rdi
    r12 = v5207;

    // 0x1405a568b: mov rdx, r12
    rdx = v5218;

    // 0x1405a5695: mov r13, r14
    r13 = v4072;

    // 0x1405a569c: mov rsi, r12
    rsi = v5218;

    // 0x1405a56b3: add rbx, r8
    rbx = t85;

    // 0x1405a56c0: mov rdx, rdi
    rdx = v5207;

    // 0x1405a56ca: mov r15, rdx
    r15 = v5291;

    // 0x1405a56d1: mov r8, rdx
    r8 = v5291;

    // 0x1405a56fa: mov r14, rdi
    r14 = v5207;

    // 0x1405a5704: mov rdx, r14
    rdx = v5364;

    // 0x1405a570b: mov r15, r14
    r15 = v5364;

    // 0x1405a573c: mov r11, r13
    r11 = v5233;

    // 0x1405a5749: mov r12, qword ptr [rbp - 0x10]
    r12 = v2815;

    // 0x1405a5770: mov r14, rdi
    r14 = v5207;

    // 0x1405a577a: mov rdx, r14
    rdx = v5494;

    // 0x1405a5781: mov r15, r14
    r15 = v5494;

    // 0x1405a57b2: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3755;

    // 0x1405a57c8: mov r14, rdx
    r14 = v5574;

    // 0x1405a57e0: mov rdx, rdi
    rdx = v5603;

    // 0x1405a57e7: mov r15, rdi
    r15 = v5603;

    // 0x1405a5805: add r10, r15
    r10 = t86;

    // 0x1405a5808: sub r10, qword ptr [rbp - 0x88]
    r10 = v5665;

    // 0x1405a580f: sub r10, qword ptr [rbp - 0x90]
    r10 = v5673;

    // 0x1405a5816: sub r10, rbx
    r10 = v5681;

    // 0x1405a5823: add rax, r10
    rax = t87;

    // 0x1405a5826: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4416;

    // 0x1405a582a: add rcx, qword ptr [rbp - 0x100]
    rcx = t88;

    // 0x1405a5831: add rcx, qword ptr [rbp - 0x58]
    rcx = v5709;

    // 0x1405a5835: add rcx, qword ptr [rbp - 0x18]
    rcx = v5717;

    // 0x1405a5839: add rcx, rbx
    rcx = v5725;

    // 0x1405a584a: add rcx, rdx
    rcx = t89;

    // 0x1405a584d: add rcx, rax
    rcx = v5747;

    // 0x1405a585d: mov rax, r13
    rax = v5566;

    // 0x1405a5863: mov rdi, rax
    rdi = v5793;

    // 0x1405a5872: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3312;

    // 0x1405a5876: mov rsi, rcx
    rsi = v5815;

    // 0x1405a5883: mov rax, qword ptr [rbp - 0x48]
    rax = v3221;

    // 0x1405a5887: sub rax, rdi
    rax = v5840;

    // 0x1405a588e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4588;

    // 0x1405a5892: or rdx, qword ptr [rbp - 0x50]
    rdx = v3105;

    // 0x1405a589a: imul rdx, rax
    rdx = t90;

    // 0x1405a58a5: mov rax, qword ptr [rbp - 0xe8]
    rax = v5088;

    // 0x1405a58ac: or rax, qword ptr [rbp - 0xf0]
    rax = v4887;

    // 0x1405a58be: mov rbx, r9
    rbx = v5916;

    // 0x1405a58d3: add rbx, rax
    rbx = v5929;

    // 0x1405a58dd: mov r8, rdx
    r8 = v5952;

    // 0x1405a58e4: add r8, rbx
    r8 = v5944;

    // 0x1405a5920: mov rax, r14
    rax = v5982;

    // 0x1405a5981: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3312;

    // 0x1405a599e: mov r11, r14
    r11 = v5982;

    // 0x1405a5aad: btr r10, 0x3f
    r10 = v6480;

    // 0x1405a5ab2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5793;

    // 0x1405a5ab9: sub r10, rcx
    r10 = v6670;

    // 0x1405a5abf: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5881;

    // 0x1405a5ac6: lea rax, [rdx + rcx]
    rax = v6690;

    // 0x1405a5aca: sub r10, rdx
    r10 = t91;

    // 0x1405a5acd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5842;

    // 0x1405a5ad1: sub rcx, rdx
    rcx = t92;

    // 0x1405a5ad4: mov r8, qword ptr [rbp - 0x58]
    r8 = v5898;

    // 0x1405a5adc: add rax, r10
    rax = v6692;

    // 0x1405a5adf: sub rcx, r10
    rcx = v6704;

    // 0x1405a5ae2: mov r9, qword ptr [rbp - 0x60]
    r9 = v5574;

    // 0x1405a5ae6: mov r12, r9
    r12 = v6734;

    // 0x1405a5ae9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5457;

    // 0x1405a5af0: or r12, r10
    r12 = v6738;

    // 0x1405a5af7: add rcx, rax
    rcx = v6718;

    // 0x1405a5b0c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3234;

    // 0x1405a5b13: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3325;

    // 0x1405a5b1a: sub rsi, rdx
    rsi = t93;

    // 0x1405a5b1d: mov rax, qword ptr [rbp - 0x10]
    rax = v5863;

    // 0x1405a5b21: imul rax, rsi
    rax = t94;

    // 0x1405a5b25: mov rcx, rbx
    rcx = v6772;

    // 0x1405a5b28: sub rcx, rdx
    rcx = t95;

    // 0x1405a5b2b: add rdx, rax
    rdx = t96;

    // 0x1405a5b46: add rcx, r11
    rcx = t97;

    // 0x1405a5b49: sub rcx, rax
    rcx = t98;

    // 0x1405a5b4c: sub rsi, rax
    rsi = t99;

    // 0x1405a5b53: mov r11, r8
    r11 = v6712;

    // 0x1405a5b56: add rdx, rcx
    rdx = v6808;

    // 0x1405a5b59: mov rax, rsi
    rax = v6852;

    // 0x1405a5b5c: sub rax, rcx
    rax = v6874;

    // 0x1405a5b63: add rax, rdx
    rax = v6866;

    // 0x1405a5b6d: mov rax, qword ptr [rbp - 0xb8]
    rax = v3575;

    // 0x1405a5b74: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3247;

    // 0x1405a5b82: add rax, rcx
    rax = v6909;

    // 0x1405a5b8c: mov rcx, r13
    rcx = v5566;

    // 0x1405a5b8f: mov r8, qword ptr [rbp - 0x150]
    r8 = v3260;

    // 0x1405a5b96: or rcx, r8
    rcx = v6944;

    // 0x1405a5b99: lea rax, [r8 + r13]
    rax = v6944;

    // 0x1405a5b9d: mov rdx, rax
    rdx = v6953;

    // 0x1405a5ba3: mov rcx, r13
    rcx = v5566;

    // 0x1405a5ba6: sub rcx, r8
    rcx = t100;

    // 0x1405a5bad: add rcx, r8
    rcx = v6944;

    // 0x1405a5bb4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3562;

    // 0x1405a5bbb: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3273;

    // 0x1405a5bc2: sub rcx, rsi
    rcx = t101;

    // 0x1405a5bc9: add rcx, rsi
    rcx = v7000;

    // 0x1405a5bdd: mov rsi, r13
    rsi = v5566;

    // 0x1405a5be3: and rdx, rcx
    rdx = t102;

    // 0x1405a5be6: shr r8, 0x28
    r8 = t103;

    // 0x1405a5bf1: or edi, r8d
    rdi = t104;

    // 0x1405a5bf7: adc r13d, r8d
    r13 = t105;

    // 0x1405a5c00: sbb r13d, edi
    r13 = t106;

    // 0x1405a5c03: shl r13, 0x28
    r13 = t107;

    // 0x1405a5c07: or r13, rax
    r13 = v7116;

    // 0x1405a5c0a: mov rax, qword ptr [rbp - 0x160]
    rax = v3299;

    // 0x1405a5c11: sub rax, r13
    rax = t108;

    // 0x1405a5c14: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3105;

    // 0x1405a5c18: mov rdx, r10
    rdx = v6738;

    // 0x1405a5c1b: or rdx, rcx
    rdx = v7140;

    // 0x1405a5c1e: or rdx, r11
    rdx = v7144;

    // 0x1405a5c21: or rdx, r9
    rdx = v7151;

    // 0x1405a5c24: mov r9, qword ptr [rbp - 0x20]
    r9 = v4588;

    // 0x1405a5c28: or rdx, r9
    rdx = v7158;

    // 0x1405a5c2b: imul rdx, rax
    rdx = t109;

    // 0x1405a5c2f: add rdx, r13
    rdx = t110;

    // 0x1405a5c39: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3364;

    // 0x1405a5c40: imul edx, edi, 0x2d7ba7
    rdx = t111;

    // 0x1405a5c46: mov rax, qword ptr [rbp - 0x30]
    rax = v3312;

    // 0x1405a5c4a: sub rdx, rax
    rdx = v7200;

    // 0x1405a5c51: add rdx, rax
    rdx = v7204;

    // 0x1405a5c58: mov eax, ecx
    rax = t1;

    // 0x1405a5c5a: xor al, 1
    rax = t112;

    // 0x1405a5c5c: mov r8b, byte ptr [rbp - 1]
    r8 = t113;

    // 0x1405a5c60: mov cl, byte ptr [rbp - 0x70]
    rcx = t114;

    // 0x1405a5c63: or cl, r8b
    rcx = t115;

    // 0x1405a5c66: movzx r10d, al
    r10 = t116;

    // 0x1405a5c6a: mov eax, r10d
    rax = t116;

    // 0x1405a5c6d: and al, cl
    rax = t117;

    // 0x1405a5c6f: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3091;

    // 0x1405a5c76: mov r15, qword ptr [rbp - 0x78]
    r15 = v3590;

    // 0x1405a5c7a: sub r15, rsi
    r15 = t118;

    // 0x1405a5c7f: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4566;

    // 0x1405a5c90: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5019;

    // 0x1405a5c97: or rdx, qword ptr [rbp - 0x118]
    rdx = t119;

    // 0x1405a5c9e: or rdx, qword ptr [rbp - 0x120]
    rdx = t120;

    // 0x1405a5caf: mov r14, qword ptr [rbp - 0x140]
    r14 = v3900;

    // 0x1405a5cbe: setne dl
    rdx = t121;

    // 0x1405a5cc1: or dl, r8b
    rdx = t122;

    // 0x1405a5cc4: and dl, al
    rdx = t123;

    // 0x1405a5cc6: movzx eax, dl
    rax = t124;

    // 0x1405a5cc9: and eax, ecx
    rax = t125;

    // 0x1405a5ccb: or rax, r12
    rax = v7354;

    // 0x1405a5cce: imul rax, r15
    rax = t126;

    // 0x1405a5cd2: add rax, rsi
    rax = t127;

    // 0x1405a5cd9: mov rax, qword ptr [rbp - 0x188]
    rax = v3338;

    // 0x1405a5ce0: sub rbx, rax
    rbx = t128;

    // 0x1405a5ce3: add rbx, qword ptr [rbp - 0x98]
    rbx = t129;

    // 0x1405a5cee: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3536;

    // 0x1405a5cf2: sub rcx, rax
    rcx = t130;

    // 0x1405a5cf5: add rax, rbx
    rax = v7391;

    // 0x1405a5cf8: sub rcx, rbx
    rcx = v7415;

    // 0x1405a5cff: add rcx, rax
    rcx = v7423;

    // 0x1405a5d06: mov rax, qword ptr [rbp - 0x40]
    rax = v3523;

    // 0x1405a5d0a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3351;

    // 0x1405a5d11: sub rax, rcx
    rax = t131;

    // 0x1405a5d1c: add rax, rcx
    rax = v7464;

    // 0x1405a5d31: imul rcx, rdi
    rcx = t132;

    // 0x1405a5d35: or r10, r11
    r10 = v7259;

    // 0x1405a5d38: or r10, r9
    r10 = v7516;

    // 0x1405a5d3b: imul r10, rdi
    r10 = t133;

    // 0x1405a5d4d: imul rsi, r10
    rsi = t134;

    // 0x1405a5d51: add rsi, rcx
    rsi = t135;

    // 0x1405a5d54: imul rdi, rdx
    rdi = t136;

    // 0x1405a5d58: add rdi, qword ptr [rbp - 0x68]
    rdi = t137;

    // 0x1405a5d5c: imul r10, rax
    r10 = t138;

    // 0x1405a5d60: add r10, rdi
    r10 = t139;

    // 0x1405a5d67: add r10, rsi
    r10 = v7542;

    // 0x1405a5d6a: mov rax, qword ptr [rbp - 0xd0]
    rax = v3377;

    // 0x1405a5d71: sub rax, r14
    rax = v7586;

    // 0x1405a5d7b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5863;

    // 0x1405a5d7f: imul rcx, rax
    rcx = t140;

    // 0x1405a5d87: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3273;

    // 0x1405a5d8e: mov eax, r11d
    rax = t141;

    // 0x1405a5d91: and eax, 0xe6a26
    rax = t142;

    // 0x1405a5d96: add eax, eax
    rax = t143;

    // 0x1405a5d9d: lea esi, [r11 + rdx]
    rsi = t144;

    // 0x1405a5da6: and esi, ecx
    rsi = t145;

    // 0x1405a5da8: neg eax
    rax = t146;

    // 0x1405a5daa: lea ebx, [r11 + rax]
    rbx = t147;

    // 0x1405a5dae: add ebx, 0x1e6a26
    rbx = t148;

    // 0x1405a5db4: and ebx, ecx
    rbx = t149;

    // 0x1405a5db6: mov rcx, r11
    rcx = v7624;

    // 0x1405a5db9: shr rcx, 0x15
    rcx = t150;

    // 0x1405a5dbd: mov rax, r11
    rax = v7624;

    // 0x1405a5dc0: shr rax, 0x14
    rax = t151;

    // 0x1405a5dc4: and eax, 0x1d9b31
    rax = t152;

    // 0x1405a5dcd: setb dil
    rdi = t153;

    // 0x1405a5dd6: seta r13b
    r13 = t154;

    // 0x1405a5dda: add ecx, edi
    rcx = t155;

    // 0x1405a5ddc: mov r9d, edi
    r9 = t156;

    // 0x1405a5de7: lea r8d, [rcx + rdi]
    r8 = t157;

    // 0x1405a5deb: mov edx, r8d
    rdx = t157;

    // 0x1405a5dee: sub r8d, eax
    r8 = t158;

    // 0x1405a5df1: sub r8d, r13d
    r8 = t159;

    // 0x1405a5df4: mov esi, r8d
    rsi = t159;

    // 0x1405a5df7: shl r8, 0x15
    r8 = t160;

    // 0x1405a5dfb: or rbx, r8
    rbx = t161;

    // 0x1405a5e04: and edx, r8d
    rdx = t162;

    // 0x1405a5e07: and esi, r8d
    rsi = t163;

    // 0x1405a5e0a: mov r8, r11
    r8 = v7624;

    // 0x1405a5e0d: shr r8, 0x2a
    r8 = t164;

    // 0x1405a5e11: mov r14, r11
    r14 = v7624;

    // 0x1405a5e14: shr r14, 0x29
    r14 = t165;

    // 0x1405a5e18: and r14d, 0x18e884
    r14 = t166;

    // 0x1405a5e28: sete r15b
    r15 = t167;

    // 0x1405a5e2c: mov r12d, r15d
    r12 = t168;

    // 0x1405a5e2f: and r12d, r9d
    r12 = t169;

    // 0x1405a5e37: setb r9b
    r9 = t170;

    // 0x1405a5e3b: or r12d, r9d
    r12 = t171;

    // 0x1405a5e42: seta dil
    rdi = t172;

    // 0x1405a5e50: mov rdx, qword ptr [rbp - 0x170]
    rdx = v4035;

    // 0x1405a5e57: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4181;

    // 0x1405a5e62: add eax, r13d
    rax = t173;

    // 0x1405a5e65: neg eax
    rax = t174;

    // 0x1405a5e6e: sete dl
    rdx = t175;

    // 0x1405a5e71: add r12d, r8d
    r12 = t176;

    // 0x1405a5e7e: and rbx, rax
    rbx = t177;

    // 0x1405a5e81: mov ecx, edx
    rcx = t178;

    // 0x1405a5e83: and ecx, r13d
    rcx = t179;

    // 0x1405a5e86: or ecx, edi
    rcx = t180;

    // 0x1405a5e8d: lea r8d, [r12 + rax]
    r8 = t181;

    // 0x1405a5e91: mov esi, r8d
    rsi = t181;

    // 0x1405a5e99: and esi, eax
    rsi = t182;

    // 0x1405a5e9b: sub r8d, r14d
    r8 = t183;

    // 0x1405a5e9e: sub r8d, ecx
    r8 = t184;

    // 0x1405a5ea1: and eax, r8d
    rax = t185;

    // 0x1405a5eaa: shl r8, 0x2a
    r8 = t186;

    // 0x1405a5eae: or rbx, r8
    rbx = t187;

    // 0x1405a5eb1: mov r8, r11
    r8 = v7624;

    // 0x1405a5eb4: shr r8, 0x3f
    r8 = t188;

    // 0x1405a5eb8: shr r11, 0x3e
    r11 = t189;

    // 0x1405a5ebc: xor r11d, r8d
    r11 = t190;

    // 0x1405a5ec6: setb al
    rax = t191;

    // 0x1405a5ec9: and r15b, byte ptr [rbp - 0x68]
    r15 = t192;

    // 0x1405a5ecd: or r9b, r15b
    r9 = t193;

    // 0x1405a5ed7: sete r8b
    r8 = t194;

    // 0x1405a5edb: and r8b, r9b
    r8 = t195;

    // 0x1405a5ede: or r8b, al
    r8 = t196;

    // 0x1405a5ee1: xor r8b, r11b
    r8 = t197;

    // 0x1405a5ee4: and dl, r13b
    rdx = t198;

    // 0x1405a5ee7: or dil, dl
    rdi = t199;

    // 0x1405a5eea: or ecx, r14d
    rcx = t200;

    // 0x1405a5eed: neg ecx
    rcx = t201;

    // 0x1405a5ef5: sete al
    rax = t202;

    // 0x1405a5ef8: and al, dil
    rax = t203;

    // 0x1405a5f01: mov r12, qword ptr [rbp - 0x190]
    r12 = v3146;

    // 0x1405a5f08: mov r11, qword ptr [rbp - 0x28]
    r11 = v5755;

    // 0x1405a5f10: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6751;

    // 0x1405a5f19: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6888;

    // 0x1405a5f25: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6923;

    // 0x1405a5f31: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6979;

    // 0x1405a5f3a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7014;

    // 0x1405a5f49: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7178;

    // 0x1405a5f58: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7218;

    // 0x1405a5f64: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7372;

    // 0x1405a5f70: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7443;

    // 0x1405a5f7c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7489;

    // 0x1405a5f90: seta cl
    rcx = t204;

    // 0x1405a5f93: or cl, al
    rcx = t205;

    // 0x1405a5f95: xor cl, r8b
    rcx = t206;

    // 0x1405a5f98: movzx eax, cl
    rax = t207;

    // 0x1405a5f9b: shl rax, 0x3f
    rax = t208;

    // 0x1405a5f9f: btr rbx, 0x3f
    rbx = t209;

    // 0x1405a5fa4: or rbx, rax
    rbx = t210;

    // 0x1405a5fa7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7320;

    // 0x1405a5fab: sub rbx, rdx
    rbx = v8396;

    // 0x1405a5fae: mov rax, qword ptr [rbp - 0x10]
    rax = v7609;

    // 0x1405a5fb2: sub rbx, rax
    rbx = t211;

    // 0x1405a5fba: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7588;

    // 0x1405a5fc1: sub rcx, rax
    rcx = t212;

    // 0x1405a5fc4: add rax, rdx
    rax = v8413;

    // 0x1405a5fc7: add rax, rbx
    rax = v8437;

    // 0x1405a5fca: sub rcx, rbx
    rcx = v8429;

    // 0x1405a5fcd: mov r10, qword ptr [rbp - 0x18]
    r10 = v6740;

    // 0x1405a5fd5: add rcx, rax
    rcx = v8445;

    // 0x1405a5fea: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3208;

    // 0x1405a5ff4: mov r9, qword ptr [rbp - 0x20]
    r9 = v4588;

    // 0x1405a5ffc: mov rcx, rdx
    rcx = v8403;

    // 0x1405a6002: sub rcx, rax
    rcx = v8506;

    // 0x1405a6005: mov rdx, rcx
    rdx = v8514;

    // 0x1405a6015: add rax, rsi
    rax = v8488;

    // 0x1405a6029: add rdx, rcx
    rdx = v8544;

    // 0x1405a6048: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4437;

    // 0x1405a6073: add rax, rcx
    rax = v8622;

    // 0x1405a6094: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3286;

    // 0x1405a60ab: add rcx, rax
    rcx = v8679;

    // 0x1405a60c7: mov rax, qword ptr [rbp - 0x50]
    rax = v3105;

    // 0x1405a60cb: imul r8, rax
    r8 = t213;

    // 0x1405a60e0: imul rsi, rax
    rsi = t214;

    // 0x1405a60ee: add rax, rsi
    rax = t215;

    // 0x1405a60f5: sub rsi, rax
    rsi = v8732;

    // 0x1405a6102: add rcx, rsi
    rcx = t216;

    // 0x1405a610d: sub rsi, rcx
    rsi = v8750;

    // 0x1405a611a: add rdx, rsi
    rdx = t217;

    // 0x1405a6125: sub rsi, rdx
    rsi = v8772;

    // 0x1405a6128: mov r9, rsi
    r9 = v8794;

    // 0x1405a6135: add rsi, r9
    rsi = t218;

    // 0x1405a613c: add r8, rdi
    r8 = t219;

    // 0x1405a613f: add r8, rax
    r8 = v8818;

    // 0x1405a6142: add r8, rcx
    r8 = v8826;

    // 0x1405a6145: add r8, rdx
    r8 = v8834;

    // 0x1405a6148: add r8, rsi
    r8 = v8842;

    // 0x1405a6155: add rax, r8
    rax = t220;

    // 0x1405a6158: add rax, r11
    rax = t221;

    // 0x1405a6162: pop rbp
    rbp = v2057;

    // 0x140422662: mov rsp, r12
    rsp = v8210;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8225;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8238;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8251;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8264;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8277;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8290;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8303;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8316;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8329;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8342;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7578;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8467;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8908;

    // 0x14014ff7b: mov rax, rcx
    rax = v8902;

    // 0x14014ff88: mov r10, rsi
    r10 = v9036;

    // 0x14014ff8b: imul r10, r8
    r10 = t222;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9044;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t223;

    // 0x14014ff96: mov rcx, r10
    rcx = v9044;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t224;

    // 0x14014ff9d: shr rbx, cl
    rbx = t225;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8958;

    // 0x14014ffa3: xor rbx, r10
    rbx = t226;

    // 0x14014ffa6: imul rbx, r8
    rbx = t227;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t228;

    // 0x14014ffad: shl rax, 0x30
    rax = t229;

    // 0x14014ffb1: or rax, r9
    rax = t230;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t231;

    // 0x14014ffc9: neg rcx
    rcx = t232;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t233;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t234;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t235;

    // 0x14014fff8: imul rdx, rbx
    rdx = t236;

    // 0x140150003: sub r9, rdx
    r9 = t237;

    // 0x140150006: mov rdx, rax
    rdx = v9100;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t238;
    *(uint8_t*)0x7fff001fee4e = t239;
    *(uint8_t*)0x7fff001fee4d = t240;
    *(uint8_t*)0x7fff001fee4c = t241;
    *(uint8_t*)0x7fff001fee4b = t242;
    *(uint8_t*)0x7fff001fee4a = t243;
    *(uint8_t*)0x7fff001fee49 = t244;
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
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t252;
    *(uint8_t*)0x7fff001fee96 = t253;
    *(uint8_t*)0x7fff001fee95 = t254;
    *(uint8_t*)0x7fff001fee94 = t255;
    *(uint8_t*)0x7fff001fee93 = t256;
    *(uint8_t*)0x7fff001fee92 = t257;
    *(uint8_t*)0x7fff001fee91 = t258;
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
    *(uint8_t*)0x7fff001feecf = t259;
    *(uint8_t*)0x7fff001feece = t260;
    *(uint8_t*)0x7fff001feecd = t261;
    *(uint8_t*)0x7fff001feecc = t262;
    *(uint8_t*)0x7fff001feecb = t263;
    *(uint8_t*)0x7fff001feeca = t264;
    *(uint8_t*)0x7fff001feec9 = t265;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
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
    *(uint8_t*)0x7fff001fef2f = t273;
    *(uint8_t*)0x7fff001fef2e = t274;
    *(uint8_t*)0x7fff001fef2d = t275;
    *(uint8_t*)0x7fff001fef2c = t276;
    *(uint8_t*)0x7fff001fef2b = t277;
    *(uint8_t*)0x7fff001fef2a = t278;
    *(uint8_t*)0x7fff001fef29 = t279;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t280;
    *(uint8_t*)0x7fff001fef3e = t281;
    *(uint8_t*)0x7fff001fef3d = t282;
    *(uint8_t*)0x7fff001fef3c = t283;
    *(uint8_t*)0x7fff001fef3b = t284;
    *(uint8_t*)0x7fff001fef3a = t285;
    *(uint8_t*)0x7fff001fef39 = t286;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t287;
    *(uint8_t*)0x7fff001fef46 = t288;
    *(uint8_t*)0x7fff001fef45 = t289;
    *(uint8_t*)0x7fff001fef44 = t290;
    *(uint8_t*)0x7fff001fef43 = t291;
    *(uint8_t*)0x7fff001fef42 = t292;
    *(uint8_t*)0x7fff001fef41 = t293;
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
    *(uint8_t*)0x7fff001fef67 = t294;
    *(uint8_t*)0x7fff001fef66 = t295;
    *(uint8_t*)0x7fff001fef65 = t296;
    *(uint8_t*)0x7fff001fef64 = t297;
    *(uint8_t*)0x7fff001fef63 = t298;
    *(uint8_t*)0x7fff001fef62 = t299;
    *(uint8_t*)0x7fff001fef61 = t300;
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
    *(uint8_t*)0x7fff001fef97 = t301;
    *(uint8_t*)0x7fff001fef96 = t302;
    *(uint8_t*)0x7fff001fef95 = t303;
    *(uint8_t*)0x7fff001fef94 = t304;
    *(uint8_t*)0x7fff001fef93 = t305;
    *(uint8_t*)0x7fff001fef92 = t306;
    *(uint8_t*)0x7fff001fef91 = t307;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t308;
    *(uint8_t*)0x7fff001fef9e = t309;
    *(uint8_t*)0x7fff001fef9d = t310;
    *(uint8_t*)0x7fff001fef9c = t311;
    *(uint8_t*)0x7fff001fef9b = t312;
    *(uint8_t*)0x7fff001fef9a = t313;
    *(uint8_t*)0x7fff001fef99 = t314;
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
    *(uint8_t*)0x7fff001fefb7 = t315;
    *(uint8_t*)0x7fff001fefb6 = t316;
    *(uint8_t*)0x7fff001fefb5 = t317;
    *(uint8_t*)0x7fff001fefb4 = t318;
    *(uint8_t*)0x7fff001fefb3 = t319;
    *(uint8_t*)0x7fff001fefb2 = t320;
    *(uint8_t*)0x7fff001fefb1 = t321;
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

    // 0x14046f89b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423ff407: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423ff418: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405a4e6b: push rbp
    *(uint8_t*)0x7fff001fee37 = t294;
    *(uint8_t*)0x7fff001fee36 = t295;
    *(uint8_t*)0x7fff001fee35 = t296;
    *(uint8_t*)0x7fff001fee34 = t297;
    *(uint8_t*)0x7fff001fee33 = t298;
    *(uint8_t*)0x7fff001fee32 = t299;
    *(uint8_t*)0x7fff001fee31 = t300;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405a4e92: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7e53e854195ef04e;

    // 0x1405a4ea8: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1405a4ecf: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2815;

    // 0x1405a4ef1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2897;

    // 0x1405a4f16: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2943;

    // 0x1405a4fb3: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t322;
    *(uint8_t*)0x7fff001fecb6 = t323;
    *(uint8_t*)0x7fff001fecb5 = t324;
    *(uint8_t*)0x7fff001fecb4 = t325;
    *(uint8_t*)0x7fff001fecb3 = t326;
    *(uint8_t*)0x7fff001fecb2 = t327;
    *(uint8_t*)0x7fff001fecb1 = t328;
    *(uint64_t*)0x7fff001fecb0 = v3091;

    // 0x1405a4fba: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t329;

    // 0x1405a4fc0: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t330;
    *(uint8_t*)0x7fff001fede6 = t331;
    *(uint8_t*)0x7fff001fede5 = t332;
    *(uint8_t*)0x7fff001fede4 = t333;
    *(uint8_t*)0x7fff001fede3 = t334;
    *(uint8_t*)0x7fff001fede2 = t335;
    *(uint8_t*)0x7fff001fede1 = t336;
    *(uint64_t*)0x7fff001fede0 = v3105;

    // 0x1405a4fce: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3127;

    // 0x1405a4ff4: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xdeb20d30b600b1e5;

    // 0x1405a4ff7: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1405a5007: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xdeb20d30b600b1e6;

    // 0x1405a500d: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v3146;

    // 0x1405a5017: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xb8;
    *(uint8_t*)0x7fff001fed36 = 0x1;
    *(uint8_t*)0x7fff001fed35 = 0x84;
    *(uint8_t*)0x7fff001fed34 = 0x16;
    *(uint8_t*)0x7fff001fed33 = 0x31;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0x37;
    *(uint64_t*)0x7fff001fed30 = v3208;

    // 0x1405a5022: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t337;
    *(uint8_t*)0x7fff001fedee = t338;
    *(uint8_t*)0x7fff001feded = t339;
    *(uint8_t*)0x7fff001fedec = t340;
    *(uint8_t*)0x7fff001fedeb = t341;
    *(uint8_t*)0x7fff001fedea = t342;
    *(uint8_t*)0x7fff001fede9 = t343;
    *(uint64_t*)0x7fff001fede8 = v3221;

    // 0x1405a502a: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t344;
    *(uint8_t*)0x7fff001fed76 = t345;
    *(uint8_t*)0x7fff001fed75 = t346;
    *(uint8_t*)0x7fff001fed74 = t347;
    *(uint8_t*)0x7fff001fed73 = t348;
    *(uint8_t*)0x7fff001fed72 = t349;
    *(uint8_t*)0x7fff001fed71 = t350;
    *(uint64_t*)0x7fff001fed70 = v3234;

    // 0x1405a5035: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3247;

    // 0x1405a5040: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t351;
    *(uint8_t*)0x7fff001fece6 = t352;
    *(uint8_t*)0x7fff001fece5 = t353;
    *(uint8_t*)0x7fff001fece4 = t354;
    *(uint8_t*)0x7fff001fece3 = t355;
    *(uint8_t*)0x7fff001fece2 = t356;
    *(uint8_t*)0x7fff001fece1 = t357;
    *(uint64_t*)0x7fff001fece0 = v3260;

    // 0x1405a504e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t358;
    *(uint8_t*)0x7fff001fed86 = t359;
    *(uint8_t*)0x7fff001fed85 = t360;
    *(uint8_t*)0x7fff001fed84 = t361;
    *(uint8_t*)0x7fff001fed83 = t362;
    *(uint8_t*)0x7fff001fed82 = t363;
    *(uint8_t*)0x7fff001fed81 = t364;
    *(uint64_t*)0x7fff001fed80 = v3273;

    // 0x1405a505c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3286;

    // 0x1405a506a: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t365;
    *(uint8_t*)0x7fff001fecd6 = t366;
    *(uint8_t*)0x7fff001fecd5 = t367;
    *(uint8_t*)0x7fff001fecd4 = t368;
    *(uint8_t*)0x7fff001fecd3 = t369;
    *(uint8_t*)0x7fff001fecd2 = t370;
    *(uint8_t*)0x7fff001fecd1 = t371;
    *(uint64_t*)0x7fff001fecd0 = v3299;

    // 0x1405a5078: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3312;

    // 0x1405a5083: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t372;
    *(uint8_t*)0x7fff001fed9e = t373;
    *(uint8_t*)0x7fff001fed9d = t374;
    *(uint8_t*)0x7fff001fed9c = t375;
    *(uint8_t*)0x7fff001fed9b = t376;
    *(uint8_t*)0x7fff001fed9a = t377;
    *(uint8_t*)0x7fff001fed99 = t378;
    *(uint64_t*)0x7fff001fed98 = v3325;

    // 0x1405a5091: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t379;
    *(uint8_t*)0x7fff001fecae = t380;
    *(uint8_t*)0x7fff001fecad = t381;
    *(uint8_t*)0x7fff001fecac = t382;
    *(uint8_t*)0x7fff001fecab = t383;
    *(uint8_t*)0x7fff001fecaa = t384;
    *(uint8_t*)0x7fff001feca9 = t385;
    *(uint64_t*)0x7fff001feca8 = v3338;

    // 0x1405a509f: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t386;
    *(uint8_t*)0x7fff001fed96 = t387;
    *(uint8_t*)0x7fff001fed95 = t388;
    *(uint8_t*)0x7fff001fed94 = t389;
    *(uint8_t*)0x7fff001fed93 = t390;
    *(uint8_t*)0x7fff001fed92 = t391;
    *(uint8_t*)0x7fff001fed91 = t392;
    *(uint64_t*)0x7fff001fed90 = v3351;

    // 0x1405a50ad: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t393;
    *(uint8_t*)0x7fff001fecce = t394;
    *(uint8_t*)0x7fff001feccd = t395;
    *(uint8_t*)0x7fff001feccc = t396;
    *(uint8_t*)0x7fff001feccb = t397;
    *(uint8_t*)0x7fff001fecca = t398;
    *(uint8_t*)0x7fff001fecc9 = t399;
    *(uint64_t*)0x7fff001fecc8 = v3364;

    // 0x1405a50bb: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t400;
    *(uint8_t*)0x7fff001fed66 = t401;
    *(uint8_t*)0x7fff001fed65 = t402;
    *(uint8_t*)0x7fff001fed64 = t403;
    *(uint8_t*)0x7fff001fed63 = t404;
    *(uint8_t*)0x7fff001fed62 = t405;
    *(uint8_t*)0x7fff001fed61 = t406;
    *(uint64_t*)0x7fff001fed60 = v3377;

    // 0x1405a50c6: mov qword ptr [r10 + r14], rax
    *(uint8_t*)0x7fff001fec97 = 0xa5;
    *(uint8_t*)0x7fff001fec96 = 0x5d;
    *(uint8_t*)0x7fff001fec95 = 0x64;
    *(uint8_t*)0x7fff001fec94 = 0xb1;
    *(uint8_t*)0x7fff001fec93 = 0xfb;
    *(uint8_t*)0x7fff001fec92 = 0x40;
    *(uint8_t*)0x7fff001fec91 = 0x8f;
    *(uint64_t*)0x7fff001fec90 = v3390;

    // 0x1405a50d4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3407;

    // 0x1405a5121: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3523;

    // 0x1405a5129: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3536;

    // 0x1405a5131: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xa5;
    *(uint8_t*)0x7fff001fedce = 0x5d;
    *(uint8_t*)0x7fff001fedcd = 0x64;
    *(uint8_t*)0x7fff001fedcc = 0xb1;
    *(uint64_t*)0x7fff001fedc8 = v3549;

    // 0x1405a5139: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3562;

    // 0x1405a5144: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v3575;

    // 0x1405a5159: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3590;

    // 0x1405a51e0: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t407;
    *(uint8_t*)0x7fff001fedd6 = t408;
    *(uint8_t*)0x7fff001fedd5 = t409;
    *(uint8_t*)0x7fff001fedd4 = t410;
    *(uint8_t*)0x7fff001fedd3 = t411;
    *(uint8_t*)0x7fff001fedd2 = t412;
    *(uint8_t*)0x7fff001fedd1 = t413;
    *(uint64_t*)0x7fff001fedd0 = v3755;

    // 0x1405a5248: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t414;
    *(uint8_t*)0x7fff001fecf6 = t415;
    *(uint8_t*)0x7fff001fecf5 = t416;
    *(uint8_t*)0x7fff001fecf4 = t417;
    *(uint8_t*)0x7fff001fecf3 = t418;
    *(uint8_t*)0x7fff001fecf2 = t419;
    *(uint8_t*)0x7fff001fecf1 = t420;
    *(uint64_t*)0x7fff001fecf0 = v3900;

    // 0x1405a52af: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t421;
    *(uint8_t*)0x7fff001fecc6 = t422;
    *(uint8_t*)0x7fff001fecc5 = t423;
    *(uint8_t*)0x7fff001fecc4 = t424;
    *(uint8_t*)0x7fff001fecc3 = t425;
    *(uint8_t*)0x7fff001fecc2 = t426;
    *(uint8_t*)0x7fff001fecc1 = t427;
    *(uint64_t*)0x7fff001fecc0 = v4035;

    // 0x1405a5333: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint64_t*)0x7fff001fecd8 = v4181;

    // 0x1405a5406: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t428;
    *(uint8_t*)0x7fff001fee0e = t429;
    *(uint8_t*)0x7fff001fee0d = t430;
    *(uint8_t*)0x7fff001fee0c = t431;
    *(uint8_t*)0x7fff001fee0b = t432;
    *(uint8_t*)0x7fff001fee0a = t433;
    *(uint8_t*)0x7fff001fee09 = t434;
    *(uint64_t*)0x7fff001fee08 = v4416;

    // 0x1405a541b: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0xc7;
    *(uint8_t*)0x7fff001fecbe = 0xbc;
    *(uint8_t*)0x7fff001fecbd = 0x30;
    *(uint8_t*)0x7fff001fecbc = 0x1a;
    *(uint8_t*)0x7fff001fecbb = 0x65;
    *(uint8_t*)0x7fff001fecba = 0xc7;
    *(uint8_t*)0x7fff001fecb9 = 0x42;
    *(uint64_t*)0x7fff001fecb8 = v4437;

    // 0x1405a543b: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xbd;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0x75;
    *(uint8_t*)0x7fff001fecfc = 0x6d;
    *(uint8_t*)0x7fff001fecfb = 0x6b;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xea;
    *(uint64_t*)0x7fff001fecf8 = v4482;

    // 0x1405a5485: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x5c;
    *(uint8_t*)0x7fff001fed0e = 0x9a;
    *(uint8_t*)0x7fff001fed0d = 0xa;
    *(uint8_t*)0x7fff001fed0c = 0x9b;
    *(uint8_t*)0x7fff001fed0b = 0x7c;
    *(uint8_t*)0x7fff001fed0a = 0x16;
    *(uint8_t*)0x7fff001fed09 = 0x79;
    *(uint64_t*)0x7fff001fed08 = v4566;

    // 0x1405a549a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4588;

    // 0x1405a54cf: mov ecx, edx
    *(bytes<0>*)<sym> = t435;

    // 0x1405a5501: mov ecx, edx
    *(bytes<0>*)<sym> = t436;

    // 0x1405a5520: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t437;
    *(uint8_t*)0x7fff001fed16 = t438;
    *(uint8_t*)0x7fff001fed15 = t439;
    *(uint8_t*)0x7fff001fed14 = t440;
    *(uint8_t*)0x7fff001fed13 = t441;
    *(uint8_t*)0x7fff001fed12 = t442;
    *(uint8_t*)0x7fff001fed11 = t443;
    *(uint64_t*)0x7fff001fed10 = v4750;

    // 0x1405a554a: mov ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x1405a5569: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t445;
    *(uint8_t*)0x7fff001fed1e = t446;
    *(uint8_t*)0x7fff001fed1d = t447;
    *(uint8_t*)0x7fff001fed1c = t448;
    *(uint8_t*)0x7fff001fed1b = t449;
    *(uint8_t*)0x7fff001fed1a = t450;
    *(uint8_t*)0x7fff001fed19 = t451;
    *(uint64_t*)0x7fff001fed18 = v4835;

    // 0x1405a5574: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v4855;

    // 0x1405a5589: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4887;

    // 0x1405a55d4: mov ecx, edx
    *(bytes<0>*)<sym> = t452;

    // 0x1405a55f5: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t453;
    *(uint8_t*)0x7fff001fed26 = t454;
    *(uint8_t*)0x7fff001fed25 = t455;
    *(uint8_t*)0x7fff001fed24 = t456;
    *(uint8_t*)0x7fff001fed23 = t457;
    *(uint8_t*)0x7fff001fed22 = t458;
    *(uint8_t*)0x7fff001fed21 = t459;
    *(uint64_t*)0x7fff001fed20 = v5019;

    // 0x1405a5625: mov ecx, edx
    *(bytes<0>*)<sym> = t460;

    // 0x1405a5630: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5088;

    // 0x1405a5644: mov qword ptr [rbp - 0x88], r13
    *(uint64_t*)0x7fff001feda8 = v4927;

    // 0x1405a565f: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5161;

    // 0x1405a5669: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5176;

    // 0x1405a573f: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x20;
    *(uint8_t*)0x7fff001fed56 = 0xd3;
    *(uint8_t*)0x7fff001fed55 = 0xca;
    *(uint8_t*)0x7fff001fed54 = 0x4d;
    *(uint8_t*)0x7fff001fed53 = 0xb2;
    *(uint8_t*)0x7fff001fed52 = 0xb1;
    *(uint8_t*)0x7fff001fed51 = 0x51;
    *(uint64_t*)0x7fff001fed50 = v5233;

    // 0x1405a5754: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5457;

    // 0x1405a57a5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd2a0ace2b9c1c9ab;

    // 0x1405a57cb: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5574;

    // 0x1405a57fe: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x8d;
    *(uint8_t*)0x7fff001fed06 = 0xf3;
    *(uint8_t*)0x7fff001fed05 = 0x58;
    *(uint8_t*)0x7fff001fed04 = 0x77;
    *(uint8_t*)0x7fff001fed03 = 0x5b;
    *(uint8_t*)0x7fff001fed02 = 0x18;
    *(uint8_t*)0x7fff001fed01 = 0x8;
    *(uint64_t*)0x7fff001fed00 = v5647;

    // 0x1405a5850: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t461;
    *(uint8_t*)0x7fff001fee0e = t462;
    *(uint8_t*)0x7fff001fee0d = t463;
    *(uint8_t*)0x7fff001fee0c = t464;
    *(uint8_t*)0x7fff001fee0b = t465;
    *(uint8_t*)0x7fff001fee0a = t466;
    *(uint8_t*)0x7fff001fee09 = t467;
    *(uint64_t*)0x7fff001fee08 = v5755;

    // 0x1405a5866: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5793;

    // 0x1405a588a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t468;
    *(uint8_t*)0x7fff001fedee = t469;
    *(uint8_t*)0x7fff001feded = t470;
    *(uint8_t*)0x7fff001fedec = t471;
    *(uint8_t*)0x7fff001fedeb = t472;
    *(uint8_t*)0x7fff001fedea = t473;
    *(uint8_t*)0x7fff001fede9 = t474;
    *(uint64_t*)0x7fff001fede8 = v5842;

    // 0x1405a5896: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
    *(uint64_t*)0x7fff001fee20 = v5863;

    // 0x1405a589e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t479;
    *(uint8_t*)0x7fff001fedae = t480;
    *(uint8_t*)0x7fff001fedad = t481;
    *(uint8_t*)0x7fff001fedac = t482;
    *(uint8_t*)0x7fff001fedab = t483;
    *(uint8_t*)0x7fff001fedaa = t484;
    *(uint8_t*)0x7fff001feda9 = t485;
    *(uint64_t*)0x7fff001feda8 = v5881;

    // 0x1405a58b3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5898;

    // 0x1405a58cc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5929;

    // 0x1405a5935: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a593c: mov dword ptr [rbp - 0x18], r12d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1405a5943: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a59a7: cmp qword ptr [rbp - 0x108], rbx
    *(bytes<0>*)<sym> = v5929;

    // 0x1405a59b1: cmp r14, rbx
    *(bytes<0>*)<sym> = v5982;

    // 0x1405a59c0: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a59d6: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a59f7: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a59ff: mov dword ptr [rbp - 0xd4], r15d
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x1405a5a60: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a5a72: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a5a8e: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a5a99: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405a5afa: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t486;
    *(uint8_t*)0x7fff001fedee = t487;
    *(uint8_t*)0x7fff001feded = t488;
    *(uint8_t*)0x7fff001fedec = t489;
    *(uint8_t*)0x7fff001fedeb = t490;
    *(uint8_t*)0x7fff001fedea = t491;
    *(uint8_t*)0x7fff001fede9 = t492;
    *(uint64_t*)0x7fff001fede8 = v6751;

    // 0x1405a5b3f: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x31;
    *(uint8_t*)0x7fff001fed9e = 0xe7;
    *(uint8_t*)0x7fff001fed9d = 0x34;
    *(uint8_t*)0x7fff001fed9c = 0xde;
    *(uint8_t*)0x7fff001fed9b = 0x35;
    *(uint8_t*)0x7fff001fed9a = 0xb7;
    *(uint8_t*)0x7fff001fed99 = 0x4e;
    *(uint64_t*)0x7fff001fed98 = v6818;

    // 0x1405a5b66: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t493;
    *(uint8_t*)0x7fff001fed76 = t494;
    *(uint8_t*)0x7fff001fed75 = t495;
    *(uint8_t*)0x7fff001fed74 = t496;
    *(uint8_t*)0x7fff001fed73 = t497;
    *(uint8_t*)0x7fff001fed72 = t498;
    *(uint8_t*)0x7fff001fed71 = t499;
    *(uint64_t*)0x7fff001fed70 = v6888;

    // 0x1405a5b85: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v6923;

    // 0x1405a5bb0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t500;
    *(uint8_t*)0x7fff001fedb6 = t501;
    *(uint8_t*)0x7fff001fedb5 = t502;
    *(uint8_t*)0x7fff001fedb4 = t503;
    *(uint8_t*)0x7fff001fedb3 = t504;
    *(uint8_t*)0x7fff001fedb2 = t505;
    *(uint8_t*)0x7fff001fedb1 = t506;
    *(uint64_t*)0x7fff001fedb0 = v6979;

    // 0x1405a5bcc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t507;
    *(uint8_t*)0x7fff001fed6e = t508;
    *(uint8_t*)0x7fff001fed6d = t509;
    *(uint8_t*)0x7fff001fed6c = t510;
    *(uint8_t*)0x7fff001fed6b = t511;
    *(uint8_t*)0x7fff001fed6a = t512;
    *(uint8_t*)0x7fff001fed69 = t513;
    *(uint64_t*)0x7fff001fed68 = v7014;

    // 0x1405a5bf1: or edi, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x1405a5bf4: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7044;

    // 0x1405a5bf7: adc r13d, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x1405a5bfd: cmp rdx, rax
    *(bytes<0>*)<sym> = v7044;

    // 0x1405a5c00: sbb r13d, edi
    *(bytes<0>*)<sym> = t516;

    // 0x1405a5c32: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t517;
    *(uint8_t*)0x7fff001fed8e = t518;
    *(uint8_t*)0x7fff001fed8d = t519;
    *(uint8_t*)0x7fff001fed8c = t520;
    *(uint8_t*)0x7fff001fed8b = t521;
    *(uint8_t*)0x7fff001fed8a = t522;
    *(uint8_t*)0x7fff001fed89 = t523;
    *(uint64_t*)0x7fff001fed88 = v7178;

    // 0x1405a5c40: imul edx, edi, 0x2d7ba7
    *(bytes<0>*)<sym> = t524;

    // 0x1405a5c54: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7218;

    // 0x1405a5c66: movzx r10d, al
    *(bytes<0>*)<sym> = t525;
    *(bytes<0>*)<sym> = t526;

    // 0x1405a5cba: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7320;

    // 0x1405a5cc6: movzx eax, dl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x1405a5cc9: and eax, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x1405a5cd5: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t530;
    *(uint8_t*)0x7fff001fedbe = t531;
    *(uint8_t*)0x7fff001fedbd = t532;
    *(uint8_t*)0x7fff001fedbc = t533;
    *(uint8_t*)0x7fff001fedbb = t534;
    *(uint8_t*)0x7fff001fedba = t535;
    *(uint8_t*)0x7fff001fedb9 = t536;
    *(uint64_t*)0x7fff001fedb8 = v7372;

    // 0x1405a5d02: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t537;
    *(uint8_t*)0x7fff001fedfe = t538;
    *(uint8_t*)0x7fff001fedfd = t539;
    *(uint8_t*)0x7fff001fedfc = t540;
    *(uint8_t*)0x7fff001fedfb = t541;
    *(uint8_t*)0x7fff001fedfa = t542;
    *(uint8_t*)0x7fff001fedf9 = t543;
    *(uint64_t*)0x7fff001fedf8 = v7443;

    // 0x1405a5d18: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6740;

    // 0x1405a5d1f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t544;
    *(uint8_t*)0x7fff001fedf6 = t545;
    *(uint8_t*)0x7fff001fedf5 = t546;
    *(uint8_t*)0x7fff001fedf4 = t547;
    *(uint8_t*)0x7fff001fedf3 = t548;
    *(uint8_t*)0x7fff001fedf2 = t549;
    *(uint8_t*)0x7fff001fedf1 = t550;
    *(uint64_t*)0x7fff001fedf0 = v7489;

    // 0x1405a5d74: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t551;
    *(uint8_t*)0x7fff001fed66 = t552;
    *(uint8_t*)0x7fff001fed65 = t553;
    *(uint8_t*)0x7fff001fed64 = t554;
    *(uint8_t*)0x7fff001fed63 = t555;
    *(uint8_t*)0x7fff001fed62 = t556;
    *(uint8_t*)0x7fff001fed61 = t557;
    *(uint64_t*)0x7fff001fed60 = v7588;

    // 0x1405a5d83: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t558;
    *(uint8_t*)0x7fff001fee26 = t559;
    *(uint8_t*)0x7fff001fee25 = t560;
    *(uint8_t*)0x7fff001fee24 = t561;
    *(uint8_t*)0x7fff001fee23 = t562;
    *(uint8_t*)0x7fff001fee22 = t563;
    *(uint8_t*)0x7fff001fee21 = t564;
    *(uint64_t*)0x7fff001fee20 = v7609;

    // 0x1405a5d8e: mov eax, r11d
    *(bytes<0>*)<sym> = t565;

    // 0x1405a5d91: and eax, 0xe6a26
    *(bytes<0>*)<sym> = t566;

    // 0x1405a5d96: add eax, eax
    *(bytes<0>*)<sym> = t567;

    // 0x1405a5d9d: lea esi, [r11 + rdx]
    *(bytes<0>*)<sym> = t568;

    // 0x1405a5da6: and esi, ecx
    *(bytes<0>*)<sym> = t569;

    // 0x1405a5da8: neg eax
    *(bytes<0>*)<sym> = t570;

    // 0x1405a5daa: lea ebx, [r11 + rax]
    *(bytes<0>*)<sym> = t571;

    // 0x1405a5dae: add ebx, 0x1e6a26
    *(bytes<0>*)<sym> = t572;

    // 0x1405a5db4: and ebx, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x1405a5dc4: and eax, 0x1d9b31
    *(bytes<0>*)<sym> = t574;

    // 0x1405a5dcb: cmp esi, edx
    *(bytes<0>*)<sym> = t575;

    // 0x1405a5dd4: cmp ebx, esi
    *(bytes<0>*)<sym> = t576;

    // 0x1405a5dda: add ecx, edi
    *(bytes<0>*)<sym> = t577;

    // 0x1405a5ddc: mov r9d, edi
    *(bytes<0>*)<sym> = t578;

    // 0x1405a5ddf: mov dword ptr [rbp - 0x68], edi
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = t578;

    // 0x1405a5de7: lea r8d, [rcx + rdi]
    *(bytes<0>*)<sym> = t579;

    // 0x1405a5dee: sub r8d, eax
    *(bytes<0>*)<sym> = t580;

    // 0x1405a5df1: sub r8d, r13d
    *(bytes<0>*)<sym> = t581;

    // 0x1405a5e04: and edx, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x1405a5e07: and esi, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x1405a5e18: and r14d, 0x18e884
    *(bytes<0>*)<sym> = t584;

    // 0x1405a5e22: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t585;

    // 0x1405a5e2c: mov r12d, r15d
    *(bytes<0>*)<sym> = t586;

    // 0x1405a5e2f: and r12d, r9d
    *(bytes<0>*)<sym> = t587;

    // 0x1405a5e35: cmp edx, edi
    *(bytes<0>*)<sym> = t588;

    // 0x1405a5e3b: or r12d, r9d
    *(bytes<0>*)<sym> = t589;

    // 0x1405a5e40: cmp esi, edx
    *(bytes<0>*)<sym> = t590;

    // 0x1405a5e5e: mov qword ptr [rcx + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7927;

    // 0x1405a5e62: add eax, r13d
    *(bytes<0>*)<sym> = t591;

    // 0x1405a5e65: neg eax
    *(bytes<0>*)<sym> = t592;

    // 0x1405a5e69: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t593;

    // 0x1405a5e71: add r12d, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x1405a5e81: mov ecx, edx
    *(bytes<0>*)<sym> = t595;

    // 0x1405a5e83: and ecx, r13d
    *(bytes<0>*)<sym> = t596;

    // 0x1405a5e86: or ecx, edi
    *(bytes<0>*)<sym> = t597;

    // 0x1405a5e8d: lea r8d, [r12 + rax]
    *(bytes<0>*)<sym> = t598;

    // 0x1405a5e99: and esi, eax
    *(bytes<0>*)<sym> = t599;

    // 0x1405a5e9b: sub r8d, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x1405a5e9e: sub r8d, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1405a5ea1: and eax, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x1405a5ea4: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t603;
    *(uint8_t*)0x7fff001fed92 = t604;
    *(uint8_t*)0x7fff001fed91 = t605;
    *(uint32_t*)0x7fff001fed90 = v8046;

    // 0x1405a5ebc: xor r11d, r8d
    *(bytes<0>*)<sym> = t606;

    // 0x1405a5ec4: cmp esi, eax
    *(bytes<0>*)<sym> = t607;

    // 0x1405a5ed0: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t608;

    // 0x1405a5eea: or ecx, r14d
    *(bytes<0>*)<sym> = t609;

    // 0x1405a5eed: neg ecx
    *(bytes<0>*)<sym> = t610;

    // 0x1405a5eef: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t611;

    // 0x1405a5efb: cmp dword ptr [rbp - 0xa0], esi
    *(bytes<0>*)<sym> = t612;

    // 0x1405a5f0c: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t613;
    *(uint8_t*)0x7fff001fee46 = t614;
    *(uint8_t*)0x7fff001fee45 = t615;
    *(uint8_t*)0x7fff001fee44 = t616;
    *(uint8_t*)0x7fff001fee43 = t617;
    *(uint8_t*)0x7fff001fee42 = t618;
    *(uint8_t*)0x7fff001fee41 = t619;
    *(uint64_t*)0x7fff001fee40 = v8212;

    // 0x1405a5f14: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t620;
    *(uint8_t*)0x7fff001fee4e = t621;
    *(uint8_t*)0x7fff001fee4d = t622;
    *(uint8_t*)0x7fff001fee4c = t623;
    *(uint8_t*)0x7fff001fee4b = t624;
    *(uint8_t*)0x7fff001fee4a = t625;
    *(uint8_t*)0x7fff001fee49 = t626;
    *(uint64_t*)0x7fff001fee48 = v8225;

    // 0x1405a5f20: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t627;
    *(uint8_t*)0x7fff001fee76 = t628;
    *(uint8_t*)0x7fff001fee75 = t629;
    *(uint8_t*)0x7fff001fee74 = t630;
    *(uint8_t*)0x7fff001fee73 = t631;
    *(uint8_t*)0x7fff001fee72 = t632;
    *(uint8_t*)0x7fff001fee71 = t633;
    *(uint64_t*)0x7fff001fee70 = v8238;

    // 0x1405a5f2c: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8251;

    // 0x1405a5f35: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t634;
    *(uint8_t*)0x7fff001fee96 = t635;
    *(uint8_t*)0x7fff001fee95 = t636;
    *(uint8_t*)0x7fff001fee94 = t637;
    *(uint8_t*)0x7fff001fee93 = t638;
    *(uint8_t*)0x7fff001fee92 = t639;
    *(uint8_t*)0x7fff001fee91 = t640;
    *(uint64_t*)0x7fff001fee90 = v8264;

    // 0x1405a5f41: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t641;
    *(uint8_t*)0x7fff001feece = t642;
    *(uint8_t*)0x7fff001feecd = t643;
    *(uint8_t*)0x7fff001feecc = t644;
    *(uint8_t*)0x7fff001feecb = t645;
    *(uint8_t*)0x7fff001feeca = t646;
    *(uint8_t*)0x7fff001feec9 = t647;
    *(uint64_t*)0x7fff001feec8 = v8277;

    // 0x1405a5f50: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t648;
    *(uint8_t*)0x7fff001fef2e = t649;
    *(uint8_t*)0x7fff001fef2d = t650;
    *(uint8_t*)0x7fff001fef2c = t651;
    *(uint8_t*)0x7fff001fef2b = t652;
    *(uint8_t*)0x7fff001fef2a = t653;
    *(uint8_t*)0x7fff001fef29 = t654;
    *(uint64_t*)0x7fff001fef28 = v8290;

    // 0x1405a5f5c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8303;

    // 0x1405a5f68: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t655;
    *(uint8_t*)0x7fff001fef3e = t656;
    *(uint8_t*)0x7fff001fef3d = t657;
    *(uint8_t*)0x7fff001fef3c = t658;
    *(uint8_t*)0x7fff001fef3b = t659;
    *(uint8_t*)0x7fff001fef3a = t660;
    *(uint8_t*)0x7fff001fef39 = t661;
    *(uint64_t*)0x7fff001fef38 = v8316;

    // 0x1405a5f74: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t662;
    *(uint8_t*)0x7fff001fef66 = t663;
    *(uint8_t*)0x7fff001fef65 = t664;
    *(uint8_t*)0x7fff001fef64 = t665;
    *(uint8_t*)0x7fff001fef63 = t666;
    *(uint8_t*)0x7fff001fef62 = t667;
    *(uint8_t*)0x7fff001fef61 = t668;
    *(uint64_t*)0x7fff001fef60 = v8329;

    // 0x1405a5f80: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t669;
    *(uint8_t*)0x7fff001fef96 = t670;
    *(uint8_t*)0x7fff001fef95 = t671;
    *(uint8_t*)0x7fff001fef94 = t672;
    *(uint8_t*)0x7fff001fef93 = t673;
    *(uint8_t*)0x7fff001fef92 = t674;
    *(uint8_t*)0x7fff001fef91 = t675;
    *(uint64_t*)0x7fff001fef90 = v8342;

    // 0x1405a5f88: mov qword ptr [r12 + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t676;
    *(uint8_t*)0x7fff001fef9e = t677;
    *(uint8_t*)0x7fff001fef9d = t678;
    *(uint8_t*)0x7fff001fef9c = t679;
    *(uint8_t*)0x7fff001fef9b = t680;
    *(uint8_t*)0x7fff001fef9a = t681;
    *(uint8_t*)0x7fff001fef99 = t682;
    *(uint64_t*)0x7fff001fef98 = v7578;

    // 0x1405a5f98: movzx eax, cl
    *(bytes<0>*)<sym> = t683;
    *(bytes<0>*)<sym> = t684;

    // 0x1405a5fd8: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t685;
    *(uint8_t*)0x7fff001fefb6 = t686;
    *(uint8_t*)0x7fff001fefb5 = t687;
    *(uint8_t*)0x7fff001fefb4 = t688;
    *(uint8_t*)0x7fff001fefb3 = t689;
    *(uint8_t*)0x7fff001fefb2 = t690;
    *(uint8_t*)0x7fff001fefb1 = t691;
    *(uint64_t*)0x7fff001fefb0 = v8467;

    // 0x1405a602c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8556;

    // 0x1405a6076: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8634;

    // 0x1405a60ae: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8687;

    // 0x140422665: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x26;
    *(uint64_t*)0x7fff001fee38 = 0x14042266a;

    // 0x140422672: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x26;
    *(uint64_t*)0x7fff001feff8 = 0x140422676;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t692;
    *(uint8_t*)0x7fff001feff6 = t693;
    *(uint8_t*)0x7fff001feff5 = t694;
    *(uint8_t*)0x7fff001feff4 = t695;
    *(uint8_t*)0x7fff001feff3 = t696;
    *(uint8_t*)0x7fff001feff2 = t697;
    *(uint8_t*)0x7fff001feff1 = t698;
    *(uint64_t*)0x7fff001feff0 = v8914;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t699;
    *(uint8_t*)0x7fff001fefee = t700;
    *(uint8_t*)0x7fff001fefed = t701;
    *(uint8_t*)0x7fff001fefec = t702;
    *(uint8_t*)0x7fff001fefeb = t703;
    *(uint8_t*)0x7fff001fefea = t704;
    *(uint8_t*)0x7fff001fefe9 = t705;
    *(uint64_t*)0x7fff001fefe8 = v8922;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t706;
    *(uint8_t*)0x7fff001fefe6 = t707;
    *(uint8_t*)0x7fff001fefe5 = t708;
    *(uint8_t*)0x7fff001fefe4 = t709;
    *(uint8_t*)0x7fff001fefe3 = t710;
    *(uint8_t*)0x7fff001fefe2 = t711;
    *(uint8_t*)0x7fff001fefe1 = t712;
    *(uint64_t*)0x7fff001fefe0 = v8954;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t713;
    *(uint8_t*)0x7fff001fefde = t714;
    *(uint8_t*)0x7fff001fefdd = t715;
    *(uint8_t*)0x7fff001fefdc = t716;
    *(uint8_t*)0x7fff001fefdb = t717;
    *(uint8_t*)0x7fff001fefda = t718;
    *(uint8_t*)0x7fff001fefd9 = t719;
    *(uint64_t*)0x7fff001fefd8 = v8952;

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
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;
```
