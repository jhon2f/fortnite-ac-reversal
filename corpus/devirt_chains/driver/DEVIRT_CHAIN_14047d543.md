# Devirtualized pseudocode — chain driver_14047d543

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047d543` |
| seed | `0x6d19b03c55dec17c` |
| insns_emulated | `2148` |
| expected_insns | `1233` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1942 |
| raw mem_writes | 1917 |
| stmts after lifting | 3859 |
| constant-only writes before fold | 2305 |
| constant-only writes after fold  | 2305 |
| byte-stores coalesced | 196 |
| stmts killed by DCE | 1603 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef40
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3341 - v3289)
    t2 = (v3343 + v3364)
    t3 = (v3384 - v3289)
    t4 = (v3392 - v3380)
    t5 = (v3332 + v3289)
    t6 = (v3408 + v3380)
    t7 = (v3493 - v3248)
    t8 = (v3486 + v3495)
    t9 = (v3503 - v3451)
   t10 = (v3511 - v3480)
   t11 = (v3527 + v3519)
   t12 = (v3662 + v3495)
   t13 = (v3669 - v3679)
   t14 = (v3708 - v3704)
   t15 = (v3724 + v3716)
   t16 = (v3289 - v3856)
   t17 = (v3977 + v3995)
   t18 = (v4022 + v4014)
   t19 = (v4041 - v4034)
   t20 = (v4051 + v4043)
   t21 = (v4034 + v4724)
   t22 = (v4726 - v4734)
   t23 = (v4744 + v4736)
   t24 = (v4746 + v4756)
   t25 = (v4782 - v4734)
   t26 = (v4734 + v4772)
   t27 = (v4888 + v4724)
   t28 = (v4903 + v4895)
   t29 = (v4922 - v4915)
   t30 = (v4932 + v4924)
   t31 = (v4915 + v4724)
   t32 = (v4942 - v4950)
   t33 = (v4962 + v4954)
   t34 = (v4964 + v4972)
   t35 = (v4984 - v4950)
   t36 = (v4950 + v4772)
   t37 = (v6630 ^ v6626)
   t38 = (v6632 * v6626)
   t39 = (v6643 >> 0x3c)
   t40 = (v6652 >> 0x20)
   t41 = (v6654 >> (zext<64>(extract<7:0>(v6645)) & 0x3f))
   t42 = (v6661 ^ v6639)
   t43 = (v6678 * v6626)
   t44 = (v6691 ^ v6689)
   t45 = (v6693 * v6689)
   t46 = (v6704 >> 0x3c)
   t47 = (v6713 >> 0x20)
   t48 = (v6715 >> (zext<64>(extract<7:0>(v6706)) & 0x3f))
   t49 = (v6722 ^ v6700)
   t50 = (v6729 * v6689)
   t51 = (v6685 ^ v6736)
   t52 = (v6747 ^ v6740)
   t53 = (v6758 ^ v6756)
   t54 = (v6760 * v6756)
   t55 = (v6771 >> 0x3c)
   t56 = (v6780 >> 0x20)
   t57 = (v6782 >> (zext<64>(extract<7:0>(v6773)) & 0x3f))
   t58 = (v6789 ^ v6767)
   t59 = (v6796 * v6756)
   t60 = (v6803 ^ v6736)
   t61 = (v6814 ^ v6807)
   t62 = (v6816 | v6749)
   t63 = concat(extract<63:8>(v6749), ((v6856 == 1) ? 0x1 : 0x0))
   t64 = (v6866 ^ v6864)
   t65 = (v6868 * v6864)
   t66 = (v6879 >> 0x3c)
   t67 = (v6888 >> 0x20)
   t68 = (v6890 >> (zext<64>(extract<7:0>(v6881)) & 0x3f))
   t69 = concat(extract<63:8>(v6749), 0x0)
   t70 = (v6897 ^ v6875)
   t71 = (v6922 * v6864)
   t72 = (v6929 ^ v6736)
   t73 = concat(0x0, ((v6948 == 1) ? 0x1 : 0x0))
   t74 = (v6984 ^ v6982)
   t75 = (v6986 * v6982)
   t76 = (v6997 >> 0x3c)
   t77 = (v7006 >> 0x20)
   t78 = (v7008 >> (zext<64>(extract<7:0>(v6999)) & 0x3f))
   t79 = (v7015 ^ v6993)
   t80 = (v7022 * v6982)
   t81 = (v7029 ^ v6736)
   t82 = (v7033 - v7040)
   t83 = (v7082 + v7074)
   t84 = -(v7289)
   t85 = (v7204 - v7289)
   t86 = (v7390 - v7392)
   t87 = (v7410 - v7392)
   t88 = (v7417 - v7404)
   t89 = (v7435 + v7427)
   t90 = (v7404 + v7425)
   t91 = (v7394 - v7404)
   t92 = zext<?>(v7506)
   t93 = zext<?>(v7514)
   t94 = zext<?>(v7538)
   t95 = (v7553 >> 0x15)
   t96 = zext<?>(v7578)
   t97 = zext<?>(v7581)
   t98 = concat(0x0, (((~(v7598) & ~(v7602)) == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v7623)
  t101 = zext<?>(v7632)
  t102 = zext<?>(v7637)
  t103 = zext<?>(v7646)
  t104 = zext<?>(v7655)
  t105 = (v7647 << 0x15)
  t106 = zext<?>(v7674)
  t107 = zext<?>(v7682)
  t108 = (v7715 >> 0x2a)
  t109 = zext<?>(v7735)
  t110 = zext<?>(v7738)
  t111 = concat(0x0, (((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v7770)
  t113 = concat(0x0, ((v7791 == 1) ? 0x1 : 0x0))
  t114 = zext<?>(v7795)
  t115 = zext<?>(v7798)
  t116 = zext<?>(v7806)
  t117 = concat(0x0, (((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v7872)
  t119 = zext<?>(v7881)
  t120 = concat(0x0, ((v7902 == 1) ? 0x1 : 0x0))
  t121 = (v7906 & v7667)
  t122 = zext<?>(v7915)
  t123 = zext<?>(v7918)
  t124 = zext<?>(v7926)
  t125 = zext<?>(v7934)
  t126 = zext<?>(v7945)
  t127 = zext<?>(v7953)
  t128 = zext<?>(v7962)
  t129 = zext<?>(v7971)
  t130 = (v7963 << 0x2a)
  t131 = (v7908 | v7979)
  t132 = (v7504 >> 0x3f)
  t133 = zext<?>(v8009)
  t134 = concat(extract<63:8>(v8010), extract<7:0>(v7993))
  t135 = concat(extract<63:8>(v8019), (extract<7:0>(v8019) ^ extract<7:0>(v7993)))
  t136 = concat(0x0, (((v7791 == 1) ? 0x1 : 0x0) & v7767))
  t137 = concat(0x0, ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767)))
  t138 = zext<?>(v8076)
  t139 = concat(0xb84243b8ad8899, ((v8090 == 1) ? 0x1 : 0x0))
  t140 = concat(0xb84243b8ad8899, (((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))))
  t141 = concat(0xb84243b8ad8899, ((((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))) | (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0)))
  t142 = concat(0xb84243b8ad8899, (((((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))) | (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8019) ^ extract<7:0>(v7993))))
  t143 = concat(extract<63:8>(v8151), (((~(v8117) & ~(v8121)) == 1) ? 0x1 : 0x0))
  t144 = concat(0x0, (((v7902 == 1) ? 0x1 : 0x0) & v7869))
  t145 = concat(0x0, ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869)))
  t146 = zext<?>(v8180)
  t147 = zext<?>(v8189)
  t148 = concat(extract<63:8>(v8077), ((v8203 == 1) ? 0x1 : 0x0))
  t149 = concat(extract<63:8>(v8077), (((v8203 == 1) ? 0x1 : 0x0) & ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869))))
  t150 = concat(extract<63:8>(v8077), ((((v8203 == 1) ? 0x1 : 0x0) & ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869))) | (((~(v8117) & ~(v8121)) == 1) ? 0x1 : 0x0)))
  t151 = concat(extract<63:8>(v8077), (((((v8203 == 1) ? 0x1 : 0x0) & ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869))) | (((~(v8117) & ~(v8121)) == 1) ? 0x1 : 0x0)) ^ (((((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))) | (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8019) ^ extract<7:0>(v7993)))))
  t152 = zext<?>(v8229)
  t153 = (v8230 << 0x3f)
  t154 = ((extract<0:0>((v7986 >> 0x3f)) == 0) ? v7986 : (v7986 & (v7986 - 0x8000000000000000)))
  t155 = (v8240 | v8232)
  t156 = (v8316 - v8242)
  t157 = -(v8242)
  t158 = (v8328 + v8242)
  t159 = (v8332 - v8328)
  t160 = (v8318 - v8328)
  t161 = -(v8716)
  t162 = (v8706 - v8716)
  t163 = (v9374 + v2057)
  t164 = (v9398 - v9381)
  t165 = (v9423 + v9413)
  t166 = (v9443 - v9381)
  t167 = (v9461 + v9453)
  t168 = (v10707 ^ v10705)
  t169 = (v10709 * v10705)
  t170 = (v10720 >> 0x3c)
  t171 = (v10729 >> 0x20)
  t172 = (v10731 >> (zext<64>(extract<7:0>(v10722)) & 0x3f))
  t173 = (v10738 ^ v10716)
  t174 = (v10753 * v10705)
  t175 = (v10766 ^ v10764)
  t176 = (v10768 * v10764)
  t177 = (v10779 >> 0x3c)
  t178 = (v10788 >> 0x20)
  t179 = (v10790 >> (zext<64>(extract<7:0>(v10781)) & 0x3f))
  t180 = (v10797 ^ v10775)
  t181 = (v10804 * v10764)
  t182 = (v10811 ^ v10760)
  t183 = (v10822 ^ v10815)
  t184 = (v10833 ^ v10831)
  t185 = (v10835 * v10831)
  t186 = (v10846 >> 0x3c)
  t187 = (v10855 >> 0x20)
  t188 = (v10857 >> (zext<64>(extract<7:0>(v10848)) & 0x3f))
  t189 = (v10864 ^ v10842)
  t190 = (v10871 * v10831)
  t191 = (v10878 ^ v10760)
  t192 = (v10891 ^ v10889)
  t193 = (v10904 * v10889)
  t194 = (v10915 >> 0x3c)
  t195 = (v10924 >> 0x20)
  t196 = (v10926 >> (zext<64>(extract<7:0>(v10917)) & 0x3f))
  t197 = (v10940 ^ v10882)
  t198 = (v10942 | v10824)
  t199 = (v10933 ^ v10911)
  t200 = (v10956 * v10889)
  t201 = (v10963 ^ v10760)
  t202 = (v10974 ^ v10967)
  t203 = (v10976 | v10949)
  t204 = concat(0x0, ((v11042 == 1) ? 0x1 : 0x0))
  t205 = (v11048 ^ v11046)
  t206 = (v11050 * v11046)
  t207 = (v11061 >> 0x3c)
  t208 = (v11070 >> 0x20)
  t209 = (v11072 >> (zext<64>(extract<7:0>(v11063)) & 0x3f))
  t210 = (v11079 ^ v11057)
  t211 = (v11086 * v11046)
  t212 = (v11093 ^ v10760)
  t213 = (v11146 + v11138)
  t214 = (v11216 ^ v11212)
  t215 = (v11218 * v11212)
  t216 = (v11229 >> 0x3c)
  t217 = (v11238 >> 0x20)
  t218 = (v11240 >> (zext<64>(extract<7:0>(v11231)) & 0x3f))
  t219 = (v11247 ^ v11225)
  t220 = (v11263 ^ v11261)
  t221 = (v11265 * v11261)
  t222 = (v11276 >> 0x3c)
  t223 = (v11285 >> 0x20)
  t224 = (v11287 >> (zext<64>(extract<7:0>(v11278)) & 0x3f))
  t225 = (v11254 * v11212)
  t226 = (v11294 ^ v11272)
  t227 = (v11305 * v11261)
  t228 = (v11301 ^ v11312)
  t229 = concat(0x0, ((v11391 == 1) ? 0x1 : 0x0))
  t230 = (v11404 ^ v11402)
  t231 = (v11406 * v11402)
  t232 = (v11417 >> 0x3c)
  t233 = (v11426 >> 0x20)
  t234 = (v11428 >> (zext<64>(extract<7:0>(v11419)) & 0x3f))
  t235 = (v11435 ^ v11413)
  t236 = (v11442 * v11402)
  t237 = zext<?>(v11453)
  t238 = (v11449 ^ v11312)
  t239 = concat(0x0, ((v11485 == 1) ? 0x1 : 0x0))
  t240 = (v11498 ^ v11496)
  t241 = (v11500 * v11496)
  t242 = (v11511 >> 0x3c)
  t243 = (v11520 >> 0x20)
  t244 = (v11522 >> (zext<64>(extract<7:0>(v11513)) & 0x3f))
  t245 = (v11529 ^ v11507)
  t246 = (v11553 * v11496)
  t247 = (v11560 ^ v11312)
  t248 = concat(0x0, ((v11586 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v11590)
  t250 = (v11214 ^ v11600)
  t251 = (v11602 * v11600)
  t252 = (v11613 >> 0x3c)
  t253 = (v11622 >> 0x20)
  t254 = (v11624 >> (zext<64>(extract<7:0>(v11615)) & 0x3f))
  t255 = zext<?>(v11638)
  t256 = zext<?>(v11641)
  t257 = (v11631 ^ v11609)
  t258 = (v11658 * v11600)
  t259 = (v11665 ^ v11312)
  t260 = (v11710 + v11702)
  t261 = (v11823 + v10060)
  t262 = (v11940 - v11942)
  t263 = concat(extract<63:8>(v11851), 0x1)
  t264 = (v12017 + v11942)
  t265 = (v12042 - v12040)
  t266 = (v12303 - v12297)
  t267 = zext<?>(v12492)
  t268 = zext<?>(v12502)
  t269 = zext<?>(v12505)
  t270 = (v12536 + v11669)
  t271 = zext<?>(v12560)
  t272 = zext<?>(v12571)
  t273 = (v12582 + v11097)
  t274 = zext<?>(v12609)
  t275 = zext<?>(v12622)
  t276 = (v12544 >> 0x20)
  t277 = zext<?>(v12638)
  t278 = zext<?>(v12810)
  t279 = (v12590 >> 0x20)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2050)
  t288 = extract<55:48>(v2050)
  t289 = extract<47:40>(v2050)
  t290 = extract<39:32>(v2050)
  t291 = extract<31:24>(v2050)
  t292 = extract<23:16>(v2050)
  t293 = extract<15:8>(v2050)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v2403)
  t344 = extract<55:48>(v2403)
  t345 = extract<47:40>(v2403)
  t346 = extract<39:32>(v2403)
  t347 = extract<31:24>(v2403)
  t348 = extract<23:16>(v2403)
  t349 = extract<15:8>(v2403)
  t350 = extract<63:56>(v2059)
  t351 = extract<55:48>(v2059)
  t352 = extract<47:40>(v2059)
  t353 = extract<39:32>(v2059)
  t354 = extract<31:24>(v2059)
  t355 = extract<23:16>(v2059)
  t356 = extract<15:8>(v2059)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v2805)
  t365 = extract<55:48>(v2805)
  t366 = extract<47:40>(v2805)
  t367 = extract<39:32>(v2805)
  t368 = extract<31:24>(v2805)
  t369 = extract<23:16>(v2805)
  t370 = extract<15:8>(v2805)
  t371 = extract<63:56>(v3209)
  t372 = extract<55:48>(v3209)
  t373 = extract<47:40>(v3209)
  t374 = extract<39:32>(v3209)
  t375 = extract<31:24>(v3209)
  t376 = extract<23:16>(v3209)
  t377 = extract<15:8>(v3209)
  t378 = extract<63:56>(v3222)
  t379 = extract<55:48>(v3222)
  t380 = extract<47:40>(v3222)
  t381 = extract<39:32>(v3222)
  t382 = extract<31:24>(v3222)
  t383 = extract<23:16>(v3222)
  t384 = extract<15:8>(v3222)
  t385 = extract<63:56>(v3250)
  t386 = extract<55:48>(v3250)
  t387 = extract<47:40>(v3250)
  t388 = extract<39:32>(v3250)
  t389 = extract<31:24>(v3250)
  t390 = extract<23:16>(v3250)
  t391 = extract<15:8>(v3250)
  t392 = extract<63:56>(v3263)
  t393 = extract<55:48>(v3263)
  t394 = extract<47:40>(v3263)
  t395 = extract<39:32>(v3263)
  t396 = extract<31:24>(v3263)
  t397 = extract<23:16>(v3263)
  t398 = extract<15:8>(v3263)
  t399 = extract<63:56>(v3276)
  t400 = extract<55:48>(v3276)
  t401 = extract<47:40>(v3276)
  t402 = extract<39:32>(v3276)
  t403 = extract<31:24>(v3276)
  t404 = extract<23:16>(v3276)
  t405 = extract<15:8>(v3276)
  t406 = extract<63:56>(v3291)
  t407 = extract<55:48>(v3291)
  t408 = extract<47:40>(v3291)
  t409 = extract<39:32>(v3291)
  t410 = extract<31:24>(v3291)
  t411 = extract<23:16>(v3291)
  t412 = extract<15:8>(v3291)
  t413 = extract<63:56>(v3304)
  t414 = extract<55:48>(v3304)
  t415 = extract<47:40>(v3304)
  t416 = extract<39:32>(v3304)
  t417 = extract<31:24>(v3304)
  t418 = extract<23:16>(v3304)
  t419 = extract<15:8>(v3304)
  t420 = extract<63:56>(v3343)
  t421 = extract<55:48>(v3343)
  t422 = extract<47:40>(v3343)
  t423 = extract<39:32>(v3343)
  t424 = extract<31:24>(v3343)
  t425 = extract<23:16>(v3343)
  t426 = extract<15:8>(v3343)
  t427 = extract<63:56>(v3995)
  t428 = extract<55:48>(v3995)
  t429 = extract<47:40>(v3995)
  t430 = extract<39:32>(v3995)
  t431 = extract<31:24>(v3995)
  t432 = extract<23:16>(v3995)
  t433 = extract<15:8>(v3995)
  t434 = extract<63:56>(v4053)
  t435 = extract<55:48>(v4053)
  t436 = extract<47:40>(v4053)
  t437 = extract<39:32>(v4053)
  t438 = extract<31:24>(v4053)
  t439 = extract<23:16>(v4053)
  t440 = extract<15:8>(v4053)
  t441 = extract<63:56>(v4072)
  t442 = extract<55:48>(v4072)
  t443 = extract<47:40>(v4072)
  t444 = extract<39:32>(v4072)
  t445 = extract<31:24>(v4072)
  t446 = extract<23:16>(v4072)
  t447 = extract<15:8>(v4072)
  t448 = extract<63:56>(v5008)
  t449 = extract<55:48>(v5008)
  t450 = extract<47:40>(v5008)
  t451 = extract<39:32>(v5008)
  t452 = extract<31:24>(v5008)
  t453 = extract<23:16>(v5008)
  t454 = extract<15:8>(v5008)
  t455 = extract<63:56>(v5027)
  t456 = extract<55:48>(v5027)
  t457 = extract<47:40>(v5027)
  t458 = extract<39:32>(v5027)
  t459 = extract<31:24>(v5027)
  t460 = extract<23:16>(v5027)
  t461 = extract<15:8>(v5027)
  t462 = (v6933 - v6940)
  t463 = extract<63:56>(v7371)
  t464 = extract<55:48>(v7371)
  t465 = extract<47:40>(v7371)
  t466 = extract<39:32>(v7371)
  t467 = extract<31:24>(v7371)
  t468 = extract<23:16>(v7371)
  t469 = extract<15:8>(v7371)
  t470 = extract<63:56>(v7481)
  t471 = extract<55:48>(v7481)
  t472 = extract<47:40>(v7481)
  t473 = extract<39:32>(v7481)
  t474 = extract<31:24>(v7481)
  t475 = extract<23:16>(v7481)
  t476 = extract<15:8>(v7481)
  t477 = extract<31:0>(v7504)
  t478 = (v7514 & 0x1fffff)
  t479 = extract<31:0>(v7555)
  t480 = -(v7538)
  t481 = (v7578 + extract<31:0>(v7604))
  t482 = extract<31:0>(v7604)
  t483 = (v7623 - v7581)
  t484 = (v7637 - extract<31:0>(v7621))
  t485 = extract<31:0>(v7621)
  t486 = (v7623 & 0x1fffff)
  t487 = (v7646 & 0x1fffff)
  t488 = extract<63:56>(v7717)
  t489 = extract<55:48>(v7717)
  t490 = extract<47:40>(v7717)
  t491 = extract<39:32>(v7717)
  t492 = extract<31:24>(v7717)
  t493 = extract<23:16>(v7717)
  t494 = extract<15:8>(v7717)
  t495 = extract<31:0>(v7717)
  t496 = -(v7674)
  t497 = (extract<31:0>(v7555) + v7632)
  t498 = (v7770 & 0x1fffff)
  t499 = extract<31:0>(v7793)
  t500 = (v7795 & v7632)
  t501 = (v7798 | extract<31:0>(v7761))
  t502 = (v7682 - v7674)
  t503 = (((~(v7615) & ~(v7619)) == 1) ? 0x1 : 0x0)
  t504 = (v7581 + v7655)
  t505 = -(v7872)
  t506 = (v7881 & 0x1fffff)
  t507 = extract<31:0>(v7904)
  t508 = (v7915 & v7655)
  t509 = (v7918 | extract<31:0>(v7863))
  t510 = (v7735 + v7806)
  t511 = (v7934 & 0x1fffff)
  t512 = (v7934 - v7738)
  t513 = (v7953 - v7926)
  t514 = (0x1fffff & v7962)
  t515 = extract<31:0>(v7993)
  t516 = -(v7945)
  t517 = (v7806 + extract<31:0>(v7717))
  t518 = (v8076 & 0x1fffff)
  t519 = (v7971 - v7945)
  t520 = extract<63:56>(v8138)
  t521 = extract<55:48>(v8138)
  t522 = extract<47:40>(v8138)
  t523 = extract<39:32>(v8138)
  t524 = extract<31:24>(v8138)
  t525 = extract<23:16>(v8138)
  t526 = extract<15:8>(v8138)
  t527 = extract<63:56>(v8151)
  t528 = extract<55:48>(v8151)
  t529 = extract<47:40>(v8151)
  t530 = extract<39:32>(v8151)
  t531 = extract<31:24>(v8151)
  t532 = extract<23:16>(v8151)
  t533 = extract<15:8>(v8151)
  t534 = (v7926 + v7738)
  t535 = -(v8180)
  t536 = (v8189 & 0x1fffff)
  t537 = (((((v8203 == 1) ? 0x1 : 0x0) & ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) | (((v7902 == 1) ? 0x1 : 0x0) & v7869))) | (((~(v8117) & ~(v8121)) == 1) ? 0x1 : 0x0)) ^ (((((v8090 == 1) ? 0x1 : 0x0) & ((((~(v7755) & ~(v7759)) == 1) ? 0x1 : 0x0) | (((v7791 == 1) ? 0x1 : 0x0) & v7767))) | (((~(v8035) & ~(v8039)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8019) ^ extract<7:0>(v7993))))
  t538 = zext<?>(v8228)
  t539 = extract<63:56>(v8384)
  t540 = extract<55:48>(v8384)
  t541 = extract<47:40>(v8384)
  t542 = extract<39:32>(v8384)
  t543 = extract<31:24>(v8384)
  t544 = extract<23:16>(v8384)
  t545 = extract<15:8>(v8384)
  t546 = extract<63:56>(v8480)
  t547 = extract<55:48>(v8480)
  t548 = extract<47:40>(v8480)
  t549 = extract<39:32>(v8480)
  t550 = extract<31:24>(v8480)
  t551 = extract<23:16>(v8480)
  t552 = extract<15:8>(v8480)
  t553 = extract<63:56>(v8778)
  t554 = extract<55:48>(v8778)
  t555 = extract<47:40>(v8778)
  t556 = extract<39:32>(v8778)
  t557 = extract<31:24>(v8778)
  t558 = extract<23:16>(v8778)
  t559 = extract<15:8>(v8778)
  t560 = extract<63:56>(v9219)
  t561 = extract<55:48>(v9219)
  t562 = extract<47:40>(v9219)
  t563 = extract<39:32>(v9219)
  t564 = extract<31:24>(v9219)
  t565 = extract<23:16>(v9219)
  t566 = extract<15:8>(v9219)
  t567 = extract<63:56>(v10060)
  t568 = extract<55:48>(v10060)
  t569 = extract<47:40>(v10060)
  t570 = extract<39:32>(v10060)
  t571 = extract<31:24>(v10060)
  t572 = extract<23:16>(v10060)
  t573 = extract<15:8>(v10060)
  t574 = extract<63:56>(v10073)
  t575 = extract<55:48>(v10073)
  t576 = extract<47:40>(v10073)
  t577 = extract<39:32>(v10073)
  t578 = extract<31:24>(v10073)
  t579 = extract<23:16>(v10073)
  t580 = extract<15:8>(v10073)
  t581 = extract<63:56>(v10088)
  t582 = extract<55:48>(v10088)
  t583 = extract<47:40>(v10088)
  t584 = extract<39:32>(v10088)
  t585 = extract<31:24>(v10088)
  t586 = extract<23:16>(v10088)
  t587 = extract<15:8>(v10088)
  t588 = extract<63:56>(v10101)
  t589 = extract<55:48>(v10101)
  t590 = extract<47:40>(v10101)
  t591 = extract<39:32>(v10101)
  t592 = extract<31:24>(v10101)
  t593 = extract<23:16>(v10101)
  t594 = extract<15:8>(v10101)
  t595 = extract<63:56>(v10114)
  t596 = extract<55:48>(v10114)
  t597 = extract<47:40>(v10114)
  t598 = extract<39:32>(v10114)
  t599 = extract<31:24>(v10114)
  t600 = extract<23:16>(v10114)
  t601 = extract<15:8>(v10114)
  t602 = extract<63:56>(v10127)
  t603 = extract<55:48>(v10127)
  t604 = extract<47:40>(v10127)
  t605 = extract<39:32>(v10127)
  t606 = extract<31:24>(v10127)
  t607 = extract<23:16>(v10127)
  t608 = extract<15:8>(v10127)
  t609 = extract<63:56>(v10140)
  t610 = extract<55:48>(v10140)
  t611 = extract<47:40>(v10140)
  t612 = extract<39:32>(v10140)
  t613 = extract<31:24>(v10140)
  t614 = extract<23:16>(v10140)
  t615 = extract<15:8>(v10140)
  t616 = extract<63:56>(v10086)
  t617 = extract<55:48>(v10086)
  t618 = extract<47:40>(v10086)
  t619 = extract<39:32>(v10086)
  t620 = extract<31:24>(v10086)
  t621 = extract<23:16>(v10086)
  t622 = extract<15:8>(v10086)
  t623 = extract<63:56>(v11097)
  t624 = extract<55:48>(v11097)
  t625 = extract<47:40>(v11097)
  t626 = extract<39:32>(v11097)
  t627 = extract<31:24>(v11097)
  t628 = extract<23:16>(v11097)
  t629 = extract<15:8>(v11097)
  t630 = (v11369 - v11376)
  t631 = extract<31:0>(v11393)
  t632 = (v11463 - v11470)
  t633 = ((v11485 == 1) ? 0x1 : 0x0)
  t634 = extract<31:0>(v11487)
  t635 = (v11564 - v11571)
  t636 = extract<31:0>(v11588)
  t637 = (v11638 & v11590)
  t638 = extract<63:56>(v12021)
  t639 = extract<55:48>(v12021)
  t640 = extract<47:40>(v12021)
  t641 = extract<39:32>(v12021)
  t642 = extract<31:24>(v12021)
  t643 = extract<23:16>(v12021)
  t644 = extract<15:8>(v12021)
  t645 = extract<63:56>(v12056)
  t646 = extract<55:48>(v12056)
  t647 = extract<47:40>(v12056)
  t648 = extract<39:32>(v12056)
  t649 = extract<31:24>(v12056)
  t650 = extract<23:16>(v12056)
  t651 = extract<15:8>(v12056)
  t652 = extract<63:56>(v12146)
  t653 = extract<55:48>(v12146)
  t654 = extract<47:40>(v12146)
  t655 = extract<39:32>(v12146)
  t656 = extract<31:24>(v12146)
  t657 = extract<23:16>(v12146)
  t658 = extract<15:8>(v12146)
  t659 = extract<63:56>(v12331)
  t660 = extract<55:48>(v12331)
  t661 = extract<47:40>(v12331)
  t662 = extract<39:32>(v12331)
  t663 = extract<31:24>(v12331)
  t664 = extract<23:16>(v12331)
  t665 = extract<15:8>(v12331)
  t666 = (v12502 & extract<31:0>(v11393))
  t667 = extract<31:0>(v12544)
  t668 = (v12560 + 0xbc5b9036)
  t669 = (0x1 - extract<31:0>(v12590))
  t670 = extract<31:0>(v12590)
  t671 = (extract<31:0>(v12631) - v12622)
  t672 = (extract<31:0>(v12808) - 0xde92e5a5)
  t673 = extract<31:24>(v12590)
  t674 = extract<23:16>(v12590)
  t675 = extract<15:8>(v12590)
  t676 = extract<31:24>(v12913)
  t677 = extract<23:16>(v12913)
  t678 = extract<15:8>(v12913)
  t679 = extract<7:0>(v12913)
  t680 = extract<31:0>(v12913)
  t681 = extract<63:56>(v13203)
  t682 = extract<55:48>(v13203)
  t683 = extract<47:40>(v13203)
  t684 = extract<39:32>(v13203)
  t685 = extract<31:24>(v13203)
  t686 = extract<23:16>(v13203)
  t687 = extract<15:8>(v13203)
  t688 = extract<63:56>(v13179)
  t689 = extract<55:48>(v13179)
  t690 = extract<47:40>(v13179)
  t691 = extract<39:32>(v13179)
  t692 = extract<31:24>(v13179)
  t693 = extract<23:16>(v13179)
  t694 = extract<15:8>(v13179)
  t695 = extract<63:56>(v13187)
  t696 = extract<55:48>(v13187)
  t697 = extract<47:40>(v13187)
  t698 = extract<39:32>(v13187)
  t699 = extract<31:24>(v13187)
  t700 = extract<23:16>(v13187)
  t701 = extract<15:8>(v13187)
  t702 = extract<63:56>(v13219)
  t703 = extract<55:48>(v13219)
  t704 = extract<47:40>(v13219)
  t705 = extract<39:32>(v13219)
  t706 = extract<31:24>(v13219)
  t707 = extract<23:16>(v13219)
  t708 = extract<15:8>(v13219)
  t709 = extract<63:56>(v13217)
  t710 = extract<55:48>(v13217)
  t711 = extract<47:40>(v13217)
  t712 = extract<39:32>(v13217)
  t713 = extract<31:24>(v13217)
  t714 = extract<23:16>(v13217)
  t715 = extract<15:8>(v13217)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142772345: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412f34fe: mov rbp, rsp
    rbp = v2770;

    // 0x1412f3508: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412f3513: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412f351f: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1412f3527: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1412f3540: mov rdx, r9
    rdx = v2818;

    // 0x1412f3543: xor rdx, rax
    rdx = v2824;

    // 0x1412f354a: mov rcx, rdx
    rcx = v2835;

    // 0x1412f3551: mov r10, rdx
    r10 = v2835;

    // 0x1412f3565: mov rdi, r9
    rdi = v2818;

    // 0x1412f3568: xor rdi, rsi
    rdi = v2864;

    // 0x1412f356f: mov rcx, rdi
    rcx = v2875;

    // 0x1412f3576: mov r8, rdi
    r8 = v2875;

    // 0x1412f35a8: mov rsi, r9
    rsi = v2818;

    // 0x1412f35ab: xor rsi, rdx
    rsi = v2942;

    // 0x1412f35b2: mov rcx, rsi
    rcx = v2953;

    // 0x1412f35b9: mov rdi, rsi
    rdi = v2953;

    // 0x1412f35e8: mov rdi, r9
    rdi = v2818;

    // 0x1412f35eb: xor rdi, rsi
    rdi = v3020;

    // 0x1412f35f2: mov rcx, rdi
    rcx = v3031;

    // 0x1412f35f9: mov r8, rdi
    r8 = v3031;

    // 0x1412f3600: shr r8, cl
    r8 = v3046;

    // 0x1412f3603: mov rcx, rbx
    rcx = v2822;

    // 0x1412f3606: sub rcx, r9
    rcx = v3060;

    // 0x1412f362c: or rdx, rax
    rdx = v2935;

    // 0x1412f3636: imul rcx, r14
    rcx = v3062;

    // 0x1412f3644: mov rbx, r11
    rbx = v2820;

    // 0x1412f3666: mov rax, rdx
    rax = v3164;

    // 0x1412f3669: mov rdi, rdx
    rdi = v3164;

    // 0x1412f3673: sub rax, r9
    rax = v3166;

    // 0x1412f3679: add rcx, r9
    rcx = v3125;

    // 0x1412f3680: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x1412f368c: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1412f369b: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412f36a7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1412f36af: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1412f36be: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1412f36cd: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1412f36dc: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x1412f36e4: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1412f36f0: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1412f371e: mov rdx, r8
    rdx = v3339;

    // 0x1412f3721: sub rdx, r13
    rdx = t1;

    // 0x1412f3735: add rdx, rcx
    rdx = t2;

    // 0x1412f3738: imul rdx, r14
    rdx = v3372;

    // 0x1412f373f: sub rcx, r13
    rcx = t3;

    // 0x1412f3742: sub rcx, rdx
    rcx = t4;

    // 0x1412f3745: add rax, r13
    rax = t5;

    // 0x1412f3748: add rax, rdx
    rax = t6;

    // 0x1412f374f: add rax, rcx
    rax = v3416;

    // 0x1412f376d: mov rax, r8
    rax = v3339;

    // 0x1412f3784: imul rsi, r14
    rsi = v3478;

    // 0x1412f3795: mov rcx, r13
    rcx = v3289;

    // 0x1412f3798: sub rcx, r11
    rcx = t7;

    // 0x1412f379b: add rdi, rcx
    rdi = t8;

    // 0x1412f379e: sub rdi, rdx
    rdi = t9;

    // 0x1412f37a1: sub rdi, rsi
    rdi = t10;

    // 0x1412f37ae: add r10, rdi
    r10 = t11;

    // 0x1412f37c9: mov rdi, r8
    rdi = v3558;

    // 0x1412f37df: sub r9, r10
    r9 = v3580;

    // 0x1412f37e2: add rdx, r10
    rdx = v3596;

    // 0x1412f37e9: mov r10, rdi
    r10 = v3560;

    // 0x1412f37f0: add rdx, r9
    rdx = v3612;

    // 0x1412f37fd: mov rdx, qword ptr [rsi + rdx]
    rdx = v3317;

    // 0x1412f3812: add rsi, rcx
    rsi = t12;

    // 0x1412f3832: imul rax, r14
    rax = v3696;

    // 0x1412f3836: sub rsi, rcx
    rsi = t13;

    // 0x1412f3839: sub rsi, rax
    rsi = t14;

    // 0x1412f3846: add rdi, rsi
    rdi = t15;

    // 0x1412f3867: sub rdx, rdi
    rdx = v3742;

    // 0x1412f386a: add rcx, rdi
    rcx = v3769;

    // 0x1412f3871: add rcx, rdx
    rcx = v3800;

    // 0x1412f387e: mov r10, qword ptr [rax + rcx]
    r10 = v3317;

    // 0x1412f38a0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3235;

    // 0x1412f38b5: imul rcx, r14
    rcx = v3860;

    // 0x1412f38d4: add r12, rax
    r12 = v3917;

    // 0x1412f390c: sub r13, rdi
    r13 = t16;

    // 0x1412f3913: add rax, r13
    rax = t17;

    // 0x1412f3920: add rcx, rax
    rcx = t18;

    // 0x1412f3930: mov rax, qword ptr [rbp - 0x28]
    rax = v3343;

    // 0x1412f3934: sub rax, r13
    rax = t19;

    // 0x1412f3941: add rsi, rax
    rsi = t20;

    // 0x1412f3948: imul rcx, r14
    rcx = v4024;

    // 0x1412f3958: mov r9, qword ptr [rbp - 0x70]
    r9 = v3647;

    // 0x1412f396f: mov rdx, r9
    rdx = v4089;

    // 0x1412f397c: mov rcx, r10
    rcx = v3822;

    // 0x1412f39b1: or r11, rdx
    r11 = v4231;

    // 0x1412f3a04: or r11, rdx
    r11 = v4377;

    // 0x1412f3a11: mov rdx, r11
    rdx = v4393;

    // 0x1412f3a14: xor rdx, rax
    rdx = v4400;

    // 0x1412f3a1b: mov rcx, rdx
    rcx = v4411;

    // 0x1412f3a22: mov rsi, rdx
    rsi = v4411;

    // 0x1412f3a36: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3956;

    // 0x1412f3a48: mov r8, rsi
    r8 = v4462;

    // 0x1412f3a55: mov rdx, r11
    rdx = v4393;

    // 0x1412f3a58: xor rdx, rax
    rdx = v4468;

    // 0x1412f3a5f: mov rcx, rdx
    rcx = v4479;

    // 0x1412f3a66: mov rsi, rdx
    rsi = v4479;

    // 0x1412f3a91: mov rsi, r11
    rsi = v4393;

    // 0x1412f3a98: xor rsi, rax
    rsi = v4535;

    // 0x1412f3a9f: mov rcx, rsi
    rcx = v4557;

    // 0x1412f3aa6: mov rdi, rsi
    rdi = v4557;

    // 0x1412f3acd: or rcx, rdx
    rcx = v4528;

    // 0x1412f3add: mov rsi, r11
    rsi = v4393;

    // 0x1412f3ae0: xor rsi, rdx
    rsi = v4640;

    // 0x1412f3ae7: mov rcx, rsi
    rcx = v4651;

    // 0x1412f3aee: mov rdi, rsi
    rdi = v4651;

    // 0x1412f3af5: shr rdi, cl
    rdi = v4666;

    // 0x1412f3b19: mov r15, qword ptr [rbp - 8]
    r15 = v3995;

    // 0x1412f3b1d: add r13, r15
    r13 = t21;

    // 0x1412f3b20: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4072;

    // 0x1412f3b27: sub r13, rsi
    r13 = t22;

    // 0x1412f3b34: add rax, r13
    rax = t23;

    // 0x1412f3b37: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4053;

    // 0x1412f3b3b: imul rcx, r12
    rcx = v4754;

    // 0x1412f3b3f: add rax, rcx
    rax = t24;

    // 0x1412f3b46: mov rdx, r14
    rdx = v4768;

    // 0x1412f3b53: mov rcx, rdx
    rcx = v4774;

    // 0x1412f3b56: mov r9, rdx
    r9 = v4774;

    // 0x1412f3b59: sub rcx, rsi
    rcx = t25;

    // 0x1412f3b5c: lea rdx, [rsi + r8]
    rdx = t26;

    // 0x1412f3b60: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3162;

    // 0x1412f3b6b: add rdx, rax
    rdx = v4794;

    // 0x1412f3b6e: sub rcx, rax
    rcx = v4786;

    // 0x1412f3b71: mov r11, qword ptr [rbp - 0x60]
    r11 = v3131;

    // 0x1412f3b87: mov r10, rdi
    r10 = v4796;

    // 0x1412f3b8c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3560;

    // 0x1412f3ba6: add rcx, r15
    rcx = t27;

    // 0x1412f3bb3: add rax, rcx
    rax = t28;

    // 0x1412f3bc3: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3343;

    // 0x1412f3bc7: sub rsi, rcx
    rsi = t29;

    // 0x1412f3bd4: add rdx, rsi
    rdx = t30;

    // 0x1412f3bd7: add rcx, r15
    rcx = t31;

    // 0x1412f3bda: imul rax, qword ptr [rbp - 0x68]
    rax = v4905;

    // 0x1412f3bdf: sub rcx, rax
    rcx = t32;

    // 0x1412f3bec: add rsi, rcx
    rsi = t33;

    // 0x1412f3bef: imul rdx, r12
    rdx = v4934;

    // 0x1412f3bf3: add rsi, rdx
    rsi = t34;

    // 0x1412f3bf6: mov rcx, r9
    rcx = v4784;

    // 0x1412f3bf9: sub rcx, rax
    rcx = t35;

    // 0x1412f3bfc: add rax, r8
    rax = t36;

    // 0x1412f3c03: mov r15, r10
    r15 = v4858;

    // 0x1412f3c06: add rax, rsi
    rax = v4994;

    // 0x1412f3c0d: sub rcx, rsi
    rcx = v4986;

    // 0x1412f3c21: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3248;

    // 0x1412f3c28: mov rcx, rsi
    rcx = v5055;

    // 0x1412f3c3e: imul rdx, r12
    rdx = v5077;

    // 0x1412f3c48: mov r13, rdi
    r13 = v4868;

    // 0x1412f3c4e: mov rbx, rdx
    rbx = v5085;

    // 0x1412f3c54: imul r9, rax
    r9 = v5100;

    // 0x1412f3c89: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3235;

    // 0x1412f3c8d: mov rcx, rdi
    rcx = v5163;

    // 0x1412f3cad: mov rax, r8
    rax = v4772;

    // 0x1412f3cb3: imul r10, r12
    r10 = v5146;

    // 0x1412f3cba: imul rdx, r12
    rdx = v5185;

    // 0x1412f3cdf: sub rdi, rdx
    rdi = v5263;

    // 0x1412f3d44: add rax, rdx
    rax = v5379;

    // 0x1412f3d58: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3317;

    // 0x1412f3d5f: mov rsi, r9
    rsi = v5412;

    // 0x1412f3d62: xor rsi, rdx
    rsi = v5410;

    // 0x1412f3d69: mov rcx, rsi
    rcx = v5423;

    // 0x1412f3d70: mov rax, rsi
    rax = v5423;

    // 0x1412f3d84: mov r8, r9
    r8 = v5412;

    // 0x1412f3d87: mov r15, r9
    r15 = v5412;

    // 0x1412f3d8a: xor r8, rdi
    r8 = v5452;

    // 0x1412f3d91: mov rcx, r8
    rcx = v5465;

    // 0x1412f3d98: mov r9, r8
    r9 = v5465;

    // 0x1412f3dba: mov rdi, r15
    rdi = v5456;

    // 0x1412f3dbd: xor rdi, rsi
    rdi = v5516;

    // 0x1412f3dc4: mov rcx, rdi
    rcx = v5527;

    // 0x1412f3dcb: mov rdx, rdi
    rdx = v5527;

    // 0x1412f3de9: mov rdi, r15
    rdi = v5456;

    // 0x1412f3dec: mov r13, r15
    r13 = v5456;

    // 0x1412f3def: xor rdi, rsi
    rdi = v5574;

    // 0x1412f3df6: mov rcx, rdi
    rcx = v5587;

    // 0x1412f3dfd: mov r8, rdi
    r8 = v5587;

    // 0x1412f3e32: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3162;

    // 0x1412f3e3d: sub r14, r10
    r14 = v5654;

    // 0x1412f3e40: add r10, rsi
    r10 = v5652;

    // 0x1412f3e4a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3560;

    // 0x1412f3e4e: mov r8, qword ptr [rbp - 8]
    r8 = v5027;

    // 0x1412f3e7d: mov r15, rdx
    r15 = v5662;

    // 0x1412f3ec0: mov r9, r13
    r9 = v5578;

    // 0x1412f3ec3: xor r9, rdi
    r9 = v5837;

    // 0x1412f3eca: mov rcx, r9
    rcx = v5848;

    // 0x1412f3ed1: mov r10, r9
    r10 = v5848;

    // 0x1412f3efc: mov r8, rax
    r8 = v5909;

    // 0x1412f3f0d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2818;

    // 0x1412f3f14: xor rsi, rax
    rsi = v5929;

    // 0x1412f3f1b: mov rcx, rsi
    rcx = v5940;

    // 0x1412f3f22: mov rdi, rsi
    rdi = v5940;

    // 0x1412f3f42: mov rax, rdi
    rax = v5980;

    // 0x1412f3f45: sub rax, rdx
    rax = v6002;

    // 0x1412f3f55: imul rcx, qword ptr [rbp - 0x68]
    rcx = v6014;

    // 0x1412f3f5a: mov rsi, rcx
    rsi = v6022;

    // 0x1412f3f67: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3822;

    // 0x1412f3f6e: mov r9, r8
    r9 = v6030;

    // 0x1412f3f71: xor r9, rax
    r9 = v6028;

    // 0x1412f3f78: mov rcx, r9
    rcx = v6041;

    // 0x1412f3f7f: mov rdi, r9
    rdi = v6041;

    // 0x1412f3f89: add rsi, rdx
    rsi = v6026;

    // 0x1412f3f9d: mov r9, r8
    r9 = v6030;

    // 0x1412f3fa0: xor r9, rax
    r9 = v6089;

    // 0x1412f3fa7: mov rcx, r9
    rcx = v6100;

    // 0x1412f3fae: mov rdx, r9
    rdx = v6100;

    // 0x1412f3fbf: mov r14, qword ptr [rbp - 0x60]
    r14 = v3131;

    // 0x1412f3ffd: mov r10, r8
    r10 = v6030;

    // 0x1412f4000: xor r10, rdi
    r10 = v6202;

    // 0x1412f4007: mov rcx, r10
    rcx = v6213;

    // 0x1412f400e: mov rbx, r10
    rbx = v6213;

    // 0x1412f4022: mov r13, r15
    r13 = v5761;

    // 0x1412f4045: mov rbx, r8
    rbx = v6030;

    // 0x1412f4048: xor rbx, r10
    rbx = v6288;

    // 0x1412f404f: mov rcx, rbx
    rcx = v6299;

    // 0x1412f4056: mov r15, rbx
    r15 = v6299;

    // 0x1412f4083: mov r10, rcx
    r10 = v6367;

    // 0x1412f4094: mov rdi, r8
    rdi = v6030;

    // 0x1412f4097: xor rdi, rax
    rdi = v6387;

    // 0x1412f409e: mov rcx, rdi
    rcx = v6398;

    // 0x1412f40a5: mov r8, rdi
    r8 = v6398;

    // 0x1412f40c0: mov rax, r8
    rax = v6438;

    // 0x1412f40ca: sub rax, r9
    rax = v6469;

    // 0x1412f40e4: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4393;

    // 0x1412f40e8: xor rdi, rax
    rdi = v6495;

    // 0x1412f40ef: mov rcx, rdi
    rcx = v6506;

    // 0x1412f40f6: mov rdx, rdi
    rdx = v6506;

    // 0x1412f40fd: shr rdx, cl
    rdx = v6521;

    // 0x1412f4117: add rax, rsi
    rax = v6070;

    // 0x1412f4135: add rax, r15
    rax = v6570;

    // 0x1412f4142: mov r12, qword ptr [rbp - 0x48]
    r12 = v3291;

    // 0x1412f4146: mov r13, r12
    r13 = v6628;

    // 0x1412f4149: xor r13, rbx
    r13 = t37;

    // 0x1412f414c: imul r13, rbx
    r13 = t38;

    // 0x1412f4150: mov rcx, r13
    rcx = v6639;

    // 0x1412f4153: shr rcx, 0x3c
    rcx = t39;

    // 0x1412f4157: mov r10, r13
    r10 = v6639;

    // 0x1412f415a: shr r10, 0x20
    r10 = t40;

    // 0x1412f415e: shr r10, cl
    r10 = t41;

    // 0x1412f416e: xor r10, r13
    r10 = t42;

    // 0x1412f4171: imul r10, rbx
    r10 = t43;

    // 0x1412f417f: mov r13, r12
    r13 = v6628;

    // 0x1412f4182: xor r13, rbx
    r13 = t44;

    // 0x1412f4185: imul r13, rbx
    r13 = t45;

    // 0x1412f4189: mov rcx, r13
    rcx = v6700;

    // 0x1412f418c: shr rcx, 0x3c
    rcx = t46;

    // 0x1412f4190: mov rdx, r13
    rdx = v6700;

    // 0x1412f4193: shr rdx, 0x20
    rdx = t47;

    // 0x1412f4197: shr rdx, cl
    rdx = t48;

    // 0x1412f419a: xor rdx, r13
    rdx = t49;

    // 0x1412f419d: imul rdx, rbx
    rdx = t50;

    // 0x1412f41a1: xor r10, rdx
    r10 = t51;

    // 0x1412f41ae: xor rbx, r10
    rbx = t52;

    // 0x1412f41bb: mov rax, r12
    rax = v6628;

    // 0x1412f41be: xor rax, r10
    rax = t53;

    // 0x1412f41c1: imul rax, r10
    rax = t54;

    // 0x1412f41c5: mov rcx, rax
    rcx = v6767;

    // 0x1412f41c8: shr rcx, 0x3c
    rcx = t55;

    // 0x1412f41cc: mov r13, rax
    r13 = v6767;

    // 0x1412f41cf: shr r13, 0x20
    r13 = t56;

    // 0x1412f41d3: shr r13, cl
    r13 = t57;

    // 0x1412f41d6: xor r13, rax
    r13 = t58;

    // 0x1412f41d9: imul r13, r10
    r13 = t59;

    // 0x1412f41dd: xor r13, rdx
    r13 = t60;

    // 0x1412f41ea: xor rax, r13
    rax = t61;

    // 0x1412f41ed: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3560;

    // 0x1412f4201: or rax, rbx
    rax = t62;

    // 0x1412f4204: mov rax, qword ptr [rbp - 0x80]
    rax = v5716;

    // 0x1412f4210: sete bl
    rbx = t63;

    // 0x1412f421d: mov r11, r12
    r11 = v6628;

    // 0x1412f4220: xor r11, r10
    r11 = t64;

    // 0x1412f4223: imul r11, r10
    r11 = t65;

    // 0x1412f4227: mov rcx, r11
    rcx = v6875;

    // 0x1412f422a: shr rcx, 0x3c
    rcx = t66;

    // 0x1412f422e: mov r13, r11
    r13 = v6875;

    // 0x1412f4231: shr r13, 0x20
    r13 = t67;

    // 0x1412f4235: shr r13, cl
    r13 = t68;

    // 0x1412f4238: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5008;

    // 0x1412f423c: mov r14, qword ptr [rbp - 8]
    r14 = v5699;

    // 0x1412f4244: and bl, sil
    rbx = t69;

    // 0x1412f4247: xor r13, r11
    r13 = t70;

    // 0x1412f424a: imul r13, r10
    r13 = t71;

    // 0x1412f424e: xor r13, rdx
    r13 = t72;

    // 0x1412f425e: mov rax, qword ptr [rbp - 0x90]
    rax = v5112;

    // 0x1412f4265: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5193;

    // 0x1412f427c: sete cl
    rcx = t73;

    // 0x1412f4284: mov rbx, rcx
    rbx = v6973;

    // 0x1412f4291: mov r11, r12
    r11 = v6628;

    // 0x1412f4294: xor r11, rax
    r11 = t74;

    // 0x1412f4297: imul r11, rax
    r11 = t75;

    // 0x1412f429b: mov rcx, r11
    rcx = v6993;

    // 0x1412f429e: shr rcx, 0x3c
    rcx = t76;

    // 0x1412f42a2: mov r10, r11
    r10 = v6993;

    // 0x1412f42a5: shr r10, 0x20
    r10 = t77;

    // 0x1412f42a9: shr r10, cl
    r10 = t78;

    // 0x1412f42ac: xor r10, r11
    r10 = t79;

    // 0x1412f42af: imul r10, rax
    r10 = t80;

    // 0x1412f42b3: xor r10, rdx
    r10 = t81;

    // 0x1412f42b6: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6070;

    // 0x1412f42ba: sub r10, rcx
    r10 = t82;

    // 0x1412f42bd: sub r10, r9
    r10 = v7042;

    // 0x1412f42c0: sub r10, r8
    r10 = v7050;

    // 0x1412f42c3: sub r10, r15
    r10 = v7058;

    // 0x1412f42c6: sub r10, rdi
    r10 = v7066;

    // 0x1412f42d3: add rax, r10
    rax = t83;

    // 0x1412f42dd: add rcx, qword ptr [rbp - 0x30]
    rcx = v7092;

    // 0x1412f42e1: add rcx, r15
    rcx = v7100;

    // 0x1412f42e4: add rcx, rdi
    rcx = v7108;

    // 0x1412f42e7: mov rdx, rcx
    rdx = v7116;

    // 0x1412f42f7: mov rsi, rcx
    rsi = v7128;

    // 0x1412f4302: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3131;

    // 0x1412f430e: mov r8, qword ptr [rbp - 0x70]
    r8 = v3647;

    // 0x1412f4312: mov rdx, r8
    rdx = v7172;

    // 0x1412f4318: add rsi, rax
    rsi = v7136;

    // 0x1412f431f: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2805;

    // 0x1412f4326: sub rsi, rdx
    rsi = v7202;

    // 0x1412f4329: mov rax, qword ptr [rbp - 0x68]
    rax = v3118;

    // 0x1412f432d: or rax, qword ptr [rbp - 0x28]
    rax = v7212;

    // 0x1412f4335: or rax, qword ptr [rbp - 0x58]
    rax = v7214;

    // 0x1412f4339: or rax, qword ptr [rbp - 0x50]
    rax = v7232;

    // 0x1412f433d: mov r9, rax
    r9 = v7239;

    // 0x1412f4348: mov rax, r14
    rax = v6954;

    // 0x1412f434e: mov rcx, r9
    rcx = v7246;

    // 0x1412f4351: mov r10, r9
    r10 = v7246;

    // 0x1412f4358: imul rcx, rsi
    rcx = v7204;

    // 0x1412f435c: sub rax, rdx
    rax = v7267;

    // 0x1412f435f: add rdx, rcx
    rdx = v7289;

    // 0x1412f4362: sub rax, rcx
    rax = t84;

    // 0x1412f4365: sub rsi, rcx
    rsi = t85;

    // 0x1412f4368: mov r9, qword ptr [rbp - 0x40]
    r9 = v6596;

    // 0x1412f4370: add rdx, rax
    rdx = v7301;

    // 0x1412f4373: mov rcx, rsi
    rcx = v7317;

    // 0x1412f4376: sub rcx, rax
    rcx = v7339;

    // 0x1412f4379: or rbx, qword ptr [rbp - 0x20]
    rbx = v6834;

    // 0x1412f4385: add rcx, rdx
    rcx = v7331;

    // 0x1412f438f: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3209;

    // 0x1412f4396: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3276;

    // 0x1412f439d: sub rsi, rdx
    rsi = t86;

    // 0x1412f43a0: mov rax, r10
    rax = v7276;

    // 0x1412f43a3: imul rax, rsi
    rax = v7394;

    // 0x1412f43b4: sub rcx, rdx
    rcx = t87;

    // 0x1412f43b7: mov rdi, rdx
    rdi = v7392;

    // 0x1412f43ba: sub rcx, rax
    rcx = t88;

    // 0x1412f43c7: add rdx, rcx
    rdx = t89;

    // 0x1412f43ca: lea rcx, [rax + rdi]
    rcx = t90;

    // 0x1412f43ce: sub rsi, rax
    rsi = t91;

    // 0x1412f43d5: add rcx, rdx
    rcx = v7445;

    // 0x1412f43d8: mov rax, rsi
    rax = v7447;

    // 0x1412f43db: sub rax, rdx
    rax = v7467;

    // 0x1412f43e2: add rax, rcx
    rax = v7459;

    // 0x1412f43ec: mov rcx, r8
    rcx = v7172;

    // 0x1412f43f1: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3222;

    // 0x1412f43f8: or eax, r12d
    rax = t92;

    // 0x1412f43fb: lea r9d, [r8 + r12]
    r9 = t93;

    // 0x1412f43ff: mov esi, r9d
    rsi = t93;

    // 0x1412f4410: and esi, r11d
    rsi = t94;

    // 0x1412f4416: mov rdx, r12
    rdx = v7504;

    // 0x1412f4419: shr rdx, 0x15
    rdx = t95;

    // 0x1412f4426: lea r10d, [rcx + rdx]
    r10 = t96;

    // 0x1412f442a: or ecx, edx
    rcx = t97;

    // 0x1412f4430: seta dil
    rdi = t98;

    // 0x1412f4439: seta al
    rax = t99;

    // 0x1412f443c: add r10d, edi
    r10 = t100;

    // 0x1412f443f: mov r15d, edi
    r15 = t101;

    // 0x1412f4442: mov edi, r10d
    rdi = t100;

    // 0x1412f4445: sub r10d, ecx
    r10 = t102;

    // 0x1412f4448: sub r10d, eax
    r10 = t103;

    // 0x1412f444b: mov r13d, eax
    r13 = t104;

    // 0x1412f444e: mov esi, r10d
    rsi = t103;

    // 0x1412f4451: shl r10, 0x15
    r10 = t105;

    // 0x1412f4455: or r9, r10
    r9 = v7660;

    // 0x1412f4458: and edi, r11d
    rdi = t106;

    // 0x1412f445b: and esi, r11d
    rsi = t107;

    // 0x1412f445e: mov r10, r8
    r10 = v7172;

    // 0x1412f4471: mov r8, r12
    r8 = v7504;

    // 0x1412f4474: shr r8, 0x2a
    r8 = t108;

    // 0x1412f447c: lea eax, [r10 + r8]
    rax = t109;

    // 0x1412f4480: or r10d, r8d
    r10 = t110;

    // 0x1412f4488: seta r14b
    r14 = t111;

    // 0x1412f4490: add edx, r15d
    rdx = t112;

    // 0x1412f449c: sete r8b
    r8 = t113;

    // 0x1412f44a0: mov ebx, r8d
    rbx = t114;

    // 0x1412f44a3: and ebx, r15d
    rbx = t115;

    // 0x1412f44a6: or ebx, r14d
    rbx = t116;

    // 0x1412f44ae: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5271;

    // 0x1412f44b9: lea rdx, [rdx + rsi]
    rdx = v7831;

    // 0x1412f44c4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5676;

    // 0x1412f44cb: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5763;

    // 0x1412f44dd: seta r15b
    r15 = t117;

    // 0x1412f44e8: add ecx, r13d
    rcx = t118;

    // 0x1412f44eb: neg ecx
    rcx = t119;

    // 0x1412f44f5: sete dil
    rdi = t120;

    // 0x1412f4503: and rdx, r9
    rdx = t121;

    // 0x1412f4506: mov r9d, edi
    r9 = t122;

    // 0x1412f4509: and r9d, r13d
    r9 = t123;

    // 0x1412f450c: or r9d, r15d
    r9 = t124;

    // 0x1412f450f: add eax, ebx
    rax = t125;

    // 0x1412f4511: mov esi, eax
    rsi = t125;

    // 0x1412f4513: and esi, r11d
    rsi = t126;

    // 0x1412f4516: sub eax, r10d
    rax = t127;

    // 0x1412f4519: sub eax, r9d
    rax = t128;

    // 0x1412f451c: and r11d, eax
    r11 = t129;

    // 0x1412f451f: shl rax, 0x2a
    rax = t130;

    // 0x1412f4523: or rdx, rax
    rdx = t131;

    // 0x1412f4526: shr r12, 0x3f
    r12 = t132;

    // 0x1412f452a: mov rax, qword ptr [rbp - 0x70]
    rax = v3647;

    // 0x1412f4532: mov ecx, r12d
    rcx = t133;

    // 0x1412f4535: xor cl, al
    rcx = t134;

    // 0x1412f4537: or r12b, al
    r12 = v7993;

    // 0x1412f453a: xor r12b, cl
    r12 = t135;

    // 0x1412f454a: mov rax, qword ptr [rbp - 0x128]
    rax = v5391;

    // 0x1412f4551: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5778;

    // 0x1412f4558: mov r13, qword ptr [rbp - 0x98]
    r13 = v7833;

    // 0x1412f4563: and r8b, byte ptr [rbp - 0x80]
    r8 = t136;

    // 0x1412f4567: or r14b, r8b
    r14 = t137;

    // 0x1412f456a: add ebx, dword ptr [rbp - 0x78]
    rbx = t138;

    // 0x1412f4573: sete al
    rax = t139;

    // 0x1412f4576: and al, r14b
    rax = t140;

    // 0x1412f4579: or al, byte ptr [rbp - 0xb8]
    rax = t141;

    // 0x1412f457f: xor al, r12b
    rax = t142;

    // 0x1412f4585: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x1412f458c: mov rcx, qword ptr [rbp - 8]
    rcx = v7183;

    // 0x1412f4594: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7371;

    // 0x1412f45a0: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7481;

    // 0x1412f45ac: seta cl
    rcx = t143;

    // 0x1412f45af: and dil, byte ptr [rbp - 0xdc]
    rdi = t144;

    // 0x1412f45b6: or r15b, dil
    r15 = t145;

    // 0x1412f45b9: add r9d, r10d
    r9 = t146;

    // 0x1412f45bc: neg r9d
    r9 = t147;

    // 0x1412f45c6: sete bl
    rbx = t148;

    // 0x1412f45c9: and bl, r15b
    rbx = t149;

    // 0x1412f45cc: or bl, cl
    rbx = t150;

    // 0x1412f45ce: xor bl, al
    rbx = t151;

    // 0x1412f45d0: movzx eax, bl
    rax = t152;

    // 0x1412f45d3: shl rax, 0x3f
    rax = t153;

    // 0x1412f45d7: btr rdx, 0x3f
    rdx = t154;

    // 0x1412f45dc: or rdx, rax
    rdx = t155;

    // 0x1412f45df: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6954;

    // 0x1412f45e6: mov rax, rdi
    rax = v8249;

    // 0x1412f460a: or rdi, rax
    rdi = v8302;

    // 0x1412f460d: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3250;

    // 0x1412f4614: sub rsi, rdx
    rsi = t156;

    // 0x1412f4617: mov rax, rsi
    rax = v8318;

    // 0x1412f461a: imul rax, qword ptr [rbp - 0x48]
    rax = v8326;

    // 0x1412f461f: sub rdi, rdx
    rdi = t157;

    // 0x1412f4622: lea rcx, [rax + rdx]
    rcx = t158;

    // 0x1412f4626: sub rdi, rax
    rdi = t159;

    // 0x1412f4629: sub rsi, rax
    rsi = t160;

    // 0x1412f462c: mov r13, qword ptr [rbp - 0x40]
    r13 = v6596;

    // 0x1412f4634: add rcx, rdi
    rcx = v8340;

    // 0x1412f4637: sub rsi, rdi
    rsi = v8350;

    // 0x1412f463f: add rsi, rcx
    rsi = v8364;

    // 0x1412f464a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2818;

    // 0x1412f4651: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3263;

    // 0x1412f4658: sub rdx, rdi
    rdx = v8405;

    // 0x1412f4665: mov r8, qword ptr [rbp - 0x58]
    r8 = v5909;

    // 0x1412f4677: add r14, rsi
    r14 = v8423;

    // 0x1412f467a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7214;

    // 0x1412f467e: imul r14, rcx
    r14 = v8425;

    // 0x1412f4682: or rcx, qword ptr [rbp - 0x20]
    rcx = v8433;

    // 0x1412f4686: or rcx, qword ptr [rbp - 0x18]
    rcx = v8439;

    // 0x1412f468a: or rcx, r8
    rcx = v8446;

    // 0x1412f468d: mov r15, qword ptr [rbp - 0x50]
    r15 = v6367;

    // 0x1412f4691: or rcx, r15
    rcx = v8453;

    // 0x1412f4694: or rcx, r13
    rcx = v8462;

    // 0x1412f4697: imul rcx, rdx
    rcx = v8407;

    // 0x1412f469b: add rcx, rdi
    rcx = v8476;

    // 0x1412f469e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3317;

    // 0x1412f46a5: sub rdi, r10
    rdi = v8403;

    // 0x1412f46b6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3118;

    // 0x1412f46ba: or r8, rbx
    r8 = v8504;

    // 0x1412f46c1: add r10, r8
    r10 = v8513;

    // 0x1412f46c4: mov r11, qword ptr [rbp - 0x70]
    r11 = v3647;

    // 0x1412f46c8: sub r11, r10
    r11 = v8525;

    // 0x1412f46d0: add r8, r11
    r8 = v8535;

    // 0x1412f46d3: sub rdi, r8
    rdi = v8490;

    // 0x1412f46e4: mov rax, qword ptr [rbp - 0x60]
    rax = v3131;

    // 0x1412f46eb: sub r8, r10
    r8 = v8563;

    // 0x1412f46ee: sub r8, r11
    r8 = v8570;

    // 0x1412f46f1: sub r8, rdi
    r8 = v8578;

    // 0x1412f4701: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5315;

    // 0x1412f4708: sub r8, r10
    r8 = v8604;

    // 0x1412f470b: sub r8, r11
    r8 = v8606;

    // 0x1412f470e: add r11, r10
    r11 = v8517;

    // 0x1412f4711: sub r8, rdi
    r8 = v8614;

    // 0x1412f4714: add r11, rdi
    r11 = v8555;

    // 0x1412f471b: sub r8, r9
    r8 = v8630;

    // 0x1412f471e: add r11, r9
    r11 = v8646;

    // 0x1412f4721: mov r9, qword ptr [rbp - 0x10]
    r9 = v7349;

    // 0x1412f4729: add r11, r8
    r11 = v8668;

    // 0x1412f473c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3304;

    // 0x1412f4743: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3822;

    // 0x1412f474a: sub rdi, rcx
    rdi = v8702;

    // 0x1412f474d: mov r8, qword ptr [rbp - 0x48]
    r8 = v7246;

    // 0x1412f4751: imul r8, rdi
    r8 = v8706;

    // 0x1412f4755: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7850;

    // 0x1412f475c: sub r10, rcx
    r10 = v8720;

    // 0x1412f475f: add rcx, r8
    rcx = v8716;

    // 0x1412f4762: sub r10, r8
    r10 = t161;

    // 0x1412f4765: sub rdi, r8
    rdi = t162;

    // 0x1412f476c: add rcx, r10
    rcx = v8730;

    // 0x1412f476f: sub rdi, r10
    rdi = v8746;

    // 0x1412f4776: add rdi, rcx
    rdi = v8758;

    // 0x1412f4781: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3162;

    // 0x1412f4795: mov r10, qword ptr [rbp - 0x108]
    r10 = v2792;

    // 0x1412f47aa: mov r11, rbx
    r11 = v8504;

    // 0x1412f4816: mov r8, r10
    r8 = v8808;

    // 0x1412f4823: imul rcx, r11
    rcx = v8952;

    // 0x1412f4856: add r8, r9
    r8 = v8998;

    // 0x1412f4896: sub rsi, rcx
    rsi = v9057;

    // 0x1412f48aa: sub rsi, rdi
    rsi = v9079;

    // 0x1412f48bf: sub rsi, r8
    rsi = v9101;

    // 0x1412f48d4: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3248;

    // 0x1412f48de: add rdx, rcx
    rdx = v9153;

    // 0x1412f48e1: add rdx, rdi
    rdx = v9161;

    // 0x1412f48e4: add rdx, r8
    rdx = v9169;

    // 0x1412f48e7: add rdx, r9
    rdx = v9177;

    // 0x1412f4902: pop rbp
    rbp = v2057;

    // 0x1412ee225: mov rbp, rsp
    rbp = v9224;

    // 0x1412ee22f: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1412ee237: mov r11, r12
    r11 = v8123;

    // 0x1412ee23a: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v9006;

    // 0x1412ee259: mov rcx, rax
    rcx = v9269;

    // 0x1412ee27e: mov r9, rdx
    r9 = v9308;

    // 0x1412ee281: mov rcx, qword ptr [r11 + 0xa8]
    rcx = v2315;

    // 0x1412ee2b0: mov r13, r9
    r13 = v9310;

    // 0x1412ee2b6: imul rsi, r8
    rsi = v9283;

    // 0x1412ee2ca: add rdi, qword ptr [r11 + 0x120]
    rdi = t163;

    // 0x1412ee2de: mov r9, r10
    r9 = v9246;

    // 0x1412ee2e1: mov rbx, r10
    rbx = v9246;

    // 0x1412ee2e8: sub r9, rdi
    r9 = t164;

    // 0x1412ee2f8: add r10, r9
    r10 = t165;

    // 0x1412ee2ff: mov r8, rax
    r8 = v9269;

    // 0x1412ee302: sub r8, rdi
    r8 = t166;

    // 0x1412ee305: sub r8, r10
    r8 = v9445;

    // 0x1412ee312: add r9, r8
    r9 = t167;

    // 0x1412ee319: add r10, rdi
    r10 = v9381;

    // 0x1412ee31c: add r10, r9
    r10 = v9475;

    // 0x1412ee350: sub rax, r8
    rax = v9531;

    // 0x1412ee363: mov r9, qword ptr [r11 + 0xf0]
    r9 = v8672;

    // 0x1412ee371: add r14, r8
    r14 = v9571;

    // 0x1412ee374: add r14, rdi
    r14 = v9579;

    // 0x1412ee3b9: add rcx, rdi
    rcx = v9656;

    // 0x1412ee3ca: mov rax, r9
    rax = v9565;

    // 0x1412ee3cd: xor r9, r15
    r9 = v9683;

    // 0x1412ee3d4: mov rcx, r9
    rcx = v9694;

    // 0x1412ee3db: mov rdi, r9
    rdi = v9694;

    // 0x1412ee3ef: mov r14, rax
    r14 = v9685;

    // 0x1412ee3f2: xor r14, rbx
    r14 = v9723;

    // 0x1412ee3f9: mov rcx, r14
    rcx = v9734;

    // 0x1412ee400: mov r8, r14
    r8 = v9734;

    // 0x1412ee432: mov r9, rax
    r9 = v9685;

    // 0x1412ee435: xor r9, rdi
    r9 = v9802;

    // 0x1412ee43c: mov rcx, r9
    rcx = v9813;

    // 0x1412ee443: mov rbx, r9
    rbx = v9813;

    // 0x1412ee46e: mov rbx, rax
    rbx = v9685;

    // 0x1412ee478: xor rbx, r9
    rbx = v9869;

    // 0x1412ee47f: mov rcx, rbx
    rcx = v9891;

    // 0x1412ee486: mov r14, rbx
    r14 = v9891;

    // 0x1412ee48d: shr r14, cl
    r14 = v9906;

    // 0x1412ee4b9: xor rax, rdi
    rax = v9963;

    // 0x1412ee4c0: mov rcx, rax
    rcx = v9972;

    // 0x1412ee4c7: mov r14, rax
    r14 = v9972;

    // 0x1412ee4ee: mov rax, qword ptr [r11]
    rax = v8125;

    // 0x1412ee4f5: mov rcx, qword ptr [r11 + 8]
    rcx = v8138;

    // 0x1412ee4fd: mov rax, qword ptr [r11 + 0x30]
    rax = v8151;

    // 0x1412ee508: mov r14, qword ptr [r11 + 0x50]
    r14 = v2054;

    // 0x1412ee50c: mov rax, qword ptr [r11 + 0xe8]
    rax = v8384;

    // 0x1412ee51a: mov rax, qword ptr [r11 + 0xf8]
    rax = v8480;

    // 0x1412ee528: mov rax, qword ptr [r11 + 0x150]
    rax = v2403;

    // 0x1412ee536: mov rax, qword ptr [r11 + 0x158]
    rax = v2059;

    // 0x1412ee544: mov rax, qword ptr [r11 + 0x170]
    rax = v8778;

    // 0x1412ee578: mov rax, qword ptr [rcx + rsi]
    rax = v5778;

    // 0x1412ee595: mov r9, rdi
    r9 = v10198;

    // 0x1412ee5a2: mov r8, rax
    r8 = v10196;

    // 0x1412ee5a5: xor r8, rdi
    r8 = v10202;

    // 0x1412ee5ac: mov rcx, r8
    rcx = v10213;

    // 0x1412ee5b3: mov rsi, r8
    rsi = v10213;

    // 0x1412ee5c0: mov r11, r9
    r11 = v10242;

    // 0x1412ee5db: mov r9, rax
    r9 = v10196;

    // 0x1412ee5de: xor r9, r8
    r9 = v10273;

    // 0x1412ee5e5: mov rcx, r9
    rcx = v10284;

    // 0x1412ee5ec: mov rdi, r9
    rdi = v10284;

    // 0x1412ee60a: mov r9, rax
    r9 = v10196;

    // 0x1412ee60d: xor r9, r8
    r9 = v10331;

    // 0x1412ee614: mov rcx, r9
    rcx = v10342;

    // 0x1412ee61b: mov r10, r9
    r10 = v10342;

    // 0x1412ee632: mov rdi, rcx
    rdi = v10373;

    // 0x1412ee66d: sub r8, r15
    r8 = v10444;

    // 0x1412ee67b: mov rcx, rdi
    rcx = v10380;

    // 0x1412ee68e: mov r9, rax
    r9 = v10196;

    // 0x1412ee698: xor r9, rdi
    r9 = v10482;

    // 0x1412ee69f: mov rcx, r9
    rcx = v10504;

    // 0x1412ee6a6: mov r10, r9
    r10 = v10504;

    // 0x1412ee6dd: mov r9, rdx
    r9 = v10584;

    // 0x1412ee6ee: mov rdi, rax
    rdi = v10196;

    // 0x1412ee6f1: xor rdi, rdx
    rdi = v10604;

    // 0x1412ee6f8: mov rcx, rdi
    rcx = v10615;

    // 0x1412ee6ff: mov rax, rdi
    rax = v10615;

    // 0x1412ee71a: add r8, r15
    r8 = v10431;

    // 0x1412ee71d: sub rax, r8
    rax = v10655;

    // 0x1412ee731: mov r10, rcx
    r10 = v10699;

    // 0x1412ee73e: mov rsi, r14
    rsi = v10086;

    // 0x1412ee741: xor rsi, rdx
    rsi = t168;

    // 0x1412ee744: imul rsi, rdx
    rsi = t169;

    // 0x1412ee748: mov rcx, rsi
    rcx = v10716;

    // 0x1412ee74b: shr rcx, 0x3c
    rcx = t170;

    // 0x1412ee74f: mov rax, rsi
    rax = v10716;

    // 0x1412ee752: shr rax, 0x20
    rax = t171;

    // 0x1412ee756: shr rax, cl
    rax = t172;

    // 0x1412ee759: add r10, r8
    r10 = v10673;

    // 0x1412ee75c: xor rax, rsi
    rax = t173;

    // 0x1412ee75f: imul rax, rdx
    rax = t174;

    // 0x1412ee76d: mov rsi, r14
    rsi = v10086;

    // 0x1412ee770: xor rsi, rdx
    rsi = t175;

    // 0x1412ee773: imul rsi, rdx
    rsi = t176;

    // 0x1412ee777: mov rcx, rsi
    rcx = v10775;

    // 0x1412ee77a: shr rcx, 0x3c
    rcx = t177;

    // 0x1412ee77e: mov rdi, rsi
    rdi = v10775;

    // 0x1412ee781: shr rdi, 0x20
    rdi = t178;

    // 0x1412ee785: shr rdi, cl
    rdi = t179;

    // 0x1412ee788: xor rdi, rsi
    rdi = t180;

    // 0x1412ee78b: imul rdi, rdx
    rdi = t181;

    // 0x1412ee78f: xor rdi, rax
    rdi = t182;

    // 0x1412ee79c: xor rdx, rdi
    rdx = t183;

    // 0x1412ee7a9: mov r8, r14
    r8 = v10086;

    // 0x1412ee7ac: xor r8, rdi
    r8 = t184;

    // 0x1412ee7af: imul r8, rdi
    r8 = t185;

    // 0x1412ee7b3: mov rcx, r8
    rcx = v10842;

    // 0x1412ee7b6: shr rcx, 0x3c
    rcx = t186;

    // 0x1412ee7ba: mov rsi, r8
    rsi = v10842;

    // 0x1412ee7bd: shr rsi, 0x20
    rsi = t187;

    // 0x1412ee7c1: shr rsi, cl
    rsi = t188;

    // 0x1412ee7c4: xor rsi, r8
    rsi = t189;

    // 0x1412ee7c7: imul rsi, rdi
    rsi = t190;

    // 0x1412ee7cb: xor rsi, rax
    rsi = t191;

    // 0x1412ee7d8: mov r8, r14
    r8 = v10086;

    // 0x1412ee7e2: xor r8, rdi
    r8 = t192;

    // 0x1412ee7e5: imul r8, rdi
    r8 = t193;

    // 0x1412ee7e9: mov rcx, r8
    rcx = v10911;

    // 0x1412ee7ec: shr rcx, 0x3c
    rcx = t194;

    // 0x1412ee7f0: mov r9, r8
    r9 = v10911;

    // 0x1412ee7f3: shr r9, 0x20
    r9 = t195;

    // 0x1412ee7f7: shr r9, cl
    r9 = t196;

    // 0x1412ee804: xor rcx, rsi
    rcx = t197;

    // 0x1412ee807: or rcx, rdx
    rcx = t198;

    // 0x1412ee80a: xor r9, r8
    r9 = t199;

    // 0x1412ee80d: imul r9, rdi
    r9 = t200;

    // 0x1412ee811: xor r9, rax
    r9 = t201;

    // 0x1412ee81e: xor rdx, r9
    rdx = t202;

    // 0x1412ee835: sub r11, r10
    r11 = v11003;

    // 0x1412ee845: or rdx, rcx
    rdx = t203;

    // 0x1412ee848: sete dil
    rdi = t204;

    // 0x1412ee856: mov rsi, r14
    rsi = v10086;

    // 0x1412ee859: xor rsi, rdx
    rsi = t205;

    // 0x1412ee85c: imul rsi, rdx
    rsi = t206;

    // 0x1412ee860: mov rcx, rsi
    rcx = v11057;

    // 0x1412ee863: shr rcx, 0x3c
    rcx = t207;

    // 0x1412ee867: mov r8, rsi
    r8 = v11057;

    // 0x1412ee86a: shr r8, 0x20
    r8 = t208;

    // 0x1412ee86e: shr r8, cl
    r8 = t209;

    // 0x1412ee871: xor r8, rsi
    r8 = t210;

    // 0x1412ee874: imul r8, rdx
    r8 = t211;

    // 0x1412ee878: xor r8, rax
    r8 = t212;

    // 0x1412ee882: mov rax, r8
    rax = v11097;

    // 0x1412ee885: sub rax, r10
    rax = v11115;

    // 0x1412ee888: mov r15, r10
    r15 = v10745;

    // 0x1412ee88f: sub rax, r11
    rax = v11117;

    // 0x1412ee89c: add r10, rax
    r10 = t213;

    // 0x1412ee8b9: mov r9, r12
    r9 = v9250;

    // 0x1412ee8d3: mov r12, qword ptr [rbp - 0x98]
    r12 = v10127;

    // 0x1412ee8da: mov rax, r12
    rax = v11214;

    // 0x1412ee8dd: xor rax, r8
    rax = t214;

    // 0x1412ee8e0: imul rax, r8
    rax = t215;

    // 0x1412ee8e4: mov rcx, rax
    rcx = v11225;

    // 0x1412ee8e7: shr rcx, 0x3c
    rcx = t216;

    // 0x1412ee8eb: mov rdi, rax
    rdi = v11225;

    // 0x1412ee8ee: shr rdi, 0x20
    rdi = t217;

    // 0x1412ee8f2: shr rdi, cl
    rdi = t218;

    // 0x1412ee8f5: xor rdi, rax
    rdi = t219;

    // 0x1412ee902: mov rbx, r12
    rbx = v11214;

    // 0x1412ee905: xor rbx, rsi
    rbx = t220;

    // 0x1412ee908: imul rbx, rsi
    rbx = t221;

    // 0x1412ee90c: mov rcx, rbx
    rcx = v11272;

    // 0x1412ee90f: shr rcx, 0x3c
    rcx = t222;

    // 0x1412ee913: mov rdx, rbx
    rdx = v11272;

    // 0x1412ee916: shr rdx, 0x20
    rdx = t223;

    // 0x1412ee91a: shr rdx, cl
    rdx = t224;

    // 0x1412ee91d: imul rdi, r8
    rdi = t225;

    // 0x1412ee921: xor rdx, rbx
    rdx = t226;

    // 0x1412ee924: imul rdx, rsi
    rdx = t227;

    // 0x1412ee936: add rsi, r15
    rsi = v11125;

    // 0x1412ee943: sub r8, rsi
    r8 = v11342;

    // 0x1412ee951: xor rdi, rdx
    rdi = t228;

    // 0x1412ee963: sete al
    rax = t229;

    // 0x1412ee973: mov r13, r12
    r13 = v11214;

    // 0x1412ee976: xor r13, rdi
    r13 = t230;

    // 0x1412ee979: imul r13, rdi
    r13 = t231;

    // 0x1412ee97d: mov rcx, r13
    rcx = v11413;

    // 0x1412ee980: shr rcx, 0x3c
    rcx = t232;

    // 0x1412ee984: mov rbx, r13
    rbx = v11413;

    // 0x1412ee987: shr rbx, 0x20
    rbx = t233;

    // 0x1412ee98b: shr rbx, cl
    rbx = t234;

    // 0x1412ee98e: xor rbx, r13
    rbx = t235;

    // 0x1412ee991: imul rbx, rdi
    rbx = t236;

    // 0x1412ee995: mov edi, eax
    rdi = t237;

    // 0x1412ee99a: xor rbx, rdx
    rbx = t238;

    // 0x1412ee9ad: sete r9b
    r9 = t239;

    // 0x1412ee9bf: mov rax, r12
    rax = v11214;

    // 0x1412ee9c2: xor rax, rbx
    rax = t240;

    // 0x1412ee9c5: imul rax, rbx
    rax = t241;

    // 0x1412ee9c9: mov rcx, rax
    rcx = v11507;

    // 0x1412ee9cc: shr rcx, 0x3c
    rcx = t242;

    // 0x1412ee9d0: mov r13, rax
    r13 = v11507;

    // 0x1412ee9d3: shr r13, 0x20
    r13 = t243;

    // 0x1412ee9d7: shr r13, cl
    r13 = t244;

    // 0x1412ee9e4: mov r14, qword ptr [rbp - 0x18]
    r14 = v9587;

    // 0x1412ee9e8: mov r15, qword ptr [rbp - 0x10]
    r15 = v9664;

    // 0x1412ee9f0: xor r13, rax
    r13 = t245;

    // 0x1412ee9f3: imul r13, rbx
    r13 = t246;

    // 0x1412ee9f7: xor r13, rdx
    r13 = t247;

    // 0x1412eea09: sete cl
    rcx = t248;

    // 0x1412eea0c: mov r14d, ecx
    r14 = t249;

    // 0x1412eea1c: xor r12, rax
    r12 = t250;

    // 0x1412eea1f: imul r12, rax
    r12 = t251;

    // 0x1412eea23: mov rcx, r12
    rcx = v11609;

    // 0x1412eea26: shr rcx, 0x3c
    rcx = t252;

    // 0x1412eea2a: mov r15, r12
    r15 = v11609;

    // 0x1412eea2d: shr r15, 0x20
    r15 = t253;

    // 0x1412eea31: shr r15, cl
    r15 = t254;

    // 0x1412eea34: mov ecx, r9d
    rcx = t255;

    // 0x1412eea37: and ecx, r14d
    rcx = t256;

    // 0x1412eea3c: mov rdi, rcx
    rdi = v11649;

    // 0x1412eea3f: xor r15, r12
    r15 = t257;

    // 0x1412eea42: imul r15, rax
    r15 = t258;

    // 0x1412eea46: xor r15, rdx
    r15 = t259;

    // 0x1412eea49: mov rax, r15
    rax = v11669;

    // 0x1412eea4c: sub rax, qword ptr [rbp - 0x80]
    rax = v11676;

    // 0x1412eea50: sub rax, r11
    rax = v11678;

    // 0x1412eea53: sub rax, r10
    rax = v11686;

    // 0x1412eea56: sub rax, r8
    rax = v11694;

    // 0x1412eea63: add rcx, rax
    rcx = t260;

    // 0x1412eea66: add rsi, qword ptr [rbp - 0x60]
    rsi = v10047;

    // 0x1412eea6a: add rsi, r8
    rsi = v11720;

    // 0x1412eea7a: mov rsi, rdi
    rsi = v11656;

    // 0x1412eea85: add r11, rcx
    r11 = v11738;

    // 0x1412eea96: mov r12, qword ptr [rbp - 0x88]
    r12 = v9250;

    // 0x1412eeaa9: mov r14, qword ptr [rbp - 0xc0]
    r14 = v10181;

    // 0x1412eeab0: mov rdi, r14
    rdi = v11810;

    // 0x1412eeac3: add rdi, r9
    rdi = v11823;

    // 0x1412eeacb: add r9, qword ptr [rbp - 0x78]
    r9 = t261;

    // 0x1412eeacf: sub r9, rdi
    r9 = v11843;

    // 0x1412eead2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11156;

    // 0x1412eead6: or rdx, qword ptr [rbp - 0x58]
    rdx = v11013;

    // 0x1412eeada: mov rbx, qword ptr [rbp - 0x48]
    rbx = v11352;

    // 0x1412eeade: or rbx, rsi
    rbx = v11746;

    // 0x1412eeae1: mov rsi, rdx
    rsi = v11861;

    // 0x1412eeae4: or rsi, rbx
    rsi = v11870;

    // 0x1412eeae7: mov r13, qword ptr [rbp - 0x38]
    r13 = v10584;

    // 0x1412eeaeb: mov r10, r13
    r10 = v11886;

    // 0x1412eeaee: or r10, rsi
    r10 = v11879;

    // 0x1412eeaf5: add rdi, rax
    rdi = v11786;

    // 0x1412eeb05: add rax, r10
    rax = v11911;

    // 0x1412eeb08: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10560;

    // 0x1412eeb1c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10073;

    // 0x1412eeb23: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10101;

    // 0x1412eeb2a: sub rcx, r10
    rcx = t262;

    // 0x1412eeb2d: mov r9b, byte ptr [rbp - 1]
    r9 = t263;

    // 0x1412eeb3b: mov r8, qword ptr [rbp - 0x50]
    r8 = v9248;

    // 0x1412eeb52: or rsi, rax
    rsi = v12008;

    // 0x1412eeb55: imul rcx, rsi
    rcx = v11944;

    // 0x1412eeb59: add rcx, r10
    rcx = t264;

    // 0x1412eeb60: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10086;

    // 0x1412eeb67: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10153;

    // 0x1412eeb6e: sub rdi, rcx
    rdi = t265;

    // 0x1412eeb75: add rdi, rcx
    rdi = v12040;

    // 0x1412eeba3: or rdi, r14
    rdi = v12118;

    // 0x1412eeba6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10088;

    // 0x1412eebad: sub rcx, rdi
    rcx = v12132;

    // 0x1412eebb0: imul rcx, rsi
    rcx = v12134;

    // 0x1412eebb4: add rcx, rdi
    rcx = v12142;

    // 0x1412eebcb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9685;

    // 0x1412eebd2: mov rsi, rcx
    rsi = v12174;

    // 0x1412eebe5: or rax, rdx
    rax = v12008;

    // 0x1412eebe8: imul r9, rax
    r9 = v12188;

    // 0x1412eebf9: mov r10, rsi
    r10 = v12209;

    // 0x1412eec23: add rdi, r11
    rdi = v12262;

    // 0x1412eec2d: mov rdi, rcx
    rdi = v12174;

    // 0x1412eec30: mov r9, qword ptr [rbp - 0x100]
    r9 = v10114;

    // 0x1412eec37: sub r9, rcx
    r9 = v12287;

    // 0x1412eec3a: imul r9, rax
    r9 = v12289;

    // 0x1412eec3e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10166;

    // 0x1412eec45: sub rcx, rdi
    rcx = v12301;

    // 0x1412eec48: sub rcx, r9
    rcx = t266;

    // 0x1412eec4f: add rcx, r9
    rcx = v12297;

    // 0x1412eec52: add rcx, rdi
    rcx = v12323;

    // 0x1412eec5c: mov rax, qword ptr [rbp - 0x110]
    rax = v10140;

    // 0x1412eec63: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10196;

    // 0x1412eec6a: sub rax, rcx
    rax = v12350;

    // 0x1412eec6d: or rdx, r13
    rdx = v11886;

    // 0x1412eec74: sub rsi, rcx
    rsi = v12209;

    // 0x1412eec7b: sub rsi, rdx
    rsi = v12373;

    // 0x1412eec8f: add rdx, rax
    rdx = v12381;

    // 0x1412eec99: mov rax, qword ptr [rbp - 0x70]
    rax = v9246;

    // 0x1412eec9d: mov r13, qword ptr [rbp - 0x60]
    r13 = v10047;

    // 0x1412eecbe: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9356;

    // 0x1412eeccd: mov edi, dword ptr [rbp - 0x24]
    rdi = t267;

    // 0x1412eecd2: mov ebx, dword ptr [rbp - 0x28]
    rbx = t268;

    // 0x1412eecd5: and ebx, dword ptr [rbp - 0x30]
    rbx = t269;

    // 0x1412eed00: add r10, r15
    r10 = t270;

    // 0x1412eed11: mov edi, r10d
    rdi = t271;

    // 0x1412eed14: sub edi, r8d
    rdi = t271;

    // 0x1412eed17: add edi, r11d
    rdi = t272;

    // 0x1412eed27: add r15, qword ptr [rbp - 0xb8]
    r15 = t273;

    // 0x1412eed35: sub r9d, r15d
    r9 = t274;

    // 0x1412eed3c: add r9d, r15d
    r9 = t275;

    // 0x1412eed3f: shr r10, 0x20
    r10 = t276;

    // 0x1412eed43: sub r10d, r9d
    r10 = t277;

    // 0x1412eed50: mov rax, qword ptr [rbp - 0x20]
    rax = v12465;

    // 0x1412eed62: mov r13, qword ptr [rbp - 0x40]
    r13 = v11156;

    // 0x1412eed8b: mov r11, qword ptr [rbp - 0x50]
    r11 = v9248;

    // 0x1412eedb0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10060;

    // 0x1412eedb4: sub esi, edx
    rsi = t278;

    // 0x1412eedb8: sub esi, ecx
    rsi = t278;

    // 0x1412eedef: add r10d, r9d
    r10 = t275;

    // 0x1412eedf9: shr r15, 0x20
    r15 = t279;

    // 0x1412eee04: mov r12, r11
    r12 = v12751;

    // 0x1412eee11: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10242;

    // 0x1412eee34: add rcx, rdx
    rcx = v12943;

    // 0x1412eee3c: sub rdx, rcx
    rdx = v12939;

    // 0x1412eee49: add rsi, rdx
    rsi = v12965;

    // 0x1412eee51: sub rdx, rsi
    rdx = v12957;

    // 0x1412eee5e: add rdi, rdx
    rdi = v12987;

    // 0x1412eee66: sub rdx, rdi
    rdx = v12979;

    // 0x1412eee73: add r9, rdx
    r9 = v13009;

    // 0x1412eee7a: sub rdx, r9
    rdx = v13001;

    // 0x1412eee87: add r10, rdx
    r10 = v13031;

    // 0x1412eee8f: sub rdx, r10
    rdx = v13023;

    // 0x1412eee9c: add r11, rdx
    r11 = v13053;

    // 0x1412eeea4: add rax, qword ptr [rbp - 0x70]
    rax = v9246;

    // 0x1412eeea8: add rax, rcx
    rax = v13067;

    // 0x1412eeeab: add rax, rsi
    rax = v13075;

    // 0x1412eeeae: add rax, rdi
    rax = v13083;

    // 0x1412eeeb1: add rax, r9
    rax = v13091;

    // 0x1412eeeb4: add rax, r10
    rax = v13099;

    // 0x1412eeeb7: add rax, r11
    rax = v13107;

    // 0x1412eeed2: pop rbp
    rbp = v9219;

    // 0x1403b1cdc: mov rsp, r12
    rsp = v12927;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11919;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12021;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12056;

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
    r9 = v12146;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12266;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8480;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12331;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12405;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401803cd: mov rax, rcx
    rax = v13167;

    // 0x1401803da: mov r9, rcx
    r9 = v13167;

    // 0x1401803e1: mov r14, r9
    r14 = v13319;

    // 0x1401803e8: mov rcx, r9
    rcx = v13319;

    // 0x1401803f2: mov rsi, rdx
    rsi = v13223;

    // 0x1401803fc: xor r14, rax
    r14 = 0x54aa530a3d30d0e7;

    // 0x14018045f: mov r9, rcx
    r9 = v13384;

    // 0x140180473: imul r15, r14
    r15 = 0x32a6a0a0b3d84a45;

    // 0x140180481: mov r8, rdi
    r8 = v13419;

    // 0x14014ff78: mov rsi, r8
    rsi = v13460;

    // 0x14014ff7b: mov rax, rcx
    rax = v13437;

    // 0x14014ff88: mov r10, rsi
    r10 = v13530;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13538;

    // 0x14014ff96: mov rcx, r10
    rcx = v13538;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13402;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v13430;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v13594;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef40;

    // 0x140097d91: mov r9, rdx
    r9 = v13657;

    // 0x140097d94: mov rax, rcx
    rax = v13634;

    // 0x140097da1: mov r10, rcx
    r10 = v13634;

    // 0x140097da8: mov rsi, r10
    rsi = v13715;

    // 0x140097daf: mov rcx, r10
    rcx = v13715;

    // 0x140097db6: shr rsi, cl
    rsi = v13721;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v13770;

    // 0x140097e1c: mov rax, r10
    rax = v13807;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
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
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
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
    *(uint8_t*)0x7fff001fee97 = t294;
    *(uint8_t*)0x7fff001fee96 = t295;
    *(uint8_t*)0x7fff001fee95 = t296;
    *(uint8_t*)0x7fff001fee94 = t297;
    *(uint8_t*)0x7fff001fee93 = t298;
    *(uint8_t*)0x7fff001fee92 = t299;
    *(uint8_t*)0x7fff001fee91 = t300;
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
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t322;
    *(uint8_t*)0x7fff001fef3e = t323;
    *(uint8_t*)0x7fff001fef3d = t324;
    *(uint8_t*)0x7fff001fef3c = t325;
    *(uint8_t*)0x7fff001fef3b = t326;
    *(uint8_t*)0x7fff001fef3a = t327;
    *(uint8_t*)0x7fff001fef39 = t328;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t329;
    *(uint8_t*)0x7fff001fef46 = t330;
    *(uint8_t*)0x7fff001fef45 = t331;
    *(uint8_t*)0x7fff001fef44 = t332;
    *(uint8_t*)0x7fff001fef43 = t333;
    *(uint8_t*)0x7fff001fef42 = t334;
    *(uint8_t*)0x7fff001fef41 = t335;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t343;
    *(uint8_t*)0x7fff001fef96 = t344;
    *(uint8_t*)0x7fff001fef95 = t345;
    *(uint8_t*)0x7fff001fef94 = t346;
    *(uint8_t*)0x7fff001fef93 = t347;
    *(uint8_t*)0x7fff001fef92 = t348;
    *(uint8_t*)0x7fff001fef91 = t349;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t350;
    *(uint8_t*)0x7fff001fef9e = t351;
    *(uint8_t*)0x7fff001fef9d = t352;
    *(uint8_t*)0x7fff001fef9c = t353;
    *(uint8_t*)0x7fff001fef9b = t354;
    *(uint8_t*)0x7fff001fef9a = t355;
    *(uint8_t*)0x7fff001fef99 = t356;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047d55a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142772356: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142772367: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412f34fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412f350c: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2792;

    // 0x1412f3518: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t364;
    *(uint8_t*)0x7fff001fed66 = t365;
    *(uint8_t*)0x7fff001fed65 = t366;
    *(uint8_t*)0x7fff001fed64 = t367;
    *(uint8_t*)0x7fff001fed63 = t368;
    *(uint8_t*)0x7fff001fed62 = t369;
    *(uint8_t*)0x7fff001fed61 = t370;
    *(uint64_t*)0x7fff001fed60 = v2805;

    // 0x1412f35cd: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2911;

    // 0x1412f361d: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f3647: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe8dffc0c446fc967;

    // 0x1412f365b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe8dffc0c446fc968;

    // 0x1412f366c: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x1412f3685: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t371;
    *(uint8_t*)0x7fff001fed6e = t372;
    *(uint8_t*)0x7fff001fed6d = t373;
    *(uint8_t*)0x7fff001fed6c = t374;
    *(uint8_t*)0x7fff001fed6b = t375;
    *(uint8_t*)0x7fff001fed6a = t376;
    *(uint8_t*)0x7fff001fed69 = t377;
    *(uint64_t*)0x7fff001fed68 = v3209;

    // 0x1412f3694: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t378;
    *(uint8_t*)0x7fff001fed7e = t379;
    *(uint8_t*)0x7fff001fed7d = t380;
    *(uint8_t*)0x7fff001fed7c = t381;
    *(uint8_t*)0x7fff001fed7b = t382;
    *(uint8_t*)0x7fff001fed7a = t383;
    *(uint8_t*)0x7fff001fed79 = t384;
    *(uint64_t*)0x7fff001fed78 = v3222;

    // 0x1412f36a3: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3235;

    // 0x1412f36b7: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t385;
    *(uint8_t*)0x7fff001fecee = t386;
    *(uint8_t*)0x7fff001feced = t387;
    *(uint8_t*)0x7fff001fecec = t388;
    *(uint8_t*)0x7fff001feceb = t389;
    *(uint8_t*)0x7fff001fecea = t390;
    *(uint8_t*)0x7fff001fece9 = t391;
    *(uint64_t*)0x7fff001fece8 = v3250;

    // 0x1412f36c6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t392;
    *(uint8_t*)0x7fff001fece6 = t393;
    *(uint8_t*)0x7fff001fece5 = t394;
    *(uint8_t*)0x7fff001fece4 = t395;
    *(uint8_t*)0x7fff001fece3 = t396;
    *(uint8_t*)0x7fff001fece2 = t397;
    *(uint8_t*)0x7fff001fece1 = t398;
    *(uint64_t*)0x7fff001fece0 = v3263;

    // 0x1412f36d5: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t399;
    *(uint8_t*)0x7fff001fed86 = t400;
    *(uint8_t*)0x7fff001fed85 = t401;
    *(uint8_t*)0x7fff001fed84 = t402;
    *(uint8_t*)0x7fff001fed83 = t403;
    *(uint8_t*)0x7fff001fed82 = t404;
    *(uint8_t*)0x7fff001fed81 = t405;
    *(uint64_t*)0x7fff001fed80 = v3276;

    // 0x1412f36ec: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t406;
    *(uint8_t*)0x7fff001fedee = t407;
    *(uint8_t*)0x7fff001feded = t408;
    *(uint8_t*)0x7fff001fedec = t409;
    *(uint8_t*)0x7fff001fedeb = t410;
    *(uint8_t*)0x7fff001fedea = t411;
    *(uint8_t*)0x7fff001fede9 = t412;
    *(uint64_t*)0x7fff001fede8 = v3291;

    // 0x1412f36f8: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t413;
    *(uint8_t*)0x7fff001fecde = t414;
    *(uint8_t*)0x7fff001fecdd = t415;
    *(uint8_t*)0x7fff001fecdc = t416;
    *(uint8_t*)0x7fff001fecdb = t417;
    *(uint8_t*)0x7fff001fecda = t418;
    *(uint8_t*)0x7fff001fecd9 = t419;
    *(uint64_t*)0x7fff001fecd8 = v3304;

    // 0x1412f3703: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v3317;

    // 0x1412f3724: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t420;
    *(uint8_t*)0x7fff001fee0e = t421;
    *(uint8_t*)0x7fff001fee0d = t422;
    *(uint8_t*)0x7fff001fee0c = t423;
    *(uint8_t*)0x7fff001fee0b = t424;
    *(uint8_t*)0x7fff001fee0a = t425;
    *(uint8_t*)0x7fff001fee09 = t426;
    *(uint64_t*)0x7fff001fee08 = v3343;

    // 0x1412f375c: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed58 = v3317;

    // 0x1412f37c2: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xc35cca2fa10df4ce;

    // 0x1412f37ec: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3560;

    // 0x1412f3801: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3647;

    // 0x1412f384f: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v3248;

    // 0x1412f385c: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed70 = v3162;

    // 0x1412f3882: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x1412f38b9: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v3118;

    // 0x1412f38f4: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3956;

    // 0x1412f3908: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3131;

    // 0x1412f390f: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t427;
    *(uint8_t*)0x7fff001fee2e = t428;
    *(uint8_t*)0x7fff001fee2d = t429;
    *(uint8_t*)0x7fff001fee2c = t430;
    *(uint8_t*)0x7fff001fee2b = t431;
    *(uint8_t*)0x7fff001fee2a = t432;
    *(uint8_t*)0x7fff001fee29 = t433;
    *(uint64_t*)0x7fff001fee28 = v3995;

    // 0x1412f3944: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
    *(uint64_t*)0x7fff001fee20 = v4053;

    // 0x1412f394c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t441;
    *(uint8_t*)0x7fff001fed8e = t442;
    *(uint8_t*)0x7fff001fed8d = t443;
    *(uint8_t*)0x7fff001fed8c = t444;
    *(uint8_t*)0x7fff001fed8b = t445;
    *(uint8_t*)0x7fff001fed8a = t446;
    *(uint8_t*)0x7fff001fed89 = t447;
    *(uint64_t*)0x7fff001fed88 = v4072;

    // 0x1412f397f: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v3822;

    // 0x1412f398d: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f3999: cmp eax, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f39c2: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f39d5: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f39dd: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f3a3d: mov qword ptr [rcx + r12], rdi
    *(uint64_t*)0x7fff001fed58 = v4442;

    // 0x1412f3a94: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4393;

    // 0x1412f3ab7: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4466;

    // 0x1412f3b0f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412f3b96: mov byte ptr [rcx + rdx], al
    *(uint8_t*)0x1af = 0x0;

    // 0x1412f3c09: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t448;
    *(uint8_t*)0x7fff001fee26 = t449;
    *(uint8_t*)0x7fff001fee25 = t450;
    *(uint8_t*)0x7fff001fee24 = t451;
    *(uint8_t*)0x7fff001fee23 = t452;
    *(uint8_t*)0x7fff001fee22 = t453;
    *(uint8_t*)0x7fff001fee21 = t454;
    *(uint64_t*)0x7fff001fee20 = v5008;

    // 0x1412f3c10: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t455;
    *(uint8_t*)0x7fff001fee2e = t456;
    *(uint8_t*)0x7fff001fee2d = t457;
    *(uint8_t*)0x7fff001fee2c = t458;
    *(uint8_t*)0x7fff001fee2b = t459;
    *(uint8_t*)0x7fff001fee2a = t460;
    *(uint8_t*)0x7fff001fee29 = t461;
    *(uint64_t*)0x7fff001fee28 = v5027;

    // 0x1412f3c58: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5112;

    // 0x1412f3ca6: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v5193;

    // 0x1412f3cd8: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5271;

    // 0x1412f3d09: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v5315;

    // 0x1412f3d47: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xb8;
    *(uint8_t*)0x7fff001fed0e = 0x42;
    *(uint8_t*)0x7fff001fed0d = 0x43;
    *(uint8_t*)0x7fff001fed0c = 0xb8;
    *(uint8_t*)0x7fff001fed0b = 0xad;
    *(uint8_t*)0x7fff001fed0a = 0x88;
    *(uint8_t*)0x7fff001fed09 = 0x99;
    *(uint64_t*)0x7fff001fed08 = v5391;

    // 0x1412f3e43: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v5676;

    // 0x1412f3e56: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5699;

    // 0x1412f3e64: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5716;

    // 0x1412f3e84: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v5763;

    // 0x1412f3e8f: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5778;

    // 0x1412f3e99: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v5793;

    // 0x1412f3eef: cmp r10, rax
    *(bytes<0>*)<sym> = 0x408da051c02057f7;

    // 0x1412f3eff: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5909;

    // 0x1412f3f37: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x86;
    *(uint8_t*)0x7fff001fecfe = 0x36;
    *(uint8_t*)0x7fff001fecfd = 0x26;
    *(uint8_t*)0x7fff001fecfc = 0x10;
    *(uint8_t*)0x7fff001fecfb = 0xf2;
    *(uint8_t*)0x7fff001fecfa = 0xb8;
    *(uint8_t*)0x7fff001fecf9 = 0x96;
    *(uint64_t*)0x7fff001fecf8 = v5980;

    // 0x1412f3fc9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6144;

    // 0x1412f3fed: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x949951f6a5272c8a;

    // 0x1412f4034: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x719322f507b879a9;

    // 0x1412f4074: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x56ff4d73aa1b9b7a;

    // 0x1412f4086: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6367;

    // 0x1412f40b9: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xf5;
    *(uint8_t*)0x7fff001fed06 = 0xec;
    *(uint8_t*)0x7fff001fed05 = 0xe1;
    *(uint8_t*)0x7fff001fed04 = 0x5e;
    *(uint8_t*)0x7fff001fed03 = 0xa6;
    *(uint8_t*)0x7fff001fed02 = 0x60;
    *(uint8_t*)0x7fff001fed01 = 0xdc;
    *(uint64_t*)0x7fff001fed00 = v6438;

    // 0x1412f40c3: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v6070;

    // 0x1412f4113: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6557;

    // 0x1412f412d: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v6596;

    // 0x1412f41f9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6834;

    // 0x1412f4240: mov dword ptr [r14 + rcx], eax
    *(uint8_t*)0x1ab = 0x0;
    *(uint8_t*)0x1aa = 0x0;
    *(uint8_t*)0x1a9 = 0x0;
    *(uint8_t*)0x1a8 = 0x1;
    *(uint32_t*)0x1a8 = 0x1;

    // 0x1412f425b: cmp r13, rax
    *(bytes<0>*)<sym> = t462;

    // 0x1412f4270: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v6954;

    // 0x1412f42fa: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6980;

    // 0x1412f431b: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2e = 0x69;
    *(uint8_t*)0x7fff001fee2d = 0x37;
    *(uint8_t*)0x7fff001fee2c = 0x62;
    *(uint8_t*)0x7fff001fee2b = 0x15;
    *(uint8_t*)0x7fff001fee2a = 0x93;
    *(uint8_t*)0x7fff001fee29 = 0x7d;
    *(uint64_t*)0x7fff001fee28 = v7183;

    // 0x1412f4331: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7214;

    // 0x1412f4354: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v7246;

    // 0x1412f4381: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v7349;

    // 0x1412f4388: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t463;
    *(uint8_t*)0x7fff001fed66 = t464;
    *(uint8_t*)0x7fff001fed65 = t465;
    *(uint8_t*)0x7fff001fed64 = t466;
    *(uint8_t*)0x7fff001fed63 = t467;
    *(uint8_t*)0x7fff001fed62 = t468;
    *(uint8_t*)0x7fff001fed61 = t469;
    *(uint64_t*)0x7fff001fed60 = v7371;

    // 0x1412f43e5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t470;
    *(uint8_t*)0x7fff001fed6e = t471;
    *(uint8_t*)0x7fff001fed6d = t472;
    *(uint8_t*)0x7fff001fed6c = t473;
    *(uint8_t*)0x7fff001fed6b = t474;
    *(uint8_t*)0x7fff001fed6a = t475;
    *(uint8_t*)0x7fff001fed69 = t476;
    *(uint64_t*)0x7fff001fed68 = v7481;

    // 0x1412f43f8: or eax, r12d
    *(bytes<0>*)<sym> = t477;

    // 0x1412f43fb: lea r9d, [r8 + r12]
    *(bytes<0>*)<sym> = t477;

    // 0x1412f4410: and esi, r11d
    *(bytes<0>*)<sym> = t478;

    // 0x1412f4426: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t479;

    // 0x1412f442a: or ecx, edx
    *(bytes<0>*)<sym> = t479;

    // 0x1412f442e: cmp eax, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1412f4436: cmp r9d, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1412f443c: add r10d, edi
    *(bytes<0>*)<sym> = t481;

    // 0x1412f443f: mov r15d, edi
    *(bytes<0>*)<sym> = t482;

    // 0x1412f4445: sub r10d, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1412f4448: sub r10d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1412f444b: mov r13d, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1412f4458: and edi, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x1412f445b: and esi, r11d
    *(bytes<0>*)<sym> = t487;

    // 0x1412f446b: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1412f4478: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t488;
    *(uint8_t*)0x7fff001fedbe = t489;
    *(uint8_t*)0x7fff001fedbd = t490;
    *(uint8_t*)0x7fff001fedbc = t491;
    *(uint8_t*)0x7fff001fedbb = t492;
    *(uint8_t*)0x7fff001fedba = t493;
    *(uint8_t*)0x7fff001fedb9 = t494;
    *(uint64_t*)0x7fff001fedb8 = v7717;

    // 0x1412f447c: lea eax, [r10 + r8]
    *(bytes<0>*)<sym> = t495;

    // 0x1412f4480: or r10d, r8d
    *(bytes<0>*)<sym> = t495;

    // 0x1412f4486: cmp ebx, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1412f448c: mov dword ptr [rbp - 0x80], r15d
    *(uint32_t*)0x7fff001fedb0 = v7632;

    // 0x1412f4490: add edx, r15d
    *(bytes<0>*)<sym> = t497;

    // 0x1412f4496: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t498;

    // 0x1412f44a0: mov ebx, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x1412f44a3: and ebx, r15d
    *(bytes<0>*)<sym> = t500;

    // 0x1412f44a6: or ebx, r14d
    *(bytes<0>*)<sym> = t501;

    // 0x1412f44ac: cmp esi, edi
    *(bytes<0>*)<sym> = t502;

    // 0x1412f44bd: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v7833;

    // 0x1412f44d6: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v7850;

    // 0x1412f44e1: mov dword ptr [rbp - 0xdc], r13d
    *(uint8_t*)0x7fff001fed54 = t503;
    *(uint32_t*)0x7fff001fed54 = v7655;

    // 0x1412f44e8: add ecx, r13d
    *(bytes<0>*)<sym> = t504;

    // 0x1412f44eb: neg ecx
    *(bytes<0>*)<sym> = t505;

    // 0x1412f44ef: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t506;

    // 0x1412f4506: mov r9d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x1412f4509: and r9d, r13d
    *(bytes<0>*)<sym> = t508;

    // 0x1412f450c: or r9d, r15d
    *(bytes<0>*)<sym> = t509;

    // 0x1412f450f: add eax, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x1412f4513: and esi, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x1412f4516: sub eax, r10d
    *(bytes<0>*)<sym> = t512;

    // 0x1412f4519: sub eax, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x1412f451c: and r11d, eax
    *(bytes<0>*)<sym> = t514;

    // 0x1412f4532: mov ecx, r12d
    *(bytes<0>*)<sym> = t515;

    // 0x1412f453d: cmp dword ptr [rbp - 0x88], esi
    *(bytes<0>*)<sym> = t516;

    // 0x1412f455f: mov qword ptr [rcx + r13], rax
    *(uint64_t*)0x7fff001fedf8 = v8045;

    // 0x1412f456a: add ebx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t517;

    // 0x1412f456d: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t518;

    // 0x1412f4582: cmp r11d, esi
    *(bytes<0>*)<sym> = t519;

    // 0x1412f4590: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8125;

    // 0x1412f459b: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t520;
    *(uint8_t*)0x7fff001fee4e = t521;
    *(uint8_t*)0x7fff001fee4d = t522;
    *(uint8_t*)0x7fff001fee4c = t523;
    *(uint8_t*)0x7fff001fee4b = t524;
    *(uint8_t*)0x7fff001fee4a = t525;
    *(uint8_t*)0x7fff001fee49 = t526;
    *(uint64_t*)0x7fff001fee48 = v8138;

    // 0x1412f45a7: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t527;
    *(uint8_t*)0x7fff001fee76 = t528;
    *(uint8_t*)0x7fff001fee75 = t529;
    *(uint8_t*)0x7fff001fee74 = t530;
    *(uint8_t*)0x7fff001fee73 = t531;
    *(uint8_t*)0x7fff001fee72 = t532;
    *(uint8_t*)0x7fff001fee71 = t533;
    *(uint64_t*)0x7fff001fee70 = v8151;

    // 0x1412f45b9: add r9d, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x1412f45bc: neg r9d
    *(bytes<0>*)<sym> = t535;

    // 0x1412f45bf: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t536;

    // 0x1412f45d0: movzx eax, bl
    *(bytes<0>*)<sym> = t537;
    *(bytes<0>*)<sym> = t538;

    // 0x1412f4642: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t539;
    *(uint8_t*)0x7fff001fef2e = t540;
    *(uint8_t*)0x7fff001fef2d = t541;
    *(uint8_t*)0x7fff001fef2c = t542;
    *(uint8_t*)0x7fff001fef2b = t543;
    *(uint8_t*)0x7fff001fef2a = t544;
    *(uint8_t*)0x7fff001fef29 = t545;
    *(uint64_t*)0x7fff001fef28 = v8384;

    // 0x1412f472c: mov qword ptr [r12 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v8672;

    // 0x1412f4734: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t546;
    *(uint8_t*)0x7fff001fef3e = t547;
    *(uint8_t*)0x7fff001fef3d = t548;
    *(uint8_t*)0x7fff001fef3c = t549;
    *(uint8_t*)0x7fff001fef3b = t550;
    *(uint8_t*)0x7fff001fef3a = t551;
    *(uint8_t*)0x7fff001fef39 = t552;
    *(uint64_t*)0x7fff001fef38 = v8480;

    // 0x1412f4779: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t553;
    *(uint8_t*)0x7fff001fefb6 = t554;
    *(uint8_t*)0x7fff001fefb5 = t555;
    *(uint8_t*)0x7fff001fefb4 = t556;
    *(uint8_t*)0x7fff001fefb3 = t557;
    *(uint8_t*)0x7fff001fefb2 = t558;
    *(uint8_t*)0x7fff001fefb1 = t559;
    *(uint64_t*)0x7fff001fefb0 = v8778;

    // 0x1412f4859: mov qword ptr [r12 + 0x1a0], r8
    *(uint64_t*)0x7fff001fefe0 = v9006;

    // 0x1412f486b: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v9025;

    // 0x1412f487a: mov qword ptr [r12 + 0x1b0], rdi
    *(uint64_t*)0x7fff001feff0 = v9038;

    // 0x1412ee224: push rbp
    *(uint8_t*)0x7fff001fee37 = t560;
    *(uint8_t*)0x7fff001fee36 = t561;
    *(uint8_t*)0x7fff001fee35 = t562;
    *(uint8_t*)0x7fff001fee34 = t563;
    *(uint8_t*)0x7fff001fee33 = t564;
    *(uint8_t*)0x7fff001fee32 = t565;
    *(uint8_t*)0x7fff001fee31 = t566;
    *(uint64_t*)0x7fff001fee30 = v9219;

    // 0x1412ee278: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb883069f678978e6;

    // 0x1412ee294: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xe8238e0b14ca263e;

    // 0x1412ee2a4: cmp r12, rsi
    *(bytes<0>*)<sym> = 0xe8238e0b14ca263d;

    // 0x1412ee2aa: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1412ee2e4: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v9246;

    // 0x1412ee377: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v9587;

    // 0x1412ee3bc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9664;

    // 0x1412ee471: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9685;

    // 0x1412ee4e7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9077e245297f6cab;

    // 0x1412ee4ea: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v9248;

    // 0x1412ee4f1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa;
    *(uint8_t*)0x7fff001fedd6 = 0x69;
    *(uint8_t*)0x7fff001fedd5 = 0x37;
    *(uint8_t*)0x7fff001fedd4 = 0x62;
    *(uint8_t*)0x7fff001fedd3 = 0x15;
    *(uint8_t*)0x7fff001fedd2 = 0x93;
    *(uint8_t*)0x7fff001fedd1 = 0x7d;
    *(uint64_t*)0x7fff001fedd0 = v10047;

    // 0x1412ee4f9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t567;
    *(uint8_t*)0x7fff001fedbe = t568;
    *(uint8_t*)0x7fff001fedbd = t569;
    *(uint8_t*)0x7fff001fedbc = t570;
    *(uint8_t*)0x7fff001fedbb = t571;
    *(uint8_t*)0x7fff001fedba = t572;
    *(uint8_t*)0x7fff001fedb9 = t573;
    *(uint64_t*)0x7fff001fedb8 = v10060;

    // 0x1412ee501: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t574;
    *(uint8_t*)0x7fff001fed56 = t575;
    *(uint8_t*)0x7fff001fed55 = t576;
    *(uint8_t*)0x7fff001fed54 = t577;
    *(uint8_t*)0x7fff001fed53 = t578;
    *(uint8_t*)0x7fff001fed52 = t579;
    *(uint8_t*)0x7fff001fed51 = t580;
    *(uint64_t*)0x7fff001fed50 = v10073;

    // 0x1412ee513: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t581;
    *(uint8_t*)0x7fff001fed46 = t582;
    *(uint8_t*)0x7fff001fed45 = t583;
    *(uint8_t*)0x7fff001fed44 = t584;
    *(uint8_t*)0x7fff001fed43 = t585;
    *(uint8_t*)0x7fff001fed42 = t586;
    *(uint8_t*)0x7fff001fed41 = t587;
    *(uint64_t*)0x7fff001fed40 = v10088;

    // 0x1412ee521: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t588;
    *(uint8_t*)0x7fff001fed5e = t589;
    *(uint8_t*)0x7fff001fed5d = t590;
    *(uint8_t*)0x7fff001fed5c = t591;
    *(uint8_t*)0x7fff001fed5b = t592;
    *(uint8_t*)0x7fff001fed5a = t593;
    *(uint8_t*)0x7fff001fed59 = t594;
    *(uint64_t*)0x7fff001fed58 = v10101;

    // 0x1412ee52f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t595;
    *(uint8_t*)0x7fff001fed36 = t596;
    *(uint8_t*)0x7fff001fed35 = t597;
    *(uint8_t*)0x7fff001fed34 = t598;
    *(uint8_t*)0x7fff001fed33 = t599;
    *(uint8_t*)0x7fff001fed32 = t600;
    *(uint8_t*)0x7fff001fed31 = t601;
    *(uint64_t*)0x7fff001fed30 = v10114;

    // 0x1412ee53d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t602;
    *(uint8_t*)0x7fff001fed9e = t603;
    *(uint8_t*)0x7fff001fed9d = t604;
    *(uint8_t*)0x7fff001fed9c = t605;
    *(uint8_t*)0x7fff001fed9b = t606;
    *(uint8_t*)0x7fff001fed9a = t607;
    *(uint8_t*)0x7fff001fed99 = t608;
    *(uint64_t*)0x7fff001fed98 = v10127;

    // 0x1412ee54b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t609;
    *(uint8_t*)0x7fff001fed26 = t610;
    *(uint8_t*)0x7fff001fed25 = t611;
    *(uint8_t*)0x7fff001fed24 = t612;
    *(uint8_t*)0x7fff001fed23 = t613;
    *(uint8_t*)0x7fff001fed22 = t614;
    *(uint8_t*)0x7fff001fed21 = t615;
    *(uint64_t*)0x7fff001fed20 = v10140;

    // 0x1412ee559: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x3c;
    *(uint8_t*)0x7fff001fed4a = 0xf9;
    *(uint8_t*)0x7fff001fed49 = 0x1b;
    *(uint64_t*)0x7fff001fed48 = v10153;

    // 0x1412ee567: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x5d;
    *(uint8_t*)0x7fff001fed2a = 0x1e;
    *(uint8_t*)0x7fff001fed29 = 0x9a;
    *(uint64_t*)0x7fff001fed28 = v10166;

    // 0x1412ee57c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10181;

    // 0x1412ee5c3: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10242;

    // 0x1412ee635: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xf5;
    *(uint8_t*)0x7fff001fed86 = 0x93;
    *(uint8_t*)0x7fff001fed85 = 0xf2;
    *(uint8_t*)0x7fff001fed84 = 0xce;
    *(uint8_t*)0x7fff001fed83 = 0x6d;
    *(uint8_t*)0x7fff001fed82 = 0xcb;
    *(uint8_t*)0x7fff001fed81 = 0x86;
    *(uint64_t*)0x7fff001fed80 = v10373;

    // 0x1412ee653: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xf;
    *(uint8_t*)0x7fff001fed8e = 0xc3;
    *(uint8_t*)0x7fff001fed8d = 0xa7;
    *(uint8_t*)0x7fff001fed8c = 0xee;
    *(uint8_t*)0x7fff001fed8b = 0xdb;
    *(uint8_t*)0x7fff001fed8a = 0xc9;
    *(uint8_t*)0x7fff001fed89 = 0xc7;
    *(uint64_t*)0x7fff001fed88 = v10413;

    // 0x1412ee673: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10454;

    // 0x1412ee691: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10196;

    // 0x1412ee6c9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x5a;
    *(uint8_t*)0x7fff001fed96 = 0x6d;
    *(uint8_t*)0x7fff001fed95 = 0x48;
    *(uint8_t*)0x7fff001fed94 = 0x8d;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0x8f;
    *(uint8_t*)0x7fff001fed91 = 0x9a;
    *(uint64_t*)0x7fff001fed90 = v10560;

    // 0x1412ee6e0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10584;

    // 0x1412ee713: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x50;
    *(uint8_t*)0x7fff001fed66 = 0x4d;
    *(uint8_t*)0x7fff001fed65 = 0x71;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0x32;
    *(uint8_t*)0x7fff001fed62 = 0x7;
    *(uint8_t*)0x7fff001fed61 = 0x95;
    *(uint64_t*)0x7fff001fed60 = v10655;

    // 0x1412ee7db: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t616;
    *(uint8_t*)0x7fff001feda6 = t617;
    *(uint8_t*)0x7fff001feda5 = t618;
    *(uint8_t*)0x7fff001feda4 = t619;
    *(uint8_t*)0x7fff001feda3 = t620;
    *(uint8_t*)0x7fff001feda2 = t621;
    *(uint8_t*)0x7fff001feda1 = t622;
    *(uint64_t*)0x7fff001feda0 = v10086;

    // 0x1412ee824: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v9356;

    // 0x1412ee83b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11013;

    // 0x1412ee87b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t623;
    *(uint8_t*)0x7fff001fed7e = t624;
    *(uint8_t*)0x7fff001fed7d = t625;
    *(uint8_t*)0x7fff001fed7c = t626;
    *(uint8_t*)0x7fff001fed7b = t627;
    *(uint8_t*)0x7fff001fed7a = t628;
    *(uint8_t*)0x7fff001fed79 = t629;
    *(uint64_t*)0x7fff001fed78 = v11097;

    // 0x1412ee88b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10745;

    // 0x1412ee8a2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11156;

    // 0x1412ee8b6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2c184ec793fd6c7c;

    // 0x1412ee8bc: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x27;
    *(uint8_t*)0x7fff001fedae = 0x77;
    *(uint8_t*)0x7fff001fedad = 0xc5;
    *(uint8_t*)0x7fff001fedac = 0x3;
    *(uint8_t*)0x7fff001fedab = 0xa;
    *(uint8_t*)0x7fff001fedaa = 0x5c;
    *(uint8_t*)0x7fff001feda9 = 0xed;
    *(uint64_t*)0x7fff001feda8 = v9250;

    // 0x1412ee92e: mov dword ptr [rbp - 0x2c], r14d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x1412ee949: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11352;

    // 0x1412ee960: cmp rdi, rcx
    *(bytes<0>*)<sym> = t630;

    // 0x1412ee966: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t631;

    // 0x1412ee995: mov edi, eax
    *(bytes<0>*)<sym> = t631;

    // 0x1412ee9aa: cmp rbx, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x1412ee9b1: mov dword ptr [rbp - 0x24], r9d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t633;
    *(uint32_t*)0x7fff001fee0c = t634;

    // 0x1412ee9ec: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x18;
    *(uint8_t*)0x7fff001ff009 = 0x3;
    *(uint64_t*)0x7fff001ff008 = v11540;

    // 0x1412eea06: cmp r13, rax
    *(bytes<0>*)<sym> = t635;

    // 0x1412eea0c: mov r14d, ecx
    *(bytes<0>*)<sym> = t636;

    // 0x1412eea0f: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t636;

    // 0x1412eea34: mov ecx, r9d
    *(bytes<0>*)<sym> = t634;

    // 0x1412eea37: and ecx, r14d
    *(bytes<0>*)<sym> = t637;

    // 0x1412eea7d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11656;

    // 0x1412eea88: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x92;
    *(uint8_t*)0x7fff001fee26 = 0xd8;
    *(uint8_t*)0x7fff001fee25 = 0xea;
    *(uint8_t*)0x7fff001fee24 = 0x4b;
    *(uint8_t*)0x7fff001fee23 = 0x2;
    *(uint8_t*)0x7fff001fee22 = 0x3e;
    *(uint8_t*)0x7fff001fee21 = 0x3a;
    *(uint64_t*)0x7fff001fee20 = v11763;

    // 0x1412eeb3f: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = 0x92;
    *(uint8_t*)0x7fff001fee46 = 0xd8;
    *(uint8_t*)0x7fff001fee45 = 0xea;
    *(uint8_t*)0x7fff001fee44 = 0x4b;
    *(uint8_t*)0x7fff001fee43 = 0x2;
    *(uint8_t*)0x7fff001fee42 = 0x3e;
    *(uint8_t*)0x7fff001fee41 = 0x3a;
    *(uint64_t*)0x7fff001fee40 = v11763;

    // 0x1412eeb42: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x8;
    *(uint8_t*)0x7fff001fee4e = 0xd7;
    *(uint8_t*)0x7fff001fee4d = 0xae;
    *(uint8_t*)0x7fff001fee4c = 0xe9;
    *(uint8_t*)0x7fff001fee4b = 0x37;
    *(uint8_t*)0x7fff001fee4a = 0xd6;
    *(uint8_t*)0x7fff001fee49 = 0x17;
    *(uint64_t*)0x7fff001fee48 = v11919;

    // 0x1412eeb5c: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t638;
    *(uint8_t*)0x7fff001fee76 = t639;
    *(uint8_t*)0x7fff001fee75 = t640;
    *(uint8_t*)0x7fff001fee74 = t641;
    *(uint8_t*)0x7fff001fee73 = t642;
    *(uint8_t*)0x7fff001fee72 = t643;
    *(uint8_t*)0x7fff001fee71 = t644;
    *(uint64_t*)0x7fff001fee70 = v12021;

    // 0x1412eeb78: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t645;
    *(uint8_t*)0x7fff001fee96 = t646;
    *(uint8_t*)0x7fff001fee95 = t647;
    *(uint8_t*)0x7fff001fee94 = t648;
    *(uint8_t*)0x7fff001fee93 = t649;
    *(uint8_t*)0x7fff001fee92 = t650;
    *(uint8_t*)0x7fff001fee91 = t651;
    *(uint64_t*)0x7fff001fee90 = v12056;

    // 0x1412eebb7: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t652;
    *(uint8_t*)0x7fff001fef2e = t653;
    *(uint8_t*)0x7fff001fef2d = t654;
    *(uint8_t*)0x7fff001fef2c = t655;
    *(uint8_t*)0x7fff001fef2b = t656;
    *(uint8_t*)0x7fff001fef2a = t657;
    *(uint8_t*)0x7fff001fef29 = t658;
    *(uint64_t*)0x7fff001fef28 = v12146;

    // 0x1412eec26: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12266;

    // 0x1412eec55: mov qword ptr [r8 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t659;
    *(uint8_t*)0x7fff001fef96 = t660;
    *(uint8_t*)0x7fff001fef95 = t661;
    *(uint8_t*)0x7fff001fef94 = t662;
    *(uint8_t*)0x7fff001fef93 = t663;
    *(uint8_t*)0x7fff001fef92 = t664;
    *(uint8_t*)0x7fff001fef91 = t665;
    *(uint64_t*)0x7fff001fef90 = v12331;

    // 0x1412eec92: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12405;

    // 0x1412eecc4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12465;

    // 0x1412eeccd: mov edi, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t634;

    // 0x1412eecd2: mov ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t636;

    // 0x1412eecd5: and ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t666;

    // 0x1412eed11: mov edi, r10d
    *(bytes<0>*)<sym> = t667;

    // 0x1412eed17: add edi, r11d
    *(bytes<0>*)<sym> = t668;

    // 0x1412eed35: sub r9d, r15d
    *(bytes<0>*)<sym> = t669;

    // 0x1412eed3c: add r9d, r15d
    *(bytes<0>*)<sym> = t670;

    // 0x1412eed43: sub r10d, r9d
    *(bytes<0>*)<sym> = t671;

    // 0x1412eed8f: mov dword ptr [r11 + 0x198], r14d
    *(uint32_t*)0x7fff001fefd8 = 0x898f94fc;

    // 0x1412eedb4: sub esi, edx
    *(bytes<0>*)<sym> = t672;

    // 0x1412eedbf: mov dword ptr [r11 + 0x19c], esi
    *(uint32_t*)0x7fff001fefdc = 0xde92e5a5;

    // 0x1412eedd8: mov dword ptr [r11 + 0x1a0], r12d
    *(uint32_t*)0x7fff001fefe0 = 0x9d2750a2;

    // 0x1412eede8: mov dword ptr [r11 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x43a46fca;

    // 0x1412eedf2: mov dword ptr [r11 + 0x1a8], r10d
    *(uint8_t*)0x7fff001fefeb = t673;
    *(uint8_t*)0x7fff001fefea = t674;
    *(uint8_t*)0x7fff001fefe9 = t675;
    *(uint32_t*)0x7fff001fefe8 = v12622;

    // 0x1412eedfd: mov dword ptr [r11 + 0x1ac], r15d
    *(uint8_t*)0x7fff001fefef = t676;
    *(uint8_t*)0x7fff001fefee = t677;
    *(uint8_t*)0x7fff001fefed = t678;
    *(uint8_t*)0x7fff001fefec = t679;
    *(uint32_t*)0x7fff001fefec = t680;

    // 0x1403b1cdf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x1403b1ce4;

    // 0x1403b1cec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x1403b1cf0;

    // 0x1401803c2: push r15
    *(uint8_t*)0x7fff001feff7 = t681;
    *(uint8_t*)0x7fff001feff6 = t682;
    *(uint8_t*)0x7fff001feff5 = t683;
    *(uint8_t*)0x7fff001feff4 = t684;
    *(uint8_t*)0x7fff001feff3 = t685;
    *(uint8_t*)0x7fff001feff2 = t686;
    *(uint8_t*)0x7fff001feff1 = t687;
    *(uint64_t*)0x7fff001feff0 = v13203;

    // 0x1401803c4: push r14
    *(uint8_t*)0x7fff001fefef = t688;
    *(uint8_t*)0x7fff001fefee = t689;
    *(uint8_t*)0x7fff001fefed = t690;
    *(uint8_t*)0x7fff001fefec = t691;
    *(uint8_t*)0x7fff001fefeb = t692;
    *(uint8_t*)0x7fff001fefea = t693;
    *(uint8_t*)0x7fff001fefe9 = t694;
    *(uint64_t*)0x7fff001fefe8 = v13179;

    // 0x1401803c6: push rsi
    *(uint8_t*)0x7fff001fefe7 = t695;
    *(uint8_t*)0x7fff001fefe6 = t696;
    *(uint8_t*)0x7fff001fefe5 = t697;
    *(uint8_t*)0x7fff001fefe4 = t698;
    *(uint8_t*)0x7fff001fefe3 = t699;
    *(uint8_t*)0x7fff001fefe2 = t700;
    *(uint8_t*)0x7fff001fefe1 = t701;
    *(uint64_t*)0x7fff001fefe0 = v13187;

    // 0x1401803c7: push rdi
    *(uint8_t*)0x7fff001fefdf = t702;
    *(uint8_t*)0x7fff001fefde = t703;
    *(uint8_t*)0x7fff001fefdd = t704;
    *(uint8_t*)0x7fff001fefdc = t705;
    *(uint8_t*)0x7fff001fefdb = t706;
    *(uint8_t*)0x7fff001fefda = t707;
    *(uint8_t*)0x7fff001fefd9 = t708;
    *(uint64_t*)0x7fff001fefd8 = v13219;

    // 0x1401803c8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t709;
    *(uint8_t*)0x7fff001fefd6 = t710;
    *(uint8_t*)0x7fff001fefd5 = t711;
    *(uint8_t*)0x7fff001fefd4 = t712;
    *(uint8_t*)0x7fff001fefd3 = t713;
    *(uint8_t*)0x7fff001fefd2 = t714;
    *(uint8_t*)0x7fff001fefd1 = t715;
    *(uint64_t*)0x7fff001fefd0 = v13217;

    // 0x140180484: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x18;
    *(uint8_t*)0x7fff001fefa9 = 0x4;
    *(uint64_t*)0x7fff001fefa8 = 0x140180486;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fefa7 = 0x54;
    *(uint8_t*)0x7fff001fefa6 = 0xaa;
    *(uint8_t*)0x7fff001fefa5 = 0x53;
    *(uint8_t*)0x7fff001fefa4 = 0xa;
    *(uint8_t*)0x7fff001fefa3 = 0x3d;
    *(uint8_t*)0x7fff001fefa2 = 0x30;
    *(uint8_t*)0x7fff001fefa1 = 0xd0;
    *(uint64_t*)0x7fff001fefa0 = v13361;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v13348;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef97 = 0x6e;
    *(uint8_t*)0x7fff001fef96 = 0xe;
    *(uint8_t*)0x7fff001fef95 = 0xf6;
    *(uint8_t*)0x7fff001fef94 = 0x51;
    *(uint8_t*)0x7fff001fef93 = 0x5c;
    *(uint8_t*)0x7fff001fef92 = 0x70;
    *(uint8_t*)0x7fff001fef91 = 0x10;
    *(uint64_t*)0x7fff001fef90 = v13419;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0xff;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0xff;
    *(uint8_t*)0x7fff001fef8a = 0xff;
    *(uint8_t*)0x7fff001fef89 = 0xff;
    *(uint64_t*)0x7fff001fef88 = v13426;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x15;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fef57 = 0x6e;
    *(uint8_t*)0x7fff001fef56 = 0xe;
    *(uint8_t*)0x7fff001fef55 = 0xf6;
    *(uint8_t*)0x7fff001fef54 = 0x51;
    *(uint8_t*)0x7fff001fef53 = 0x5c;
    *(uint8_t*)0x7fff001fef52 = 0x70;
    *(uint8_t*)0x7fff001fef51 = 0x10;
    *(uint64_t*)0x7fff001fef50 = v13530;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13567;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef47 = 0x16;
    *(uint8_t*)0x7fff001fef46 = 0xe1;
    *(uint8_t*)0x7fff001fef45 = 0x72;
    *(uint8_t*)0x7fff001fef44 = 0x3a;
    *(uint8_t*)0x7fff001fef43 = 0xc;
    *(uint8_t*)0x7fff001fef42 = 0x47;
    *(uint8_t*)0x7fff001fef41 = 0x6b;
    *(uint64_t*)0x7fff001fef40 = v13580;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
