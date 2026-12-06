# Devirtualized pseudocode — chain bdll_1803d2b9a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d2b9a` |
| seed | `0x19aeb7e68cca76b6` |
| insns_emulated | `4000` |
| expected_insns | `1247` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1807beeaa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3572 |
| raw mem_writes | 3695 |
| stmts after lifting | 7267 |
| constant-only writes before fold | 4650 |
| constant-only writes after fold  | 4650 |
| byte-stores coalesced | 357 |
| stmts killed by DCE | 3768 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x544a8767690c2e9
   rcx = 0x544a8767690c2e9
   rdx = 0xb93055e53f4aedac
   r12 = 0x7fff001fee40
   r13 = 0x16cf3505405bdffc
   rsp = 0x7fff001fece0
   rip = 0x1807beead
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2835)
    t2 = zext<?>(v2840)
    t3 = (v2848 >> 0x1c)
    t4 = concat(0x0, ((v2866 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2874)
    t6 = (v2883 << 0x1c)
    t7 = (v2841 | v2885)
    t8 = (v2831 >> 0x38)
    t9 = concat(extract<63:8>(v2875), ((v2911 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2866 == 1) ? 0x1 : 0x0) & ((v2911 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2866 == 1) ? 0x1 : 0x0) & ((v2911 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2899)))
   t12 = zext<?>(v2931)
   t13 = (v2932 << 0x38)
   t14 = (v2892 & v2941)
   t15 = (v2943 | v2934)
   t16 = (v3038 - v2950)
   t17 = (v3030 * v2055)
   t18 = (v3570 + v3134)
   t19 = (v3582 ^ v3580)
   t20 = (v3586 * v3580)
   t21 = (v3597 >> 0x3c)
   t22 = (v3606 >> 0x20)
   t23 = (v3608 >> (zext<64>(extract<7:0>(v3599)) & 0x3f))
   t24 = (v3615 ^ v3593)
   t25 = (v3632 * v3580)
   t26 = (v3645 ^ v3643)
   t27 = (v3649 * v3643)
   t28 = (v3660 >> 0x3c)
   t29 = (v3669 >> 0x20)
   t30 = (v3671 >> (zext<64>(extract<7:0>(v3662)) & 0x3f))
   t31 = (v3678 ^ v3656)
   t32 = (v3685 * v3643)
   t33 = (v3692 ^ v3639)
   t34 = (v3711 ^ v3702)
   t35 = concat(0x0, ((v3725 == 0) ? 0x1 : 0x0))
   t36 = (v3742 ^ v3740)
   t37 = (v3757 * v3740)
   t38 = (v3768 >> 0x3c)
   t39 = (v3777 >> 0x20)
   t40 = (v3779 >> (zext<64>(extract<7:0>(v3770)) & 0x3f))
   t41 = (v3786 ^ v3764)
   t42 = (v3793 * v3740)
   t43 = (v3800 ^ v3709)
   t44 = (v3822 ^ v3804)
   t45 = concat(0x0, ((v3836 == 0) ? 0x1 : 0x0))
   t46 = (v3831 | v3720)
   t47 = concat(0x0, ((v3863 == 1) ? 0x1 : 0x0))
   t48 = (v3744 ^ v3867)
   t49 = (v3869 * v3867)
   t50 = (v3880 >> 0x3c)
   t51 = (v3889 >> 0x20)
   t52 = (v3891 >> (zext<64>(extract<7:0>(v3882)) & 0x3f))
   t53 = (v3898 ^ v3876)
   t54 = (v3905 * v3867)
   t55 = (v3912 ^ v3709)
   t56 = concat(0x0, ((v3938 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, ((v3938 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v3957)
   t59 = (v3624 * v3958)
   t60 = (v4046 - v4000)
   t61 = (v4054 + v4062)
   t62 = (v4072 + v4000)
   t63 = (v4123 * v3969)
   t64 = (v4143 + v4135)
   t65 = (v4159 - v4034)
   t66 = (v4161 - v4155)
   t67 = (v4155 + v4034)
   t68 = (v5385 * v5444)
   t69 = (v5446 + v5438)
   t70 = (v5450 - v5440)
   t71 = (v5468 + v5488)
   t72 = (v5478 - v5488)
   t73 = (v6360 ^ v6358)
   t74 = (v6362 * v6358)
   t75 = (v6373 >> 0x3c)
   t76 = (v6382 >> 0x20)
   t77 = (v6384 >> (zext<64>(extract<7:0>(v6375)) & 0x3f))
   t78 = zext<?>(v6398)
   t79 = (v6391 ^ v6369)
   t80 = (v6417 * v6358)
   t81 = (v6424 ^ v3709)
   t82 = (v6458 - v6450)
   t83 = (v6510 + v6460)
   t84 = (v6512 * v6399)
   t85 = (v6450 + v6667)
   t86 = (v6684 - v6682)
   t87 = (v6891 - v6667)
   t88 = (v6915 + v6907)
   t89 = (v6682 + v2792)
   t90 = (v6941 + v6933)
   t91 = (v7014 - v7016)
   t92 = (v7528 | v7535)
   t93 = (v7557 * v7546)
   t94 = (v7569 - v7565)
   t95 = (v7634 ^ v3147)
   t96 = (v7643 - v7636)
   t97 = (v7636 + v7657)
   t98 = (v7669 - v7661)
   t99 = (v7626 + v7671)
  t100 = (v7657 + v7687)
  t101 = (v7645 - v7691)
  t102 = (v7716 - v7661)
  t103 = (v7718 + v7709)
  t104 = (v7661 + v7687)
  t105 = (v7726 - v7687)
  t106 = (v7766 - v7750)
  t107 = (v7768 * v7535)
  t108 = (v7758 - v7776)
  t109 = (v7790 + v7788)
  t110 = (v7776 + v7750)
  t111 = (v8058 - v8048)
  t112 = (v8042 - v8044)
  t113 = (v8072 - v8068)
  t114 = (v8101 ^ v3147)
  t115 = (v8109 - v8048)
  t116 = -(v8048)
  t117 = (v8136 - v8068)
  t118 = (v8152 + v8144)
  t119 = (v8044 + v7970)
  t120 = (v8162 + v8024)
  t121 = (v8178 - v8068)
  t122 = (v8170 + v8068)
  t123 = (v8154 * v6399)
  t124 = (v8186 - v8210)
  t125 = (v8202 + v8210)
  t126 = (v8230 | v3940)
  t127 = (v8250 | v8232)
  t128 = (v8289 * v8257)
  t129 = (v8369 ^ v8365)
  t130 = (v8371 * v8365)
  t131 = (v8382 >> 0x3c)
  t132 = (v8391 >> 0x20)
  t133 = (v8393 >> (zext<64>(extract<7:0>(v8384)) & 0x3f))
  t134 = (v8400 ^ v8378)
  t135 = (v8419 * v8365)
  t136 = (v8432 ^ v8430)
  t137 = (v8434 * v8430)
  t138 = (v8445 >> 0x3c)
  t139 = (v8454 >> 0x20)
  t140 = (v8456 >> (zext<64>(extract<7:0>(v8447)) & 0x3f))
  t141 = (v8463 ^ v8441)
  t142 = (v8470 * v8430)
  t143 = (v8477 ^ v8426)
  t144 = (v8488 ^ v8481)
  t145 = (v8507 * v8490)
  t146 = (v8518 + v8514)
  t147 = (v8520 + v8588)
  t148 = (v8596 * v8628)
  t149 = (v8604 - v8630)
  t150 = (v8648 | v8628)
  t151 = (v8679 * v8662)
  t152 = (v8731 + v8630)
  t153 = (v8747 + v8739)
  t154 = (v8778 * v8257)
  t155 = (v8790 + v8786)
  t156 = (v8813 - v8811)
  t157 = (v8823 + v8815)
  t158 = (v8825 * v8628)
  t159 = (v8845 + v8853)
  t160 = (v8936 * v8628)
  t161 = (v8926 - v8944)
  t162 = (v8956 + v8948)
  t163 = (v8978 + v8970)
  t164 = (v9008 + v8944)
  t165 = (v9040 + v9032)
  t166 = (v9042 + v6968)
  t167 = (v9198 * v9196)
  t168 = (v9204 >> 0x20)
  t169 = (v9213 >> 0x3c)
  t170 = (v9206 >> (zext<64>(extract<7:0>(v9215)) & 0x3f))
  t171 = concat(v1295, v1293, v1291, v1289, v1287, v1285, v1283, v1281)
  t172 = (v10140 - v10027)
  t173 = (v16890 - v16883)
  t174 = (v16900 + v16892)
  t175 = (v17156 + v17150)
  t176 = (v17185 - v17183)
  t177 = (v17203 - v17201)
  t178 = (v17300 - v17201)
  t179 = (v17454 - v17472)
  t180 = (v17490 + v17480)
  t181 = (v17527 ^ v17535)
  t182 = (v17537 - v17201)
  t183 = zext<?>(v17819)
  t184 = zext<?>(v17827)
  t185 = zext<?>(v17836)
  t186 = zext<?>(v17841)
  t187 = (v17850 >> 0x1e)
  t188 = zext<?>(v17868)
  t189 = zext<?>(v17923)
  t190 = zext<?>(v17928)
  t191 = zext<?>(v17936)
  t192 = zext<?>(v17944)
  t193 = (v17535 >> 0x1f)
  t194 = zext<?>(v17968)
  t195 = zext<?>(v17971)
  t196 = concat(0x0, (((~(v17988) & ~(v17992)) == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, (((~(v18005) & ~(v18009)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v18013)
  t199 = zext<?>(v18024)
  t200 = zext<?>(v18033)
  t201 = (v18034 << 0x1f)
  t202 = (v17945 | v18044)
  t203 = (v18058 >> 0x3d)
  t204 = zext<?>(v18087)
  t205 = zext<?>(v18097)
  t206 = zext<?>(v18105)
  t207 = (v18113 >> 0x3e)
  t208 = concat(extract<63:8>(v17972), (((~(v18131) & ~(v18135)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v18139)
  t210 = concat(extract<63:8>(v18140), ((v18153 == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, ((((~(v17988) & ~(v17992)) == 1) ? 0x1 : 0x0) & ((v18153 == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, (((((~(v17988) & ~(v17992)) == 1) ? 0x1 : 0x0) & ((v18153 == 1) ? 0x1 : 0x0)) | (((~(v18131) & ~(v18135)) == 1) ? 0x1 : 0x0)))
  t213 = concat(extract<63:8>(v18140), (((~(v18173) & ~(v18177)) == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v18181)
  t215 = zext<?>(v18190)
  t216 = concat(extract<63:8>(v18191), ((v18204 == 1) ? 0x1 : 0x0))
  t217 = concat(0x0, ((((~(v18005) & ~(v18009)) == 1) ? 0x1 : 0x0) & ((v18204 == 1) ? 0x1 : 0x0)))
  t218 = concat(0x0, (((((~(v18005) & ~(v18009)) == 1) ? 0x1 : 0x0) & ((v18204 == 1) ? 0x1 : 0x0)) | (((~(v18173) & ~(v18177)) == 1) ? 0x1 : 0x0)))
  t219 = concat(0x0, ((((((~(v18005) & ~(v18009)) == 1) ? 0x1 : 0x0) & ((v18204 == 1) ? 0x1 : 0x0)) | (((~(v18173) & ~(v18177)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18087)))
  t220 = concat(0x0, (0x2 + extract<7:0>(v18115)))
  t221 = concat(0x0, ((0x2 + extract<7:0>(v18115)) + (((((~(v17988) & ~(v17992)) == 1) ? 0x1 : 0x0) & ((v18153 == 1) ? 0x1 : 0x0)) | (((~(v18131) & ~(v18135)) == 1) ? 0x1 : 0x0))))
  t222 = concat(0x0, (((0x2 + extract<7:0>(v18115)) + (((((~(v17988) & ~(v17992)) == 1) ? 0x1 : 0x0) & ((v18153 == 1) ? 0x1 : 0x0)) | (((~(v18131) & ~(v18135)) == 1) ? 0x1 : 0x0))) - ((((((~(v18005) & ~(v18009)) == 1) ? 0x1 : 0x0) & ((v18204 == 1) ? 0x1 : 0x0)) | (((~(v18173) & ~(v18177)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18087))))
  t223 = zext<?>(v18255)
  t224 = (v18256 << 0x3e)
  t225 = (v18051 & v18265)
  t226 = (v18267 | v18258)
  t227 = (v18274 - v17610)
  t228 = (v18387 + v10267)
  t229 = (v18402 - v18394)
  t230 = (v18404 + v18412)
  t231 = -(v18439)
  t232 = (v18449 - v18420)
  t233 = (v18368 ^ v10280)
  t234 = (v18463 - v18420)
  t235 = (v18489 + v18412)
  t236 = (v18532 + v18524)
  t237 = (v18534 + v18381)
  t238 = (v18591 + v18505)
  t239 = (v19616 + v19626)
  t240 = (v19633 + v19641)
  t241 = (v19668 + v19649)
  t242 = (v19692 + v19633)
  t243 = concat(extract<63:8>(v19898), 0x0)
  t244 = (v19946 + v18633)
  t245 = (v19970 + v19649)
  t246 = (v20060 + v20052)
  t247 = -(v20095)
  t248 = (v20122 - v20095)
  t249 = (v20274 ^ v10280)
  t250 = (v20289 - v20282)
  t251 = (v20282 + v20308)
  t252 = (v20328 - v20312)
  t253 = (v20324 - v20312)
  t254 = (v20354 - v20312)
  t255 = (v20352 - v20312)
  t256 = (v20291 - v20406)
  t257 = -(v20533)
  t258 = (v20551 - v20533)
  t259 = -(v20632)
  t260 = (v20709 + v20687)
  t261 = (v20732 + v20724)
  t262 = (v20687 + v20751)
  t263 = (v20832 + v20812)
  t264 = (v21027 - v21025)
  t265 = (v22117 * v22115)
  t266 = (v22123 >> 0x20)
  t267 = (v22132 >> 0x3c)
  t268 = (v22125 >> (zext<64>(extract<7:0>(v22134)) & 0x3f))
  t269 = (v22141 ^ v22119)
  t270 = (v22148 * v22115)
  t271 = (v22155 ^ v22113)
  t272 = concat(v1279, v1277, v1275, v1273, v1271, v1269, v1267, v1265)
  t273 = (v22168 * v22159)
  t274 = (v22174 ^ v22170)
  t275 = zext<?>(v23009)
  t276 = zext<?>(v23014)
  t277 = (v23022 >> 0x1c)
  t278 = concat(0x0, ((v23040 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v23048)
  t280 = (v23057 << 0x1c)
  t281 = (v23015 | v23059)
  t282 = (v23005 >> 0x38)
  t283 = concat(extract<63:8>(v23049), ((v23085 == 1) ? 0x1 : 0x0))
  t284 = concat(0x0, (((v23040 == 1) ? 0x1 : 0x0) & ((v23085 == 1) ? 0x1 : 0x0)))
  t285 = concat(0x0, ((((v23040 == 1) ? 0x1 : 0x0) & ((v23085 == 1) ? 0x1 : 0x0)) + extract<7:0>(v23073)))
  t286 = zext<?>(v23105)
  t287 = (v23106 << 0x38)
  t288 = (v23066 & v23115)
  t289 = (v23117 | v23108)
  t290 = (v23212 - v23124)
  t291 = (v23204 * v22023)
  t292 = (v23744 + v23308)
  t293 = (v23756 ^ v23754)
  t294 = (v23760 * v23754)
  t295 = (v23771 >> 0x3c)
  t296 = (v23780 >> 0x20)
  t297 = (v23782 >> (zext<64>(extract<7:0>(v23773)) & 0x3f))
  t298 = (v23789 ^ v23767)
  t299 = (v23806 * v23754)
  t300 = (v23819 ^ v23817)
  t301 = (v23823 * v23817)
  t302 = (v23834 >> 0x3c)
  t303 = (v23843 >> 0x20)
  t304 = (v23845 >> (zext<64>(extract<7:0>(v23836)) & 0x3f))
  t305 = (v23852 ^ v23830)
  t306 = (v23859 * v23817)
  t307 = (v23866 ^ v23813)
  t308 = (v23885 ^ v23876)
  t309 = concat(0x0, ((v23899 == 0) ? 0x1 : 0x0))
  t310 = (v23916 ^ v23914)
  t311 = (v23931 * v23914)
  t312 = (v23942 >> 0x3c)
  t313 = (v23951 >> 0x20)
  t314 = (v23953 >> (zext<64>(extract<7:0>(v23944)) & 0x3f))
  t315 = (v23960 ^ v23938)
  t316 = (v23967 * v23914)
  t317 = (v23974 ^ v23883)
  t318 = (v23996 ^ v23978)
  t319 = concat(0x0, ((v24010 == 0) ? 0x1 : 0x0))
  t320 = (v24005 | v23894)
  t321 = concat(0x0, ((v24037 == 1) ? 0x1 : 0x0))
  t322 = (v23918 ^ v24041)
  t323 = (v24043 * v24041)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2050)
  t332 = extract<55:48>(v2050)
  t333 = extract<47:40>(v2050)
  t334 = extract<39:32>(v2050)
  t335 = extract<31:24>(v2050)
  t336 = extract<23:16>(v2050)
  t337 = extract<15:8>(v2050)
  t338 = extract<63:56>(v2056)
  t339 = extract<55:48>(v2056)
  t340 = extract<47:40>(v2056)
  t341 = extract<39:32>(v2056)
  t342 = extract<31:24>(v2056)
  t343 = extract<23:16>(v2056)
  t344 = extract<15:8>(v2056)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v2055)
  t360 = extract<55:48>(v2055)
  t361 = extract<47:40>(v2055)
  t362 = extract<39:32>(v2055)
  t363 = extract<31:24>(v2055)
  t364 = extract<23:16>(v2055)
  t365 = extract<15:8>(v2055)
  t366 = extract<63:56>(v2054)
  t367 = extract<55:48>(v2054)
  t368 = extract<47:40>(v2054)
  t369 = extract<39:32>(v2054)
  t370 = extract<31:24>(v2054)
  t371 = extract<23:16>(v2054)
  t372 = extract<15:8>(v2054)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2247)
  t381 = extract<55:48>(v2247)
  t382 = extract<47:40>(v2247)
  t383 = extract<39:32>(v2247)
  t384 = extract<31:24>(v2247)
  t385 = extract<23:16>(v2247)
  t386 = extract<15:8>(v2247)
  t387 = extract<63:56>(v2058)
  t388 = extract<55:48>(v2058)
  t389 = extract<47:40>(v2058)
  t390 = extract<39:32>(v2058)
  t391 = extract<31:24>(v2058)
  t392 = extract<23:16>(v2058)
  t393 = extract<15:8>(v2058)
  t394 = extract<63:56>(v2053)
  t395 = extract<55:48>(v2053)
  t396 = extract<47:40>(v2053)
  t397 = extract<39:32>(v2053)
  t398 = extract<31:24>(v2053)
  t399 = extract<23:16>(v2053)
  t400 = extract<15:8>(v2053)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v2805)
  t409 = extract<55:48>(v2805)
  t410 = extract<47:40>(v2805)
  t411 = extract<39:32>(v2805)
  t412 = extract<31:24>(v2805)
  t413 = extract<23:16>(v2805)
  t414 = extract<15:8>(v2805)
  t415 = extract<63:56>(v2818)
  t416 = extract<55:48>(v2818)
  t417 = extract<47:40>(v2818)
  t418 = extract<39:32>(v2818)
  t419 = extract<31:24>(v2818)
  t420 = extract<23:16>(v2818)
  t421 = extract<15:8>(v2818)
  t422 = extract<31:0>((0x30 + v2831))
  t423 = (v2835 & 0xfffffff)
  t424 = (v2840 - 0x30)
  t425 = (extract<31:0>(v2850) + extract<31:0>(v2872))
  t426 = (v2874 & 0xfffffff)
  t427 = ((((v2866 == 1) ? 0x1 : 0x0) & ((v2911 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2899))
  t428 = zext<?>(v2930)
  t429 = extract<63:56>(v3069)
  t430 = extract<55:48>(v3069)
  t431 = extract<47:40>(v3069)
  t432 = extract<39:32>(v3069)
  t433 = extract<31:24>(v3069)
  t434 = extract<23:16>(v3069)
  t435 = extract<15:8>(v3069)
  t436 = extract<63:56>(v3082)
  t437 = extract<55:48>(v3082)
  t438 = extract<47:40>(v3082)
  t439 = extract<39:32>(v3082)
  t440 = extract<31:24>(v3082)
  t441 = extract<23:16>(v3082)
  t442 = extract<15:8>(v3082)
  t443 = extract<63:56>(v3108)
  t444 = extract<55:48>(v3108)
  t445 = extract<47:40>(v3108)
  t446 = extract<39:32>(v3108)
  t447 = extract<31:24>(v3108)
  t448 = extract<23:16>(v3108)
  t449 = extract<15:8>(v3108)
  t450 = extract<63:56>(v3121)
  t451 = extract<55:48>(v3121)
  t452 = extract<47:40>(v3121)
  t453 = extract<39:32>(v3121)
  t454 = extract<31:24>(v3121)
  t455 = extract<23:16>(v3121)
  t456 = extract<15:8>(v3121)
  t457 = extract<63:56>(v3147)
  t458 = extract<55:48>(v3147)
  t459 = extract<47:40>(v3147)
  t460 = extract<39:32>(v3147)
  t461 = extract<31:24>(v3147)
  t462 = extract<23:16>(v3147)
  t463 = extract<15:8>(v3147)
  t464 = extract<63:56>(v3647)
  t465 = extract<55:48>(v3647)
  t466 = extract<47:40>(v3647)
  t467 = extract<39:32>(v3647)
  t468 = extract<31:24>(v3647)
  t469 = extract<23:16>(v3647)
  t470 = extract<15:8>(v3647)
  t471 = extract<63:56>(v3709)
  t472 = extract<55:48>(v3709)
  t473 = extract<47:40>(v3709)
  t474 = extract<39:32>(v3709)
  t475 = extract<31:24>(v3709)
  t476 = extract<23:16>(v3709)
  t477 = extract<15:8>(v3709)
  t478 = (v3916 - v3923)
  t479 = (extract<31:0>(v3955) & extract<31:0>(v3865))
  t480 = extract<63:56>(v3958)
  t481 = extract<55:48>(v3958)
  t482 = extract<47:40>(v3958)
  t483 = extract<39:32>(v3958)
  t484 = extract<31:24>(v3957)
  t485 = extract<23:16>(v3957)
  t486 = extract<15:8>(v3957)
  t487 = extract<63:56>(v4177)
  t488 = extract<55:48>(v4177)
  t489 = extract<47:40>(v4177)
  t490 = extract<39:32>(v4177)
  t491 = extract<31:24>(v4177)
  t492 = extract<23:16>(v4177)
  t493 = extract<15:8>(v4177)
  t494 = extract<63:56>(v5492)
  t495 = extract<55:48>(v5492)
  t496 = extract<47:40>(v5492)
  t497 = extract<39:32>(v5492)
  t498 = extract<31:24>(v5492)
  t499 = extract<23:16>(v5492)
  t500 = extract<15:8>(v5492)
  t501 = (v3957 & 0x1)
  t502 = extract<63:56>(v6399)
  t503 = extract<55:48>(v6399)
  t504 = extract<47:40>(v6399)
  t505 = extract<39:32>(v6399)
  t506 = extract<31:24>(v6398)
  t507 = extract<23:16>(v6398)
  t508 = extract<15:8>(v6398)
  t509 = extract<63:56>(v6428)
  t510 = extract<55:48>(v6428)
  t511 = extract<47:40>(v6428)
  t512 = extract<39:32>(v6428)
  t513 = extract<31:24>(v6428)
  t514 = extract<23:16>(v6428)
  t515 = extract<15:8>(v6428)
  t516 = extract<63:56>(v6968)
  t517 = extract<55:48>(v6968)
  t518 = extract<47:40>(v6968)
  t519 = extract<39:32>(v6968)
  t520 = extract<31:24>(v6968)
  t521 = extract<23:16>(v6968)
  t522 = extract<15:8>(v6968)
  t523 = extract<63:56>(v7037)
  t524 = extract<55:48>(v7037)
  t525 = extract<47:40>(v7037)
  t526 = extract<39:32>(v7037)
  t527 = extract<31:24>(v7037)
  t528 = extract<23:16>(v7037)
  t529 = extract<15:8>(v7037)
  t530 = extract<63:56>(v7892)
  t531 = extract<55:48>(v7892)
  t532 = extract<47:40>(v7892)
  t533 = extract<39:32>(v7892)
  t534 = extract<31:24>(v7892)
  t535 = extract<23:16>(v7892)
  t536 = extract<15:8>(v7892)
  t537 = extract<63:56>(v7905)
  t538 = extract<55:48>(v7905)
  t539 = extract<47:40>(v7905)
  t540 = extract<39:32>(v7905)
  t541 = extract<31:24>(v7905)
  t542 = extract<23:16>(v7905)
  t543 = extract<15:8>(v7905)
  t544 = extract<63:56>(v7605)
  t545 = extract<55:48>(v7605)
  t546 = extract<47:40>(v7605)
  t547 = extract<39:32>(v7605)
  t548 = extract<31:24>(v7605)
  t549 = extract<23:16>(v7605)
  t550 = extract<15:8>(v7605)
  t551 = extract<63:56>(v7812)
  t552 = extract<55:48>(v7812)
  t553 = extract<47:40>(v7812)
  t554 = extract<39:32>(v7812)
  t555 = extract<31:24>(v7812)
  t556 = extract<23:16>(v7812)
  t557 = extract<15:8>(v7812)
  t558 = extract<63:56>(v8301)
  t559 = extract<55:48>(v8301)
  t560 = extract<47:40>(v8301)
  t561 = extract<39:32>(v8301)
  t562 = extract<31:24>(v8301)
  t563 = extract<23:16>(v8301)
  t564 = extract<15:8>(v8301)
  t565 = extract<63:56>(v8327)
  t566 = extract<55:48>(v8327)
  t567 = extract<47:40>(v8327)
  t568 = extract<39:32>(v8327)
  t569 = extract<31:24>(v8327)
  t570 = extract<23:16>(v8327)
  t571 = extract<15:8>(v8327)
  t572 = extract<63:56>(v8699)
  t573 = extract<55:48>(v8699)
  t574 = extract<47:40>(v8699)
  t575 = extract<39:32>(v8699)
  t576 = extract<31:24>(v8699)
  t577 = extract<23:16>(v8699)
  t578 = extract<15:8>(v8699)
  t579 = extract<63:56>(v8718)
  t580 = extract<55:48>(v8718)
  t581 = extract<47:40>(v8718)
  t582 = extract<39:32>(v8718)
  t583 = extract<31:24>(v8718)
  t584 = extract<23:16>(v8718)
  t585 = extract<15:8>(v8718)
  t586 = extract<63:56>(v8757)
  t587 = extract<55:48>(v8757)
  t588 = extract<47:40>(v8757)
  t589 = extract<39:32>(v8757)
  t590 = extract<31:24>(v8757)
  t591 = extract<23:16>(v8757)
  t592 = extract<15:8>(v8757)
  t593 = extract<63:56>(v8792)
  t594 = extract<55:48>(v8792)
  t595 = extract<47:40>(v8792)
  t596 = extract<39:32>(v8792)
  t597 = extract<31:24>(v8792)
  t598 = extract<23:16>(v8792)
  t599 = extract<15:8>(v8792)
  t600 = extract<63:56>(v8857)
  t601 = extract<55:48>(v8857)
  t602 = extract<47:40>(v8857)
  t603 = extract<39:32>(v8857)
  t604 = extract<31:24>(v8857)
  t605 = extract<23:16>(v8857)
  t606 = extract<15:8>(v8857)
  t607 = extract<63:56>(v9126)
  t608 = extract<55:48>(v9126)
  t609 = extract<47:40>(v9126)
  t610 = extract<39:32>(v9126)
  t611 = extract<31:24>(v9126)
  t612 = extract<23:16>(v9126)
  t613 = extract<15:8>(v9126)
  t614 = extract<63:56>(v9084)
  t615 = extract<55:48>(v9084)
  t616 = extract<47:40>(v9084)
  t617 = extract<39:32>(v9084)
  t618 = extract<31:24>(v9084)
  t619 = extract<23:16>(v9084)
  t620 = extract<15:8>(v9084)
  t621 = extract<63:56>(v9248)
  t622 = extract<55:48>(v9248)
  t623 = extract<47:40>(v9248)
  t624 = extract<39:32>(v9248)
  t625 = extract<31:24>(v9248)
  t626 = extract<23:16>(v9248)
  t627 = extract<15:8>(v9248)
  t628 = extract<63:56>(v9222)
  t629 = extract<55:48>(v9222)
  t630 = extract<47:40>(v9222)
  t631 = extract<39:32>(v9222)
  t632 = extract<31:24>(v9222)
  t633 = extract<23:16>(v9222)
  t634 = extract<15:8>(v9222)
  t635 = extract<63:56>(v9118)
  t636 = extract<55:48>(v9118)
  t637 = extract<47:40>(v9118)
  t638 = extract<39:32>(v9118)
  t639 = extract<31:24>(v9118)
  t640 = extract<23:16>(v9118)
  t641 = extract<15:8>(v9118)
  t642 = extract<63:56>(v9215)
  t643 = extract<55:48>(v9215)
  t644 = extract<47:40>(v9215)
  t645 = extract<39:32>(v9215)
  t646 = extract<31:24>(v9215)
  t647 = extract<23:16>(v9215)
  t648 = extract<15:8>(v9215)
  t649 = extract<63:56>(v9100)
  t650 = extract<55:48>(v9100)
  t651 = extract<47:40>(v9100)
  t652 = extract<39:32>(v9100)
  t653 = extract<31:24>(v9100)
  t654 = extract<23:16>(v9100)
  t655 = extract<15:8>(v9100)
  t656 = extract<63:56>(v9106)
  t657 = extract<55:48>(v9106)
  t658 = extract<47:40>(v9106)
  t659 = extract<39:32>(v9106)
  t660 = extract<31:24>(v9106)
  t661 = extract<23:16>(v9106)
  t662 = extract<15:8>(v9106)
  t663 = extract<63:56>(v9110)
  t664 = extract<55:48>(v9110)
  t665 = extract<47:40>(v9110)
  t666 = extract<39:32>(v9110)
  t667 = extract<31:24>(v9110)
  t668 = extract<23:16>(v9110)
  t669 = extract<15:8>(v9110)
  t670 = extract<63:56>(v9443)
  t671 = extract<55:48>(v9443)
  t672 = extract<47:40>(v9443)
  t673 = extract<39:32>(v9443)
  t674 = extract<31:24>(v9443)
  t675 = extract<23:16>(v9443)
  t676 = extract<15:8>(v9443)
  t677 = extract<63:56>(v9120)
  t678 = extract<55:48>(v9120)
  t679 = extract<47:40>(v9120)
  t680 = extract<39:32>(v9120)
  t681 = extract<31:24>(v9120)
  t682 = extract<23:16>(v9120)
  t683 = extract<15:8>(v9120)
  t684 = extract<63:56>(v9251)
  t685 = extract<55:48>(v9251)
  t686 = extract<47:40>(v9251)
  t687 = extract<39:32>(v9251)
  t688 = extract<31:24>(v9251)
  t689 = extract<23:16>(v9251)
  t690 = extract<15:8>(v9251)
  t691 = extract<63:56>(v9130)
  t692 = extract<55:48>(v9130)
  t693 = extract<47:40>(v9130)
  t694 = extract<39:32>(v9130)
  t695 = extract<31:24>(v9130)
  t696 = extract<23:16>(v9130)
  t697 = extract<15:8>(v9130)
  t698 = extract<63:56>(v9140)
  t699 = extract<55:48>(v9140)
  t700 = extract<47:40>(v9140)
  t701 = extract<39:32>(v9140)
  t702 = extract<31:24>(v9140)
  t703 = extract<23:16>(v9140)
  t704 = extract<15:8>(v9140)
  t705 = extract<63:56>(v10140)
  t706 = extract<55:48>(v10140)
  t707 = extract<47:40>(v10140)
  t708 = extract<39:32>(v10140)
  t709 = extract<31:24>(v10140)
  t710 = extract<23:16>(v10140)
  t711 = extract<15:8>(v10140)
  t712 = extract<63:56>(v10189)
  t713 = extract<55:48>(v10189)
  t714 = extract<47:40>(v10189)
  t715 = extract<39:32>(v10189)
  t716 = extract<31:24>(v10189)
  t717 = extract<23:16>(v10189)
  t718 = extract<15:8>(v10189)
  t719 = extract<63:56>(v10202)
  t720 = extract<55:48>(v10202)
  t721 = extract<47:40>(v10202)
  t722 = extract<39:32>(v10202)
  t723 = extract<31:24>(v10202)
  t724 = extract<23:16>(v10202)
  t725 = extract<15:8>(v10202)
  t726 = extract<63:56>(v10215)
  t727 = extract<55:48>(v10215)
  t728 = extract<47:40>(v10215)
  t729 = extract<39:32>(v10215)
  t730 = extract<31:24>(v10215)
  t731 = extract<23:16>(v10215)
  t732 = extract<15:8>(v10215)
  t733 = extract<63:56>(v10228)
  t734 = extract<55:48>(v10228)
  t735 = extract<47:40>(v10228)
  t736 = extract<39:32>(v10228)
  t737 = extract<31:24>(v10228)
  t738 = extract<23:16>(v10228)
  t739 = extract<15:8>(v10228)
  t740 = extract<63:56>(v10254)
  t741 = extract<55:48>(v10254)
  t742 = extract<47:40>(v10254)
  t743 = extract<39:32>(v10254)
  t744 = extract<31:24>(v10254)
  t745 = extract<23:16>(v10254)
  t746 = extract<15:8>(v10254)
  t747 = extract<63:56>(v10267)
  t748 = extract<55:48>(v10267)
  t749 = extract<47:40>(v10267)
  t750 = extract<39:32>(v10267)
  t751 = extract<31:24>(v10267)
  t752 = extract<23:16>(v10267)
  t753 = extract<15:8>(v10267)
  t754 = extract<63:56>(v10280)
  t755 = extract<55:48>(v10280)
  t756 = extract<47:40>(v10280)
  t757 = extract<39:32>(v10280)
  t758 = extract<31:24>(v10280)
  t759 = extract<23:16>(v10280)
  t760 = extract<15:8>(v10280)
  t761 = extract<63:56>(v17164)
  t762 = extract<55:48>(v17164)
  t763 = extract<47:40>(v17164)
  t764 = extract<39:32>(v17164)
  t765 = extract<31:24>(v17164)
  t766 = extract<23:16>(v17164)
  t767 = extract<15:8>(v17164)
  t768 = extract<63:56>(v17610)
  t769 = extract<55:48>(v17610)
  t770 = extract<47:40>(v17610)
  t771 = extract<39:32>(v17610)
  t772 = extract<31:24>(v17610)
  t773 = extract<23:16>(v17610)
  t774 = extract<15:8>(v17610)
  t775 = (0xa774f8d0 & extract<31:0>(v17817))
  t776 = (v17819 + v17819)
  t777 = extract<31:0>((v17807 + v17535))
  t778 = (v17836 - v17827)
  t779 = (extract<31:0>(v17852) & 0x4b4b3d56)
  t780 = extract<31:0>(v17817)
  t781 = (v17923 & 0x7fffffff)
  t782 = (v17836 & 0x7fffffff)
  t783 = (v17841 & 0x7fffffff)
  t784 = extract<31:0>((v17961 + v17952))
  t785 = (extract<31:0>(v17952) & 0x7fffffff)
  t786 = (v17928 - v17936)
  t787 = (v17944 - v17936)
  t788 = (v17968 + extract<31:0>(v17994))
  t789 = (v18013 - v17868)
  t790 = (v18024 - extract<31:0>(v18011))
  t791 = (extract<31:0>(v18060) & 0x4)
  t792 = (v18013 & 0x7fffffff)
  t793 = (v18033 & 0x7fffffff)
  t794 = (v17971 - v18097)
  t795 = (0x25a59eab + extract<31:0>(v17994))
  t796 = (v18139 & 0x7fffffff)
  t797 = (v18105 - v18097)
  t798 = (v17868 + extract<31:0>(v18011))
  t799 = -(v18181)
  t800 = (v18190 & 0x7fffffff)
  t801 = (((0x2 + extract<7:0>(v18115)) + (((((~(v17988) & ~(v17992)) == 1) ? 0x1 : 0x0) & ((v18153 == 1) ? 0x1 : 0x0)) | (((~(v18131) & ~(v18135)) == 1) ? 0x1 : 0x0))) - ((((((~(v18005) & ~(v18009)) == 1) ? 0x1 : 0x0) & ((v18204 == 1) ? 0x1 : 0x0)) | (((~(v18173) & ~(v18177)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v18087)))
  t802 = zext<?>(v18254)
  t803 = extract<63:56>(v18274)
  t804 = extract<55:48>(v18274)
  t805 = extract<47:40>(v18274)
  t806 = extract<39:32>(v18274)
  t807 = extract<31:24>(v18274)
  t808 = extract<23:16>(v18274)
  t809 = extract<15:8>(v18274)
  t810 = extract<63:56>(v18328)
  t811 = extract<55:48>(v18328)
  t812 = extract<47:40>(v18328)
  t813 = extract<39:32>(v18328)
  t814 = extract<31:24>(v18328)
  t815 = extract<23:16>(v18328)
  t816 = extract<15:8>(v18328)
  t817 = extract<63:56>(v18420)
  t818 = extract<55:48>(v18420)
  t819 = extract<47:40>(v18420)
  t820 = extract<39:32>(v18420)
  t821 = extract<31:24>(v18420)
  t822 = extract<23:16>(v18420)
  t823 = extract<15:8>(v18420)
  t824 = extract<63:56>(v18463)
  t825 = extract<55:48>(v18463)
  t826 = extract<47:40>(v18463)
  t827 = extract<39:32>(v18463)
  t828 = extract<31:24>(v18463)
  t829 = extract<23:16>(v18463)
  t830 = extract<15:8>(v18463)
  t831 = extract<63:56>(v18591)
  t832 = extract<55:48>(v18591)
  t833 = extract<47:40>(v18591)
  t834 = extract<39:32>(v18591)
  t835 = extract<31:24>(v18591)
  t836 = extract<23:16>(v18591)
  t837 = extract<15:8>(v18591)
  t838 = extract<63:56>(v18633)
  t839 = extract<55:48>(v18633)
  t840 = extract<47:40>(v18633)
  t841 = extract<39:32>(v18633)
  t842 = extract<31:24>(v18633)
  t843 = extract<23:16>(v18633)
  t844 = extract<15:8>(v18633)
  t845 = extract<63:56>(v19885)
  t846 = extract<55:48>(v19885)
  t847 = extract<47:40>(v19885)
  t848 = extract<39:32>(v19885)
  t849 = extract<31:24>(v19885)
  t850 = extract<23:16>(v19885)
  t851 = extract<15:8>(v19885)
  t852 = extract<63:56>(v19898)
  t853 = extract<55:48>(v19898)
  t854 = extract<47:40>(v19898)
  t855 = extract<39:32>(v19898)
  t856 = extract<31:24>(v19898)
  t857 = extract<23:16>(v19898)
  t858 = extract<15:8>(v19898)
  t859 = extract<63:56>(v20076)
  t860 = extract<55:48>(v20076)
  t861 = extract<47:40>(v20076)
  t862 = extract<39:32>(v20076)
  t863 = extract<31:24>(v20076)
  t864 = extract<23:16>(v20076)
  t865 = extract<15:8>(v20076)
  t866 = extract<63:56>(v20242)
  t867 = extract<55:48>(v20242)
  t868 = extract<47:40>(v20242)
  t869 = extract<39:32>(v20242)
  t870 = extract<31:24>(v20242)
  t871 = extract<23:16>(v20242)
  t872 = extract<15:8>(v20242)
  t873 = extract<63:56>(v20512)
  t874 = extract<55:48>(v20512)
  t875 = extract<47:40>(v20512)
  t876 = extract<39:32>(v20512)
  t877 = extract<31:24>(v20512)
  t878 = extract<23:16>(v20512)
  t879 = extract<15:8>(v20512)
  t880 = extract<63:56>(v20611)
  t881 = extract<55:48>(v20611)
  t882 = extract<47:40>(v20611)
  t883 = extract<39:32>(v20611)
  t884 = extract<31:24>(v20611)
  t885 = extract<23:16>(v20611)
  t886 = extract<15:8>(v20611)
  t887 = extract<63:56>(v21004)
  t888 = extract<55:48>(v21004)
  t889 = extract<47:40>(v21004)
  t890 = extract<39:32>(v21004)
  t891 = extract<31:24>(v21004)
  t892 = extract<23:16>(v21004)
  t893 = extract<15:8>(v21004)
  t894 = extract<63:56>(v21043)
  t895 = extract<55:48>(v21043)
  t896 = extract<47:40>(v21043)
  t897 = extract<39:32>(v21043)
  t898 = extract<31:24>(v21043)
  t899 = extract<23:16>(v21043)
  t900 = extract<15:8>(v21043)
  t901 = extract<63:56>(v22043)
  t902 = extract<55:48>(v22043)
  t903 = extract<47:40>(v22043)
  t904 = extract<39:32>(v22043)
  t905 = extract<31:24>(v22043)
  t906 = extract<23:16>(v22043)
  t907 = extract<15:8>(v22043)
  t908 = extract<63:56>(v22001)
  t909 = extract<55:48>(v22001)
  t910 = extract<47:40>(v22001)
  t911 = extract<39:32>(v22001)
  t912 = extract<31:24>(v22001)
  t913 = extract<23:16>(v22001)
  t914 = extract<15:8>(v22001)
  t915 = (v22166 - v22176)
  t916 = extract<63:56>(v22176)
  t917 = extract<55:48>(v22176)
  t918 = extract<47:40>(v22176)
  t919 = extract<39:32>(v22176)
  t920 = extract<31:24>(v22176)
  t921 = extract<23:16>(v22176)
  t922 = extract<15:8>(v22176)
  t923 = extract<63:56>(v22226)
  t924 = extract<55:48>(v22226)
  t925 = extract<47:40>(v22226)
  t926 = extract<39:32>(v22226)
  t927 = extract<31:24>(v22226)
  t928 = extract<23:16>(v22226)
  t929 = extract<15:8>(v22226)
  t930 = extract<63:56>(v22113)
  t931 = extract<55:48>(v22113)
  t932 = extract<47:40>(v22113)
  t933 = extract<39:32>(v22113)
  t934 = extract<31:24>(v22113)
  t935 = extract<23:16>(v22113)
  t936 = extract<15:8>(v22113)
  t937 = extract<63:56>(v22119)
  t938 = extract<55:48>(v22119)
  t939 = extract<47:40>(v22119)
  t940 = extract<39:32>(v22119)
  t941 = extract<31:24>(v22119)
  t942 = extract<23:16>(v22119)
  t943 = extract<15:8>(v22119)
  t944 = extract<63:56>(v22297)
  t945 = extract<55:48>(v22297)
  t946 = extract<47:40>(v22297)
  t947 = extract<39:32>(v22297)
  t948 = extract<31:24>(v22297)
  t949 = extract<23:16>(v22297)
  t950 = extract<15:8>(v22297)
  t951 = extract<63:56>(v22035)
  t952 = extract<55:48>(v22035)
  t953 = extract<47:40>(v22035)
  t954 = extract<39:32>(v22035)
  t955 = extract<31:24>(v22035)
  t956 = extract<23:16>(v22035)
  t957 = extract<15:8>(v22035)
  t958 = extract<63:56>(v22170)
  t959 = extract<55:48>(v22170)
  t960 = extract<47:40>(v22170)
  t961 = extract<39:32>(v22170)
  t962 = extract<31:24>(v22170)
  t963 = extract<23:16>(v22170)
  t964 = extract<15:8>(v22170)
  t965 = extract<63:56>(v22023)
  t966 = extract<55:48>(v22023)
  t967 = extract<47:40>(v22023)
  t968 = extract<39:32>(v22023)
  t969 = extract<31:24>(v22023)
  t970 = extract<23:16>(v22023)
  t971 = extract<15:8>(v22023)
  t972 = extract<63:56>(v22027)
  t973 = extract<55:48>(v22027)
  t974 = extract<47:40>(v22027)
  t975 = extract<39:32>(v22027)
  t976 = extract<31:24>(v22027)
  t977 = extract<23:16>(v22027)
  t978 = extract<15:8>(v22027)
  t979 = extract<63:56>(v22424)
  t980 = extract<55:48>(v22424)
  t981 = extract<47:40>(v22424)
  t982 = extract<39:32>(v22424)
  t983 = extract<31:24>(v22424)
  t984 = extract<23:16>(v22424)
  t985 = extract<15:8>(v22424)
  t986 = extract<63:56>(v22421)
  t987 = extract<55:48>(v22421)
  t988 = extract<47:40>(v22421)
  t989 = extract<39:32>(v22421)
  t990 = extract<31:24>(v22421)
  t991 = extract<23:16>(v22421)
  t992 = extract<15:8>(v22421)
  t993 = extract<63:56>(v22037)
  t994 = extract<55:48>(v22037)
  t995 = extract<47:40>(v22037)
  t996 = extract<39:32>(v22037)
  t997 = extract<31:24>(v22037)
  t998 = extract<23:16>(v22037)
  t999 = extract<15:8>(v22037)
  t1000 = extract<63:56>(v22229)
  t1001 = extract<55:48>(v22229)
  t1002 = extract<47:40>(v22229)
  t1003 = extract<39:32>(v22229)
  t1004 = extract<31:24>(v22229)
  t1005 = extract<23:16>(v22229)
  t1006 = extract<15:8>(v22229)
  t1007 = extract<63:56>(v22047)
  t1008 = extract<55:48>(v22047)
  t1009 = extract<47:40>(v22047)
  t1010 = extract<39:32>(v22047)
  t1011 = extract<31:24>(v22047)
  t1012 = extract<23:16>(v22047)
  t1013 = extract<15:8>(v22047)
  t1014 = extract<63:56>(v22585)
  t1015 = extract<55:48>(v22585)
  t1016 = extract<47:40>(v22585)
  t1017 = extract<39:32>(v22585)
  t1018 = extract<31:24>(v22585)
  t1019 = extract<23:16>(v22585)
  t1020 = extract<15:8>(v22585)
  t1021 = extract<63:56>(v22057)
  t1022 = extract<55:48>(v22057)
  t1023 = extract<47:40>(v22057)
  t1024 = extract<39:32>(v22057)
  t1025 = extract<31:24>(v22057)
  t1026 = extract<23:16>(v22057)
  t1027 = extract<15:8>(v22057)
  t1028 = extract<63:56>(v22159)
  t1029 = extract<55:48>(v22159)
  t1030 = extract<47:40>(v22159)
  t1031 = extract<39:32>(v22159)
  t1032 = extract<31:24>(v22159)
  t1033 = extract<23:16>(v22159)
  t1034 = extract<15:8>(v22159)
  t1035 = extract<63:56>(v22979)
  t1036 = extract<55:48>(v22979)
  t1037 = extract<47:40>(v22979)
  t1038 = extract<39:32>(v22979)
  t1039 = extract<31:24>(v22979)
  t1040 = extract<23:16>(v22979)
  t1041 = extract<15:8>(v22979)
  t1042 = extract<63:56>(v22992)
  t1043 = extract<55:48>(v22992)
  t1044 = extract<47:40>(v22992)
  t1045 = extract<39:32>(v22992)
  t1046 = extract<31:24>(v22992)
  t1047 = extract<23:16>(v22992)
  t1048 = extract<15:8>(v22992)
  t1049 = extract<31:0>((0x30 + v23005))
  t1050 = (v23009 & 0xfffffff)
  t1051 = (v23014 - 0x30)
  t1052 = (extract<31:0>(v23024) + extract<31:0>(v23046))
  t1053 = (v23048 & 0xfffffff)
  t1054 = ((((v23040 == 1) ? 0x1 : 0x0) & ((v23085 == 1) ? 0x1 : 0x0)) + extract<7:0>(v23073))
  t1055 = zext<?>(v23104)
  t1056 = extract<63:56>(v23256)
  t1057 = extract<55:48>(v23256)
  t1058 = extract<47:40>(v23256)
  t1059 = extract<39:32>(v23256)
  t1060 = extract<31:24>(v23256)
  t1061 = extract<23:16>(v23256)
  t1062 = extract<15:8>(v23256)
  t1063 = extract<63:56>(v23295)
  t1064 = extract<55:48>(v23295)
  t1065 = extract<47:40>(v23295)
  t1066 = extract<39:32>(v23295)
  t1067 = extract<31:24>(v23295)
  t1068 = extract<23:16>(v23295)
  t1069 = extract<15:8>(v23295)
  t1070 = extract<63:56>(v23308)
  t1071 = extract<55:48>(v23308)
  t1072 = extract<47:40>(v23308)
  t1073 = extract<39:32>(v23308)
  t1074 = extract<31:24>(v23308)
  t1075 = extract<23:16>(v23308)
  t1076 = extract<15:8>(v23308)
  t1077 = extract<63:56>(v23321)
  t1078 = extract<55:48>(v23321)
  t1079 = extract<47:40>(v23321)
  t1080 = extract<39:32>(v23321)
  t1081 = extract<31:24>(v23321)
  t1082 = extract<23:16>(v23321)
  t1083 = extract<15:8>(v23321)
  t1084 = extract<63:56>(v23334)
  t1085 = extract<55:48>(v23334)
  t1086 = extract<47:40>(v23334)
  t1087 = extract<39:32>(v23334)
  t1088 = extract<31:24>(v23334)
  t1089 = extract<23:16>(v23334)
  t1090 = extract<15:8>(v23334)
  t1091 = extract<63:56>(v23821)
  t1092 = extract<55:48>(v23821)
  t1093 = extract<47:40>(v23821)
  t1094 = extract<39:32>(v23821)
  t1095 = extract<31:24>(v23821)
  t1096 = extract<23:16>(v23821)
  t1097 = extract<15:8>(v23821)
  t1098 = extract<63:56>(v23883)
  t1099 = extract<55:48>(v23883)
  t1100 = extract<47:40>(v23883)
  t1101 = extract<39:32>(v23883)
  t1102 = extract<31:24>(v23883)
  t1103 = extract<23:16>(v23883)
  t1104 = extract<15:8>(v23883)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021b85f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807beadc: mov rbp, rsp
    rbp = v2770;

    // 0x1807beae6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1807beaf1: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1807beafd: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1807beb09: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1807beb11: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1807beb19: lea eax, [rcx + 0x30]
    rax = t1;

    // 0x1807beb21: and eax, edx
    rax = t2;

    // 0x1807beb23: mov rdx, rcx
    rdx = v2831;

    // 0x1807beb26: shr rdx, 0x1c
    rdx = t3;

    // 0x1807beb2f: setb sil
    rsi = t4;

    // 0x1807beb33: add edx, esi
    rdx = t5;

    // 0x1807beb35: mov rdi, rdx
    rdi = v2875;

    // 0x1807beb38: shl rdi, 0x1c
    rdi = t6;

    // 0x1807beb3c: or rax, rdi
    rax = t7;

    // 0x1807beb3f: shr rcx, 0x38
    rcx = t8;

    // 0x1807beb49: sete dl
    rdx = t9;

    // 0x1807beb4c: and sil, dl
    rsi = t10;

    // 0x1807beb4f: add sil, cl
    rsi = t11;

    // 0x1807beb52: movzx ecx, sil
    rcx = t12;

    // 0x1807beb56: shl rcx, 0x38
    rcx = t13;

    // 0x1807beb64: and rax, rdx
    rax = t14;

    // 0x1807beb67: or rax, rcx
    rax = t15;

    // 0x1807bebba: mov rcx, rsi
    rcx = v3017;

    // 0x1807bebbd: sub rcx, rax
    rcx = t16;

    // 0x1807bebc0: imul rcx, rdx
    rcx = v3040;

    // 0x1807bebc4: imul r14, qword ptr [r12 + 0xa0]
    r14 = t17;

    // 0x1807bebcd: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x1807bebd9: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1807bebe5: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x1807bebf4: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1807bec00: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1807bec0f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1807bec27: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1807bec36: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1807bec53: mov rdx, rcx
    rdx = v3173;

    // 0x1807bec56: mov r9, rcx
    r9 = v3173;

    // 0x1807bec59: xor rdx, rax
    rdx = v3175;

    // 0x1807bec60: mov rcx, rdx
    rcx = v3188;

    // 0x1807bec67: mov rsi, rdx
    rsi = v3188;

    // 0x1807bec78: mov rdi, rsi
    rdi = v3224;

    // 0x1807bec85: mov rdx, r9
    rdx = v3179;

    // 0x1807bec88: mov r10, r9
    r10 = v3179;

    // 0x1807bec8b: xor rdx, rax
    rdx = v3230;

    // 0x1807bec92: mov rcx, rdx
    rcx = v3243;

    // 0x1807bec99: mov rsi, rdx
    rsi = v3243;

    // 0x1807becad: mov r9, rdi
    r9 = v3228;

    // 0x1807becc7: mov rdx, r10
    rdx = v3234;

    // 0x1807becca: mov r13, r10
    r13 = v3234;

    // 0x1807becd1: xor rdx, rax
    rdx = v3301;

    // 0x1807becd8: mov rcx, rdx
    rcx = v3325;

    // 0x1807becdf: mov rsi, rdx
    rsi = v3325;

    // 0x1807becf0: mov rax, r9
    rax = v3290;

    // 0x1807bed14: mov rsi, rbx
    rsi = v2833;

    // 0x1807bed21: mov rdx, r10
    rdx = v3413;

    // 0x1807bed36: or rcx, rdi
    rcx = v3294;

    // 0x1807bed46: mov r8, r13
    r8 = v3305;

    // 0x1807bed49: xor r8, rdi
    r8 = v3451;

    // 0x1807bed50: mov rcx, r8
    rcx = v3462;

    // 0x1807bed57: mov r9, r8
    r9 = v3462;

    // 0x1807bed82: mov r13, rax
    r13 = v3523;

    // 0x1807bed89: mov rdi, r11
    rdi = v3056;

    // 0x1807bed9f: mov rcx, r14
    rcx = v3052;

    // 0x1807beda2: add rcx, qword ptr [rbp - 0x80]
    rcx = t18;

    // 0x1807bedb0: mov r10, rcx
    r10 = v3572;

    // 0x1807bedb3: mov r11, rcx
    r11 = v3572;

    // 0x1807bedb6: xor r10, r9
    r10 = t19;

    // 0x1807bedb9: imul r10, r9
    r10 = t20;

    // 0x1807bedbd: mov rcx, r10
    rcx = v3593;

    // 0x1807bedc0: shr rcx, 0x3c
    rcx = t21;

    // 0x1807bedc4: mov rax, r10
    rax = v3593;

    // 0x1807bedc7: shr rax, 0x20
    rax = t22;

    // 0x1807bedcb: shr rax, cl
    rax = t23;

    // 0x1807beddb: xor rax, r10
    rax = t24;

    // 0x1807bedde: imul rax, r9
    rax = t25;

    // 0x1807bedec: mov r9, r11
    r9 = v3584;

    // 0x1807bedef: mov r14, r11
    r14 = v3584;

    // 0x1807bedf2: xor r9, r8
    r9 = t26;

    // 0x1807bedf5: imul r9, r8
    r9 = t27;

    // 0x1807bedf9: mov rcx, r9
    rcx = v3656;

    // 0x1807bedfc: shr rcx, 0x3c
    rcx = t28;

    // 0x1807bee00: mov r10, r9
    r10 = v3656;

    // 0x1807bee03: shr r10, 0x20
    r10 = t29;

    // 0x1807bee07: shr r10, cl
    r10 = t30;

    // 0x1807bee0a: xor r10, r9
    r10 = t31;

    // 0x1807bee0d: imul r10, r8
    r10 = t32;

    // 0x1807bee11: mov r11, r13
    r11 = v3530;

    // 0x1807bee14: imul r11, rdx
    r11 = v3427;

    // 0x1807bee18: xor r10, rax
    r10 = t33;

    // 0x1807bee1b: mov r13, rax
    r13 = v3639;

    // 0x1807bee2a: xor r9, r10
    r9 = t34;

    // 0x1807bee2d: setne al
    rax = t35;

    // 0x1807bee41: mov r10, r14
    r10 = v3647;

    // 0x1807bee44: mov rax, r14
    rax = v3647;

    // 0x1807bee4e: xor r10, r8
    r10 = t36;

    // 0x1807bee51: imul r10, r8
    r10 = t37;

    // 0x1807bee55: mov rcx, r10
    rcx = v3764;

    // 0x1807bee58: shr rcx, 0x3c
    rcx = t38;

    // 0x1807bee5c: mov r14, r10
    r14 = v3764;

    // 0x1807bee5f: shr r14, 0x20
    r14 = t39;

    // 0x1807bee63: shr r14, cl
    r14 = t40;

    // 0x1807bee66: xor r14, r10
    r14 = t41;

    // 0x1807bee69: imul r14, r8
    r14 = t42;

    // 0x1807bee6d: xor r14, r13
    r14 = t43;

    // 0x1807bee81: xor rcx, r14
    rcx = t44;

    // 0x1807bee84: setne r8b
    r8 = t45;

    // 0x1807bee92: or rcx, r9
    rcx = t46;

    // 0x1807bee95: sete r8b
    r8 = t47;

    // 0x1807beea3: xor rax, r9
    rax = t48;

    // 0x1807beea6: imul rax, r9
    rax = t49;

    // 0x1807beeaa: mov rcx, rax
    rcx = v3876;

    // 0x1807beead: shr rcx, 0x3c
    rcx = t50;

    // 0x1807beeb1: mov r14, rax
    r14 = v3876;

    // 0x1807beeb4: shr r14, 0x20
    r14 = t51;

    // 0x1807beeb8: shr r14, cl
    r14 = t52;

    // 0x1807beebb: xor r14, rax
    r14 = t53;

    // 0x1807beebe: imul r14, r9
    r14 = t54;

    // 0x1807beec2: xor r14, r13
    r14 = t55;

    // 0x1807beed4: setne al
    rax = t56;

    // 0x1807beee3: sete cl
    rcx = t57;

    // 0x1807beee6: and ecx, r8d
    rcx = t58;

    // 0x1807beee9: imul rbx, rcx
    rbx = t59;

    // 0x1807beeed: mov r9, rcx
    r9 = v3958;

    // 0x1807beef7: add rdx, rbx
    rdx = v3965;

    // 0x1807beefa: mov r10, qword ptr [rbp - 8]
    r10 = v3004;

    // 0x1807beefe: imul rdx, r10
    rdx = v3990;

    // 0x1807bef1f: mov rcx, r14
    rcx = v4034;

    // 0x1807bef28: sub rcx, rdx
    rcx = t60;

    // 0x1807bef35: add rcx, rax
    rcx = t61;

    // 0x1807bef3b: add r11, rdx
    r11 = t62;

    // 0x1807bef42: add r11, rcx
    r11 = v4080;

    // 0x1807bef77: mov rax, r8
    rax = v4131;

    // 0x1807bef7d: imul rcx, r9
    rcx = t63;

    // 0x1807bef81: add rcx, rax
    rcx = t64;

    // 0x1807bef84: imul rcx, r10
    rcx = v4147;

    // 0x1807bef88: mov rax, qword ptr [rbp - 0x48]
    rax = v3121;

    // 0x1807bef8c: sub rax, r14
    rax = t65;

    // 0x1807bef8f: sub rax, rcx
    rax = t66;

    // 0x1807bef92: add rcx, r14
    rcx = t67;

    // 0x1807befa5: mov rax, qword ptr [rbp - 0xb0]
    rax = v2805;

    // 0x1807befac: sub rax, r11
    rax = v4222;

    // 0x1807befb3: add rax, r11
    rax = v4102;

    // 0x1807befba: mov r13, qword ptr [rbp - 0x40]
    r13 = v3234;

    // 0x1807befe1: mov rax, r13
    rax = v4255;

    // 0x1807befea: mov rdi, rax
    rdi = v4299;

    // 0x1807beff9: mov rbx, rdi
    rbx = v4308;

    // 0x1807bf017: mov rdi, r13
    rdi = v4255;

    // 0x1807bf041: mov rax, r8
    rax = v4131;

    // 0x1807bf04b: mov rax, r11
    rax = v4102;

    // 0x1807bf04e: mov r14, r11
    r14 = v4102;

    // 0x1807bf080: mov rbx, r11
    rbx = v4102;

    // 0x1807bf12c: mov r13, qword ptr [rbp - 0xa0]
    r13 = v4308;

    // 0x1807bf194: or r9, rsi
    r9 = v5047;

    // 0x1807bf1ac: or r9, rax
    r9 = v5063;

    // 0x1807bf1b9: mov r8, r9
    r8 = v5079;

    // 0x1807bf1bc: xor r8, r10
    r8 = v5086;

    // 0x1807bf1c3: mov rcx, r8
    rcx = v5097;

    // 0x1807bf1ca: mov rax, r8
    rax = v5097;

    // 0x1807bf1de: mov rsi, r9
    rsi = v5079;

    // 0x1807bf1e1: xor rsi, rdx
    rsi = v5126;

    // 0x1807bf1e8: mov rcx, rsi
    rcx = v5137;

    // 0x1807bf1ef: mov r14, rsi
    r14 = v5137;

    // 0x1807bf221: mov r8, r9
    r8 = v5079;

    // 0x1807bf224: xor r8, rsi
    r8 = v5204;

    // 0x1807bf22b: mov rcx, r8
    rcx = v5215;

    // 0x1807bf232: mov r10, r8
    r10 = v5215;

    // 0x1807bf260: xor r9, rdx
    r9 = v5278;

    // 0x1807bf267: mov rcx, r9
    rcx = v5287;

    // 0x1807bf26e: mov r8, r9
    r8 = v5287;

    // 0x1807bf295: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3095;

    // 0x1807bf2ad: mov r13, qword ptr [rbp - 0x38]
    r13 = v3403;

    // 0x1807bf2d8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3523;

    // 0x1807bf2df: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4456;

    // 0x1807bf2e3: imul rcx, rdx
    rcx = v5438;

    // 0x1807bf2e7: mov r15, qword ptr [rbp - 0x18]
    r15 = v3958;

    // 0x1807bf2eb: imul rax, r15
    rax = t68;

    // 0x1807bf2ef: add rax, rdx
    rax = t69;

    // 0x1807bf300: sub rax, rcx
    rax = t70;

    // 0x1807bf306: mov r14, qword ptr [rbp - 8]
    r14 = v3004;

    // 0x1807bf30a: imul rax, r14
    rax = v5470;

    // 0x1807bf30e: add rsi, rax
    rsi = t71;

    // 0x1807bf318: sub r11, rax
    r11 = t72;

    // 0x1807bf325: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3234;

    // 0x1807bf329: mov rdx, rdi
    rdx = v5521;

    // 0x1807bf32c: xor rdx, rax
    rdx = v5519;

    // 0x1807bf333: mov rcx, rdx
    rcx = v5532;

    // 0x1807bf33a: mov rsi, rdx
    rsi = v5532;

    // 0x1807bf347: mov r9, rsi
    r9 = v5561;

    // 0x1807bf354: mov r8, rdi
    r8 = v5521;

    // 0x1807bf357: xor r8, rsi
    r8 = v5570;

    // 0x1807bf35e: mov rcx, r8
    rcx = v5581;

    // 0x1807bf365: mov rdx, r8
    rdx = v5581;

    // 0x1807bf377: mov r10, r9
    r10 = v5614;

    // 0x1807bf38f: mov r8, rdi
    r8 = v5521;

    // 0x1807bf392: xor r8, rsi
    r8 = v5645;

    // 0x1807bf399: mov rcx, r8
    rcx = v5656;

    // 0x1807bf3a0: mov rax, r8
    rax = v5656;

    // 0x1807bf3be: mov r8, rdi
    r8 = v5521;

    // 0x1807bf3c1: xor r8, rsi
    r8 = v5703;

    // 0x1807bf3c8: mov rcx, r8
    rcx = v5714;

    // 0x1807bf3cf: mov r9, r8
    r9 = v5714;

    // 0x1807bf3fd: mov r12, qword ptr [rbp - 0x50]
    r12 = v4032;

    // 0x1807bf42c: mov r9, rdi
    r9 = v5521;

    // 0x1807bf42f: xor r9, r8
    r9 = v5822;

    // 0x1807bf436: mov rcx, r9
    rcx = v5833;

    // 0x1807bf43d: mov r10, r9
    r10 = v5833;

    // 0x1807bf468: mov r9, rcx
    r9 = v5894;

    // 0x1807bf475: mov r11, qword ptr [rbp - 0x20]
    r11 = v4102;

    // 0x1807bf479: mov r8, r11
    r8 = v5905;

    // 0x1807bf47c: xor r8, rsi
    r8 = v5903;

    // 0x1807bf483: mov rcx, r8
    rcx = v5916;

    // 0x1807bf48a: mov rdx, r8
    rdx = v5916;

    // 0x1807bf497: mov rdi, r9
    rdi = v5945;

    // 0x1807bf4af: mov r8, r11
    r8 = v5905;

    // 0x1807bf4b2: xor r8, rsi
    r8 = v5976;

    // 0x1807bf4b9: mov rcx, r8
    rcx = v5987;

    // 0x1807bf4c0: mov r9, r8
    r9 = v5987;

    // 0x1807bf4d1: imul rax, rdi
    rax = v5798;

    // 0x1807bf4d8: mov rdi, r14
    rdi = v5486;

    // 0x1807bf4ee: imul rbx, rcx
    rbx = v6055;

    // 0x1807bf512: mov r9, r11
    r9 = v5905;

    // 0x1807bf515: xor r9, r8
    r9 = v6093;

    // 0x1807bf51c: mov rcx, r9
    rcx = v6104;

    // 0x1807bf523: mov r10, r9
    r10 = v6104;

    // 0x1807bf557: mov r10, r11
    r10 = v5905;

    // 0x1807bf55a: xor r10, r9
    r10 = v6177;

    // 0x1807bf561: mov rcx, r10
    rcx = v6188;

    // 0x1807bf568: mov r14, r10
    r14 = v6188;

    // 0x1807bf56f: shr r14, cl
    r14 = v6203;

    // 0x1807bf594: mov r10, rcx
    r10 = v6249;

    // 0x1807bf5a1: xor r11, r8
    r11 = v6258;

    // 0x1807bf5a8: mov rcx, r11
    rcx = v6267;

    // 0x1807bf5af: mov r9, r11
    r9 = v6267;

    // 0x1807bf5e7: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3647;

    // 0x1807bf5ee: xor r8, rax
    r8 = t73;

    // 0x1807bf5f1: imul r8, rax
    r8 = t74;

    // 0x1807bf5f5: mov rcx, r8
    rcx = v6369;

    // 0x1807bf5f8: shr rcx, 0x3c
    rcx = t75;

    // 0x1807bf5fc: mov rsi, r8
    rsi = v6369;

    // 0x1807bf5ff: shr rsi, 0x20
    rsi = t76;

    // 0x1807bf603: shr rsi, cl
    rsi = t77;

    // 0x1807bf606: and r15d, edi
    r15 = t78;

    // 0x1807bf60d: xor rsi, r8
    rsi = t79;

    // 0x1807bf610: imul rsi, rax
    rsi = t80;

    // 0x1807bf614: xor rsi, qword ptr [rbp - 0x58]
    rsi = t81;

    // 0x1807bf620: add rdx, rbx
    rdx = v6332;

    // 0x1807bf623: mov r8, rsi
    r8 = v6428;

    // 0x1807bf626: sub r8, rdx
    r8 = t82;

    // 0x1807bf633: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3160;

    // 0x1807bf63a: mov r10, r11
    r10 = v6470;

    // 0x1807bf63d: xor r10, r9
    r10 = v6468;

    // 0x1807bf644: mov rcx, r10
    rcx = v6481;

    // 0x1807bf64b: mov rax, r10
    rax = v6481;

    // 0x1807bf65f: add rbx, r8
    rbx = t83;

    // 0x1807bf673: mov r9, r11
    r9 = v6470;

    // 0x1807bf676: xor r9, r8
    r9 = v6531;

    // 0x1807bf67d: mov rcx, r9
    rcx = v6542;

    // 0x1807bf684: mov r14, r9
    r14 = v6542;

    // 0x1807bf6a2: mov r9, r11
    r9 = v6470;

    // 0x1807bf6a5: mov rdi, r11
    rdi = v6470;

    // 0x1807bf6a8: xor r9, r8
    r9 = v6589;

    // 0x1807bf6af: mov rcx, r9
    rcx = v6602;

    // 0x1807bf6b6: mov r10, r9
    r10 = v6602;

    // 0x1807bf6e4: imul rbx, r15
    rbx = t84;

    // 0x1807bf6eb: mov r13, r12
    r13 = v5779;

    // 0x1807bf6f1: lea r11, [rdx + rbx]
    r11 = t85;

    // 0x1807bf6ff: sub rax, r11
    rax = t86;

    // 0x1807bf71f: mov r10, rdi
    r10 = v6593;

    // 0x1807bf722: mov r12, rdi
    r12 = v6593;

    // 0x1807bf725: xor r10, r8
    r10 = v6720;

    // 0x1807bf72c: mov rcx, r10
    rcx = v6733;

    // 0x1807bf733: mov r15, r10
    r15 = v6733;

    // 0x1807bf73d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4177;

    // 0x1807bf741: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4207;

    // 0x1807bf745: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4236;

    // 0x1807bf767: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5492;

    // 0x1807bf76e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5781;

    // 0x1807bf775: mov r8, qword ptr [rsi + rcx]
    r8 = v6766;

    // 0x1807bf792: mov r9, r12
    r9 = v6724;

    // 0x1807bf795: xor r9, rdi
    r9 = v6833;

    // 0x1807bf79c: mov rcx, r9
    rcx = v6844;

    // 0x1807bf7a3: mov r10, r9
    r10 = v6844;

    // 0x1807bf7ba: sub r10, rbx
    r10 = t87;

    // 0x1807bf7bd: sub r10, rax
    r10 = v6899;

    // 0x1807bf7ca: add rcx, r10
    rcx = t88;

    // 0x1807bf7cd: add r11, qword ptr [rbp - 0xc8]
    r11 = t89;

    // 0x1807bf7d4: add r11, rax
    r11 = v6925;

    // 0x1807bf7e1: add rax, r11
    rax = t90;

    // 0x1807bf7e4: mov r11, rsi
    r11 = v6826;

    // 0x1807bf7ef: add rax, rcx
    rax = v6943;

    // 0x1807bf815: mov rax, r15
    rax = v7006;

    // 0x1807bf818: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2805;

    // 0x1807bf81f: sub rax, r12
    rax = t91;

    // 0x1807bf822: or r11, qword ptr [rbp - 8]
    r11 = v6694;

    // 0x1807bf82a: add rax, r12
    rax = v7016;

    // 0x1807bf831: mov rcx, r8
    rcx = v6818;

    // 0x1807bf85c: mov rsi, r8
    rsi = v6818;

    // 0x1807bf882: mov r14, r10
    r14 = v7165;

    // 0x1807bf889: or rbx, r14
    rbx = v7175;

    // 0x1807bf8c5: or rbx, rax
    rbx = v7268;

    // 0x1807bf8c8: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3234;

    // 0x1807bf8fc: mov rdi, rax
    rdi = v7384;

    // 0x1807bf903: or rdx, rdi
    rdx = v7394;

    // 0x1807bf906: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4308;

    // 0x1807bf93d: or rdx, rax
    rdx = v7487;

    // 0x1807bf940: sub rdx, rbx
    rdx = v7501;

    // 0x1807bf943: mov r13, qword ptr [rbp - 0x98]
    r13 = v5416;

    // 0x1807bf94e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5945;

    // 0x1807bf952: mov rax, rcx
    rax = v7522;

    // 0x1807bf955: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6035;

    // 0x1807bf95c: mov r14, qword ptr [rbp - 0x18]
    r14 = v6399;

    // 0x1807bf960: or rax, r14
    rax = t92;

    // 0x1807bf963: mov r8, qword ptr [rbp - 0x20]
    r8 = v6296;

    // 0x1807bf967: or rax, r8
    rax = v7537;

    // 0x1807bf96e: mov r9, qword ptr [rbp - 0x130]
    r9 = v2818;

    // 0x1807bf975: sub r9, rdi
    r9 = v7555;

    // 0x1807bf978: imul r9, rax
    r9 = t93;

    // 0x1807bf97c: sub r15, rbx
    r15 = v7006;

    // 0x1807bf97f: sub r15, r9
    r15 = t94;

    // 0x1807bf982: sub r15, rdx
    r15 = v7577;

    // 0x1807bf985: add r9, rdi
    r9 = v7565;

    // 0x1807bf98c: add r9, r15
    r9 = v7593;

    // 0x1807bf999: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3403;

    // 0x1807bf9ad: mov r10, r12
    r10 = v7016;

    // 0x1807bf9b0: xor r10, qword ptr [rbp - 0xb8]
    r10 = t95;

    // 0x1807bf9b7: mov r12, qword ptr [rbp - 0x118]
    r12 = v3069;

    // 0x1807bf9be: sub r12, r10
    r12 = t96;

    // 0x1807bf9c1: mov rax, rcx
    rax = v7522;

    // 0x1807bf9c4: mov r15, rcx
    r15 = v7522;

    // 0x1807bf9c7: imul rax, r12
    rax = v7645;

    // 0x1807bf9cb: add r10, rax
    r10 = t97;

    // 0x1807bf9ce: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3134;

    // 0x1807bf9d2: sub rdi, r10
    rdi = t98;

    // 0x1807bf9d5: add rdx, rdi
    rdx = t99;

    // 0x1807bf9d8: imul rdx, rsi
    rdx = v7679;

    // 0x1807bf9dc: add rax, rdx
    rax = t100;

    // 0x1807bf9df: sub r12, rax
    r12 = t101;

    // 0x1807bf9ef: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3095;

    // 0x1807bf9f3: sub rdi, r10
    rdi = t102;

    // 0x1807bf9f6: add rdi, rax
    rdi = t103;

    // 0x1807bf9f9: lea rax, [r10 + rdx]
    rax = t104;

    // 0x1807bf9fd: sub rdi, rdx
    rdi = t105;

    // 0x1807bfa00: mov rdx, r12
    rdx = v7699;

    // 0x1807bfa07: add rax, rdx
    rax = v7734;

    // 0x1807bfa0a: sub rdi, rdx
    rdi = v7736;

    // 0x1807bfa17: sub rdx, rax
    rdx = t106;

    // 0x1807bfa1a: imul rdx, r14
    rdx = t107;

    // 0x1807bfa1e: sub rdi, rdx
    rdi = t108;

    // 0x1807bfa21: mov r10, rdi
    r10 = v7780;

    // 0x1807bfa2e: add rdi, r10
    rdi = t109;

    // 0x1807bfa31: add rdx, rax
    rdx = t110;

    // 0x1807bfa38: add rdx, rdi
    rdx = v7800;

    // 0x1807bfa3b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4797;

    // 0x1807bfa4c: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4816;

    // 0x1807bfa55: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4889;

    // 0x1807bfa68: or rsi, rax
    rsi = v7832;

    // 0x1807bfa71: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x1807bfa78: mov rax, qword ptr [rbp - 0x30]
    rax = v6968;

    // 0x1807bfa80: mov rax, qword ptr [rbp - 0x50]
    rax = v7037;

    // 0x1807bfab3: or rsi, rcx
    rsi = v7963;

    // 0x1807bfab6: mov rcx, r10
    rcx = v7849;

    // 0x1807bfabd: mov r9, rdi
    r9 = v7839;

    // 0x1807bfac0: or r9, rcx
    r9 = v7979;

    // 0x1807bfaca: or r9, rax
    r9 = v8002;

    // 0x1807bfad0: imul r9, r13
    r9 = v8016;

    // 0x1807bfad8: mov rax, qword ptr [rbp - 0x138]
    rax = v3082;

    // 0x1807bfadf: sub rax, rdx
    rax = v8030;

    // 0x1807bfae2: mov r10, rax
    r10 = v8032;

    // 0x1807bfae5: mov rdi, rax
    rdi = v8032;

    // 0x1807bfae8: imul r10, r15
    r10 = v8040;

    // 0x1807bfaec: add rdx, r10
    rdx = v8044;

    // 0x1807bfaef: mov r14, qword ptr [rbp - 0x48]
    r14 = v3121;

    // 0x1807bfaf3: mov rcx, r14
    rcx = v8056;

    // 0x1807bfaf6: sub rcx, rdx
    rcx = t111;

    // 0x1807bfaf9: imul rcx, qword ptr [rbp - 0x10]
    rcx = v8060;

    // 0x1807bfafe: sub rdi, r10
    rdi = t112;

    // 0x1807bfb01: sub rdi, rcx
    rdi = t113;

    // 0x1807bfb0e: mov r13, qword ptr [rbp - 0x38]
    r13 = v3403;

    // 0x1807bfb22: xor rbx, qword ptr [rbp - 0xb8]
    rbx = t114;

    // 0x1807bfb2d: sub rbx, rdx
    rbx = t115;

    // 0x1807bfb30: neg rdx
    rdx = t116;

    // 0x1807bfb33: sub rdx, rdi
    rdx = v8128;

    // 0x1807bfb36: sub rdx, rcx
    rdx = t117;

    // 0x1807bfb43: add rax, rdx
    rax = t118;

    // 0x1807bfb46: add r10, rsi
    r10 = t119;

    // 0x1807bfb49: add r10, r9
    r10 = t120;

    // 0x1807bfb4c: sub rbx, rdi
    rbx = v8120;

    // 0x1807bfb4f: sub rbx, rcx
    rbx = t121;

    // 0x1807bfb52: add r10, rcx
    r10 = t122;

    // 0x1807bfb55: add r10, rdi
    r10 = v8194;

    // 0x1807bfb58: imul rax, qword ptr [rbp - 0x18]
    rax = t123;

    // 0x1807bfb5d: sub rbx, rax
    rbx = t124;

    // 0x1807bfb60: add r10, rax
    r10 = t125;

    // 0x1807bfb63: mov rax, qword ptr [rbp - 0x120]
    rax = v3838;

    // 0x1807bfb6a: or rax, qword ptr [rbp - 0x110]
    rax = t126;

    // 0x1807bfb71: mov r15, qword ptr [rbp - 0x140]
    r15 = v2974;

    // 0x1807bfb78: mov rdi, r15
    rdi = v8239;

    // 0x1807bfb7b: or rdi, r11
    rdi = v7026;

    // 0x1807bfb7e: or rdi, qword ptr [rbp - 0x128]
    rdi = v3727;

    // 0x1807bfb85: or rdi, rax
    rdi = t127;

    // 0x1807bfb95: mov rax, r14
    rax = v8056;

    // 0x1807bfb98: mov r8, qword ptr [rbp - 0x60]
    r8 = v6818;

    // 0x1807bfb9c: sub rax, r8
    rax = v8285;

    // 0x1807bfb9f: imul rax, rdi
    rax = t128;

    // 0x1807bfba3: add rax, r8
    rax = v8297;

    // 0x1807bfbad: add r10, rbx
    r10 = v8222;

    // 0x1807bfbb8: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3234;

    // 0x1807bfbbc: mov r10, rsi
    r10 = v8346;

    // 0x1807bfbc2: sub r10, r8
    r10 = v8350;

    // 0x1807bfbcf: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3647;

    // 0x1807bfbd6: mov r9, rbx
    r9 = v8367;

    // 0x1807bfbd9: xor r9, rax
    r9 = t129;

    // 0x1807bfbdc: imul r9, rax
    r9 = t130;

    // 0x1807bfbe0: mov rcx, r9
    rcx = v8378;

    // 0x1807bfbe3: shr rcx, 0x3c
    rcx = t131;

    // 0x1807bfbe7: mov rdx, r9
    rdx = v8378;

    // 0x1807bfbea: shr rdx, 0x20
    rdx = t132;

    // 0x1807bfbee: shr rdx, cl
    rdx = t133;

    // 0x1807bfbf9: add r10, r8
    r10 = v8320;

    // 0x1807bfbfc: xor rdx, r9
    rdx = t134;

    // 0x1807bfbff: imul rdx, rax
    rdx = t135;

    // 0x1807bfc0d: mov r9, rbx
    r9 = v8367;

    // 0x1807bfc10: xor r9, rax
    r9 = t136;

    // 0x1807bfc13: imul r9, rax
    r9 = t137;

    // 0x1807bfc17: mov rcx, r9
    rcx = v8441;

    // 0x1807bfc1a: shr rcx, 0x3c
    rcx = t138;

    // 0x1807bfc1e: mov r8, r9
    r8 = v8441;

    // 0x1807bfc21: shr r8, 0x20
    r8 = t139;

    // 0x1807bfc25: shr r8, cl
    r8 = t140;

    // 0x1807bfc28: xor r8, r9
    r8 = t141;

    // 0x1807bfc2b: imul r8, rax
    r8 = t142;

    // 0x1807bfc2f: xor r8, rdx
    r8 = t143;

    // 0x1807bfc3c: xor rax, r8
    rax = t144;

    // 0x1807bfc49: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3134;

    // 0x1807bfc4d: mov r9, rbx
    r9 = v8499;

    // 0x1807bfc57: imul rcx, rax
    rcx = t145;

    // 0x1807bfc65: add rdx, rcx
    rdx = t146;

    // 0x1807bfc91: mov r13, qword ptr [rbp - 0x20]
    r13 = v6296;

    // 0x1807bfc95: or rax, r13
    rax = v8567;

    // 0x1807bfc9c: add rcx, rax
    rcx = v8530;

    // 0x1807bfca2: add rdx, r9
    rdx = t147;

    // 0x1807bfca5: sub r8, rax
    r8 = v8550;

    // 0x1807bfca8: mov r15, rsi
    r15 = v8346;

    // 0x1807bfcab: sub r15, r10
    r15 = v8612;

    // 0x1807bfcae: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5945;

    // 0x1807bfcb6: mov r9, qword ptr [rbp - 0x18]
    r9 = v6399;

    // 0x1807bfcba: imul rdx, r9
    rdx = t148;

    // 0x1807bfcbe: sub r8, rdx
    r8 = t149;

    // 0x1807bfcc5: mov r14, qword ptr [rbp - 0x10]
    r14 = v6035;

    // 0x1807bfcc9: or r11, r14
    r11 = v8646;

    // 0x1807bfccc: or r11, r9
    r11 = t150;

    // 0x1807bfccf: or r11, r13
    r11 = v8655;

    // 0x1807bfcd2: mov rax, qword ptr [rbp - 0x150]
    rax = v3108;

    // 0x1807bfcd9: sub rax, r10
    rax = v8669;

    // 0x1807bfcdc: sub rax, r15
    rax = v8671;

    // 0x1807bfcdf: imul rax, r11
    rax = t151;

    // 0x1807bfce3: add r15, r10
    r15 = v8411;

    // 0x1807bfce6: add r15, rax
    r15 = v8687;

    // 0x1807bfcf1: mov rax, qword ptr [rbp - 0x48]
    rax = v8301;

    // 0x1807bfd00: add rcx, rdx
    rcx = t152;

    // 0x1807bfd0d: add rax, rcx
    rax = t153;

    // 0x1807bfd10: add rax, r8
    rax = v8749;

    // 0x1807bfd25: add rax, qword ptr [rbp - 0xa8]
    rax = v8776;

    // 0x1807bfd2c: imul rax, rdi
    rax = t154;

    // 0x1807bfd3a: add rcx, rax
    rcx = t155;

    // 0x1807bfd45: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5614;

    // 0x1807bfd49: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6428;

    // 0x1807bfd4d: sub rdx, rcx
    rdx = t156;

    // 0x1807bfd5a: add rax, rdx
    rax = t157;

    // 0x1807bfd64: mov rdx, rcx
    rdx = v8833;

    // 0x1807bfd74: imul rax, r9
    rax = t158;

    // 0x1807bfd78: add rcx, rax
    rcx = t159;

    // 0x1807bfd8d: mov rax, rsi
    rax = v8622;

    // 0x1807bfd90: imul rcx, rsi
    rcx = v8876;

    // 0x1807bfd9e: imul rsi, rax
    rsi = v8884;

    // 0x1807bfdaf: imul rdx, r14
    rdx = v8892;

    // 0x1807bfdc7: sub rsi, rdi
    rsi = v8904;

    // 0x1807bfdd7: imul rax, r9
    rax = t160;

    // 0x1807bfddb: sub rsi, rax
    rsi = t161;

    // 0x1807bfde8: add r8, rsi
    r8 = t162;

    // 0x1807bfdf0: sub rsi, r8
    rsi = v8948;

    // 0x1807bfdfd: add r9, rsi
    r9 = t163;

    // 0x1807bfe0f: add rcx, rdi
    rcx = v9000;

    // 0x1807bfe12: add rcx, rax
    rcx = t164;

    // 0x1807bfe15: add rcx, r8
    rcx = v9016;

    // 0x1807bfe18: add rcx, r9
    rcx = v9024;

    // 0x1807bfe25: add rax, rcx
    rax = t165;

    // 0x1807bfe28: add rax, qword ptr [rbp - 0x30]
    rax = t166;

    // 0x1807bfe33: pop rbp
    rbp = v2057;

    // 0x1803d7952: mov rsp, r12
    rsp = v7890;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7905;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7605;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7812;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8327;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8699;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8718;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8757;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8792;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x18001d788: mov rsi, rcx
    rsi = v9098;

    // 0x18001d795: mov rdi, rdx
    rdi = v9100;

    // 0x18001d798: imul rdi, rax
    rdi = t167;

    // 0x18001d79c: mov r8, rdi
    r8 = v9200;

    // 0x18001d79f: shr r8, 0x20
    r8 = t168;

    // 0x18001d7a3: mov rcx, rdi
    rcx = v9200;

    // 0x18001d7a6: shr rcx, 0x3c
    rcx = t169;

    // 0x18001d7aa: shr r8, cl
    r8 = t170;

    // 0x18001d7ad: mov r9, qword ptr [rsi]
    r9 = t171;

    // 0x18001d889: pop rdi
    rdi = v9084;

    // 0x18001d88a: pop rsi
    rsi = v9126;

    // 0x180390143: pop rax
    rax = v9196;

    // 0x18039025e: pop rbx
    rbx = v9118;

    // 0x18039025f: pop rax
    rax = v9319;

    // 0x1803901b4: pop rax
    rax = v9446;

    // 0x1812659a0: mov rax, qword ptr [r12]
    rax = v9873;

    // 0x18117d92e: mov rbp, rsp
    rbp = v9966;

    // 0x18117d938: mov rdx, qword ptr [r12 + 0x50]
    rdx = v9430;

    // 0x18117d93d: mov rdi, qword ptr [r12 + 0x198]
    rdi = v9927;

    // 0x18117d969: mov r8, rsi
    r8 = v10023;

    // 0x18117d973: mov rax, rdx
    rax = v9988;

    // 0x18117d97d: mov r11, rdx
    r11 = v9988;

    // 0x18117d9be: mov rdi, r9
    rdi = v10101;

    // 0x18117d9d5: mov rdi, qword ptr [r12 + 8]
    rdi = v9248;

    // 0x18117d9e1: sub rdi, r10
    rdi = t172;

    // 0x18117d9ef: mov rax, qword ptr [r12]
    rax = v9906;

    // 0x18117d9fa: mov rax, qword ptr [r12 + 0x78]
    rax = v9215;

    // 0x18117da03: mov rax, qword ptr [r12 + 0x80]
    rax = v9100;

    // 0x18117da12: mov rax, qword ptr [r12 + 0xa0]
    rax = v9106;

    // 0x18117da21: mov rax, qword ptr [r12 + 0xb8]
    rax = v9110;

    // 0x18117da30: mov rax, qword ptr [r12 + 0xc0]
    rax = v9594;

    // 0x18117da3c: mov rax, qword ptr [r12 + 0xf0]
    rax = v9443;

    // 0x18117da4b: mov rax, qword ptr [r12 + 0xf8]
    rax = v9120;

    // 0x18117da5a: mov rax, qword ptr [r12 + 0x120]
    rax = v9251;

    // 0x18117da69: mov rax, qword ptr [r12 + 0x170]
    rax = v9607;

    // 0x18117dab6: mov rdi, rax
    rdi = v10332;

    // 0x18117dab9: mov r10, rax
    r10 = v10332;

    // 0x18117dac7: mov rax, rdi
    rax = v10391;

    // 0x18117dace: mov r8, rcx
    r8 = v10338;

    // 0x18117db00: or rdx, rbx
    rdx = v10486;

    // 0x18117db06: mov rax, r10
    rax = v10378;

    // 0x18117db65: or rdx, rcx
    rdx = v10641;

    // 0x18117db72: mov r8, rdx
    r8 = v10657;

    // 0x18117db75: xor r8, rdi
    r8 = v10664;

    // 0x18117db7c: mov rcx, r8
    rcx = v10675;

    // 0x18117db83: mov rax, r8
    rax = v10675;

    // 0x18117db9a: mov r14, rdx
    r14 = v10657;

    // 0x18117db9d: xor r14, r8
    r14 = v10711;

    // 0x18117dba4: mov rcx, r14
    rcx = v10722;

    // 0x18117dbab: mov r15, r14
    r15 = v10722;

    // 0x18117dbc3: mov r12, rax
    r12 = v10751;

    // 0x18117dbe8: mov r8, rdx
    r8 = v10657;

    // 0x18117dbef: xor r8, rdi
    r8 = v10801;

    // 0x18117dbf6: mov rcx, r8
    rcx = v10823;

    // 0x18117dbfd: mov r14, r8
    r14 = v10823;

    // 0x18117dc3e: mov r8, rdx
    r8 = v10657;

    // 0x18117dc41: xor r8, rdi
    r8 = v10909;

    // 0x18117dc48: mov rcx, r8
    rcx = v10920;

    // 0x18117dc4f: mov r14, r8
    r14 = v10920;

    // 0x18117dc99: mov rcx, r10
    rcx = v11025;

    // 0x18117dca3: imul rcx, qword ptr [rbp - 0x10]
    rcx = v10121;

    // 0x18117dcc8: mov r14, qword ptr [rbp - 0x88]
    r14 = v9990;

    // 0x18117dcd2: mov rdi, r9
    rdi = v10101;

    // 0x18117dce2: mov r8, rdx
    r8 = v11063;

    // 0x18117dce5: xor r8, r13
    r8 = v11086;

    // 0x18117dcec: mov rcx, r8
    rcx = v11097;

    // 0x18117dcf3: mov r12, r8
    r12 = v11097;

    // 0x18117dd1b: mov r8, rdx
    r8 = v11063;

    // 0x18117dd1e: xor r8, rdi
    r8 = v11147;

    // 0x18117dd25: mov rcx, r8
    rcx = v11158;

    // 0x18117dd2c: mov r13, r8
    r13 = v11158;

    // 0x18117dd66: mov rax, rdx
    rax = v11063;

    // 0x18117dd6d: xor rax, rdi
    rax = v11233;

    // 0x18117dd74: mov rcx, rax
    rcx = v11255;

    // 0x18117dd7b: mov r8, rax
    r8 = v11255;

    // 0x18117ddbb: xor rdx, rax
    rdx = v11345;

    // 0x18117ddc2: mov rcx, rdx
    rcx = v11354;

    // 0x18117ddc9: mov r8, rdx
    r8 = v11354;

    // 0x18117de1a: or rax, r10
    rax = v11025;

    // 0x18117de1d: imul r15, rax
    r15 = v11128;

    // 0x18117de21: mov rdi, rax
    rdi = v11478;

    // 0x18117de35: mov r13, r14
    r13 = v11067;

    // 0x18117de5b: imul rsi, rdi
    rsi = v11531;

    // 0x18117de62: mov r14, qword ptr [rbp - 0x90]
    r14 = v10025;

    // 0x18117deaa: mov rdx, rdi
    rdx = v11577;

    // 0x18117dead: mov rbx, rdi
    rbx = v11577;

    // 0x18117debb: mov rdi, rdx
    rdi = v11671;

    // 0x18117dec2: mov rdx, rax
    rdx = v11583;

    // 0x18117dec5: mov r10, rax
    r10 = v11583;

    // 0x18117ded5: mov r8, rdx
    r8 = v11706;

    // 0x18117def8: mov r11, r8
    r11 = v11715;

    // 0x18117df0b: or r9, rdi
    r9 = v11799;

    // 0x18117df11: mov rdi, rbx
    rdi = v11658;

    // 0x18117df18: mov rbx, rdi
    rbx = v11822;

    // 0x18117df65: mov rdx, r9
    rdx = v11806;

    // 0x18117df75: or rdx, rax
    rdx = v11961;

    // 0x18117df7b: mov rcx, rdx
    rcx = v11986;

    // 0x18117df7e: mov rdi, rdx
    rdi = v11986;

    // 0x18117df96: mov rax, rcx
    rax = v12008;

    // 0x18117df9c: mov rsi, rax
    rsi = v12019;

    // 0x18117dfa6: add rcx, rdx
    rcx = v12020;

    // 0x18117dfb6: mov rdi, rax
    rdi = v12040;

    // 0x18117dfbd: sub rdi, rax
    rdi = v12049;

    // 0x18117dfcd: add rdx, rdi
    rdx = v12056;

    // 0x18117dfd0: add rax, rsi
    rax = v12024;

    // 0x18117dfe0: mov r8, rax
    r8 = v12079;

    // 0x18117dfe3: xor r8, rdi
    r8 = v12095;

    // 0x18117dfea: mov rcx, r8
    rcx = v12106;

    // 0x18117dff1: mov rsi, r8
    rsi = v12106;

    // 0x18117e00c: mov r8, rax
    r8 = v12079;

    // 0x18117e00f: xor r8, rdi
    r8 = v12146;

    // 0x18117e016: mov rcx, r8
    rcx = v12157;

    // 0x18117e01d: mov r9, r8
    r9 = v12157;

    // 0x18117e048: mov r8, rax
    r8 = v12079;

    // 0x18117e04b: xor r8, rdi
    r8 = v12213;

    // 0x18117e052: mov rcx, r8
    rcx = v12224;

    // 0x18117e059: mov r12, r8
    r12 = v12224;

    // 0x18117e077: mov r8, rax
    r8 = v12079;

    // 0x18117e07a: xor r8, rdi
    r8 = v12271;

    // 0x18117e081: mov rcx, r8
    rcx = v12282;

    // 0x18117e088: mov r9, r8
    r9 = v12282;

    // 0x18117e0bf: mov r15, rax
    r15 = v12079;

    // 0x18117e0c6: mov r12, rax
    r12 = v12079;

    // 0x18117e143: mov rax, rcx
    rax = v12606;

    // 0x18117e146: mov rdi, rcx
    rdi = v12606;

    // 0x18117e150: mov r11, qword ptr [rbp - 0x18]
    r11 = v11478;

    // 0x18117e157: imul rax, qword ptr [rbp - 0x10]
    rax = v10121;

    // 0x18117e164: mov r9, r13
    r9 = v11512;

    // 0x18117e17b: mov r15, qword ptr [rbp - 0x120]
    r15 = v10332;

    // 0x18117e190: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10391;

    // 0x18117e197: mov rsi, rdx
    rsi = v12703;

    // 0x18117e19e: or rax, rsi
    rax = v12677;

    // 0x18117e1ac: mov r13, qword ptr [rbp - 0x80]
    r13 = v10509;

    // 0x18117e1bd: or rax, rcx
    rax = v12756;

    // 0x18117e1c7: mov rcx, r12
    rcx = v12770;

    // 0x18117e1df: mov rsi, r11
    rsi = v12623;

    // 0x18117e1e2: or rsi, rdx
    rsi = v12812;

    // 0x18117e1e5: imul rcx, rsi
    rcx = v12774;

    // 0x18117e1e9: mov rdi, rsi
    rdi = v12814;

    // 0x18117e205: mov r10, r9
    r10 = v12648;

    // 0x18117e208: mov rcx, r12
    rcx = v12770;

    // 0x18117e20b: mov r11, qword ptr [rbp - 0x20]
    r11 = v10241;

    // 0x18117e212: mov rdx, rcx
    rdx = v12856;

    // 0x18117e238: imul rsi, rdi
    rsi = v12876;

    // 0x18117e248: mov r12, r8
    r12 = v12667;

    // 0x18117e258: mov rax, rcx
    rax = v12856;

    // 0x18117e283: mov rdx, rdi
    rdx = v12825;

    // 0x18117e286: mov rsi, rdi
    rsi = v12825;

    // 0x18117e289: imul rsi, r8
    rsi = v12968;

    // 0x18117e30a: imul rdi, rdx
    rdi = v13147;

    // 0x18117e30e: mov r9, rdx
    r9 = v13016;

    // 0x18117e31e: mov rax, r15
    rax = v12673;

    // 0x18117e334: mov r11, rbx
    r11 = v12701;

    // 0x18117e33a: mov r8, rdi
    r8 = v13242;

    // 0x18117e341: or rsi, r8
    rsi = v13216;

    // 0x18117e351: mov rdx, r13
    rdx = v12737;

    // 0x18117e36a: or rsi, rcx
    rsi = v13297;

    // 0x18117e374: mov rcx, r15
    rcx = v13311;

    // 0x18117e37d: mov r13, r9
    r13 = v13177;

    // 0x18117e384: imul rcx, r9
    rcx = v13315;

    // 0x18117e393: mov rbx, rax
    rbx = v13210;

    // 0x18117e3ae: mov rax, r11
    rax = v13240;

    // 0x18117e3b5: mov r8, rdi
    r8 = v13394;

    // 0x18117e3bc: or r9, r8
    r9 = v13366;

    // 0x18117e3da: or r9, rsi
    r9 = v13445;

    // 0x18117e3dd: mov rsi, r15
    rsi = v13311;

    // 0x18117e3ed: imul rsi, r13
    rsi = v13461;

    // 0x18117e40b: mov r8, rax
    r8 = v13521;

    // 0x18117e412: or r9, r8
    r9 = v13497;

    // 0x18117e42f: or r9, rdi
    r9 = v13578;

    // 0x18117e432: mov r14, r9
    r14 = v13585;

    // 0x18117e43d: mov rdx, r11
    rdx = v13469;

    // 0x18117e44a: mov rdi, rsi
    rdi = v13596;

    // 0x18117e454: mov rcx, rdi
    rcx = v13611;

    // 0x18117e45b: mov r10, rdi
    r10 = v13611;

    // 0x18117e472: mov r8, rsi
    r8 = v13596;

    // 0x18117e47c: mov rcx, r8
    rcx = v13658;

    // 0x18117e483: mov r9, r8
    r9 = v13658;

    // 0x18117e48a: shr r9, cl
    r9 = v13673;

    // 0x18117e4a5: mov r8, rsi
    r8 = v13596;

    // 0x18117e4af: mov rcx, r8
    rcx = v13720;

    // 0x18117e4b6: mov rbx, r8
    rbx = v13720;

    // 0x18117e4bd: shr rbx, cl
    rbx = v13735;

    // 0x18117e4f1: mov r8, rsi
    r8 = v13596;

    // 0x18117e4fb: mov rcx, r8
    rcx = v13803;

    // 0x18117e502: mov r10, r8
    r10 = v13803;

    // 0x18117e52a: mov r10, r14
    r10 = v13592;

    // 0x18117e530: mov r9, r15
    r9 = v13311;

    // 0x18117e533: mov rdx, r15
    rdx = v13311;

    // 0x18117e53f: mov r11, rsi
    r11 = v13596;

    // 0x18117e546: mov r14, rsi
    r14 = v13596;

    // 0x18117e5c8: mov r13, qword ptr [rbp - 0x18]
    r13 = v13177;

    // 0x18117e5cc: mov rsi, r13
    rsi = v14153;

    // 0x18117e5cf: or rsi, rcx
    rsi = v14155;

    // 0x18117e5d2: mov r14, rcx
    r14 = v14151;

    // 0x18117e5e3: mov r8, rax
    r8 = v13594;

    // 0x18117e5ed: mov rcx, r8
    rcx = v14188;

    // 0x18117e5f4: mov r11, r8
    r11 = v14188;

    // 0x18117e5fb: shr r11, cl
    r11 = v14203;

    // 0x18117e5fe: imul rsi, r9
    rsi = v13884;

    // 0x18117e616: mov r8, rax
    r8 = v13594;

    // 0x18117e620: mov rcx, r8
    rcx = v14251;

    // 0x18117e627: mov r10, r8
    r10 = v14251;

    // 0x18117e645: mov r8, rax
    r8 = v13594;

    // 0x18117e64f: mov rcx, r8
    rcx = v14309;

    // 0x18117e656: mov rbx, r8
    rbx = v14309;

    // 0x18117e691: mov r8, rax
    r8 = v13594;

    // 0x18117e69b: mov rcx, r8
    rcx = v14392;

    // 0x18117e6a2: mov rbx, r8
    rbx = v14392;

    // 0x18117e6c3: mov r12, qword ptr [rbp - 0x90]
    r12 = v10025;

    // 0x18117e6d9: mov rcx, rsi
    rcx = v14456;

    // 0x18117e6e2: mov r10, rsi
    r10 = v14456;

    // 0x18117e6f2: mov rsi, rax
    rsi = v13594;

    // 0x18117e6f9: mov r11, rsi
    r11 = v14500;

    // 0x18117e72a: mov rdi, rax
    rdi = v13594;

    // 0x18117e72d: mov r15, rax
    r15 = v13594;

    // 0x18117e76a: mov rax, r15
    rax = v14568;

    // 0x18117e794: mov rsi, qword ptr [rbp - 0x190]
    rsi = v13592;

    // 0x18117e7a1: imul r9, rax
    r9 = v13884;

    // 0x18117e7a8: mov rsi, rax
    rsi = v14773;

    // 0x18117e7b2: imul rsi, rdx
    rsi = v14468;

    // 0x18117e7c3: add rcx, r9
    rcx = v14804;

    // 0x18117e7c6: sub rdx, r9
    rdx = v14820;

    // 0x18117e7cd: add rdx, rcx
    rdx = v14832;

    // 0x18117e7d0: mov rbx, rdx
    rbx = v14852;

    // 0x18117e7e0: mov r8, qword ptr [rbp - 0x198]
    r8 = v10293;

    // 0x18117e7e7: mov rdi, r8
    rdi = v14871;

    // 0x18117e7f1: mov rcx, rdi
    rcx = v14882;

    // 0x18117e7f8: mov r9, rdi
    r9 = v14882;

    // 0x18117e802: imul r13, qword ptr [rbp - 0x10]
    r13 = v12968;

    // 0x18117e81c: mov rdx, r8
    rdx = v14871;

    // 0x18117e81f: mov r11, r8
    r11 = v14871;

    // 0x18117e829: mov rcx, rdx
    rcx = v14947;

    // 0x18117e830: mov r10, rdx
    r10 = v14947;

    // 0x18117e844: mov rdi, r8
    rdi = v14871;

    // 0x18117e84e: mov rcx, rdi
    rcx = v14987;

    // 0x18117e855: mov r8, rdi
    r8 = v14987;

    // 0x18117e887: mov rdx, r11
    rdx = v14938;

    // 0x18117e891: mov rcx, rdx
    rcx = v15065;

    // 0x18117e898: mov rdi, rdx
    rdi = v15065;

    // 0x18117e8cc: mov rbx, r12
    rbx = v14448;

    // 0x18117e8f8: mov rdi, r11
    rdi = v14938;

    // 0x18117e902: mov rcx, rdi
    rcx = v15208;

    // 0x18117e909: mov r8, rdi
    r8 = v15208;

    // 0x18117e930: mov r10, rsi
    r10 = v15272;

    // 0x18117e93d: mov r8, qword ptr [rbp - 0x120]
    r8 = v10332;

    // 0x18117e944: mov rdi, r8
    rdi = v15278;

    // 0x18117e947: xor rdi, rsi
    rdi = v15276;

    // 0x18117e94e: mov rcx, rdi
    rcx = v15289;

    // 0x18117e955: mov r9, rdi
    r9 = v15289;

    // 0x18117e977: mov rdi, r8
    rdi = v15278;

    // 0x18117e97a: xor rdi, rsi
    rdi = v15347;

    // 0x18117e981: mov rcx, rdi
    rcx = v15358;

    // 0x18117e988: mov rdx, rdi
    rdx = v15358;

    // 0x18117e9a6: mov r14, r8
    r14 = v15278;

    // 0x18117e9a9: xor r8, rdi
    r8 = v15405;

    // 0x18117e9b0: mov rcx, r8
    rcx = v15416;

    // 0x18117e9b7: mov r11, r8
    r11 = v15416;

    // 0x18117e9e9: mov r15, qword ptr [rbp - 0x88]
    r15 = v9990;

    // 0x18117ea03: sub rdi, rax
    rdi = v15509;

    // 0x18117ea39: mov r8, r14
    r8 = v15407;

    // 0x18117ea3c: xor r8, rdx
    r8 = v15568;

    // 0x18117ea43: mov rcx, r8
    rcx = v15579;

    // 0x18117ea4a: mov r11, r8
    r11 = v15579;

    // 0x18117ea88: mov r9, qword ptr [rbp - 0x28]
    r9 = v11063;

    // 0x18117ea8c: xor r9, rdx
    r9 = v15669;

    // 0x18117ea93: mov rcx, r9
    rcx = v15680;

    // 0x18117ea9a: mov r8, r9
    r8 = v15680;

    // 0x18117eab6: add rdi, rax
    rdi = v15483;

    // 0x18117eabf: sub r8, rdi
    r8 = v15720;

    // 0x18117ead3: sub r8, r10
    r8 = v15764;

    // 0x18117eae1: mov rcx, qword ptr [rbp - 0x130]
    rcx = v11583;

    // 0x18117eaeb: mov rcx, qword ptr [rbp - 0x170]
    rcx = v11577;

    // 0x18117eb17: mov r9, qword ptr [rbp - 0x30]
    r9 = v11671;

    // 0x18117eb23: mov r11, r9
    r11 = v15879;

    // 0x18117eb26: mov r9, qword ptr [rbp - 0xb8]
    r9 = v11715;

    // 0x18117eb38: or r13, r14
    r13 = v15905;

    // 0x18117eb8a: mov r11, r13
    r11 = v15912;

    // 0x18117eb90: or r11, rcx
    r11 = v16018;

    // 0x18117eb9d: mov rdx, r11
    rdx = v16036;

    // 0x18117eba0: xor rdx, rsi
    rdx = v16043;

    // 0x18117eba7: mov rcx, rdx
    rcx = v16054;

    // 0x18117ebae: mov r15, rdx
    r15 = v16054;

    // 0x18117ebc5: mov r14, r11
    r14 = v16036;

    // 0x18117ebc8: xor r14, rdx
    r14 = v16090;

    // 0x18117ebcf: mov rcx, r14
    rcx = v16101;

    // 0x18117ebd6: mov r9, r14
    r9 = v16101;

    // 0x18117ec04: mov rdx, r11
    rdx = v16036;

    // 0x18117ec07: xor rdx, rax
    rdx = v16169;

    // 0x18117ec0e: mov rcx, rdx
    rcx = v16180;

    // 0x18117ec15: mov rsi, rdx
    rsi = v16180;

    // 0x18117ec62: mov rdx, r11
    rdx = v16036;

    // 0x18117ec65: xor rdx, rax
    rdx = v16268;

    // 0x18117ec6c: mov rcx, rdx
    rcx = v16290;

    // 0x18117ec73: mov r13, rdx
    r13 = v16290;

    // 0x18117ecad: xor r11, rdx
    r11 = v16367;

    // 0x18117ecb4: mov rcx, r11
    rcx = v16376;

    // 0x18117ecbb: mov r13, r11
    r13 = v16376;

    // 0x18117eced: mov rsi, rcx
    rsi = v16446;

    // 0x18117ecf4: mov rcx, qword ptr [rbp - 0x188]
    rcx = v12606;

    // 0x18117ed06: mov r11, rax
    r11 = v16486;

    // 0x18117ed0f: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v14773;

    // 0x18117ed27: sub r8, r14
    r8 = v15786;

    // 0x18117ed48: sub r8, r12
    r8 = v16541;

    // 0x18117ed5d: sub r8, rsi
    r8 = v16588;

    // 0x18117ed71: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10657;

    // 0x18117ed75: xor rdx, r11
    rdx = v16624;

    // 0x18117ed7c: mov rcx, rdx
    rcx = v16635;

    // 0x18117ed83: mov rax, rdx
    rax = v16635;

    // 0x18117ed8d: sub r8, rbx
    r8 = v16604;

    // 0x18117eda1: sub rax, rdi
    rax = v16691;

    // 0x18117eda4: sub rax, r10
    rax = v16698;

    // 0x18117edab: sub rax, r14
    rax = v16706;

    // 0x18117edae: sub rax, r12
    rax = v16718;

    // 0x18117edb1: sub rax, rsi
    rax = v16726;

    // 0x18117edb4: sub rax, rbx
    rax = v16734;

    // 0x18117edb7: sub rax, r8
    rax = v16742;

    // 0x18117edc7: add rdi, qword ptr [rbp - 0x1b8]
    rdi = v10176;

    // 0x18117edce: add rdi, r10
    rdi = v16768;

    // 0x18117edd1: add rdi, r14
    rdi = v16776;

    // 0x18117edd4: add rdi, r12
    rdi = v16784;

    // 0x18117edd7: add rdi, rsi
    rdi = v16792;

    // 0x18117edda: add rdi, rbx
    rdi = v16800;

    // 0x18117eddd: add rdi, r8
    rdi = v16808;

    // 0x18117eded: mov rax, qword ptr [rbp - 0xc8]
    rax = v11025;

    // 0x18117edfe: mov r10, rax
    r10 = v16836;

    // 0x18117ee08: add rdx, rcx
    rdx = v16826;

    // 0x18117ee1c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9990;

    // 0x18117ee26: mov rax, qword ptr [rbp - 0x100]
    rax = v10140;

    // 0x18117ee2d: sub rax, rcx
    rax = t173;

    // 0x18117ee3a: add rdx, rax
    rdx = t174;

    // 0x18117ee3f: mov r12, rsi
    r12 = v16881;

    // 0x18117ee57: mov r8, qword ptr [rbp - 0x108]
    r8 = v15555;

    // 0x18117ee68: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11465;

    // 0x18117ee82: or r8, rsi
    r8 = v16967;

    // 0x18117ee98: mov r8, qword ptr [rbp - 0x178]
    r8 = v12799;

    // 0x18117eea5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v14773;

    // 0x18117eeb4: mov rdi, qword ptr [rbp - 0x78]
    rdi = v14151;

    // 0x18117eef5: imul rsi, rdx
    rsi = v16902;

    // 0x18117ef06: add rax, rsi
    rax = t175;

    // 0x18117ef10: mov rax, qword ptr [rbp - 0x1a0]
    rax = v10228;

    // 0x18117ef17: mov r14, qword ptr [rbp - 0x48]
    r14 = v10189;

    // 0x18117ef1b: sub r14, rax
    r14 = t176;

    // 0x18117ef1e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v15318;

    // 0x18117ef26: lea r8, [rdx + rax]
    r8 = v17183;

    // 0x18117ef34: sub rsi, r8
    rsi = t177;

    // 0x18117ef3c: mov rax, qword ptr [rbp - 0x130]
    rax = v11583;

    // 0x18117ef53: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v11715;

    // 0x18117ef63: or r9, rcx
    r9 = v17223;

    // 0x18117ef6e: mov rax, qword ptr [rbp - 0x40]
    rax = v11842;

    // 0x18117ef88: sub r9, r8
    r9 = t178;

    // 0x18117ef95: mov r15, qword ptr [rbp - 0x60]
    r15 = v16036;

    // 0x18117ef99: mov rbx, r15
    rbx = v17317;

    // 0x18117ef9c: xor rbx, rax
    rbx = v17315;

    // 0x18117efa3: mov rcx, rbx
    rcx = v17328;

    // 0x18117efaa: mov r10, rbx
    r10 = v17328;

    // 0x18117efb4: add r9, rdi
    r9 = v17307;

    // 0x18117efc1: xor r15, rdi
    r15 = v17365;

    // 0x18117efc8: mov rcx, r15
    rcx = v17374;

    // 0x18117efcf: mov r11, r15
    r11 = v17374;

    // 0x18117f009: sub r9, rsi
    r9 = v17357;

    // 0x18117f011: lea rax, [rsi + r8]
    rax = v17201;

    // 0x18117f015: add rax, r9
    rax = v17470;

    // 0x18117f018: sub rdi, rax
    rdi = t179;

    // 0x18117f01b: mov r11, rax
    r11 = v17472;

    // 0x18117f028: add rcx, rdi
    rcx = t180;

    // 0x18117f02b: add rdx, rsi
    rdx = v17213;

    // 0x18117f02e: sub r14, rdx
    r14 = v17187;

    // 0x18117f04b: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10280;

    // 0x18117f052: xor rdx, r10
    rdx = t181;

    // 0x18117f055: sub rdx, r8
    rdx = t182;

    // 0x18117f058: sub rdx, rsi
    rdx = v17544;

    // 0x18117f05b: sub r14, r9
    r14 = v17508;

    // 0x18117f05e: sub rdx, r9
    rdx = v17552;

    // 0x18117f066: sub r14, rcx
    r14 = v17560;

    // 0x18117f069: add r11, rcx
    r11 = v17488;

    // 0x18117f06c: sub rdx, rcx
    rdx = v17568;

    // 0x18117f06f: mov rax, qword ptr [rbp - 0x38]
    rax = v16470;

    // 0x18117f077: add r11, rax
    r11 = v17588;

    // 0x18117f07a: mov rbx, r11
    rbx = v17610;

    // 0x18117f081: sub rdx, rax
    rdx = v17596;

    // 0x18117f084: mov rcx, rdx
    rcx = v17631;

    // 0x18117f08c: add rax, rcx
    rax = v17641;

    // 0x18117f08f: mov r15, rcx
    r15 = v17641;

    // 0x18117f096: sub r14, rax
    r14 = v17580;

    // 0x18117f0a3: mov r9, qword ptr [rbp - 0x70]
    r9 = v10657;

    // 0x18117f0a7: mov rdi, r9
    rdi = v17676;

    // 0x18117f0aa: xor rdi, rax
    rdi = v17674;

    // 0x18117f0b1: mov rcx, rdi
    rcx = v17687;

    // 0x18117f0b8: mov r8, rdi
    r8 = v17687;

    // 0x18117f0d3: mov rdi, r9
    rdi = v17676;

    // 0x18117f0d6: xor rdi, rax
    rdi = v17727;

    // 0x18117f0dd: mov rcx, rdi
    rcx = v17738;

    // 0x18117f0e4: mov rsi, rdi
    rsi = v17738;

    // 0x18117f11c: mov rcx, r10
    rcx = v17535;

    // 0x18117f11f: and eax, ecx
    rax = t183;

    // 0x18117f121: add eax, eax
    rax = t184;

    // 0x18117f123: lea esi, [r12 + r10]
    rsi = t185;

    // 0x18117f127: mov r11d, esi
    r11 = t185;

    // 0x18117f12a: sub esi, eax
    rsi = t186;

    // 0x18117f12c: mov rdi, r10
    rdi = v17535;

    // 0x18117f12f: shr rdi, 0x1e
    rdi = t187;

    // 0x18117f133: mov rax, r12
    rax = v17807;

    // 0x18117f13a: and edi, eax
    rdi = t188;

    // 0x18117f13c: mov rax, r14
    rax = v17666;

    // 0x18117f14c: sub rdx, r13
    rdx = v17631;

    // 0x18117f14f: add r13, rbx
    r13 = v17618;

    // 0x18117f157: add r13, rdx
    r13 = v17903;

    // 0x18117f15a: mov eax, ecx
    rax = t189;

    // 0x18117f161: and eax, ebx
    rax = t190;

    // 0x18117f163: and r11d, ebx
    r11 = t191;

    // 0x18117f166: and esi, ebx
    rsi = t192;

    // 0x18117f168: shr r10, 0x1f
    r10 = t193;

    // 0x18117f16c: mov r9, r12
    r9 = v17807;

    // 0x18117f173: lea r14d, [r9 + r10]
    r14 = t194;

    // 0x18117f177: and r10d, ebx
    r10 = t195;

    // 0x18117f17f: seta bl
    rbx = t196;

    // 0x18117f188: seta r8b
    r8 = t197;

    // 0x18117f18c: add r14d, ebx
    r14 = t198;

    // 0x18117f18f: mov r11d, r14d
    r11 = t198;

    // 0x18117f192: sub r14d, edi
    r14 = t199;

    // 0x18117f195: sub r14d, r8d
    r14 = t200;

    // 0x18117f198: mov r15d, r14d
    r15 = t200;

    // 0x18117f19b: shl r14, 0x1f
    r14 = t201;

    // 0x18117f19f: or rsi, r14
    rsi = t202;

    // 0x18117f1a2: mov r14, rcx
    r14 = v17817;

    // 0x18117f1a5: shr r14, 0x3d
    r14 = t203;

    // 0x18117f1b0: mov rax, r12
    rax = v17807;

    // 0x18117f1b7: and r14d, eax
    r14 = t204;

    // 0x18117f1bf: and r11d, eax
    r11 = t205;

    // 0x18117f1c2: and r15d, eax
    r15 = t206;

    // 0x18117f1c5: mov rax, rcx
    rax = v17817;

    // 0x18117f1c8: shr rax, 0x3e
    rax = t207;

    // 0x18117f1d3: seta r10b
    r10 = t208;

    // 0x18117f1d7: add r9d, ebx
    r9 = t209;

    // 0x18117f1e1: sete r9b
    r9 = t210;

    // 0x18117f1e5: and bl, r9b
    rbx = t211;

    // 0x18117f1e8: or bl, r10b
    rbx = t212;

    // 0x18117f1ee: seta r9b
    r9 = t213;

    // 0x18117f1f2: add edi, r8d
    rdi = t214;

    // 0x18117f1f5: neg edi
    rdi = t215;

    // 0x18117f1fd: sete dil
    rdi = t216;

    // 0x18117f201: and r8b, dil
    r8 = t217;

    // 0x18117f204: or r8b, r9b
    r8 = t218;

    // 0x18117f207: add r8b, r14b
    r8 = t219;

    // 0x18117f20a: add r12b, al
    r12 = t220;

    // 0x18117f20d: add r12b, bl
    r12 = t221;

    // 0x18117f210: sub r12b, r8b
    r12 = t222;

    // 0x18117f213: movzx eax, r12b
    rax = t223;

    // 0x18117f217: shl rax, 0x3e
    rax = t224;

    // 0x18117f225: and rsi, r14
    rsi = t225;

    // 0x18117f228: or rsi, rax
    rsi = t226;

    // 0x18117f232: sub rsi, qword ptr [rbp - 0x60]
    rsi = t227;

    // 0x18117f236: sub rsi, qword ptr [rbp - 0x40]
    rsi = v18292;

    // 0x18117f23a: sub rsi, qword ptr [rbp - 0x48]
    rsi = v18300;

    // 0x18117f23e: sub rsi, rdx
    rsi = v18308;

    // 0x18117f249: add rsi, r13
    rsi = v17915;

    // 0x18117f25a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9990;

    // 0x18117f271: mov rsi, rcx
    rsi = v18360;

    // 0x18117f29d: add r10, qword ptr [rbp - 0x1b0]
    r10 = t228;

    // 0x18117f2a4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v10202;

    // 0x18117f2ab: sub rdi, r10
    rdi = t229;

    // 0x18117f2b8: lea rax, [rdi + r8]
    rax = t230;

    // 0x18117f2c1: add r10, rax
    r10 = v18394;

    // 0x18117f2cb: mov r9, r10
    r9 = v18420;

    // 0x18117f2ce: neg r9
    r9 = t231;

    // 0x18117f2db: sub rdx, r10
    rdx = t232;

    // 0x18117f2e3: xor rsi, qword ptr [rbp - 0xd0]
    rsi = t233;

    // 0x18117f2ee: sub rsi, r10
    rsi = t234;

    // 0x18117f2f1: sub rsi, rdx
    rsi = v18481;

    // 0x18117f2f4: add rsi, r8
    rsi = t235;

    // 0x18117f2f7: mov r10, r8
    r10 = v18412;

    // 0x18117f30a: sub r9, r8
    r9 = v18441;

    // 0x18117f317: add r8, r9
    r8 = t236;

    // 0x18117f31a: add r8, rcx
    r8 = t237;

    // 0x18117f31d: add rdx, rax
    rdx = v18416;

    // 0x18117f320: mov rax, rdi
    rax = v18404;

    // 0x18117f323: sub rax, rdx
    rax = v18558;

    // 0x18117f326: sub rax, rsi
    rax = v18560;

    // 0x18117f335: sub rax, r8
    rax = v18568;

    // 0x18117f33f: add rax, r10
    rax = t238;

    // 0x18117f34e: sub r9, r8
    r9 = v18524;

    // 0x18117f355: mov rax, qword ptr [rbp - 0x168]
    rax = v13594;

    // 0x18117f388: mov r8, qword ptr [rbp - 0x118]
    r8 = v14581;

    // 0x18117f396: mov rax, r8
    rax = v18714;

    // 0x18117f3a1: mov r15, qword ptr [rbp - 0x110]
    r15 = v14500;

    // 0x18117f3c6: mov r12, r9
    r12 = v18777;

    // 0x18117f3db: mov r10, rax
    r10 = v18724;

    // 0x18117f418: mov rsi, r15
    rsi = v18743;

    // 0x18117f42e: mov r12, r13
    r12 = v18790;

    // 0x18117f43e: mov r13, r10
    r13 = v18979;

    // 0x18117f459: mov r14, r12
    r14 = v18997;

    // 0x18117f463: mov rcx, r14
    rcx = v19029;

    // 0x18117f46a: mov rax, r14
    rax = v19029;

    // 0x18117f487: mov r14, r12
    r14 = v18997;

    // 0x18117f491: mov rcx, r14
    rcx = v19088;

    // 0x18117f498: mov r13, r14
    r13 = v19088;

    // 0x18117f4c3: mov r15, r12
    r15 = v18997;

    // 0x18117f4d1: mov rcx, r15
    rcx = v19166;

    // 0x18117f4d8: mov r13, r15
    r13 = v19166;

    // 0x18117f4fd: mov rcx, r12
    rcx = v19222;

    // 0x18117f504: mov r15, r12
    r15 = v19222;

    // 0x18117f53a: mov r14, qword ptr [rbp - 0x180]
    r14 = v14685;

    // 0x18117f552: mov rax, qword ptr [rbp - 0xf0]
    rax = v15121;

    // 0x18117f59e: mov r11, qword ptr [rbp - 0x118]
    r11 = v18856;

    // 0x18117f5c6: or rdx, rax
    rdx = v19494;

    // 0x18117f5ec: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15136;

    // 0x18117f601: mov rdi, qword ptr [rbp - 0x70]
    rdi = v18633;

    // 0x18117f605: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v18618;

    // 0x18117f60c: sub rdi, r11
    rdi = v19604;

    // 0x18117f60f: add rdi, rdx
    rdi = v19608;

    // 0x18117f619: add rdi, rax
    rdi = t239;

    // 0x18117f626: lea rax, [rdi + rdx]
    rax = t240;

    // 0x18117f62f: sub rdx, rax
    rdx = v19641;

    // 0x18117f636: mov rcx, qword ptr [rbp - 0x128]
    rcx = v18591;

    // 0x18117f63d: add rcx, rdx
    rcx = t241;

    // 0x18117f640: sub rcx, r11
    rcx = v19670;

    // 0x18117f648: mov rsi, rdx
    rsi = v19649;

    // 0x18117f64b: sub rsi, rcx
    rsi = v19690;

    // 0x18117f64e: add rsi, rdi
    rsi = t242;

    // 0x18117f66f: mov r13, qword ptr [rbp - 0x50]
    r13 = v16519;

    // 0x18117f677: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v9988;

    // 0x18117f690: mov r15, r12
    r15 = v19733;

    // 0x18117f6a2: mov r10, rdx
    r10 = v19719;

    // 0x18117f6c2: mov r14, r12
    r14 = v19733;

    // 0x18117f6d3: mov r12, qword ptr [rbp - 0x138]
    r12 = v9869;

    // 0x18117f6da: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v16860;

    // 0x18117f6e5: mov r8, qword ptr [rbp - 0xf8]
    r8 = v17164;

    // 0x18117f6f1: mov r8, qword ptr [rbp - 0x60]
    r8 = v18328;

    // 0x18117f704: sete r8b
    r8 = t243;

    // 0x18117f71e: add r9, qword ptr [rbp - 0x70]
    r9 = t244;

    // 0x18117f72a: add r9, rdx
    r9 = v19953;

    // 0x18117f72d: add r9, qword ptr [rbp - 0x18]
    r9 = t245;

    // 0x18117f731: mov rdi, qword ptr [rbp - 0x1c8]
    rdi = v18420;

    // 0x18117f738: add rdi, qword ptr [rbp - 0xe0]
    rdi = v19986;

    // 0x18117f73f: add rdi, qword ptr [rbp - 0xd8]
    rdi = v19988;

    // 0x18117f746: sub r9, r11
    r9 = v19978;

    // 0x18117f749: add rdi, r11
    rdi = v19996;

    // 0x18117f74c: add rdi, rax
    rdi = v20012;

    // 0x18117f74f: sub r9, rcx
    r9 = v20004;

    // 0x18117f752: add rdi, rcx
    rdi = v20020;

    // 0x18117f755: sub r9, rsi
    r9 = v20028;

    // 0x18117f758: add rdi, rsi
    rdi = v20036;

    // 0x18117f765: add rax, rdi
    rax = t246;

    // 0x18117f768: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v16836;

    // 0x18117f773: add rax, r9
    rax = v20062;

    // 0x18117f77e: mov r8, qword ptr [rbp - 0x218]
    r8 = v10215;

    // 0x18117f785: mov rax, qword ptr [rbp - 0x170]
    rax = v11577;

    // 0x18117f78c: sub rax, r8
    rax = t247;

    // 0x18117f78f: mov r14, qword ptr [rbp - 0x30]
    r14 = v16446;

    // 0x18117f793: mov rdx, r14
    rdx = v20107;

    // 0x18117f796: or rdx, qword ptr [rbp - 0x10]
    rdx = v15746;

    // 0x18117f79e: mov r10, qword ptr [rbp - 0x168]
    r10 = v13594;

    // 0x18117f7a5: sub r10, r8
    r10 = t248;

    // 0x18117f7a8: sub r10, rdx
    r10 = v20124;

    // 0x18117f7ab: mov r15, qword ptr [rbp - 0x58]
    r15 = v16486;

    // 0x18117f7af: mov rax, r15
    rax = v20140;

    // 0x18117f7b2: mov r11, qword ptr [rbp - 0x38]
    r11 = v16470;

    // 0x18117f7b6: or rax, r11
    rax = v20144;

    // 0x18117f7b9: mov rbx, rax
    rbx = v20146;

    // 0x18117f7c0: or r13, qword ptr [rbp - 0x28]
    r13 = v16570;

    // 0x18117f7c4: mov rax, rdi
    rax = v20070;

    // 0x18117f7c7: or rdi, r14
    rdi = v20107;

    // 0x18117f7ca: or rdi, r11
    rdi = v20144;

    // 0x18117f7cd: or rdi, r15
    rdi = v20140;

    // 0x18117f7d0: or rdi, r13
    rdi = v20166;

    // 0x18117f7d3: or r13, rbx
    r13 = v20153;

    // 0x18117f7da: add r13, rdx
    r13 = v20118;

    // 0x18117f7dd: add r8, r13
    r8 = v20095;

    // 0x18117f7e7: add r13, r8
    r13 = v20222;

    // 0x18117f7fc: mov r13, qword ptr [rbp - 0x88]
    r13 = v9990;

    // 0x18117f813: xor rsi, qword ptr [rbp - 0xd0]
    rsi = t249;

    // 0x18117f81a: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v10228;

    // 0x18117f821: sub r9, rsi
    r9 = t250;

    // 0x18117f824: mov rcx, qword ptr [rbp - 0x108]
    rcx = v16985;

    // 0x18117f82b: or rcx, r14
    rcx = v20299;

    // 0x18117f82e: imul rcx, r9
    rcx = v20291;

    // 0x18117f832: add rsi, rcx
    rsi = t251;

    // 0x18117f835: mov rbx, rcx
    rbx = v20308;

    // 0x18117f842: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v14456;

    // 0x18117f849: mov r8, r10
    r8 = v20324;

    // 0x18117f850: sub r8, rsi
    r8 = t252;

    // 0x18117f857: sub r10, rsi
    r10 = t253;

    // 0x18117f85a: mov rcx, qword ptr [rbp - 0x190]
    rcx = v13592;

    // 0x18117f865: sub rdx, rsi
    rdx = t254;

    // 0x18117f868: sub rcx, rsi
    rcx = t255;

    // 0x18117f86b: add rsi, r8
    rsi = v20312;

    // 0x18117f86e: sub r10, r8
    r10 = v20344;

    // 0x18117f871: sub rdx, r8
    rdx = v20358;

    // 0x18117f874: sub rcx, r8
    rcx = v20366;

    // 0x18117f877: add r8, rbx
    r8 = v20320;

    // 0x18117f87a: sub r9, r8
    r9 = t256;

    // 0x18117f882: add rsi, r10
    rsi = v20374;

    // 0x18117f885: sub rdx, r10
    rdx = v20390;

    // 0x18117f888: sub rcx, r10
    rcx = v20398;

    // 0x18117f88b: mov r8, r9
    r8 = v20414;

    // 0x18117f88e: sub r8, r10
    r8 = v20450;

    // 0x18117f895: add rsi, rdx
    rsi = v20426;

    // 0x18117f898: sub rcx, rdx
    rcx = v20442;

    // 0x18117f89b: sub r8, rdx
    r8 = v20452;

    // 0x18117f8a3: add rsi, rcx
    rsi = v20464;

    // 0x18117f8a6: sub r8, rcx
    r8 = v20480;

    // 0x18117f8ad: add r8, rsi
    r8 = v20492;

    // 0x18117f8b8: mov r8, qword ptr [rbp - 0x120]
    r8 = v10332;

    // 0x18117f8bf: mov rsi, qword ptr [rbp - 0x220]
    rsi = v10254;

    // 0x18117f8c6: sub r8, rsi
    r8 = t257;

    // 0x18117f8c9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15491;

    // 0x18117f8cd: mov rdx, rcx
    rdx = v20543;

    // 0x18117f8d4: mov r9, qword ptr [rbp - 0x40]
    r9 = v18463;

    // 0x18117f8d8: sub r9, rsi
    r9 = t258;

    // 0x18117f8db: add rsi, rdx
    rsi = v20533;

    // 0x18117f8de: sub r9, rdx
    r9 = v20553;

    // 0x18117f8e1: sub r8, rdx
    r8 = v20535;

    // 0x18117f8e4: mov r11, qword ptr [rbp - 0x10]
    r11 = v15746;

    // 0x18117f8ec: add rsi, r9
    rsi = v20561;

    // 0x18117f8ef: sub r8, r9
    r8 = v20577;

    // 0x18117f8f6: add rdi, rsi
    rdi = v20591;

    // 0x18117f901: mov rsi, rcx
    rsi = v20543;

    // 0x18117f904: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v10267;

    // 0x18117f92b: add rsi, rdi
    rsi = v20632;

    // 0x18117f92e: mov r8, rdx
    r8 = v20640;

    // 0x18117f931: sub r8, rdi
    r8 = t259;

    // 0x18117f937: mov rcx, qword ptr [rbp - 0x130]
    rcx = v11583;

    // 0x18117f942: lea r10, [r8 + rcx]
    r10 = v20660;

    // 0x18117f94a: sub r8, r10
    r8 = v20660;

    // 0x18117f94d: add r9, r8
    r9 = v20687;

    // 0x18117f961: add r11, r8
    r11 = t260;

    // 0x18117f964: sub r11, r9
    r11 = v20716;

    // 0x18117f971: add rdi, r11
    rdi = t261;

    // 0x18117f981: mov r14, qword ptr [rbp - 0x48]
    r14 = v18997;

    // 0x18117f995: mov r15, qword ptr [rbp - 0xf0]
    r15 = v19366;

    // 0x18117f9b0: sub r11, r15
    r11 = v20786;

    // 0x18117f9c0: imul rbx, qword ptr [rbp - 0x180]
    rbx = v20804;

    // 0x18117f9c8: add r8, r14
    r8 = t262;

    // 0x18117f9cb: sub r8, r9
    r8 = v20816;

    // 0x18117f9ce: add r8, r15
    r8 = v20824;

    // 0x18117f9d1: add r8, rbx
    r8 = t263;

    // 0x18117f9d4: add rsi, r10
    rsi = v20650;

    // 0x18117f9d7: add rsi, r9
    rsi = v20848;

    // 0x18117f9da: mov r14, qword ptr [rbp - 0x38]
    r14 = v16470;

    // 0x18117f9de: mov rcx, r14
    rcx = v20864;

    // 0x18117f9e5: add rsi, rcx
    rsi = v20856;

    // 0x18117f9e8: sub r8, rcx
    r8 = v20840;

    // 0x18117f9eb: mov r11, r8
    r11 = v20880;

    // 0x18117f9ee: mov r15, qword ptr [rbp - 0x28]
    r15 = v16570;

    // 0x18117f9f6: sub rdi, rcx
    rdi = v20734;

    // 0x18117f9f9: sub rdi, r11
    rdi = v20896;

    // 0x18117f9fc: mov r12, qword ptr [rbp - 0x58]
    r12 = v16486;

    // 0x18117fa08: add rsi, rbx
    rsi = v20872;

    // 0x18117fa0b: sub r8, rbx
    r8 = v20880;

    // 0x18117fa0e: sub rdx, r10
    rdx = v20640;

    // 0x18117fa11: sub rdx, r9
    rdx = v20936;

    // 0x18117fa14: sub rdx, rcx
    rdx = v20944;

    // 0x18117fa17: sub rdx, r11
    rdx = v20952;

    // 0x18117fa1a: sub rdx, rdi
    rdx = v20960;

    // 0x18117fa1d: mov r13, qword ptr [rbp - 0x50]
    r13 = v16519;

    // 0x18117fa25: add rsi, r8
    rsi = v20920;

    // 0x18117fa28: sub rdx, r8
    rdx = v20968;

    // 0x18117fa2b: mov rcx, rax
    rcx = v20173;

    // 0x18117fa32: add rdx, rsi
    rdx = v20982;

    // 0x18117fa35: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9869;

    // 0x18117fa43: mov rax, qword ptr [rbp - 0xd0]
    rax = v10280;

    // 0x18117fa4a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v18274;

    // 0x18117fa51: sub rdx, rax
    rdx = t264;

    // 0x18117fa58: mov rbx, rcx
    rbx = v20998;

    // 0x18117fa5b: add rdx, rax
    rdx = v21025;

    // 0x18117fa8b: mov r9, qword ptr [rbp - 0x198]
    r9 = v10293;

    // 0x18117fa9a: add r9, rdi
    r9 = v21079;

    // 0x18117fa9d: mov r10, qword ptr [rbp - 0x210]
    r10 = v11986;

    // 0x18117faac: lea rcx, [r9 + r10]
    rcx = v21093;

    // 0x18117fac5: add r10, rdx
    r10 = v21135;

    // 0x18117fac8: add r9, r10
    r9 = v21093;

    // 0x18117facb: add r10, rdi
    r10 = v21089;

    // 0x18117face: mov rsi, r10
    rsi = v21155;

    // 0x18117fad8: add r9, rsi
    r9 = v21147;

    // 0x18117fadb: mov rax, qword ptr [rbp - 0x48]
    rax = v18997;

    // 0x18117fae2: sub rax, rdx
    rax = v21187;

    // 0x18117fae5: sub rax, rsi
    rax = v21195;

    // 0x18117fae8: mov rdi, rax
    rdi = v21203;

    // 0x18117faeb: mov r11, rax
    r11 = v21203;

    // 0x18117faf2: add r10, rsi
    r10 = v21173;

    // 0x18117faf5: add r10, rdi
    r10 = v21215;

    // 0x18117faff: mov r15, r12
    r15 = v20912;

    // 0x18117fb06: add r9, r8
    r9 = v21177;

    // 0x18117fb09: sub r11, r8
    r11 = v21213;

    // 0x18117fb0c: mov rax, qword ptr [rbp - 0xc0]
    rax = v17807;

    // 0x18117fb16: sub rax, rdx
    rax = v21269;

    // 0x18117fb19: sub rax, rsi
    rax = v21277;

    // 0x18117fb1c: sub rax, rdi
    rax = v21285;

    // 0x18117fb1f: sub rax, r10
    rax = v21293;

    // 0x18117fb26: add r9, r11
    r9 = v21251;

    // 0x18117fb29: sub rax, r11
    rax = v21301;

    // 0x18117fb30: mov r14, rbx
    r14 = v21041;

    // 0x18117fb33: add rax, r9
    rax = v21313;

    // 0x18117fb36: mov r12, qword ptr [rbp - 0x138]
    r12 = v9869;

    // 0x18117fb45: mov rsi, qword ptr [rbp - 0x228]
    rsi = v10319;

    // 0x18117fb5d: mov rdi, qword ptr [rbp - 0x230]
    rdi = v10306;

    // 0x18117fb8b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10025;

    // 0x18117fbec: imul rcx, rdx
    rcx = v21380;

    // 0x18117fc18: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v10176;

    // 0x18117fc22: mov r10, qword ptr [rbp - 0x20]
    r10 = v15491;

    // 0x18117fc37: sub rsi, rcx
    rsi = v21583;

    // 0x18117fc55: mov r9, qword ptr [rbp - 0x30]
    r9 = v16446;

    // 0x18117fc5d: sub rsi, rdi
    rsi = v21617;

    // 0x18117fc72: add rdi, rcx
    rdi = v21595;

    // 0x18117fc7f: add rax, rdi
    rax = v21679;

    // 0x18117fc82: add rax, r8
    rax = v21681;

    // 0x18117fca6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15318;

    // 0x18117fcc6: lea rdx, [rsi + rcx]
    rdx = v21741;

    // 0x18117fcce: sub rsi, rdx
    rsi = v21737;

    // 0x18117fcdb: add rdi, rsi
    rdi = v21757;

    // 0x18117fce3: sub rsi, rdi
    rsi = v21749;

    // 0x18117fce6: add rcx, rsi
    rcx = v21741;

    // 0x18117fced: sub rsi, rcx
    rsi = v21771;

    // 0x18117fcfa: lea r10, [rsi + r8]
    r10 = v21799;

    // 0x18117fd03: sub rsi, r10
    rsi = v21791;

    // 0x18117fd10: lea r11, [rsi + r9]
    r11 = v21815;

    // 0x18117fd19: sub rsi, r11
    rsi = v21807;

    // 0x18117fd1c: add r8, rsi
    r8 = v21799;

    // 0x18117fd23: sub rsi, r8
    rsi = v21823;

    // 0x18117fd26: add r9, rsi
    r9 = v21815;

    // 0x18117fd2d: sub rsi, r9
    rsi = v21843;

    // 0x18117fd3a: add rbx, rsi
    rbx = v21871;

    // 0x18117fd41: add rax, qword ptr [rbp - 0x1a8]
    rax = v9988;

    // 0x18117fd48: add rax, rdx
    rax = v21885;

    // 0x18117fd4b: add rax, rdi
    rax = v21893;

    // 0x18117fd4e: add rax, rcx
    rax = v21901;

    // 0x18117fd51: add rax, r10
    rax = v21909;

    // 0x18117fd54: add rax, r11
    rax = v21917;

    // 0x18117fd57: add rax, r8
    rax = v21925;

    // 0x18117fd5a: add rax, r9
    rax = v21933;

    // 0x18117fd5d: add rax, rbx
    rax = v21941;

    // 0x18117fd7b: pop rbp
    rbp = v9140;

    // 0x1803d2b85: mov rsp, r12
    rsp = v21343;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v19885;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9222;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19898;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v20076;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9102;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v20242;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v20512;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9229;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v20611;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v21004;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v21043;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9130;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v21335;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9140;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9144;

    // 0x1800014bc: mov rsi, rdx
    rsi = v22017;

    // 0x1800014bf: mov rax, rcx
    rax = v22015;

    // 0x1800014cc: mov r8, rcx
    r8 = v22015;

    // 0x1800014cf: imul r8, rdx
    r8 = t265;

    // 0x1800014d3: mov r10, r8
    r10 = v22119;

    // 0x1800014d6: shr r10, 0x20
    r10 = t266;

    // 0x1800014da: mov rcx, r8
    rcx = v22119;

    // 0x1800014dd: shr rcx, 0x3c
    rcx = t267;

    // 0x1800014e1: shr r10, cl
    r10 = t268;

    // 0x1800014e4: xor r10, r8
    r10 = t269;

    // 0x1800014e7: imul r10, rdx
    r10 = t270;

    // 0x1800014eb: xor r10, rax
    r10 = t271;

    // 0x1800014ee: mov rcx, qword ptr [rsi + 0x18]
    rcx = t272;

    // 0x1800014fc: imul rdx, r10
    rdx = t273;

    // 0x18000150a: xor rdi, rdx
    rdi = t274;

    // 0x1800015d9: pop rdi
    rdi = v22001;

    // 0x1800015da: pop rsi
    rsi = v22043;

    // 0x180390143: pop rax
    rax = v22113;

    // 0x18039025e: pop rbx
    rbx = v22035;

    // 0x18039025f: pop rax
    rax = v22297;

    // 0x1803901b4: pop rax
    rax = v22424;

    // 0x180390241: lea r12, [rsp + 8]
    r12 = 0x7fff001fee40;

    // 0x18021b85f: mov rax, qword ptr [r12]
    rax = v22851;

    // 0x1807beadc: mov rbp, rsp
    rbp = v22944;

    // 0x1807beadf: sub rsp, 0x150
    rsp = 0x7fff001fece0;

    // 0x1807beae6: mov rax, qword ptr [r12]
    rax = v22884;

    // 0x1807beaf1: mov rax, qword ptr [r12 + 8]
    rax = v22226;

    // 0x1807beafd: mov rax, qword ptr [r12 + 0x38]
    rax = v22119;

    // 0x1807beb09: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v22027;

    // 0x1807beb11: mov rbx, qword ptr [r12 + 0x198]
    rbx = v22905;

    // 0x1807beb19: lea eax, [rcx + 0x30]
    rax = t275;

    // 0x1807beb21: and eax, edx
    rax = t276;

    // 0x1807beb23: mov rdx, rcx
    rdx = v23005;

    // 0x1807beb26: shr rdx, 0x1c
    rdx = t277;

    // 0x1807beb2f: setb sil
    rsi = t278;

    // 0x1807beb33: add edx, esi
    rdx = t279;

    // 0x1807beb35: mov rdi, rdx
    rdi = v23049;

    // 0x1807beb38: shl rdi, 0x1c
    rdi = t280;

    // 0x1807beb3c: or rax, rdi
    rax = t281;

    // 0x1807beb3f: shr rcx, 0x38
    rcx = t282;

    // 0x1807beb49: sete dl
    rdx = t283;

    // 0x1807beb4c: and sil, dl
    rsi = t284;

    // 0x1807beb4f: add sil, cl
    rsi = t285;

    // 0x1807beb52: movzx ecx, sil
    rcx = t286;

    // 0x1807beb56: shl rcx, 0x38
    rcx = t287;

    // 0x1807beb64: and rax, rdx
    rax = t288;

    // 0x1807beb67: or rax, rcx
    rax = t289;

    // 0x1807bebba: mov rcx, rsi
    rcx = v23191;

    // 0x1807bebbd: sub rcx, rax
    rcx = t290;

    // 0x1807bebc0: imul rcx, rdx
    rcx = v23214;

    // 0x1807bebc4: imul r14, qword ptr [r12 + 0xa0]
    r14 = t291;

    // 0x1807bebcd: mov r11, qword ptr [r12 + 0x50]
    r11 = v22408;

    // 0x1807bebd9: mov rdx, qword ptr [r12 + 0x78]
    rdx = v22166;

    // 0x1807bebe5: mov rdx, qword ptr [r12 + 0x80]
    rdx = v22170;

    // 0x1807bebf4: mov r8, qword ptr [r12 + 0xc0]
    r8 = v22572;

    // 0x1807bec00: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v22029;

    // 0x1807bec0f: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v22421;

    // 0x1807bec1b: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v22037;

    // 0x1807bec27: mov rdx, qword ptr [r12 + 0x120]
    rdx = v22229;

    // 0x1807bec36: mov rdx, qword ptr [r12 + 0x170]
    rdx = v22585;

    // 0x1807bec45: mov rcx, qword ptr [rcx + rax]
    rcx = v18576;

    // 0x1807bec53: mov rdx, rcx
    rdx = v23347;

    // 0x1807bec56: mov r9, rcx
    r9 = v23347;

    // 0x1807bec59: xor rdx, rax
    rdx = v23349;

    // 0x1807bec60: mov rcx, rdx
    rcx = v23362;

    // 0x1807bec67: mov rsi, rdx
    rsi = v23362;

    // 0x1807bec78: mov rdi, rsi
    rdi = v23398;

    // 0x1807bec85: mov rdx, r9
    rdx = v23353;

    // 0x1807bec88: mov r10, r9
    r10 = v23353;

    // 0x1807bec8b: xor rdx, rax
    rdx = v23404;

    // 0x1807bec92: mov rcx, rdx
    rcx = v23417;

    // 0x1807bec99: mov rsi, rdx
    rsi = v23417;

    // 0x1807becad: mov r9, rdi
    r9 = v23402;

    // 0x1807becc7: mov rdx, r10
    rdx = v23408;

    // 0x1807becca: mov r13, r10
    r13 = v23408;

    // 0x1807becd1: xor rdx, rax
    rdx = v23475;

    // 0x1807becd8: mov rcx, rdx
    rcx = v23499;

    // 0x1807becdf: mov rsi, rdx
    rsi = v23499;

    // 0x1807becf0: mov rax, r9
    rax = v23464;

    // 0x1807bed14: mov rsi, rbx
    rsi = v23007;

    // 0x1807bed17: add r15, r8
    r15 = 0x2e46d043f706a0b;

    // 0x1807bed21: mov rdx, r10
    rdx = v23587;

    // 0x1807bed31: add rdx, r8
    rdx = 0xb93055e53f4aedac;

    // 0x1807bed36: or rcx, rdi
    rcx = v23468;

    // 0x1807bed46: mov r8, r13
    r8 = v23479;

    // 0x1807bed49: xor r8, rdi
    r8 = v23625;

    // 0x1807bed50: mov rcx, r8
    rcx = v23636;

    // 0x1807bed57: mov r9, r8
    r9 = v23636;

    // 0x1807bed82: mov r13, rax
    r13 = v23697;

    // 0x1807bed89: mov rdi, r11
    rdi = v23230;

    // 0x1807bed8c: sub rdi, r10
    rdi = 0xffff80027fdfc909;

    // 0x1807bed9f: mov rcx, r14
    rcx = v23226;

    // 0x1807beda2: add rcx, qword ptr [rbp - 0x80]
    rcx = t292;

    // 0x1807bedb0: mov r10, rcx
    r10 = v23746;

    // 0x1807bedb3: mov r11, rcx
    r11 = v23746;

    // 0x1807bedb6: xor r10, r9
    r10 = t293;

    // 0x1807bedb9: imul r10, r9
    r10 = t294;

    // 0x1807bedbd: mov rcx, r10
    rcx = v23767;

    // 0x1807bedc0: shr rcx, 0x3c
    rcx = t295;

    // 0x1807bedc4: mov rax, r10
    rax = v23767;

    // 0x1807bedc7: shr rax, 0x20
    rax = t296;

    // 0x1807bedcb: shr rax, cl
    rax = t297;

    // 0x1807bedd8: add rbx, r8
    rbx = 0xffff800280120e68;

    // 0x1807beddb: xor rax, r10
    rax = t298;

    // 0x1807bedde: imul rax, r9
    rax = t299;

    // 0x1807bedec: mov r9, r11
    r9 = v23758;

    // 0x1807bedef: mov r14, r11
    r14 = v23758;

    // 0x1807bedf2: xor r9, r8
    r9 = t300;

    // 0x1807bedf5: imul r9, r8
    r9 = t301;

    // 0x1807bedf9: mov rcx, r9
    rcx = v23830;

    // 0x1807bedfc: shr rcx, 0x3c
    rcx = t302;

    // 0x1807bee00: mov r10, r9
    r10 = v23830;

    // 0x1807bee03: shr r10, 0x20
    r10 = t303;

    // 0x1807bee07: shr r10, cl
    r10 = t304;

    // 0x1807bee0a: xor r10, r9
    r10 = t305;

    // 0x1807bee0d: imul r10, r8
    r10 = t306;

    // 0x1807bee11: mov r11, r13
    r11 = v23704;

    // 0x1807bee14: imul r11, rdx
    r11 = v23601;

    // 0x1807bee18: xor r10, rax
    r10 = t307;

    // 0x1807bee1b: mov r13, rax
    r13 = v23813;

    // 0x1807bee2a: xor r9, r10
    r9 = t308;

    // 0x1807bee2d: setne al
    rax = t309;

    // 0x1807bee41: mov r10, r14
    r10 = v23821;

    // 0x1807bee44: mov rax, r14
    rax = v23821;

    // 0x1807bee4e: xor r10, r8
    r10 = t310;

    // 0x1807bee51: imul r10, r8
    r10 = t311;

    // 0x1807bee55: mov rcx, r10
    rcx = v23938;

    // 0x1807bee58: shr rcx, 0x3c
    rcx = t312;

    // 0x1807bee5c: mov r14, r10
    r14 = v23938;

    // 0x1807bee5f: shr r14, 0x20
    r14 = t313;

    // 0x1807bee63: shr r14, cl
    r14 = t314;

    // 0x1807bee66: xor r14, r10
    r14 = t315;

    // 0x1807bee69: imul r14, r8
    r14 = t316;

    // 0x1807bee6d: xor r14, r13
    r14 = t317;

    // 0x1807bee81: xor rcx, r14
    rcx = t318;

    // 0x1807bee84: setne r8b
    r8 = t319;

    // 0x1807bee92: or rcx, r9
    rcx = t320;

    // 0x1807bee95: sete r8b
    r8 = t321;

    // 0x1807bee99: movabs r9, 0x56c92c966a9b4b25
    r9 = 0x56c92c966a9b4b25;

    // 0x1807beea3: xor rax, r9
    rax = t322;

    // 0x1807beea6: imul rax, r9
    rax = t323;

    // 0x1807beeaa: mov rcx, rax
    rcx = v24050;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t331;
    *(uint8_t*)0x7fff001fee7e = t332;
    *(uint8_t*)0x7fff001fee7d = t333;
    *(uint8_t*)0x7fff001fee7c = t334;
    *(uint8_t*)0x7fff001fee7b = t335;
    *(uint8_t*)0x7fff001fee7a = t336;
    *(uint8_t*)0x7fff001fee79 = t337;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t345;
    *(uint8_t*)0x7fff001feebe = t346;
    *(uint8_t*)0x7fff001feebd = t347;
    *(uint8_t*)0x7fff001feebc = t348;
    *(uint8_t*)0x7fff001feebb = t349;
    *(uint8_t*)0x7fff001feeba = t350;
    *(uint8_t*)0x7fff001feeb9 = t351;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t352;
    *(uint8_t*)0x7fff001feec6 = t353;
    *(uint8_t*)0x7fff001feec5 = t354;
    *(uint8_t*)0x7fff001feec4 = t355;
    *(uint8_t*)0x7fff001feec3 = t356;
    *(uint8_t*)0x7fff001feec2 = t357;
    *(uint8_t*)0x7fff001feec1 = t358;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t359;
    *(uint8_t*)0x7fff001feee6 = t360;
    *(uint8_t*)0x7fff001feee5 = t361;
    *(uint8_t*)0x7fff001feee4 = t362;
    *(uint8_t*)0x7fff001feee3 = t363;
    *(uint8_t*)0x7fff001feee2 = t364;
    *(uint8_t*)0x7fff001feee1 = t365;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t366;
    *(uint8_t*)0x7fff001feefe = t367;
    *(uint8_t*)0x7fff001feefd = t368;
    *(uint8_t*)0x7fff001feefc = t369;
    *(uint8_t*)0x7fff001feefb = t370;
    *(uint8_t*)0x7fff001feefa = t371;
    *(uint8_t*)0x7fff001feef9 = t372;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t373;
    *(uint8_t*)0x7fff001fef0e = t374;
    *(uint8_t*)0x7fff001fef0d = t375;
    *(uint8_t*)0x7fff001fef0c = t376;
    *(uint8_t*)0x7fff001fef0b = t377;
    *(uint8_t*)0x7fff001fef0a = t378;
    *(uint8_t*)0x7fff001fef09 = t379;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t380;
    *(uint8_t*)0x7fff001fef36 = t381;
    *(uint8_t*)0x7fff001fef35 = t382;
    *(uint8_t*)0x7fff001fef34 = t383;
    *(uint8_t*)0x7fff001fef33 = t384;
    *(uint8_t*)0x7fff001fef32 = t385;
    *(uint8_t*)0x7fff001fef31 = t386;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t387;
    *(uint8_t*)0x7fff001fef66 = t388;
    *(uint8_t*)0x7fff001fef65 = t389;
    *(uint8_t*)0x7fff001fef64 = t390;
    *(uint8_t*)0x7fff001fef63 = t391;
    *(uint8_t*)0x7fff001fef62 = t392;
    *(uint8_t*)0x7fff001fef61 = t393;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t394;
    *(uint8_t*)0x7fff001fef7e = t395;
    *(uint8_t*)0x7fff001fef7d = t396;
    *(uint8_t*)0x7fff001fef7c = t397;
    *(uint8_t*)0x7fff001fef7b = t398;
    *(uint8_t*)0x7fff001fef7a = t399;
    *(uint8_t*)0x7fff001fef79 = t400;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t401;
    *(uint8_t*)0x7fff001fefbe = t402;
    *(uint8_t*)0x7fff001fefbd = t403;
    *(uint8_t*)0x7fff001fefbc = t404;
    *(uint8_t*)0x7fff001fefbb = t405;
    *(uint8_t*)0x7fff001fefba = t406;
    *(uint8_t*)0x7fff001fefb9 = t407;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803d2bb1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021b870: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021b881: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807beadb: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807beaea: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1807beaf6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t408;
    *(uint8_t*)0x7fff001fed86 = t409;
    *(uint8_t*)0x7fff001fed85 = t410;
    *(uint8_t*)0x7fff001fed84 = t411;
    *(uint8_t*)0x7fff001fed83 = t412;
    *(uint8_t*)0x7fff001fed82 = t413;
    *(uint8_t*)0x7fff001fed81 = t414;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x1807beb02: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t415;
    *(uint8_t*)0x7fff001fed06 = t416;
    *(uint8_t*)0x7fff001fed05 = t417;
    *(uint8_t*)0x7fff001fed04 = t418;
    *(uint8_t*)0x7fff001fed03 = t419;
    *(uint8_t*)0x7fff001fed02 = t420;
    *(uint8_t*)0x7fff001fed01 = t421;
    *(uint64_t*)0x7fff001fed00 = v2818;

    // 0x1807beb19: lea eax, [rcx + 0x30]
    *(bytes<0>*)<sym> = t422;

    // 0x1807beb21: and eax, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1807beb2c: cmp eax, 0x30
    *(bytes<0>*)<sym> = t424;

    // 0x1807beb33: add edx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x1807beb43: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t426;

    // 0x1807beb52: movzx ecx, sil
    *(bytes<0>*)<sym> = t427;
    *(bytes<0>*)<sym> = t428;

    // 0x1807beb76: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x327ea083003e3a33;

    // 0x1807beb7c: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v2974;

    // 0x1807beb8f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x327ea083003e3a34;

    // 0x1807beb95: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3004;

    // 0x1807bebd2: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v3056;

    // 0x1807bebde: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t429;
    *(uint8_t*)0x7fff001fed1e = t430;
    *(uint8_t*)0x7fff001fed1d = t431;
    *(uint8_t*)0x7fff001fed1c = t432;
    *(uint8_t*)0x7fff001fed1b = t433;
    *(uint8_t*)0x7fff001fed1a = t434;
    *(uint8_t*)0x7fff001fed19 = t435;
    *(uint64_t*)0x7fff001fed18 = v3069;

    // 0x1807bebed: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t436;
    *(uint8_t*)0x7fff001fecfe = t437;
    *(uint8_t*)0x7fff001fecfd = t438;
    *(uint8_t*)0x7fff001fecfc = t439;
    *(uint8_t*)0x7fff001fecfb = t440;
    *(uint8_t*)0x7fff001fecfa = t441;
    *(uint8_t*)0x7fff001fecf9 = t442;
    *(uint64_t*)0x7fff001fecf8 = v3082;

    // 0x1807bebfc: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v3095;

    // 0x1807bec08: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t443;
    *(uint8_t*)0x7fff001fece6 = t444;
    *(uint8_t*)0x7fff001fece5 = t445;
    *(uint8_t*)0x7fff001fece4 = t446;
    *(uint8_t*)0x7fff001fece3 = t447;
    *(uint8_t*)0x7fff001fece2 = t448;
    *(uint8_t*)0x7fff001fece1 = t449;
    *(uint64_t*)0x7fff001fece0 = v3108;

    // 0x1807bec17: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t450;
    *(uint8_t*)0x7fff001fedee = t451;
    *(uint8_t*)0x7fff001feded = t452;
    *(uint8_t*)0x7fff001fedec = t453;
    *(uint8_t*)0x7fff001fedeb = t454;
    *(uint8_t*)0x7fff001fedea = t455;
    *(uint8_t*)0x7fff001fede9 = t456;
    *(uint64_t*)0x7fff001fede8 = v3121;

    // 0x1807bec23: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3134;

    // 0x1807bec2f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t457;
    *(uint8_t*)0x7fff001fed7e = t458;
    *(uint8_t*)0x7fff001fed7d = t459;
    *(uint8_t*)0x7fff001fed7c = t460;
    *(uint8_t*)0x7fff001fed7b = t461;
    *(uint8_t*)0x7fff001fed7a = t462;
    *(uint8_t*)0x7fff001fed79 = t463;
    *(uint64_t*)0x7fff001fed78 = v3147;

    // 0x1807bec3e: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3160;

    // 0x1807beccd: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3234;

    // 0x1807becf3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3290;

    // 0x1807bed75: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bed85: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3523;

    // 0x1807bee30: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3727;

    // 0x1807bee47: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t464;
    *(uint8_t*)0x7fff001fed76 = t465;
    *(uint8_t*)0x7fff001fed75 = t466;
    *(uint8_t*)0x7fff001fed74 = t467;
    *(uint8_t*)0x7fff001fed73 = t468;
    *(uint8_t*)0x7fff001fed72 = t469;
    *(uint8_t*)0x7fff001fed71 = t470;
    *(uint64_t*)0x7fff001fed70 = v3647;

    // 0x1807bee70: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t471;
    *(uint8_t*)0x7fff001fedde = t472;
    *(uint8_t*)0x7fff001feddd = t473;
    *(uint8_t*)0x7fff001feddc = t474;
    *(uint8_t*)0x7fff001feddb = t475;
    *(uint8_t*)0x7fff001fedda = t476;
    *(uint8_t*)0x7fff001fedd9 = t477;
    *(uint64_t*)0x7fff001fedd8 = v3709;

    // 0x1807bee88: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v3838;

    // 0x1807beed1: cmp r14, rcx
    *(bytes<0>*)<sym> = t478;

    // 0x1807beed7: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3940;

    // 0x1807beee6: and ecx, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x1807beef0: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t480;
    *(uint8_t*)0x7fff001fee1e = t481;
    *(uint8_t*)0x7fff001fee1d = t482;
    *(uint8_t*)0x7fff001fee1c = t483;
    *(uint8_t*)0x7fff001fee1b = t484;
    *(uint8_t*)0x7fff001fee1a = t485;
    *(uint8_t*)0x7fff001fee19 = t486;
    *(uint64_t*)0x7fff001fee18 = v3958;

    // 0x1807bef0e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3403;

    // 0x1807bef12: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf39f3475b58c1b0a;

    // 0x1807bef95: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t487;
    *(uint8_t*)0x7fff001fee06 = t488;
    *(uint8_t*)0x7fff001fee05 = t489;
    *(uint8_t*)0x7fff001fee04 = t490;
    *(uint8_t*)0x7fff001fee03 = t491;
    *(uint8_t*)0x7fff001fee02 = t492;
    *(uint8_t*)0x7fff001fee01 = t493;
    *(uint64_t*)0x7fff001fee00 = v4177;

    // 0x1807bef99: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4032;

    // 0x1807befa1: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4207;

    // 0x1807befb6: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4236;

    // 0x1807befca: mov dword ptr [rbp - 0x8c], eax
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1807befd0: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1807beff1: cmp esi, r12d
    *(bytes<0>*)<sym> = 0xf0000008;

    // 0x1807beffc: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4308;

    // 0x1807bf01e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1807bf047: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4456;

    // 0x1807bf06c: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf075: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf083: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4102;

    // 0x1807bf08d: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf0a5: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf0af: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf0d1: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf0da: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf100: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v4797;

    // 0x1807bf109: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v4816;

    // 0x1807bf119: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf121: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf138: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4889;

    // 0x1807bf144: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1807bf153: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf158: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf16a: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf17b: mov dword ptr [rbp - 0x84], r10d
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1807bf2d1: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5416;

    // 0x1807bf311: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t494;
    *(uint8_t*)0x7fff001fed4e = t495;
    *(uint8_t*)0x7fff001fed4d = t496;
    *(uint8_t*)0x7fff001fed4c = t497;
    *(uint8_t*)0x7fff001fed4b = t498;
    *(uint8_t*)0x7fff001fed4a = t499;
    *(uint8_t*)0x7fff001fed49 = t500;
    *(uint64_t*)0x7fff001fed48 = v5492;

    // 0x1807bf37a: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5614;

    // 0x1807bf405: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v5781;

    // 0x1807bf45b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdf534e7db68e34f6;

    // 0x1807bf49a: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5945;

    // 0x1807bf4dd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6035;

    // 0x1807bf501: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd564f1ef421c66e1;

    // 0x1807bf546: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfaebf1234840287f;

    // 0x1807bf586: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x455ad4513e2de8ce;

    // 0x1807bf5bc: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6296;

    // 0x1807bf606: and r15d, edi
    *(bytes<0>*)<sym> = t501;

    // 0x1807bf609: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t502;
    *(uint8_t*)0x7fff001fee1e = t503;
    *(uint8_t*)0x7fff001fee1d = t504;
    *(uint8_t*)0x7fff001fee1c = t505;
    *(uint8_t*)0x7fff001fee1b = t506;
    *(uint8_t*)0x7fff001fee1a = t507;
    *(uint8_t*)0x7fff001fee19 = t508;
    *(uint64_t*)0x7fff001fee18 = v6399;

    // 0x1807bf618: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t509;
    *(uint8_t*)0x7fff001fedde = t510;
    *(uint8_t*)0x7fff001feddd = t511;
    *(uint8_t*)0x7fff001feddc = t512;
    *(uint8_t*)0x7fff001feddb = t513;
    *(uint8_t*)0x7fff001fedda = t514;
    *(uint8_t*)0x7fff001fedd9 = t515;
    *(uint64_t*)0x7fff001fedd8 = v6428;

    // 0x1807bf706: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6694;

    // 0x1807bf749: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fed60 = v6766;

    // 0x1807bf764: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5fa6620503fa9781;

    // 0x1807bf7e7: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6826;

    // 0x1807bf7f2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t516;
    *(uint8_t*)0x7fff001fee06 = t517;
    *(uint8_t*)0x7fff001fee05 = t518;
    *(uint8_t*)0x7fff001fee04 = t519;
    *(uint8_t*)0x7fff001fee03 = t520;
    *(uint8_t*)0x7fff001fee02 = t521;
    *(uint8_t*)0x7fff001fee01 = t522;
    *(uint64_t*)0x7fff001fee00 = v6968;

    // 0x1807bf82d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t523;
    *(uint8_t*)0x7fff001fede6 = t524;
    *(uint8_t*)0x7fff001fede5 = t525;
    *(uint8_t*)0x7fff001fede4 = t526;
    *(uint8_t*)0x7fff001fede3 = t527;
    *(uint8_t*)0x7fff001fede2 = t528;
    *(uint8_t*)0x7fff001fede1 = t529;
    *(uint64_t*)0x7fff001fede0 = v7037;

    // 0x1807bf85f: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6818;

    // 0x1807bf86d: cmp edx, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1807bf876: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1807bf896: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf8aa: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf8e3: cmp dword ptr [rbp - 0x8c], edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1807bf8f0: cmp edx, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1807bf913: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bf928: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bfa53: cmp esi, edi
    *(bytes<0>*)<sym> = 0x27;

    // 0x1807bfa6b: cmp ebx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bfa7c: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t530;
    *(uint8_t*)0x7fff001fee46 = t531;
    *(uint8_t*)0x7fff001fee45 = t532;
    *(uint8_t*)0x7fff001fee44 = t533;
    *(uint8_t*)0x7fff001fee43 = t534;
    *(uint8_t*)0x7fff001fee42 = t535;
    *(uint8_t*)0x7fff001fee41 = t536;
    *(uint64_t*)0x7fff001fee40 = v7892;

    // 0x1807bfa84: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t537;
    *(uint8_t*)0x7fff001fee4e = t538;
    *(uint8_t*)0x7fff001fee4d = t539;
    *(uint8_t*)0x7fff001fee4c = t540;
    *(uint8_t*)0x7fff001fee4b = t541;
    *(uint8_t*)0x7fff001fee4a = t542;
    *(uint8_t*)0x7fff001fee49 = t543;
    *(uint64_t*)0x7fff001fee48 = v7905;

    // 0x1807bfa89: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t544;
    *(uint8_t*)0x7fff001fee7e = t545;
    *(uint8_t*)0x7fff001fee7d = t546;
    *(uint8_t*)0x7fff001fee7c = t547;
    *(uint8_t*)0x7fff001fee7b = t548;
    *(uint8_t*)0x7fff001fee7a = t549;
    *(uint8_t*)0x7fff001fee79 = t550;
    *(uint64_t*)0x7fff001fee78 = v7605;

    // 0x1807bfa8e: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t551;
    *(uint8_t*)0x7fff001feebe = t552;
    *(uint8_t*)0x7fff001feebd = t553;
    *(uint8_t*)0x7fff001feebc = t554;
    *(uint8_t*)0x7fff001feebb = t555;
    *(uint8_t*)0x7fff001feeba = t556;
    *(uint8_t*)0x7fff001feeb9 = t557;
    *(uint64_t*)0x7fff001feeb8 = v7812;

    // 0x1807bfba6: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t558;
    *(uint8_t*)0x7fff001fedee = t559;
    *(uint8_t*)0x7fff001feded = t560;
    *(uint8_t*)0x7fff001fedec = t561;
    *(uint8_t*)0x7fff001fedeb = t562;
    *(uint8_t*)0x7fff001fedea = t563;
    *(uint8_t*)0x7fff001fede9 = t564;
    *(uint64_t*)0x7fff001fede8 = v8301;

    // 0x1807bfbb0: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t565;
    *(uint8_t*)0x7fff001feec6 = t566;
    *(uint8_t*)0x7fff001feec5 = t567;
    *(uint8_t*)0x7fff001feec4 = t568;
    *(uint8_t*)0x7fff001feec3 = t569;
    *(uint8_t*)0x7fff001feec2 = t570;
    *(uint8_t*)0x7fff001feec1 = t571;
    *(uint64_t*)0x7fff001feec0 = v8327;

    // 0x1807bfce9: mov qword ptr [r12 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t572;
    *(uint8_t*)0x7fff001fef0e = t573;
    *(uint8_t*)0x7fff001fef0d = t574;
    *(uint8_t*)0x7fff001fef0c = t575;
    *(uint8_t*)0x7fff001fef0b = t576;
    *(uint8_t*)0x7fff001fef0a = t577;
    *(uint8_t*)0x7fff001fef09 = t578;
    *(uint64_t*)0x7fff001fef08 = v8699;

    // 0x1807bfcf5: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t579;
    *(uint8_t*)0x7fff001fef36 = t580;
    *(uint8_t*)0x7fff001fef35 = t581;
    *(uint8_t*)0x7fff001fef34 = t582;
    *(uint8_t*)0x7fff001fef33 = t583;
    *(uint8_t*)0x7fff001fef32 = t584;
    *(uint8_t*)0x7fff001fef31 = t585;
    *(uint64_t*)0x7fff001fef30 = v8718;

    // 0x1807bfd13: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t586;
    *(uint8_t*)0x7fff001fef3e = t587;
    *(uint8_t*)0x7fff001fef3d = t588;
    *(uint8_t*)0x7fff001fef3c = t589;
    *(uint8_t*)0x7fff001fef3b = t590;
    *(uint8_t*)0x7fff001fef3a = t591;
    *(uint8_t*)0x7fff001fef39 = t592;
    *(uint64_t*)0x7fff001fef38 = v8757;

    // 0x1807bfd3d: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t593;
    *(uint8_t*)0x7fff001fefb6 = t594;
    *(uint8_t*)0x7fff001fefb5 = t595;
    *(uint8_t*)0x7fff001fefb4 = t596;
    *(uint8_t*)0x7fff001fefb3 = t597;
    *(uint8_t*)0x7fff001fefb2 = t598;
    *(uint8_t*)0x7fff001fefb1 = t599;
    *(uint64_t*)0x7fff001fefb0 = v8792;

    // 0x1807bfd7b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t600;
    *(uint8_t*)0x7fff001fefde = t601;
    *(uint8_t*)0x7fff001fefdd = t602;
    *(uint8_t*)0x7fff001fefdc = t603;
    *(uint8_t*)0x7fff001fefdb = t604;
    *(uint8_t*)0x7fff001fefda = t605;
    *(uint8_t*)0x7fff001fefd9 = t606;
    *(uint64_t*)0x7fff001fefd8 = v8857;

    // 0x18001d782: push rsi
    *(uint8_t*)0x7fff001feff7 = t607;
    *(uint8_t*)0x7fff001feff6 = t608;
    *(uint8_t*)0x7fff001feff5 = t609;
    *(uint8_t*)0x7fff001feff4 = t610;
    *(uint8_t*)0x7fff001feff3 = t611;
    *(uint8_t*)0x7fff001feff2 = t612;
    *(uint8_t*)0x7fff001feff1 = t613;
    *(uint64_t*)0x7fff001feff0 = v9126;

    // 0x18001d783: push rdi
    *(uint8_t*)0x7fff001fefef = t614;
    *(uint8_t*)0x7fff001fefee = t615;
    *(uint8_t*)0x7fff001fefed = t616;
    *(uint8_t*)0x7fff001fefec = t617;
    *(uint8_t*)0x7fff001fefeb = t618;
    *(uint8_t*)0x7fff001fefea = t619;
    *(uint8_t*)0x7fff001fefe9 = t620;
    *(uint64_t*)0x7fff001fefe8 = v9084;

    // 0x18001d7b0: test r9, r9
    *(bytes<0>*)<sym> = v9229;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v9248;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9196;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v9305;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t628;
    *(uint8_t*)0x7fff001fee7e = t629;
    *(uint8_t*)0x7fff001fee7d = t630;
    *(uint8_t*)0x7fff001fee7c = t631;
    *(uint8_t*)0x7fff001fee7b = t632;
    *(uint8_t*)0x7fff001fee7a = t633;
    *(uint8_t*)0x7fff001fee79 = t634;
    *(uint64_t*)0x7fff001fee78 = v9222;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v9319;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t635;
    *(uint8_t*)0x7fff001fee26 = t636;
    *(uint8_t*)0x7fff001fee25 = t637;
    *(uint8_t*)0x7fff001fee24 = t638;
    *(uint8_t*)0x7fff001fee23 = t639;
    *(uint8_t*)0x7fff001fee22 = t640;
    *(uint8_t*)0x7fff001fee21 = t641;
    *(uint64_t*)0x7fff001fee20 = v9118;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v9430;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t642;
    *(uint8_t*)0x7fff001feebe = t643;
    *(uint8_t*)0x7fff001feebd = t644;
    *(uint8_t*)0x7fff001feebc = t645;
    *(uint8_t*)0x7fff001feebb = t646;
    *(uint8_t*)0x7fff001feeba = t647;
    *(uint8_t*)0x7fff001feeb9 = t648;
    *(uint64_t*)0x7fff001feeb8 = v9215;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t649;
    *(uint8_t*)0x7fff001feec6 = t650;
    *(uint8_t*)0x7fff001feec5 = t651;
    *(uint8_t*)0x7fff001feec4 = t652;
    *(uint8_t*)0x7fff001feec3 = t653;
    *(uint8_t*)0x7fff001feec2 = t654;
    *(uint8_t*)0x7fff001feec1 = t655;
    *(uint64_t*)0x7fff001feec0 = v9100;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v9102;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t656;
    *(uint8_t*)0x7fff001feee6 = t657;
    *(uint8_t*)0x7fff001feee5 = t658;
    *(uint8_t*)0x7fff001feee4 = t659;
    *(uint8_t*)0x7fff001feee3 = t660;
    *(uint8_t*)0x7fff001feee2 = t661;
    *(uint8_t*)0x7fff001feee1 = t662;
    *(uint64_t*)0x7fff001feee0 = v9106;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t663;
    *(uint8_t*)0x7fff001feefe = t664;
    *(uint8_t*)0x7fff001feefd = t665;
    *(uint8_t*)0x7fff001feefc = t666;
    *(uint8_t*)0x7fff001feefb = t667;
    *(uint8_t*)0x7fff001feefa = t668;
    *(uint8_t*)0x7fff001feef9 = t669;
    *(uint64_t*)0x7fff001feef8 = v9110;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9446;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v9594;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = v1295;
    *(uint8_t*)0x7fff001fef0e = v1293;
    *(uint8_t*)0x7fff001fef0d = v1291;
    *(uint8_t*)0x7fff001fef0c = v1289;
    *(uint8_t*)0x7fff001fef0b = v1287;
    *(uint8_t*)0x7fff001fef0a = v1285;
    *(uint8_t*)0x7fff001fef09 = v1283;
    *(uint64_t*)0x7fff001fef08 = v9229;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t670;
    *(uint8_t*)0x7fff001fef36 = t671;
    *(uint8_t*)0x7fff001fef35 = t672;
    *(uint8_t*)0x7fff001fef34 = t673;
    *(uint8_t*)0x7fff001fef33 = t674;
    *(uint8_t*)0x7fff001fef32 = t675;
    *(uint8_t*)0x7fff001fef31 = t676;
    *(uint64_t*)0x7fff001fef30 = v9443;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t677;
    *(uint8_t*)0x7fff001fef3e = t678;
    *(uint8_t*)0x7fff001fef3d = t679;
    *(uint8_t*)0x7fff001fef3c = t680;
    *(uint8_t*)0x7fff001fef3b = t681;
    *(uint8_t*)0x7fff001fef3a = t682;
    *(uint8_t*)0x7fff001fef39 = t683;
    *(uint64_t*)0x7fff001fef38 = v9120;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t684;
    *(uint8_t*)0x7fff001fef66 = t685;
    *(uint8_t*)0x7fff001fef65 = t686;
    *(uint8_t*)0x7fff001fef64 = t687;
    *(uint8_t*)0x7fff001fef63 = t688;
    *(uint8_t*)0x7fff001fef62 = t689;
    *(uint8_t*)0x7fff001fef61 = t690;
    *(uint64_t*)0x7fff001fef60 = v9251;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t691;
    *(uint8_t*)0x7fff001fef7e = t692;
    *(uint8_t*)0x7fff001fef7d = t693;
    *(uint8_t*)0x7fff001fef7c = t694;
    *(uint8_t*)0x7fff001fef7b = t695;
    *(uint8_t*)0x7fff001fef7a = t696;
    *(uint8_t*)0x7fff001fef79 = t697;
    *(uint64_t*)0x7fff001fef78 = v9130;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v9607;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t698;
    *(uint8_t*)0x7fff001fefbe = t699;
    *(uint8_t*)0x7fff001fefbd = t700;
    *(uint8_t*)0x7fff001fefbc = t701;
    *(uint8_t*)0x7fff001fefbb = t702;
    *(uint8_t*)0x7fff001fefba = t703;
    *(uint8_t*)0x7fff001fefb9 = t704;
    *(uint64_t*)0x7fff001fefb8 = v9140;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9144;

    // 0x1803d797e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9873;

    // 0x1812659b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9906;

    // 0x1812659c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9927;

    // 0x18117d92d: push rbp
    *(uint8_t*)0x7fff001fee37 = t698;
    *(uint8_t*)0x7fff001fee36 = t699;
    *(uint8_t*)0x7fff001fee35 = t700;
    *(uint8_t*)0x7fff001fee34 = t701;
    *(uint8_t*)0x7fff001fee33 = t702;
    *(uint8_t*)0x7fff001fee32 = t703;
    *(uint8_t*)0x7fff001fee31 = t704;
    *(uint64_t*)0x7fff001fee30 = v9140;

    // 0x18117d94f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x98ed2f89656a4b8f;

    // 0x18117d962: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x98ed2f89656a4b90;

    // 0x18117d976: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x7f;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xb6;
    *(uint64_t*)0x7fff001fec88 = v9988;

    // 0x18117d98d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x6d;
    *(uint8_t*)0x7fff001fedae = 0xd1;
    *(uint8_t*)0x7fff001fedad = 0x1d;
    *(uint8_t*)0x7fff001fedac = 0xd5;
    *(uint8_t*)0x7fff001fedab = 0x55;
    *(uint8_t*)0x7fff001fedaa = 0xfd;
    *(uint8_t*)0x7fff001feda9 = 0x54;
    *(uint64_t*)0x7fff001feda8 = v9990;

    // 0x18117d9d1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10121;

    // 0x18117d9da: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t705;
    *(uint8_t*)0x7fff001fed36 = t706;
    *(uint8_t*)0x7fff001fed35 = t707;
    *(uint8_t*)0x7fff001fed34 = t708;
    *(uint8_t*)0x7fff001fed33 = t709;
    *(uint8_t*)0x7fff001fed32 = t710;
    *(uint8_t*)0x7fff001fed31 = t711;
    *(uint64_t*)0x7fff001fed30 = v10140;

    // 0x18117d9e4: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10025;

    // 0x18117d9f3: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x28;
    *(uint8_t*)0x7fff001fec7e = 0x17;
    *(uint8_t*)0x7fff001fec7d = 0xc9;
    *(uint8_t*)0x7fff001fec7c = 0x36;
    *(uint8_t*)0x7fff001fec7b = 0xcb;
    *(uint8_t*)0x7fff001fec7a = 0x5d;
    *(uint8_t*)0x7fff001fec79 = 0x99;
    *(uint64_t*)0x7fff001fec78 = v10176;

    // 0x18117d9ff: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t712;
    *(uint8_t*)0x7fff001fedee = t713;
    *(uint8_t*)0x7fff001feded = t714;
    *(uint8_t*)0x7fff001fedec = t715;
    *(uint8_t*)0x7fff001fedeb = t716;
    *(uint8_t*)0x7fff001fedea = t717;
    *(uint8_t*)0x7fff001fede9 = t718;
    *(uint64_t*)0x7fff001fede8 = v10189;

    // 0x18117da0b: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t719;
    *(uint8_t*)0x7fff001fed0e = t720;
    *(uint8_t*)0x7fff001fed0d = t721;
    *(uint8_t*)0x7fff001fed0c = t722;
    *(uint8_t*)0x7fff001fed0b = t723;
    *(uint8_t*)0x7fff001fed0a = t724;
    *(uint8_t*)0x7fff001fed09 = t725;
    *(uint64_t*)0x7fff001fed08 = v10202;

    // 0x18117da1a: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t726;
    *(uint8_t*)0x7fff001fec1e = t727;
    *(uint8_t*)0x7fff001fec1d = t728;
    *(uint8_t*)0x7fff001fec1c = t729;
    *(uint8_t*)0x7fff001fec1b = t730;
    *(uint8_t*)0x7fff001fec1a = t731;
    *(uint8_t*)0x7fff001fec19 = t732;
    *(uint64_t*)0x7fff001fec18 = v10215;

    // 0x18117da29: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t733;
    *(uint8_t*)0x7fff001fec96 = t734;
    *(uint8_t*)0x7fff001fec95 = t735;
    *(uint8_t*)0x7fff001fec94 = t736;
    *(uint8_t*)0x7fff001fec93 = t737;
    *(uint8_t*)0x7fff001fec92 = t738;
    *(uint8_t*)0x7fff001fec91 = t739;
    *(uint64_t*)0x7fff001fec90 = v10228;

    // 0x18117da38: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10241;

    // 0x18117da44: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t740;
    *(uint8_t*)0x7fff001fec16 = t741;
    *(uint8_t*)0x7fff001fec15 = t742;
    *(uint8_t*)0x7fff001fec14 = t743;
    *(uint8_t*)0x7fff001fec13 = t744;
    *(uint8_t*)0x7fff001fec12 = t745;
    *(uint8_t*)0x7fff001fec11 = t746;
    *(uint64_t*)0x7fff001fec10 = v10254;

    // 0x18117da53: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t747;
    *(uint8_t*)0x7fff001fec86 = t748;
    *(uint8_t*)0x7fff001fec85 = t749;
    *(uint8_t*)0x7fff001fec84 = t750;
    *(uint8_t*)0x7fff001fec83 = t751;
    *(uint8_t*)0x7fff001fec82 = t752;
    *(uint8_t*)0x7fff001fec81 = t753;
    *(uint64_t*)0x7fff001fec80 = v10267;

    // 0x18117da62: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t754;
    *(uint8_t*)0x7fff001fed66 = t755;
    *(uint8_t*)0x7fff001fed65 = t756;
    *(uint8_t*)0x7fff001fed64 = t757;
    *(uint8_t*)0x7fff001fed63 = t758;
    *(uint8_t*)0x7fff001fed62 = t759;
    *(uint8_t*)0x7fff001fed61 = t760;
    *(uint64_t*)0x7fff001fed60 = v10280;

    // 0x18117da71: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x94;
    *(uint8_t*)0x7fff001fec9e = 0xd0;
    *(uint8_t*)0x7fff001fec9d = 0x49;
    *(uint8_t*)0x7fff001fec9c = 0xbb;
    *(uint8_t*)0x7fff001fec9b = 0x13;
    *(uint8_t*)0x7fff001fec9a = 0x31;
    *(uint8_t*)0x7fff001fec99 = 0x11;
    *(uint64_t*)0x7fff001fec98 = v10293;

    // 0x18117da80: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10306;

    // 0x18117da8f: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v10319;

    // 0x18117dabc: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v10332;

    // 0x18117daca: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10391;

    // 0x18117dad7: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dae0: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117daf2: mov qword ptr [rbp - 0x138], r12
    *(uint64_t*)0x7fff001fecf8 = v9869;

    // 0x18117db0d: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10509;

    // 0x18117db15: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117db2c: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117db36: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dbd2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dbd8: mov dword ptr [rbp - 0x148], eax
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x18117dbeb: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v10657;

    // 0x18117dc11: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v10773;

    // 0x18117dc24: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dc2e: mov dword ptr [rbp - 0x14c], edi
    *(uint32_t*)0x7fff001fece4 = 0x1;

    // 0x18117dc75: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dc7f: mov dword ptr [rbp - 0x144], eax
    *(uint32_t*)0x7fff001fecec = 0x1;

    // 0x18117dc92: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v11006;

    // 0x18117dc9c: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v11025;

    // 0x18117dd4c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dd52: mov dword ptr [rbp - 0x9c], eax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x18117dd69: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v11063;

    // 0x18117dd8f: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v11194;

    // 0x18117dd9f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117dda5: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x18117dde9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ddef: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint32_t*)0x7fff001fed9c = 0x1;

    // 0x18117de13: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v11465;

    // 0x18117de24: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11478;

    // 0x18117de92: mov dword ptr [rbp - 0x68], esi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18117deb0: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11577;

    // 0x18117debe: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11671;

    // 0x18117dec8: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v11583;

    // 0x18117dedb: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x18117dee3: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117deeb: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117defb: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v11715;

    // 0x18117df1b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v11822;

    // 0x18117df23: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v11842;

    // 0x18117df30: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117df37: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117df47: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117df81: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v11986;

    // 0x18117e0f6: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x80;

    // 0x18117e103: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e117: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e149: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v12606;

    // 0x18117e18a: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e1a1: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e1d8: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v12799;

    // 0x18117e26b: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v12968;

    // 0x18117e27f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12997;

    // 0x18117e2a1: mov qword ptr [rbp - 0x1f8], r9
    *(uint8_t*)0x7fff001fec3f = 0x1d;
    *(uint8_t*)0x7fff001fec3e = 0x48;
    *(uint8_t*)0x7fff001fec3d = 0xe2;
    *(uint8_t*)0x7fff001fec3c = 0x99;
    *(uint8_t*)0x7fff001fec3b = 0x8b;
    *(uint8_t*)0x7fff001fec3a = 0xd9;
    *(uint8_t*)0x7fff001fec39 = 0xd;
    *(uint64_t*)0x7fff001fec38 = v13038;

    // 0x18117e2b7: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x89;
    *(uint8_t*)0x7fff001fec36 = 0xa2;
    *(uint8_t*)0x7fff001fec35 = 0xca;
    *(uint8_t*)0x7fff001fec34 = 0xb2;
    *(uint8_t*)0x7fff001fec33 = 0xd3;
    *(uint8_t*)0x7fff001fec32 = 0x69;
    *(uint8_t*)0x7fff001fec31 = 0xb2;
    *(uint64_t*)0x7fff001fec30 = v13065;

    // 0x18117e2c2: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0xff;
    *(uint8_t*)0x7fff001fec2e = 0xff;
    *(uint8_t*)0x7fff001fec2d = 0xff;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0xff;
    *(uint8_t*)0x7fff001fec2a = 0xff;
    *(uint8_t*)0x7fff001fec29 = 0xff;
    *(uint64_t*)0x7fff001fec28 = v13084;

    // 0x18117e32e: cmp esi, 0x38
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e344: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e380: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v13177;

    // 0x18117e3a6: cmp r9d, 0x40
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e3bf: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e401: cmp r9d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e415: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e523: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v13592;

    // 0x18117e56c: test edi, edi
    *(bytes<0>*)<sym> = 0x2c964d3c;

    // 0x18117e57d: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x10;

    // 0x18117e58a: test r15d, r15d
    *(bytes<0>*)<sym> = 0x6cba6a9a;

    // 0x18117e59e: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e5d5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v14151;

    // 0x18117e6e5: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x89;
    *(uint8_t*)0x7fff001fec56 = 0xa2;
    *(uint8_t*)0x7fff001fec55 = 0xca;
    *(uint8_t*)0x7fff001fec54 = 0xb2;
    *(uint8_t*)0x7fff001fec53 = 0xd3;
    *(uint8_t*)0x7fff001fec52 = 0x69;
    *(uint8_t*)0x7fff001fec51 = 0xb2;
    *(uint64_t*)0x7fff001fec50 = v14456;

    // 0x18117e6fc: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v14500;

    // 0x18117e70f: mov dword ptr [rbp - 0x140], r15d
    *(uint32_t*)0x7fff001fecf0 = 0x5369b2c4;

    // 0x18117e723: cmp r15d, edi
    *(bytes<0>*)<sym> = 0xf;

    // 0x18117e730: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x89;
    *(uint8_t*)0x7fff001fecce = 0xa2;
    *(uint8_t*)0x7fff001feccd = 0xca;
    *(uint8_t*)0x7fff001feccc = 0xb2;
    *(uint8_t*)0x7fff001feccb = 0xd3;
    *(uint8_t*)0x7fff001fecca = 0x69;
    *(uint8_t*)0x7fff001fecc9 = 0xb2;
    *(uint64_t*)0x7fff001fecc8 = v13594;

    // 0x18117e73b: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v14581;

    // 0x18117e747: mov dword ptr [rbp - 0x13c], eax
    *(uint32_t*)0x7fff001fecf4 = 0x13459565;

    // 0x18117e754: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117e771: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14685;

    // 0x18117e7ab: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v14773;

    // 0x18117e8bd: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v15121;

    // 0x18117e8c8: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v15136;

    // 0x18117e8d2: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0x34;
    *(uint8_t*)0x7fff001fec46 = 0x65;
    *(uint8_t*)0x7fff001fec45 = 0x37;
    *(uint8_t*)0x7fff001fec44 = 0xbf;
    *(uint8_t*)0x7fff001fec43 = 0xe;
    *(uint8_t*)0x7fff001fec42 = 0xb6;
    *(uint8_t*)0x7fff001fec41 = 0x66;
    *(uint64_t*)0x7fff001fec40 = v15153;

    // 0x18117e929: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xeecb2a01216d26a2;

    // 0x18117e962: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v15318;

    // 0x18117e9f5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15491;

    // 0x18117ea28: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v15555;

    // 0x18117ea6e: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v15635;

    // 0x18117eaaf: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = 0xb8;
    *(uint8_t*)0x7fff001fec4e = 0xdc;
    *(uint8_t*)0x7fff001fec4d = 0xc3;
    *(uint8_t*)0x7fff001fec4c = 0x7c;
    *(uint8_t*)0x7fff001fec4b = 0xf6;
    *(uint8_t*)0x7fff001fec4a = 0x5c;
    *(uint8_t*)0x7fff001fec49 = 0x44;
    *(uint64_t*)0x7fff001fec48 = v15720;

    // 0x18117eabb: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v15746;

    // 0x18117eb04: cmp dword ptr [rbp - 0x68], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117eb0d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117eb41: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117eb56: cmp dword ptr [rbp - 0xc0], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117eb61: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ebf3: mov qword ptr [rbp - 0x1d8], r9
    *(uint8_t*)0x7fff001fec5f = 0x8b;
    *(uint8_t*)0x7fff001fec5e = 0x5a;
    *(uint8_t*)0x7fff001fec5d = 0x43;
    *(uint8_t*)0x7fff001fec5c = 0xea;
    *(uint8_t*)0x7fff001fec5b = 0xb6;
    *(uint8_t*)0x7fff001fec5a = 0x59;
    *(uint8_t*)0x7fff001fec59 = 0x22;
    *(uint64_t*)0x7fff001fec58 = v16154;

    // 0x18117ec46: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ec5e: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v16036;

    // 0x18117ec96: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ecd9: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117ecf0: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v16446;

    // 0x18117ed09: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16486;

    // 0x18117ed1f: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v16519;

    // 0x18117ed38: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v16470;

    // 0x18117ed44: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v16570;

    // 0x18117ee01: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v16836;

    // 0x18117ee0b: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v16860;

    // 0x18117ee4b: cmp qword ptr [rbp - 0xe8], 0
    *(bytes<0>*)<sym> = v15635;

    // 0x18117ee85: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v16985;

    // 0x18117eed4: mov dword ptr [rbp - 0x100], r9d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x18117ef09: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t761;
    *(uint8_t*)0x7fff001fed3e = t762;
    *(uint8_t*)0x7fff001fed3d = t763;
    *(uint8_t*)0x7fff001fed3c = t764;
    *(uint8_t*)0x7fff001fed3b = t765;
    *(uint8_t*)0x7fff001fed3a = t766;
    *(uint8_t*)0x7fff001fed39 = t767;
    *(uint64_t*)0x7fff001fed38 = v17164;

    // 0x18117ef4f: cmp r9d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x30;

    // 0x18117ef68: cmp eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117efea: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x39;
    *(uint8_t*)0x7fff001fedce = 0xef;
    *(uint8_t*)0x7fff001fedcd = 0xe1;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x99;
    *(uint8_t*)0x7fff001fedca = 0xb9;
    *(uint8_t*)0x7fff001fedc9 = 0x5e;
    *(uint64_t*)0x7fff001fedc8 = v17425;

    // 0x18117f07d: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t768;
    *(uint8_t*)0x7fff001fedd6 = t769;
    *(uint8_t*)0x7fff001fedd5 = t770;
    *(uint8_t*)0x7fff001fedd4 = t771;
    *(uint8_t*)0x7fff001fedd3 = t772;
    *(uint8_t*)0x7fff001fedd2 = t773;
    *(uint8_t*)0x7fff001fedd1 = t774;
    *(uint64_t*)0x7fff001fedd0 = v17610;

    // 0x18117f092: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v17641;

    // 0x18117f0f8: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x59;
    *(uint8_t*)0x7fff001fed4e = 0x35;
    *(uint8_t*)0x7fff001fed4d = 0x7b;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0xf3;
    *(uint8_t*)0x7fff001fed4a = 0x32;
    *(uint8_t*)0x7fff001fed49 = 0xef;
    *(uint64_t*)0x7fff001fed48 = v17778;

    // 0x18117f11f: and eax, ecx
    *(bytes<0>*)<sym> = t775;

    // 0x18117f121: add eax, eax
    *(bytes<0>*)<sym> = t776;

    // 0x18117f123: lea esi, [r12 + r10]
    *(bytes<0>*)<sym> = t777;

    // 0x18117f12a: sub esi, eax
    *(bytes<0>*)<sym> = t778;

    // 0x18117f13a: and edi, eax
    *(bytes<0>*)<sym> = t779;

    // 0x18117f144: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v17878;

    // 0x18117f15a: mov eax, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x18117f161: and eax, ebx
    *(bytes<0>*)<sym> = t781;

    // 0x18117f163: and r11d, ebx
    *(bytes<0>*)<sym> = t782;

    // 0x18117f166: and esi, ebx
    *(bytes<0>*)<sym> = t783;

    // 0x18117f173: lea r14d, [r9 + r10]
    *(bytes<0>*)<sym> = t784;

    // 0x18117f177: and r10d, ebx
    *(bytes<0>*)<sym> = t785;

    // 0x18117f17c: cmp eax, r11d
    *(bytes<0>*)<sym> = t786;

    // 0x18117f185: cmp esi, r11d
    *(bytes<0>*)<sym> = t787;

    // 0x18117f18c: add r14d, ebx
    *(bytes<0>*)<sym> = t788;

    // 0x18117f192: sub r14d, edi
    *(bytes<0>*)<sym> = t789;

    // 0x18117f195: sub r14d, r8d
    *(bytes<0>*)<sym> = t790;

    // 0x18117f1a9: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v17807;

    // 0x18117f1b7: and r14d, eax
    *(bytes<0>*)<sym> = t791;

    // 0x18117f1bf: and r11d, eax
    *(bytes<0>*)<sym> = t792;

    // 0x18117f1c2: and r15d, eax
    *(bytes<0>*)<sym> = t793;

    // 0x18117f1d0: cmp r10d, r11d
    *(bytes<0>*)<sym> = t794;

    // 0x18117f1d7: add r9d, ebx
    *(bytes<0>*)<sym> = t795;

    // 0x18117f1da: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t796;

    // 0x18117f1eb: cmp r15d, r11d
    *(bytes<0>*)<sym> = t797;

    // 0x18117f1f2: add edi, r8d
    *(bytes<0>*)<sym> = t798;

    // 0x18117f1f5: neg edi
    *(bytes<0>*)<sym> = t799;

    // 0x18117f1f7: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t800;

    // 0x18117f213: movzx eax, r12b
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x18117f22b: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t803;
    *(uint8_t*)0x7fff001fed7e = t804;
    *(uint8_t*)0x7fff001fed7d = t805;
    *(uint8_t*)0x7fff001fed7c = t806;
    *(uint8_t*)0x7fff001fed7b = t807;
    *(uint8_t*)0x7fff001fed7a = t808;
    *(uint8_t*)0x7fff001fed79 = t809;
    *(uint64_t*)0x7fff001fed78 = v18274;

    // 0x18117f24c: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t810;
    *(uint8_t*)0x7fff001fedd6 = t811;
    *(uint8_t*)0x7fff001fedd5 = t812;
    *(uint8_t*)0x7fff001fedd4 = t813;
    *(uint8_t*)0x7fff001fedd3 = t814;
    *(uint8_t*)0x7fff001fedd2 = t815;
    *(uint8_t*)0x7fff001fedd1 = t816;
    *(uint64_t*)0x7fff001fedd0 = v18328;

    // 0x18117f2c4: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = t817;
    *(uint8_t*)0x7fff001fec6e = t818;
    *(uint8_t*)0x7fff001fec6d = t819;
    *(uint8_t*)0x7fff001fec6c = t820;
    *(uint8_t*)0x7fff001fec6b = t821;
    *(uint8_t*)0x7fff001fec6a = t822;
    *(uint8_t*)0x7fff001fec69 = t823;
    *(uint64_t*)0x7fff001fec68 = v18420;

    // 0x18117f2ea: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t824;
    *(uint8_t*)0x7fff001fedf6 = t825;
    *(uint8_t*)0x7fff001fedf5 = t826;
    *(uint8_t*)0x7fff001fedf4 = t827;
    *(uint8_t*)0x7fff001fedf3 = t828;
    *(uint8_t*)0x7fff001fedf2 = t829;
    *(uint8_t*)0x7fff001fedf1 = t830;
    *(uint64_t*)0x7fff001fedf0 = v18463;

    // 0x18117f303: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18511;

    // 0x18117f32e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18576;

    // 0x18117f338: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t831;
    *(uint8_t*)0x7fff001fed0e = t832;
    *(uint8_t*)0x7fff001fed0d = t833;
    *(uint8_t*)0x7fff001fed0c = t834;
    *(uint8_t*)0x7fff001fed0b = t835;
    *(uint8_t*)0x7fff001fed0a = t836;
    *(uint8_t*)0x7fff001fed09 = t837;
    *(uint64_t*)0x7fff001fed08 = v18591;

    // 0x18117f347: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v18618;

    // 0x18117f351: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t838;
    *(uint8_t*)0x7fff001fedc6 = t839;
    *(uint8_t*)0x7fff001fedc5 = t840;
    *(uint8_t*)0x7fff001fedc4 = t841;
    *(uint8_t*)0x7fff001fedc3 = t842;
    *(uint8_t*)0x7fff001fedc2 = t843;
    *(uint8_t*)0x7fff001fedc1 = t844;
    *(uint64_t*)0x7fff001fedc0 = v18633;

    // 0x18117f36e: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x53;
    *(uint8_t*)0x7fff001fec72 = 0x69;
    *(uint8_t*)0x7fff001fec71 = 0xb2;
    *(uint64_t*)0x7fff001fec70 = v18667;

    // 0x18117f382: cmp ecx, dword ptr [rbp - 0x140]
    *(bytes<0>*)<sym> = 0xf;

    // 0x18117f39b: cmp esi, dword ptr [rbp - 0x13c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117f3d2: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xfffffffc;

    // 0x18117f3eb: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x17;

    // 0x18117f3fe: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v18856;

    // 0x18117f407: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117f40d: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18117f41b: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18743;

    // 0x18117f422: test eax, eax
    *(bytes<0>*)<sym> = 0x6cba6a9a;

    // 0x18117f4c6: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v18997;

    // 0x18117f593: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19366;

    // 0x18117f5ba: cmp edx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18117f5e6: cmp esi, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18117f5f0: movups xmmword ptr [rcx + rbx], xmm0
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0xff;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xff;
    *(uint8_t*)0x7fff001fecd8 = 0xff;
    *(uint8_t*)0x7fff001fecd7 = 0x89;
    *(uint8_t*)0x7fff001fecd6 = 0xa2;
    *(uint8_t*)0x7fff001fecd5 = 0xca;
    *(uint8_t*)0x7fff001fecd4 = 0xb2;
    *(uint8_t*)0x7fff001fecd3 = 0xd3;
    *(uint8_t*)0x7fff001fecd2 = 0x69;
    *(uint8_t*)0x7fff001fecd1 = 0xb2;
    *(uint128_t*)0x7fff001fecd0 = 0xffffffffffffffff89a2cab2d369b2c4;

    // 0x18117f632: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v19649;

    // 0x18117f6ab: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x7fcdbb09;

    // 0x18117f6d0: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18117f6e1: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v19872;

    // 0x18117f6ec: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t845;
    *(uint8_t*)0x7fff001fee4e = t846;
    *(uint8_t*)0x7fff001fee4d = t847;
    *(uint8_t*)0x7fff001fee4c = t848;
    *(uint8_t*)0x7fff001fee4b = t849;
    *(uint8_t*)0x7fff001fee4a = t850;
    *(uint8_t*)0x7fff001fee49 = t851;
    *(uint64_t*)0x7fff001fee48 = v19885;

    // 0x18117f6f5: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t852;
    *(uint8_t*)0x7fff001feebe = t853;
    *(uint8_t*)0x7fff001feebd = t854;
    *(uint8_t*)0x7fff001feebc = t855;
    *(uint8_t*)0x7fff001feebb = t856;
    *(uint8_t*)0x7fff001feeba = t857;
    *(uint8_t*)0x7fff001feeb9 = t858;
    *(uint64_t*)0x7fff001feeb8 = v19898;

    // 0x18117f6fd: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x18117f776: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t859;
    *(uint8_t*)0x7fff001feec6 = t860;
    *(uint8_t*)0x7fff001feec5 = t861;
    *(uint8_t*)0x7fff001feec4 = t862;
    *(uint8_t*)0x7fff001feec3 = t863;
    *(uint8_t*)0x7fff001feec2 = t864;
    *(uint8_t*)0x7fff001feec1 = t865;
    *(uint64_t*)0x7fff001feec0 = v20076;

    // 0x18117f7bc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20146;

    // 0x18117f7ea: mov qword ptr [r12 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t866;
    *(uint8_t*)0x7fff001feee6 = t867;
    *(uint8_t*)0x7fff001feee5 = t868;
    *(uint8_t*)0x7fff001feee4 = t869;
    *(uint8_t*)0x7fff001feee3 = t870;
    *(uint8_t*)0x7fff001feee2 = t871;
    *(uint8_t*)0x7fff001feee1 = t872;
    *(uint64_t*)0x7fff001feee0 = v20242;

    // 0x18117f8b0: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t873;
    *(uint8_t*)0x7fff001feefe = t874;
    *(uint8_t*)0x7fff001feefd = t875;
    *(uint8_t*)0x7fff001feefc = t876;
    *(uint8_t*)0x7fff001feefb = t877;
    *(uint8_t*)0x7fff001feefa = t878;
    *(uint8_t*)0x7fff001feef9 = t879;
    *(uint64_t*)0x7fff001feef8 = v20512;

    // 0x18117f8f9: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t880;
    *(uint8_t*)0x7fff001fef36 = t881;
    *(uint8_t*)0x7fff001fef35 = t882;
    *(uint8_t*)0x7fff001fef34 = t883;
    *(uint8_t*)0x7fff001fef33 = t884;
    *(uint8_t*)0x7fff001fef32 = t885;
    *(uint8_t*)0x7fff001fef31 = t886;
    *(uint64_t*)0x7fff001fef30 = v20611;

    // 0x18117fa3c: mov qword ptr [rsi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t887;
    *(uint8_t*)0x7fff001fef3e = t888;
    *(uint8_t*)0x7fff001fef3d = t889;
    *(uint8_t*)0x7fff001fef3c = t890;
    *(uint8_t*)0x7fff001fef3b = t891;
    *(uint8_t*)0x7fff001fef3a = t892;
    *(uint8_t*)0x7fff001fef39 = t893;
    *(uint64_t*)0x7fff001fef38 = v21004;

    // 0x18117fa5e: mov qword ptr [rsi + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t894;
    *(uint8_t*)0x7fff001fef66 = t895;
    *(uint8_t*)0x7fff001fef65 = t896;
    *(uint8_t*)0x7fff001fef64 = t897;
    *(uint8_t*)0x7fff001fef63 = t898;
    *(uint8_t*)0x7fff001fef62 = t899;
    *(uint8_t*)0x7fff001fef61 = t900;
    *(uint64_t*)0x7fff001fef60 = v21043;

    // 0x18117fb3d: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v21335;

    // 0x18117fbfe: mov qword ptr [r12 + 0x188], rdi
    *(uint64_t*)0x7fff001fefc8 = v21551;

    // 0x18117fc06: mov qword ptr [r12 + 0x180], rcx
    *(uint64_t*)0x7fff001fefc0 = v21543;

    // 0x18117fc85: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v21689;

    // 0x18117fc94: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x7b;
    *(uint8_t*)0x7fff001fefe6 = 0x45;
    *(uint8_t*)0x7fff001fefe5 = 0x39;
    *(uint8_t*)0x7fff001fefe4 = 0x6e;
    *(uint8_t*)0x7fff001fefe3 = 0x57;
    *(uint8_t*)0x7fff001fefe2 = 0x1e;
    *(uint8_t*)0x7fff001fefe1 = 0x23;
    *(uint64_t*)0x7fff001fefe0 = v21708;

    // 0x1803d2b95: call 0x1800014b6
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x2b;
    *(uint64_t*)0x7fff001feff8 = 0x1803d2b9a;

    // 0x1800014b6: push rsi
    *(uint8_t*)0x7fff001feff7 = t901;
    *(uint8_t*)0x7fff001feff6 = t902;
    *(uint8_t*)0x7fff001feff5 = t903;
    *(uint8_t*)0x7fff001feff4 = t904;
    *(uint8_t*)0x7fff001feff3 = t905;
    *(uint8_t*)0x7fff001feff2 = t906;
    *(uint8_t*)0x7fff001feff1 = t907;
    *(uint64_t*)0x7fff001feff0 = v22043;

    // 0x1800014b7: push rdi
    *(uint8_t*)0x7fff001fefef = t908;
    *(uint8_t*)0x7fff001fefee = t909;
    *(uint8_t*)0x7fff001fefed = t910;
    *(uint8_t*)0x7fff001fefec = t911;
    *(uint8_t*)0x7fff001fefeb = t912;
    *(uint8_t*)0x7fff001fefea = t913;
    *(uint8_t*)0x7fff001fefe9 = t914;
    *(uint64_t*)0x7fff001fefe8 = v22001;

    // 0x18000150d: cmp rcx, rdi
    *(bytes<0>*)<sym> = t915;

    // 0x1800015c6: mov qword ptr [rsi + 0x10], 0
    *(uint8_t*)0x600000000477 = 0x0;
    *(uint8_t*)0x600000000476 = 0x0;
    *(uint8_t*)0x600000000475 = 0x0;
    *(uint8_t*)0x600000000474 = 0x0;
    *(uint8_t*)0x600000000473 = 0x0;
    *(uint8_t*)0x600000000472 = 0x0;
    *(uint8_t*)0x600000000471 = 0x0;
    *(uint64_t*)0x600000000470 = 0x0;

    // 0x1800015ce: mov qword ptr [rsi + 0x18], rdi
    *(uint8_t*)0x60000000047f = t916;
    *(uint8_t*)0x60000000047e = t917;
    *(uint8_t*)0x60000000047d = t918;
    *(uint8_t*)0x60000000047c = t919;
    *(uint8_t*)0x60000000047b = t920;
    *(uint8_t*)0x60000000047a = t921;
    *(uint8_t*)0x600000000479 = t922;
    *(uint64_t*)0x600000000478 = v22176;

    // 0x1800015d2: mov byte ptr [rsi], 0
    *(uint8_t*)0x600000000460 = 0x0;

    // 0x1803d2ba2: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = 0x1803d2ba7;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t923;
    *(uint8_t*)0x7fff001fee4e = t924;
    *(uint8_t*)0x7fff001fee4d = t925;
    *(uint8_t*)0x7fff001fee4c = t926;
    *(uint8_t*)0x7fff001fee4b = t927;
    *(uint8_t*)0x7fff001fee4a = t928;
    *(uint8_t*)0x7fff001fee49 = t929;
    *(uint64_t*)0x7fff001fee48 = v22226;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t930;
    *(uint8_t*)0x7fff001fee36 = t931;
    *(uint8_t*)0x7fff001fee35 = t932;
    *(uint8_t*)0x7fff001fee34 = t933;
    *(uint8_t*)0x7fff001fee33 = t934;
    *(uint8_t*)0x7fff001fee32 = t935;
    *(uint8_t*)0x7fff001fee31 = t936;
    *(uint64_t*)0x7fff001fee30 = v22113;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v22283;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t937;
    *(uint8_t*)0x7fff001fee7e = t938;
    *(uint8_t*)0x7fff001fee7d = t939;
    *(uint8_t*)0x7fff001fee7c = t940;
    *(uint8_t*)0x7fff001fee7b = t941;
    *(uint8_t*)0x7fff001fee7a = t942;
    *(uint8_t*)0x7fff001fee79 = t943;
    *(uint64_t*)0x7fff001fee78 = v22119;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2f = t944;
    *(uint8_t*)0x7fff001fee2e = t945;
    *(uint8_t*)0x7fff001fee2d = t946;
    *(uint8_t*)0x7fff001fee2c = t947;
    *(uint8_t*)0x7fff001fee2b = t948;
    *(uint8_t*)0x7fff001fee2a = t949;
    *(uint8_t*)0x7fff001fee29 = t950;
    *(uint64_t*)0x7fff001fee28 = v22297;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t951;
    *(uint8_t*)0x7fff001fee26 = t952;
    *(uint8_t*)0x7fff001fee25 = t953;
    *(uint8_t*)0x7fff001fee24 = t954;
    *(uint8_t*)0x7fff001fee23 = t955;
    *(uint8_t*)0x7fff001fee22 = t956;
    *(uint8_t*)0x7fff001fee21 = t957;
    *(uint64_t*)0x7fff001fee20 = v22035;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v22408;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = v1279;
    *(uint8_t*)0x7fff001feebe = v1277;
    *(uint8_t*)0x7fff001feebd = v1275;
    *(uint8_t*)0x7fff001feebc = v1273;
    *(uint8_t*)0x7fff001feebb = v1271;
    *(uint8_t*)0x7fff001feeba = v1269;
    *(uint8_t*)0x7fff001feeb9 = v1267;
    *(uint64_t*)0x7fff001feeb8 = v22166;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t958;
    *(uint8_t*)0x7fff001feec6 = t959;
    *(uint8_t*)0x7fff001feec5 = t960;
    *(uint8_t*)0x7fff001feec4 = t961;
    *(uint8_t*)0x7fff001feec3 = t962;
    *(uint8_t*)0x7fff001feec2 = t963;
    *(uint8_t*)0x7fff001feec1 = t964;
    *(uint64_t*)0x7fff001feec0 = v22170;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v22019;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t965;
    *(uint8_t*)0x7fff001feee6 = t966;
    *(uint8_t*)0x7fff001feee5 = t967;
    *(uint8_t*)0x7fff001feee4 = t968;
    *(uint8_t*)0x7fff001feee3 = t969;
    *(uint8_t*)0x7fff001feee2 = t970;
    *(uint8_t*)0x7fff001feee1 = t971;
    *(uint64_t*)0x7fff001feee0 = v22023;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t972;
    *(uint8_t*)0x7fff001feefe = t973;
    *(uint8_t*)0x7fff001feefd = t974;
    *(uint8_t*)0x7fff001feefc = t975;
    *(uint8_t*)0x7fff001feefb = t976;
    *(uint8_t*)0x7fff001feefa = t977;
    *(uint8_t*)0x7fff001feef9 = t978;
    *(uint64_t*)0x7fff001feef8 = v22027;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t979;
    *(uint8_t*)0x7fff001fee36 = t980;
    *(uint8_t*)0x7fff001fee35 = t981;
    *(uint8_t*)0x7fff001fee34 = t982;
    *(uint8_t*)0x7fff001fee33 = t983;
    *(uint8_t*)0x7fff001fee32 = t984;
    *(uint8_t*)0x7fff001fee31 = t985;
    *(uint64_t*)0x7fff001fee30 = v22424;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v22572;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = v1295;
    *(uint8_t*)0x7fff001fef0e = v1293;
    *(uint8_t*)0x7fff001fef0d = v1291;
    *(uint8_t*)0x7fff001fef0c = v1289;
    *(uint8_t*)0x7fff001fef0b = v1287;
    *(uint8_t*)0x7fff001fef0a = v1285;
    *(uint8_t*)0x7fff001fef09 = v1283;
    *(uint64_t*)0x7fff001fef08 = v22029;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t986;
    *(uint8_t*)0x7fff001fef36 = t987;
    *(uint8_t*)0x7fff001fef35 = t988;
    *(uint8_t*)0x7fff001fef34 = t989;
    *(uint8_t*)0x7fff001fef33 = t990;
    *(uint8_t*)0x7fff001fef32 = t991;
    *(uint8_t*)0x7fff001fef31 = t992;
    *(uint64_t*)0x7fff001fef30 = v22421;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t993;
    *(uint8_t*)0x7fff001fef3e = t994;
    *(uint8_t*)0x7fff001fef3d = t995;
    *(uint8_t*)0x7fff001fef3c = t996;
    *(uint8_t*)0x7fff001fef3b = t997;
    *(uint8_t*)0x7fff001fef3a = t998;
    *(uint8_t*)0x7fff001fef39 = t999;
    *(uint64_t*)0x7fff001fef38 = v22037;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t1000;
    *(uint8_t*)0x7fff001fef66 = t1001;
    *(uint8_t*)0x7fff001fef65 = t1002;
    *(uint8_t*)0x7fff001fef64 = t1003;
    *(uint8_t*)0x7fff001fef63 = t1004;
    *(uint8_t*)0x7fff001fef62 = t1005;
    *(uint8_t*)0x7fff001fef61 = t1006;
    *(uint64_t*)0x7fff001fef60 = v22229;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t1007;
    *(uint8_t*)0x7fff001fef7e = t1008;
    *(uint8_t*)0x7fff001fef7d = t1009;
    *(uint8_t*)0x7fff001fef7c = t1010;
    *(uint8_t*)0x7fff001fef7b = t1011;
    *(uint8_t*)0x7fff001fef7a = t1012;
    *(uint8_t*)0x7fff001fef79 = t1013;
    *(uint64_t*)0x7fff001fef78 = v22047;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t1014;
    *(uint8_t*)0x7fff001fefb6 = t1015;
    *(uint8_t*)0x7fff001fefb5 = t1016;
    *(uint8_t*)0x7fff001fefb4 = t1017;
    *(uint8_t*)0x7fff001fefb3 = t1018;
    *(uint8_t*)0x7fff001fefb2 = t1019;
    *(uint8_t*)0x7fff001fefb1 = t1020;
    *(uint64_t*)0x7fff001fefb0 = v22585;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1021;
    *(uint8_t*)0x7fff001fefbe = t1022;
    *(uint8_t*)0x7fff001fefbd = t1023;
    *(uint8_t*)0x7fff001fefbc = t1024;
    *(uint8_t*)0x7fff001fefbb = t1025;
    *(uint8_t*)0x7fff001fefba = t1026;
    *(uint8_t*)0x7fff001fefb9 = t1027;
    *(uint64_t*)0x7fff001fefb8 = v22057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t1028;
    *(uint8_t*)0x7fff001fefd6 = t1029;
    *(uint8_t*)0x7fff001fefd5 = t1030;
    *(uint8_t*)0x7fff001fefd4 = t1031;
    *(uint8_t*)0x7fff001fefd3 = t1032;
    *(uint8_t*)0x7fff001fefd2 = t1033;
    *(uint8_t*)0x7fff001fefd1 = t1034;
    *(uint64_t*)0x7fff001fefd0 = v22159;

    // 0x1803d2bb1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v22851;

    // 0x18021b870: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xec;
    *(uint8_t*)0x7fff001fee46 = 0x7d;
    *(uint8_t*)0x7fff001fee45 = 0xe8;
    *(uint8_t*)0x7fff001fee44 = 0xa9;
    *(uint8_t*)0x7fff001fee43 = 0x10;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0xe8;
    *(uint64_t*)0x7fff001fee40 = v22884;

    // 0x18021b881: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x94;
    *(uint8_t*)0x7fff001fefde = 0xe0;
    *(uint8_t*)0x7fff001fefdd = 0xd8;
    *(uint8_t*)0x7fff001fefdc = 0x59;
    *(uint8_t*)0x7fff001fefdb = 0x9a;
    *(uint8_t*)0x7fff001fefda = 0xac;
    *(uint8_t*)0x7fff001fefd9 = 0xa0;
    *(uint64_t*)0x7fff001fefd8 = v22905;

    // 0x1807beadb: push rbp
    *(uint8_t*)0x7fff001fee37 = t1021;
    *(uint8_t*)0x7fff001fee36 = t1022;
    *(uint8_t*)0x7fff001fee35 = t1023;
    *(uint8_t*)0x7fff001fee34 = t1024;
    *(uint8_t*)0x7fff001fee33 = t1025;
    *(uint8_t*)0x7fff001fee32 = t1026;
    *(uint8_t*)0x7fff001fee31 = t1027;
    *(uint64_t*)0x7fff001fee30 = v22057;

    // 0x1807beaea: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xec;
    *(uint8_t*)0x7fff001fed6e = 0x7d;
    *(uint8_t*)0x7fff001fed6d = 0xe8;
    *(uint8_t*)0x7fff001fed6c = 0xa9;
    *(uint8_t*)0x7fff001fed6b = 0x10;
    *(uint8_t*)0x7fff001fed6a = 0xd9;
    *(uint8_t*)0x7fff001fed69 = 0xe8;
    *(uint64_t*)0x7fff001fed68 = v22966;

    // 0x1807beaf6: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t1035;
    *(uint8_t*)0x7fff001fed86 = t1036;
    *(uint8_t*)0x7fff001fed85 = t1037;
    *(uint8_t*)0x7fff001fed84 = t1038;
    *(uint8_t*)0x7fff001fed83 = t1039;
    *(uint8_t*)0x7fff001fed82 = t1040;
    *(uint8_t*)0x7fff001fed81 = t1041;
    *(uint64_t*)0x7fff001fed80 = v22979;

    // 0x1807beb02: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t1042;
    *(uint8_t*)0x7fff001fed06 = t1043;
    *(uint8_t*)0x7fff001fed05 = t1044;
    *(uint8_t*)0x7fff001fed04 = t1045;
    *(uint8_t*)0x7fff001fed03 = t1046;
    *(uint8_t*)0x7fff001fed02 = t1047;
    *(uint8_t*)0x7fff001fed01 = t1048;
    *(uint64_t*)0x7fff001fed00 = v22992;

    // 0x1807beb19: lea eax, [rcx + 0x30]
    *(bytes<0>*)<sym> = t1049;

    // 0x1807beb21: and eax, edx
    *(bytes<0>*)<sym> = t1050;

    // 0x1807beb2c: cmp eax, 0x30
    *(bytes<0>*)<sym> = t1051;

    // 0x1807beb33: add edx, esi
    *(bytes<0>*)<sym> = t1052;

    // 0x1807beb43: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t1053;

    // 0x1807beb52: movzx ecx, sil
    *(bytes<0>*)<sym> = t1054;
    *(bytes<0>*)<sym> = t1055;

    // 0x1807beb76: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x327ea083003e3a33;

    // 0x1807beb7c: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v23148;

    // 0x1807beb8f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x327ea083003e3a34;

    // 0x1807beb95: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23178;

    // 0x1807bebd2: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v23230;

    // 0x1807bebde: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = v1279;
    *(uint8_t*)0x7fff001fed1e = v1277;
    *(uint8_t*)0x7fff001fed1d = v1275;
    *(uint8_t*)0x7fff001fed1c = v1273;
    *(uint8_t*)0x7fff001fed1b = v1271;
    *(uint8_t*)0x7fff001fed1a = v1269;
    *(uint8_t*)0x7fff001fed19 = v1267;
    *(uint64_t*)0x7fff001fed18 = v23243;

    // 0x1807bebed: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t1056;
    *(uint8_t*)0x7fff001fecfe = t1057;
    *(uint8_t*)0x7fff001fecfd = t1058;
    *(uint8_t*)0x7fff001fecfc = t1059;
    *(uint8_t*)0x7fff001fecfb = t1060;
    *(uint8_t*)0x7fff001fecfa = t1061;
    *(uint8_t*)0x7fff001fecf9 = t1062;
    *(uint64_t*)0x7fff001fecf8 = v23256;

    // 0x1807bebfc: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v23269;

    // 0x1807bec08: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = v1295;
    *(uint8_t*)0x7fff001fece6 = v1293;
    *(uint8_t*)0x7fff001fece5 = v1291;
    *(uint8_t*)0x7fff001fece4 = v1289;
    *(uint8_t*)0x7fff001fece3 = v1287;
    *(uint8_t*)0x7fff001fece2 = v1285;
    *(uint8_t*)0x7fff001fece1 = v1283;
    *(uint64_t*)0x7fff001fece0 = v23282;

    // 0x1807bec17: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t1063;
    *(uint8_t*)0x7fff001fedee = t1064;
    *(uint8_t*)0x7fff001feded = t1065;
    *(uint8_t*)0x7fff001fedec = t1066;
    *(uint8_t*)0x7fff001fedeb = t1067;
    *(uint8_t*)0x7fff001fedea = t1068;
    *(uint8_t*)0x7fff001fede9 = t1069;
    *(uint64_t*)0x7fff001fede8 = v23295;

    // 0x1807bec23: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t1070;
    *(uint8_t*)0x7fff001fedb6 = t1071;
    *(uint8_t*)0x7fff001fedb5 = t1072;
    *(uint8_t*)0x7fff001fedb4 = t1073;
    *(uint8_t*)0x7fff001fedb3 = t1074;
    *(uint8_t*)0x7fff001fedb2 = t1075;
    *(uint8_t*)0x7fff001fedb1 = t1076;
    *(uint64_t*)0x7fff001fedb0 = v23308;

    // 0x1807bec2f: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t1077;
    *(uint8_t*)0x7fff001fed7e = t1078;
    *(uint8_t*)0x7fff001fed7d = t1079;
    *(uint8_t*)0x7fff001fed7c = t1080;
    *(uint8_t*)0x7fff001fed7b = t1081;
    *(uint8_t*)0x7fff001fed7a = t1082;
    *(uint8_t*)0x7fff001fed79 = t1083;
    *(uint64_t*)0x7fff001fed78 = v23321;

    // 0x1807bec3e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t1084;
    *(uint8_t*)0x7fff001fed8e = t1085;
    *(uint8_t*)0x7fff001fed8d = t1086;
    *(uint8_t*)0x7fff001fed8c = t1087;
    *(uint8_t*)0x7fff001fed8b = t1088;
    *(uint8_t*)0x7fff001fed8a = t1089;
    *(uint8_t*)0x7fff001fed89 = t1090;
    *(uint64_t*)0x7fff001fed88 = v23334;

    // 0x1807beccd: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23408;

    // 0x1807becf3: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x59;
    *(uint8_t*)0x7fff001fee26 = 0x40;
    *(uint8_t*)0x7fff001fee25 = 0xcf;
    *(uint8_t*)0x7fff001fee24 = 0x15;
    *(uint8_t*)0x7fff001fee23 = 0x28;
    *(uint8_t*)0x7fff001fee22 = 0xb7;
    *(uint8_t*)0x7fff001fee21 = 0xbc;
    *(uint64_t*)0x7fff001fee20 = v23464;

    // 0x1807bed75: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bed85: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v23697;

    // 0x1807bee30: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v23901;

    // 0x1807bee47: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t1091;
    *(uint8_t*)0x7fff001fed76 = t1092;
    *(uint8_t*)0x7fff001fed75 = t1093;
    *(uint8_t*)0x7fff001fed74 = t1094;
    *(uint8_t*)0x7fff001fed73 = t1095;
    *(uint8_t*)0x7fff001fed72 = t1096;
    *(uint8_t*)0x7fff001fed71 = t1097;
    *(uint64_t*)0x7fff001fed70 = v23821;

    // 0x1807bee70: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t1098;
    *(uint8_t*)0x7fff001fedde = t1099;
    *(uint8_t*)0x7fff001feddd = t1100;
    *(uint8_t*)0x7fff001feddc = t1101;
    *(uint8_t*)0x7fff001feddb = t1102;
    *(uint8_t*)0x7fff001fedda = t1103;
    *(uint8_t*)0x7fff001fedd9 = t1104;
    *(uint64_t*)0x7fff001fedd8 = v23883;

    // 0x1807bee88: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v24012;
```
