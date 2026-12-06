# Devirtualized pseudocode — chain driver_14043140e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043140e` |
| seed | `0x299bf561e65806a6` |
| insns_emulated | `4000` |
| expected_insns | `1893` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e059925cd905e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1775 |
| raw mem_writes | 5794 |
| stmts after lifting | 3559 |
| constant-only writes before fold | 2185 |
| constant-only writes after fold  | 2185 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1403 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0x843e059925cd8064
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x843e059925cd9060
```

## CSE common sub-expressions

```
    t1 = (v3925 - v3927)
    t2 = (v3929 + v3918)
    t3 = (v3945 + v3937)
    t4 = (v4655 + v4647)
    t5 = (v6328 ^ v6324)
    t6 = (v6330 * v6324)
    t7 = (v6341 >> 0x3c)
    t8 = (v6350 >> 0x20)
    t9 = (v6352 >> (zext<64>(extract<7:0>(v6343)) & 0x3f))
   t10 = (v6359 ^ v6337)
   t11 = (v6375 ^ v6373)
   t12 = (v6377 * v6373)
   t13 = (v6388 >> 0x3c)
   t14 = (v6397 >> 0x20)
   t15 = (v6399 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
   t16 = (v6366 * v6324)
   t17 = (v6406 ^ v6384)
   t18 = (v6417 * v6373)
   t19 = (v6413 ^ v6424)
   t20 = (v6437 ^ v6435)
   t21 = (v6441 * v6435)
   t22 = (v6452 >> 0x3c)
   t23 = (v6461 >> 0x20)
   t24 = (v6463 >> (zext<64>(extract<7:0>(v6454)) & 0x3f))
   t25 = (v6477 ^ v6428)
   t26 = (v6470 ^ v6448)
   t27 = (v6486 * v6435)
   t28 = (v6493 ^ v6424)
   t29 = (v6504 ^ v6497)
   t30 = (v6506 | v6479)
   t31 = (v6522 ^ v6520)
   t32 = (v6524 * v6520)
   t33 = (v6535 >> 0x3c)
   t34 = (v6544 >> 0x20)
   t35 = (v6546 >> (zext<64>(extract<7:0>(v6537)) & 0x3f))
   t36 = (v6553 ^ v6531)
   t37 = (v6560 * v6520)
   t38 = (v6567 ^ v6424)
   t39 = (v6578 ^ v6571)
   t40 = (v6580 | v6513)
   t41 = concat(0x0, ((v6599 == 0) ? 0x1 : 0x0))
   t42 = (v6609 ^ v6605)
   t43 = (v6611 * v6605)
   t44 = (v6622 >> 0x3c)
   t45 = (v6631 >> 0x20)
   t46 = (v6633 >> (zext<64>(extract<7:0>(v6624)) & 0x3f))
   t47 = zext<?>(v6647)
   t48 = (v6640 ^ v6618)
   t49 = (v6668 * v6605)
   t50 = (v6681 ^ v6679)
   t51 = (v6685 * v6679)
   t52 = (v6696 >> 0x3c)
   t53 = (v6705 >> 0x20)
   t54 = (v6707 >> (zext<64>(extract<7:0>(v6698)) & 0x3f))
   t55 = (v6714 ^ v6692)
   t56 = (v6721 * v6679)
   t57 = (v6675 ^ v6728)
   t58 = (v6739 ^ v6732)
   t59 = (v6607 ^ v6748)
   t60 = (v6750 * v6748)
   t61 = (v6761 >> 0x3c)
   t62 = (v6770 >> 0x20)
   t63 = (v6772 >> (zext<64>(extract<7:0>(v6763)) & 0x3f))
   t64 = (v6779 ^ v6757)
   t65 = (v6786 * v6748)
   t66 = (v6793 ^ v6728)
   t67 = (v6806 ^ v6804)
   t68 = (v6810 * v6804)
   t69 = (v6821 >> 0x3c)
   t70 = (v6830 >> 0x20)
   t71 = (v6832 >> (zext<64>(extract<7:0>(v6823)) & 0x3f))
   t72 = (v6846 ^ v6797)
   t73 = (v6848 | v6741)
   t74 = (v6839 ^ v6817)
   t75 = (v6862 * v6804)
   t76 = (v6869 ^ v6728)
   t77 = (v6880 ^ v6873)
   t78 = (v6882 | v6855)
   t79 = concat(0x0, ((v6983 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v6989)
   t81 = (v7012 ^ v7010)
   t82 = (v7014 * v7010)
   t83 = (v7025 >> 0x3c)
   t84 = (v7034 >> 0x20)
   t85 = (v7036 >> (zext<64>(extract<7:0>(v7027)) & 0x3f))
   t86 = (v7043 ^ v7021)
   t87 = (v7050 * v7010)
   t88 = (v7057 ^ v6728)
   t89 = (v7061 - v7068)
   t90 = (v7118 + v7070)
   t91 = (v7120 * v6997)
   t92 = (v7068 + v7190)
   t93 = (v7493 - v7485)
   t94 = (v7458 - v7485)
   t95 = (v7523 + v7515)
   t96 = (v7901 - v7893)
   t97 = (v7190 + v6961)
   t98 = (v7977 - v7969)
   t99 = (v8061 + v8053)
  t100 = (v7969 + v4194)
  t101 = (v8095 + v8087)
  t102 = zext<?>(v8405)
  t103 = zext<?>(v8436)
  t104 = zext<?>(v8446)
  t105 = zext<?>(v8454)
  t106 = zext<?>(v8464)
  t107 = concat(0x0, (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v8489)
  t109 = zext<?>(v8494)
  t110 = concat(0x0, (((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v8519)
  t112 = zext<?>(v8522)
  t113 = zext<?>(v8533)
  t114 = zext<?>(v8541)
  t115 = zext<?>(v8549)
  t116 = zext<?>(v8559)
  t117 = concat(extract<63:8>(v8455), ((v8572 == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0)))
  t119 = concat(extract<63:8>(v8455), (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v8612)
  t121 = concat(extract<63:8>(v8613), (extract<7:0>((v8560 + v8610)) + ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0))))
  t122 = concat(0x0, ((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) | (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0)))
  t123 = concat(extract<63:8>(v8613), ((extract<7:0>((v8560 + v8610)) + ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0))) + ((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) | (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0))))
  t124 = concat(extract<63:8>(v8613), (((extract<7:0>((v8560 + v8610)) + ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0))) + ((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) | (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0))) + 0x2))
  t125 = zext<?>(v8647)
  t126 = zext<?>(v8650)
  t127 = zext<?>(v8660)
  t128 = zext<?>(v8710)
  t129 = (v8806 * v8804)
  t130 = zext<?>(v8828)
  t131 = zext<?>(v8831)
  t132 = zext<?>(v8857)
  t133 = concat(0x0, (((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v8911)
  t135 = zext<?>(v8920)
  t136 = zext<?>(v8929)
  t137 = zext<?>(v8937)
  t138 = zext<?>(v8945)
  t139 = concat(0x0, (0x3 + extract<7:0>(v8559)))
  t140 = concat(0x7fff001fec, (((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0))
  t141 = concat(0x7f, ((v8983 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v8983 == 1) ? 0x1 : 0x0)))
  t143 = concat(0x0, (((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v8983 == 1) ? 0x1 : 0x0)) | (((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, ((((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v8983 == 1) ? 0x1 : 0x0)) | (((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v8559))))
  t145 = zext<?>(v9011)
  t146 = zext<?>(v9020)
  t147 = zext<?>(v9023)
  t148 = zext<?>(v9031)
  t149 = (v9032 * v8804)
  t150 = (v9043 * v8711)
  t151 = (v9039 + v9045)
  t152 = (v9049 * v6648)
  t153 = (v8808 + v9057)
  t154 = (v9045 - v9057)
  t155 = (v9069 + v9131)
  t156 = (v9131 & v9135)
  t157 = (v9148 + v9144)
  t158 = (v9158 + v9069)
  t159 = (v9150 + v9069)
  t160 = (v9061 + v9184)
  t161 = (v9133 - v9184)
  t162 = (v9160 - v9184)
  t163 = (v9168 - v9184)
  t164 = (v9222 * v9196)
  t165 = (v9204 - v9229)
  t166 = (v9212 - v9229)
  t167 = (v9188 + v9253)
  t168 = (v9196 - v9253)
  t169 = (v9762 * v9768)
  t170 = (v9770 + v9758)
  t171 = (v9774 * v6648)
  t172 = (v9764 + v9782)
  t173 = (v9758 - v9782)
  t174 = (v9794 + v9815)
  t175 = (v9786 + v9819)
  t176 = (v9831 * v9768)
  t177 = (v9794 + v9768)
  t178 = (v9837 - v9819)
  t179 = (v9847 * v9849)
  t180 = (v9833 + v9794)
  t181 = (v9855 - v9819)
  t182 = (v9863 - v9851)
  t183 = (v9823 + v9883)
  t184 = (v9925 + v9794)
  t185 = (v9981 + v9794)
  t186 = (v9933 - v9819)
  t187 = (v9988 - v9819)
  t188 = (v9996 - v9851)
  t189 = (v10004 - v9851)
  t190 = (v9839 - v9883)
  t191 = (v10228 + v9815)
  t192 = (v10230 + v10224)
  t193 = (v10248 + v10256)
  t194 = (v10288 - v10281)
  t195 = (v10298 + v10290)
  t196 = (v10359 + v10353)
  t197 = (v10404 * v10417)
  t198 = (v10415 + v10425)
  t199 = -(v10429)
  t200 = (v10417 - v10457)
  t201 = (v10641 * v10643)
  t202 = (v10655 * v10649)
  t203 = (v10657 + v10645)
  t204 = (v10649 * v10639)
  t205 = (v10653 * v10643)
  t206 = (v10677 * v10643)
  t207 = (v10683 + v10669)
  t208 = (v10679 + v10669)
  t209 = (v11594 * v11596)
  t210 = (v11586 + v11596)
  t211 = (v11596 & v11604)
  t212 = (v11632 + v11606)
  t213 = (v11598 + v11586)
  t214 = (v11634 + v11586)
  t215 = (v11602 - v11702)
  t216 = (v11714 * v6990)
  t217 = (v11652 - v11702)
  t218 = (v11720 - v11716)
  t219 = (v11686 - v11702)
  t220 = (v11740 - v11716)
  t221 = (v11764 - v11716)
  t222 = (v11706 - v11788)
  t223 = (v12260 * v6990)
  t224 = (v12254 - v12268)
  t225 = (v12280 + v12272)
  t226 = (v12302 + v12294)
  t227 = (v12324 + v12316)
  t228 = (v12348 + v12346)
  t229 = (v12362 + v12268)
  t230 = (v12410 + v12402)
  t231 = (v12412 + v8129)
  t232 = extract<63:56>(v2048)
  t233 = extract<55:48>(v2048)
  t234 = extract<47:40>(v2048)
  t235 = extract<39:32>(v2048)
  t236 = extract<31:24>(v2048)
  t237 = extract<23:16>(v2048)
  t238 = extract<15:8>(v2048)
  t239 = extract<63:56>(v2050)
  t240 = extract<55:48>(v2050)
  t241 = extract<47:40>(v2050)
  t242 = extract<39:32>(v2050)
  t243 = extract<31:24>(v2050)
  t244 = extract<23:16>(v2050)
  t245 = extract<15:8>(v2050)
  t246 = extract<63:56>(v2054)
  t247 = extract<55:48>(v2054)
  t248 = extract<47:40>(v2054)
  t249 = extract<39:32>(v2054)
  t250 = extract<31:24>(v2054)
  t251 = extract<23:16>(v2054)
  t252 = extract<15:8>(v2054)
  t253 = extract<63:56>(v2058)
  t254 = extract<55:48>(v2058)
  t255 = extract<47:40>(v2058)
  t256 = extract<39:32>(v2058)
  t257 = extract<31:24>(v2058)
  t258 = extract<23:16>(v2058)
  t259 = extract<15:8>(v2058)
  t260 = extract<63:56>(v2056)
  t261 = extract<55:48>(v2056)
  t262 = extract<47:40>(v2056)
  t263 = extract<39:32>(v2056)
  t264 = extract<31:24>(v2056)
  t265 = extract<23:16>(v2056)
  t266 = extract<15:8>(v2056)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2053)
  t275 = extract<55:48>(v2053)
  t276 = extract<47:40>(v2053)
  t277 = extract<39:32>(v2053)
  t278 = extract<31:24>(v2053)
  t279 = extract<23:16>(v2053)
  t280 = extract<15:8>(v2053)
  t281 = extract<63:56>(v2055)
  t282 = extract<55:48>(v2055)
  t283 = extract<47:40>(v2055)
  t284 = extract<39:32>(v2055)
  t285 = extract<31:24>(v2055)
  t286 = extract<23:16>(v2055)
  t287 = extract<15:8>(v2055)
  t288 = extract<63:56>(v2057)
  t289 = extract<55:48>(v2057)
  t290 = extract<47:40>(v2057)
  t291 = extract<39:32>(v2057)
  t292 = extract<31:24>(v2057)
  t293 = extract<23:16>(v2057)
  t294 = extract<15:8>(v2057)
  t295 = extract<63:56>(v2403)
  t296 = extract<55:48>(v2403)
  t297 = extract<47:40>(v2403)
  t298 = extract<39:32>(v2403)
  t299 = extract<31:24>(v2403)
  t300 = extract<23:16>(v2403)
  t301 = extract<15:8>(v2403)
  t302 = extract<63:56>(v2059)
  t303 = extract<55:48>(v2059)
  t304 = extract<47:40>(v2059)
  t305 = extract<39:32>(v2059)
  t306 = extract<31:24>(v2059)
  t307 = extract<23:16>(v2059)
  t308 = extract<15:8>(v2059)
  t309 = extract<63:56>(v2049)
  t310 = extract<55:48>(v2049)
  t311 = extract<47:40>(v2049)
  t312 = extract<39:32>(v2049)
  t313 = extract<31:24>(v2049)
  t314 = extract<23:16>(v2049)
  t315 = extract<15:8>(v2049)
  t316 = extract<63:56>(v4207)
  t317 = extract<55:48>(v4207)
  t318 = extract<47:40>(v4207)
  t319 = extract<39:32>(v4207)
  t320 = extract<31:24>(v4207)
  t321 = extract<23:16>(v4207)
  t322 = extract<15:8>(v4207)
  t323 = extract<63:56>(v4246)
  t324 = extract<55:48>(v4246)
  t325 = extract<47:40>(v4246)
  t326 = extract<39:32>(v4246)
  t327 = extract<31:24>(v4246)
  t328 = extract<23:16>(v4246)
  t329 = extract<15:8>(v4246)
  t330 = extract<63:56>(v4272)
  t331 = extract<55:48>(v4272)
  t332 = extract<47:40>(v4272)
  t333 = extract<39:32>(v4272)
  t334 = extract<31:24>(v4272)
  t335 = extract<23:16>(v4272)
  t336 = extract<15:8>(v4272)
  t337 = extract<63:56>(v4285)
  t338 = extract<55:48>(v4285)
  t339 = extract<47:40>(v4285)
  t340 = extract<39:32>(v4285)
  t341 = extract<31:24>(v4285)
  t342 = extract<23:16>(v4285)
  t343 = extract<15:8>(v4285)
  t344 = extract<63:56>(v4311)
  t345 = extract<55:48>(v4311)
  t346 = extract<47:40>(v4311)
  t347 = extract<39:32>(v4311)
  t348 = extract<31:24>(v4311)
  t349 = extract<23:16>(v4311)
  t350 = extract<15:8>(v4311)
  t351 = extract<63:56>(v4350)
  t352 = extract<55:48>(v4350)
  t353 = extract<47:40>(v4350)
  t354 = extract<39:32>(v4350)
  t355 = extract<31:24>(v4350)
  t356 = extract<23:16>(v4350)
  t357 = extract<15:8>(v4350)
  t358 = extract<63:56>(v4363)
  t359 = extract<55:48>(v4363)
  t360 = extract<47:40>(v4363)
  t361 = extract<39:32>(v4363)
  t362 = extract<31:24>(v4363)
  t363 = extract<23:16>(v4363)
  t364 = extract<15:8>(v4363)
  t365 = extract<63:56>(v4402)
  t366 = extract<55:48>(v4402)
  t367 = extract<47:40>(v4402)
  t368 = extract<39:32>(v4402)
  t369 = extract<31:24>(v4402)
  t370 = extract<23:16>(v4402)
  t371 = extract<15:8>(v4402)
  t372 = (extract<31:0>(v6603) & 0x1)
  t373 = extract<63:56>(v6648)
  t374 = extract<55:48>(v6648)
  t375 = extract<47:40>(v6648)
  t376 = extract<39:32>(v6648)
  t377 = extract<31:24>(v6647)
  t378 = extract<23:16>(v6647)
  t379 = extract<15:8>(v6647)
  t380 = (extract<31:0>(v6987) & 0x1)
  t381 = extract<63:56>(v6990)
  t382 = extract<55:48>(v6990)
  t383 = extract<47:40>(v6990)
  t384 = extract<39:32>(v6990)
  t385 = extract<31:24>(v6989)
  t386 = extract<23:16>(v6989)
  t387 = extract<15:8>(v6989)
  t388 = extract<63:56>(v8129)
  t389 = extract<55:48>(v8129)
  t390 = extract<47:40>(v8129)
  t391 = extract<39:32>(v8129)
  t392 = extract<31:24>(v8129)
  t393 = extract<23:16>(v8129)
  t394 = extract<15:8>(v8129)
  t395 = (extract<31:0>(v4207) * 0xa598f417)
  t396 = (v8405 & 0x7fff)
  t397 = (v8405 - 0x1)
  t398 = (v8446 & 0x7fff)
  t399 = (v8405 >> 0xf)
  t400 = -(extract<15:0>(v8436))
  t401 = extract<31:0>((v8487 + v8465))
  t402 = (v8489 & 0x7fff)
  t403 = (extract<15:0>(v8436) - extract<15:0>(v8454))
  t404 = extract<31:0>((v8517 + v8434))
  t405 = (v8519 + v8489)
  t406 = (v8522 << 0xf)
  t407 = (v8533 | v8454)
  t408 = (v8522 & 0x7fff)
  t409 = (v8405 >> 0x1e)
  t410 = (extract<15:0>(v8494) - extract<15:0>(v8549))
  t411 = extract<31:0>((v8560 + v8610))
  t412 = (((extract<7:0>((v8560 + v8610)) + ((((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0) & ((v8572 == 1) ? 0x1 : 0x0))) + ((((~(v8511) & ~(v8515)) == 1) ? 0x1 : 0x0) | (((~(v8585) & ~(v8589)) == 1) ? 0x1 : 0x0))) + 0x2)
  t413 = zext<?>(v8646)
  t414 = (v8647 << 0x1e)
  t415 = (v8541 & 0x3fffffff)
  t416 = (v8660 | v8650)
  t417 = extract<31:0>((v8821 + v8406))
  t418 = (v8828 + 0x2f6d0af1)
  t419 = (v8831 & 0x7fff)
  t420 = (0x7fff - extract<15:0>(v8857))
  t421 = (v8464 + extract<31:0>(v8898))
  t422 = (0x1ffff + v8911)
  t423 = (0x7fff & v8920)
  t424 = (v8920 << 0xf)
  t425 = (v8937 | v8857)
  t426 = (0x7fff - extract<15:0>(v8929))
  t427 = (v8911 & 0x7fff)
  t428 = (v8945 & 0x3fffffff)
  t429 = ((((((~(v8892) & ~(v8896)) == 1) ? 0x1 : 0x0) & ((v8983 == 1) ? 0x1 : 0x0)) | (((~(v8970) & ~(v8974)) == 1) ? 0x1 : 0x0)) + (0x3 + extract<7:0>(v8559)))
  t430 = zext<?>(v9019)
  t431 = (v9020 << 0x1e)
  t432 = (v9011 | v9023)
  t433 = extract<63:56>(v9309)
  t434 = extract<55:48>(v9309)
  t435 = extract<47:40>(v9309)
  t436 = extract<39:32>(v9309)
  t437 = extract<31:24>(v9309)
  t438 = extract<23:16>(v9309)
  t439 = extract<15:8>(v9309)
  t440 = extract<63:56>(v10110)
  t441 = extract<55:48>(v10110)
  t442 = extract<47:40>(v10110)
  t443 = extract<39:32>(v10110)
  t444 = extract<31:24>(v10110)
  t445 = extract<23:16>(v10110)
  t446 = extract<15:8>(v10110)
  t447 = extract<63:56>(v10201)
  t448 = extract<55:48>(v10201)
  t449 = extract<47:40>(v10201)
  t450 = extract<39:32>(v10201)
  t451 = extract<31:24>(v10201)
  t452 = extract<23:16>(v10201)
  t453 = extract<15:8>(v10201)
  t454 = extract<63:56>(v10260)
  t455 = extract<55:48>(v10260)
  t456 = extract<47:40>(v10260)
  t457 = extract<39:32>(v10260)
  t458 = extract<31:24>(v10260)
  t459 = extract<23:16>(v10260)
  t460 = extract<15:8>(v10260)
  t461 = extract<63:56>(v10367)
  t462 = extract<55:48>(v10367)
  t463 = extract<47:40>(v10367)
  t464 = extract<39:32>(v10367)
  t465 = extract<31:24>(v10367)
  t466 = extract<23:16>(v10367)
  t467 = extract<15:8>(v10367)
  t468 = extract<63:56>(v10731)
  t469 = extract<55:48>(v10731)
  t470 = extract<47:40>(v10731)
  t471 = extract<39:32>(v10731)
  t472 = extract<31:24>(v10731)
  t473 = extract<23:16>(v10731)
  t474 = extract<15:8>(v10731)
  t475 = extract<63:56>(v10766)
  t476 = extract<55:48>(v10766)
  t477 = extract<47:40>(v10766)
  t478 = extract<39:32>(v10766)
  t479 = extract<31:24>(v10766)
  t480 = extract<23:16>(v10766)
  t481 = extract<15:8>(v10766)
  t482 = extract<63:56>(v11316)
  t483 = extract<55:48>(v11316)
  t484 = extract<47:40>(v11316)
  t485 = extract<39:32>(v11316)
  t486 = extract<31:24>(v11316)
  t487 = extract<23:16>(v11316)
  t488 = extract<15:8>(v11316)
  t489 = extract<63:56>(v11329)
  t490 = extract<55:48>(v11329)
  t491 = extract<47:40>(v11329)
  t492 = extract<39:32>(v11329)
  t493 = extract<31:24>(v11329)
  t494 = extract<23:16>(v11329)
  t495 = extract<15:8>(v11329)
  t496 = extract<63:56>(v11368)
  t497 = extract<55:48>(v11368)
  t498 = extract<47:40>(v11368)
  t499 = extract<39:32>(v11368)
  t500 = extract<31:24>(v11368)
  t501 = extract<23:16>(v11368)
  t502 = extract<15:8>(v11368)
  t503 = extract<63:56>(v11381)
  t504 = extract<55:48>(v11381)
  t505 = extract<47:40>(v11381)
  t506 = extract<39:32>(v11381)
  t507 = extract<31:24>(v11381)
  t508 = extract<23:16>(v11381)
  t509 = extract<15:8>(v11381)
  t510 = extract<63:56>(v11394)
  t511 = extract<55:48>(v11394)
  t512 = extract<47:40>(v11394)
  t513 = extract<39:32>(v11394)
  t514 = extract<31:24>(v11394)
  t515 = extract<23:16>(v11394)
  t516 = extract<15:8>(v11394)
  t517 = extract<63:56>(v11407)
  t518 = extract<55:48>(v11407)
  t519 = extract<47:40>(v11407)
  t520 = extract<39:32>(v11407)
  t521 = extract<31:24>(v11407)
  t522 = extract<23:16>(v11407)
  t523 = extract<15:8>(v11407)
  t524 = extract<63:56>(v10569)
  t525 = extract<55:48>(v10569)
  t526 = extract<47:40>(v10569)
  t527 = extract<39:32>(v10569)
  t528 = extract<31:24>(v10569)
  t529 = extract<23:16>(v10569)
  t530 = extract<15:8>(v10569)
  t531 = extract<63:56>(v11457)
  t532 = extract<55:48>(v11457)
  t533 = extract<47:40>(v11457)
  t534 = extract<39:32>(v11457)
  t535 = extract<31:24>(v11457)
  t536 = extract<23:16>(v11457)
  t537 = extract<15:8>(v11457)
  t538 = extract<63:56>(v11470)
  t539 = extract<55:48>(v11470)
  t540 = extract<47:40>(v11470)
  t541 = extract<39:32>(v11470)
  t542 = extract<31:24>(v11470)
  t543 = extract<23:16>(v11470)
  t544 = extract<15:8>(v11470)
  t545 = extract<63:56>(v11884)
  t546 = extract<55:48>(v11884)
  t547 = extract<47:40>(v11884)
  t548 = extract<39:32>(v11884)
  t549 = extract<31:24>(v11884)
  t550 = extract<23:16>(v11884)
  t551 = extract<15:8>(v11884)
  t552 = extract<7:0>(v12488)
  t553 = (0x2 * extract<7:0>(v12488))
  t554 = (0x3 * extract<7:0>(v12488))
  t555 = (0x4 * extract<7:0>(v12488))
  t556 = (0x5 * extract<7:0>(v12488))
  t557 = (0x6 * extract<7:0>(v12488))
  t558 = (0x7 * extract<7:0>(v12488))
  t559 = (0x8 * extract<7:0>(v12488))
  t560 = (0x9 * extract<7:0>(v12488))
  t561 = (0xa * extract<7:0>(v12488))
  t562 = (0xb * extract<7:0>(v12488))
  t563 = (0xc * extract<7:0>(v12488))
  t564 = (0xd * extract<7:0>(v12488))
  t565 = (0xe * extract<7:0>(v12488))
  t566 = (0xf * extract<7:0>(v12488))
  t567 = (0x10 * extract<7:0>(v12488))
  t568 = (0x11 * extract<7:0>(v12488))
  t569 = (0x12 * extract<7:0>(v12488))
  t570 = (0x13 * extract<7:0>(v12488))
  t571 = (0x14 * extract<7:0>(v12488))
  t572 = (0x15 * extract<7:0>(v12488))
  t573 = (0x16 * extract<7:0>(v12488))
  t574 = (0x17 * extract<7:0>(v12488))
  t575 = (0x18 * extract<7:0>(v12488))
  t576 = (0x19 * extract<7:0>(v12488))
  t577 = (0x1a * extract<7:0>(v12488))
  t578 = (0x1b * extract<7:0>(v12488))
  t579 = (0x1c * extract<7:0>(v12488))
  t580 = (0x1d * extract<7:0>(v12488))
  t581 = (0x1e * extract<7:0>(v12488))
  t582 = (0x1f * extract<7:0>(v12488))
  t583 = (0x20 * extract<7:0>(v12488))
  t584 = (0x21 * extract<7:0>(v12488))
  t585 = (0x22 * extract<7:0>(v12488))
  t586 = (0x23 * extract<7:0>(v12488))
  t587 = (0x24 * extract<7:0>(v12488))
  t588 = (0x25 * extract<7:0>(v12488))
  t589 = (0x26 * extract<7:0>(v12488))
  t590 = (0x27 * extract<7:0>(v12488))
  t591 = (0x28 * extract<7:0>(v12488))
  t592 = (0x29 * extract<7:0>(v12488))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14103cabe: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14099263f: mov rbp, rsp
    rbp = v2770;

    // 0x140992649: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140992651: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140992688: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1409926ae: mov rsi, rcx
    rsi = v2869;

    // 0x1409926b1: mov rbx, rcx
    rbx = v2869;

    // 0x1409926c1: mov r8, r15
    r8 = v2856;

    // 0x1409926c4: xor r8, rdi
    r8 = v2900;

    // 0x1409926cb: mov rcx, r8
    rcx = v2911;

    // 0x1409926d2: mov r9, r8
    r9 = v2911;

    // 0x1409926fa: mov r8, r15
    r8 = v2856;

    // 0x1409926fd: xor r8, rdi
    r8 = v2961;

    // 0x140992704: mov rcx, r8
    rcx = v2972;

    // 0x14099270b: mov rsi, r8
    rsi = v2972;

    // 0x14099271f: mov r11, r9
    r11 = v2957;

    // 0x14099272c: mov r8, r15
    r8 = v2856;

    // 0x14099272f: xor r8, rdi
    r8 = v3021;

    // 0x140992736: mov rcx, r8
    rcx = v3032;

    // 0x14099273d: mov r9, r8
    r9 = v3032;

    // 0x140992779: mov rdi, r10
    rdi = v2792;

    // 0x14099277f: mov r10, rdi
    r10 = v3112;

    // 0x140992784: or rsi, rcx
    rsi = v3063;

    // 0x14099279e: mov rdi, r15
    rdi = v2856;

    // 0x1409927a1: xor rdi, rsi
    rdi = v3147;

    // 0x1409927a8: mov rcx, rdi
    rcx = v3158;

    // 0x1409927af: mov r8, rdi
    r8 = v3158;

    // 0x1409927f1: imul rdx, rax
    rdx = v2942;

    // 0x1409927f5: mov rsi, rax
    rsi = v3251;

    // 0x140992808: mov rcx, rbx
    rcx = v2890;

    // 0x14099281e: mov rdi, r10
    rdi = v3120;

    // 0x14099282e: imul rdx, rsi
    rdx = v3293;

    // 0x140992842: mov rdx, rbx
    rdx = v2890;

    // 0x140992845: mov rcx, rbx
    rcx = v2890;

    // 0x14099286c: imul rbx, rsi
    rbx = v3356;

    // 0x140992883: mov rcx, rdx
    rcx = v3342;

    // 0x140992886: mov r8, rdx
    r8 = v3342;

    // 0x1409928b5: imul rdx, rsi
    rdx = v3439;

    // 0x1409928bc: mov r9, rcx
    r9 = v3491;

    // 0x1409928cc: mov rcx, r8
    rcx = v3416;

    // 0x1409928e2: mov r11, r12
    r11 = v2673;

    // 0x1409928f9: imul rdx, rsi
    rdx = v3522;

    // 0x140992900: mov rax, qword ptr [rbp - 0x20]
    rax = v2843;

    // 0x14099293e: mov rsi, r15
    rsi = v2856;

    // 0x14099295d: or rcx, rax
    rcx = v3643;

    // 0x140992962: mov rax, r15
    rax = v2856;

    // 0x140992986: or rcx, rax
    rcx = v3765;

    // 0x1409929be: imul r8, rdx
    r8 = v3836;

    // 0x140992a01: mov rsi, qword ptr [r11 + 0x100]
    rsi = v2055;

    // 0x140992a0f: sub rsi, rax
    rsi = t1;

    // 0x140992a12: add rsi, rcx
    rsi = t2;

    // 0x140992a1f: add r11, rsi
    r11 = t3;

    // 0x140992a37: mov rax, rdi
    rax = v3955;

    // 0x140992a3a: xor rax, r9
    rax = v3968;

    // 0x140992a41: mov rcx, rax
    rcx = v3979;

    // 0x140992a48: mov r13, rax
    r13 = v3979;

    // 0x140992a5f: mov rax, rdi
    rax = v3955;

    // 0x140992a62: xor rax, rsi
    rax = v4015;

    // 0x140992a69: mov rcx, rax
    rcx = v4026;

    // 0x140992a70: mov rdx, rax
    rdx = v4026;

    // 0x140992aae: mov rsi, rdi
    rsi = v3955;

    // 0x140992ab1: xor rsi, rax
    rsi = v4093;

    // 0x140992ab8: mov rcx, rsi
    rcx = v4115;

    // 0x140992abf: mov r9, rsi
    r9 = v4115;

    // 0x140992ae9: mov rax, qword ptr [rbp - 0x118]
    rax = v2673;

    // 0x140992af7: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x140992b01: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140992b22: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x140992b38: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x140992b43: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140992b51: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x140992b5f: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x140992b89: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x140992b97: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x140992bc1: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x140992bfc: mov r14, rax
    r14 = v4441;

    // 0x140992c03: mov r10, rsi
    r10 = v4483;

    // 0x140992c17: mov rsi, rdi
    rsi = v3955;

    // 0x140992c1a: xor rsi, rax
    rsi = v4498;

    // 0x140992c21: mov rcx, rsi
    rcx = v4509;

    // 0x140992c28: mov r9, rsi
    r9 = v4509;

    // 0x140992c37: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3587;

    // 0x140992c7a: imul r11, rax
    r11 = v3947;

    // 0x140992c85: mov rax, r14
    rax = v4651;

    // 0x140992c8b: add rax, r11
    rax = t4;

    // 0x140992c98: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2794;

    // 0x140992c9f: mov r11, qword ptr [rbp - 0x60]
    r11 = v3342;

    // 0x140992ca3: mov rsi, r11
    rsi = v4682;

    // 0x140992cb6: mov r10, qword ptr [rbp - 0x98]
    r10 = v2792;

    // 0x140992cbd: mov rsi, r10
    rsi = v4704;

    // 0x140992cc6: mov r13, qword ptr [rbp - 0x50]
    r13 = v3262;

    // 0x140992cca: imul rdi, r13
    rdi = v4696;

    // 0x140992cd1: mov r15, qword ptr [rbp - 0x38]
    r15 = v3903;

    // 0x140992cd9: add r8, rax
    r8 = v3848;

    // 0x140992cdc: sub rsi, rax
    rsi = v4730;

    // 0x140992cf1: mov rdx, qword ptr [rax + r8]
    rdx = v2856;

    // 0x140992d06: mov rcx, rdx
    rcx = v4774;

    // 0x140992d09: mov rdi, rdx
    rdi = v4774;

    // 0x140992d20: or rsi, rcx
    rsi = v4789;

    // 0x140992d26: mov rcx, rdi
    rcx = v4798;

    // 0x140992d43: or rsi, rcx
    rsi = v4889;

    // 0x140992d46: mov r8, rsi
    r8 = v4896;

    // 0x140992d57: mov rsi, rdi
    rsi = v4798;

    // 0x140992d5a: mov r9, rdi
    r9 = v4798;

    // 0x140992d5d: xor rsi, rdx
    rsi = v4916;

    // 0x140992d64: mov rcx, rsi
    rcx = v4929;

    // 0x140992d6b: mov rax, rsi
    rax = v4929;

    // 0x140992d82: xor rdi, rsi
    rdi = v4965;

    // 0x140992d89: mov rcx, rdi
    rcx = v4974;

    // 0x140992d90: mov r12, rdi
    r12 = v4974;

    // 0x140992db2: mov rsi, r9
    rsi = v4920;

    // 0x140992db9: xor rsi, rdx
    rsi = v5025;

    // 0x140992dc0: mov rcx, rsi
    rcx = v5047;

    // 0x140992dc7: mov rdi, rsi
    rdi = v5047;

    // 0x140992dfc: mov rax, r14
    rax = v4651;

    // 0x140992e04: or rsi, rcx
    rsi = v5078;

    // 0x140992e14: mov rdi, r9
    rdi = v4920;

    // 0x140992e17: xor rdi, rsi
    rdi = v5149;

    // 0x140992e1e: mov rcx, rdi
    rcx = v5160;

    // 0x140992e25: mov r8, rdi
    r8 = v5160;

    // 0x140992e54: imul rcx, rax
    rcx = v5125;

    // 0x140992e66: mov r8, rbx
    r8 = v4673;

    // 0x140992e6c: mov r9, r11
    r9 = v4682;

    // 0x140992e6f: mov rcx, r11
    rcx = v4682;

    // 0x140992e82: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3309;

    // 0x140992e96: mov rsi, r13
    rsi = v4724;

    // 0x140992e99: imul rdx, r13
    rdx = v5279;

    // 0x140992ea0: mov r13, rcx
    r13 = v5313;

    // 0x140992eb0: mov rcx, r11
    rcx = v4682;

    // 0x140992ed3: imul rdx, rsi
    rdx = v5344;

    // 0x140992ed7: mov rdi, rsi
    rdi = v5307;

    // 0x140992efa: mov rcx, r10
    rcx = v4704;

    // 0x140992efd: mov rsi, r14
    rsi = v4651;

    // 0x140992f20: mov r10, qword ptr [rbp - 0x28]
    r10 = v3821;

    // 0x140992f24: imul rax, r10
    rax = v5403;

    // 0x140992f2f: mov rdx, rsi
    rdx = v5413;

    // 0x140992f38: imul rcx, qword ptr [rbp - 0x18]
    rcx = v5442;

    // 0x140992f60: imul rsi, rdi
    rsi = v5507;

    // 0x140992f71: add rax, rcx
    rax = v5543;

    // 0x140992f7b: sub rdx, rcx
    rdx = v5535;

    // 0x140992f8b: mov rsi, rax
    rsi = v5584;

    // 0x140992f8e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2856;

    // 0x140992f95: mov r11, r15
    r11 = v5594;

    // 0x140992fa6: mov rax, r11
    rax = v5598;

    // 0x140992fac: mov rcx, rax
    rcx = v5609;

    // 0x140992fbd: imul r14, r10
    r14 = v5636;

    // 0x140992fc8: mov r9, qword ptr [rbp - 0x20]
    r9 = v2843;

    // 0x140992fe5: mov r11, r8
    r11 = v5256;

    // 0x14099301f: mov rsi, rdx
    rsi = v5744;

    // 0x140993022: add rax, rcx
    rax = v5614;

    // 0x14099304c: mov r10, rax
    r10 = v5750;

    // 0x140993053: mov rcx, rax
    rcx = v5750;

    // 0x140993095: mov r15, rax
    r15 = v5750;

    // 0x140993130: mov rax, qword ptr [rbp - 0x158]
    rax = v4298;

    // 0x140993159: sub rdx, rcx
    rdx = v6201;

    // 0x140993169: lea rax, [rcx + r13]
    rax = v6137;

    // 0x140993177: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4920;

    // 0x14099317b: xor rsi, rdx
    rsi = v6233;

    // 0x140993182: mov rcx, rsi
    rcx = v6244;

    // 0x140993189: mov rdi, rsi
    rdi = v6244;

    // 0x140993197: add r8, rax
    r8 = v6231;

    // 0x1409931c6: mov r8, qword ptr [rbp - 0x148]
    r8 = v4402;

    // 0x1409931cd: mov rax, r8
    rax = v6326;

    // 0x1409931d0: xor rax, rsi
    rax = t5;

    // 0x1409931d3: imul rax, rsi
    rax = t6;

    // 0x1409931d7: mov rcx, rax
    rcx = v6337;

    // 0x1409931da: shr rcx, 0x3c
    rcx = t7;

    // 0x1409931de: mov rdx, rax
    rdx = v6337;

    // 0x1409931e1: shr rdx, 0x20
    rdx = t8;

    // 0x1409931e5: shr rdx, cl
    rdx = t9;

    // 0x1409931e8: xor rdx, rax
    rdx = t10;

    // 0x1409931f5: mov rdi, r8
    rdi = v6326;

    // 0x1409931f8: xor rdi, r12
    rdi = t11;

    // 0x1409931fb: imul rdi, r12
    rdi = t12;

    // 0x1409931ff: mov rcx, rdi
    rcx = v6384;

    // 0x140993202: shr rcx, 0x3c
    rcx = t13;

    // 0x140993206: mov rax, rdi
    rax = v6384;

    // 0x140993209: shr rax, 0x20
    rax = t14;

    // 0x14099320d: shr rax, cl
    rax = t15;

    // 0x140993210: imul rdx, rsi
    rdx = t16;

    // 0x140993214: xor rax, rdi
    rax = t17;

    // 0x140993217: imul rax, r12
    rax = t18;

    // 0x14099321b: xor rdx, rax
    rdx = t19;

    // 0x140993228: mov rdi, r8
    rdi = v6326;

    // 0x14099322b: mov rbx, r8
    rbx = v6326;

    // 0x14099322e: xor rdi, rsi
    rdi = t20;

    // 0x140993231: imul rdi, rsi
    rdi = t21;

    // 0x140993235: mov rcx, rdi
    rcx = v6448;

    // 0x140993238: shr rcx, 0x3c
    rcx = t22;

    // 0x14099323c: mov r8, rdi
    r8 = v6448;

    // 0x14099323f: shr r8, 0x20
    r8 = t23;

    // 0x140993243: shr r8, cl
    r8 = t24;

    // 0x140993250: xor rcx, rdx
    rcx = t25;

    // 0x140993253: xor r8, rdi
    r8 = t26;

    // 0x140993256: imul r8, rsi
    r8 = t27;

    // 0x14099325a: xor r8, rax
    r8 = t28;

    // 0x140993267: xor rdx, r8
    rdx = t29;

    // 0x14099326a: or rdx, rcx
    rdx = t30;

    // 0x140993277: mov rdi, rbx
    rdi = v6439;

    // 0x14099327a: xor rdi, rsi
    rdi = t31;

    // 0x14099327d: imul rdi, rsi
    rdi = t32;

    // 0x140993281: mov rcx, rdi
    rcx = v6531;

    // 0x140993284: shr rcx, 0x3c
    rcx = t33;

    // 0x140993288: mov r8, rdi
    r8 = v6531;

    // 0x14099328b: shr r8, 0x20
    r8 = t34;

    // 0x14099328f: shr r8, cl
    r8 = t35;

    // 0x140993292: xor r8, rdi
    r8 = t36;

    // 0x140993295: imul r8, rsi
    r8 = t37;

    // 0x140993299: xor r8, rax
    r8 = t38;

    // 0x1409932a6: xor rax, r8
    rax = t39;

    // 0x1409932ab: or rax, rdx
    rax = t40;

    // 0x1409932ae: setne cl
    rcx = t41;

    // 0x1409932b1: mov rdi, rcx
    rdi = v6601;

    // 0x1409932be: mov r8, qword ptr [rbp - 0x88]
    r8 = v4272;

    // 0x1409932c5: mov rdx, r8
    rdx = v6607;

    // 0x1409932c8: xor rdx, rax
    rdx = t42;

    // 0x1409932cb: imul rdx, rax
    rdx = t43;

    // 0x1409932cf: mov rcx, rdx
    rcx = v6618;

    // 0x1409932d2: shr rcx, 0x3c
    rcx = t44;

    // 0x1409932d6: mov rsi, rdx
    rsi = v6618;

    // 0x1409932d9: shr rsi, 0x20
    rsi = t45;

    // 0x1409932dd: shr rsi, cl
    rsi = t46;

    // 0x1409932e0: and edi, dword ptr [rbp - 0x48]
    rdi = t47;

    // 0x1409932e3: mov rbx, rdi
    rbx = v6648;

    // 0x1409932ea: xor rsi, rdx
    rsi = t48;

    // 0x1409932ed: imul rsi, rax
    rsi = t49;

    // 0x1409932fb: mov rdi, r8
    rdi = v6607;

    // 0x1409932fe: mov r9, r8
    r9 = v6607;

    // 0x140993301: xor rdi, rax
    rdi = t50;

    // 0x140993304: imul rdi, rax
    rdi = t51;

    // 0x140993308: mov rcx, rdi
    rcx = v6692;

    // 0x14099330b: shr rcx, 0x3c
    rcx = t52;

    // 0x14099330f: mov rdx, rdi
    rdx = v6692;

    // 0x140993312: shr rdx, 0x20
    rdx = t53;

    // 0x140993316: shr rdx, cl
    rdx = t54;

    // 0x140993319: xor rdx, rdi
    rdx = t55;

    // 0x14099331c: imul rdx, rax
    rdx = t56;

    // 0x140993320: xor rsi, rdx
    rsi = t57;

    // 0x14099332d: xor rax, rsi
    rax = t58;

    // 0x14099333a: xor r8, rdi
    r8 = t59;

    // 0x14099333d: imul r8, rdi
    r8 = t60;

    // 0x140993341: mov rcx, r8
    rcx = v6757;

    // 0x140993344: shr rcx, 0x3c
    rcx = t61;

    // 0x140993348: mov rsi, r8
    rsi = v6757;

    // 0x14099334b: shr rsi, 0x20
    rsi = t62;

    // 0x14099334f: shr rsi, cl
    rsi = t63;

    // 0x140993352: xor rsi, r8
    rsi = t64;

    // 0x140993355: imul rsi, rdi
    rsi = t65;

    // 0x140993359: xor rsi, rdx
    rsi = t66;

    // 0x140993366: mov r8, r9
    r8 = v6683;

    // 0x140993369: mov r14, r9
    r14 = v6683;

    // 0x14099336c: xor r8, rdi
    r8 = t67;

    // 0x14099336f: imul r8, rdi
    r8 = t68;

    // 0x140993373: mov rcx, r8
    rcx = v6817;

    // 0x140993376: shr rcx, 0x3c
    rcx = t69;

    // 0x14099337a: mov r9, r8
    r9 = v6817;

    // 0x14099337d: shr r9, 0x20
    r9 = t70;

    // 0x140993381: shr r9, cl
    r9 = t71;

    // 0x14099338e: xor rcx, rsi
    rcx = t72;

    // 0x140993391: or rcx, rax
    rcx = t73;

    // 0x140993394: xor r9, r8
    r9 = t74;

    // 0x140993397: imul r9, rdi
    r9 = t75;

    // 0x14099339b: xor r9, rdx
    r9 = t76;

    // 0x1409933a8: xor rsi, r9
    rsi = t77;

    // 0x1409933b9: mov r8, qword ptr [rbp - 0x28]
    r8 = v3821;

    // 0x1409933ce: sub rax, r10
    rax = v6932;

    // 0x1409933de: imul rax, rdi
    rax = v6953;

    // 0x1409933e2: mov r9, rax
    r9 = v6961;

    // 0x1409933ec: or rsi, rcx
    rsi = t78;

    // 0x1409933f4: sete cl
    rcx = t79;

    // 0x1409933f7: and ecx, r8d
    rcx = t80;

    // 0x1409933fa: mov rax, rcx
    rax = v6990;

    // 0x14099340b: mov r8, r14
    r8 = v6808;

    // 0x14099340e: xor r8, rdi
    r8 = t81;

    // 0x140993411: imul r8, rdi
    r8 = t82;

    // 0x140993415: mov rcx, r8
    rcx = v7021;

    // 0x140993418: shr rcx, 0x3c
    rcx = t83;

    // 0x14099341c: mov rsi, r8
    rsi = v7021;

    // 0x14099341f: shr rsi, 0x20
    rsi = t84;

    // 0x140993423: shr rsi, cl
    rsi = t85;

    // 0x140993426: xor rsi, r8
    rsi = t86;

    // 0x140993429: imul rsi, rdi
    rsi = t87;

    // 0x14099342d: xor rsi, rdx
    rsi = t88;

    // 0x140993430: lea r15, [r10 + r9]
    r15 = v6965;

    // 0x140993434: sub rsi, r15
    rsi = t89;

    // 0x140993437: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4920;

    // 0x14099343b: mov r8, rdx
    r8 = v7078;

    // 0x14099343e: xor r8, r12
    r8 = v6373;

    // 0x140993445: mov rcx, r8
    rcx = v7089;

    // 0x14099344c: mov rdi, r8
    rdi = v7089;

    // 0x140993460: add r14, rsi
    r14 = t90;

    // 0x140993474: mov r9, rdx
    r9 = v7078;

    // 0x140993477: xor r9, r8
    r9 = v7139;

    // 0x14099347e: mov rcx, r9
    rcx = v7150;

    // 0x140993485: mov rsi, r9
    rsi = v7150;

    // 0x140993496: imul r14, rax
    r14 = t91;

    // 0x1409934b8: mov r9, rdx
    r9 = v7078;

    // 0x1409934bb: xor r9, rdi
    r9 = v7214;

    // 0x1409934c2: mov rcx, r9
    rcx = v7225;

    // 0x1409934c9: mov r10, r9
    r10 = v7225;

    // 0x140993500: mov r9, rdx
    r9 = v7078;

    // 0x140993503: xor r9, r8
    r9 = v7308;

    // 0x14099350a: mov rcx, r9
    rcx = v7319;

    // 0x140993511: mov r10, r9
    r10 = v7319;

    // 0x14099354e: mov rax, qword ptr [rbp - 0xe0]
    rax = v3955;

    // 0x140993555: xor rax, rsi
    rax = v7407;

    // 0x14099355c: mov rcx, rax
    rcx = v7418;

    // 0x140993563: mov rdi, rax
    rdi = v7418;

    // 0x14099357b: mov rax, qword ptr [rbp - 0x38]
    rax = v3903;

    // 0x140993586: add r15, r14
    r15 = t92;

    // 0x140993593: sub r10, r15
    r10 = t93;

    // 0x14099359a: sub rdi, r15
    rdi = t94;

    // 0x14099359d: sub rdi, r10
    rdi = v7507;

    // 0x1409935aa: add r13, rdi
    r13 = t95;

    // 0x1409935b7: mov rdi, rdx
    rdi = v7078;

    // 0x1409935ba: xor rdi, rsi
    rdi = v7533;

    // 0x1409935c1: mov rcx, rdi
    rcx = v7544;

    // 0x1409935c8: mov r12, rdi
    r12 = v7544;

    // 0x1409935dc: mov r9, rdx
    r9 = v7078;

    // 0x1409935df: xor r9, r8
    r9 = v7573;

    // 0x1409935e6: mov rcx, r9
    rcx = v7584;

    // 0x1409935ed: mov rbx, r9
    rbx = v7584;

    // 0x140993605: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4629;

    // 0x14099363f: mov r8, rdx
    r8 = v7078;

    // 0x140993642: xor r8, rdi
    r8 = v7702;

    // 0x140993649: mov rcx, r8
    rcx = v7713;

    // 0x140993650: mov r9, r8
    r9 = v7713;

    // 0x14099365a: mov rax, qword ptr [rbp - 0x30]
    rax = v4896;

    // 0x14099365e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5239;

    // 0x140993665: mov rax, qword ptr [rbp - 0xc8]
    rax = v5644;

    // 0x14099369f: xor rdx, rdi
    rdx = v7802;

    // 0x1409936a6: mov rcx, rdx
    rcx = v7811;

    // 0x1409936ad: mov r9, rdx
    r9 = v7811;

    // 0x1409936e2: add r15, r9
    r15 = v7485;

    // 0x1409936ef: sub r12, r15
    r12 = t96;

    // 0x1409936fc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v2856;

    // 0x140993703: xor r15, r8
    r15 = v7911;

    // 0x14099370a: mov rcx, r15
    rcx = v7922;

    // 0x140993711: mov rax, r15
    rax = v7922;

    // 0x140993718: shr rax, cl
    rax = v7937;

    // 0x140993729: add r14, qword ptr [rbp - 0xc0]
    r14 = t97;

    // 0x140993730: sub rax, qword ptr [rbp - 0xa0]
    rax = v7962;

    // 0x14099373e: sub rax, r14
    rax = t98;

    // 0x140993741: sub rax, r10
    rax = v7996;

    // 0x140993744: sub rax, r13
    rax = v8004;

    // 0x14099374e: mov r8, qword ptr [rbp - 0x20]
    r8 = v2843;

    // 0x14099375d: sub rax, r12
    rax = v8012;

    // 0x14099376a: add rcx, rax
    rcx = t99;

    // 0x14099376d: add r14, qword ptr [rbp - 0x120]
    r14 = t100;

    // 0x140993774: add r14, r9
    r14 = v8071;

    // 0x140993777: add r14, r12
    r14 = v8079;

    // 0x140993784: add rdi, r14
    rdi = t101;

    // 0x140993787: mov rax, qword ptr [rbp - 0x50]
    rax = v3262;

    // 0x140993796: add rdi, rcx
    rdi = v8097;

    // 0x1409937a7: mov r8, rsi
    r8 = v7756;

    // 0x1409937aa: xor r8, rdx
    r8 = v8148;

    // 0x1409937b1: mov rcx, r8
    rcx = v8159;

    // 0x1409937b8: mov rax, r8
    rax = v8159;

    // 0x1409937cc: mov r10, rsi
    r10 = v7756;

    // 0x1409937cf: xor r10, r9
    r10 = v8188;

    // 0x1409937d6: mov rcx, r10
    rcx = v8199;

    // 0x1409937dd: mov r11, r10
    r11 = v8199;

    // 0x14099380f: mov r9, rsi
    r9 = v7756;

    // 0x140993812: xor r9, rdx
    r9 = v8266;

    // 0x140993819: mov rcx, r9
    rcx = v8277;

    // 0x140993820: mov r10, r9
    r10 = v8277;

    // 0x14099384e: xor rsi, r8
    rsi = v8340;

    // 0x140993855: mov rcx, rsi
    rcx = v8349;

    // 0x14099385c: mov r9, rsi
    r9 = v8349;

    // 0x14099387d: imul r10d, dword ptr [rbp - 0x90], 0xa598f417
    r10 = t102;

    // 0x14099389a: lea edx, [rax + r10]
    rdx = t102;

    // 0x1409938a3: and edx, edi
    rdx = t103;

    // 0x1409938a5: lea r11d, [rax + r10]
    r11 = t102;

    // 0x1409938a9: dec r11d
    r11 = t104;

    // 0x1409938ac: and r11d, edi
    r11 = t105;

    // 0x1409938af: mov r9d, r10d
    r9 = t102;

    // 0x1409938b2: shr r9d, 0xf
    r9 = t106;

    // 0x1409938bb: seta cl
    rcx = t107;

    // 0x1409938be: lea r14d, [rcx + r9]
    r14 = t108;

    // 0x1409938c2: mov r15d, r14d
    r15 = t108;

    // 0x1409938c5: and r15d, edi
    r15 = t109;

    // 0x1409938cf: seta r8b
    r8 = t110;

    // 0x1409938d3: lea edx, [r8 + rdi]
    rdx = t111;

    // 0x1409938d7: add edx, r14d
    rdx = t112;

    // 0x1409938da: mov r12d, edx
    r12 = t112;

    // 0x1409938dd: shl edx, 0xf
    rdx = t113;

    // 0x1409938e0: or edx, r11d
    rdx = t114;

    // 0x1409938e3: and r12d, edi
    r12 = t115;

    // 0x1409938e6: mov r14d, r10d
    r14 = t102;

    // 0x1409938e9: shr r14d, 0x1e
    r14 = t116;

    // 0x1409938f0: sete r11b
    r11 = t117;

    // 0x1409938f4: and cl, r11b
    rcx = t118;

    // 0x140993902: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5661;

    // 0x140993909: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4920;

    // 0x140993911: seta r11b
    r11 = t119;

    // 0x140993915: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x140993919: lea r15d, [r14 + rax]
    r15 = t120;

    // 0x14099391d: add r15b, cl
    r15 = t121;

    // 0x140993920: or r8b, r11b
    r8 = t122;

    // 0x140993923: add r15b, r8b
    r15 = t123;

    // 0x140993926: add r15b, 2
    r15 = t124;

    // 0x14099392a: movzx r8d, r15b
    r8 = t125;

    // 0x14099392e: shl r8d, 0x1e
    r8 = t126;

    // 0x140993937: and edx, eax
    rdx = t127;

    // 0x140993943: mov rax, rbx
    rax = v8595;

    // 0x140993946: mov r12, rbx
    r12 = v8595;

    // 0x140993949: xor r12, r11
    r12 = v8668;

    // 0x140993950: mov rcx, r12
    rcx = v8681;

    // 0x140993957: mov rsi, r12
    rsi = v8681;

    // 0x140993961: or edx, r8d
    rdx = t128;

    // 0x14099396b: mov rbx, rsi
    rbx = v8725;

    // 0x14099397f: mov r11, rax
    r11 = v8670;

    // 0x140993982: xor r11, r8
    r11 = v8742;

    // 0x140993989: mov rcx, r11
    rcx = v8753;

    // 0x140993990: mov rax, r11
    rax = v8753;

    // 0x1409939b2: mov rsi, rdx
    rsi = v8711;

    // 0x1409939b5: imul rsi, r12
    rsi = t129;

    // 0x1409939c6: lea r13d, [r8 + r10]
    r13 = t130;

    // 0x1409939ca: add r13d, 0x2f6d0af1
    r13 = t131;

    // 0x1409939dd: and r13d, edi
    r13 = t132;

    // 0x1409939f3: seta r11b
    r11 = t133;

    // 0x1409939fe: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5676;

    // 0x140993a10: add r9d, r11d
    r9 = t134;

    // 0x140993a13: add r10d, r9d
    r10 = t135;

    // 0x140993a16: and edi, r10d
    rdi = t136;

    // 0x140993a19: shl r10d, 0xf
    r10 = t137;

    // 0x140993a1d: or r10d, r13d
    r10 = t138;

    // 0x140993a24: add r8b, r14b
    r8 = t139;

    // 0x140993a2a: seta al
    rax = t140;

    // 0x140993a34: sete cl
    rcx = t141;

    // 0x140993a37: and r11b, cl
    r11 = t142;

    // 0x140993a3a: or r11b, al
    r11 = t143;

    // 0x140993a3d: add r11b, r8b
    r11 = t144;

    // 0x140993a45: and r10d, eax
    r10 = t145;

    // 0x140993a48: movzx eax, r11b
    rax = t146;

    // 0x140993a4c: shl eax, 0x1e
    rax = t147;

    // 0x140993a4f: or r10d, eax
    r10 = t148;

    // 0x140993a52: imul r10, r12
    r10 = t149;

    // 0x140993a60: imul rax, rdx
    rax = t150;

    // 0x140993a64: add r10, rax
    r10 = t151;

    // 0x140993a67: imul r10, qword ptr [rbp - 0x60]
    r10 = t152;

    // 0x140993a6c: add rsi, r10
    rsi = t153;

    // 0x140993a6f: sub rax, r10
    rax = t154;

    // 0x140993a7c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2794;

    // 0x140993a90: mov r8, rdi
    r8 = v9090;

    // 0x140993aa8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4207;

    // 0x140993aaf: lea r9, [rax + rcx]
    r9 = t155;

    // 0x140993aba: and rcx, rdx
    rcx = t156;

    // 0x140993abd: mov rdi, rcx
    rdi = v9137;

    // 0x140993ac7: add rdx, rdi
    rdx = t157;

    // 0x140993aca: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4259;

    // 0x140993ad1: add rcx, rax
    rcx = t158;

    // 0x140993ad4: add rdx, rax
    rdx = t159;

    // 0x140993ad7: add rax, r8
    rax = v9069;

    // 0x140993ada: imul rax, qword ptr [rbp - 0x48]
    rax = v9176;

    // 0x140993adf: add rsi, rax
    rsi = t160;

    // 0x140993ae2: sub r9, rax
    r9 = t161;

    // 0x140993ae5: sub rcx, rax
    rcx = t162;

    // 0x140993ae8: sub rdx, rax
    rdx = t163;

    // 0x140993aeb: mov rax, qword ptr [rbp - 0x28]
    rax = v7467;

    // 0x140993aef: or rax, qword ptr [rbp - 0x40]
    rax = v6990;

    // 0x140993af3: imul rax, r9
    rax = t164;

    // 0x140993af7: sub rcx, rax
    rcx = t165;

    // 0x140993aff: sub rdx, rax
    rdx = t166;

    // 0x140993b02: add rax, rcx
    rax = v9229;

    // 0x140993b05: sub rdx, rcx
    rdx = v9245;

    // 0x140993b08: add rsi, rax
    rsi = t167;

    // 0x140993b0b: sub r9, rax
    r9 = t168;

    // 0x140993b13: add rsi, rdx
    rsi = v9269;

    // 0x140993b16: sub r9, rdx
    r9 = v9277;

    // 0x140993b1e: add r9, rsi
    r9 = v9289;

    // 0x140993b32: mov r8, qword ptr [rbp - 0x178]
    r8 = v4233;

    // 0x140993b39: mov rax, r8
    rax = v9330;

    // 0x140993b3f: mov rcx, rax
    rcx = v9334;

    // 0x140993b4c: mov rax, r8
    rax = v9330;

    // 0x140993b53: add rdx, rax
    rdx = v9345;

    // 0x140993b56: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4220;

    // 0x140993b61: add r12, rdx
    r12 = v9349;

    // 0x140993b6d: mov rax, qword ptr [rbp - 0x38]
    rax = v3903;

    // 0x140993b76: mov rax, qword ptr [rbp - 0xb0]
    rax = v4483;

    // 0x140993b8b: or rax, qword ptr [rbp - 0xa8]
    rax = v3873;

    // 0x140993b92: or rax, rdx
    rax = v9418;

    // 0x140993ba1: mov r13, qword ptr [rbp - 0x20]
    r13 = v2843;

    // 0x140993ba8: or rax, rdx
    rax = v9425;

    // 0x140993bb2: mov rsi, rax
    rsi = v9459;

    // 0x140993bbc: mov r15, rax
    r15 = v9483;

    // 0x140993bbf: mov r11, rdx
    r11 = v9484;

    // 0x140993bc2: or r11, rsi
    r11 = v9479;

    // 0x140993bcf: mov rsi, r11
    rsi = v9492;

    // 0x140993bd9: mov r14, rax
    r14 = v9507;

    // 0x140993bdc: mov rbx, rdx
    rbx = v9508;

    // 0x140993bed: add rbx, rax
    rbx = v9518;

    // 0x140993bf0: add rbx, rsi
    rbx = v9503;

    // 0x140993bf3: add r14, rcx
    r14 = v9339;

    // 0x140993c16: mov rax, r8
    rax = v9330;

    // 0x140993c1c: mov r13, rax
    r13 = v9576;

    // 0x140993c2d: add rdx, rax
    rdx = v9585;

    // 0x140993c30: mov rax, rdi
    rax = v9357;

    // 0x140993c37: add rax, rdx
    rax = v9589;

    // 0x140993c3a: mov rsi, rax
    rsi = v9603;

    // 0x140993c4f: mov rax, r15
    rax = v9488;

    // 0x140993c55: add rdx, r9
    rdx = v9619;

    // 0x140993c58: add rdx, r11
    rdx = v9615;

    // 0x140993c5b: add rax, r13
    rax = v9581;

    // 0x140993c6d: add rax, r14
    rax = v9538;

    // 0x140993c88: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x140993c93: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8419;

    // 0x140993c9a: or rcx, rax
    rcx = v9730;

    // 0x140993cc6: mov r8, qword ptr [rbp - 0x190]
    r8 = v4246;

    // 0x140993ccd: imul rdx, r8
    rdx = t169;

    // 0x140993cd1: add rdx, rcx
    rdx = t170;

    // 0x140993cd4: imul rdx, qword ptr [rbp - 0x60]
    rdx = t171;

    // 0x140993cd9: add rax, rdx
    rax = t172;

    // 0x140993cdc: sub rcx, rdx
    rcx = t173;

    // 0x140993cdf: mov r14, qword ptr [rbp - 0x10]
    r14 = v4920;

    // 0x140993cf4: mov r12, qword ptr [rbp - 0x198]
    r12 = v4285;

    // 0x140993cfb: lea r11, [rcx + r12]
    r11 = t174;

    // 0x140993cff: imul r11, qword ptr [rbp - 0x48]
    r11 = v9817;

    // 0x140993d04: add rax, r11
    rax = t175;

    // 0x140993d11: imul rsi, r8
    rsi = t176;

    // 0x140993d15: lea r9, [rcx + r8]
    r9 = t177;

    // 0x140993d19: sub r9, r11
    r9 = t178;

    // 0x140993d1c: mov rbx, r9
    rbx = v9839;

    // 0x140993d1f: mov r13, qword ptr [rbp - 0x40]
    r13 = v6990;

    // 0x140993d23: imul rbx, r13
    rbx = t179;

    // 0x140993d27: add rsi, rcx
    rsi = t180;

    // 0x140993d2a: sub rsi, r11
    rsi = t181;

    // 0x140993d2d: sub rsi, rbx
    rsi = t182;

    // 0x140993d35: lea r10, [rbx + rsi]
    r10 = v9851;

    // 0x140993d39: add rax, r10
    rax = t183;

    // 0x140993d3c: mov rdx, r14
    rdx = v9802;

    // 0x140993d4e: add rdx, rdi
    rdx = v9808;

    // 0x140993d51: add rdx, rcx
    rdx = t184;

    // 0x140993d63: mov r8, qword ptr [rbp - 0x110]
    r8 = v3366;

    // 0x140993d6a: mov r14, qword ptr [rbp - 0x98]
    r14 = v2792;

    // 0x140993d7e: add rdi, rcx
    rdi = t185;

    // 0x140993d81: sub rdx, r11
    rdx = t186;

    // 0x140993d84: sub rdi, r11
    rdi = t187;

    // 0x140993d87: sub rdx, rbx
    rdx = t188;

    // 0x140993d8a: sub rdi, rbx
    rdi = t189;

    // 0x140993d8d: sub rdx, rsi
    rdx = v10012;

    // 0x140993d90: sub rdi, rsi
    rdi = v10020;

    // 0x140993d93: sub r9, r10
    r9 = t190;

    // 0x140993d96: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7637;

    // 0x140993d9e: add rax, rdx
    rax = v9885;

    // 0x140993da1: sub rdi, rdx
    rdi = v10036;

    // 0x140993da4: sub r9, rdx
    r9 = v10044;

    // 0x140993da7: mov r11, qword ptr [rbp - 0x30]
    r11 = v8031;

    // 0x140993daf: add rax, rdi
    rax = v10058;

    // 0x140993db2: sub r9, rdi
    r9 = v10074;

    // 0x140993db5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8107;

    // 0x140993dbd: add r9, rax
    r9 = v10088;

    // 0x140993dd0: mov r8, qword ptr [rbp - 0x78]
    r8 = v7288;

    // 0x140993dd7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3873;

    // 0x140993dde: or rcx, rbx
    rcx = v10149;

    // 0x140993de1: or rcx, r8
    rcx = v10151;

    // 0x140993de4: mov rax, rcx
    rax = v10158;

    // 0x140993de7: mov r8, rcx
    r8 = v10158;

    // 0x140993dea: or rax, rdi
    rax = v10165;

    // 0x140993ded: mov r9, rdi
    r9 = v10104;

    // 0x140993df0: or rax, r11
    rax = v10169;

    // 0x140993dfd: imul rcx, rax
    rcx = v10185;

    // 0x140993e0e: imul rdx, qword ptr [rbp - 0x88]
    rdx = v4272;

    // 0x140993e43: add rsi, r12
    rsi = t191;

    // 0x140993e46: add rsi, rdx
    rsi = t192;

    // 0x140993e56: imul rsi, rax
    rsi = v10238;

    // 0x140993e5a: add rdx, rsi
    rdx = t193;

    // 0x140993e71: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v4311;

    // 0x140993e78: sub rsi, rcx
    rsi = t194;

    // 0x140993e85: add rdx, rsi
    rdx = t195;

    // 0x140993e8a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7867;

    // 0x140993e9c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7683;

    // 0x140993ea5: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v2813;

    // 0x140993eac: mov r14, r9
    r14 = v10176;

    // 0x140993eaf: or rsi, r9
    rsi = v10335;

    // 0x140993eb2: or rsi, rdi
    rsi = v10339;

    // 0x140993eb5: imul rsi, rdx
    rsi = v10300;

    // 0x140993ec6: add rdx, rsi
    rdx = t196;

    // 0x140993ed0: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9113;

    // 0x140993ee0: or rsi, r13
    rsi = v9849;

    // 0x140993ee3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2856;

    // 0x140993eea: mov rcx, rdi
    rcx = v10411;

    // 0x140993eed: mov r9, qword ptr [rbp - 0x168]
    r9 = v6137;

    // 0x140993ef7: imul rsi, rcx
    rsi = t197;

    // 0x140993efb: add r9, rsi
    r9 = t198;

    // 0x140993f0c: mov r15, rdi
    r15 = v10411;

    // 0x140993f0f: sub rdx, r9
    rdx = t199;

    // 0x140993f17: add rsi, rdx
    rsi = v10425;

    // 0x140993f1a: sub rcx, rsi
    rcx = t200;

    // 0x140993f1d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4920;

    // 0x140993f21: sub rdi, r9
    rdi = t199;

    // 0x140993f32: sub r10, r9
    r10 = t199;

    // 0x140993f35: lea rsi, [r9 + rdx]
    rsi = v10429;

    // 0x140993f39: sub rdi, rdx
    rdi = v10475;

    // 0x140993f3c: sub r10, rdx
    r10 = v10489;

    // 0x140993f43: add rsi, rcx
    rsi = v10497;

    // 0x140993f46: mov rdx, rdi
    rdx = v10499;

    // 0x140993f49: sub rdx, rcx
    rdx = v10527;

    // 0x140993f4c: sub r10, rcx
    r10 = v10507;

    // 0x140993f53: add rsi, rdx
    rsi = v10519;

    // 0x140993f56: sub r10, rdx
    r10 = v10537;

    // 0x140993f5d: add r10, rsi
    r10 = v10549;

    // 0x140993f6a: imul rcx, rax
    rcx = v10577;

    // 0x140993f91: imul rcx, rax
    rcx = v10608;

    // 0x140993fbc: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v4350;

    // 0x140993fc3: imul rdi, r9
    rdi = t201;

    // 0x140993fc7: imul r8, r9
    r8 = v10643;

    // 0x140993fd9: imul rdx, r8
    rdx = t202;

    // 0x140993fdd: add rdx, rdi
    rdx = t203;

    // 0x140993fe0: imul r8, rcx
    r8 = t204;

    // 0x140993fe4: imul rsi, r9
    rsi = t205;

    // 0x140993ff2: imul rcx, r9
    rcx = t206;

    // 0x140993ff6: add rsi, r15
    rsi = v10673;

    // 0x140993ff9: add rsi, r8
    rsi = t207;

    // 0x140993ffc: add rcx, r8
    rcx = t208;

    // 0x140994003: add rdx, rsi
    rdx = v10661;

    // 0x140994006: sub rcx, rsi
    rcx = v10699;

    // 0x14099400d: add rcx, rdx
    rcx = v10711;

    // 0x14099401e: imul rdx, rax
    rdx = v10750;

    // 0x14099402f: imul rax, qword ptr [rbp - 0x1d0]
    rax = v4363;

    // 0x140994045: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v4389;

    // 0x14099404c: mov r11, rdi
    r11 = v10783;

    // 0x14099405d: mov rax, rdi
    rax = v10783;

    // 0x140994063: mov r9, rax
    r9 = v10795;

    // 0x140994066: add rdx, r11
    rdx = v10787;

    // 0x140994069: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v4376;

    // 0x140994074: add r13, rdx
    r13 = v10802;

    // 0x140994077: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9459;

    // 0x14099407e: mov rax, rcx
    rax = v10824;

    // 0x140994084: mov r15, rax
    r15 = v10828;

    // 0x140994087: mov rsi, rdx
    rsi = v10829;

    // 0x14099408e: or rsi, rcx
    rsi = v10837;

    // 0x14099409b: mov r11, rsi
    r11 = v10841;

    // 0x1409940b3: mov r14, rax
    r14 = v10862;

    // 0x1409940b6: mov rbx, rdx
    rbx = v10863;

    // 0x1409940b9: add rbx, rcx
    rbx = v10858;

    // 0x1409940bc: add rbx, r11
    rbx = v10852;

    // 0x1409940bf: add r14, r9
    r14 = v10800;

    // 0x1409940cf: mov rax, rdi
    rax = v10783;

    // 0x1409940d5: mov r13, rax
    r13 = v10907;

    // 0x1409940e6: add rdx, rax
    rdx = v10916;

    // 0x1409940e9: mov rax, r12
    rax = v10810;

    // 0x1409940f0: add rax, rdx
    rax = v10920;

    // 0x1409940f3: mov r9, rax
    r9 = v10934;

    // 0x140994108: mov rax, r15
    rax = v10833;

    // 0x14099410e: add rdx, r8
    rdx = v10950;

    // 0x140994111: add rdx, rsi
    rdx = v10946;

    // 0x140994114: add rax, r13
    rax = v10912;

    // 0x14099411a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9565;

    // 0x140994126: add rax, r14
    rax = v10887;

    // 0x14099412c: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v5555;

    // 0x140994133: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v5717;

    // 0x14099413a: mov rdi, qword ptr [rbp - 0x188]
    rdi = v6277;

    // 0x140994145: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2856;

    // 0x14099415e: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3652;

    // 0x140994167: mov r8, rsi
    r8 = v11068;

    // 0x14099416e: or rbx, r8
    rbx = v11042;

    // 0x140994181: mov r12, qword ptr [rbp - 0x1f0]
    r12 = v3722;

    // 0x14099419c: or rbx, r8
    rbx = v11134;

    // 0x14099419f: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v8789;

    // 0x1409941f4: mov r8, r15
    r8 = v11168;

    // 0x140994210: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3652;

    // 0x140994224: or r11, r8
    r11 = v11201;

    // 0x140994233: mov r8, qword ptr [rbp - 0x118]
    r8 = v2673;

    // 0x14099423a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8129;

    // 0x140994241: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9309;

    // 0x14099424c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9681;

    // 0x140994254: mov rdi, qword ptr [rbp - 0x108]
    rdi = v9700;

    // 0x14099425f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10110;

    // 0x14099426a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10201;

    // 0x140994275: mov rdi, qword ptr [rbp - 0x98]
    rdi = v10260;

    // 0x140994283: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10367;

    // 0x140994298: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10593;

    // 0x1409942a3: mov rdi, qword ptr [rbp - 0x80]
    rdi = v10624;

    // 0x1409942ae: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10731;

    // 0x1409942b9: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10766;

    // 0x1409942f9: or r11, rax
    r11 = v11547;

    // 0x140994312: sub r14, r11
    r14 = v11178;

    // 0x14099431f: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4402;

    // 0x140994326: imul rdx, rdi
    rdx = t209;

    // 0x14099432a: lea rax, [r14 + rdi]
    rax = t210;

    // 0x140994335: and rdi, rcx
    rdi = t211;

    // 0x140994338: mov r9, qword ptr [rbp - 0x68]
    r9 = v2794;

    // 0x140994348: add rsi, rdi
    rsi = t212;

    // 0x14099434b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v9090;

    // 0x140994352: add r8, r14
    r8 = v11586;

    // 0x140994355: add rdx, r14
    rdx = t213;

    // 0x140994358: mov rcx, r9
    rcx = v11613;

    // 0x140994361: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9962;

    // 0x140994368: shr rdi, cl
    rdi = v11677;

    // 0x14099436b: add rsi, r14
    rsi = t214;

    // 0x140994371: imul r8, qword ptr [rbp - 0x48]
    r8 = v11644;

    // 0x140994376: sub rax, r8
    rax = t215;

    // 0x140994379: mov rcx, rax
    rcx = v11706;

    // 0x14099437c: imul rcx, qword ptr [rbp - 0x40]
    rcx = t216;

    // 0x140994381: sub rdx, r8
    rdx = t217;

    // 0x140994384: sub rdx, rcx
    rdx = t218;

    // 0x14099438c: sub rsi, r8
    rsi = t219;

    // 0x14099438f: sub rsi, rcx
    rsi = t220;

    // 0x140994392: sub rsi, rdx
    rsi = v11748;

    // 0x140994398: sub rdi, rcx
    rdi = t221;

    // 0x14099439b: sub rdi, rdx
    rdi = v11772;

    // 0x14099439e: add rdx, rcx
    rdx = v11716;

    // 0x1409943a1: add r11, rbx
    r11 = v11184;

    // 0x1409943a7: sub rax, rdx
    rax = t222;

    // 0x1409943aa: add r11, rdx
    r11 = v11788;

    // 0x1409943b2: mov rcx, rdi
    rcx = v11780;

    // 0x1409943b5: sub rcx, rsi
    rcx = v11832;

    // 0x1409943b8: sub rax, rsi
    rax = v11812;

    // 0x1409943bb: add r11, rsi
    r11 = v11820;

    // 0x1409943c3: sub rax, rcx
    rax = v11842;

    // 0x1409943c6: add r11, rcx
    r11 = v11850;

    // 0x1409943c9: mov r12, qword ptr [rbp - 0x50]
    r12 = v8107;

    // 0x1409943d1: add r11, rax
    r11 = v11870;

    // 0x1409943de: mov r13, qword ptr [rbp - 0x1f8]
    r13 = v4428;

    // 0x1409943e5: mov rcx, r13
    rcx = v11894;

    // 0x1409943f6: mov rax, r13
    rax = v11894;

    // 0x1409943fc: mov r10, rax
    r10 = v11906;

    // 0x1409943ff: add rdx, rcx
    rdx = v11898;

    // 0x140994402: mov r15, qword ptr [rbp - 0x200]
    r15 = v4415;

    // 0x14099440d: add rdi, rdx
    rdi = v11913;

    // 0x140994410: mov rax, qword ptr [rbp - 0xb0]
    rax = v9459;

    // 0x140994417: mov rsi, rax
    rsi = v11935;

    // 0x140994421: mov r9, rax
    r9 = v11943;

    // 0x140994424: mov rcx, rdx
    rcx = v11944;

    // 0x140994427: or rcx, rsi
    rcx = v11939;

    // 0x140994434: mov r14, rcx
    r14 = v11952;

    // 0x14099443e: mov r8, rax
    r8 = v11967;

    // 0x140994441: mov rsi, rdx
    rsi = v11968;

    // 0x140994452: add rsi, rax
    rsi = v11978;

    // 0x140994455: add rsi, r14
    rsi = v11963;

    // 0x140994458: add r8, r10
    r8 = v11911;

    // 0x140994476: mov rax, r13
    rax = v11894;

    // 0x14099447c: mov rdi, rax
    rdi = v12024;

    // 0x14099447f: add rdx, r10
    rdx = v12016;

    // 0x140994482: mov rax, r15
    rax = v11921;

    // 0x140994489: add rax, rdx
    rax = v12031;

    // 0x14099448c: mov r10, rax
    r10 = v12045;

    // 0x14099449d: mov rax, r9
    rax = v11948;

    // 0x1409944a7: add rdx, rbx
    rdx = v12068;

    // 0x1409944aa: add rdx, rcx
    rdx = v12057;

    // 0x1409944ad: add rax, rdi
    rax = v12029;

    // 0x1409944b3: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2673;

    // 0x1409944c1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9565;

    // 0x1409944cd: add rax, r8
    rax = v11998;

    // 0x1409944d3: mov r11, rdi
    r11 = v12104;

    // 0x1409944ee: sub rax, qword ptr [rbp - 0xa0]
    rax = v12167;

    // 0x1409944f5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7467;

    // 0x1409944fd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7977;

    // 0x140994504: sub rdx, rax
    rdx = v12183;

    // 0x140994514: add rax, qword ptr [rbp - 0x120]
    rax = v4194;

    // 0x14099452c: add rdx, rcx
    rdx = v12213;

    // 0x140994540: mov r8, qword ptr [rbp - 0x48]
    r8 = v6914;

    // 0x140994544: imul rax, r8
    rax = v12244;

    // 0x140994552: imul r8, rcx
    r8 = v12252;

    // 0x140994563: imul rcx, qword ptr [rbp - 0x40]
    rcx = t223;

    // 0x140994568: sub r8, rcx
    r8 = t224;

    // 0x140994575: add rdx, r8
    rdx = t225;

    // 0x14099457c: sub r8, rdx
    r8 = v12272;

    // 0x140994589: add rsi, r8
    rsi = t226;

    // 0x140994591: sub r8, rsi
    r8 = v12294;

    // 0x14099459e: add rdi, r8
    rdi = t227;

    // 0x1409945a6: sub r8, rdi
    r8 = v12316;

    // 0x1409945a9: mov r9, r8
    r9 = v12338;

    // 0x1409945b6: add r8, r9
    r8 = t228;

    // 0x1409945c4: add rax, rcx
    rax = t229;

    // 0x1409945c7: add rax, rdx
    rax = v12370;

    // 0x1409945ca: add rax, rsi
    rax = v12378;

    // 0x1409945cd: add rax, rdi
    rax = v12386;

    // 0x1409945d0: add rax, r8
    rax = v12394;

    // 0x1409945dd: add rcx, rax
    rcx = t230;

    // 0x1409945e0: add rcx, qword ptr [rbp - 0x58]
    rcx = t231;

    // 0x1409945e4: mov r12, r11
    r12 = v12143;

    // 0x1409945ee: pop rbp
    rbp = v2057;

    // 0x14044d23b: mov rsp, r12
    rsp = v12428;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11329;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11368;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11381;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11394;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11407;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10569;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v11431;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v11444;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v11457;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v11470;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11884;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14044d24b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t239;
    *(uint8_t*)0x7fff001fee76 = t240;
    *(uint8_t*)0x7fff001fee75 = t241;
    *(uint8_t*)0x7fff001fee74 = t242;
    *(uint8_t*)0x7fff001fee73 = t243;
    *(uint8_t*)0x7fff001fee72 = t244;
    *(uint8_t*)0x7fff001fee71 = t245;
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
    *(uint8_t*)0x7fff001fee97 = t246;
    *(uint8_t*)0x7fff001fee96 = t247;
    *(uint8_t*)0x7fff001fee95 = t248;
    *(uint8_t*)0x7fff001fee94 = t249;
    *(uint8_t*)0x7fff001fee93 = t250;
    *(uint8_t*)0x7fff001fee92 = t251;
    *(uint8_t*)0x7fff001fee91 = t252;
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
    *(uint8_t*)0x7fff001feecf = t253;
    *(uint8_t*)0x7fff001feece = t254;
    *(uint8_t*)0x7fff001feecd = t255;
    *(uint8_t*)0x7fff001feecc = t256;
    *(uint8_t*)0x7fff001feecb = t257;
    *(uint8_t*)0x7fff001feeca = t258;
    *(uint8_t*)0x7fff001feec9 = t259;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t260;
    *(uint8_t*)0x7fff001fee26 = t261;
    *(uint8_t*)0x7fff001fee25 = t262;
    *(uint8_t*)0x7fff001fee24 = t263;
    *(uint8_t*)0x7fff001fee23 = t264;
    *(uint8_t*)0x7fff001fee22 = t265;
    *(uint8_t*)0x7fff001fee21 = t266;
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
    *(uint8_t*)0x7fff001fef2f = t267;
    *(uint8_t*)0x7fff001fef2e = t268;
    *(uint8_t*)0x7fff001fef2d = t269;
    *(uint8_t*)0x7fff001fef2c = t270;
    *(uint8_t*)0x7fff001fef2b = t271;
    *(uint8_t*)0x7fff001fef2a = t272;
    *(uint8_t*)0x7fff001fef29 = t273;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t274;
    *(uint8_t*)0x7fff001fef3e = t275;
    *(uint8_t*)0x7fff001fef3d = t276;
    *(uint8_t*)0x7fff001fef3c = t277;
    *(uint8_t*)0x7fff001fef3b = t278;
    *(uint8_t*)0x7fff001fef3a = t279;
    *(uint8_t*)0x7fff001fef39 = t280;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t281;
    *(uint8_t*)0x7fff001fef46 = t282;
    *(uint8_t*)0x7fff001fef45 = t283;
    *(uint8_t*)0x7fff001fef44 = t284;
    *(uint8_t*)0x7fff001fef43 = t285;
    *(uint8_t*)0x7fff001fef42 = t286;
    *(uint8_t*)0x7fff001fef41 = t287;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t288;
    *(uint8_t*)0x7fff001fef66 = t289;
    *(uint8_t*)0x7fff001fef65 = t290;
    *(uint8_t*)0x7fff001fef64 = t291;
    *(uint8_t*)0x7fff001fef63 = t292;
    *(uint8_t*)0x7fff001fef62 = t293;
    *(uint8_t*)0x7fff001fef61 = t294;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t295;
    *(uint8_t*)0x7fff001fef96 = t296;
    *(uint8_t*)0x7fff001fef95 = t297;
    *(uint8_t*)0x7fff001fef94 = t298;
    *(uint8_t*)0x7fff001fef93 = t299;
    *(uint8_t*)0x7fff001fef92 = t300;
    *(uint8_t*)0x7fff001fef91 = t301;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t302;
    *(uint8_t*)0x7fff001fef9e = t303;
    *(uint8_t*)0x7fff001fef9d = t304;
    *(uint8_t*)0x7fff001fef9c = t305;
    *(uint8_t*)0x7fff001fef9b = t306;
    *(uint8_t*)0x7fff001fef9a = t307;
    *(uint8_t*)0x7fff001fef99 = t308;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t309;
    *(uint8_t*)0x7fff001fefb6 = t310;
    *(uint8_t*)0x7fff001fefb5 = t311;
    *(uint8_t*)0x7fff001fefb4 = t312;
    *(uint8_t*)0x7fff001fefb3 = t313;
    *(uint8_t*)0x7fff001fefb2 = t314;
    *(uint8_t*)0x7fff001fefb1 = t315;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140431425: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14103cacf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14103cae0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14099263e: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140992665: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6dba072b9d28f655;

    // 0x14099266b: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v2813;

    // 0x14099267e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x6dba072b9d28f656;

    // 0x140992684: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x1409926a7: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x14099275e: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v3019;

    // 0x14099278e: mov dword ptr [rbp - 0x108], edi
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x1409927cf: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409927d6: mov dword ptr [rbp - 0x100], esi
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x140992865: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3366;

    // 0x140992889: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3342;

    // 0x1409928a0: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3309;

    // 0x1409928b1: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3262;

    // 0x1409928e5: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x140992914: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3587;

    // 0x140992927: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x480f0916;

    // 0x140992945: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3652;

    // 0x140992950: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x20;

    // 0x140992969: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3722;

    // 0x140992970: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992993: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x65;
    *(uint8_t*)0x7fff001fedce = 0xe;
    *(uint8_t*)0x7fff001fedcd = 0x4b;
    *(uint8_t*)0x7fff001fedcc = 0xaf;
    *(uint8_t*)0x7fff001fedcb = 0xb0;
    *(uint8_t*)0x7fff001fedca = 0x69;
    *(uint8_t*)0x7fff001fedc9 = 0xe6;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x140992997: cmp r13, rax
    *(bytes<0>*)<sym> = 0x243383b72ae350a5;

    // 0x14099299a: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1409929aa: cmp r13, rax
    *(bytes<0>*)<sym> = 0x243383b72ae350a6;

    // 0x1409929b0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3821;

    // 0x1409929d1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfb6b3b161278fb67;

    // 0x1409929d7: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3873;

    // 0x1409929ea: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfb6b3b161278fb68;

    // 0x1409929f0: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3903;

    // 0x140992a26: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2856;

    // 0x140992a92: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992a99: mov byte ptr [rbp - 4], r13b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140992aa7: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3955;

    // 0x140992ad3: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v4066;

    // 0x140992ae6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992afa: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v4194;

    // 0x140992b05: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t316;
    *(uint8_t*)0x7fff001feda6 = t317;
    *(uint8_t*)0x7fff001feda5 = t318;
    *(uint8_t*)0x7fff001feda4 = t319;
    *(uint8_t*)0x7fff001feda3 = t320;
    *(uint8_t*)0x7fff001feda2 = t321;
    *(uint8_t*)0x7fff001feda1 = t322;
    *(uint64_t*)0x7fff001feda0 = v4207;

    // 0x140992b10: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4220;

    // 0x140992b1b: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v4233;

    // 0x140992b26: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t323;
    *(uint8_t*)0x7fff001feca6 = t324;
    *(uint8_t*)0x7fff001feca5 = t325;
    *(uint8_t*)0x7fff001feca4 = t326;
    *(uint8_t*)0x7fff001feca3 = t327;
    *(uint8_t*)0x7fff001feca2 = t328;
    *(uint8_t*)0x7fff001feca1 = t329;
    *(uint64_t*)0x7fff001feca0 = v4246;

    // 0x140992b31: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v4259;

    // 0x140992b3c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t330;
    *(uint8_t*)0x7fff001fedae = t331;
    *(uint8_t*)0x7fff001fedad = t332;
    *(uint8_t*)0x7fff001fedac = t333;
    *(uint8_t*)0x7fff001fedab = t334;
    *(uint8_t*)0x7fff001fedaa = t335;
    *(uint8_t*)0x7fff001feda9 = t336;
    *(uint64_t*)0x7fff001feda8 = v4272;

    // 0x140992b4a: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t337;
    *(uint8_t*)0x7fff001fec9e = t338;
    *(uint8_t*)0x7fff001fec9d = t339;
    *(uint8_t*)0x7fff001fec9c = t340;
    *(uint8_t*)0x7fff001fec9b = t341;
    *(uint8_t*)0x7fff001fec9a = t342;
    *(uint8_t*)0x7fff001fec99 = t343;
    *(uint64_t*)0x7fff001fec98 = v4285;

    // 0x140992b58: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x40;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x3d;
    *(uint64_t*)0x7fff001fecd8 = v4298;

    // 0x140992b66: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t344;
    *(uint8_t*)0x7fff001fec86 = t345;
    *(uint8_t*)0x7fff001fec85 = t346;
    *(uint8_t*)0x7fff001fec84 = t347;
    *(uint8_t*)0x7fff001fec83 = t348;
    *(uint8_t*)0x7fff001fec82 = t349;
    *(uint8_t*)0x7fff001fec81 = t350;
    *(uint64_t*)0x7fff001fec80 = v4311;

    // 0x140992b74: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4324;

    // 0x140992b82: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4337;

    // 0x140992b90: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t351;
    *(uint8_t*)0x7fff001fec6e = t352;
    *(uint8_t*)0x7fff001fec6d = t353;
    *(uint8_t*)0x7fff001fec6c = t354;
    *(uint8_t*)0x7fff001fec6b = t355;
    *(uint8_t*)0x7fff001fec6a = t356;
    *(uint8_t*)0x7fff001fec69 = t357;
    *(uint64_t*)0x7fff001fec68 = v4350;

    // 0x140992b9e: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t358;
    *(uint8_t*)0x7fff001fec66 = t359;
    *(uint8_t*)0x7fff001fec65 = t360;
    *(uint8_t*)0x7fff001fec64 = t361;
    *(uint8_t*)0x7fff001fec63 = t362;
    *(uint8_t*)0x7fff001fec62 = t363;
    *(uint8_t*)0x7fff001fec61 = t364;
    *(uint64_t*)0x7fff001fec60 = v4363;

    // 0x140992bac: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4376;

    // 0x140992bba: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4389;

    // 0x140992bc8: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t365;
    *(uint8_t*)0x7fff001fecee = t366;
    *(uint8_t*)0x7fff001feced = t367;
    *(uint8_t*)0x7fff001fecec = t368;
    *(uint8_t*)0x7fff001feceb = t369;
    *(uint8_t*)0x7fff001fecea = t370;
    *(uint8_t*)0x7fff001fece9 = t371;
    *(uint64_t*)0x7fff001fece8 = v4402;

    // 0x140992bd6: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4415;

    // 0x140992be4: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4428;

    // 0x140992c06: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4483;

    // 0x140992c32: movups xmmword ptr [rbx + r14], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x140992c3e: mov dword ptr [rcx + r14], edi
    *(uint32_t*)0x7fff001fecf0 = 0x480f0916;

    // 0x140992c5c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992c5f: mov qword ptr [r12 + r14], r15
    *(uint64_t*)0x7fff001fecf0 = v2856;

    // 0x140992c6b: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint32_t*)0x7fff001fed0c = 0x1;

    // 0x140992c76: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4629;

    // 0x140992d15: cmp esi, eax
    *(bytes<0>*)<sym> = 0x48;

    // 0x140992d2d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992d49: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4896;

    // 0x140992db5: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4920;

    // 0x140992de8: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v5014;

    // 0x140992e43: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140992e50: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5221;

    // 0x140992e58: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5239;

    // 0x140992f74: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xf0;
    *(uint64_t*)0x7fff001fec88 = v5555;

    // 0x140992fc1: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v5644;

    // 0x140992fd0: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v5661;

    // 0x140992fdb: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v5676;

    // 0x140992ff4: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0xb06a0b5e;

    // 0x140992ffe: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5717;

    // 0x140993063: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099306b: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409930ba: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409930c4: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409930dc: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409930eb: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099313a: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x84;
    *(uint8_t*)0x7fff001fecce = 0x3e;
    *(uint8_t*)0x7fff001feccd = 0x5;
    *(uint8_t*)0x7fff001feccc = 0x99;
    *(uint8_t*)0x7fff001feccb = 0x25;
    *(uint8_t*)0x7fff001fecca = 0xcd;
    *(uint8_t*)0x7fff001fecc9 = 0x80;
    *(uint64_t*)0x7fff001fecc8 = v6137;

    // 0x14099319a: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x84;
    *(uint8_t*)0x7fff001fecae = 0x3e;
    *(uint8_t*)0x7fff001fecad = 0x5;
    *(uint8_t*)0x7fff001fecac = 0x99;
    *(uint8_t*)0x7fff001fecab = 0x25;
    *(uint8_t*)0x7fff001fecaa = 0xcd;
    *(uint8_t*)0x7fff001feca9 = 0x80;
    *(uint64_t*)0x7fff001feca8 = v6277;

    // 0x1409932e0: and edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t372;

    // 0x1409932e6: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t373;
    *(uint8_t*)0x7fff001fedd6 = t374;
    *(uint8_t*)0x7fff001fedd5 = t375;
    *(uint8_t*)0x7fff001fedd4 = t376;
    *(uint8_t*)0x7fff001fedd3 = t377;
    *(uint8_t*)0x7fff001fedd2 = t378;
    *(uint8_t*)0x7fff001fedd1 = t379;
    *(uint64_t*)0x7fff001fedd0 = v6648;

    // 0x1409933af: add qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x5c;
    *(uint8_t*)0x7fff001fed16 = 0x61;
    *(uint8_t*)0x7fff001fed15 = 0x5e;
    *(uint8_t*)0x7fff001fed14 = 0x91;
    *(uint8_t*)0x7fff001fed13 = 0xfc;
    *(uint8_t*)0x7fff001fed12 = 0x69;
    *(uint8_t*)0x7fff001fed11 = 0xd2;
    *(uint64_t*)0x7fff001fed10 = v4194;

    // 0x1409933c0: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6914;

    // 0x1409933d1: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6889;

    // 0x1409933e5: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v6961;

    // 0x1409933f7: and ecx, r8d
    *(bytes<0>*)<sym> = t380;

    // 0x1409933fd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t381;
    *(uint8_t*)0x7fff001fedf6 = t382;
    *(uint8_t*)0x7fff001fedf5 = t383;
    *(uint8_t*)0x7fff001fedf4 = t384;
    *(uint8_t*)0x7fff001fedf3 = t385;
    *(uint8_t*)0x7fff001fedf2 = t386;
    *(uint8_t*)0x7fff001fedf1 = t387;
    *(uint64_t*)0x7fff001fedf0 = v6990;

    // 0x1409934ef: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7288;

    // 0x140993537: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140993582: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7467;

    // 0x14099360b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7637;

    // 0x140993622: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc7ea029c5b8ce56c;

    // 0x140993628: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7683;

    // 0x140993632: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140993686: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xfc;
    *(uint8_t*)0x7fff001fed66 = 0xf3;
    *(uint8_t*)0x7fff001fed65 = 0x4a;
    *(uint8_t*)0x7fff001fed64 = 0x5c;
    *(uint8_t*)0x7fff001fed63 = 0x49;
    *(uint8_t*)0x7fff001fed62 = 0x2d;
    *(uint8_t*)0x7fff001fed61 = 0x7e;
    *(uint64_t*)0x7fff001fed60 = v7778;

    // 0x140993691: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1409936d1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x71;
    *(uint8_t*)0x7fff001fed6e = 0xc2;
    *(uint8_t*)0x7fff001fed6d = 0xfb;
    *(uint8_t*)0x7fff001fed6c = 0x96;
    *(uint8_t*)0x7fff001fed6b = 0xf6;
    *(uint8_t*)0x7fff001fed6a = 0xfa;
    *(uint8_t*)0x7fff001fed69 = 0xe;
    *(uint64_t*)0x7fff001fed68 = v7867;

    // 0x1409936db: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140993737: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x8;
    *(uint8_t*)0x7fff001fed3e = 0x4b;
    *(uint8_t*)0x7fff001fed3d = 0x7e;
    *(uint8_t*)0x7fff001fed3c = 0x35;
    *(uint8_t*)0x7fff001fed3b = 0xbe;
    *(uint8_t*)0x7fff001fed3a = 0x9f;
    *(uint8_t*)0x7fff001fed39 = 0x66;
    *(uint64_t*)0x7fff001fed38 = v7977;

    // 0x140993755: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8031;

    // 0x14099378e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8107;

    // 0x140993799: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t388;
    *(uint8_t*)0x7fff001fedde = t389;
    *(uint8_t*)0x7fff001feddd = t390;
    *(uint8_t*)0x7fff001feddc = t391;
    *(uint8_t*)0x7fff001feddb = t392;
    *(uint8_t*)0x7fff001fedda = t393;
    *(uint8_t*)0x7fff001fedd9 = t394;
    *(uint64_t*)0x7fff001fedd8 = v8129;

    // 0x14099387d: imul r10d, dword ptr [rbp - 0x90], 0xa598f417
    *(bytes<0>*)<sym> = t395;

    // 0x140993893: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8419;

    // 0x1409938a3: and edx, edi
    *(bytes<0>*)<sym> = t396;

    // 0x1409938a9: dec r11d
    *(bytes<0>*)<sym> = t397;

    // 0x1409938ac: and r11d, edi
    *(bytes<0>*)<sym> = t398;

    // 0x1409938b2: shr r9d, 0xf
    *(bytes<0>*)<sym> = t399;

    // 0x1409938b8: cmp ax, dx
    *(bytes<0>*)<sym> = t400;

    // 0x1409938be: lea r14d, [rcx + r9]
    *(bytes<0>*)<sym> = t401;

    // 0x1409938c5: and r15d, edi
    *(bytes<0>*)<sym> = t402;

    // 0x1409938cb: cmp dx, r11w
    *(bytes<0>*)<sym> = t403;

    // 0x1409938d3: lea edx, [r8 + rdi]
    *(bytes<0>*)<sym> = t404;

    // 0x1409938d7: add edx, r14d
    *(bytes<0>*)<sym> = t405;

    // 0x1409938dd: shl edx, 0xf
    *(bytes<0>*)<sym> = t406;

    // 0x1409938e0: or edx, r11d
    *(bytes<0>*)<sym> = t407;

    // 0x1409938e3: and r12d, edi
    *(bytes<0>*)<sym> = t408;

    // 0x1409938e9: shr r14d, 0x1e
    *(bytes<0>*)<sym> = t409;

    // 0x1409938ed: test r15d, r15d
    *(bytes<0>*)<sym> = v8494;

    // 0x1409938f7: cmp r15w, r12w
    *(bytes<0>*)<sym> = t410;

    // 0x14099390d: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8595;

    // 0x140993919: lea r15d, [r14 + rax]
    *(bytes<0>*)<sym> = t411;

    // 0x14099392a: movzx r8d, r15b
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x14099392e: shl r8d, 0x1e
    *(bytes<0>*)<sym> = t414;

    // 0x140993937: and edx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x140993961: or edx, r8d
    *(bytes<0>*)<sym> = t416;

    // 0x14099396e: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0xce;
    *(uint8_t*)0x7fff001fed76 = 0x5b;
    *(uint8_t*)0x7fff001fed75 = 0x19;
    *(uint8_t*)0x7fff001fed74 = 0x44;
    *(uint8_t*)0x7fff001fed73 = 0xfe;
    *(uint8_t*)0x7fff001fed72 = 0x2e;
    *(uint8_t*)0x7fff001fed71 = 0x13;
    *(uint64_t*)0x7fff001fed70 = v8725;

    // 0x1409939a1: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xf7;
    *(uint8_t*)0x7fff001fed5e = 0x85;
    *(uint8_t*)0x7fff001fed5d = 0x41;
    *(uint8_t*)0x7fff001fed5c = 0x52;
    *(uint8_t*)0x7fff001fed5b = 0xa9;
    *(uint8_t*)0x7fff001fed5a = 0x27;
    *(uint8_t*)0x7fff001fed59 = 0xfe;
    *(uint64_t*)0x7fff001fed58 = v8789;

    // 0x1409939c6: lea r13d, [r8 + r10]
    *(bytes<0>*)<sym> = t417;

    // 0x1409939ca: add r13d, 0x2f6d0af1
    *(bytes<0>*)<sym> = t418;

    // 0x1409939dd: and r13d, edi
    *(bytes<0>*)<sym> = t419;

    // 0x1409939ef: cmp ax, r13w
    *(bytes<0>*)<sym> = t420;

    // 0x140993a0b: mov word ptr [r15 + rax], bx
    *(uint8_t*)0x7fff001fecf1 = 0xb;
    *(uint16_t*)0x7fff001fecf0 = 0xb5e;

    // 0x140993a10: add r9d, r11d
    *(bytes<0>*)<sym> = t421;

    // 0x140993a13: add r10d, r9d
    *(bytes<0>*)<sym> = t422;

    // 0x140993a16: and edi, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x140993a19: shl r10d, 0xf
    *(bytes<0>*)<sym> = t424;

    // 0x140993a1d: or r10d, r13d
    *(bytes<0>*)<sym> = t425;

    // 0x140993a27: cmp cx, di
    *(bytes<0>*)<sym> = t426;

    // 0x140993a2d: test r9d, 0x7fff
    *(bytes<0>*)<sym> = t427;

    // 0x140993a45: and r10d, eax
    *(bytes<0>*)<sym> = t428;

    // 0x140993a48: movzx eax, r11b
    *(bytes<0>*)<sym> = t429;
    *(bytes<0>*)<sym> = t430;

    // 0x140993a4c: shl eax, 0x1e
    *(bytes<0>*)<sym> = t431;

    // 0x140993a4f: or r10d, eax
    *(bytes<0>*)<sym> = t432;

    // 0x140993a93: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9090;

    // 0x140993aa1: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xb0;
    *(uint8_t*)0x7fff001fed4a = 0x69;
    *(uint8_t*)0x7fff001fed49 = 0xe6;
    *(uint64_t*)0x7fff001fed48 = v9113;

    // 0x140993b21: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t433;
    *(uint8_t*)0x7fff001feda6 = t434;
    *(uint8_t*)0x7fff001feda5 = t435;
    *(uint8_t*)0x7fff001feda4 = t436;
    *(uint8_t*)0x7fff001feda3 = t437;
    *(uint8_t*)0x7fff001feda2 = t438;
    *(uint8_t*)0x7fff001feda1 = t439;
    *(uint64_t*)0x7fff001feda0 = v9309;

    // 0x140993bab: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9459;

    // 0x140993c61: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9565;

    // 0x140993c70: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9681;

    // 0x140993c77: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9700;

    // 0x140993d43: cmp rdi, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140993d74: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x76;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x61;
    *(uint8_t*)0x7fff001fed24 = 0xb9;
    *(uint8_t*)0x7fff001fed23 = 0xb8;
    *(uint8_t*)0x7fff001fed22 = 0x2d;
    *(uint8_t*)0x7fff001fed21 = 0xb;
    *(uint64_t*)0x7fff001fed20 = v9962;

    // 0x140993dc0: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t440;
    *(uint8_t*)0x7fff001fed36 = t441;
    *(uint8_t*)0x7fff001fed35 = t442;
    *(uint8_t*)0x7fff001fed34 = t443;
    *(uint8_t*)0x7fff001fed33 = t444;
    *(uint8_t*)0x7fff001fed32 = t445;
    *(uint8_t*)0x7fff001fed31 = t446;
    *(uint64_t*)0x7fff001fed30 = v10110;

    // 0x140993e16: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t447;
    *(uint8_t*)0x7fff001fed8e = t448;
    *(uint8_t*)0x7fff001fed8d = t449;
    *(uint8_t*)0x7fff001fed8c = t450;
    *(uint8_t*)0x7fff001fed8b = t451;
    *(uint8_t*)0x7fff001fed8a = t452;
    *(uint8_t*)0x7fff001fed89 = t453;
    *(uint64_t*)0x7fff001fed88 = v10201;

    // 0x140993e5d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t454;
    *(uint8_t*)0x7fff001fed9e = t455;
    *(uint8_t*)0x7fff001fed9d = t456;
    *(uint8_t*)0x7fff001fed9c = t457;
    *(uint8_t*)0x7fff001fed9b = t458;
    *(uint8_t*)0x7fff001fed9a = t459;
    *(uint8_t*)0x7fff001fed99 = t460;
    *(uint64_t*)0x7fff001fed98 = v10260;

    // 0x140993ec9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t461;
    *(uint8_t*)0x7fff001fedae = t462;
    *(uint8_t*)0x7fff001fedad = t463;
    *(uint8_t*)0x7fff001fedac = t464;
    *(uint8_t*)0x7fff001fedab = t465;
    *(uint8_t*)0x7fff001fedaa = t466;
    *(uint8_t*)0x7fff001feda9 = t467;
    *(uint64_t*)0x7fff001feda8 = v10367;

    // 0x140993f83: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10593;

    // 0x140993faa: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10624;

    // 0x140994010: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t468;
    *(uint8_t*)0x7fff001fedbe = t469;
    *(uint8_t*)0x7fff001fedbd = t470;
    *(uint8_t*)0x7fff001fedbc = t471;
    *(uint8_t*)0x7fff001fedbb = t472;
    *(uint8_t*)0x7fff001fedba = t473;
    *(uint8_t*)0x7fff001fedb9 = t474;
    *(uint64_t*)0x7fff001fedb8 = v10731;

    // 0x140994037: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t475;
    *(uint8_t*)0x7fff001fedc6 = t476;
    *(uint8_t*)0x7fff001fedc5 = t477;
    *(uint8_t*)0x7fff001fedc4 = t478;
    *(uint8_t*)0x7fff001fedc3 = t479;
    *(uint8_t*)0x7fff001fedc2 = t480;
    *(uint8_t*)0x7fff001fedc1 = t481;
    *(uint64_t*)0x7fff001fedc0 = v10766;

    // 0x140994141: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x84;
    *(uint8_t*)0x7fff001ff00e = 0x3e;
    *(uint8_t*)0x7fff001ff00d = 0x5;
    *(uint8_t*)0x7fff001ff00c = 0x99;
    *(uint8_t*)0x7fff001ff00b = 0x25;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0x80;
    *(uint64_t*)0x7fff001ff008 = v11023;

    // 0x140994158: cmp ebx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140994174: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140994209: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140994230: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14099423e: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t482;
    *(uint8_t*)0x7fff001fee46 = t483;
    *(uint8_t*)0x7fff001fee45 = t484;
    *(uint8_t*)0x7fff001fee44 = t485;
    *(uint8_t*)0x7fff001fee43 = t486;
    *(uint8_t*)0x7fff001fee42 = t487;
    *(uint8_t*)0x7fff001fee41 = t488;
    *(uint64_t*)0x7fff001fee40 = v11316;

    // 0x140994248: mov qword ptr [r8 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
    *(uint64_t*)0x7fff001fee48 = v11329;

    // 0x140994250: mov qword ptr [r8 + 0x10], rdi
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v11342;

    // 0x14099425b: mov qword ptr [r8 + 0x18], rdi
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v11355;

    // 0x140994266: mov qword ptr [r8 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t496;
    *(uint8_t*)0x7fff001fee76 = t497;
    *(uint8_t*)0x7fff001fee75 = t498;
    *(uint8_t*)0x7fff001fee74 = t499;
    *(uint8_t*)0x7fff001fee73 = t500;
    *(uint8_t*)0x7fff001fee72 = t501;
    *(uint8_t*)0x7fff001fee71 = t502;
    *(uint64_t*)0x7fff001fee70 = v11368;

    // 0x140994271: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t503;
    *(uint8_t*)0x7fff001fee96 = t504;
    *(uint8_t*)0x7fff001fee95 = t505;
    *(uint8_t*)0x7fff001fee94 = t506;
    *(uint8_t*)0x7fff001fee93 = t507;
    *(uint8_t*)0x7fff001fee92 = t508;
    *(uint8_t*)0x7fff001fee91 = t509;
    *(uint64_t*)0x7fff001fee90 = v11381;

    // 0x14099427c: mov qword ptr [r8 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t510;
    *(uint8_t*)0x7fff001feece = t511;
    *(uint8_t*)0x7fff001feecd = t512;
    *(uint8_t*)0x7fff001feecc = t513;
    *(uint8_t*)0x7fff001feecb = t514;
    *(uint8_t*)0x7fff001feeca = t515;
    *(uint8_t*)0x7fff001feec9 = t516;
    *(uint64_t*)0x7fff001feec8 = v11394;

    // 0x14099428a: mov qword ptr [r8 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t517;
    *(uint8_t*)0x7fff001fef2e = t518;
    *(uint8_t*)0x7fff001fef2d = t519;
    *(uint8_t*)0x7fff001fef2c = t520;
    *(uint8_t*)0x7fff001fef2b = t521;
    *(uint8_t*)0x7fff001fef2a = t522;
    *(uint8_t*)0x7fff001fef29 = t523;
    *(uint64_t*)0x7fff001fef28 = v11407;

    // 0x140994291: mov qword ptr [r8 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t524;
    *(uint8_t*)0x7fff001fef36 = t525;
    *(uint8_t*)0x7fff001fef35 = t526;
    *(uint8_t*)0x7fff001fef34 = t527;
    *(uint8_t*)0x7fff001fef33 = t528;
    *(uint8_t*)0x7fff001fef32 = t529;
    *(uint8_t*)0x7fff001fef31 = t530;
    *(uint64_t*)0x7fff001fef30 = v10569;

    // 0x14099429c: mov qword ptr [r8 + 0x108], rdi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11431;

    // 0x1409942a7: mov qword ptr [r8 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11444;

    // 0x1409942b2: mov qword ptr [r8 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t531;
    *(uint8_t*)0x7fff001fef96 = t532;
    *(uint8_t*)0x7fff001fef95 = t533;
    *(uint8_t*)0x7fff001fef94 = t534;
    *(uint8_t*)0x7fff001fef93 = t535;
    *(uint8_t*)0x7fff001fef92 = t536;
    *(uint8_t*)0x7fff001fef91 = t537;
    *(uint64_t*)0x7fff001fef90 = v11457;

    // 0x1409942bd: mov qword ptr [r8 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t538;
    *(uint8_t*)0x7fff001fef9e = t539;
    *(uint8_t*)0x7fff001fef9d = t540;
    *(uint8_t*)0x7fff001fef9c = t541;
    *(uint8_t*)0x7fff001fef9b = t542;
    *(uint8_t*)0x7fff001fef9a = t543;
    *(uint8_t*)0x7fff001fef99 = t544;
    *(uint64_t*)0x7fff001fef98 = v11470;

    // 0x1409942c4: mov qword ptr [r8 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v11003;

    // 0x1409942cb: mov qword ptr [r8 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v11011;

    // 0x1409942d7: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409944ba: mov qword ptr [rdi + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v11884;

    // 0x1409944d6: mov qword ptr [rdi + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v12127;

    // 0x1409944dd: mov qword ptr [rdi + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12135;

    // 0x14099452f: mov qword ptr [rdi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xaf;
    *(uint8_t*)0x7fff001fefde = 0x82;
    *(uint8_t*)0x7fff001fefdd = 0xca;
    *(uint8_t*)0x7fff001fefdc = 0x41;
    *(uint8_t*)0x7fff001fefdb = 0xb;
    *(uint8_t*)0x7fff001fefda = 0x2;
    *(uint8_t*)0x7fff001fefd9 = 0xfe;
    *(uint64_t*)0x7fff001fefd8 = v12225;

    // 0x14044d23e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x14044d243;

    // 0x14044d24b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xd2;
    *(uint64_t*)0x7fff001feff8 = 0x14044d24f;

    // 0x843e059925cd8064: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t552;
    *(uint8_t*)0x843e059925cd8064 = t552;

    // 0x843e059925cd8066: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t553;
    *(uint8_t*)0x843e059925cd8064 = t553;

    // 0x843e059925cd8068: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t554;
    *(uint8_t*)0x843e059925cd8064 = t554;

    // 0x843e059925cd806a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t555;
    *(uint8_t*)0x843e059925cd8064 = t555;

    // 0x843e059925cd806c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t556;
    *(uint8_t*)0x843e059925cd8064 = t556;

    // 0x843e059925cd806e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t557;
    *(uint8_t*)0x843e059925cd8064 = t557;

    // 0x843e059925cd8070: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t558;
    *(uint8_t*)0x843e059925cd8064 = t558;

    // 0x843e059925cd8072: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t559;
    *(uint8_t*)0x843e059925cd8064 = t559;

    // 0x843e059925cd8074: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t560;
    *(uint8_t*)0x843e059925cd8064 = t560;

    // 0x843e059925cd8076: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t561;
    *(uint8_t*)0x843e059925cd8064 = t561;

    // 0x843e059925cd8078: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t562;
    *(uint8_t*)0x843e059925cd8064 = t562;

    // 0x843e059925cd807a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t563;
    *(uint8_t*)0x843e059925cd8064 = t563;

    // 0x843e059925cd807c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t564;
    *(uint8_t*)0x843e059925cd8064 = t564;

    // 0x843e059925cd807e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t565;
    *(uint8_t*)0x843e059925cd8064 = t565;

    // 0x843e059925cd8080: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t566;
    *(uint8_t*)0x843e059925cd8064 = t566;

    // 0x843e059925cd8082: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t567;
    *(uint8_t*)0x843e059925cd8064 = t567;

    // 0x843e059925cd8084: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t568;
    *(uint8_t*)0x843e059925cd8064 = t568;

    // 0x843e059925cd8086: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t569;
    *(uint8_t*)0x843e059925cd8064 = t569;

    // 0x843e059925cd8088: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t570;
    *(uint8_t*)0x843e059925cd8064 = t570;

    // 0x843e059925cd808a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t571;
    *(uint8_t*)0x843e059925cd8064 = t571;

    // 0x843e059925cd808c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t572;
    *(uint8_t*)0x843e059925cd8064 = t572;

    // 0x843e059925cd808e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t573;
    *(uint8_t*)0x843e059925cd8064 = t573;

    // 0x843e059925cd8090: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t574;
    *(uint8_t*)0x843e059925cd8064 = t574;

    // 0x843e059925cd8092: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t575;
    *(uint8_t*)0x843e059925cd8064 = t575;

    // 0x843e059925cd8094: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t576;
    *(uint8_t*)0x843e059925cd8064 = t576;

    // 0x843e059925cd8096: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t577;
    *(uint8_t*)0x843e059925cd8064 = t577;

    // 0x843e059925cd8098: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t578;
    *(uint8_t*)0x843e059925cd8064 = t578;

    // 0x843e059925cd809a: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t579;
    *(uint8_t*)0x843e059925cd8064 = t579;

    // 0x843e059925cd809c: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t580;
    *(uint8_t*)0x843e059925cd8064 = t580;

    // 0x843e059925cd809e: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t581;
    *(uint8_t*)0x843e059925cd8064 = t581;

    // 0x843e059925cd80a0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t582;
    *(uint8_t*)0x843e059925cd8064 = t582;

    // 0x843e059925cd80a2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t583;
    *(uint8_t*)0x843e059925cd8064 = t583;

    // 0x843e059925cd80a4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t584;
    *(uint8_t*)0x843e059925cd8064 = t584;

    // 0x843e059925cd80a6: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t585;
    *(uint8_t*)0x843e059925cd8064 = t585;

    // 0x843e059925cd80a8: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t586;
    *(uint8_t*)0x843e059925cd8064 = t586;

    // 0x843e059925cd80aa: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t587;
    *(uint8_t*)0x843e059925cd8064 = t587;

    // 0x843e059925cd80ac: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t588;
    *(uint8_t*)0x843e059925cd8064 = t588;

    // 0x843e059925cd80ae: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t589;
    *(uint8_t*)0x843e059925cd8064 = t589;

    // 0x843e059925cd80b0: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t590;
    *(uint8_t*)0x843e059925cd8064 = t590;

    // 0x843e059925cd80b2: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t591;
    *(uint8_t*)0x843e059925cd8064 = t591;

    // 0x843e059925cd80b4: add byte ptr [rax], al
    *(uint8_t*)0x843e059925cd8064 = t592;
    *(uint8_t*)0x843e059925cd8064 = t592;
```
