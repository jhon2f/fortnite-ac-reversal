# Devirtualized pseudocode — chain bdll_1803bc7fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bc7fa` |
| seed | `0xfe9e05534bcdf2e4` |
| insns_emulated | `4000` |
| expected_insns | `726` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe3bee1d917f3d0c7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1633 |
| raw mem_writes | 6706 |
| stmts after lifting | 4145 |
| constant-only writes before fold | 2052 |
| constant-only writes after fold  | 2052 |
| byte-stores coalesced | 243 |
| stmts killed by DCE | 1497 |
| CSE duplicate RHS avoided | 93 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.91 |

## Final register state (meta.final_regs)

```
   rax = 0xe3bee1d917f3c015
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x65ef6f0d4bf3ab4b
   rsp = 0x7fff001fef68
   rip = 0xe3bee1d917f3d0c9
```

## CSE common sub-expressions

```
    t1 = (v2945 ^ v2057)
    t2 = (v3619 ^ v3617)
    t3 = (v3623 * v3617)
    t4 = (v3634 >> 0x3c)
    t5 = (v3643 >> 0x20)
    t6 = (v3645 >> (zext<64>(extract<7:0>(v3636)) & 0x3f))
    t7 = (v3652 ^ v3630)
    t8 = (v3670 ^ v3668)
    t9 = (v3672 * v3668)
   t10 = (v3683 >> 0x3c)
   t11 = (v3692 >> 0x20)
   t12 = (v3694 >> (zext<64>(extract<7:0>(v3685)) & 0x3f))
   t13 = (v3666 * v3617)
   t14 = (v3701 ^ v3679)
   t15 = (v3712 * v3668)
   t16 = (v3719 ^ v3708)
   t17 = (v3732 ^ v3730)
   t18 = (v3745 * v3730)
   t19 = (v3756 >> 0x3c)
   t20 = (v3765 >> 0x20)
   t21 = (v3767 >> (zext<64>(extract<7:0>(v3758)) & 0x3f))
   t22 = (v3781 ^ v3723)
   t23 = (v3774 ^ v3752)
   t24 = (v3790 * v3730)
   t25 = (v3797 ^ v3708)
   t26 = (v3819 ^ v3801)
   t27 = (v3821 | v3783)
   t28 = (v3837 ^ v3835)
   t29 = (v3839 * v3835)
   t30 = (v3850 >> 0x3c)
   t31 = (v3859 >> 0x20)
   t32 = (v3861 >> (zext<64>(extract<7:0>(v3852)) & 0x3f))
   t33 = (v3868 ^ v3846)
   t34 = (v3875 * v3835)
   t35 = (v3882 ^ v3708)
   t36 = (v3893 ^ v3886)
   t37 = (v3895 | v3828)
   t38 = concat(0x0, ((v3923 == 1) ? 0x1 : 0x0))
   t39 = (v4026 >> 0x3f)
   t40 = -(v4039)
   t41 = (v4389 + v4370)
   t42 = (v5000 ^ v4996)
   t43 = (v5002 * v4996)
   t44 = (v5013 >> 0x3c)
   t45 = (v5022 >> 0x20)
   t46 = (v5024 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
   t47 = (v5031 ^ v5009)
   t48 = (v5042 * v4996)
   t49 = (v5049 ^ v3708)
   t50 = (v5060 + v5053)
   t51 = (v5053 - v4880)
   t52 = (v5113 + v5105)
   t53 = zext<?>(v5191)
   t54 = (v5267 * v4998)
   t55 = (v5230 & v5288)
   t56 = (v5288 >> 0x34)
   t57 = -(v5192)
   t58 = (v5304 + v4998)
   t59 = (v5297 + v5304)
   t60 = (v5269 + v5304)
   t61 = (v5312 - v5340)
   t62 = (v5322 - v5340)
   t63 = (v5330 + v5340)
   t64 = (v5578 - v5580)
   t65 = (v5590 + v5580)
   t66 = (v5602 * v5604)
   t67 = (v5604 - v5594)
   t68 = (v5606 - v5594)
   t69 = (v5290 + v5725)
   t70 = (v5745 * v5747)
   t71 = (v5747 - v5715)
   t72 = (v5753 - v5741)
   t73 = (v5761 + v5769)
   t74 = (v5749 + v5725)
   t75 = (v5779 - v5741)
   t76 = (v5741 + v5715)
   t77 = (v5851 + v5843)
   t78 = (v6059 - v6057)
   t79 = (v6076 + v6057)
   t80 = (v6122 - v6109)
   t81 = (v6136 + v6109)
   t82 = (v6555 * v6553)
   t83 = (v6561 >> 0x20)
   t84 = (v6570 >> 0x3c)
   t85 = (v6563 >> (zext<64>(extract<7:0>(v6572)) & 0x3f))
   t86 = (v6579 ^ v6557)
   t87 = (v6590 * v6553)
   t88 = (v6597 ^ v6547)
   t89 = (v6543 << 0x34)
   t90 = (v6608 | v6399)
   t91 = (v6622 * v6601)
   t92 = (v6628 ^ v6624)
   t93 = (v6586 * v6601)
   t94 = (v6657 ^ v6549)
   t95 = zext<?>(v6679)
   t96 = zext<?>(v6684)
   t97 = (v6692 << (zext<64>(extract<7:0>(v6684)) & 0x3f))
   t98 = (v7514 - v7512)
   t99 = concat(extract<63:8>(v6967), 0x0)
  t100 = (v7609 ^ v7607)
  t101 = (v7613 * v7607)
  t102 = (v7624 >> 0x3c)
  t103 = (v7633 >> 0x20)
  t104 = (v7635 >> (zext<64>(extract<7:0>(v7626)) & 0x3f))
  t105 = (v7651 ^ v7649)
  t106 = (v7655 * v7649)
  t107 = (v7666 >> 0x3c)
  t108 = (v7675 >> 0x20)
  t109 = (v7677 >> (zext<64>(extract<7:0>(v7668)) & 0x3f))
  t110 = (v7642 ^ v7620)
  t111 = (v7691 * v7607)
  t112 = (v7684 ^ v7662)
  t113 = (v7702 * v7649)
  t114 = (v7709 ^ v7698)
  t115 = (v7720 ^ v7713)
  t116 = (v7744 ^ v7729)
  t117 = (v7746 * v7729)
  t118 = (v7757 >> 0x3c)
  t119 = (v7766 >> 0x20)
  t120 = (v7768 >> (zext<64>(extract<7:0>(v7759)) & 0x3f))
  t121 = (v7775 ^ v7753)
  t122 = (v7782 * v7729)
  t123 = (v7789 ^ v7698)
  t124 = (v7800 ^ v7793)
  t125 = (v7802 | v7722)
  t126 = concat(0x0, ((v7849 == 1) ? 0x1 : 0x0))
  t127 = (v7855 ^ v7853)
  t128 = (v7857 * v7853)
  t129 = (v7868 >> 0x3c)
  t130 = (v7877 >> 0x20)
  t131 = (v7879 >> (zext<64>(extract<7:0>(v7870)) & 0x3f))
  t132 = (v7886 ^ v7864)
  t133 = (v7893 * v7853)
  t134 = (v7900 ^ v7698)
  t135 = concat(0x0, ((v7919 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v7925)
  t137 = (v7926 * v7944)
  t138 = (v7946 + v6954)
  t139 = (v7516 - v8146)
  t140 = (v8161 + v8153)
  t141 = (v8146 + v7512)
  t142 = zext<?>(v8193)
  t143 = (v8379 - v8205)
  t144 = (v8391 + v8381)
  t145 = (v8406 + v8398)
  t146 = (v8461 + v8381)
  t147 = (v8476 + v8468)
  t148 = (v8040 - v8205)
  t149 = zext<?>(v8669)
  t150 = zext<?>(v8672)
  t151 = (v8680 >> 0x1e)
  t152 = concat(0x0, ((v8711 == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v8719)
  t154 = (v8728 << 0x1e)
  t155 = (v8673 | v8730)
  t156 = (v8744 >> 0x3c)
  t157 = concat(extract<63:8>(v8034), ((v8758 == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, (((v8711 == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0)))
  t159 = concat(0x0, ((((v8711 == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8746)))
  t160 = (v8777 & v8737)
  t161 = zext<?>(v8787)
  t162 = (v8788 << 0x3c)
  t163 = (v8779 - v8648)
  t164 = (v8797 + v8790)
  t165 = (v8819 ^ v8815)
  t166 = (v8821 * v8815)
  t167 = (v8832 >> 0x3c)
  t168 = (v8841 >> 0x20)
  t169 = (v8843 >> (zext<64>(extract<7:0>(v8834)) & 0x3f))
  t170 = (v8850 ^ v8828)
  t171 = (v8857 * v8815)
  t172 = (v8864 ^ v7698)
  t173 = (v8877 ^ v8875)
  t174 = (v8879 * v8875)
  t175 = (v8890 >> 0x3c)
  t176 = (v8899 >> 0x20)
  t177 = (v8901 >> (zext<64>(extract<7:0>(v8892)) & 0x3f))
  t178 = (v8915 + v8868)
  t179 = (v8908 ^ v8886)
  t180 = (v8925 * v8875)
  t181 = (v8938 ^ v8936)
  t182 = (v8940 * v8936)
  t183 = (v8951 >> 0x3c)
  t184 = (v8960 >> 0x20)
  t185 = (v8962 >> (zext<64>(extract<7:0>(v8953)) & 0x3f))
  t186 = (v8969 ^ v8947)
  t187 = (v8976 * v8936)
  t188 = (v8917 * v7926)
  t189 = (v9030 - v9002)
  t190 = (v8932 ^ v8983)
  t191 = concat(extract<63:8>(v8034), ((v9059 == 1) ? 0x1 : 0x0))
  t192 = (v9069 ^ v9067)
  t193 = (v9071 * v9067)
  t194 = (v9082 >> 0x3c)
  t195 = (v9091 >> 0x20)
  t196 = (v9093 >> (zext<64>(extract<7:0>(v9084)) & 0x3f))
  t197 = (v9100 ^ v9078)
  t198 = (v9107 * v9067)
  t199 = (v9114 ^ v8983)
  t200 = concat(0xa3d52f09f0ae4e, ((v9133 == 1) ? 0x1 : 0x0))
  t201 = (v9143 ^ v9141)
  t202 = (v9145 * v9141)
  t203 = (v9156 >> 0x3c)
  t204 = (v9165 >> 0x20)
  t205 = (v9167 >> (zext<64>(extract<7:0>(v9158)) & 0x3f))
  t206 = (v9174 ^ v9152)
  t207 = (v9181 * v9141)
  t208 = (v9188 ^ v8983)
  t209 = concat(extract<63:8>(v9192), ((v9207 == 1) ? 0x1 : 0x0))
  t210 = (v7993 ^ v9215)
  t211 = (v9217 * v9215)
  t212 = (v9228 >> 0x3c)
  t213 = (v9237 >> 0x20)
  t214 = (v9239 >> (zext<64>(extract<7:0>(v9230)) & 0x3f))
  t215 = (v9246 ^ v9224)
  t216 = (v9253 * v9215)
  t217 = (v9260 ^ v8983)
  t218 = (v9040 + v9002)
  t219 = (v9290 - v9282)
  t220 = (v9300 + v9292)
  t221 = zext<?>(v9310)
  t222 = concat(extract<63:8>(v9311), (((v9133 == 1) ? 0x1 : 0x0) & ((v9059 == 1) ? 0x1 : 0x0)))
  t223 = concat(extract<63:8>(v9311), ((((v9133 == 1) ? 0x1 : 0x0) & ((v9059 == 1) ? 0x1 : 0x0)) & ((v9207 == 1) ? 0x1 : 0x0)))
  t224 = zext<?>(v9328)
  t225 = zext<?>(v9331)
  t226 = (v9302 * v9332)
  t227 = (v9358 ^ v9356)
  t228 = (v9360 * v9356)
  t229 = (v9371 >> 0x3c)
  t230 = (v9380 >> 0x20)
  t231 = (v9382 >> (zext<64>(extract<7:0>(v9373)) & 0x3f))
  t232 = (v9354 + v9282)
  t233 = (v9389 ^ v9367)
  t234 = (v9404 * v9356)
  t235 = (v9417 ^ v9415)
  t236 = (v9419 * v9415)
  t237 = (v9430 >> 0x3c)
  t238 = (v9439 >> 0x20)
  t239 = (v9441 >> (zext<64>(extract<7:0>(v9432)) & 0x3f))
  t240 = (v9448 ^ v9426)
  t241 = (v9455 * v9415)
  t242 = (v9488 - v9396)
  t243 = (v9462 ^ v9411)
  t244 = (v9524 ^ v9517)
  t245 = concat(0x0, ((v9538 == 1) ? 0x1 : 0x0))
  t246 = (v9568 ^ v9566)
  t247 = (v9570 * v9566)
  t248 = (v9581 >> 0x3c)
  t249 = (v9590 >> 0x20)
  t250 = (v9592 >> (zext<64>(extract<7:0>(v9583)) & 0x3f))
  t251 = (v9599 ^ v9577)
  t252 = (v9606 * v9566)
  t253 = (v9613 ^ v9411)
  t254 = (v9624 ^ v9617)
  t255 = concat(extract<63:8>(v8034), ((v9631 == 1) ? 0x1 : 0x0))
  t256 = (v9652 ^ v9650)
  t257 = (v9654 * v9650)
  t258 = (v9665 >> 0x3c)
  t259 = (v9674 >> 0x20)
  t260 = (v9676 >> (zext<64>(extract<7:0>(v9667)) & 0x3f))
  t261 = (v9683 ^ v9661)
  t262 = (v9690 * v9650)
  t263 = concat(0x0, (((v9538 == 1) ? 0x1 : 0x0) & ((v9631 == 1) ? 0x1 : 0x0)))
  t264 = (v9697 ^ v9411)
  t265 = (v9722 ^ v9715)
  t266 = concat(0x0, ((v9736 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v9751)
  t268 = (v8817 ^ v9761)
  t269 = (v9763 * v9761)
  t270 = (v9774 >> 0x3c)
  t271 = (v9783 >> 0x20)
  t272 = (v9785 >> (zext<64>(extract<7:0>(v9776)) & 0x3f))
  t273 = (v9792 ^ v9770)
  t274 = (v9799 * v9761)
  t275 = (v9806 ^ v9411)
  t276 = (v9828 - v9396)
  t277 = (v9870 + v9849)
  t278 = (v9884 ^ v9880)
  t279 = (v9886 * v9880)
  t280 = (v9897 >> 0x3c)
  t281 = (v9906 >> 0x20)
  t282 = (v9908 >> (zext<64>(extract<7:0>(v9899)) & 0x3f))
  t283 = (v9924 ^ v9922)
  t284 = (v9926 * v9922)
  t285 = (v9937 >> 0x3c)
  t286 = (v9946 >> 0x20)
  t287 = (v9948 >> (zext<64>(extract<7:0>(v9939)) & 0x3f))
  t288 = (v9915 ^ v9893)
  t289 = (v9962 * v9880)
  t290 = (v9955 ^ v9933)
  t291 = (v9973 * v9922)
  t292 = (v10033 - v10023)
  t293 = (v9980 ^ v9969)
  t294 = concat(0xed4b27652cc762, ((v10075 == 1) ? 0x1 : 0x0))
  t295 = (v10085 ^ v10083)
  t296 = (v10087 * v10083)
  t297 = (v10098 >> 0x3c)
  t298 = (v10107 >> 0x20)
  t299 = (v10109 >> (zext<64>(extract<7:0>(v10100)) & 0x3f))
  t300 = (v10116 ^ v10094)
  t301 = (v10123 * v10083)
  t302 = (v10130 ^ v9969)
  t303 = concat(0x0, ((v10156 == 1) ? 0x1 : 0x0))
  t304 = (v10173 ^ v10171)
  t305 = (v10175 * v10171)
  t306 = (v10186 >> 0x3c)
  t307 = (v10195 >> 0x20)
  t308 = (v10197 >> (zext<64>(extract<7:0>(v10188)) & 0x3f))
  t309 = (v10204 ^ v10182)
  t310 = (v10211 * v10171)
  t311 = zext<?>(v10222)
  t312 = concat(extract<63:8>(v10223), (((v10075 == 1) ? 0x1 : 0x0) & ((v10156 == 1) ? 0x1 : 0x0)))
  t313 = concat(extract<63:8>(v10223), 0x0)
  t314 = (v10218 ^ v9969)
  t315 = concat(0x0, ((v10261 == 1) ? 0x1 : 0x0))
  t316 = (v9882 ^ v10272)
  t317 = (v10274 * v10272)
  t318 = (v10285 >> 0x3c)
  t319 = (v10294 >> 0x20)
  t320 = (v10296 >> (zext<64>(extract<7:0>(v10287)) & 0x3f))
  t321 = (v10303 ^ v10281)
  t322 = (v10342 * v10272)
  t323 = (v10349 ^ v9969)
  t324 = (v10353 - v9396)
  t325 = (v10392 + v10384)
  t326 = (v10023 + v7980)
  t327 = (v10418 + v10410)
  t328 = (v10475 | v9533)
  t329 = (v10484 - v10486)
  t330 = (v10477 | v9731)
  t331 = concat(0xad900201aa8b1c, ((v10525 == 0) ? 0x1 : 0x0))
  t332 = concat(0xad900201aa8b1c, (((v10525 == 0) ? 0x1 : 0x0) | 0x1))
  t333 = concat(0xad900201aa8b1c, ((((v10525 == 0) ? 0x1 : 0x0) | 0x1) & 0xe9))
  t334 = concat(0x0, ((((v10525 == 0) ? 0x1 : 0x0) | 0x1) & 0xe9))
  t335 = zext<?>(v10572)
  t336 = (v10593 * v10575)
  t337 = (v10595 + v10486)
  t338 = (v10642 ^ v10650)
  t339 = (v10659 - v10652)
  t340 = (v10671 + v10652)
  t341 = (v10683 - v10675)
  t342 = (v10695 * v10699)
  t343 = (v10736 ^ v10650)
  t344 = (v10773 - v10693)
  t345 = (v10775 - v10701)
  t346 = (v10795 - v10693)
  t347 = (v10797 - v10701)
  t348 = (v10813 + v10693)
  t349 = (v10697 - v10813)
  t350 = (v10893 ^ v10650)
  t351 = (v10910 + v10921)
  t352 = (v10903 + v10937)
  t353 = (v10949 - v10941)
  t354 = (v10951 + v10917)
  t355 = (v10699 * v10959)
  t356 = (v10921 - v10937)
  t357 = (v11018 - v10989)
  t358 = (v10982 + v11033)
  t359 = (v11041 + v11026)
  t360 = (v11033 + v10969)
  t361 = (v10959 - v10989)
  t362 = (v10989 + v10941)
  t363 = (v11129 + v11121)
  t364 = (v11164 - v11166)
  t365 = concat(extract<63:8>(v11145), 0x1)
  t366 = concat(extract<63:8>(v11145), 0xe9)
  t367 = (v11203 + v11166)
  t368 = zext<?>(v11226)
  t369 = extract<63:0>(v8193)
  t370 = -(v11229)
  t371 = extract<63:0>(v11226)
  t372 = -((v11241 + zext<?>(v11235)))
  t373 = zext<?>(v11253)
  t374 = concat(extract<63:8>(v11254), (((v9736 == 1) ? 0x1 : 0x0) & ((v9631 == 1) ? 0x1 : 0x0)))
  t375 = zext<?>(v11263)
  t376 = concat(extract<63:8>(v11264), (((v10261 == 1) ? 0x1 : 0x0) & ((v10075 == 1) ? 0x1 : 0x0)))
  t377 = concat(extract<63:8>(v11254), 0x0)
  t378 = zext<?>(v11282)
  t379 = concat(extract<63:8>(v11264), 0x0)
  t380 = zext<?>(v11303)
  t381 = concat(0xa3d52f09f0ae4e, ((v9207 == 1) ? 0x1 : 0x0))
  t382 = concat(0xa3d52f09f0ae4e, (((v9207 == 1) ? 0x1 : 0x0) & ((v9133 == 1) ? 0x1 : 0x0)))
  t383 = concat(0xa3d52f09f0ae4e, ((((v9207 == 1) ? 0x1 : 0x0) & ((v9133 == 1) ? 0x1 : 0x0)) & ((v9059 == 1) ? 0x1 : 0x0)))
  t384 = zext<?>(v11330)
  t385 = zext<?>(v11333)
  t386 = (v11414 * v11407)
  t387 = (v11420 * v11233)
  t388 = extract<127:64>((zext<?>(v11420) * zext<?>(v11233)))
  t389 = (v11423 + v11416)
  t390 = (v11422 + v11229)
  t391 = ((v11427 + v11241) + zext<?>(v11437))
  t392 = (v11473 - v10716)
  t393 = (v11483 + v11475)
  t394 = (v11485 * v11493)
  t395 = (v11495 + v10736)
  t396 = (v11518 - v11520)
  t397 = (v11522 * v11493)
  t398 = (v11530 + v11520)
  t399 = (v11640 + v11638)
  t400 = (v11650 - v11642)
  t401 = (v11662 + v11660)
  t402 = (v11699 + v9810)
  t403 = (v11726 * v7926)
  t404 = (v11738 + v11734)
  t405 = (v11734 - v11748)
  t406 = (v11760 + v11752)
  t407 = (v11762 * v9332)
  t408 = (v11752 - v11770)
  t409 = (v11782 + v11774)
  t410 = (v11804 + v11796)
  t411 = (v11826 + v11818)
  t412 = (v11850 + v11840)
  t413 = (v11748 + v7961)
  t414 = (v11864 + v11770)
  t415 = (v11912 + v11904)
  t416 = (v11914 + v10454)
  t417 = zext<?>(v12006)
  t418 = (v12159 * v12157)
  t419 = (v12165 >> 0x20)
  t420 = (v12174 >> 0x3c)
  t421 = (v12167 >> (zext<64>(extract<7:0>(v12176)) & 0x3f))
  t422 = (v12183 ^ v12161)
  t423 = (v12194 * v12157)
  t424 = (v12203 ^ v12141)
  t425 = (v12201 * v12207)
  t426 = (v12192 ^ v12141)
  t427 = (v12237 ^ v12233)
  t428 = (v12190 * v12207)
  t429 = (v12149 ^ v12141)
  t430 = (v12255 ^ v12251)
  t431 = (v12147 * v12207)
  t432 = (v12269 ^ v12145)
  t433 = (v12155 * v12207)
  t434 = -(v12280)
  t435 = (v12296 * v12207)
  t436 = -(v12298)
  t437 = (v12314 * v12207)
  t438 = -(v12316)
  t439 = (v12153 * v12207)
  t440 = -(v12332)
  t441 = (v12151 * v12207)
  t442 = (v12352 - v12348)
  t443 = extract<63:56>(v2059)
  t444 = extract<55:48>(v2059)
  t445 = extract<47:40>(v2059)
  t446 = extract<39:32>(v2059)
  t447 = extract<31:24>(v2059)
  t448 = extract<23:16>(v2059)
  t449 = extract<15:8>(v2059)
  t450 = extract<63:56>(v2050)
  t451 = extract<55:48>(v2050)
  t452 = extract<47:40>(v2050)
  t453 = extract<39:32>(v2050)
  t454 = extract<31:24>(v2050)
  t455 = extract<23:16>(v2050)
  t456 = extract<15:8>(v2050)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2048)
  t465 = extract<55:48>(v2048)
  t466 = extract<47:40>(v2048)
  t467 = extract<39:32>(v2048)
  t468 = extract<31:24>(v2048)
  t469 = extract<23:16>(v2048)
  t470 = extract<15:8>(v2048)
  t471 = extract<63:56>(v2049)
  t472 = extract<55:48>(v2049)
  t473 = extract<47:40>(v2049)
  t474 = extract<39:32>(v2049)
  t475 = extract<31:24>(v2049)
  t476 = extract<23:16>(v2049)
  t477 = extract<15:8>(v2049)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2054)
  t486 = extract<55:48>(v2054)
  t487 = extract<47:40>(v2054)
  t488 = extract<39:32>(v2054)
  t489 = extract<31:24>(v2054)
  t490 = extract<23:16>(v2054)
  t491 = extract<15:8>(v2054)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2247)
  t500 = extract<55:48>(v2247)
  t501 = extract<47:40>(v2247)
  t502 = extract<39:32>(v2247)
  t503 = extract<31:24>(v2247)
  t504 = extract<23:16>(v2247)
  t505 = extract<15:8>(v2247)
  t506 = extract<63:56>(v2058)
  t507 = extract<55:48>(v2058)
  t508 = extract<47:40>(v2058)
  t509 = extract<39:32>(v2058)
  t510 = extract<31:24>(v2058)
  t511 = extract<23:16>(v2058)
  t512 = extract<15:8>(v2058)
  t513 = extract<63:56>(v2053)
  t514 = extract<55:48>(v2053)
  t515 = extract<47:40>(v2053)
  t516 = extract<39:32>(v2053)
  t517 = extract<31:24>(v2053)
  t518 = extract<23:16>(v2053)
  t519 = extract<15:8>(v2053)
  t520 = extract<63:56>(v2057)
  t521 = extract<55:48>(v2057)
  t522 = extract<47:40>(v2057)
  t523 = extract<39:32>(v2057)
  t524 = extract<31:24>(v2057)
  t525 = extract<23:16>(v2057)
  t526 = extract<15:8>(v2057)
  t527 = extract<63:56>(v2953)
  t528 = extract<55:48>(v2953)
  t529 = extract<47:40>(v2953)
  t530 = extract<39:32>(v2953)
  t531 = extract<31:24>(v2953)
  t532 = extract<23:16>(v2953)
  t533 = extract<15:8>(v2953)
  t534 = extract<63:56>(v3621)
  t535 = extract<55:48>(v3621)
  t536 = extract<47:40>(v3621)
  t537 = extract<39:32>(v3621)
  t538 = extract<31:24>(v3621)
  t539 = extract<23:16>(v3621)
  t540 = extract<15:8>(v3621)
  t541 = extract<63:56>(v3708)
  t542 = extract<55:48>(v3708)
  t543 = extract<47:40>(v3708)
  t544 = extract<39:32>(v3708)
  t545 = extract<31:24>(v3708)
  t546 = extract<23:16>(v3708)
  t547 = extract<15:8>(v3708)
  t548 = extract<63:56>(v4026)
  t549 = extract<55:48>(v4026)
  t550 = extract<47:40>(v4026)
  t551 = extract<39:32>(v4026)
  t552 = extract<31:24>(v4026)
  t553 = extract<23:16>(v4026)
  t554 = extract<15:8>(v4026)
  t555 = extract<63:56>(v4039)
  t556 = extract<55:48>(v4039)
  t557 = extract<47:40>(v4039)
  t558 = extract<39:32>(v4039)
  t559 = extract<31:24>(v4039)
  t560 = extract<23:16>(v4039)
  t561 = extract<15:8>(v4039)
  t562 = extract<63:56>(v4370)
  t563 = extract<55:48>(v4370)
  t564 = extract<47:40>(v4370)
  t565 = extract<39:32>(v4370)
  t566 = extract<31:24>(v4370)
  t567 = extract<23:16>(v4370)
  t568 = extract<15:8>(v4370)
  t569 = extract<63:56>(v4391)
  t570 = extract<55:48>(v4391)
  t571 = extract<47:40>(v4391)
  t572 = extract<39:32>(v4391)
  t573 = extract<31:24>(v4391)
  t574 = extract<23:16>(v4391)
  t575 = extract<15:8>(v4391)
  t576 = extract<63:56>(v4410)
  t577 = extract<55:48>(v4410)
  t578 = extract<47:40>(v4410)
  t579 = extract<39:32>(v4410)
  t580 = extract<31:24>(v4410)
  t581 = extract<23:16>(v4410)
  t582 = extract<15:8>(v4410)
  t583 = extract<63:56>(v4550)
  t584 = extract<55:48>(v4550)
  t585 = extract<47:40>(v4550)
  t586 = extract<39:32>(v4550)
  t587 = extract<31:24>(v4550)
  t588 = extract<23:16>(v4550)
  t589 = extract<15:8>(v4550)
  t590 = extract<63:56>(v4576)
  t591 = extract<55:48>(v4576)
  t592 = extract<47:40>(v4576)
  t593 = extract<39:32>(v4576)
  t594 = extract<31:24>(v4576)
  t595 = extract<23:16>(v4576)
  t596 = extract<15:8>(v4576)
  t597 = extract<63:56>(v4589)
  t598 = extract<55:48>(v4589)
  t599 = extract<47:40>(v4589)
  t600 = extract<39:32>(v4589)
  t601 = extract<31:24>(v4589)
  t602 = extract<23:16>(v4589)
  t603 = extract<15:8>(v4589)
  t604 = extract<63:56>(v4602)
  t605 = extract<55:48>(v4602)
  t606 = extract<47:40>(v4602)
  t607 = extract<39:32>(v4602)
  t608 = extract<31:24>(v4602)
  t609 = extract<23:16>(v4602)
  t610 = extract<15:8>(v4602)
  t611 = extract<63:56>(v4615)
  t612 = extract<55:48>(v4615)
  t613 = extract<47:40>(v4615)
  t614 = extract<39:32>(v4615)
  t615 = extract<31:24>(v4615)
  t616 = extract<23:16>(v4615)
  t617 = extract<15:8>(v4615)
  t618 = extract<63:56>(v4630)
  t619 = extract<55:48>(v4630)
  t620 = extract<47:40>(v4630)
  t621 = extract<39:32>(v4630)
  t622 = extract<31:24>(v4630)
  t623 = extract<23:16>(v4630)
  t624 = extract<15:8>(v4630)
  t625 = extract<63:56>(v5062)
  t626 = extract<55:48>(v5062)
  t627 = extract<47:40>(v5062)
  t628 = extract<39:32>(v5062)
  t629 = extract<31:24>(v5062)
  t630 = extract<23:16>(v5062)
  t631 = extract<15:8>(v5062)
  t632 = (0xe87bb95 & extract<31:0>(v4026))
  t633 = extract<63:56>(v5544)
  t634 = extract<55:48>(v5544)
  t635 = extract<47:40>(v5544)
  t636 = extract<39:32>(v5544)
  t637 = extract<31:24>(v5544)
  t638 = extract<23:16>(v5544)
  t639 = extract<15:8>(v5544)
  t640 = extract<63:56>(v5680)
  t641 = extract<55:48>(v5680)
  t642 = extract<47:40>(v5680)
  t643 = extract<39:32>(v5680)
  t644 = extract<31:24>(v5680)
  t645 = extract<23:16>(v5680)
  t646 = extract<15:8>(v5680)
  t647 = extract<63:56>(v5865)
  t648 = extract<55:48>(v5865)
  t649 = extract<47:40>(v5865)
  t650 = extract<39:32>(v5865)
  t651 = extract<31:24>(v5865)
  t652 = extract<23:16>(v5865)
  t653 = extract<15:8>(v5865)
  t654 = extract<63:56>(v6080)
  t655 = extract<55:48>(v6080)
  t656 = extract<47:40>(v6080)
  t657 = extract<39:32>(v6080)
  t658 = extract<31:24>(v6080)
  t659 = extract<23:16>(v6080)
  t660 = extract<15:8>(v6080)
  t661 = extract<63:56>(v6152)
  t662 = extract<55:48>(v6152)
  t663 = extract<47:40>(v6152)
  t664 = extract<39:32>(v6152)
  t665 = extract<31:24>(v6152)
  t666 = extract<23:16>(v6152)
  t667 = extract<15:8>(v6152)
  t668 = extract<63:56>(v6171)
  t669 = extract<55:48>(v6171)
  t670 = extract<47:40>(v6171)
  t671 = extract<39:32>(v6171)
  t672 = extract<31:24>(v6171)
  t673 = extract<23:16>(v6171)
  t674 = extract<15:8>(v6171)
  t675 = extract<63:56>(v6405)
  t676 = extract<55:48>(v6405)
  t677 = extract<47:40>(v6405)
  t678 = extract<39:32>(v6405)
  t679 = extract<31:24>(v6405)
  t680 = extract<23:16>(v6405)
  t681 = extract<15:8>(v6405)
  t682 = extract<63:56>(v6409)
  t683 = extract<55:48>(v6409)
  t684 = extract<47:40>(v6409)
  t685 = extract<39:32>(v6409)
  t686 = extract<31:24>(v6409)
  t687 = extract<23:16>(v6409)
  t688 = extract<15:8>(v6409)
  t689 = extract<63:56>(v6425)
  t690 = extract<55:48>(v6425)
  t691 = extract<47:40>(v6425)
  t692 = extract<39:32>(v6425)
  t693 = extract<31:24>(v6425)
  t694 = extract<23:16>(v6425)
  t695 = extract<15:8>(v6425)
  t696 = extract<63:56>(v6383)
  t697 = extract<55:48>(v6383)
  t698 = extract<47:40>(v6383)
  t699 = extract<39:32>(v6383)
  t700 = extract<31:24>(v6383)
  t701 = extract<23:16>(v6383)
  t702 = extract<15:8>(v6383)
  t703 = extract<63:56>(v6417)
  t704 = extract<55:48>(v6417)
  t705 = extract<47:40>(v6417)
  t706 = extract<39:32>(v6417)
  t707 = extract<31:24>(v6417)
  t708 = extract<23:16>(v6417)
  t709 = extract<15:8>(v6417)
  t710 = (v6541 - v6630)
  t711 = extract<63:56>(v6541)
  t712 = extract<55:48>(v6541)
  t713 = extract<47:40>(v6541)
  t714 = extract<39:32>(v6541)
  t715 = extract<31:24>(v6541)
  t716 = extract<23:16>(v6541)
  t717 = extract<15:8>(v6541)
  t718 = extract<63:56>(v6661)
  t719 = extract<55:48>(v6661)
  t720 = extract<47:40>(v6661)
  t721 = extract<39:32>(v6661)
  t722 = extract<31:24>(v6661)
  t723 = extract<23:16>(v6661)
  t724 = extract<15:8>(v6661)
  t725 = (extract<31:0>(v6601) * 0x9f683947)
  t726 = (0xc3a8354 ^ v6679)
  t727 = (v6696 - 0xf)
  t728 = extract<63:56>(v6763)
  t729 = extract<55:48>(v6763)
  t730 = extract<47:40>(v6763)
  t731 = extract<39:32>(v6763)
  t732 = extract<31:24>(v6763)
  t733 = extract<23:16>(v6763)
  t734 = extract<15:8>(v6763)
  t735 = extract<63:56>(v6719)
  t736 = extract<55:48>(v6719)
  t737 = extract<47:40>(v6719)
  t738 = extract<39:32>(v6719)
  t739 = extract<31:24>(v6719)
  t740 = extract<23:16>(v6719)
  t741 = extract<15:8>(v6719)
  t742 = extract<63:56>(v6696)
  t743 = extract<55:48>(v6696)
  t744 = extract<47:40>(v6696)
  t745 = extract<39:32>(v6696)
  t746 = extract<31:24>(v6696)
  t747 = extract<23:16>(v6696)
  t748 = extract<15:8>(v6696)
  t749 = extract<63:56>(v6843)
  t750 = extract<55:48>(v6843)
  t751 = extract<47:40>(v6843)
  t752 = extract<39:32>(v6843)
  t753 = extract<31:24>(v6843)
  t754 = extract<23:16>(v6843)
  t755 = extract<15:8>(v6843)
  t756 = extract<63:56>(v6760)
  t757 = extract<55:48>(v6760)
  t758 = extract<47:40>(v6760)
  t759 = extract<39:32>(v6760)
  t760 = extract<31:24>(v6760)
  t761 = extract<23:16>(v6760)
  t762 = extract<15:8>(v6760)
  t763 = extract<63:56>(v6703)
  t764 = extract<55:48>(v6703)
  t765 = extract<47:40>(v6703)
  t766 = extract<39:32>(v6703)
  t767 = extract<31:24>(v6703)
  t768 = extract<23:16>(v6703)
  t769 = extract<15:8>(v6703)
  t770 = extract<63:56>(v6705)
  t771 = extract<55:48>(v6705)
  t772 = extract<47:40>(v6705)
  t773 = extract<39:32>(v6705)
  t774 = extract<31:24>(v6705)
  t775 = extract<23:16>(v6705)
  t776 = extract<15:8>(v6705)
  t777 = extract<63:56>(v6630)
  t778 = extract<55:48>(v6630)
  t779 = extract<47:40>(v6630)
  t780 = extract<39:32>(v6630)
  t781 = extract<31:24>(v6630)
  t782 = extract<23:16>(v6630)
  t783 = extract<15:8>(v6630)
  t784 = extract<63:56>(v6775)
  t785 = extract<55:48>(v6775)
  t786 = extract<47:40>(v6775)
  t787 = extract<39:32>(v6775)
  t788 = extract<31:24>(v6775)
  t789 = extract<23:16>(v6775)
  t790 = extract<15:8>(v6775)
  t791 = extract<63:56>(v6772)
  t792 = extract<55:48>(v6772)
  t793 = extract<47:40>(v6772)
  t794 = extract<39:32>(v6772)
  t795 = extract<31:24>(v6772)
  t796 = extract<23:16>(v6772)
  t797 = extract<15:8>(v6772)
  t798 = extract<63:56>(v6970)
  t799 = extract<55:48>(v6970)
  t800 = extract<47:40>(v6970)
  t801 = extract<39:32>(v6970)
  t802 = extract<31:24>(v6970)
  t803 = extract<23:16>(v6970)
  t804 = extract<15:8>(v6970)
  t805 = extract<63:56>(v6967)
  t806 = extract<55:48>(v6967)
  t807 = extract<47:40>(v6967)
  t808 = extract<39:32>(v6967)
  t809 = extract<31:24>(v6967)
  t810 = extract<23:16>(v6967)
  t811 = extract<15:8>(v6967)
  t812 = extract<63:56>(v6766)
  t813 = extract<55:48>(v6766)
  t814 = extract<47:40>(v6766)
  t815 = extract<39:32>(v6766)
  t816 = extract<31:24>(v6766)
  t817 = extract<23:16>(v6766)
  t818 = extract<15:8>(v6766)
  t819 = extract<63:56>(v6429)
  t820 = extract<55:48>(v6429)
  t821 = extract<47:40>(v6429)
  t822 = extract<39:32>(v6429)
  t823 = extract<31:24>(v6429)
  t824 = extract<23:16>(v6429)
  t825 = extract<15:8>(v6429)
  t826 = extract<63:56>(v7131)
  t827 = extract<55:48>(v7131)
  t828 = extract<47:40>(v7131)
  t829 = extract<39:32>(v7131)
  t830 = extract<31:24>(v7131)
  t831 = extract<23:16>(v7131)
  t832 = extract<15:8>(v7131)
  t833 = extract<63:56>(v6439)
  t834 = extract<55:48>(v6439)
  t835 = extract<47:40>(v6439)
  t836 = extract<39:32>(v6439)
  t837 = extract<31:24>(v6439)
  t838 = extract<23:16>(v6439)
  t839 = extract<15:8>(v6439)
  t840 = extract<63:56>(v7653)
  t841 = extract<55:48>(v7653)
  t842 = extract<47:40>(v7653)
  t843 = extract<39:32>(v7653)
  t844 = extract<31:24>(v7653)
  t845 = extract<23:16>(v7653)
  t846 = extract<15:8>(v7653)
  t847 = (v7904 - v7911)
  t848 = (extract<31:0>(v7923) & extract<31:0>(v7851))
  t849 = extract<63:56>(v7926)
  t850 = extract<55:48>(v7926)
  t851 = extract<47:40>(v7926)
  t852 = extract<39:32>(v7926)
  t853 = extract<31:24>(v7925)
  t854 = extract<23:16>(v7925)
  t855 = extract<15:8>(v7925)
  t856 = extract<63:56>(v7961)
  t857 = extract<55:48>(v7961)
  t858 = extract<47:40>(v7961)
  t859 = extract<39:32>(v7961)
  t860 = extract<31:24>(v7961)
  t861 = extract<23:16>(v7961)
  t862 = extract<15:8>(v7961)
  t863 = extract<63:56>(v7995)
  t864 = extract<55:48>(v7995)
  t865 = extract<47:40>(v7995)
  t866 = extract<39:32>(v7995)
  t867 = extract<31:24>(v7995)
  t868 = extract<23:16>(v7995)
  t869 = extract<15:8>(v7995)
  t870 = extract<63:56>(v8008)
  t871 = extract<55:48>(v8008)
  t872 = extract<47:40>(v8008)
  t873 = extract<39:32>(v8008)
  t874 = extract<31:24>(v8008)
  t875 = extract<23:16>(v8008)
  t876 = extract<15:8>(v8008)
  t877 = extract<63:56>(v8021)
  t878 = extract<55:48>(v8021)
  t879 = extract<47:40>(v8021)
  t880 = extract<39:32>(v8021)
  t881 = extract<31:24>(v8021)
  t882 = extract<23:16>(v8021)
  t883 = extract<15:8>(v8021)
  t884 = extract<63:56>(v8040)
  t885 = extract<55:48>(v8040)
  t886 = extract<47:40>(v8040)
  t887 = extract<39:32>(v8040)
  t888 = extract<31:24>(v8040)
  t889 = extract<23:16>(v8040)
  t890 = extract<15:8>(v8040)
  t891 = extract<63:56>(v8053)
  t892 = extract<55:48>(v8053)
  t893 = extract<47:40>(v8053)
  t894 = extract<39:32>(v8053)
  t895 = extract<31:24>(v8053)
  t896 = extract<23:16>(v8053)
  t897 = extract<15:8>(v8053)
  t898 = extract<63:56>(v8092)
  t899 = extract<55:48>(v8092)
  t900 = extract<47:40>(v8092)
  t901 = extract<39:32>(v8092)
  t902 = extract<31:24>(v8092)
  t903 = extract<23:16>(v8092)
  t904 = extract<15:8>(v8092)
  t905 = extract<63:56>(v7512)
  t906 = extract<55:48>(v7512)
  t907 = extract<47:40>(v7512)
  t908 = extract<39:32>(v7512)
  t909 = extract<31:24>(v7512)
  t910 = extract<23:16>(v7512)
  t911 = extract<15:8>(v7512)
  t912 = concat(v6669, v6670, v6671, v6672, v6673, v6674, v6675, v6676, v6647, v6648, v6649, v6650, v6651, v6652, v6653, v6654)
  t913 = extract<63:56>(v8034)
  t914 = extract<55:48>(v8034)
  t915 = extract<47:40>(v8034)
  t916 = extract<39:32>(v8034)
  t917 = extract<31:24>(v8034)
  t918 = extract<23:16>(v8034)
  t919 = extract<15:8>(v8034)
  t920 = extract<31:0>((0x8 + v8667))
  t921 = (v8669 & 0x3fffffff)
  t922 = extract<63:56>(v8667)
  t923 = extract<55:48>(v8667)
  t924 = extract<47:40>(v8667)
  t925 = extract<39:32>(v8667)
  t926 = extract<31:24>(v8667)
  t927 = extract<23:16>(v8667)
  t928 = extract<15:8>(v8667)
  t929 = (v8672 - 0x8)
  t930 = (extract<31:0>(v8695) + extract<31:0>(v8717))
  t931 = (v8719 & 0x3fffffff)
  t932 = ((((v8711 == 1) ? 0x1 : 0x0) & ((v8758 == 1) ? 0x1 : 0x0)) + extract<7:0>(v8746))
  t933 = zext<?>(v8786)
  t934 = (v9044 - v9051)
  t935 = ((v9059 == 1) ? 0x1 : 0x0)
  t936 = (v9118 - v9125)
  t937 = ((v9133 == 1) ? 0x1 : 0x0)
  t938 = (v9192 - v9199)
  t939 = ((v9207 == 1) ? 0x1 : 0x0)
  t940 = extract<63:56>(v9264)
  t941 = extract<55:48>(v9264)
  t942 = extract<47:40>(v9264)
  t943 = extract<39:32>(v9264)
  t944 = extract<31:24>(v9264)
  t945 = extract<23:16>(v9264)
  t946 = extract<15:8>(v9264)
  t947 = extract<31:0>(v9135)
  t948 = ((((v9133 == 1) ? 0x1 : 0x0) & ((v9059 == 1) ? 0x1 : 0x0)) & ((v9207 == 1) ? 0x1 : 0x0))
  t949 = zext<?>(v9327)
  t950 = (v9328 & 0x1)
  t951 = extract<63:56>(v9332)
  t952 = extract<55:48>(v9332)
  t953 = extract<47:40>(v9332)
  t954 = extract<39:32>(v9332)
  t955 = extract<31:24>(v9331)
  t956 = extract<23:16>(v9331)
  t957 = extract<15:8>(v9331)
  t958 = extract<63:56>(v9533)
  t959 = extract<55:48>(v9533)
  t960 = extract<47:40>(v9533)
  t961 = extract<39:32>(v9533)
  t962 = extract<31:24>(v9533)
  t963 = extract<23:16>(v9533)
  t964 = extract<15:8>(v9533)
  t965 = extract<63:56>(v9626)
  t966 = extract<55:48>(v9626)
  t967 = extract<47:40>(v9626)
  t968 = extract<39:32>(v9626)
  t969 = extract<31:24>(v9626)
  t970 = extract<23:16>(v9626)
  t971 = extract<15:8>(v9626)
  t972 = ((v9631 == 1) ? 0x1 : 0x0)
  t973 = extract<63:56>(v9731)
  t974 = extract<55:48>(v9731)
  t975 = extract<47:40>(v9731)
  t976 = extract<39:32>(v9731)
  t977 = extract<31:24>(v9731)
  t978 = extract<23:16>(v9731)
  t979 = extract<15:8>(v9731)
  t980 = extract<31:0>(v9749)
  t981 = extract<63:56>(v9810)
  t982 = extract<55:48>(v9810)
  t983 = extract<47:40>(v9810)
  t984 = extract<39:32>(v9810)
  t985 = extract<31:24>(v9810)
  t986 = extract<23:16>(v9810)
  t987 = extract<15:8>(v9810)
  t988 = extract<63:56>(v9396)
  t989 = extract<55:48>(v9396)
  t990 = extract<47:40>(v9396)
  t991 = extract<39:32>(v9396)
  t992 = extract<31:24>(v9396)
  t993 = extract<23:16>(v9396)
  t994 = extract<15:8>(v9396)
  t995 = (v10060 - v10067)
  t996 = ((v10075 == 1) ? 0x1 : 0x0)
  t997 = (v10134 - v10141)
  t998 = extract<31:0>(v10077)
  t999 = (v10239 - v10246)
  t1000 = ((v10261 == 1) ? 0x1 : 0x0)
  t1001 = extract<31:0>(v10263)
  t1002 = extract<63:56>(v10310)
  t1003 = extract<55:48>(v10310)
  t1004 = extract<47:40>(v10310)
  t1005 = extract<39:32>(v10310)
  t1006 = extract<31:24>(v10310)
  t1007 = extract<23:16>(v10310)
  t1008 = extract<15:8>(v10310)
  t1009 = extract<63:56>(v10454)
  t1010 = extract<55:48>(v10454)
  t1011 = extract<47:40>(v10454)
  t1012 = extract<39:32>(v10454)
  t1013 = extract<31:24>(v10454)
  t1014 = extract<23:16>(v10454)
  t1015 = extract<15:8>(v10454)
  t1016 = ((((v10525 == 0) ? 0x1 : 0x0) | 0x1) & 0xe9)
  t1017 = zext<?>(v10571)
  t1018 = extract<63:56>(v10575)
  t1019 = extract<55:48>(v10575)
  t1020 = extract<47:40>(v10575)
  t1021 = extract<39:32>(v10575)
  t1022 = extract<31:24>(v10572)
  t1023 = extract<23:16>(v10572)
  t1024 = extract<15:8>(v10572)
  t1025 = extract<63:56>(v10462)
  t1026 = extract<55:48>(v10462)
  t1027 = extract<47:40>(v10462)
  t1028 = extract<39:32>(v10462)
  t1029 = extract<31:24>(v10462)
  t1030 = extract<23:16>(v10462)
  t1031 = extract<15:8>(v10462)
  t1032 = extract<63:56>(v10599)
  t1033 = extract<55:48>(v10599)
  t1034 = extract<47:40>(v10599)
  t1035 = extract<39:32>(v10599)
  t1036 = extract<31:24>(v10599)
  t1037 = extract<23:16>(v10599)
  t1038 = extract<15:8>(v10599)
  t1039 = extract<63:56>(v10755)
  t1040 = extract<55:48>(v10755)
  t1041 = extract<47:40>(v10755)
  t1042 = extract<39:32>(v10755)
  t1043 = extract<31:24>(v10755)
  t1044 = extract<23:16>(v10755)
  t1045 = extract<15:8>(v10755)
  t1046 = extract<63:56>(v10863)
  t1047 = extract<55:48>(v10863)
  t1048 = extract<47:40>(v10863)
  t1049 = extract<39:32>(v10863)
  t1050 = extract<31:24>(v10863)
  t1051 = extract<23:16>(v10863)
  t1052 = extract<15:8>(v10863)
  t1053 = extract<63:56>(v11145)
  t1054 = extract<55:48>(v11145)
  t1055 = extract<47:40>(v11145)
  t1056 = extract<39:32>(v11145)
  t1057 = extract<31:24>(v11145)
  t1058 = extract<23:16>(v11145)
  t1059 = extract<15:8>(v11145)
  t1060 = extract<63:56>(v11207)
  t1061 = extract<55:48>(v11207)
  t1062 = extract<47:40>(v11207)
  t1063 = extract<39:32>(v11207)
  t1064 = extract<31:24>(v11207)
  t1065 = extract<23:16>(v11207)
  t1066 = extract<15:8>(v11207)
  t1067 = concat(extract<31:0>((v8193 >> 0x60)), extract<31:0>((v8193 >> 0x40)), extract<31:0>((v8193 >> 0x60)), extract<31:0>((v8193 >> 0x40)))
  t1068 = extract<31:0>(v11275)
  t1069 = extract<31:0>(v11296)
  t1070 = ((((v9207 == 1) ? 0x1 : 0x0) & ((v9133 == 1) ? 0x1 : 0x0)) & ((v9059 == 1) ? 0x1 : 0x0))
  t1071 = zext<?>(v11329)
  t1072 = (v11330 & 0x1)
  t1073 = extract<63:56>(v11435)
  t1074 = extract<55:48>(v11435)
  t1075 = extract<47:40>(v11435)
  t1076 = extract<39:32>(v11435)
  t1077 = extract<31:24>(v11435)
  t1078 = extract<23:16>(v11435)
  t1079 = extract<15:8>(v11435)
  t1080 = extract<63:56>(v11443)
  t1081 = extract<55:48>(v11443)
  t1082 = extract<47:40>(v11443)
  t1083 = extract<39:32>(v11443)
  t1084 = extract<31:24>(v11443)
  t1085 = extract<23:16>(v11443)
  t1086 = extract<15:8>(v11443)
  t1087 = extract<63:56>(v11499)
  t1088 = extract<55:48>(v11499)
  t1089 = extract<47:40>(v11499)
  t1090 = extract<39:32>(v11499)
  t1091 = extract<31:24>(v11499)
  t1092 = extract<23:16>(v11499)
  t1093 = extract<15:8>(v11499)
  t1094 = extract<63:56>(v11534)
  t1095 = extract<55:48>(v11534)
  t1096 = extract<47:40>(v11534)
  t1097 = extract<39:32>(v11534)
  t1098 = extract<31:24>(v11534)
  t1099 = extract<23:16>(v11534)
  t1100 = extract<15:8>(v11534)
  t1101 = extract<63:56>(v11678)
  t1102 = extract<55:48>(v11678)
  t1103 = extract<47:40>(v11678)
  t1104 = extract<39:32>(v11678)
  t1105 = extract<31:24>(v11678)
  t1106 = extract<23:16>(v11678)
  t1107 = extract<15:8>(v11678)
  t1108 = extract<63:56>(v11707)
  t1109 = extract<55:48>(v11707)
  t1110 = extract<47:40>(v11707)
  t1111 = extract<39:32>(v11707)
  t1112 = extract<31:24>(v11707)
  t1113 = extract<23:16>(v11707)
  t1114 = extract<15:8>(v11707)
  t1115 = concat(v11463, v11464, v11465, v11466, v11467, v11468, v11469, v11470, v11452, v11453, v11454, v11455, v11456, v11457, v11458, v11459)
  t1116 = extract<63:56>(v11980)
  t1117 = extract<55:48>(v11980)
  t1118 = extract<47:40>(v11980)
  t1119 = extract<39:32>(v11980)
  t1120 = extract<31:24>(v11980)
  t1121 = extract<23:16>(v11980)
  t1122 = extract<15:8>(v11980)
  t1123 = extract<63:56>(v11984)
  t1124 = extract<55:48>(v11984)
  t1125 = extract<47:40>(v11984)
  t1126 = extract<39:32>(v11984)
  t1127 = extract<31:24>(v11984)
  t1128 = extract<23:16>(v11984)
  t1129 = extract<15:8>(v11984)
  t1130 = extract<63:56>(v12004)
  t1131 = extract<55:48>(v12004)
  t1132 = extract<47:40>(v12004)
  t1133 = extract<39:32>(v12004)
  t1134 = extract<31:24>(v12004)
  t1135 = extract<23:16>(v12004)
  t1136 = extract<15:8>(v12004)
  t1137 = extract<63:56>(v12000)
  t1138 = extract<55:48>(v12000)
  t1139 = extract<47:40>(v12000)
  t1140 = extract<39:32>(v12000)
  t1141 = extract<31:24>(v12000)
  t1142 = extract<23:16>(v12000)
  t1143 = extract<15:8>(v12000)
  t1144 = extract<63:56>(v11958)
  t1145 = extract<55:48>(v11958)
  t1146 = extract<47:40>(v11958)
  t1147 = extract<39:32>(v11958)
  t1148 = extract<31:24>(v11958)
  t1149 = extract<23:16>(v11958)
  t1150 = extract<15:8>(v11958)
  t1151 = extract<63:56>(v12015)
  t1152 = extract<55:48>(v12015)
  t1153 = extract<47:40>(v12015)
  t1154 = extract<39:32>(v12015)
  t1155 = extract<31:24>(v12015)
  t1156 = extract<23:16>(v12015)
  t1157 = extract<15:8>(v12015)
  t1158 = extract<63:56>(v11992)
  t1159 = extract<55:48>(v11992)
  t1160 = extract<47:40>(v11992)
  t1161 = extract<39:32>(v11992)
  t1162 = extract<31:24>(v11992)
  t1163 = extract<23:16>(v11992)
  t1164 = extract<15:8>(v11992)
  t1165 = extract<63:56>(v12143)
  t1166 = extract<55:48>(v12143)
  t1167 = extract<47:40>(v12143)
  t1168 = extract<39:32>(v12143)
  t1169 = extract<31:24>(v12143)
  t1170 = extract<23:16>(v12143)
  t1171 = extract<15:8>(v12143)
  t1172 = extract<7:0>(v12354)
  t1173 = (0x2 * extract<7:0>(v12354))
  t1174 = (0x3 * extract<7:0>(v12354))
  t1175 = (0x4 * extract<7:0>(v12354))
  t1176 = (0x5 * extract<7:0>(v12354))
  t1177 = (0x6 * extract<7:0>(v12354))
  t1178 = (0x7 * extract<7:0>(v12354))
  t1179 = (0x8 * extract<7:0>(v12354))
  t1180 = (0x9 * extract<7:0>(v12354))
  t1181 = (0xa * extract<7:0>(v12354))
  t1182 = (0xb * extract<7:0>(v12354))
  t1183 = (0xc * extract<7:0>(v12354))
  t1184 = (0xd * extract<7:0>(v12354))
  t1185 = (0xe * extract<7:0>(v12354))
  t1186 = (0xf * extract<7:0>(v12354))
  t1187 = (0x10 * extract<7:0>(v12354))
  t1188 = (0x11 * extract<7:0>(v12354))
  t1189 = (0x12 * extract<7:0>(v12354))
  t1190 = (0x13 * extract<7:0>(v12354))
  t1191 = (0x14 * extract<7:0>(v12354))
  t1192 = (0x15 * extract<7:0>(v12354))
  t1193 = (0x16 * extract<7:0>(v12354))
  t1194 = (0x17 * extract<7:0>(v12354))
  t1195 = (0x18 * extract<7:0>(v12354))
  t1196 = (0x19 * extract<7:0>(v12354))
  t1197 = (0x1a * extract<7:0>(v12354))
  t1198 = (0x1b * extract<7:0>(v12354))
  t1199 = (0x1c * extract<7:0>(v12354))
  t1200 = (0x1d * extract<7:0>(v12354))
  t1201 = (0x1e * extract<7:0>(v12354))
  t1202 = (0x1f * extract<7:0>(v12354))
  t1203 = (0x20 * extract<7:0>(v12354))
  t1204 = (0x21 * extract<7:0>(v12354))
  t1205 = (0x22 * extract<7:0>(v12354))
  t1206 = (0x23 * extract<7:0>(v12354))
  t1207 = (0x24 * extract<7:0>(v12354))
  t1208 = (0x25 * extract<7:0>(v12354))
  t1209 = (0x26 * extract<7:0>(v12354))
  t1210 = (0x27 * extract<7:0>(v12354))
  t1211 = (0x28 * extract<7:0>(v12354))
  t1212 = (0x29 * extract<7:0>(v12354))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f0db86: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1801acb58: mov rbp, rsp
    rbp = v2770;

    // 0x1801acb62: mov r14, r12
    r14 = v2673;

    // 0x1801acb65: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1801acba0: mov r13, qword ptr [r14 + 0x170]
    r13 = v2411;

    // 0x1801acc13: xor rcx, qword ptr [r14 + 0x178]
    rcx = t1;

    // 0x1801acc28: mov r10, r13
    r10 = v2847;

    // 0x1801acc2b: xor r10, r9
    r10 = v2971;

    // 0x1801acc32: mov rcx, r10
    rcx = v2982;

    // 0x1801acc39: mov rax, r10
    rax = v2982;

    // 0x1801acc43: add rdi, rsi
    rdi = v2900;

    // 0x1801acc5b: mov r9, r13
    r9 = v2847;

    // 0x1801acc5e: xor r9, rsi
    r9 = v3041;

    // 0x1801acc65: mov rcx, r9
    rcx = v3052;

    // 0x1801acc6c: mov r10, r9
    r10 = v3052;

    // 0x1801acc97: mov r10, r13
    r10 = v2847;

    // 0x1801acc9a: xor r10, rsi
    r10 = v3108;

    // 0x1801acca1: mov rcx, r10
    rcx = v3119;

    // 0x1801acca8: mov r11, r10
    r11 = v3119;

    // 0x1801accdc: mov r10, r13
    r10 = v2847;

    // 0x1801accdf: xor r10, r9
    r10 = v3191;

    // 0x1801acce6: mov rcx, r10
    rcx = v3202;

    // 0x1801acced: mov r11, r10
    r11 = v3202;

    // 0x1801acd15: mov rdi, r9
    rdi = v3266;

    // 0x1801acd22: mov r11, r13
    r11 = v2847;

    // 0x1801acd25: xor r11, r10
    r11 = v3270;

    // 0x1801acd2c: mov rcx, r11
    rcx = v3281;

    // 0x1801acd33: mov r9, r11
    r9 = v3281;

    // 0x1801acd54: mov r10, r13
    r10 = v2847;

    // 0x1801acd57: xor r10, rsi
    r10 = v3339;

    // 0x1801acd5e: mov rcx, r10
    rcx = v3350;

    // 0x1801acd65: mov r11, r10
    r11 = v3350;

    // 0x1801acd79: mov rbx, r11
    rbx = v3386;

    // 0x1801acd93: mov r10, r13
    r10 = v2847;

    // 0x1801acd96: xor r10, r9
    r10 = v3408;

    // 0x1801acd9d: mov rcx, r10
    rcx = v3419;

    // 0x1801acda4: mov r11, r10
    r11 = v3419;

    // 0x1801acdb8: mov rdi, rbx
    rdi = v3397;

    // 0x1801acddc: mov r9, r13
    r9 = v2847;

    // 0x1801acddf: xor r9, rsi
    r9 = v3497;

    // 0x1801acde6: mov rcx, r9
    rcx = v3508;

    // 0x1801acded: mov r10, r9
    r10 = v3508;

    // 0x1801ace34: mov rcx, qword ptr [r14 + 0x38]
    rcx = v2050;

    // 0x1801ace42: mov r9, rcx
    r9 = v3615;

    // 0x1801ace45: mov r11, rcx
    r11 = v3615;

    // 0x1801ace48: xor r9, rsi
    r9 = t2;

    // 0x1801ace4b: imul r9, rsi
    r9 = t3;

    // 0x1801ace4f: mov rcx, r9
    rcx = v3630;

    // 0x1801ace52: shr rcx, 0x3c
    rcx = t4;

    // 0x1801ace56: mov r10, r9
    r10 = v3630;

    // 0x1801ace59: shr r10, 0x20
    r10 = t5;

    // 0x1801ace5d: shr r10, cl
    r10 = t6;

    // 0x1801ace60: xor r10, r9
    r10 = t7;

    // 0x1801ace63: mov r15, r10
    r15 = v3659;

    // 0x1801ace70: mov rbx, r11
    rbx = v3621;

    // 0x1801ace73: xor rbx, r10
    rbx = t8;

    // 0x1801ace76: imul rbx, r10
    rbx = t9;

    // 0x1801ace7a: mov rcx, rbx
    rcx = v3679;

    // 0x1801ace7d: shr rcx, 0x3c
    rcx = t10;

    // 0x1801ace81: mov r9, rbx
    r9 = v3679;

    // 0x1801ace84: shr r9, 0x20
    r9 = t11;

    // 0x1801ace88: shr r9, cl
    r9 = t12;

    // 0x1801ace8b: imul r15, rsi
    r15 = t13;

    // 0x1801ace8f: xor r9, rbx
    r9 = t14;

    // 0x1801ace92: imul r9, r10
    r9 = t15;

    // 0x1801ace96: xor r9, r15
    r9 = t16;

    // 0x1801acea3: mov r10, r11
    r10 = v3621;

    // 0x1801aceaa: xor r10, rsi
    r10 = t17;

    // 0x1801acead: imul r10, rsi
    r10 = t18;

    // 0x1801aceb1: mov rcx, r10
    rcx = v3752;

    // 0x1801aceb4: shr rcx, 0x3c
    rcx = t19;

    // 0x1801aceb8: mov rbx, r10
    rbx = v3752;

    // 0x1801acebb: shr rbx, 0x20
    rbx = t20;

    // 0x1801acebf: shr rbx, cl
    rbx = t21;

    // 0x1801acecc: xor rcx, r9
    rcx = t22;

    // 0x1801acecf: xor rbx, r10
    rbx = t23;

    // 0x1801aced2: imul rbx, rsi
    rbx = t24;

    // 0x1801aced6: xor rbx, r15
    rbx = t25;

    // 0x1801acee7: xor rsi, rbx
    rsi = t26;

    // 0x1801aceea: or rsi, rcx
    rsi = t27;

    // 0x1801acef7: mov r10, r11
    r10 = v3621;

    // 0x1801acefa: xor r10, r9
    r10 = t28;

    // 0x1801acefd: imul r10, r9
    r10 = t29;

    // 0x1801acf01: mov rcx, r10
    rcx = v3846;

    // 0x1801acf04: shr rcx, 0x3c
    rcx = t30;

    // 0x1801acf08: mov rbx, r10
    rbx = v3846;

    // 0x1801acf0b: shr rbx, 0x20
    rbx = t31;

    // 0x1801acf0f: shr rbx, cl
    rbx = t32;

    // 0x1801acf12: xor rbx, r10
    rbx = t33;

    // 0x1801acf15: imul rbx, r9
    rbx = t34;

    // 0x1801acf19: xor rbx, r15
    rbx = t35;

    // 0x1801acf26: xor r9, rbx
    r9 = t36;

    // 0x1801acf30: or r9, rsi
    r9 = t37;

    // 0x1801acf33: sete bl
    rbx = t38;

    // 0x1801acf49: or r8, qword ptr [rbp - 8]
    r8 = v2822;

    // 0x1801acf54: or rdx, rcx
    rdx = v3965;

    // 0x1801acf6b: mov r15, r14
    r15 = v2792;

    // 0x1801acf6e: mov rsi, qword ptr [r14 + 0xa0]
    rsi = v2055;

    // 0x1801acf79: shr rsi, cl
    rsi = t39;

    // 0x1801acf7c: or r8, rdi
    r8 = v3958;

    // 0x1801acf7f: or r8, rdx
    r8 = v4046;

    // 0x1801acf8c: imul rdx, r8
    rdx = v4060;

    // 0x1801acf9a: mov r10, r13
    r10 = v2847;

    // 0x1801acf9d: xor r10, r9
    r10 = v4066;

    // 0x1801acfa4: mov rcx, r10
    rcx = v4077;

    // 0x1801acfab: mov rbx, r10
    rbx = v4077;

    // 0x1801acfc2: mov r11, rcx
    r11 = v4108;

    // 0x1801acfd6: mov r10, r13
    r10 = v2847;

    // 0x1801acfd9: xor r10, r9
    r10 = v4129;

    // 0x1801acfe0: mov rcx, r10
    rcx = v4140;

    // 0x1801acfe7: mov rdx, r10
    rdx = v4140;

    // 0x1801acff4: mov rdi, rbx
    rdi = v4169;

    // 0x1801ad00f: mov r10, r13
    r10 = v2847;

    // 0x1801ad012: xor r10, r9
    r10 = v4200;

    // 0x1801ad019: mov rcx, r10
    rcx = v4211;

    // 0x1801ad020: mov rax, r10
    rax = v4211;

    // 0x1801ad04b: mov r9, r13
    r9 = v2847;

    // 0x1801ad04e: xor r9, rdx
    r9 = v4267;

    // 0x1801ad055: mov rcx, r9
    rcx = v4278;

    // 0x1801ad05c: mov rbx, r9
    rbx = v4278;

    // 0x1801ad07d: mov r14, qword ptr [rbp - 0x28]
    r14 = v3310;

    // 0x1801ad081: mov r9, r14
    r9 = v4334;

    // 0x1801ad0a4: sub rdx, rsi
    rdx = t40;

    // 0x1801ad0ab: mov rsi, qword ptr [r15 + 0xc8]
    rsi = v2051;

    // 0x1801ad0b2: add rsi, rdx
    rsi = t41;

    // 0x1801ad0bc: imul r11, qword ptr [r15 + 0x120]
    r11 = v2058;

    // 0x1801ad0c4: mov rdx, r15
    rdx = v4024;

    // 0x1801ad0f5: sub r15, r9
    r15 = v4463;

    // 0x1801ad0f8: imul r15, rsi
    r15 = v4465;

    // 0x1801ad10c: mov r14, r13
    r14 = v2847;

    // 0x1801ad10f: xor r14, r10
    r14 = v4486;

    // 0x1801ad116: mov rcx, r14
    rcx = v4497;

    // 0x1801ad11d: mov r12, r14
    r12 = v4497;

    // 0x1801ad124: shr r12, cl
    r12 = v4512;

    // 0x1801ad12e: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x1801ad135: mov rcx, qword ptr [rdx + 8]
    rcx = v2059;

    // 0x1801ad140: mov rcx, qword ptr [rdx + 0x50]
    rcx = v2234;

    // 0x1801ad14b: mov rcx, qword ptr [rdx + 0x78]
    rcx = v2048;

    // 0x1801ad156: mov rcx, qword ptr [rdx + 0x80]
    rcx = v2049;

    // 0x1801ad164: mov rcx, qword ptr [rdx + 0xb8]
    rcx = v2054;

    // 0x1801ad172: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v2247;

    // 0x1801ad18a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2953;

    // 0x1801ad18e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3011;

    // 0x1801ad1ce: mov r10, r13
    r10 = v2847;

    // 0x1801ad1d1: xor r10, rdi
    r10 = v4706;

    // 0x1801ad1d8: mov rcx, r10
    rcx = v4717;

    // 0x1801ad1df: mov rbx, r10
    rbx = v4717;

    // 0x1801ad1f3: add r15, r9
    r15 = v4473;

    // 0x1801ad210: imul rcx, r8
    rcx = v4790;

    // 0x1801ad237: xor r13, rsi
    r13 = v4838;

    // 0x1801ad23e: mov rcx, r13
    rcx = v4847;

    // 0x1801ad245: mov r11, r13
    r11 = v4847;

    // 0x1801ad253: add rax, r15
    rax = v4764;

    // 0x1801ad264: mov r15, qword ptr [rbp - 0x90]
    r15 = v2794;

    // 0x1801ad286: mov rcx, r11
    rcx = v4899;

    // 0x1801ad28c: sub rcx, rdx
    rcx = v4946;

    // 0x1801ad2a5: add rsi, rax
    rsi = v4880;

    // 0x1801ad2bf: mov r13, qword ptr [rbp - 0x10]
    r13 = v3621;

    // 0x1801ad2c3: mov r14, r13
    r14 = v4998;

    // 0x1801ad2c6: xor r14, rbx
    r14 = t42;

    // 0x1801ad2c9: imul r14, rbx
    r14 = t43;

    // 0x1801ad2cd: mov rcx, r14
    rcx = v5009;

    // 0x1801ad2d0: shr rcx, 0x3c
    rcx = t44;

    // 0x1801ad2d4: mov r8, r14
    r8 = v5009;

    // 0x1801ad2d7: shr r8, 0x20
    r8 = t45;

    // 0x1801ad2db: shr r8, cl
    r8 = t46;

    // 0x1801ad2e3: xor r8, r14
    r8 = t47;

    // 0x1801ad2e6: imul r8, rbx
    r8 = t48;

    // 0x1801ad2ea: xor r8, qword ptr [rbp - 0x48]
    r8 = t49;

    // 0x1801ad2f8: add rcx, r8
    rcx = t50;

    // 0x1801ad2ff: sub r8, rax
    r8 = t51;

    // 0x1801ad302: sub r8, rdx
    r8 = v5081;

    // 0x1801ad305: sub r8, rdi
    r8 = v5089;

    // 0x1801ad308: sub r8, r9
    r8 = v5097;

    // 0x1801ad315: add rax, r8
    rax = t52;

    // 0x1801ad31c: add rsi, r9
    rsi = v5123;

    // 0x1801ad331: add rcx, rax
    rcx = v5141;

    // 0x1801ad338: mov rcx, r15
    rcx = v4908;

    // 0x1801ad349: and esi, dword ptr [rbp - 0x78]
    rsi = t53;

    // 0x1801ad34c: mov r14, qword ptr [rbp - 0x28]
    r14 = v3310;

    // 0x1801ad350: mov rax, r14
    rax = v5199;

    // 0x1801ad3b8: imul rax, r13
    rax = t54;

    // 0x1801ad3c2: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4615;

    // 0x1801ad3c9: and r9, rbx
    r9 = t55;

    // 0x1801ad3cc: shr rbx, cl
    rbx = t56;

    // 0x1801ad3cf: sub r8, rsi
    r8 = t57;

    // 0x1801ad3d2: lea rdx, [r8 + r13]
    rdx = t58;

    // 0x1801ad3d6: add rbx, r8
    rbx = t59;

    // 0x1801ad3d9: add rax, r8
    rax = t60;

    // 0x1801ad3dc: add rdi, rsi
    rdi = v5192;

    // 0x1801ad3df: mov r10, qword ptr [rbp - 0x58]
    r10 = v4445;

    // 0x1801ad3e3: imul rbx, r10
    rbx = v5314;

    // 0x1801ad3e7: sub rdx, rbx
    rdx = t61;

    // 0x1801ad3ea: sub rax, rbx
    rax = t62;

    // 0x1801ad3ed: add rdi, rbx
    rdi = t63;

    // 0x1801ad3f0: mov r13, r10
    r13 = v5338;

    // 0x1801ad3f3: or r13, r14
    r13 = v5368;

    // 0x1801ad404: mov r12, qword ptr [rbp - 0x60]
    r12 = v3578;

    // 0x1801ad408: or r13, r12
    r13 = v5370;

    // 0x1801ad40b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4688;

    // 0x1801ad40f: or r13, rsi
    r13 = v5385;

    // 0x1801ad412: mov r14, r12
    r14 = v5383;

    // 0x1801ad415: or r14, rsi
    r14 = v5392;

    // 0x1801ad426: add rcx, r8
    rcx = v5421;

    // 0x1801ad429: imul rcx, r10
    rcx = v5423;

    // 0x1801ad431: mov r14, r10
    r14 = v5338;

    // 0x1801ad44c: or rsi, qword ptr [rbp - 0x18]
    rsi = v4927;

    // 0x1801ad450: mov rcx, rdx
    rcx = v5344;

    // 0x1801ad457: sub rax, rcx
    rax = v5352;

    // 0x1801ad45a: sub rdx, rcx
    rdx = v5344;

    // 0x1801ad45d: add rdi, rcx
    rdi = v5360;

    // 0x1801ad464: sub rdx, rax
    rdx = v5502;

    // 0x1801ad467: add rdi, rax
    rdi = v5510;

    // 0x1801ad46a: mov r10, qword ptr [rbp - 0x70]
    r10 = v3978;

    // 0x1801ad472: add rdi, rdx
    rdi = v5530;

    // 0x1801ad475: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4414;

    // 0x1801ad47c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5153;

    // 0x1801ad487: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4550;

    // 0x1801ad48e: mov rax, qword ptr [rbp - 0xa8]
    rax = v4602;

    // 0x1801ad495: sub rdi, rax
    rdi = t64;

    // 0x1801ad498: imul rdi, r14
    rdi = v5582;

    // 0x1801ad49c: add rdi, rax
    rdi = t65;

    // 0x1801ad4a9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4576;

    // 0x1801ad4b0: imul rax, rcx
    rax = t66;

    // 0x1801ad4b4: sub rcx, rdi
    rcx = t67;

    // 0x1801ad4b7: mov rdx, rsi
    rdx = v5481;

    // 0x1801ad4be: sub rax, rdi
    rax = t68;

    // 0x1801ad4c1: add rdi, rdx
    rdi = v5594;

    // 0x1801ad4c4: sub rax, rdx
    rax = v5624;

    // 0x1801ad4c7: sub rcx, rdx
    rcx = v5610;

    // 0x1801ad4ce: add rdi, rax
    rdi = v5632;

    // 0x1801ad4d1: sub rcx, rax
    rcx = v5648;

    // 0x1801ad4d8: add rcx, rdi
    rcx = v5660;

    // 0x1801ad4e9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5240;

    // 0x1801ad4f8: add rax, rdx
    rax = v5701;

    // 0x1801ad508: add r9, rdx
    r9 = t69;

    // 0x1801ad50b: imul r9, r14
    r9 = v5733;

    // 0x1801ad519: mov r14, qword ptr [rbp - 0xc0]
    r14 = v4589;

    // 0x1801ad520: imul rdi, r14
    rdi = t70;

    // 0x1801ad524: sub r14, rax
    r14 = t71;

    // 0x1801ad527: sub r14, r9
    r14 = t72;

    // 0x1801ad534: add r14, rcx
    r14 = t73;

    // 0x1801ad537: add rdi, rdx
    rdi = t74;

    // 0x1801ad53a: sub rdi, r9
    rdi = t75;

    // 0x1801ad53d: add r9, rax
    r9 = t76;

    // 0x1801ad544: sub rdi, rsi
    rdi = v5787;

    // 0x1801ad547: sub r14, rsi
    r14 = v5771;

    // 0x1801ad54a: add r9, rsi
    r9 = v5795;

    // 0x1801ad551: sub r14, rdi
    r14 = v5815;

    // 0x1801ad554: add r9, rdi
    r9 = v5823;

    // 0x1801ad561: add rax, r9
    rax = t77;

    // 0x1801ad568: add rax, r14
    rax = v5853;

    // 0x1801ad572: mov r14, rbx
    r14 = v5552;

    // 0x1801ad57f: mov rax, qword ptr [rbp - 0xc8]
    rax = v4169;

    // 0x1801ad589: mov r9, qword ptr [rbp - 0x18]
    r9 = v4927;

    // 0x1801ad591: add rsi, rax
    rsi = v5888;

    // 0x1801ad5ab: mov rax, qword ptr [rbp - 8]
    rax = v4537;

    // 0x1801ad5af: add rax, rdi
    rax = v5942;

    // 0x1801ad5c2: mov rax, qword ptr [rbp - 0x28]
    rax = v3310;

    // 0x1801ad5d4: sub r8, qword ptr [rbp - 0x10]
    r8 = v5448;

    // 0x1801ad5e9: mov r11, r9
    r11 = v5898;

    // 0x1801ad5ec: sub r8, rcx
    r8 = v5978;

    // 0x1801ad5f6: sub r8, rdx
    r8 = v6002;

    // 0x1801ad606: mov r8, qword ptr [rbp - 0x70]
    r8 = v3978;

    // 0x1801ad612: or r8, r11
    r8 = v6000;

    // 0x1801ad615: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4039;

    // 0x1801ad61c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4026;

    // 0x1801ad620: sub rbx, r15
    rbx = t78;

    // 0x1801ad623: or r13, r8
    r13 = v5394;

    // 0x1801ad626: imul r13, rbx
    r13 = v6061;

    // 0x1801ad62a: add r13, r15
    r13 = t79;

    // 0x1801ad62d: mov rbx, r14
    rbx = v5884;

    // 0x1801ad649: mov r14, qword ptr [rbp - 0x68]
    r14 = v4370;

    // 0x1801ad64d: imul r14, qword ptr [rbp - 0x58]
    r14 = v6107;

    // 0x1801ad652: mov r12, qword ptr [rbp - 0x30]
    r12 = v5403;

    // 0x1801ad656: or r12, r8
    r12 = v6050;

    // 0x1801ad659: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4391;

    // 0x1801ad660: sub r8, r14
    r8 = t80;

    // 0x1801ad667: add r11, r15
    r11 = v6057;

    // 0x1801ad66a: add r11, r14
    r11 = t81;

    // 0x1801ad66d: add r11, r8
    r11 = v6144;

    // 0x1801ad677: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4410;

    // 0x1801ad685: mov r8, qword ptr [rbp - 0x40]
    r8 = v4823;

    // 0x1801ad690: mov r8, qword ptr [rbp - 8]
    r8 = v4537;

    // 0x1801ad697: add rsi, rdi
    rsi = v6199;

    // 0x1801ad6a7: add rdi, r10
    rdi = v6217;

    // 0x1801ad6b1: mov r10, qword ptr [rbp - 0x50]
    r10 = v5062;

    // 0x1801ad6ba: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v4563;

    // 0x1801ad6d1: add rsi, r10
    rsi = v6262;

    // 0x1801ad6db: add rax, rdi
    rax = v6250;

    // 0x1801ad6e2: add rax, qword ptr [rbp - 0x10]
    rax = v6297;

    // 0x1801ad6e6: add rax, rcx
    rax = v6305;

    // 0x1801ad6e9: add rax, rdx
    rax = v6313;

    // 0x1801ad6ec: add rax, r9
    rax = v6321;

    // 0x1801ad700: mov r12, rbx
    r12 = v6088;

    // 0x1801ad70a: pop rbp
    rbp = v2057;

    // 0x18039b3a3: mov rsp, r12
    rsp = v6355;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5544;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5680;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5865;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6080;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6152;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6171;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6184;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800117ed: mov rsi, r9
    rsi = v6411;

    // 0x1800117f0: mov rbx, r8
    rbx = v6389;

    // 0x1800117f3: mov rdi, rcx
    rdi = v6397;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v4630;

    // 0x18001181c: mov r15, rax
    r15 = v6547;

    // 0x18001181f: imul r15, r11
    r15 = t82;

    // 0x180011823: mov r8, r15
    r8 = v6557;

    // 0x180011826: shr r8, 0x20
    r8 = t83;

    // 0x18001182a: mov rcx, r15
    rcx = v6557;

    // 0x18001182d: shr rcx, 0x3c
    rcx = t84;

    // 0x180011831: shr r8, cl
    r8 = t85;

    // 0x180011848: xor r8, r15
    r8 = t86;

    // 0x18001184b: imul r8, r11
    r8 = t87;

    // 0x18001184f: xor r8, rax
    r8 = t88;

    // 0x180011852: shl rbx, 0x34
    rbx = t89;

    // 0x180011856: or rbx, rdx
    rbx = t90;

    // 0x180011863: imul rdx, r8
    rdx = t91;

    // 0x180011871: xor r11, rdx
    r11 = t92;

    // 0x18001187d: imul rcx, r8
    rcx = t93;

    // 0x180011881: xor rcx, r10
    rcx = t94;

    // 0x180011888: imul r8d, r14d
    r8 = t95;

    // 0x18001188c: xor r9d, r8d
    r9 = t96;

    // 0x18001188f: mov r8, rsi
    r8 = v6541;

    // 0x180011892: mov ecx, r9d
    rcx = t96;

    // 0x180011895: shl r8, cl
    r8 = t97;

    // 0x180011898: mov rcx, rbx
    rcx = v6615;

    // 0x18001189b: mov rdx, rdi
    rdx = v6545;

    // 0x180291f30: mov rax, rcx
    rax = v6703;

    // 0x180011976: pop rbx
    rbx = v6417;

    // 0x180011977: pop rdi
    rdi = v6383;

    // 0x180011978: pop rsi
    rsi = v6425;

    // 0x180011979: pop r12
    r12 = v6419;

    // 0x18001197b: pop r14
    r14 = v6409;

    // 0x18001197d: pop r15
    r15 = v6405;

    // 0x180390143: pop rax
    rax = v6719;

    // 0x18039025e: pop rbx
    rbx = v6760;

    // 0x18039025f: pop rax
    rax = v6843;

    // 0x1803901b4: pop rax
    rax = v6970;

    // 0x18096ab54: mov rax, qword ptr [r12]
    rax = v7397;

    // 0x1805ca38f: mov rbp, rsp
    rbp = v7490;

    // 0x1805ca399: mov r11, qword ptr [r12 + 0xf0]
    r11 = v6967;

    // 0x1805ca3a8: sub rax, r11
    rax = t98;

    // 0x1805ca3ab: mov r14, qword ptr [r12 + 0x198]
    r14 = v7451;

    // 0x1805ca3d7: mov r15, rsi
    r15 = v7557;

    // 0x1805ca3f0: mov r13, r12
    r13 = v7393;

    // 0x1805ca3f3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7131;

    // 0x1805ca408: setb bl
    rbx = t99;

    // 0x1805ca418: mov rdi, rsi
    rdi = v7589;

    // 0x1805ca41b: mov r10, rsi
    r10 = v7589;

    // 0x1805ca41e: xor rdi, rdx
    rdi = t100;

    // 0x1805ca421: imul rdi, rdx
    rdi = t101;

    // 0x1805ca425: mov rcx, rdi
    rcx = v7620;

    // 0x1805ca428: shr rcx, 0x3c
    rcx = t102;

    // 0x1805ca42c: mov rsi, rdi
    rsi = v7620;

    // 0x1805ca42f: shr rsi, 0x20
    rsi = t103;

    // 0x1805ca433: shr rsi, cl
    rsi = t104;

    // 0x1805ca440: mov r9, r10
    r9 = v7611;

    // 0x1805ca443: mov r12, r10
    r12 = v7611;

    // 0x1805ca446: xor r9, r8
    r9 = t105;

    // 0x1805ca449: imul r9, r8
    r9 = t106;

    // 0x1805ca44d: mov rcx, r9
    rcx = v7662;

    // 0x1805ca450: shr rcx, 0x3c
    rcx = t107;

    // 0x1805ca454: mov r10, r9
    r10 = v7662;

    // 0x1805ca457: shr r10, 0x20
    r10 = t108;

    // 0x1805ca45b: shr r10, cl
    r10 = t109;

    // 0x1805ca45e: xor rsi, rdi
    rsi = t110;

    // 0x1805ca461: imul rsi, rdx
    rsi = t111;

    // 0x1805ca465: xor r10, r9
    r10 = t112;

    // 0x1805ca468: imul r10, r8
    r10 = t113;

    // 0x1805ca46c: xor r10, rsi
    r10 = t114;

    // 0x1805ca479: xor rdx, r10
    rdx = t115;

    // 0x1805ca486: mov r10, r12
    r10 = v7653;

    // 0x1805ca490: mov r8, r12
    r8 = v7653;

    // 0x1805ca493: xor r8, rdi
    r8 = t116;

    // 0x1805ca496: imul r8, rdi
    r8 = t117;

    // 0x1805ca49a: mov rcx, r8
    rcx = v7753;

    // 0x1805ca49d: shr rcx, 0x3c
    rcx = t118;

    // 0x1805ca4a1: mov r9, r8
    r9 = v7753;

    // 0x1805ca4a4: shr r9, 0x20
    r9 = t119;

    // 0x1805ca4a8: shr r9, cl
    r9 = t120;

    // 0x1805ca4ab: xor r9, r8
    r9 = t121;

    // 0x1805ca4ae: imul r9, rdi
    r9 = t122;

    // 0x1805ca4b2: xor r9, rsi
    r9 = t123;

    // 0x1805ca4bf: xor rcx, r9
    rcx = t124;

    // 0x1805ca4c2: or bl, r15b
    rbx = t99;

    // 0x1805ca4c5: mov r12, r15
    r12 = v7559;

    // 0x1805ca4d2: mov r9, rdi
    r9 = v7829;

    // 0x1805ca4db: or rcx, rdx
    rcx = t125;

    // 0x1805ca4de: sete bl
    rbx = t126;

    // 0x1805ca4eb: mov r8, r10
    r8 = v7731;

    // 0x1805ca4ee: xor r8, rdx
    r8 = t127;

    // 0x1805ca4f1: imul r8, rdx
    r8 = t128;

    // 0x1805ca4f5: mov rcx, r8
    rcx = v7864;

    // 0x1805ca4f8: shr rcx, 0x3c
    rcx = t129;

    // 0x1805ca4fc: mov r10, r8
    r10 = v7864;

    // 0x1805ca4ff: shr r10, 0x20
    r10 = t130;

    // 0x1805ca503: shr r10, cl
    r10 = t131;

    // 0x1805ca506: xor r10, r8
    r10 = t132;

    // 0x1805ca509: imul r10, rdx
    r10 = t133;

    // 0x1805ca50d: xor r10, rsi
    r10 = t134;

    // 0x1805ca522: sete cl
    rcx = t135;

    // 0x1805ca525: and ecx, ebx
    rcx = t136;

    // 0x1805ca538: imul rcx, rdx
    rcx = t137;

    // 0x1805ca543: add rcx, qword ptr [r13 + 0x50]
    rcx = t138;

    // 0x1805ca54e: mov rcx, qword ptr [r13]
    rcx = v7430;

    // 0x1805ca559: mov rdx, qword ptr [r13 + 8]
    rdx = v6763;

    // 0x1805ca55d: mov rcx, qword ptr [r13 + 0x38]
    rcx = v6696;

    // 0x1805ca565: mov rcx, qword ptr [r13 + 0x78]
    rcx = v6703;

    // 0x1805ca56d: mov rcx, qword ptr [r13 + 0x80]
    rcx = v6705;

    // 0x1805ca57b: mov rbx, qword ptr [r13 + 0xa0]
    rbx = v6775;

    // 0x1805ca582: mov r8, qword ptr [r13 + 0xc0]
    r8 = v7118;

    // 0x1805ca589: mov rcx, qword ptr [r13 + 0xf8]
    rcx = v6769;

    // 0x1805ca590: mov r15, qword ptr [r13 + 0x120]
    r15 = v6766;

    // 0x1805ca59b: mov r10, qword ptr [r13 + 0x138]
    r10 = v6429;

    // 0x1805ca5c5: mov r10, qword ptr [r13 + 0x178]
    r10 = v6439;

    // 0x1805ca609: sub rax, r9
    rax = t139;

    // 0x1805ca616: add r10, rax
    r10 = t140;

    // 0x1805ca61d: add r9, r11
    r9 = t141;

    // 0x1805ca620: add r9, r10
    r9 = v8175;

    // 0x1805ca62d: movdqu xmm1, xmmword ptr [rax + r9]
    zmm1 = t142;

    // 0x1805ca647: mov r9, r13
    r9 = v8205;

    // 0x1805ca64d: mov r10, r9
    r10 = v8209;

    // 0x1805ca667: add rax, r11
    rax = v8241;

    // 0x1805ca69e: add rax, r10
    rax = v8309;

    // 0x1805ca6d5: mov rax, rbx
    rax = v8034;

    // 0x1805ca6d8: sub rax, r13
    rax = t143;

    // 0x1805ca6e8: add rdi, rax
    rdi = t144;

    // 0x1805ca6f5: add r8, rdi
    r8 = t145;

    // 0x1805ca700: mov rdi, r10
    rdi = v8377;

    // 0x1805ca71f: add rdi, rax
    rdi = t146;

    // 0x1805ca72c: add rax, rdi
    rax = t147;

    // 0x1805ca7a2: mov r11, r10
    r11 = v8377;

    // 0x1805ca7a9: sub r15, r13
    r15 = t148;

    // 0x1805ca7b0: add r15, r13
    r15 = v8205;

    // 0x1805ca7b7: mov rcx, qword ptr [rdi + r13]
    rcx = v8034;

    // 0x1805ca7bb: lea eax, [rcx + 8]
    rax = t149;

    // 0x1805ca7be: and eax, 0x3fffffff
    rax = t150;

    // 0x1805ca7c3: mov rdi, rcx
    rdi = v8667;

    // 0x1805ca7c6: mov r10, rcx
    r10 = v8667;

    // 0x1805ca7cd: shr rdi, 0x1e
    rdi = t151;

    // 0x1805ca7d6: setb cl
    rcx = t152;

    // 0x1805ca7d9: add edi, ecx
    rdi = t153;

    // 0x1805ca7db: mov r8, rdi
    r8 = v8720;

    // 0x1805ca7de: shl r8, 0x1e
    r8 = t154;

    // 0x1805ca7e2: or rax, r8
    rax = t155;

    // 0x1805ca7e5: mov r8, r10
    r8 = v8682;

    // 0x1805ca7e8: shr r8, 0x3c
    r8 = t156;

    // 0x1805ca7f2: sete bl
    rbx = t157;

    // 0x1805ca7f5: and cl, bl
    rcx = t158;

    // 0x1805ca7f7: add cl, r8b
    rcx = t159;

    // 0x1805ca804: and rdi, rax
    rdi = t160;

    // 0x1805ca807: movzx eax, cl
    rax = t161;

    // 0x1805ca80a: shl rax, 0x3c
    rax = t162;

    // 0x1805ca80e: sub rdi, r15
    rdi = t163;

    // 0x1805ca811: add rdi, rax
    rdi = t164;

    // 0x1805ca814: mov r10, rdi
    r10 = v8805;

    // 0x1805ca821: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7653;

    // 0x1805ca828: mov r8, r13
    r8 = v8817;

    // 0x1805ca82b: xor r8, rax
    r8 = t165;

    // 0x1805ca82e: imul r8, rax
    r8 = t166;

    // 0x1805ca832: mov rcx, r8
    rcx = v8828;

    // 0x1805ca835: shr rcx, 0x3c
    rcx = t167;

    // 0x1805ca839: mov rdi, r8
    rdi = v8828;

    // 0x1805ca83c: shr rdi, 0x20
    rdi = t168;

    // 0x1805ca840: shr rdi, cl
    rdi = t169;

    // 0x1805ca843: xor rdi, r8
    rdi = t170;

    // 0x1805ca846: imul rdi, rax
    rdi = t171;

    // 0x1805ca84a: xor rdi, rsi
    rdi = t172;

    // 0x1805ca857: mov r9, rdx
    r9 = v7993;

    // 0x1805ca85a: xor r9, rsi
    r9 = t173;

    // 0x1805ca85d: imul r9, rsi
    r9 = t174;

    // 0x1805ca861: mov rcx, r9
    rcx = v8886;

    // 0x1805ca864: shr rcx, 0x3c
    rcx = t175;

    // 0x1805ca868: mov r8, r9
    r8 = v8886;

    // 0x1805ca86b: shr r8, 0x20
    r8 = t176;

    // 0x1805ca86f: shr r8, cl
    r8 = t177;

    // 0x1805ca87c: add rax, rdi
    rax = t178;

    // 0x1805ca87f: xor r8, r9
    r8 = t179;

    // 0x1805ca882: imul r8, rsi
    r8 = t180;

    // 0x1805ca890: mov r9, rdx
    r9 = v7993;

    // 0x1805ca893: xor r9, rsi
    r9 = t181;

    // 0x1805ca896: imul r9, rsi
    r9 = t182;

    // 0x1805ca89a: mov rcx, r9
    rcx = v8947;

    // 0x1805ca89d: shr rcx, 0x3c
    rcx = t183;

    // 0x1805ca8a1: mov rdi, r9
    rdi = v8947;

    // 0x1805ca8a4: shr rdi, 0x20
    rdi = t184;

    // 0x1805ca8a8: shr rdi, cl
    rdi = t185;

    // 0x1805ca8ab: xor rdi, r9
    rdi = t186;

    // 0x1805ca8ae: imul rdi, rsi
    rdi = t187;

    // 0x1805ca8bd: imul rax, qword ptr [rbp - 0xb8]
    rax = t188;

    // 0x1805ca8c8: mov r11, r14
    r11 = v7524;

    // 0x1805ca8e3: sub rsi, rax
    rsi = t189;

    // 0x1805ca8e6: imul rsi, rcx
    rsi = v9032;

    // 0x1805ca8ea: xor r8, rdi
    r8 = t190;

    // 0x1805ca8fa: sete bl
    rbx = t191;

    // 0x1805ca90a: mov r9, rdx
    r9 = v7993;

    // 0x1805ca90d: xor r9, r8
    r9 = t192;

    // 0x1805ca910: imul r9, r8
    r9 = t193;

    // 0x1805ca914: mov rcx, r9
    rcx = v9078;

    // 0x1805ca917: shr rcx, 0x3c
    rcx = t194;

    // 0x1805ca91b: mov r10, r9
    r10 = v9078;

    // 0x1805ca91e: shr r10, 0x20
    r10 = t195;

    // 0x1805ca922: shr r10, cl
    r10 = t196;

    // 0x1805ca925: xor r10, r9
    r10 = t197;

    // 0x1805ca928: imul r10, r8
    r10 = t198;

    // 0x1805ca92c: xor r10, rdi
    r10 = t199;

    // 0x1805ca93c: sete r14b
    r14 = t200;

    // 0x1805ca94e: mov r9, rdx
    r9 = v7993;

    // 0x1805ca951: xor r9, r8
    r9 = t201;

    // 0x1805ca954: imul r9, r8
    r9 = t202;

    // 0x1805ca958: mov rcx, r9
    rcx = v9152;

    // 0x1805ca95b: shr rcx, 0x3c
    rcx = t203;

    // 0x1805ca95f: mov r10, r9
    r10 = v9152;

    // 0x1805ca962: shr r10, 0x20
    r10 = t204;

    // 0x1805ca966: shr r10, cl
    r10 = t205;

    // 0x1805ca969: xor r10, r9
    r10 = t206;

    // 0x1805ca96c: imul r10, r8
    r10 = t207;

    // 0x1805ca970: xor r10, rdi
    r10 = t208;

    // 0x1805ca980: sete r10b
    r10 = t209;

    // 0x1805ca992: xor rdx, r8
    rdx = t210;

    // 0x1805ca995: imul rdx, r8
    rdx = t211;

    // 0x1805ca999: mov rcx, rdx
    rcx = v9224;

    // 0x1805ca99c: shr rcx, 0x3c
    rcx = t212;

    // 0x1805ca9a0: mov r9, rdx
    r9 = v9224;

    // 0x1805ca9a3: shr r9, 0x20
    r9 = t213;

    // 0x1805ca9a7: shr r9, cl
    r9 = t214;

    // 0x1805ca9aa: xor r9, rdx
    r9 = t215;

    // 0x1805ca9ad: imul r9, r8
    r9 = t216;

    // 0x1805ca9b1: xor r9, rdi
    r9 = t217;

    // 0x1805ca9bb: add rsi, rax
    rsi = t218;

    // 0x1805ca9be: mov rax, r9
    rax = v9264;

    // 0x1805ca9c1: sub rax, rsi
    rax = t219;

    // 0x1805ca9ce: add rcx, rax
    rcx = t220;

    // 0x1805ca9d1: mov eax, r14d
    rax = t221;

    // 0x1805ca9d4: and al, bl
    rax = t222;

    // 0x1805ca9d6: and al, r10b
    rax = t223;

    // 0x1805ca9d9: movzx eax, al
    rax = t224;

    // 0x1805ca9dc: and eax, r15d
    rax = t225;

    // 0x1805ca9e3: imul rcx, rax
    rcx = t226;

    // 0x1805ca9e7: mov r10, rcx
    r10 = v9350;

    // 0x1805ca9f4: mov rdi, r13
    rdi = v8817;

    // 0x1805ca9f7: xor rdi, rdx
    rdi = t227;

    // 0x1805ca9fa: imul rdi, rdx
    rdi = t228;

    // 0x1805ca9fe: mov rcx, rdi
    rcx = v9367;

    // 0x1805caa01: shr rcx, 0x3c
    rcx = t229;

    // 0x1805caa05: mov rax, rdi
    rax = v9367;

    // 0x1805caa08: shr rax, 0x20
    rax = t230;

    // 0x1805caa0c: shr rax, cl
    rax = t231;

    // 0x1805caa0f: add r10, rsi
    r10 = t232;

    // 0x1805caa12: xor rax, rdi
    rax = t233;

    // 0x1805caa15: imul rax, rdx
    rax = t234;

    // 0x1805caa23: mov rsi, r13
    rsi = v8817;

    // 0x1805caa26: xor rsi, rdx
    rsi = t235;

    // 0x1805caa29: imul rsi, rdx
    rsi = t236;

    // 0x1805caa2d: mov rcx, rsi
    rcx = v9426;

    // 0x1805caa30: shr rcx, 0x3c
    rcx = t237;

    // 0x1805caa34: mov rdi, rsi
    rdi = v9426;

    // 0x1805caa37: shr rdi, 0x20
    rdi = t238;

    // 0x1805caa3b: shr rdi, cl
    rdi = t239;

    // 0x1805caa3e: xor rdi, rsi
    rdi = t240;

    // 0x1805caa41: imul rdi, rdx
    rdi = t241;

    // 0x1805caa4c: mov r8, qword ptr [rbp - 0x88]
    r8 = v7559;

    // 0x1805caa60: sub rdx, r10
    rdx = t242;

    // 0x1805caa71: mov r11, rdx
    r11 = v9511;

    // 0x1805caa74: xor rdi, rax
    rdi = t243;

    // 0x1805caa83: xor rdx, rdi
    rdx = t244;

    // 0x1805caa8d: sete cl
    rcx = t245;

    // 0x1805caa90: mov r9, rcx
    r9 = v9551;

    // 0x1805caaa4: mov rsi, r13
    rsi = v8817;

    // 0x1805caaa7: xor rsi, rdx
    rsi = t246;

    // 0x1805caaaa: imul rsi, rdx
    rsi = t247;

    // 0x1805caaae: mov rcx, rsi
    rcx = v9577;

    // 0x1805caab1: shr rcx, 0x3c
    rcx = t248;

    // 0x1805caab5: mov rdi, rsi
    rdi = v9577;

    // 0x1805caab8: shr rdi, 0x20
    rdi = t249;

    // 0x1805caabc: shr rdi, cl
    rdi = t250;

    // 0x1805caabf: xor rdi, rsi
    rdi = t251;

    // 0x1805caac2: imul rdi, rdx
    rdi = t252;

    // 0x1805caac6: xor rdi, rax
    rdi = t253;

    // 0x1805caad3: xor rcx, rdi
    rcx = t254;

    // 0x1805caadd: sete bl
    rbx = t255;

    // 0x1805caaed: mov rsi, r13
    rsi = v8817;

    // 0x1805caaf0: xor rsi, rdx
    rsi = t256;

    // 0x1805caaf3: imul rsi, rdx
    rsi = t257;

    // 0x1805caaf7: mov rcx, rsi
    rcx = v9661;

    // 0x1805caafa: shr rcx, 0x3c
    rcx = t258;

    // 0x1805caafe: mov rdi, rsi
    rdi = v9661;

    // 0x1805cab01: shr rdi, 0x20
    rdi = t259;

    // 0x1805cab05: shr rdi, cl
    rdi = t260;

    // 0x1805cab08: xor rdi, rsi
    rdi = t261;

    // 0x1805cab0b: imul rdi, rdx
    rdi = t262;

    // 0x1805cab0f: and r9b, bl
    r9 = t263;

    // 0x1805cab15: xor rdi, rax
    rdi = t264;

    // 0x1805cab24: xor rdx, rdi
    rdx = t265;

    // 0x1805cab2e: sete cl
    rcx = t266;

    // 0x1805cab31: mov r8d, ecx
    r8 = t267;

    // 0x1805cab41: xor r13, rsi
    r13 = t268;

    // 0x1805cab44: imul r13, rsi
    r13 = t269;

    // 0x1805cab48: mov rcx, r13
    rcx = v9770;

    // 0x1805cab4b: shr rcx, 0x3c
    rcx = t270;

    // 0x1805cab4f: mov rdx, r13
    rdx = v9770;

    // 0x1805cab52: shr rdx, 0x20
    rdx = t271;

    // 0x1805cab56: shr rdx, cl
    rdx = t272;

    // 0x1805cab59: xor rdx, r13
    rdx = t273;

    // 0x1805cab5c: imul rdx, rsi
    rdx = t274;

    // 0x1805cab60: xor rdx, rax
    rdx = t275;

    // 0x1805cab6a: mov rax, rdx
    rax = v9810;

    // 0x1805cab6d: sub rax, r10
    rax = t276;

    // 0x1805cab77: sub rax, r11
    rax = v9830;

    // 0x1805cab7a: mov r15, r11
    r15 = v9515;

    // 0x1805cab8e: add r12, rax
    r12 = t277;

    // 0x1805cab9b: mov r11, qword ptr [rbp - 0x78]
    r11 = v8667;

    // 0x1805cab9f: mov rdi, r11
    rdi = v9882;

    // 0x1805caba2: xor rdi, rdx
    rdi = t278;

    // 0x1805caba5: imul rdi, rdx
    rdi = t279;

    // 0x1805caba9: mov rcx, rdi
    rcx = v9893;

    // 0x1805cabac: shr rcx, 0x3c
    rcx = t280;

    // 0x1805cabb0: mov rsi, rdi
    rsi = v9893;

    // 0x1805cabb3: shr rsi, 0x20
    rsi = t281;

    // 0x1805cabb7: shr rsi, cl
    rsi = t282;

    // 0x1805cabc4: mov rbx, r11
    rbx = v9882;

    // 0x1805cabc7: xor rbx, rax
    rbx = t283;

    // 0x1805cabca: imul rbx, rax
    rbx = t284;

    // 0x1805cabce: mov rcx, rbx
    rcx = v9933;

    // 0x1805cabd1: shr rcx, 0x3c
    rcx = t285;

    // 0x1805cabd5: mov r14, rbx
    r14 = v9933;

    // 0x1805cabd8: shr r14, 0x20
    r14 = t286;

    // 0x1805cabdc: shr r14, cl
    r14 = t287;

    // 0x1805cabdf: xor rsi, rdi
    rsi = t288;

    // 0x1805cabe2: imul rsi, rdx
    rsi = t289;

    // 0x1805cabe6: xor r14, rbx
    r14 = t290;

    // 0x1805cabe9: imul r14, rax
    r14 = t291;

    // 0x1805cabff: mov rax, qword ptr [rbp - 0x58]
    rax = v9008;

    // 0x1805cac05: mov r13, qword ptr [rbp - 0x70]
    r13 = v8377;

    // 0x1805cac10: add r8, r10
    r8 = v9396;

    // 0x1805cac1d: mov r9, r10
    r9 = v10031;

    // 0x1805cac20: sub r9, r8
    r9 = t292;

    // 0x1805cac2e: xor r14, rsi
    r14 = t293;

    // 0x1805cac3e: sete dl
    rdx = t294;

    // 0x1805cac4e: mov rbx, r11
    rbx = v9882;

    // 0x1805cac51: xor rbx, rax
    rbx = t295;

    // 0x1805cac54: imul rbx, rax
    rbx = t296;

    // 0x1805cac58: mov rcx, rbx
    rcx = v10094;

    // 0x1805cac5b: shr rcx, 0x3c
    rcx = t297;

    // 0x1805cac5f: mov r14, rbx
    r14 = v10094;

    // 0x1805cac62: shr r14, 0x20
    r14 = t298;

    // 0x1805cac66: shr r14, cl
    r14 = t299;

    // 0x1805cac69: xor r14, rbx
    r14 = t300;

    // 0x1805cac6c: imul r14, rax
    r14 = t301;

    // 0x1805cac70: xor r14, rsi
    r14 = t302;

    // 0x1805cac82: sete al
    rax = t303;

    // 0x1805cac96: mov r14, r11
    r14 = v9882;

    // 0x1805cac99: xor r14, rdi
    r14 = t304;

    // 0x1805cac9c: imul r14, rdi
    r14 = t305;

    // 0x1805caca0: mov rcx, r14
    rcx = v10182;

    // 0x1805caca3: shr rcx, 0x3c
    rcx = t306;

    // 0x1805caca7: mov rbx, r14
    rbx = v10182;

    // 0x1805cacaa: shr rbx, 0x20
    rbx = t307;

    // 0x1805cacae: shr rbx, cl
    rbx = t308;

    // 0x1805cacb1: xor rbx, r14
    rbx = t309;

    // 0x1805cacb4: imul rbx, rdi
    rbx = t310;

    // 0x1805cacb8: mov edi, edx
    rdi = t311;

    // 0x1805cacba: and dil, al
    rdi = t312;

    // 0x1805cacbd: and dil, r13b
    rdi = t313;

    // 0x1805cacc0: xor rbx, rsi
    rbx = t314;

    // 0x1805cacd3: sete r15b
    r15 = t315;

    // 0x1805cace5: xor r11, rbx
    r11 = t316;

    // 0x1805cace8: imul r11, rbx
    r11 = t317;

    // 0x1805cacec: mov rcx, r11
    rcx = v10281;

    // 0x1805cacef: shr rcx, 0x3c
    rcx = t318;

    // 0x1805cacf3: mov rax, r11
    rax = v10281;

    // 0x1805cacf6: shr rax, 0x20
    rax = t319;

    // 0x1805cacfa: shr rax, cl
    rax = t320;

    // 0x1805cacfd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8040;

    // 0x1805cad08: mov r14, qword ptr [rbp - 0x28]
    r14 = v8593;

    // 0x1805cad10: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8574;

    // 0x1805cad14: mov r14, qword ptr [rbp - 0x38]
    r14 = v8608;

    // 0x1805cad1c: xor rax, r11
    rax = t321;

    // 0x1805cad1f: imul rax, rbx
    rax = t322;

    // 0x1805cad23: xor rax, rsi
    rax = t323;

    // 0x1805cad26: sub rax, qword ptr [rbp - 0xc8]
    rax = t324;

    // 0x1805cad2d: sub rax, qword ptr [rbp - 0xd0]
    rax = v10360;

    // 0x1805cad34: sub rax, r12
    rax = v10368;

    // 0x1805cad37: sub rax, r9
    rax = v10376;

    // 0x1805cad44: add rcx, rax
    rcx = t325;

    // 0x1805cad47: add r8, qword ptr [rbp - 0xc0]
    r8 = t326;

    // 0x1805cad4e: add r8, r9
    r8 = v10402;

    // 0x1805cad5b: add rax, r8
    rax = t327;

    // 0x1805cad69: mov r11, rdx
    r11 = v10430;

    // 0x1805cad70: add rax, rcx
    rax = v10420;

    // 0x1805cad73: mov r9, rax
    r9 = v10454;

    // 0x1805cad7a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v9626;

    // 0x1805cad81: or rcx, qword ptr [rbp - 0xe8]
    rcx = t328;

    // 0x1805cad88: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7995;

    // 0x1805cad8c: mov rdi, qword ptr [rbp - 0x118]
    rdi = v8053;

    // 0x1805cad93: sub rsi, rdi
    rsi = t329;

    // 0x1805cad96: mov r12, qword ptr [rbp - 0x58]
    r12 = v9008;

    // 0x1805cada7: or rcx, qword ptr [rbp - 0xd8]
    rcx = t330;

    // 0x1805cadae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8648;

    // 0x1805cadb2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v8987;

    // 0x1805cadb9: mov rcx, qword ptr [r8 + rcx]
    rcx = v10327;

    // 0x1805cadc1: setne cl
    rcx = t331;

    // 0x1805cadc4: or cl, dl
    rcx = t332;

    // 0x1805cadc6: and cl, al
    rcx = t333;

    // 0x1805cadc8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10043;

    // 0x1805cadce: or al, cl
    rax = t334;

    // 0x1805cadd0: movzx ecx, al
    rcx = t335;

    // 0x1805cadd3: or rcx, r11
    rcx = v10573;

    // 0x1805cadda: mov rax, rsi
    rax = v10488;

    // 0x1805caddd: imul rax, rcx
    rax = t336;

    // 0x1805cade1: add rax, rdi
    rax = t337;

    // 0x1805cade4: mov r15, qword ptr [rbp - 0x120]
    r15 = v7587;

    // 0x1805cae0c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8092;

    // 0x1805cae13: xor rcx, r9
    rcx = t338;

    // 0x1805cae16: mov rax, qword ptr [rbp - 0x20]
    rax = v8040;

    // 0x1805cae1a: sub rax, rcx
    rax = t339;

    // 0x1805cae1d: mov r11, qword ptr [rbp - 0x90]
    r11 = v9012;

    // 0x1805cae24: imul rax, r11
    rax = v10661;

    // 0x1805cae28: add rax, rcx
    rax = t340;

    // 0x1805cae2b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8008;

    // 0x1805cae2f: sub rcx, rax
    rcx = t341;

    // 0x1805cae32: mov r8, rax
    r8 = v10675;

    // 0x1805cae35: mov rax, rcx
    rax = v10685;

    // 0x1805cae38: mov rdi, rcx
    rdi = v10685;

    // 0x1805cae3b: mov r14, qword ptr [rbp - 0x80]
    r14 = v9332;

    // 0x1805cae3f: imul rax, r14
    rax = t342;

    // 0x1805cae43: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9986;

    // 0x1805cae4a: or rbx, qword ptr [rbp - 0xa8]
    rbx = v9498;

    // 0x1805cae73: xor r13, r9
    r13 = t343;

    // 0x1805cae7a: mov rcx, r13
    rcx = v10755;

    // 0x1805cae7d: sub rcx, r8
    rcx = t344;

    // 0x1805cae80: sub rcx, rax
    rcx = t345;

    // 0x1805cae87: mov rsi, qword ptr [rbp - 0x128]
    rsi = v7512;

    // 0x1805cae8e: sub rsi, r8
    rsi = t346;

    // 0x1805cae91: sub rsi, rax
    rsi = t347;

    // 0x1805cae94: add rax, rcx
    rax = v10701;

    // 0x1805cae97: sub rsi, rcx
    rsi = v10805;

    // 0x1805cae9a: lea rcx, [rax + r8]
    rcx = t348;

    // 0x1805cae9e: sub rdi, rax
    rdi = t349;

    // 0x1805caea5: add rcx, rsi
    rcx = v10829;

    // 0x1805caea8: sub rdi, rsi
    rdi = v10831;

    // 0x1805caeb0: add rdi, rcx
    rdi = v10843;

    // 0x1805caede: xor rcx, r9
    rcx = t350;

    // 0x1805caeeb: mov rsi, rax
    rsi = v10917;

    // 0x1805caef1: add rcx, rsi
    rcx = t351;

    // 0x1805caef4: imul rcx, r11
    rcx = v10929;

    // 0x1805caef8: add r8, rcx
    r8 = t352;

    // 0x1805caefb: mov r13, qword ptr [rbp - 0x138]
    r13 = v8021;

    // 0x1805caf02: sub r13, r8
    r13 = t353;

    // 0x1805caf05: add r13, rax
    r13 = t354;

    // 0x1805caf12: mov r9, qword ptr [rbp - 0x30]
    r9 = v10531;

    // 0x1805caf16: mov r12, r9
    r12 = v10969;

    // 0x1805caf23: imul r14, r13
    r14 = t355;

    // 0x1805caf27: mov rdi, r9
    rdi = v10969;

    // 0x1805caf34: sub rsi, rcx
    rsi = t356;

    // 0x1805caf3b: sub rsi, r14
    rsi = t357;

    // 0x1805caf3e: add rax, rsi
    rax = t358;

    // 0x1805caf41: add rax, rdi
    rax = t359;

    // 0x1805caf48: add rsi, r9
    rsi = t360;

    // 0x1805caf4b: sub r13, r14
    r13 = t361;

    // 0x1805caf4e: add r14, r8
    r14 = t362;

    // 0x1805caf51: sub rsi, rax
    rsi = v11061;

    // 0x1805caf54: sub r13, rax
    r13 = v11069;

    // 0x1805caf57: add r14, rax
    r14 = v11077;

    // 0x1805caf5e: sub r13, rsi
    r13 = v11093;

    // 0x1805caf61: add r14, rsi
    r14 = v11101;

    // 0x1805caf6e: add rax, r14
    rax = t363;

    // 0x1805caf71: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10430;

    // 0x1805caf79: add rax, r13
    rax = v11131;

    // 0x1805caf83: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8034;

    // 0x1805caf8a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8667;

    // 0x1805caf8e: sub rcx, rdx
    rcx = t364;

    // 0x1805caf91: mov al, byte ptr [rbp - 6]
    rax = t365;

    // 0x1805caf98: or al, sil
    rax = t366;

    // 0x1805cafa1: or rax, rdi
    rax = v11189;

    // 0x1805cafa4: imul rax, rcx
    rax = v11168;

    // 0x1805cafa8: add rax, rdx
    rax = t367;

    // 0x1805cafb2: pshufd xmm2, xmm1, 0xee
    zmm2 = t368;

    // 0x1805cafb7: movq r12, xmm1
    r12 = t369;

    // 0x1805cafbc: mov r9, qword ptr [rbp - 0x140]
    r9 = v8079;

    // 0x1805cafc3: sub r9, r12
    r9 = t370;

    // 0x1805cafc6: movq r8, xmm2
    r8 = t371;

    // 0x1805cafcb: mov r11, qword ptr [rbp - 0x148]
    r11 = v8066;

    // 0x1805cafd2: sbb r11, r8
    r11 = t372;

    // 0x1805cafd5: mov ecx, dword ptr [rbp - 0x60]
    rcx = t373;

    // 0x1805cafd8: and cl, byte ptr [rbp - 2]
    rcx = t374;

    // 0x1805cafdb: mov edi, dword ptr [rbp - 0x5c]
    rdi = t375;

    // 0x1805cafde: and dil, byte ptr [rbp - 1]
    rdi = t376;

    // 0x1805cafe2: mov rax, qword ptr [rbp - 0x88]
    rax = v7559;

    // 0x1805cafe9: and cl, al
    rcx = t377;

    // 0x1805cafeb: mov ebx, ecx
    rbx = t378;

    // 0x1805cafed: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9008;

    // 0x1805caff3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8377;

    // 0x1805caff7: and dil, dl
    rdi = t379;

    // 0x1805caffa: mov r13d, edi
    r13 = t380;

    // 0x1805cafff: mov cl, byte ptr [rbp - 3]
    rcx = t381;

    // 0x1805cb002: and cl, byte ptr [rbp - 4]
    rcx = t382;

    // 0x1805cb005: and cl, byte ptr [rbp - 5]
    rcx = t383;

    // 0x1805cb008: movzx edi, cl
    rdi = t384;

    // 0x1805cb00b: and edi, dword ptr [rbp - 0x14]
    rdi = t385;

    // 0x1805cb011: mov r14, qword ptr [rbp - 0x100]
    r14 = v9551;

    // 0x1805cb01f: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v10158;

    // 0x1805cb033: or rcx, rax
    rcx = v11287;

    // 0x1805cb036: or rcx, rdx
    rcx = v11306;

    // 0x1805cb039: or rcx, rdi
    rcx = v11334;

    // 0x1805cb03c: or rcx, r14
    rcx = v11393;

    // 0x1805cb03f: or rcx, rbx
    rcx = v11400;

    // 0x1805cb042: mov rdi, r11
    rdi = v11245;

    // 0x1805cb045: imul rdi, rcx
    rdi = t386;

    // 0x1805cb049: mov rax, rcx
    rax = v11407;

    // 0x1805cb04c: mul r9
    rax = t387;
    rdx = t388;

    // 0x1805cb04f: add rdx, rdi
    rdx = t389;

    // 0x1805cb052: add rax, r12
    rax = t390;

    // 0x1805cb055: adc rdx, r8
    rdx = t391;

    // 0x1805cb066: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7653;

    // 0x1805cb06d: sub rdx, qword ptr [rbp - 0x40]
    rdx = t392;

    // 0x1805cb07b: add rax, rdx
    rax = t393;

    // 0x1805cb07e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10575;

    // 0x1805cb082: imul rax, rdx
    rax = t394;

    // 0x1805cb086: add rax, qword ptr [rbp - 0x48]
    rax = t395;

    // 0x1805cb091: mov rax, qword ptr [rbp - 0xb0]
    rax = v8092;

    // 0x1805cb098: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10755;

    // 0x1805cb09c: sub rax, rsi
    rax = t396;

    // 0x1805cb09f: imul rax, rdx
    rax = t397;

    // 0x1805cb0a3: add rax, rsi
    rax = t398;

    // 0x1805cb0b7: mov rdx, qword ptr [rbp - 0x150]
    rdx = v8118;

    // 0x1805cb0be: sub rdx, rsi
    rdx = v11557;

    // 0x1805cb0c6: mov rax, qword ptr [rbp - 0x158]
    rax = v8105;

    // 0x1805cb0cd: sbb rax, rdi
    rax = v11569;

    // 0x1805cb0d4: mov r8, rax
    r8 = v11579;

    // 0x1805cb0d7: mov rax, rcx
    rax = v11407;

    // 0x1805cb0dd: add rdx, r8
    rdx = v11583;

    // 0x1805cb0e0: add rax, rsi
    rax = v11555;

    // 0x1805cb0f4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7980;

    // 0x1805cb0fb: mov rcx, qword ptr [rbp - 0x110]
    rcx = v9264;

    // 0x1805cb102: add rcx, rdx
    rcx = t399;

    // 0x1805cb10f: sub rax, rcx
    rax = t400;

    // 0x1805cb112: mov rsi, rcx
    rsi = v11642;

    // 0x1805cb11f: add rcx, rsi
    rcx = t401;

    // 0x1805cb122: mov rdi, qword ptr [rbp - 0x98]
    rdi = v9986;

    // 0x1805cb12d: add rcx, rax
    rcx = v11664;

    // 0x1805cb144: add rax, qword ptr [rbp - 0x108]
    rax = t402;

    // 0x1805cb159: imul r10, qword ptr [rbp - 0xb8]
    r10 = t403;

    // 0x1805cb16b: add rax, r10
    rax = t404;

    // 0x1805cb16e: imul rax, qword ptr [rbp - 0x90]
    rax = v11740;

    // 0x1805cb176: sub r10, rax
    r10 = t405;

    // 0x1805cb183: add rcx, r10
    rcx = t406;

    // 0x1805cb186: imul rcx, qword ptr [rbp - 0x80]
    rcx = t407;

    // 0x1805cb18b: sub r10, rcx
    r10 = t408;

    // 0x1805cb198: add rdx, r10
    rdx = t409;

    // 0x1805cb1a3: sub r10, rdx
    r10 = v11774;

    // 0x1805cb1b0: add rsi, r10
    rsi = t410;

    // 0x1805cb1b7: sub r10, rsi
    r10 = v11796;

    // 0x1805cb1c4: add rdi, r10
    rdi = t411;

    // 0x1805cb1cc: sub r10, rdi
    r10 = v11818;

    // 0x1805cb1cf: mov r8, rdi
    r8 = v11836;

    // 0x1805cb1dc: add rdi, r10
    rdi = t412;

    // 0x1805cb1e4: add rax, qword ptr [rbp - 0x160]
    rax = t413;

    // 0x1805cb1eb: add rax, rcx
    rax = t414;

    // 0x1805cb1ee: add rax, rdx
    rax = v11872;

    // 0x1805cb1f1: add rax, rsi
    rax = v11880;

    // 0x1805cb1f4: add rax, r8
    rax = v11888;

    // 0x1805cb1f7: add rax, rdi
    rax = v11896;

    // 0x1805cb204: add rcx, rax
    rcx = t415;

    // 0x1805cb207: add rcx, qword ptr [rbp - 0x38]
    rcx = t416;

    // 0x1805cb20b: mov r12, r15
    r12 = v10607;

    // 0x1805cb215: pop rbp
    rbp = v6439;

    // 0x18039bfc2: mov rsp, r12
    rsp = v11930;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6763;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10599;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10863;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11145;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6630;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11207;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6772;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6735;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6967;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v6769;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6766;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6429;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t417;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11499;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11534;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v6721;

    // 0x180185c29: mov r15, rdx
    r15 = v11974;

    // 0x180185c2c: mov r8, rcx
    r8 = v11972;

    // 0x180185c2f: movabs r10, 0xf384325fc887ed70
    r10 = 0xf384325fc887ed70;

    // 0x180185c75: mov rax, r15
    rax = v12141;

    // 0x180185c78: imul rax, rdx
    rax = t418;

    // 0x180185c7c: mov rbp, rax
    rbp = v12161;

    // 0x180185c7f: shr rbp, 0x20
    rbp = t419;

    // 0x180185c83: mov rcx, rax
    rcx = v12161;

    // 0x180185c86: shr rcx, 0x3c
    rcx = t420;

    // 0x180185c8a: shr rbp, cl
    rbp = t421;

    // 0x180185ca1: xor rbp, rax
    rbp = t422;

    // 0x180185cae: imul rbp, rdx
    rbp = t423;

    // 0x180185cb2: xor rbp, r15
    rbp = t424;

    // 0x180185e2a: imul rax, rbp
    rax = t425;

    // 0x180185e2e: xor r14, r15
    r14 = t426;

    // 0x180185e31: xor r14, rax
    r14 = t427;

    // 0x180185e34: imul rsi, rbp
    rsi = t428;

    // 0x180185e38: xor rbx, r15
    rbx = t429;

    // 0x180185e3b: xor rbx, rsi
    rbx = t430;

    // 0x180185e3e: imul rdi, rbp
    rdi = t431;

    // 0x180185e42: xor rdi, r10
    rdi = t432;

    // 0x180185e45: imul r12, rbp
    r12 = t433;

    // 0x180185e50: neg r12
    r12 = t434;

    // 0x180185e53: mov r15, qword ptr [rax + r12]
    r15 = 0x0;

    // 0x180185e61: imul rax, rbp
    rax = t435;

    // 0x180185e6c: neg rax
    rax = t436;

    // 0x180185e6f: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185e7d: imul rax, rbp
    rax = t437;

    // 0x180185e88: neg rax
    rax = t438;

    // 0x180185e8b: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x180185e8f: imul r13, rbp
    r13 = t439;

    // 0x180185e9a: neg r13
    r13 = t440;

    // 0x180185e9d: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x180185ea1: imul r9, rbp
    r9 = t441;

    // 0x180185eac: sub rax, r9
    rax = t442;

    // 0x180185eaf: mov r8, r14
    r8 = v12244;

    // 0x180185eb2: call rax
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t443;
    *(uint8_t*)0x7fff001fee4e = t444;
    *(uint8_t*)0x7fff001fee4d = t445;
    *(uint8_t*)0x7fff001fee4c = t446;
    *(uint8_t*)0x7fff001fee4b = t447;
    *(uint8_t*)0x7fff001fee4a = t448;
    *(uint8_t*)0x7fff001fee49 = t449;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t450;
    *(uint8_t*)0x7fff001fee7e = t451;
    *(uint8_t*)0x7fff001fee7d = t452;
    *(uint8_t*)0x7fff001fee7c = t453;
    *(uint8_t*)0x7fff001fee7b = t454;
    *(uint8_t*)0x7fff001fee7a = t455;
    *(uint8_t*)0x7fff001fee79 = t456;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t464;
    *(uint8_t*)0x7fff001feebe = t465;
    *(uint8_t*)0x7fff001feebd = t466;
    *(uint8_t*)0x7fff001feebc = t467;
    *(uint8_t*)0x7fff001feebb = t468;
    *(uint8_t*)0x7fff001feeba = t469;
    *(uint8_t*)0x7fff001feeb9 = t470;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t471;
    *(uint8_t*)0x7fff001feec6 = t472;
    *(uint8_t*)0x7fff001feec5 = t473;
    *(uint8_t*)0x7fff001feec4 = t474;
    *(uint8_t*)0x7fff001feec3 = t475;
    *(uint8_t*)0x7fff001feec2 = t476;
    *(uint8_t*)0x7fff001feec1 = t477;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t478;
    *(uint8_t*)0x7fff001feee6 = t479;
    *(uint8_t*)0x7fff001feee5 = t480;
    *(uint8_t*)0x7fff001feee4 = t481;
    *(uint8_t*)0x7fff001feee3 = t482;
    *(uint8_t*)0x7fff001feee2 = t483;
    *(uint8_t*)0x7fff001feee1 = t484;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t485;
    *(uint8_t*)0x7fff001feefe = t486;
    *(uint8_t*)0x7fff001feefd = t487;
    *(uint8_t*)0x7fff001feefc = t488;
    *(uint8_t*)0x7fff001feefb = t489;
    *(uint8_t*)0x7fff001feefa = t490;
    *(uint8_t*)0x7fff001feef9 = t491;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t492;
    *(uint8_t*)0x7fff001fef0e = t493;
    *(uint8_t*)0x7fff001fef0d = t494;
    *(uint8_t*)0x7fff001fef0c = t495;
    *(uint8_t*)0x7fff001fef0b = t496;
    *(uint8_t*)0x7fff001fef0a = t497;
    *(uint8_t*)0x7fff001fef09 = t498;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t506;
    *(uint8_t*)0x7fff001fef66 = t507;
    *(uint8_t*)0x7fff001fef65 = t508;
    *(uint8_t*)0x7fff001fef64 = t509;
    *(uint8_t*)0x7fff001fef63 = t510;
    *(uint8_t*)0x7fff001fef62 = t511;
    *(uint8_t*)0x7fff001fef61 = t512;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t513;
    *(uint8_t*)0x7fff001fef7e = t514;
    *(uint8_t*)0x7fff001fef7d = t515;
    *(uint8_t*)0x7fff001fef7c = t516;
    *(uint8_t*)0x7fff001fef7b = t517;
    *(uint8_t*)0x7fff001fef7a = t518;
    *(uint8_t*)0x7fff001fef79 = t519;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t520;
    *(uint8_t*)0x7fff001fefbe = t521;
    *(uint8_t*)0x7fff001fefbd = t522;
    *(uint8_t*)0x7fff001fefbc = t523;
    *(uint8_t*)0x7fff001fefbb = t524;
    *(uint8_t*)0x7fff001fefba = t525;
    *(uint8_t*)0x7fff001fefb9 = t526;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803bc811: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f0db97: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f0dba8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1801acb57: push rbp
    *(uint8_t*)0x7fff001fee37 = t520;
    *(uint8_t*)0x7fff001fee36 = t521;
    *(uint8_t*)0x7fff001fee35 = t522;
    *(uint8_t*)0x7fff001fee34 = t523;
    *(uint8_t*)0x7fff001fee33 = t524;
    *(uint8_t*)0x7fff001fee32 = t525;
    *(uint8_t*)0x7fff001fee31 = t526;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1801acb86: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe2a8b6951ca0c78b;

    // 0x1801acb8c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2822;

    // 0x1801acb9a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe2a8b6951ca0c78c;

    // 0x1801acbb3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x26ba74b25bd49ad0;

    // 0x1801acbba: mov dword ptr [rbp - 0x38], edi
    *(uint32_t*)0x7fff001fedf8 = 0x1;

    // 0x1801acbc7: cmp r12, rax
    *(bytes<0>*)<sym> = 0x26ba74b25bd49acf;

    // 0x1801acc1a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t527;
    *(uint8_t*)0x7fff001fedf6 = t528;
    *(uint8_t*)0x7fff001fedf5 = t529;
    *(uint8_t*)0x7fff001fedf4 = t530;
    *(uint8_t*)0x7fff001fedf3 = t531;
    *(uint8_t*)0x7fff001fedf2 = t532;
    *(uint8_t*)0x7fff001fedf1 = t533;
    *(uint64_t*)0x7fff001fedf0 = v2953;

    // 0x1801acc46: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3011;

    // 0x1801acd0e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1d45cbc598d20dc9;

    // 0x1801acd3f: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3310;

    // 0x1801acdbb: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3397;

    // 0x1801ace0d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x656f4c3516f4df07;

    // 0x1801ace1e: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3578;

    // 0x1801ace2e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8336c13b2ec1748e;

    // 0x1801acea6: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t534;
    *(uint8_t*)0x7fff001fee26 = t535;
    *(uint8_t*)0x7fff001fee25 = t536;
    *(uint8_t*)0x7fff001fee24 = t537;
    *(uint8_t*)0x7fff001fee23 = t538;
    *(uint8_t*)0x7fff001fee22 = t539;
    *(uint8_t*)0x7fff001fee21 = t540;
    *(uint64_t*)0x7fff001fee20 = v3621;

    // 0x1801aced9: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t541;
    *(uint8_t*)0x7fff001fedee = t542;
    *(uint8_t*)0x7fff001feded = t543;
    *(uint8_t*)0x7fff001fedec = t544;
    *(uint8_t*)0x7fff001fedeb = t545;
    *(uint8_t*)0x7fff001fedea = t546;
    *(uint8_t*)0x7fff001fede9 = t547;
    *(uint64_t*)0x7fff001fede8 = v3708;

    // 0x1801acf38: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3927;

    // 0x1801acf50: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3965;

    // 0x1801acf57: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v3978;

    // 0x1801acf5e: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x1801acf75: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t548;
    *(uint8_t*)0x7fff001fedbe = t549;
    *(uint8_t*)0x7fff001fedbd = t550;
    *(uint8_t*)0x7fff001fedbc = t551;
    *(uint8_t*)0x7fff001fedbb = t552;
    *(uint8_t*)0x7fff001fedba = t553;
    *(uint8_t*)0x7fff001fedb9 = t554;
    *(uint64_t*)0x7fff001fedb8 = v4026;

    // 0x1801acff7: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v4169;

    // 0x1801ad084: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t555;
    *(uint8_t*)0x7fff001fed5e = t556;
    *(uint8_t*)0x7fff001fed5d = t557;
    *(uint8_t*)0x7fff001fed5c = t558;
    *(uint8_t*)0x7fff001fed5b = t559;
    *(uint8_t*)0x7fff001fed5a = t560;
    *(uint8_t*)0x7fff001fed59 = t561;
    *(uint64_t*)0x7fff001fed58 = v4039;

    // 0x1801ad08f: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v4349;

    // 0x1801ad0a7: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t562;
    *(uint8_t*)0x7fff001fedce = t563;
    *(uint8_t*)0x7fff001fedcd = t564;
    *(uint8_t*)0x7fff001fedcc = t565;
    *(uint8_t*)0x7fff001fedcb = t566;
    *(uint8_t*)0x7fff001fedca = t567;
    *(uint8_t*)0x7fff001fedc9 = t568;
    *(uint64_t*)0x7fff001fedc8 = v4370;

    // 0x1801ad0b5: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t569;
    *(uint8_t*)0x7fff001fed56 = t570;
    *(uint8_t*)0x7fff001fed55 = t571;
    *(uint8_t*)0x7fff001fed54 = t572;
    *(uint8_t*)0x7fff001fed53 = t573;
    *(uint8_t*)0x7fff001fed52 = t574;
    *(uint8_t*)0x7fff001fed51 = t575;
    *(uint64_t*)0x7fff001fed50 = v4391;

    // 0x1801ad0c7: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t576;
    *(uint8_t*)0x7fff001fed46 = t577;
    *(uint8_t*)0x7fff001fed45 = t578;
    *(uint8_t*)0x7fff001fed44 = t579;
    *(uint8_t*)0x7fff001fed43 = t580;
    *(uint8_t*)0x7fff001fed42 = t581;
    *(uint8_t*)0x7fff001fed41 = t582;
    *(uint64_t*)0x7fff001fed40 = v4410;

    // 0x1801ad0e7: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4445;

    // 0x1801ad127: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4414;

    // 0x1801ad131: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4537;

    // 0x1801ad139: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t583;
    *(uint8_t*)0x7fff001fed86 = t584;
    *(uint8_t*)0x7fff001fed85 = t585;
    *(uint8_t*)0x7fff001fed84 = t586;
    *(uint8_t*)0x7fff001fed83 = t587;
    *(uint8_t*)0x7fff001fed82 = t588;
    *(uint8_t*)0x7fff001fed81 = t589;
    *(uint64_t*)0x7fff001fed80 = v4550;

    // 0x1801ad144: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4563;

    // 0x1801ad14f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t590;
    *(uint8_t*)0x7fff001fed7e = t591;
    *(uint8_t*)0x7fff001fed7d = t592;
    *(uint8_t*)0x7fff001fed7c = t593;
    *(uint8_t*)0x7fff001fed7b = t594;
    *(uint8_t*)0x7fff001fed7a = t595;
    *(uint8_t*)0x7fff001fed79 = t596;
    *(uint64_t*)0x7fff001fed78 = v4576;

    // 0x1801ad15d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t597;
    *(uint8_t*)0x7fff001fed76 = t598;
    *(uint8_t*)0x7fff001fed75 = t599;
    *(uint8_t*)0x7fff001fed74 = t600;
    *(uint8_t*)0x7fff001fed73 = t601;
    *(uint8_t*)0x7fff001fed72 = t602;
    *(uint8_t*)0x7fff001fed71 = t603;
    *(uint64_t*)0x7fff001fed70 = v4589;

    // 0x1801ad16b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t604;
    *(uint8_t*)0x7fff001fed8e = t605;
    *(uint8_t*)0x7fff001fed8d = t606;
    *(uint8_t*)0x7fff001fed8c = t607;
    *(uint8_t*)0x7fff001fed8b = t608;
    *(uint8_t*)0x7fff001fed8a = t609;
    *(uint8_t*)0x7fff001fed89 = t610;
    *(uint64_t*)0x7fff001fed88 = v4602;

    // 0x1801ad179: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t611;
    *(uint8_t*)0x7fff001fed9e = t612;
    *(uint8_t*)0x7fff001fed9d = t613;
    *(uint8_t*)0x7fff001fed9c = t614;
    *(uint8_t*)0x7fff001fed9b = t615;
    *(uint8_t*)0x7fff001fed9a = t616;
    *(uint8_t*)0x7fff001fed99 = t617;
    *(uint64_t*)0x7fff001fed98 = v4615;

    // 0x1801ad192: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001ff027 = t618;
    *(uint8_t*)0x7fff001ff026 = t619;
    *(uint8_t*)0x7fff001ff025 = t620;
    *(uint8_t*)0x7fff001ff024 = t621;
    *(uint8_t*)0x7fff001ff023 = t622;
    *(uint8_t*)0x7fff001ff022 = t623;
    *(uint8_t*)0x7fff001ff021 = t624;
    *(uint64_t*)0x7fff001ff020 = v4630;

    // 0x1801ad1af: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc6d82fdb42ee7833;

    // 0x1801ad1c0: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4688;

    // 0x1801ad221: add qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t562;
    *(uint8_t*)0x7fff001fedce = t563;
    *(uint8_t*)0x7fff001fedcd = t564;
    *(uint8_t*)0x7fff001fedcc = t565;
    *(uint8_t*)0x7fff001fedcb = t566;
    *(uint8_t*)0x7fff001fedca = t567;
    *(uint8_t*)0x7fff001fedc9 = t568;
    *(uint64_t*)0x7fff001fedc8 = v4370;

    // 0x1801ad229: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4823;

    // 0x1801ad27e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4927;

    // 0x1801ad2fb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t625;
    *(uint8_t*)0x7fff001fede6 = t626;
    *(uint8_t*)0x7fff001fede5 = t627;
    *(uint8_t*)0x7fff001fede4 = t628;
    *(uint8_t*)0x7fff001fede3 = t629;
    *(uint8_t*)0x7fff001fede2 = t630;
    *(uint8_t*)0x7fff001fede1 = t631;
    *(uint64_t*)0x7fff001fede0 = v5062;

    // 0x1801ad334: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5153;

    // 0x1801ad349: and esi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t632;

    // 0x1801ad39a: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5240;

    // 0x1801ad418: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v5403;

    // 0x1801ad42d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5431;

    // 0x1801ad448: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5466;

    // 0x1801ad480: mov qword ptr [rbx], rcx
    *(uint64_t*)0x7fff001fee40 = v5554;

    // 0x1801ad483: mov qword ptr [rbx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t633;
    *(uint8_t*)0x7fff001fee7e = t634;
    *(uint8_t*)0x7fff001fee7d = t635;
    *(uint8_t*)0x7fff001fee7c = t636;
    *(uint8_t*)0x7fff001fee7b = t637;
    *(uint8_t*)0x7fff001fee7a = t638;
    *(uint8_t*)0x7fff001fee79 = t639;
    *(uint64_t*)0x7fff001fee78 = v5544;

    // 0x1801ad4db: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t640;
    *(uint8_t*)0x7fff001feebe = t641;
    *(uint8_t*)0x7fff001feebd = t642;
    *(uint8_t*)0x7fff001feebc = t643;
    *(uint8_t*)0x7fff001feebb = t644;
    *(uint8_t*)0x7fff001feeba = t645;
    *(uint8_t*)0x7fff001feeb9 = t646;
    *(uint64_t*)0x7fff001feeb8 = v5680;

    // 0x1801ad56b: mov qword ptr [rbx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t647;
    *(uint8_t*)0x7fff001feec6 = t648;
    *(uint8_t*)0x7fff001feec5 = t649;
    *(uint8_t*)0x7fff001feec4 = t650;
    *(uint8_t*)0x7fff001feec3 = t651;
    *(uint8_t*)0x7fff001feec2 = t652;
    *(uint8_t*)0x7fff001feec1 = t653;
    *(uint64_t*)0x7fff001feec0 = v5865;

    // 0x1801ad630: mov qword ptr [r14 + 0xa0], r13
    *(uint8_t*)0x7fff001feee7 = t654;
    *(uint8_t*)0x7fff001feee6 = t655;
    *(uint8_t*)0x7fff001feee5 = t656;
    *(uint8_t*)0x7fff001feee4 = t657;
    *(uint8_t*)0x7fff001feee3 = t658;
    *(uint8_t*)0x7fff001feee2 = t659;
    *(uint8_t*)0x7fff001feee1 = t660;
    *(uint64_t*)0x7fff001feee0 = v6080;

    // 0x1801ad670: mov qword ptr [rbx + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t661;
    *(uint8_t*)0x7fff001fef0e = t662;
    *(uint8_t*)0x7fff001fef0d = t663;
    *(uint8_t*)0x7fff001fef0c = t664;
    *(uint8_t*)0x7fff001fef0b = t665;
    *(uint8_t*)0x7fff001fef0a = t666;
    *(uint8_t*)0x7fff001fef09 = t667;
    *(uint64_t*)0x7fff001fef08 = v6152;

    // 0x1801ad67e: mov qword ptr [rbx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t668;
    *(uint8_t*)0x7fff001fef66 = t669;
    *(uint8_t*)0x7fff001fef65 = t670;
    *(uint8_t*)0x7fff001fef64 = t671;
    *(uint8_t*)0x7fff001fef63 = t672;
    *(uint8_t*)0x7fff001fef62 = t673;
    *(uint8_t*)0x7fff001fef61 = t674;
    *(uint64_t*)0x7fff001fef60 = v6171;

    // 0x1801ad689: mov qword ptr [rbx + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v6184;

    // 0x1801ad6aa: mov qword ptr [rbx + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6225;

    // 0x1801ad6d4: mov qword ptr [rbx + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6270;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t675;
    *(uint8_t*)0x7fff001feff6 = t676;
    *(uint8_t*)0x7fff001feff5 = t677;
    *(uint8_t*)0x7fff001feff4 = t678;
    *(uint8_t*)0x7fff001feff3 = t679;
    *(uint8_t*)0x7fff001feff2 = t680;
    *(uint8_t*)0x7fff001feff1 = t681;
    *(uint64_t*)0x7fff001feff0 = v6405;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t682;
    *(uint8_t*)0x7fff001fefee = t683;
    *(uint8_t*)0x7fff001fefed = t684;
    *(uint8_t*)0x7fff001fefec = t685;
    *(uint8_t*)0x7fff001fefeb = t686;
    *(uint8_t*)0x7fff001fefea = t687;
    *(uint8_t*)0x7fff001fefe9 = t688;
    *(uint64_t*)0x7fff001fefe8 = v6409;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v6419;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t689;
    *(uint8_t*)0x7fff001fefde = t690;
    *(uint8_t*)0x7fff001fefdd = t691;
    *(uint8_t*)0x7fff001fefdc = t692;
    *(uint8_t*)0x7fff001fefdb = t693;
    *(uint8_t*)0x7fff001fefda = t694;
    *(uint8_t*)0x7fff001fefd9 = t695;
    *(uint64_t*)0x7fff001fefd8 = v6425;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t696;
    *(uint8_t*)0x7fff001fefd6 = t697;
    *(uint8_t*)0x7fff001fefd5 = t698;
    *(uint8_t*)0x7fff001fefd4 = t699;
    *(uint8_t*)0x7fff001fefd3 = t700;
    *(uint8_t*)0x7fff001fefd2 = t701;
    *(uint8_t*)0x7fff001fefd1 = t702;
    *(uint64_t*)0x7fff001fefd0 = v6383;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t703;
    *(uint8_t*)0x7fff001fefce = t704;
    *(uint8_t*)0x7fff001fefcd = t705;
    *(uint8_t*)0x7fff001fefcc = t706;
    *(uint8_t*)0x7fff001fefcb = t707;
    *(uint8_t*)0x7fff001fefca = t708;
    *(uint8_t*)0x7fff001fefc9 = t709;
    *(uint64_t*)0x7fff001fefc8 = v6417;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = t710;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x17 = t711;
    *(uint8_t*)0x16 = t712;
    *(uint8_t*)0x15 = t713;
    *(uint8_t*)0x14 = t714;
    *(uint8_t*)0x13 = t715;
    *(uint8_t*)0x12 = t716;
    *(uint8_t*)0x11 = t717;
    *(uint64_t*)0x10 = v6541;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x1f = t718;
    *(uint8_t*)0x1e = t719;
    *(uint8_t*)0x1d = t720;
    *(uint8_t*)0x1c = t721;
    *(uint8_t*)0x1b = t722;
    *(uint8_t*)0x1a = t723;
    *(uint8_t*)0x19 = t724;
    *(uint64_t*)0x18 = v6661;

    // 0x180011888: imul r8d, r14d
    *(bytes<0>*)<sym> = t725;

    // 0x18001188c: xor r9d, r8d
    *(bytes<0>*)<sym> = t726;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = t727;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint16_t*)0x0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t728;
    *(uint8_t*)0x7fff001fee4e = t729;
    *(uint8_t*)0x7fff001fee4d = t730;
    *(uint8_t*)0x7fff001fee4c = t731;
    *(uint8_t*)0x7fff001fee4b = t732;
    *(uint8_t*)0x7fff001fee4a = t733;
    *(uint8_t*)0x7fff001fee49 = t734;
    *(uint64_t*)0x7fff001fee48 = v6763;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t735;
    *(uint8_t*)0x7fff001fee36 = t736;
    *(uint8_t*)0x7fff001fee35 = t737;
    *(uint8_t*)0x7fff001fee34 = t738;
    *(uint8_t*)0x7fff001fee33 = t739;
    *(uint8_t*)0x7fff001fee32 = t740;
    *(uint8_t*)0x7fff001fee31 = t741;
    *(uint64_t*)0x7fff001fee30 = v6719;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v6829;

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
    *(uint8_t*)0x7fff001fee7f = t742;
    *(uint8_t*)0x7fff001fee7e = t743;
    *(uint8_t*)0x7fff001fee7d = t744;
    *(uint8_t*)0x7fff001fee7c = t745;
    *(uint8_t*)0x7fff001fee7b = t746;
    *(uint8_t*)0x7fff001fee7a = t747;
    *(uint8_t*)0x7fff001fee79 = t748;
    *(uint64_t*)0x7fff001fee78 = v6696;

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
    *(uint8_t*)0x7fff001fee2f = t749;
    *(uint8_t*)0x7fff001fee2e = t750;
    *(uint8_t*)0x7fff001fee2d = t751;
    *(uint8_t*)0x7fff001fee2c = t752;
    *(uint8_t*)0x7fff001fee2b = t753;
    *(uint8_t*)0x7fff001fee2a = t754;
    *(uint8_t*)0x7fff001fee29 = t755;
    *(uint64_t*)0x7fff001fee28 = v6843;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t756;
    *(uint8_t*)0x7fff001fee26 = t757;
    *(uint8_t*)0x7fff001fee25 = t758;
    *(uint8_t*)0x7fff001fee24 = t759;
    *(uint8_t*)0x7fff001fee23 = t760;
    *(uint8_t*)0x7fff001fee22 = t761;
    *(uint8_t*)0x7fff001fee21 = t762;
    *(uint64_t*)0x7fff001fee20 = v6760;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6954;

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
    *(uint8_t*)0x7fff001feebf = t763;
    *(uint8_t*)0x7fff001feebe = t764;
    *(uint8_t*)0x7fff001feebd = t765;
    *(uint8_t*)0x7fff001feebc = t766;
    *(uint8_t*)0x7fff001feebb = t767;
    *(uint8_t*)0x7fff001feeba = t768;
    *(uint8_t*)0x7fff001feeb9 = t769;
    *(uint64_t*)0x7fff001feeb8 = v6703;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t770;
    *(uint8_t*)0x7fff001feec6 = t771;
    *(uint8_t*)0x7fff001feec5 = t772;
    *(uint8_t*)0x7fff001feec4 = t773;
    *(uint8_t*)0x7fff001feec3 = t774;
    *(uint8_t*)0x7fff001feec2 = t775;
    *(uint8_t*)0x7fff001feec1 = t776;
    *(uint64_t*)0x7fff001feec0 = v6705;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t777;
    *(uint8_t*)0x7fff001feece = t778;
    *(uint8_t*)0x7fff001feecd = t779;
    *(uint8_t*)0x7fff001feecc = t780;
    *(uint8_t*)0x7fff001feecb = t781;
    *(uint8_t*)0x7fff001feeca = t782;
    *(uint8_t*)0x7fff001feec9 = t783;
    *(uint64_t*)0x7fff001feec8 = v6630;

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
    *(uint8_t*)0x7fff001feee7 = t784;
    *(uint8_t*)0x7fff001feee6 = t785;
    *(uint8_t*)0x7fff001feee5 = t786;
    *(uint8_t*)0x7fff001feee4 = t787;
    *(uint8_t*)0x7fff001feee3 = t788;
    *(uint8_t*)0x7fff001feee2 = t789;
    *(uint8_t*)0x7fff001feee1 = t790;
    *(uint64_t*)0x7fff001feee0 = v6775;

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
    *(uint8_t*)0x7fff001feeff = t791;
    *(uint8_t*)0x7fff001feefe = t792;
    *(uint8_t*)0x7fff001feefd = t793;
    *(uint8_t*)0x7fff001feefc = t794;
    *(uint8_t*)0x7fff001feefb = t795;
    *(uint8_t*)0x7fff001feefa = t796;
    *(uint8_t*)0x7fff001feef9 = t797;
    *(uint64_t*)0x7fff001feef8 = v6772;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t798;
    *(uint8_t*)0x7fff001fee36 = t799;
    *(uint8_t*)0x7fff001fee35 = t800;
    *(uint8_t*)0x7fff001fee34 = t801;
    *(uint8_t*)0x7fff001fee33 = t802;
    *(uint8_t*)0x7fff001fee32 = t803;
    *(uint8_t*)0x7fff001fee31 = t804;
    *(uint64_t*)0x7fff001fee30 = v6970;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7118;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v6735;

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
    *(uint8_t*)0x7fff001fef37 = t805;
    *(uint8_t*)0x7fff001fef36 = t806;
    *(uint8_t*)0x7fff001fef35 = t807;
    *(uint8_t*)0x7fff001fef34 = t808;
    *(uint8_t*)0x7fff001fef33 = t809;
    *(uint8_t*)0x7fff001fef32 = t810;
    *(uint8_t*)0x7fff001fef31 = t811;
    *(uint64_t*)0x7fff001fef30 = v6967;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6769;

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
    *(uint8_t*)0x7fff001fef67 = t812;
    *(uint8_t*)0x7fff001fef66 = t813;
    *(uint8_t*)0x7fff001fef65 = t814;
    *(uint8_t*)0x7fff001fef64 = t815;
    *(uint8_t*)0x7fff001fef63 = t816;
    *(uint8_t*)0x7fff001fef62 = t817;
    *(uint8_t*)0x7fff001fef61 = t818;
    *(uint64_t*)0x7fff001fef60 = v6766;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t819;
    *(uint8_t*)0x7fff001fef7e = t820;
    *(uint8_t*)0x7fff001fef7d = t821;
    *(uint8_t*)0x7fff001fef7c = t822;
    *(uint8_t*)0x7fff001fef7b = t823;
    *(uint8_t*)0x7fff001fef7a = t824;
    *(uint8_t*)0x7fff001fef79 = t825;
    *(uint64_t*)0x7fff001fef78 = v6429;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefb7 = t826;
    *(uint8_t*)0x7fff001fefb6 = t827;
    *(uint8_t*)0x7fff001fefb5 = t828;
    *(uint8_t*)0x7fff001fefb4 = t829;
    *(uint8_t*)0x7fff001fefb3 = t830;
    *(uint8_t*)0x7fff001fefb2 = t831;
    *(uint8_t*)0x7fff001fefb1 = t832;
    *(uint64_t*)0x7fff001fefb0 = v7131;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t833;
    *(uint8_t*)0x7fff001fefbe = t834;
    *(uint8_t*)0x7fff001fefbd = t835;
    *(uint8_t*)0x7fff001fefbc = t836;
    *(uint8_t*)0x7fff001fefbb = t837;
    *(uint8_t*)0x7fff001fefba = t838;
    *(uint8_t*)0x7fff001fefb9 = t839;
    *(uint64_t*)0x7fff001fefb8 = v6439;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v6721;

    // 0x18039b3cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7397;

    // 0x18096ab65: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7430;

    // 0x18096ab76: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7451;

    // 0x1805ca38e: push rbp
    *(uint8_t*)0x7fff001fee37 = t833;
    *(uint8_t*)0x7fff001fee36 = t834;
    *(uint8_t*)0x7fff001fee35 = t835;
    *(uint8_t*)0x7fff001fee34 = t836;
    *(uint8_t*)0x7fff001fee33 = t837;
    *(uint8_t*)0x7fff001fee32 = t838;
    *(uint8_t*)0x7fff001fee31 = t839;
    *(uint64_t*)0x7fff001fee30 = v6439;

    // 0x1805ca3bd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf3962f437ee707e7;

    // 0x1805ca3d0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf3962f437ee707e8;

    // 0x1805ca3e6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x144bb44920216a70;

    // 0x1805ca3ed: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x1805ca405: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x144bb44920216a6f;

    // 0x1805ca40b: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1805ca489: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t840;
    *(uint8_t*)0x7fff001fed96 = t841;
    *(uint8_t*)0x7fff001fed95 = t842;
    *(uint8_t*)0x7fff001fed94 = t843;
    *(uint8_t*)0x7fff001fed93 = t844;
    *(uint8_t*)0x7fff001fed92 = t845;
    *(uint8_t*)0x7fff001fed91 = t846;
    *(uint64_t*)0x7fff001fed90 = v7653;

    // 0x1805ca4c8: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7559;

    // 0x1805ca51a: cmp r10, rcx
    *(bytes<0>*)<sym> = t847;

    // 0x1805ca525: and ecx, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x1805ca527: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t849;
    *(uint8_t*)0x7fff001fed7e = t850;
    *(uint8_t*)0x7fff001fed7d = t851;
    *(uint8_t*)0x7fff001fed7c = t852;
    *(uint8_t*)0x7fff001fed7b = t853;
    *(uint8_t*)0x7fff001fed7a = t854;
    *(uint8_t*)0x7fff001fed79 = t855;
    *(uint64_t*)0x7fff001fed78 = v7926;

    // 0x1805ca53c: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v7587;

    // 0x1805ca547: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t856;
    *(uint8_t*)0x7fff001fecd6 = t857;
    *(uint8_t*)0x7fff001fecd5 = t858;
    *(uint8_t*)0x7fff001fecd4 = t859;
    *(uint8_t*)0x7fff001fecd3 = t860;
    *(uint8_t*)0x7fff001fecd2 = t861;
    *(uint8_t*)0x7fff001fecd1 = t862;
    *(uint64_t*)0x7fff001fecd0 = v7961;

    // 0x1805ca552: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa1;
    *(uint8_t*)0x7fff001fed76 = 0x6b;
    *(uint8_t*)0x7fff001fed75 = 0xc9;
    *(uint8_t*)0x7fff001fed74 = 0x73;
    *(uint8_t*)0x7fff001fed73 = 0x24;
    *(uint8_t*)0x7fff001fed72 = 0x4b;
    *(uint8_t*)0x7fff001fed71 = 0xde;
    *(uint64_t*)0x7fff001fed70 = v7980;

    // 0x1805ca561: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t863;
    *(uint8_t*)0x7fff001fedf6 = t864;
    *(uint8_t*)0x7fff001fedf5 = t865;
    *(uint8_t*)0x7fff001fedf4 = t866;
    *(uint8_t*)0x7fff001fedf3 = t867;
    *(uint8_t*)0x7fff001fedf2 = t868;
    *(uint8_t*)0x7fff001fedf1 = t869;
    *(uint64_t*)0x7fff001fedf0 = v7995;

    // 0x1805ca569: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t870;
    *(uint8_t*)0x7fff001fedee = t871;
    *(uint8_t*)0x7fff001feded = t872;
    *(uint8_t*)0x7fff001fedec = t873;
    *(uint8_t*)0x7fff001fedeb = t874;
    *(uint8_t*)0x7fff001fedea = t875;
    *(uint8_t*)0x7fff001fede9 = t876;
    *(uint64_t*)0x7fff001fede8 = v8008;

    // 0x1805ca574: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t877;
    *(uint8_t*)0x7fff001fecfe = t878;
    *(uint8_t*)0x7fff001fecfd = t879;
    *(uint8_t*)0x7fff001fecfc = t880;
    *(uint8_t*)0x7fff001fecfb = t881;
    *(uint8_t*)0x7fff001fecfa = t882;
    *(uint8_t*)0x7fff001fecf9 = t883;
    *(uint64_t*)0x7fff001fecf8 = v8021;

    // 0x1805ca597: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t884;
    *(uint8_t*)0x7fff001fee16 = t885;
    *(uint8_t*)0x7fff001fee15 = t886;
    *(uint8_t*)0x7fff001fee14 = t887;
    *(uint8_t*)0x7fff001fee13 = t888;
    *(uint8_t*)0x7fff001fee12 = t889;
    *(uint8_t*)0x7fff001fee11 = t890;
    *(uint64_t*)0x7fff001fee10 = v8040;

    // 0x1805ca5a2: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t891;
    *(uint8_t*)0x7fff001fed1e = t892;
    *(uint8_t*)0x7fff001fed1d = t893;
    *(uint8_t*)0x7fff001fed1c = t894;
    *(uint8_t*)0x7fff001fed1b = t895;
    *(uint8_t*)0x7fff001fed1a = t896;
    *(uint8_t*)0x7fff001fed19 = t897;
    *(uint64_t*)0x7fff001fed18 = v8053;

    // 0x1805ca5b0: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8066;

    // 0x1805ca5be: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8079;

    // 0x1805ca5cc: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t898;
    *(uint8_t*)0x7fff001fed86 = t899;
    *(uint8_t*)0x7fff001fed85 = t900;
    *(uint8_t*)0x7fff001fed84 = t901;
    *(uint8_t*)0x7fff001fed83 = t902;
    *(uint8_t*)0x7fff001fed82 = t903;
    *(uint8_t*)0x7fff001fed81 = t904;
    *(uint64_t*)0x7fff001fed80 = v8092;

    // 0x1805ca5da: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8105;

    // 0x1805ca5e8: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8118;

    // 0x1805ca5ef: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t905;
    *(uint8_t*)0x7fff001fed0e = t906;
    *(uint8_t*)0x7fff001fed0d = t907;
    *(uint8_t*)0x7fff001fed0c = t908;
    *(uint8_t*)0x7fff001fed0b = t909;
    *(uint8_t*)0x7fff001fed0a = t910;
    *(uint8_t*)0x7fff001fed09 = t911;
    *(uint64_t*)0x7fff001fed08 = v7512;

    // 0x1805ca62d: movdqu xmm1, xmmword ptr [rax + r9]
    *(bytes<0>*)<sym> = t912;

    // 0x1805ca674: movdqu xmmword ptr [r10 + rax], xmm1
    *(uint8_t*)0x7fff001ff07f = v6669;
    *(uint8_t*)0x7fff001ff07e = v6670;
    *(uint8_t*)0x7fff001ff07d = v6671;
    *(uint8_t*)0x7fff001ff07c = v6672;
    *(uint8_t*)0x7fff001ff07b = v6673;
    *(uint8_t*)0x7fff001ff07a = v6674;
    *(uint8_t*)0x7fff001ff079 = v6675;
    *(uint8_t*)0x7fff001ff078 = v6676;
    *(uint8_t*)0x7fff001ff077 = v6647;
    *(uint8_t*)0x7fff001ff076 = v6648;
    *(uint8_t*)0x7fff001ff075 = v6649;
    *(uint8_t*)0x7fff001ff074 = v6650;
    *(uint8_t*)0x7fff001ff073 = v6651;
    *(uint8_t*)0x7fff001ff072 = v6652;
    *(uint8_t*)0x7fff001ff071 = v6653;
    *(uint128_t*)0x7fff001ff070 = v8193;

    // 0x1805ca6ab: movdqu xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1805ca6ba: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc31a292eb332497;

    // 0x1805ca6bd: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1805ca6ce: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc31a292eb332498;

    // 0x1805ca6fc: mov qword ptr [r8 + r13], rbx
    *(uint8_t*)0x7fff001fecc7 = t913;
    *(uint8_t*)0x7fff001fecc6 = t914;
    *(uint8_t*)0x7fff001fecc5 = t915;
    *(uint8_t*)0x7fff001fecc4 = t916;
    *(uint8_t*)0x7fff001fecc3 = t917;
    *(uint8_t*)0x7fff001fecc2 = t918;
    *(uint8_t*)0x7fff001fecc1 = t919;
    *(uint64_t*)0x7fff001fecc0 = v8034;

    // 0x1805ca707: mov qword ptr [rdi + r13], rbx
    *(uint8_t*)0x7fff001fecc7 = t913;
    *(uint8_t*)0x7fff001fecc6 = t914;
    *(uint8_t*)0x7fff001fecc5 = t915;
    *(uint8_t*)0x7fff001fecc4 = t916;
    *(uint8_t*)0x7fff001fecc3 = t917;
    *(uint8_t*)0x7fff001fecc2 = t918;
    *(uint8_t*)0x7fff001fecc1 = t919;
    *(uint64_t*)0x7fff001fecc0 = v8034;

    // 0x1805ca70b: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t913;
    *(uint8_t*)0x7fff001fed06 = t914;
    *(uint8_t*)0x7fff001fed05 = t915;
    *(uint8_t*)0x7fff001fed04 = t916;
    *(uint8_t*)0x7fff001fed03 = t917;
    *(uint8_t*)0x7fff001fed02 = t918;
    *(uint8_t*)0x7fff001fed01 = t919;
    *(uint64_t*)0x7fff001fed00 = v8034;

    // 0x1805ca733: mov qword ptr [rax + r13], rbx
    *(uint8_t*)0x7fff001fecc7 = t913;
    *(uint8_t*)0x7fff001fecc6 = t914;
    *(uint8_t*)0x7fff001fecc5 = t915;
    *(uint8_t*)0x7fff001fecc4 = t916;
    *(uint8_t*)0x7fff001fecc3 = t917;
    *(uint8_t*)0x7fff001fecc2 = t918;
    *(uint8_t*)0x7fff001fecc1 = t919;
    *(uint64_t*)0x7fff001fecc0 = v8034;

    // 0x1805ca78e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8574;

    // 0x1805ca796: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8593;

    // 0x1805ca79e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8608;

    // 0x1805ca7a5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8377;

    // 0x1805ca7b3: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v8648;

    // 0x1805ca7bb: lea eax, [rcx + 8]
    *(bytes<0>*)<sym> = t920;

    // 0x1805ca7be: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t921;

    // 0x1805ca7c9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t922;
    *(uint8_t*)0x7fff001fedbe = t923;
    *(uint8_t*)0x7fff001fedbd = t924;
    *(uint8_t*)0x7fff001fedbc = t925;
    *(uint8_t*)0x7fff001fedbb = t926;
    *(uint8_t*)0x7fff001fedba = t927;
    *(uint8_t*)0x7fff001fedb9 = t928;
    *(uint64_t*)0x7fff001fedb8 = v8667;

    // 0x1805ca7d3: cmp eax, 8
    *(bytes<0>*)<sym> = t929;

    // 0x1805ca7d9: add edi, ecx
    *(bytes<0>*)<sym> = t930;

    // 0x1805ca7ec: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t931;

    // 0x1805ca807: movzx eax, cl
    *(bytes<0>*)<sym> = t932;
    *(bytes<0>*)<sym> = t933;

    // 0x1805ca8b6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8987;

    // 0x1805ca8d2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9012;

    // 0x1805ca8f7: cmp r8, rcx
    *(bytes<0>*)<sym> = t934;

    // 0x1805ca8fd: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t935;
    *(uint8_t*)0x7fff001fee2b = t935;

    // 0x1805ca939: cmp r10, rcx
    *(bytes<0>*)<sym> = t936;

    // 0x1805ca940: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t937;
    *(uint8_t*)0x7fff001fee2c = t937;

    // 0x1805ca97d: cmp r10, rcx
    *(bytes<0>*)<sym> = t938;

    // 0x1805ca984: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t939;
    *(uint8_t*)0x7fff001fee2d = t939;

    // 0x1805ca9b4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t940;
    *(uint8_t*)0x7fff001fed26 = t941;
    *(uint8_t*)0x7fff001fed25 = t942;
    *(uint8_t*)0x7fff001fed24 = t943;
    *(uint8_t*)0x7fff001fed23 = t944;
    *(uint8_t*)0x7fff001fed22 = t945;
    *(uint8_t*)0x7fff001fed21 = t946;
    *(uint64_t*)0x7fff001fed20 = v9264;

    // 0x1805ca9d1: mov eax, r14d
    *(bytes<0>*)<sym> = t947;

    // 0x1805ca9d9: movzx eax, al
    *(bytes<0>*)<sym> = t948;
    *(bytes<0>*)<sym> = t949;

    // 0x1805ca9dc: and eax, r15d
    *(bytes<0>*)<sym> = t950;

    // 0x1805ca9df: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t951;
    *(uint8_t*)0x7fff001fedb6 = t952;
    *(uint8_t*)0x7fff001fedb5 = t953;
    *(uint8_t*)0x7fff001fedb4 = t954;
    *(uint8_t*)0x7fff001fedb3 = t955;
    *(uint8_t*)0x7fff001fedb2 = t956;
    *(uint8_t*)0x7fff001fedb1 = t957;
    *(uint64_t*)0x7fff001fedb0 = v9332;

    // 0x1805caa45: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xa3;
    *(uint8_t*)0x7fff001fedde = 0xd5;
    *(uint8_t*)0x7fff001feddd = 0x2f;
    *(uint8_t*)0x7fff001feddc = 0x9;
    *(uint8_t*)0x7fff001feddb = 0xf0;
    *(uint8_t*)0x7fff001fedda = 0xae;
    *(uint8_t*)0x7fff001fedd9 = 0x4e;
    *(uint64_t*)0x7fff001fedd8 = v9008;

    // 0x1805caa66: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9498;

    // 0x1805caa86: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t958;
    *(uint8_t*)0x7fff001fed4e = t959;
    *(uint8_t*)0x7fff001fed4d = t960;
    *(uint8_t*)0x7fff001fed4c = t961;
    *(uint8_t*)0x7fff001fed4b = t962;
    *(uint8_t*)0x7fff001fed4a = t963;
    *(uint8_t*)0x7fff001fed49 = t964;
    *(uint64_t*)0x7fff001fed48 = v9533;

    // 0x1805caa93: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9551;

    // 0x1805caad6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t965;
    *(uint8_t*)0x7fff001fed56 = t966;
    *(uint8_t*)0x7fff001fed55 = t967;
    *(uint8_t*)0x7fff001fed54 = t968;
    *(uint8_t*)0x7fff001fed53 = t969;
    *(uint8_t*)0x7fff001fed52 = t970;
    *(uint8_t*)0x7fff001fed51 = t971;
    *(uint64_t*)0x7fff001fed50 = v9626;

    // 0x1805caae0: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t972;
    *(uint8_t*)0x7fff001fee2e = t972;

    // 0x1805cab27: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t973;
    *(uint8_t*)0x7fff001fed5e = t974;
    *(uint8_t*)0x7fff001fed5d = t975;
    *(uint8_t*)0x7fff001fed5c = t976;
    *(uint8_t*)0x7fff001fed5b = t977;
    *(uint8_t*)0x7fff001fed5a = t978;
    *(uint8_t*)0x7fff001fed59 = t979;
    *(uint64_t*)0x7fff001fed58 = v9731;

    // 0x1805cab31: mov r8d, ecx
    *(bytes<0>*)<sym> = t980;

    // 0x1805cab34: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t980;

    // 0x1805cab63: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t981;
    *(uint8_t*)0x7fff001fed2e = t982;
    *(uint8_t*)0x7fff001fed2d = t983;
    *(uint8_t*)0x7fff001fed2c = t984;
    *(uint8_t*)0x7fff001fed2b = t985;
    *(uint8_t*)0x7fff001fed2a = t986;
    *(uint8_t*)0x7fff001fed29 = t987;
    *(uint64_t*)0x7fff001fed28 = v9810;

    // 0x1805cab70: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t988;
    *(uint8_t*)0x7fff001fed6e = t989;
    *(uint8_t*)0x7fff001fed6d = t990;
    *(uint8_t*)0x7fff001fed6c = t991;
    *(uint8_t*)0x7fff001fed6b = t992;
    *(uint8_t*)0x7fff001fed6a = t993;
    *(uint8_t*)0x7fff001fed69 = t994;
    *(uint64_t*)0x7fff001fed68 = v9396;

    // 0x1805cab7d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9515;

    // 0x1805cabf4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9986;

    // 0x1805cac26: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10043;

    // 0x1805cac3b: cmp r14, rcx
    *(bytes<0>*)<sym> = t995;

    // 0x1805cac41: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t996;
    *(uint8_t*)0x7fff001fee2f = t996;

    // 0x1805cac7f: cmp r14, rcx
    *(bytes<0>*)<sym> = t997;

    // 0x1805cac85: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10158;

    // 0x1805cacb8: mov edi, edx
    *(bytes<0>*)<sym> = t998;

    // 0x1805cacd0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t999;

    // 0x1805cacd7: mov dword ptr [rbp - 0x5c], r15d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t1000;
    *(uint32_t*)0x7fff001fedd4 = t1001;

    // 0x1805cad0c: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001fecc7 = t1002;
    *(uint8_t*)0x7fff001fecc6 = t1003;
    *(uint8_t*)0x7fff001fecc5 = t1004;
    *(uint8_t*)0x7fff001fecc4 = t1005;
    *(uint8_t*)0x7fff001fecc3 = t1006;
    *(uint8_t*)0x7fff001fecc2 = t1007;
    *(uint8_t*)0x7fff001fecc1 = t1008;
    *(uint64_t*)0x7fff001fecc0 = v10310;

    // 0x1805cad18: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xad;
    *(uint8_t*)0x7fff001fecc6 = 0x90;
    *(uint8_t*)0x7fff001fecc5 = 0x2;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0xaa;
    *(uint8_t*)0x7fff001fecc2 = 0x8b;
    *(uint8_t*)0x7fff001fecc1 = 0x1c;
    *(uint64_t*)0x7fff001fecc0 = v10327;

    // 0x1805cad6c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10430;

    // 0x1805cad76: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1009;
    *(uint8_t*)0x7fff001fedfe = t1010;
    *(uint8_t*)0x7fff001fedfd = t1011;
    *(uint8_t*)0x7fff001fedfc = t1012;
    *(uint8_t*)0x7fff001fedfb = t1013;
    *(uint8_t*)0x7fff001fedfa = t1014;
    *(uint8_t*)0x7fff001fedf9 = t1015;
    *(uint64_t*)0x7fff001fedf8 = v10454;

    // 0x1805cadbd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xad;
    *(uint8_t*)0x7fff001fee06 = 0x90;
    *(uint8_t*)0x7fff001fee05 = 0x2;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0xaa;
    *(uint8_t*)0x7fff001fee02 = 0x8b;
    *(uint8_t*)0x7fff001fee01 = 0x1c;
    *(uint64_t*)0x7fff001fee00 = v10531;

    // 0x1805cadd0: movzx ecx, al
    *(bytes<0>*)<sym> = t1016;
    *(bytes<0>*)<sym> = t1017;

    // 0x1805cadd6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t1018;
    *(uint8_t*)0x7fff001fede6 = t1019;
    *(uint8_t*)0x7fff001fede5 = t1020;
    *(uint8_t*)0x7fff001fede4 = t1021;
    *(uint8_t*)0x7fff001fede3 = t1022;
    *(uint8_t*)0x7fff001fede2 = t1023;
    *(uint8_t*)0x7fff001fede1 = t1024;
    *(uint64_t*)0x7fff001fede0 = v10575;

    // 0x1805cadeb: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t1025;
    *(uint8_t*)0x7fff001fee46 = t1026;
    *(uint8_t*)0x7fff001fee45 = t1027;
    *(uint8_t*)0x7fff001fee44 = t1028;
    *(uint8_t*)0x7fff001fee43 = t1029;
    *(uint8_t*)0x7fff001fee42 = t1030;
    *(uint8_t*)0x7fff001fee41 = t1031;
    *(uint64_t*)0x7fff001fee40 = v10462;

    // 0x1805cadee: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t1032;
    *(uint8_t*)0x7fff001fee7e = t1033;
    *(uint8_t*)0x7fff001fee7d = t1034;
    *(uint8_t*)0x7fff001fee7c = t1035;
    *(uint8_t*)0x7fff001fee7b = t1036;
    *(uint8_t*)0x7fff001fee7a = t1037;
    *(uint8_t*)0x7fff001fee79 = t1038;
    *(uint64_t*)0x7fff001fee78 = v10599;

    // 0x1805cae5e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x5d;
    *(uint8_t*)0x7fff001fedf6 = 0x7c;
    *(uint8_t*)0x7fff001fedf5 = 0xe5;
    *(uint8_t*)0x7fff001fedf4 = 0x10;
    *(uint8_t*)0x7fff001fedf3 = 0x24;
    *(uint8_t*)0x7fff001fedf2 = 0xb9;
    *(uint8_t*)0x7fff001fedf1 = 0x80;
    *(uint64_t*)0x7fff001fedf0 = v10716;

    // 0x1805cae6f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x25;
    *(uint8_t*)0x7fff001fedee = 0xd3;
    *(uint8_t*)0x7fff001feded = 0x50;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x49;
    *(uint8_t*)0x7fff001fedea = 0x28;
    *(uint8_t*)0x7fff001fede9 = 0x16;
    *(uint64_t*)0x7fff001fede8 = v10736;

    // 0x1805cae76: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t1039;
    *(uint8_t*)0x7fff001fee16 = t1040;
    *(uint8_t*)0x7fff001fee15 = t1041;
    *(uint8_t*)0x7fff001fee14 = t1042;
    *(uint8_t*)0x7fff001fee13 = t1043;
    *(uint8_t*)0x7fff001fee12 = t1044;
    *(uint8_t*)0x7fff001fee11 = t1045;
    *(uint64_t*)0x7fff001fee10 = v10755;

    // 0x1805caeb3: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t1046;
    *(uint8_t*)0x7fff001feebe = t1047;
    *(uint8_t*)0x7fff001feebd = t1048;
    *(uint8_t*)0x7fff001feebc = t1049;
    *(uint8_t*)0x7fff001feebb = t1050;
    *(uint8_t*)0x7fff001feeba = t1051;
    *(uint8_t*)0x7fff001feeb9 = t1052;
    *(uint64_t*)0x7fff001feeb8 = v10863;

    // 0x1805caf2e: cmp rax, r12
    *(bytes<0>*)<sym> = 0x48;

    // 0x1805caf7c: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t1053;
    *(uint8_t*)0x7fff001feec6 = t1054;
    *(uint8_t*)0x7fff001feec5 = t1055;
    *(uint8_t*)0x7fff001feec4 = t1056;
    *(uint8_t*)0x7fff001feec3 = t1057;
    *(uint8_t*)0x7fff001feec2 = t1058;
    *(uint8_t*)0x7fff001feec1 = t1059;
    *(uint64_t*)0x7fff001feec0 = v11145;

    // 0x1805cafab: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t1060;
    *(uint8_t*)0x7fff001feee6 = t1061;
    *(uint8_t*)0x7fff001feee5 = t1062;
    *(uint8_t*)0x7fff001feee4 = t1063;
    *(uint8_t*)0x7fff001feee3 = t1064;
    *(uint8_t*)0x7fff001feee2 = t1065;
    *(uint8_t*)0x7fff001feee1 = t1066;
    *(uint64_t*)0x7fff001feee0 = v11207;

    // 0x1805cafb2: pshufd xmm2, xmm1, 0xee
    *(bytes<0>*)<sym> = t1067;

    // 0x1805cafd5: mov ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t980;

    // 0x1805cafdb: mov edi, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t1001;

    // 0x1805cafeb: mov ebx, ecx
    *(bytes<0>*)<sym> = t1068;

    // 0x1805caffa: mov r13d, edi
    *(bytes<0>*)<sym> = t1069;

    // 0x1805cb008: movzx edi, cl
    *(bytes<0>*)<sym> = t1070;
    *(bytes<0>*)<sym> = t1071;

    // 0x1805cb00b: and edi, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t1072;

    // 0x1805cb058: mov qword ptr [r15 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = t1073;
    *(uint8_t*)0x7fff001fef86 = t1074;
    *(uint8_t*)0x7fff001fef85 = t1075;
    *(uint8_t*)0x7fff001fef84 = t1076;
    *(uint8_t*)0x7fff001fef83 = t1077;
    *(uint8_t*)0x7fff001fef82 = t1078;
    *(uint8_t*)0x7fff001fef81 = t1079;
    *(uint64_t*)0x7fff001fef80 = v11435;

    // 0x1805cb05f: mov qword ptr [r15 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t1080;
    *(uint8_t*)0x7fff001fef8e = t1081;
    *(uint8_t*)0x7fff001fef8d = t1082;
    *(uint8_t*)0x7fff001fef8c = t1083;
    *(uint8_t*)0x7fff001fef8b = t1084;
    *(uint8_t*)0x7fff001fef8a = t1085;
    *(uint8_t*)0x7fff001fef89 = t1086;
    *(uint64_t*)0x7fff001fef88 = v11443;

    // 0x1805cb08a: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1087;
    *(uint8_t*)0x7fff001fefb6 = t1088;
    *(uint8_t*)0x7fff001fefb5 = t1089;
    *(uint8_t*)0x7fff001fefb4 = t1090;
    *(uint8_t*)0x7fff001fefb3 = t1091;
    *(uint8_t*)0x7fff001fefb2 = t1092;
    *(uint8_t*)0x7fff001fefb1 = t1093;
    *(uint64_t*)0x7fff001fefb0 = v11499;

    // 0x1805cb0a6: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t1094;
    *(uint8_t*)0x7fff001fefbe = t1095;
    *(uint8_t*)0x7fff001fefbd = t1096;
    *(uint8_t*)0x7fff001fefbc = t1097;
    *(uint8_t*)0x7fff001fefbb = t1098;
    *(uint8_t*)0x7fff001fefba = t1099;
    *(uint8_t*)0x7fff001fefb9 = t1100;
    *(uint64_t*)0x7fff001fefb8 = v11534;

    // 0x1805cb0e6: mov qword ptr [r15 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v11600;

    // 0x1805cb0ed: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v11608;

    // 0x1805cb130: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1101;
    *(uint8_t*)0x7fff001fefde = t1102;
    *(uint8_t*)0x7fff001fefdd = t1103;
    *(uint8_t*)0x7fff001fefdc = t1104;
    *(uint8_t*)0x7fff001fefdb = t1105;
    *(uint8_t*)0x7fff001fefda = t1106;
    *(uint8_t*)0x7fff001fefd9 = t1107;
    *(uint64_t*)0x7fff001fefd8 = v11678;

    // 0x1805cb14b: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1108;
    *(uint8_t*)0x7fff001fefe6 = t1109;
    *(uint8_t*)0x7fff001fefe5 = t1110;
    *(uint8_t*)0x7fff001fefe4 = t1111;
    *(uint8_t*)0x7fff001fefe3 = t1112;
    *(uint8_t*)0x7fff001fefe2 = t1113;
    *(uint8_t*)0x7fff001fefe1 = t1114;
    *(uint64_t*)0x7fff001fefe0 = v11707;

    // 0x18039bfc5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x18039bfca;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t1115;

    // 0x18039bfd2: call 0x180185c19
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x18039bfd7;

    // 0x180185c19: push r15
    *(uint8_t*)0x7fff001feff7 = t1116;
    *(uint8_t*)0x7fff001feff6 = t1117;
    *(uint8_t*)0x7fff001feff5 = t1118;
    *(uint8_t*)0x7fff001feff4 = t1119;
    *(uint8_t*)0x7fff001feff3 = t1120;
    *(uint8_t*)0x7fff001feff2 = t1121;
    *(uint8_t*)0x7fff001feff1 = t1122;
    *(uint64_t*)0x7fff001feff0 = v11980;

    // 0x180185c1b: push r14
    *(uint8_t*)0x7fff001fefef = t1123;
    *(uint8_t*)0x7fff001fefee = t1124;
    *(uint8_t*)0x7fff001fefed = t1125;
    *(uint8_t*)0x7fff001fefec = t1126;
    *(uint8_t*)0x7fff001fefeb = t1127;
    *(uint8_t*)0x7fff001fefea = t1128;
    *(uint8_t*)0x7fff001fefe9 = t1129;
    *(uint64_t*)0x7fff001fefe8 = v11984;

    // 0x180185c1d: push r13
    *(uint8_t*)0x7fff001fefe7 = t1130;
    *(uint8_t*)0x7fff001fefe6 = t1131;
    *(uint8_t*)0x7fff001fefe5 = t1132;
    *(uint8_t*)0x7fff001fefe4 = t1133;
    *(uint8_t*)0x7fff001fefe3 = t1134;
    *(uint8_t*)0x7fff001fefe2 = t1135;
    *(uint8_t*)0x7fff001fefe1 = t1136;
    *(uint64_t*)0x7fff001fefe0 = v12004;

    // 0x180185c1f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11994;

    // 0x180185c21: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1137;
    *(uint8_t*)0x7fff001fefd6 = t1138;
    *(uint8_t*)0x7fff001fefd5 = t1139;
    *(uint8_t*)0x7fff001fefd4 = t1140;
    *(uint8_t*)0x7fff001fefd3 = t1141;
    *(uint8_t*)0x7fff001fefd2 = t1142;
    *(uint8_t*)0x7fff001fefd1 = t1143;
    *(uint64_t*)0x7fff001fefd0 = v12000;

    // 0x180185c22: push rdi
    *(uint8_t*)0x7fff001fefcf = t1144;
    *(uint8_t*)0x7fff001fefce = t1145;
    *(uint8_t*)0x7fff001fefcd = t1146;
    *(uint8_t*)0x7fff001fefcc = t1147;
    *(uint8_t*)0x7fff001fefcb = t1148;
    *(uint8_t*)0x7fff001fefca = t1149;
    *(uint8_t*)0x7fff001fefc9 = t1150;
    *(uint64_t*)0x7fff001fefc8 = v11958;

    // 0x180185c23: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1151;
    *(uint8_t*)0x7fff001fefc6 = t1152;
    *(uint8_t*)0x7fff001fefc5 = t1153;
    *(uint8_t*)0x7fff001fefc4 = t1154;
    *(uint8_t*)0x7fff001fefc3 = t1155;
    *(uint8_t*)0x7fff001fefc2 = t1156;
    *(uint8_t*)0x7fff001fefc1 = t1157;
    *(uint64_t*)0x7fff001fefc0 = v12015;

    // 0x180185c24: push rbx
    *(uint8_t*)0x7fff001fefbf = t1158;
    *(uint8_t*)0x7fff001fefbe = t1159;
    *(uint8_t*)0x7fff001fefbd = t1160;
    *(uint8_t*)0x7fff001fefbc = t1161;
    *(uint8_t*)0x7fff001fefbb = t1162;
    *(uint8_t*)0x7fff001fefba = t1163;
    *(uint8_t*)0x7fff001fefb9 = t1164;
    *(uint64_t*)0x7fff001fefb8 = v11992;

    // 0x180185cb5: test r8, r8
    *(bytes<0>*)<sym> = v12143;

    // 0x180185cb8: mov qword ptr [rsp + 0x28], r8
    *(uint8_t*)0x7fff001fef9f = t1165;
    *(uint8_t*)0x7fff001fef9e = t1166;
    *(uint8_t*)0x7fff001fef9d = t1167;
    *(uint8_t*)0x7fff001fef9c = t1168;
    *(uint8_t*)0x7fff001fef9b = t1169;
    *(uint8_t*)0x7fff001fef9a = t1170;
    *(uint8_t*)0x7fff001fef99 = t1171;
    *(uint64_t*)0x7fff001fef98 = v12143;

    // 0x180185eb2: call rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x18;
    *(uint8_t*)0x7fff001fef69 = 0x5e;
    *(uint64_t*)0x7fff001fef68 = 0x180185eb4;

    // 0xe3bee1d917f3c015: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1172;
    *(uint8_t*)0xe3bee1d917f3c015 = t1172;

    // 0xe3bee1d917f3c017: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1173;
    *(uint8_t*)0xe3bee1d917f3c015 = t1173;

    // 0xe3bee1d917f3c019: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1174;
    *(uint8_t*)0xe3bee1d917f3c015 = t1174;

    // 0xe3bee1d917f3c01b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1175;
    *(uint8_t*)0xe3bee1d917f3c015 = t1175;

    // 0xe3bee1d917f3c01d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1176;
    *(uint8_t*)0xe3bee1d917f3c015 = t1176;

    // 0xe3bee1d917f3c01f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1177;
    *(uint8_t*)0xe3bee1d917f3c015 = t1177;

    // 0xe3bee1d917f3c021: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1178;
    *(uint8_t*)0xe3bee1d917f3c015 = t1178;

    // 0xe3bee1d917f3c023: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1179;
    *(uint8_t*)0xe3bee1d917f3c015 = t1179;

    // 0xe3bee1d917f3c025: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1180;
    *(uint8_t*)0xe3bee1d917f3c015 = t1180;

    // 0xe3bee1d917f3c027: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1181;
    *(uint8_t*)0xe3bee1d917f3c015 = t1181;

    // 0xe3bee1d917f3c029: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1182;
    *(uint8_t*)0xe3bee1d917f3c015 = t1182;

    // 0xe3bee1d917f3c02b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1183;
    *(uint8_t*)0xe3bee1d917f3c015 = t1183;

    // 0xe3bee1d917f3c02d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1184;
    *(uint8_t*)0xe3bee1d917f3c015 = t1184;

    // 0xe3bee1d917f3c02f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1185;
    *(uint8_t*)0xe3bee1d917f3c015 = t1185;

    // 0xe3bee1d917f3c031: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1186;
    *(uint8_t*)0xe3bee1d917f3c015 = t1186;

    // 0xe3bee1d917f3c033: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1187;
    *(uint8_t*)0xe3bee1d917f3c015 = t1187;

    // 0xe3bee1d917f3c035: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1188;
    *(uint8_t*)0xe3bee1d917f3c015 = t1188;

    // 0xe3bee1d917f3c037: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1189;
    *(uint8_t*)0xe3bee1d917f3c015 = t1189;

    // 0xe3bee1d917f3c039: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1190;
    *(uint8_t*)0xe3bee1d917f3c015 = t1190;

    // 0xe3bee1d917f3c03b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1191;
    *(uint8_t*)0xe3bee1d917f3c015 = t1191;

    // 0xe3bee1d917f3c03d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1192;
    *(uint8_t*)0xe3bee1d917f3c015 = t1192;

    // 0xe3bee1d917f3c03f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1193;
    *(uint8_t*)0xe3bee1d917f3c015 = t1193;

    // 0xe3bee1d917f3c041: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1194;
    *(uint8_t*)0xe3bee1d917f3c015 = t1194;

    // 0xe3bee1d917f3c043: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1195;
    *(uint8_t*)0xe3bee1d917f3c015 = t1195;

    // 0xe3bee1d917f3c045: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1196;
    *(uint8_t*)0xe3bee1d917f3c015 = t1196;

    // 0xe3bee1d917f3c047: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1197;
    *(uint8_t*)0xe3bee1d917f3c015 = t1197;

    // 0xe3bee1d917f3c049: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1198;
    *(uint8_t*)0xe3bee1d917f3c015 = t1198;

    // 0xe3bee1d917f3c04b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1199;
    *(uint8_t*)0xe3bee1d917f3c015 = t1199;

    // 0xe3bee1d917f3c04d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1200;
    *(uint8_t*)0xe3bee1d917f3c015 = t1200;

    // 0xe3bee1d917f3c04f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1201;
    *(uint8_t*)0xe3bee1d917f3c015 = t1201;

    // 0xe3bee1d917f3c051: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1202;
    *(uint8_t*)0xe3bee1d917f3c015 = t1202;

    // 0xe3bee1d917f3c053: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1203;
    *(uint8_t*)0xe3bee1d917f3c015 = t1203;

    // 0xe3bee1d917f3c055: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1204;
    *(uint8_t*)0xe3bee1d917f3c015 = t1204;

    // 0xe3bee1d917f3c057: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1205;
    *(uint8_t*)0xe3bee1d917f3c015 = t1205;

    // 0xe3bee1d917f3c059: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1206;
    *(uint8_t*)0xe3bee1d917f3c015 = t1206;

    // 0xe3bee1d917f3c05b: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1207;
    *(uint8_t*)0xe3bee1d917f3c015 = t1207;

    // 0xe3bee1d917f3c05d: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1208;
    *(uint8_t*)0xe3bee1d917f3c015 = t1208;

    // 0xe3bee1d917f3c05f: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1209;
    *(uint8_t*)0xe3bee1d917f3c015 = t1209;

    // 0xe3bee1d917f3c061: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1210;
    *(uint8_t*)0xe3bee1d917f3c015 = t1210;

    // 0xe3bee1d917f3c063: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1211;
    *(uint8_t*)0xe3bee1d917f3c015 = t1211;

    // 0xe3bee1d917f3c065: add byte ptr [rax], al
    *(uint8_t*)0xe3bee1d917f3c015 = t1212;
    *(uint8_t*)0xe3bee1d917f3c015 = t1212;
```
