# Devirtualized pseudocode — chain bdll_1804030ec

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1804030ec` |
| seed | `0xa555fdecbacacbe6` |
| insns_emulated | `4000` |
| expected_insns | `1489` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x72be157378b98f1b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2276 |
| raw mem_writes | 5049 |
| stmts after lifting | 4449 |
| constant-only writes before fold | 2483 |
| constant-only writes after fold  | 2483 |
| byte-stores coalesced | 209 |
| stmts killed by DCE | 1875 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.19 |

## Final register state (meta.final_regs)

```
   rax = 0x1a7219e5c171a142
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x72be157378b98f1d
```

## CSE common sub-expressions

```
    t1 = (v2861 + v2055)
    t2 = (v2932 - v2911)
    t3 = (v2942 + v2934)
    t4 = (v3018 ^ v2992)
    t5 = (v3638 * v2805)
    t6 = zext<?>(v3644)
    t7 = zext<?>(v3647)
    t8 = zext<?>(v3657)
    t9 = zext<?>(v3660)
   t10 = zext<?>(v3668)
   t11 = zext<?>(v3671)
   t12 = concat(extract<63:16>(v3648), (extract<15:0>(v3647) + zext<?>(v3681)))
   t13 = zext<?>(v3695)
   t14 = zext<?>(v3703)
   t15 = zext<?>(v3711)
   t16 = zext<?>(v3730)
   t17 = zext<?>(v3733)
   t18 = concat(extract<63:8>(v3741), (extract<7:0>(v3733) ^ extract<7:0>(v3711)))
   t19 = zext<?>(v3750)
   t20 = (v3755 ^ v3753)
   t21 = (v3757 * v3753)
   t22 = (v3768 >> 0x3c)
   t23 = (v3777 >> 0x20)
   t24 = (v3779 >> (zext<64>(extract<7:0>(v3770)) & 0x3f))
   t25 = concat(extract<63:8>(v3741), ((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)))
   t26 = concat(extract<63:8>(v3741), (((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)) ^ extract<7:0>(v3711)))
   t27 = (v3786 ^ v3764)
   t28 = (v3807 * v3753)
   t29 = (v3820 ^ v3818)
   t30 = (v3822 * v3818)
   t31 = (v3833 >> 0x3c)
   t32 = (v3842 >> 0x20)
   t33 = (v3844 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t34 = (v3851 ^ v3829)
   t35 = (v3858 * v3818)
   t36 = (v3865 ^ v3814)
   t37 = (v3889 ^ v3876)
   t38 = (v3891 * v3876)
   t39 = (v3902 >> 0x3c)
   t40 = (v3911 >> 0x20)
   t41 = (v3913 >> (zext<64>(extract<7:0>(v3904)) & 0x3f))
   t42 = (v3927 ^ v3869)
   t43 = (v3920 ^ v3898)
   t44 = (v3936 * v3876)
   t45 = (v3943 ^ v3814)
   t46 = (v3751 ^ v3954)
   t47 = (v3956 * v3954)
   t48 = (v3967 >> 0x3c)
   t49 = (v3976 >> 0x20)
   t50 = (v3978 >> (zext<64>(extract<7:0>(v3969)) & 0x3f))
   t51 = (v3992 ^ v3947)
   t52 = (v3994 | v3929)
   t53 = (v3985 ^ v3963)
   t54 = (v4008 * v3954)
   t55 = (v4015 ^ v3814)
   t56 = (v4026 ^ v4019)
   t57 = (v4028 | v4001)
   t58 = concat(extract<63:8>(v3741), ~((((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)) ^ extract<7:0>(v3711))))
   t59 = concat(0x0, ((v4040 == 0) ? 0x1 : 0x0))
   t60 = concat(0x0, (((v4040 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)) ^ extract<7:0>(v3711)))))
   t61 = concat(extract<63:8>(v4068), (extract<7:0>(v3733) ^ (((v4040 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)) ^ extract<7:0>(v3711))))))
   t62 = concat(extract<63:8>(v4068), ((extract<7:0>(v3733) ^ (((v4040 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)) ^ extract<7:0>(v3711))))) & extract<7:0>(v3733)))
   t63 = concat(extract<63:8>(v4068), (((extract<7:0>(v3733) ^ (((v4040 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)) ^ extract<7:0>(v3711))))) & extract<7:0>(v3733)) ^ (((v4040 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)) ^ extract<7:0>(v3711))))))
   t64 = zext<?>(v4133)
   t65 = (v3630 * v4134)
   t66 = (v4117 + v4147)
   t67 = (v5378 * v4134)
   t68 = (v5433 + v5441)
   t69 = (v6487 * v6495)
   t70 = (v6501 + v6497)
   t71 = (v6509 - v6577)
   t72 = (v6579 - v6573)
   t73 = (v6603 + v6595)
   t74 = zext<?>(v6649)
   t75 = zext<?>(v6652)
   t76 = zext<?>(v6691)
   t77 = zext<?>(v6696)
   t78 = concat(0x0, (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v6721)
   t80 = zext<?>(v6738)
   t81 = (v6730 << 0x1c)
   t82 = (v6653 | v6746)
   t83 = concat(0x0, (((~(v6769) & ~(v6773)) == 1) ? 0x1 : 0x0))
   t84 = concat(extract<63:8>(v6746), ((v6782 == 1) ? 0x1 : 0x0))
   t85 = concat(0x0, ((((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0) & ((v6782 == 1) ? 0x1 : 0x0)))
   t86 = concat(0x0, (((((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0) & ((v6782 == 1) ? 0x1 : 0x0)) | (((~(v6769) & ~(v6773)) == 1) ? 0x1 : 0x0)))
   t87 = (v6808 & v6753)
   t88 = zext<?>(v6818)
   t89 = (v6819 << 0x38)
   t90 = (v6810 | v6821)
   t91 = (v6835 - v6828)
   t92 = (v6828 - v6845)
   t93 = (v6837 * v6495)
   t94 = (v6855 + v6847)
   t95 = zext<?>(v6869)
   t96 = zext<?>(v6872)
   t97 = concat(extract<63:8>(v6880), (extract<7:0>(v6872) & 0x52))
   t98 = zext<?>(v6889)
   t99 = zext<?>(v6894)
  t100 = concat(extract<63:8>(v6890), (extract<7:0>((v6873 + v6626)) - extract<7:0>((v6882 + v6882))))
  t101 = concat(extract<63:8>(v6892), (extract<7:0>((v6873 + v6626)) & 0x1f))
  t102 = concat(extract<63:8>(v6873), (extract<7:0>(v6872) >> 0x5))
  t103 = concat(extract<63:8>(v6880), ((extract<7:0>(v6872) & 0x52) >> 0x4))
  t104 = concat(extract<63:8>(v6873), (((extract<7:0>(v6872) >> 0x5) + 0x2) + zext<?>(v6950)))
  t105 = concat(extract<63:8>(v6890), ((extract<7:0>((v6873 + v6626)) - extract<7:0>((v6882 + v6882))) & 0x1f))
  t106 = concat(extract<63:8>(v6873), ((((extract<7:0>(v6872) >> 0x5) + 0x2) + zext<?>(v6950)) - (((extract<7:0>(v6872) & 0x52) >> 0x4) + zext<?>(v6973))))
  t107 = concat(extract<63:8>(v6873), (((((extract<7:0>(v6872) >> 0x5) + 0x2) + zext<?>(v6950)) - (((extract<7:0>(v6872) & 0x52) >> 0x4) + zext<?>(v6973))) << 0x5))
  t108 = concat(extract<63:8>(v6873), ((((((extract<7:0>(v6872) >> 0x5) + 0x2) + zext<?>(v6950)) - (((extract<7:0>(v6872) & 0x52) >> 0x4) + zext<?>(v6973))) << 0x5) | ((extract<7:0>((v6873 + v6626)) - extract<7:0>((v6882 + v6882))) & 0x1f)))
  t109 = zext<?>(v7005)
  t110 = zext<?>(v7021)
  t111 = zext<?>(v7029)
  t112 = zext<?>(v7038)
  t113 = zext<?>(v7043)
  t114 = zext<?>(v7056)
  t115 = zext<?>(v7064)
  t116 = zext<?>(v7072)
  t117 = concat(extract<63:16>(v7073), (extract<15:0>(v7072) + zext<?>(v7082)))
  t118 = zext<?>(v7096)
  t119 = concat(extract<63:16>(v7073), ((extract<15:0>(v7072) + zext<?>(v7082)) - zext<?>(v7106)))
  t120 = zext<?>(v7120)
  t121 = zext<?>(v7128)
  t122 = (v7164 * v6495)
  t123 = (v7182 + v7190)
  t124 = zext<?>(v7225)
  t125 = zext<?>(v7242)
  t126 = zext<?>(v7257)
  t127 = zext<?>(v7260)
  t128 = concat(extract<63:16>(v7276), (extract<15:0>(v7242) + zext<?>(v7270)))
  t129 = zext<?>(v7286)
  t130 = zext<?>(v7338)
  t131 = (v7693 ^ v7691)
  t132 = (v7695 * v7691)
  t133 = (v7706 >> 0x3c)
  t134 = (v7715 >> 0x20)
  t135 = (v7717 >> (zext<64>(extract<7:0>(v7708)) & 0x3f))
  t136 = (v7724 ^ v7702)
  t137 = (v7741 * v7691)
  t138 = (v7754 ^ v7752)
  t139 = (v7756 * v7752)
  t140 = (v7767 >> 0x3c)
  t141 = (v7776 >> 0x20)
  t142 = (v7778 >> (zext<64>(extract<7:0>(v7769)) & 0x3f))
  t143 = (v7785 ^ v7763)
  t144 = (v7792 * v7752)
  t145 = (v7799 ^ v7748)
  t146 = (v7812 ^ v7810)
  t147 = (v7814 * v7810)
  t148 = (v7825 >> 0x3c)
  t149 = (v7834 >> 0x20)
  t150 = (v7836 >> (zext<64>(extract<7:0>(v7827)) & 0x3f))
  t151 = (v7850 ^ v7803)
  t152 = (v7843 ^ v7821)
  t153 = (v7859 * v7810)
  t154 = (v7866 ^ v7748)
  t155 = (v7877 ^ v7870)
  t156 = (v7879 | v7852)
  t157 = concat(extract<63:8>(v7950), ((v7955 == 1) ? 0x1 : 0x0))
  t158 = (v7961 ^ v7959)
  t159 = (v7963 * v7959)
  t160 = (v7974 >> 0x3c)
  t161 = (v7983 >> 0x20)
  t162 = (v7985 >> (zext<64>(extract<7:0>(v7976)) & 0x3f))
  t163 = (v7992 ^ v7970)
  t164 = (v7999 * v7959)
  t165 = concat(extract<63:8>(v7950), 0x0)
  t166 = (v8006 ^ v7748)
  t167 = concat(0x0, ((v8039 == 1) ? 0x1 : 0x0))
  t168 = (v8045 ^ v8043)
  t169 = (v8047 * v8043)
  t170 = (v8058 >> 0x3c)
  t171 = (v8067 >> 0x20)
  t172 = (v8069 >> (zext<64>(extract<7:0>(v8060)) & 0x3f))
  t173 = (v8076 ^ v8054)
  t174 = (v8103 * v8043)
  t175 = (v8110 ^ v7748)
  t176 = (v8114 + v7915)
  t177 = (v8179 + v8129)
  t178 = concat(extract<63:8>(v8542), 0x0)
  t179 = zext<?>(v9003)
  t180 = zext<?>(v9006)
  t181 = zext<?>(v9017)
  t182 = (v9059 * v9061)
  t183 = (v9067 - v9044)
  t184 = (v9091 - v9044)
  t185 = concat(0x0, ((0x786e + extract<15:0>(v7242)) + zext<?>(v9138)))
  t186 = zext<?>(v9163)
  t187 = zext<?>(v9171)
  t188 = (v9179 - v9044)
  t189 = (v9305 - v9307)
  t190 = (v9326 + v9307)
  t191 = (v9351 ^ v9387)
  t192 = (v9379 ^ v9387)
  t193 = (v9389 - v9330)
  t194 = (v9396 - v9330)
  t195 = (v9610 + v9602)
  t196 = (v9641 - v9620)
  t197 = (v9657 + v9649)
  t198 = (v9676 - v9620)
  t199 = (v9706 + v9698)
  t200 = (v9716 + v9620)
  t201 = (v9861 * v9863)
  t202 = (v10174 - v9877)
  t203 = (v10194 - v9877)
  t204 = (v10224 - v9877)
  t205 = (v10416 * v10418)
  t206 = (v10836 ^ v10696)
  t207 = concat(extract<63:8>(v10844), 0x1)
  t208 = (v11287 ^ v11285)
  t209 = (v11289 * v11285)
  t210 = (v11300 >> 0x3c)
  t211 = (v11309 >> 0x20)
  t212 = (v11311 >> (zext<64>(extract<7:0>(v11302)) & 0x3f))
  t213 = (v11318 ^ v11296)
  t214 = (v11325 * v11285)
  t215 = (v11338 ^ v11336)
  t216 = (v11340 * v11336)
  t217 = (v11351 >> 0x3c)
  t218 = (v11360 >> 0x20)
  t219 = (v11362 >> (zext<64>(extract<7:0>(v11353)) & 0x3f))
  t220 = (v11369 ^ v11347)
  t221 = (v11376 * v11336)
  t222 = (v11383 ^ v11332)
  t223 = (v11398 ^ v11396)
  t224 = (v11400 * v11396)
  t225 = (v11411 >> 0x3c)
  t226 = (v11420 >> 0x20)
  t227 = (v11422 >> (zext<64>(extract<7:0>(v11413)) & 0x3f))
  t228 = (v11436 ^ v11387)
  t229 = (v11429 ^ v11407)
  t230 = (v11458 * v11396)
  t231 = (v11465 ^ v11394)
  t232 = (v11489 ^ v11487)
  t233 = (v11491 * v11487)
  t234 = (v11502 >> 0x3c)
  t235 = (v11511 >> 0x20)
  t236 = (v11513 >> (zext<64>(extract<7:0>(v11504)) & 0x3f))
  t237 = (v11527 ^ v11469)
  t238 = (v11520 ^ v11498)
  t239 = (v11547 * v11487)
  t240 = (v11554 ^ v11394)
  t241 = (v11565 ^ v11558)
  t242 = (v11529 | v11445)
  t243 = (v11598 | v11567)
  t244 = concat(0x0, ((v11610 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v11616)
  t246 = (v12377 | v12370)
  t247 = (v12440 | v12384)
  t248 = (v12465 * v12447)
  t249 = (v12471 + v12467)
  t250 = zext<?>(v12867)
  t251 = zext<?>(v12870)
  t252 = zext<?>(v12878)
  t253 = zext<?>(v12881)
  t254 = (v12889 >> 0x17)
  t255 = zext<?>(v12898)
  t256 = zext<?>(v12901)
  t257 = zext<?>(v12917)
  t258 = zext<?>(v12928)
  t259 = (v12918 << 0x17)
  t260 = (v12936 | v12882)
  t261 = (v12950 >> 0x2e)
  t262 = zext<?>(v12973)
  t263 = (v13003 & v12943)
  t264 = (v12974 << 0x2e)
  t265 = (v13005 - v13059)
  t266 = (v13061 + v13012)
  t267 = (v13159 ^ v13157)
  t268 = (v13161 * v13157)
  t269 = (v13172 >> 0x3c)
  t270 = (v13181 >> 0x20)
  t271 = (v13183 >> (zext<64>(extract<7:0>(v13174)) & 0x3f))
  t272 = (v13190 ^ v13168)
  t273 = (v13219 * v13157)
  t274 = (v13226 ^ v11394)
  t275 = (v13276 - v13268)
  t276 = (v13286 + v13278)
  t277 = (v13288 * v13296)
  t278 = (v13298 + v13268)
  t279 = (v13368 - v13302)
  t280 = (v13361 - v13302)
  t281 = (v13382 - v13378)
  t282 = (v13438 + v13390)
  t283 = (v13483 + v13302)
  t284 = (v13493 - v13302)
  t285 = (v13495 - v13378)
  t286 = (v13519 - v13485)
  t287 = (v13511 - v13529)
  t288 = (v13541 + v13533)
  t289 = (v13485 + v12498)
  t290 = (v13551 + v13529)
  t291 = (v13567 + v13559)
  t292 = (v13621 >> 0x30)
  t293 = (v13661 - v13623)
  t294 = (v13677 * v13687)
  t295 = (v13705 + v13653)
  t296 = (v13730 & v13728)
  t297 = (0x8 + v11283)
  t298 = (v13739 & v13728)
  t299 = (v13750 - v13748)
  t300 = (v13296 | v13262)
  t301 = (v11283 >> 0x28)
  t302 = zext<?>(v13786)
  t303 = (v13787 << 0x28)
  t304 = (v13795 | v13741)
  t305 = (v13802 - v13748)
  t306 = (v13819 * v13764)
  t307 = (v13831 + v13827)
  t308 = (v13860 ^ v10696)
  t309 = (v13752 - v13841)
  t310 = (v13841 + v13748)
  t311 = (v13891 * v13868)
  t312 = (v13868 - v13883)
  t313 = (v13893 - v13883)
  t314 = (v13833 + v13922)
  t315 = (v13897 - v13922)
  t316 = (v13905 - v13922)
  t317 = (v13928 + v13954)
  t318 = (v13944 - v13954)
  t319 = (v14010 & v14018)
  t320 = (v14027 - v14020)
  t321 = (v14037 | v13764)
  t322 = (v14050 * v14029)
  t323 = (v14070 - v14020)
  t324 = (v14078 - v14057)
  t325 = (v14094 + v14086)
  t326 = (v14020 + v14057)
  t327 = (v14029 - v14057)
  t328 = (v14104 + v14122)
  t329 = (v14134 - v14122)
  t330 = (v14169 - v14018)
  t331 = (v14171 * v13764)
  t332 = (v14183 - v14018)
  t333 = (v14185 - v14179)
  t334 = (v14201 + v14179)
  t335 = (v14167 + v14216)
  t336 = -(v14216)
  t337 = (v14247 + v14224)
  t338 = (v14302 * v13687)
  t339 = (v14354 * v13764)
  t340 = (v14340 + v14362)
  t341 = -(v14362)
  t342 = (v14389 + v14366)
  t343 = (v14887 * v12447)
  t344 = (v14893 + v14889)
  t345 = -(v14915)
  t346 = (v14915 + v14925)
  t347 = (v14929 - v14925)
  t348 = (v15043 | v11438)
  t349 = (v15045 | v11529)
  t350 = concat(0x0, ((v15081 == 0) ? 0x1 : 0x0))
  t351 = concat(0x0, (((v15081 == 0) ? 0x1 : 0x0) & 0x1c))
  t352 = zext<?>(v15246)
  t353 = (v15224 | v15247)
  t354 = (v15256 * v14989)
  t355 = extract<127:64>((zext<?>(v15256) * 0x58137edd07ef3ef0))
  t356 = (v15267 + v12759)
  t357 = ((v15272 + v12782) + zext<?>(v15282))
  t358 = (v15320 - v15318)
  t359 = (v15330 + v15322)
  t360 = (v15332 * v15340)
  t361 = (v15348 - v15342)
  t362 = (v15366 + v15364)
  t363 = (v15376 + v15342)
  t364 = (v15392 + v15384)
  t365 = (v15463 * v15340)
  t366 = (v15455 - v15471)
  t367 = (v15483 + v15475)
  t368 = (v15475 - v15493)
  t369 = (v15505 + v15497)
  t370 = (v15497 - v15515)
  t371 = (v15527 + v15519)
  t372 = (v15549 + v15471)
  t373 = (v15557 + v15493)
  t374 = (v15565 + v15515)
  t375 = (v15589 + v15581)
  t376 = (v15591 + v13583)
  t377 = zext<?>(v15693)
  t378 = (v15786 * v15784)
  t379 = (v15792 >> 0x20)
  t380 = (v15801 >> 0x3c)
  t381 = (v15794 >> (zext<64>(extract<7:0>(v15803)) & 0x3f))
  t382 = (v15810 ^ v15788)
  t383 = (v15819 * v15784)
  t384 = (v15826 ^ v15782)
  t385 = (v15837 * v15830)
  t386 = -(v15839)
  t387 = (v15855 * v15830)
  t388 = -(v15857)
  t389 = (v15873 * v15830)
  t390 = -(v15875)
  t391 = (v15891 * v15830)
  t392 = (v15897 ^ v15782)
  t393 = (v15899 ^ v15893)
  t394 = (v15913 * v15830)
  t395 = (v15919 - v15915)
  t396 = extract<63:56>(v2059)
  t397 = extract<55:48>(v2059)
  t398 = extract<47:40>(v2059)
  t399 = extract<39:32>(v2059)
  t400 = extract<31:24>(v2059)
  t401 = extract<23:16>(v2059)
  t402 = extract<15:8>(v2059)
  t403 = extract<63:56>(v2050)
  t404 = extract<55:48>(v2050)
  t405 = extract<47:40>(v2050)
  t406 = extract<39:32>(v2050)
  t407 = extract<31:24>(v2050)
  t408 = extract<23:16>(v2050)
  t409 = extract<15:8>(v2050)
  t410 = extract<63:56>(v2056)
  t411 = extract<55:48>(v2056)
  t412 = extract<47:40>(v2056)
  t413 = extract<39:32>(v2056)
  t414 = extract<31:24>(v2056)
  t415 = extract<23:16>(v2056)
  t416 = extract<15:8>(v2056)
  t417 = extract<63:56>(v2048)
  t418 = extract<55:48>(v2048)
  t419 = extract<47:40>(v2048)
  t420 = extract<39:32>(v2048)
  t421 = extract<31:24>(v2048)
  t422 = extract<23:16>(v2048)
  t423 = extract<15:8>(v2048)
  t424 = extract<63:56>(v2049)
  t425 = extract<55:48>(v2049)
  t426 = extract<47:40>(v2049)
  t427 = extract<39:32>(v2049)
  t428 = extract<31:24>(v2049)
  t429 = extract<23:16>(v2049)
  t430 = extract<15:8>(v2049)
  t431 = extract<63:56>(v2055)
  t432 = extract<55:48>(v2055)
  t433 = extract<47:40>(v2055)
  t434 = extract<39:32>(v2055)
  t435 = extract<31:24>(v2055)
  t436 = extract<23:16>(v2055)
  t437 = extract<15:8>(v2055)
  t438 = extract<63:56>(v2054)
  t439 = extract<55:48>(v2054)
  t440 = extract<47:40>(v2054)
  t441 = extract<39:32>(v2054)
  t442 = extract<31:24>(v2054)
  t443 = extract<23:16>(v2054)
  t444 = extract<15:8>(v2054)
  t445 = extract<63:56>(v2051)
  t446 = extract<55:48>(v2051)
  t447 = extract<47:40>(v2051)
  t448 = extract<39:32>(v2051)
  t449 = extract<31:24>(v2051)
  t450 = extract<23:16>(v2051)
  t451 = extract<15:8>(v2051)
  t452 = extract<63:56>(v2247)
  t453 = extract<55:48>(v2247)
  t454 = extract<47:40>(v2247)
  t455 = extract<39:32>(v2247)
  t456 = extract<31:24>(v2247)
  t457 = extract<23:16>(v2247)
  t458 = extract<15:8>(v2247)
  t459 = extract<63:56>(v2058)
  t460 = extract<55:48>(v2058)
  t461 = extract<47:40>(v2058)
  t462 = extract<39:32>(v2058)
  t463 = extract<31:24>(v2058)
  t464 = extract<23:16>(v2058)
  t465 = extract<15:8>(v2058)
  t466 = extract<63:56>(v2053)
  t467 = extract<55:48>(v2053)
  t468 = extract<47:40>(v2053)
  t469 = extract<39:32>(v2053)
  t470 = extract<31:24>(v2053)
  t471 = extract<23:16>(v2053)
  t472 = extract<15:8>(v2053)
  t473 = extract<63:56>(v2057)
  t474 = extract<55:48>(v2057)
  t475 = extract<47:40>(v2057)
  t476 = extract<39:32>(v2057)
  t477 = extract<31:24>(v2057)
  t478 = extract<23:16>(v2057)
  t479 = extract<15:8>(v2057)
  t480 = extract<63:56>(v2805)
  t481 = extract<55:48>(v2805)
  t482 = extract<47:40>(v2805)
  t483 = extract<39:32>(v2805)
  t484 = extract<31:24>(v2805)
  t485 = extract<23:16>(v2805)
  t486 = extract<15:8>(v2805)
  t487 = extract<63:56>(v2831)
  t488 = extract<55:48>(v2831)
  t489 = extract<47:40>(v2831)
  t490 = extract<39:32>(v2831)
  t491 = extract<31:24>(v2831)
  t492 = extract<23:16>(v2831)
  t493 = extract<15:8>(v2831)
  t494 = extract<63:56>(v2844)
  t495 = extract<55:48>(v2844)
  t496 = extract<47:40>(v2844)
  t497 = extract<39:32>(v2844)
  t498 = extract<31:24>(v2844)
  t499 = extract<23:16>(v2844)
  t500 = extract<15:8>(v2844)
  t501 = extract<63:56>(v2966)
  t502 = extract<55:48>(v2966)
  t503 = extract<47:40>(v2966)
  t504 = extract<39:32>(v2966)
  t505 = extract<31:24>(v2966)
  t506 = extract<23:16>(v2966)
  t507 = extract<15:8>(v2966)
  t508 = extract<63:56>(v2979)
  t509 = extract<55:48>(v2979)
  t510 = extract<47:40>(v2979)
  t511 = extract<39:32>(v2979)
  t512 = extract<31:24>(v2979)
  t513 = extract<23:16>(v2979)
  t514 = extract<15:8>(v2979)
  t515 = extract<63:56>(v2992)
  t516 = extract<55:48>(v2992)
  t517 = extract<47:40>(v2992)
  t518 = extract<39:32>(v2992)
  t519 = extract<31:24>(v2992)
  t520 = extract<23:16>(v2992)
  t521 = extract<15:8>(v2992)
  t522 = extract<63:56>(v3024)
  t523 = extract<55:48>(v3024)
  t524 = extract<47:40>(v3024)
  t525 = extract<39:32>(v3024)
  t526 = extract<31:24>(v3024)
  t527 = extract<23:16>(v3024)
  t528 = extract<15:8>(v3024)
  t529 = extract<31:0>(v3640)
  t530 = (v3644 >> 0x11)
  t531 = (v3657 & 0x1ffff)
  t532 = extract<31:0>((0x18001 + v3640))
  t533 = (v3668 & 0x1ffff)
  t534 = (v3671 - v3660)
  t535 = (extract<31:0>(v3687) - 0x1)
  t536 = (v3695 >> 0xe)
  t537 = (v3703 & 0x1)
  t538 = extract<63:56>(v3640)
  t539 = extract<55:48>(v3640)
  t540 = extract<47:40>(v3640)
  t541 = extract<39:32>(v3640)
  t542 = extract<31:24>(v3640)
  t543 = extract<23:16>(v3640)
  t544 = extract<15:8>(v3640)
  t545 = (v3730 >> 0x1f)
  t546 = (((extract<7:0>(v3733) ^ (((v4040 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)) ^ extract<7:0>(v3711))))) & extract<7:0>(v3733)) ^ (((v4040 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v3733) ^ extract<7:0>(v3711)) & extract<7:0>(v3733)) ^ extract<7:0>(v3711)))))
  t547 = zext<?>(v4132)
  t548 = extract<63:56>(v4134)
  t549 = extract<55:48>(v4134)
  t550 = extract<47:40>(v4134)
  t551 = extract<39:32>(v4134)
  t552 = extract<31:24>(v4133)
  t553 = extract<23:16>(v4133)
  t554 = extract<15:8>(v4133)
  t555 = extract<31:0>(v6647)
  t556 = (v6649 & 0xfffffff)
  t557 = (v6691 >> 0x1c)
  t558 = -(v6652)
  t559 = (v6696 + extract<31:0>(v6719))
  t560 = (0xfffffff & v6721)
  t561 = -(v6738)
  t562 = (((((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0) & ((v6782 == 1) ? 0x1 : 0x0)) | (((~(v6769) & ~(v6773)) == 1) ? 0x1 : 0x0))
  t563 = zext<?>(v6817)
  t564 = extract<31:0>((v6694 * 0x8))
  t565 = (0xc9ee2f52 >> (zext<32>(extract<7:0>((v6694 * 0x8))) & 0x1f))
  t566 = extract<31:0>((v6873 + v6626))
  t567 = extract<31:0>((v6882 + v6882))
  t568 = ((extract<7:0>((v6873 + v6626)) & 0x1f) - 0x12)
  t569 = ((extract<7:0>((v6873 + v6626)) & 0x1f) - ((extract<7:0>((v6873 + v6626)) - extract<7:0>((v6882 + v6882))) & 0x1f))
  t570 = concat(v6618, v6619, v6620, v7002)
  t571 = (v7005 & 0x52)
  t572 = (v7021 + v7021)
  t573 = extract<31:0>((v7006 + v6626))
  t574 = (v7038 - v7029)
  t575 = (v7005 & 0x1ffff)
  t576 = (v7038 & 0x1ffff)
  t577 = (v7005 >> 0x11)
  t578 = (v7064 - v7056)
  t579 = (v7043 & 0x1ffff)
  t580 = (v7064 - v7096)
  t581 = (extract<31:0>(v7112) << 0x11)
  t582 = (v7120 | v7096)
  t583 = extract<31:24>(v7128)
  t584 = extract<23:16>(v7128)
  t585 = extract<15:8>(v7128)
  t586 = (v7128 & 0x1ffff)
  t587 = extract<31:24>(v7225)
  t588 = extract<23:16>(v7225)
  t589 = extract<15:8>(v7225)
  t590 = (v7128 >> 0x11)
  t591 = extract<31:24>(v7242)
  t592 = extract<23:16>(v7242)
  t593 = extract<15:8>(v7242)
  t594 = extract<7:0>(v7242)
  t595 = extract<31:0>((0x1 + v7219))
  t596 = (v7257 & 0x1ffff)
  t597 = (v7260 - 0x1)
  t598 = (extract<31:0>(v7278) << 0x11)
  t599 = (v7286 | v7260)
  t600 = extract<63:56>(v7339)
  t601 = extract<55:48>(v7339)
  t602 = extract<47:40>(v7339)
  t603 = extract<39:32>(v7339)
  t604 = extract<31:24>(v7338)
  t605 = extract<23:16>(v7338)
  t606 = extract<15:8>(v7338)
  t607 = (v8017 - v8024)
  t608 = extract<31:0>((v8996 + v7219))
  t609 = (v9003 + 0xa06e259e)
  t610 = (v9006 & 0x1ffff)
  t611 = (v9017 - v7225)
  t612 = (extract<31:0>(v9144) << 0x11)
  t613 = (v9163 | v9017)
  t614 = extract<63:56>(v9271)
  t615 = extract<55:48>(v9271)
  t616 = extract<47:40>(v9271)
  t617 = extract<39:32>(v9271)
  t618 = extract<31:24>(v9271)
  t619 = extract<23:16>(v9271)
  t620 = extract<15:8>(v9271)
  t621 = extract<63:56>(v9477)
  t622 = extract<55:48>(v9477)
  t623 = extract<47:40>(v9477)
  t624 = extract<39:32>(v9477)
  t625 = extract<31:24>(v9477)
  t626 = extract<23:16>(v9477)
  t627 = extract<15:8>(v9477)
  t628 = extract<63:56>(v9783)
  t629 = extract<55:48>(v9783)
  t630 = extract<47:40>(v9783)
  t631 = extract<39:32>(v9783)
  t632 = extract<31:24>(v9783)
  t633 = extract<23:16>(v9783)
  t634 = extract<15:8>(v9783)
  t635 = extract<63:56>(v10397)
  t636 = extract<55:48>(v10397)
  t637 = extract<47:40>(v10397)
  t638 = extract<39:32>(v10397)
  t639 = extract<31:24>(v10397)
  t640 = extract<23:16>(v10397)
  t641 = extract<15:8>(v10397)
  t642 = extract<63:56>(v10428)
  t643 = extract<55:48>(v10428)
  t644 = extract<47:40>(v10428)
  t645 = extract<39:32>(v10428)
  t646 = extract<31:24>(v10428)
  t647 = extract<23:16>(v10428)
  t648 = extract<15:8>(v10428)
  t649 = extract<63:56>(v10656)
  t650 = extract<55:48>(v10656)
  t651 = extract<47:40>(v10656)
  t652 = extract<39:32>(v10656)
  t653 = extract<31:24>(v10656)
  t654 = extract<23:16>(v10656)
  t655 = extract<15:8>(v10656)
  t656 = extract<63:56>(v10696)
  t657 = extract<55:48>(v10696)
  t658 = extract<47:40>(v10696)
  t659 = extract<39:32>(v10696)
  t660 = extract<31:24>(v10696)
  t661 = extract<23:16>(v10696)
  t662 = extract<15:8>(v10696)
  t663 = extract<63:56>(v10844)
  t664 = extract<55:48>(v10844)
  t665 = extract<47:40>(v10844)
  t666 = extract<39:32>(v10844)
  t667 = extract<31:24>(v10844)
  t668 = extract<23:16>(v10844)
  t669 = extract<15:8>(v10844)
  t670 = extract<63:56>(v11438)
  t671 = extract<55:48>(v11438)
  t672 = extract<47:40>(v11438)
  t673 = extract<39:32>(v11438)
  t674 = extract<31:24>(v11438)
  t675 = extract<23:16>(v11438)
  t676 = extract<15:8>(v11438)
  t677 = extract<63:56>(v11394)
  t678 = extract<55:48>(v11394)
  t679 = extract<47:40>(v11394)
  t680 = extract<39:32>(v11394)
  t681 = extract<31:24>(v11394)
  t682 = extract<23:16>(v11394)
  t683 = extract<15:8>(v11394)
  t684 = extract<63:56>(v11529)
  t685 = extract<55:48>(v11529)
  t686 = extract<47:40>(v11529)
  t687 = extract<39:32>(v11529)
  t688 = extract<31:24>(v11529)
  t689 = extract<23:16>(v11529)
  t690 = extract<15:8>(v11529)
  t691 = extract<63:56>(v11567)
  t692 = extract<55:48>(v11567)
  t693 = extract<47:40>(v11567)
  t694 = extract<39:32>(v11567)
  t695 = extract<31:24>(v11567)
  t696 = extract<23:16>(v11567)
  t697 = extract<15:8>(v11567)
  t698 = (extract<31:0>(v11614) & 0x1)
  t699 = extract<63:56>(v11617)
  t700 = extract<55:48>(v11617)
  t701 = extract<47:40>(v11617)
  t702 = extract<39:32>(v11617)
  t703 = extract<31:24>(v11616)
  t704 = extract<23:16>(v11616)
  t705 = extract<15:8>(v11616)
  t706 = extract<63:56>(v12384)
  t707 = extract<55:48>(v12384)
  t708 = extract<47:40>(v12384)
  t709 = extract<39:32>(v12384)
  t710 = extract<31:24>(v12384)
  t711 = extract<23:16>(v12384)
  t712 = extract<15:8>(v12384)
  t713 = extract<63:56>(v12447)
  t714 = extract<55:48>(v12447)
  t715 = extract<47:40>(v12447)
  t716 = extract<39:32>(v12447)
  t717 = extract<31:24>(v12447)
  t718 = extract<23:16>(v12447)
  t719 = extract<15:8>(v12447)
  t720 = extract<63:56>(v12511)
  t721 = extract<55:48>(v12511)
  t722 = extract<47:40>(v12511)
  t723 = extract<39:32>(v12511)
  t724 = extract<31:24>(v12511)
  t725 = extract<23:16>(v12511)
  t726 = extract<15:8>(v12511)
  t727 = extract<63:56>(v12537)
  t728 = extract<55:48>(v12537)
  t729 = extract<47:40>(v12537)
  t730 = extract<39:32>(v12537)
  t731 = extract<31:24>(v12537)
  t732 = extract<23:16>(v12537)
  t733 = extract<15:8>(v12537)
  t734 = extract<63:56>(v12550)
  t735 = extract<55:48>(v12550)
  t736 = extract<47:40>(v12550)
  t737 = extract<39:32>(v12550)
  t738 = extract<31:24>(v12550)
  t739 = extract<23:16>(v12550)
  t740 = extract<15:8>(v12550)
  t741 = extract<63:56>(v12563)
  t742 = extract<55:48>(v12563)
  t743 = extract<47:40>(v12563)
  t744 = extract<39:32>(v12563)
  t745 = extract<31:24>(v12563)
  t746 = extract<23:16>(v12563)
  t747 = extract<15:8>(v12563)
  t748 = extract<63:56>(v12576)
  t749 = extract<55:48>(v12576)
  t750 = extract<47:40>(v12576)
  t751 = extract<39:32>(v12576)
  t752 = extract<31:24>(v12576)
  t753 = extract<23:16>(v12576)
  t754 = extract<15:8>(v12576)
  t755 = extract<63:56>(v12589)
  t756 = extract<55:48>(v12589)
  t757 = extract<47:40>(v12589)
  t758 = extract<39:32>(v12589)
  t759 = extract<31:24>(v12589)
  t760 = extract<23:16>(v12589)
  t761 = extract<15:8>(v12589)
  t762 = extract<63:56>(v12615)
  t763 = extract<55:48>(v12615)
  t764 = extract<47:40>(v12615)
  t765 = extract<39:32>(v12615)
  t766 = extract<31:24>(v12615)
  t767 = extract<23:16>(v12615)
  t768 = extract<15:8>(v12615)
  t769 = extract<63:56>(v12658)
  t770 = extract<55:48>(v12658)
  t771 = extract<47:40>(v12658)
  t772 = extract<39:32>(v12658)
  t773 = extract<31:24>(v12658)
  t774 = extract<23:16>(v12658)
  t775 = extract<15:8>(v12658)
  t776 = extract<31:0>(v11283)
  t777 = (v12867 & 0x7fffff)
  t778 = extract<31:0>((0x108 + v11283))
  t779 = (v12878 & 0x7fffff)
  t780 = extract<31:0>(v12891)
  t781 = (v12898 & 0x7fffff)
  t782 = (v12881 - v12870)
  t783 = (extract<31:0>(v12891) + zext<?>(v12911))
  t784 = (v12917 & 0x7fffff)
  t785 = (v12928 - v12901)
  t786 = (extract<31:0>(v12952) + zext<?>(v12961))
  t787 = extract<63:56>(v13230)
  t788 = extract<55:48>(v13230)
  t789 = extract<47:40>(v13230)
  t790 = extract<39:32>(v13230)
  t791 = extract<31:24>(v13230)
  t792 = extract<23:16>(v13230)
  t793 = extract<15:8>(v13230)
  t794 = extract<63:56>(v13583)
  t795 = extract<55:48>(v13583)
  t796 = extract<47:40>(v13583)
  t797 = extract<39:32>(v13583)
  t798 = extract<31:24>(v13583)
  t799 = extract<23:16>(v13583)
  t800 = extract<15:8>(v13583)
  t801 = extract<63:56>(v13687)
  t802 = extract<55:48>(v13687)
  t803 = extract<47:40>(v13687)
  t804 = extract<39:32>(v13687)
  t805 = extract<31:24>(v13687)
  t806 = extract<23:16>(v13687)
  t807 = extract<15:8>(v13687)
  t808 = extract<63:56>(v13709)
  t809 = extract<55:48>(v13709)
  t810 = extract<47:40>(v13709)
  t811 = extract<39:32>(v13709)
  t812 = extract<31:24>(v13709)
  t813 = extract<23:16>(v13709)
  t814 = extract<15:8>(v13709)
  t815 = (v13741 - v13732)
  t816 = (extract<31:0>(v13771) + zext<?>(v13780))
  t817 = extract<63:56>(v13980)
  t818 = extract<55:48>(v13980)
  t819 = extract<47:40>(v13980)
  t820 = extract<39:32>(v13980)
  t821 = extract<31:24>(v13980)
  t822 = extract<23:16>(v13980)
  t823 = extract<15:8>(v13980)
  t824 = extract<63:56>(v14148)
  t825 = extract<55:48>(v14148)
  t826 = extract<47:40>(v14148)
  t827 = extract<39:32>(v14148)
  t828 = extract<31:24>(v14148)
  t829 = extract<23:16>(v14148)
  t830 = extract<15:8>(v14148)
  t831 = extract<63:56>(v14251)
  t832 = extract<55:48>(v14251)
  t833 = extract<47:40>(v14251)
  t834 = extract<39:32>(v14251)
  t835 = extract<31:24>(v14251)
  t836 = extract<23:16>(v14251)
  t837 = extract<15:8>(v14251)
  t838 = extract<63:56>(v15085)
  t839 = extract<55:48>(v15085)
  t840 = extract<47:40>(v15085)
  t841 = extract<39:32>(v15085)
  t842 = extract<31:24>(v15085)
  t843 = extract<23:16>(v15085)
  t844 = extract<15:8>(v15085)
  t845 = extract<63:56>(v15098)
  t846 = extract<55:48>(v15098)
  t847 = extract<47:40>(v15098)
  t848 = extract<39:32>(v15098)
  t849 = extract<31:24>(v15098)
  t850 = extract<23:16>(v15098)
  t851 = extract<15:8>(v15098)
  t852 = extract<63:56>(v15111)
  t853 = extract<55:48>(v15111)
  t854 = extract<47:40>(v15111)
  t855 = extract<39:32>(v15111)
  t856 = extract<31:24>(v15111)
  t857 = extract<23:16>(v15111)
  t858 = extract<15:8>(v15111)
  t859 = extract<63:56>(v15124)
  t860 = extract<55:48>(v15124)
  t861 = extract<47:40>(v15124)
  t862 = extract<39:32>(v15124)
  t863 = extract<31:24>(v15124)
  t864 = extract<23:16>(v15124)
  t865 = extract<15:8>(v15124)
  t866 = extract<63:56>(v15150)
  t867 = extract<55:48>(v15150)
  t868 = extract<47:40>(v15150)
  t869 = extract<39:32>(v15150)
  t870 = extract<31:24>(v15150)
  t871 = extract<23:16>(v15150)
  t872 = extract<15:8>(v15150)
  t873 = extract<63:56>(v14322)
  t874 = extract<55:48>(v14322)
  t875 = extract<47:40>(v14322)
  t876 = extract<39:32>(v14322)
  t877 = extract<31:24>(v14322)
  t878 = extract<23:16>(v14322)
  t879 = extract<15:8>(v14322)
  t880 = extract<63:56>(v14393)
  t881 = extract<55:48>(v14393)
  t882 = extract<47:40>(v14393)
  t883 = extract<39:32>(v14393)
  t884 = extract<31:24>(v14393)
  t885 = extract<23:16>(v14393)
  t886 = extract<15:8>(v14393)
  t887 = extract<63:56>(v14957)
  t888 = extract<55:48>(v14957)
  t889 = extract<47:40>(v14957)
  t890 = extract<39:32>(v14957)
  t891 = extract<31:24>(v14957)
  t892 = extract<23:16>(v14957)
  t893 = extract<15:8>(v14957)
  t894 = (((v15081 == 0) ? 0x1 : 0x0) & 0x1c)
  t895 = zext<?>(v15245)
  t896 = extract<63:56>(v15288)
  t897 = extract<55:48>(v15288)
  t898 = extract<47:40>(v15288)
  t899 = extract<39:32>(v15288)
  t900 = extract<31:24>(v15288)
  t901 = extract<23:16>(v15288)
  t902 = extract<15:8>(v15288)
  t903 = extract<63:56>(v15280)
  t904 = extract<55:48>(v15280)
  t905 = extract<47:40>(v15280)
  t906 = extract<39:32>(v15280)
  t907 = extract<31:24>(v15280)
  t908 = extract<23:16>(v15280)
  t909 = extract<15:8>(v15280)
  t910 = extract<63:56>(v15408)
  t911 = extract<55:48>(v15408)
  t912 = extract<47:40>(v15408)
  t913 = extract<39:32>(v15408)
  t914 = extract<31:24>(v15408)
  t915 = extract<23:16>(v15408)
  t916 = extract<15:8>(v15408)
  t917 = concat(v15297, v15298, v15299, v15300, v15301, v15302, v15303, v15304, v15308, v15309, v15310, v15311, v15312, v15313, v15314, v15315)
  t918 = extract<63:56>(v15657)
  t919 = extract<55:48>(v15657)
  t920 = extract<47:40>(v15657)
  t921 = extract<39:32>(v15657)
  t922 = extract<31:24>(v15657)
  t923 = extract<23:16>(v15657)
  t924 = extract<15:8>(v15657)
  t925 = extract<63:56>(v15661)
  t926 = extract<55:48>(v15661)
  t927 = extract<47:40>(v15661)
  t928 = extract<39:32>(v15661)
  t929 = extract<31:24>(v15661)
  t930 = extract<23:16>(v15661)
  t931 = extract<15:8>(v15661)
  t932 = extract<63:56>(v15677)
  t933 = extract<55:48>(v15677)
  t934 = extract<47:40>(v15677)
  t935 = extract<39:32>(v15677)
  t936 = extract<31:24>(v15677)
  t937 = extract<23:16>(v15677)
  t938 = extract<15:8>(v15677)
  t939 = extract<63:56>(v15635)
  t940 = extract<55:48>(v15635)
  t941 = extract<47:40>(v15635)
  t942 = extract<39:32>(v15635)
  t943 = extract<31:24>(v15635)
  t944 = extract<23:16>(v15635)
  t945 = extract<15:8>(v15635)
  t946 = extract<63:56>(v15669)
  t947 = extract<55:48>(v15669)
  t948 = extract<47:40>(v15669)
  t949 = extract<39:32>(v15669)
  t950 = extract<31:24>(v15669)
  t951 = extract<23:16>(v15669)
  t952 = extract<15:8>(v15669)
  t953 = extract<7:0>(v15915)
  t954 = (0x2 * extract<7:0>(v15915))
  t955 = (0x3 * extract<7:0>(v15915))
  t956 = (0x4 * extract<7:0>(v15915))
  t957 = (0x5 * extract<7:0>(v15915))
  t958 = (0x6 * extract<7:0>(v15915))
  t959 = (0x7 * extract<7:0>(v15915))
  t960 = (0x8 * extract<7:0>(v15915))
  t961 = (0x9 * extract<7:0>(v15915))
  t962 = (0xa * extract<7:0>(v15915))
  t963 = (0xb * extract<7:0>(v15915))
  t964 = (0xc * extract<7:0>(v15915))
  t965 = (0xd * extract<7:0>(v15915))
  t966 = (0xe * extract<7:0>(v15915))
  t967 = (0xf * extract<7:0>(v15915))
  t968 = (0x10 * extract<7:0>(v15915))
  t969 = (0x11 * extract<7:0>(v15915))
  t970 = (0x12 * extract<7:0>(v15915))
  t971 = (0x13 * extract<7:0>(v15915))
  t972 = (0x14 * extract<7:0>(v15915))
  t973 = (0x15 * extract<7:0>(v15915))
  t974 = (0x16 * extract<7:0>(v15915))
  t975 = (0x17 * extract<7:0>(v15915))
  t976 = (0x18 * extract<7:0>(v15915))
  t977 = (0x19 * extract<7:0>(v15915))
  t978 = (0x1a * extract<7:0>(v15915))
  t979 = (0x1b * extract<7:0>(v15915))
  t980 = (0x1c * extract<7:0>(v15915))
  t981 = (0x1d * extract<7:0>(v15915))
  t982 = (0x1e * extract<7:0>(v15915))
  t983 = (0x1f * extract<7:0>(v15915))
  t984 = (0x20 * extract<7:0>(v15915))
  t985 = (0x21 * extract<7:0>(v15915))
  t986 = (0x22 * extract<7:0>(v15915))
  t987 = (0x23 * extract<7:0>(v15915))
  t988 = (0x24 * extract<7:0>(v15915))
  t989 = (0x25 * extract<7:0>(v15915))
  t990 = (0x26 * extract<7:0>(v15915))
  t991 = (0x27 * extract<7:0>(v15915))
  t992 = (0x28 * extract<7:0>(v15915))
  t993 = (0x29 * extract<7:0>(v15915))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a363a7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18149b14c: mov rbp, rsp
    rbp = v2770;

    // 0x18149b156: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18149b161: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18149b16a: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18149b173: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x18149b17f: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18149b18e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x18149b1ba: mov rdi, rsi
    rdi = v2896;

    // 0x18149b1c1: add rax, qword ptr [r12 + 0xa0]
    rax = t1;

    // 0x18149b1dc: sub rcx, rax
    rcx = t2;

    // 0x18149b1e9: add rsi, rcx
    rsi = t3;

    // 0x18149b1ec: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x18149b1f8: add rsi, rax
    rsi = v2911;

    // 0x18149b1fb: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18149b20a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18149b219: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x18149b228: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x18149b237: mov rdi, qword ptr [r12 + 0x138]
    rdi = v2053;

    // 0x18149b24d: xor rdi, rcx
    rdi = t4;

    // 0x18149b283: mov rcx, r10
    rcx = v3022;

    // 0x18149b28a: mov rax, r10
    rax = v3022;

    // 0x18149b2a3: sub r9, r10
    r9 = v3112;

    // 0x18149b2be: mov rdx, r10
    rdx = v3022;

    // 0x18149b2c1: mov rax, r10
    rax = v3022;

    // 0x18149b2d8: mov r11, rdx
    r11 = v3183;

    // 0x18149b2db: xor r11, r10
    r11 = v3210;

    // 0x18149b2e2: mov rcx, r11
    rcx = v3221;

    // 0x18149b2e9: mov r9, r11
    r9 = v3221;

    // 0x18149b300: mov r15, rdx
    r15 = v3183;

    // 0x18149b303: xor r15, r14
    r15 = v3257;

    // 0x18149b30a: mov rcx, r15
    rcx = v3268;

    // 0x18149b311: mov r11, r15
    r11 = v3268;

    // 0x18149b333: mov r14, rdx
    r14 = v3183;

    // 0x18149b33a: xor r14, r10
    r14 = v3319;

    // 0x18149b341: mov rcx, r14
    rcx = v3341;

    // 0x18149b348: mov r15, r14
    r15 = v3341;

    // 0x18149b383: mov r14, rdx
    r14 = v3183;

    // 0x18149b386: xor r14, r11
    r14 = v3413;

    // 0x18149b38d: mov rcx, r14
    rcx = v3424;

    // 0x18149b394: mov r15, r14
    r15 = v3424;

    // 0x18149b3cb: imul r8, rax
    r8 = v3076;

    // 0x18149b3e7: add rsi, rdi
    rsi = v3568;

    // 0x18149b3ff: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2818;

    // 0x18149b424: imul r9, qword ptr [rbp - 0x78]
    r9 = t5;

    // 0x18149b429: mov r11d, r9d
    r11 = t6;

    // 0x18149b42c: shr r11d, 0x11
    r11 = t7;

    // 0x18149b435: mov eax, r9d
    rax = t8;

    // 0x18149b438: and eax, ebx
    rax = t9;

    // 0x18149b43a: lea ecx, [r9 + 0x18001]
    rcx = t10;

    // 0x18149b441: and ecx, ebx
    rcx = t11;

    // 0x18149b445: adc r11w, 0
    r11 = t12;

    // 0x18149b44a: dec r11d
    r11 = t13;

    // 0x18149b44d: shr r11d, 0xe
    r11 = t14;

    // 0x18149b451: and r11d, 1
    r11 = t15;

    // 0x18149b45c: mov eax, r9d
    rax = t16;

    // 0x18149b45f: shr eax, 0x1f
    rax = t17;

    // 0x18149b462: mov ebx, eax
    rbx = t17;

    // 0x18149b464: xor bl, r11b
    rbx = t18;

    // 0x18149b467: mov r9d, r9d
    r9 = t19;

    // 0x18149b474: mov r15, r9
    r15 = v3751;

    // 0x18149b477: xor r15, r14
    r15 = t20;

    // 0x18149b47a: imul r15, r14
    r15 = t21;

    // 0x18149b47e: mov rcx, r15
    rcx = v3764;

    // 0x18149b481: shr rcx, 0x3c
    rcx = t22;

    // 0x18149b485: mov r10, r15
    r10 = v3764;

    // 0x18149b488: shr r10, 0x20
    r10 = t23;

    // 0x18149b48c: shr r10, cl
    r10 = t24;

    // 0x18149b48f: and bl, al
    rbx = t25;

    // 0x18149b491: xor bl, r11b
    rbx = t26;

    // 0x18149b494: xor r10, r15
    r10 = t27;

    // 0x18149b497: imul r10, r14
    r10 = t28;

    // 0x18149b4a5: mov r15, r9
    r15 = v3751;

    // 0x18149b4a8: xor r15, r11
    r15 = t29;

    // 0x18149b4ab: imul r15, r11
    r15 = t30;

    // 0x18149b4af: mov rcx, r15
    rcx = v3829;

    // 0x18149b4b2: shr rcx, 0x3c
    rcx = t31;

    // 0x18149b4b6: mov r14, r15
    r14 = v3829;

    // 0x18149b4b9: shr r14, 0x20
    r14 = t32;

    // 0x18149b4bd: shr r14, cl
    r14 = t33;

    // 0x18149b4c0: xor r14, r15
    r14 = t34;

    // 0x18149b4c3: imul r14, r11
    r14 = t35;

    // 0x18149b4c7: xor r14, r10
    r14 = t36;

    // 0x18149b4db: mov r12, r9
    r12 = v3751;

    // 0x18149b4de: xor r12, r15
    r12 = t37;

    // 0x18149b4e1: imul r12, r15
    r12 = t38;

    // 0x18149b4e5: mov rcx, r12
    rcx = v3898;

    // 0x18149b4e8: shr rcx, 0x3c
    rcx = t39;

    // 0x18149b4ec: mov r11, r12
    r11 = v3898;

    // 0x18149b4ef: shr r11, 0x20
    r11 = t40;

    // 0x18149b4f3: shr r11, cl
    r11 = t41;

    // 0x18149b500: xor r13, r14
    r13 = t42;

    // 0x18149b503: xor r11, r12
    r11 = t43;

    // 0x18149b506: imul r11, r15
    r11 = t44;

    // 0x18149b50a: xor r11, r10
    r11 = t45;

    // 0x18149b517: xor r9, r14
    r9 = t46;

    // 0x18149b51a: imul r9, r14
    r9 = t47;

    // 0x18149b51e: mov rcx, r9
    rcx = v3963;

    // 0x18149b521: shr rcx, 0x3c
    rcx = t48;

    // 0x18149b525: mov r15, r9
    r15 = v3963;

    // 0x18149b528: shr r15, 0x20
    r15 = t49;

    // 0x18149b52c: shr r15, cl
    r15 = t50;

    // 0x18149b539: xor rcx, r11
    rcx = t51;

    // 0x18149b53c: or rcx, r13
    rcx = t52;

    // 0x18149b53f: xor r15, r9
    r15 = t53;

    // 0x18149b542: imul r15, r14
    r15 = t54;

    // 0x18149b546: xor r15, r10
    r15 = t55;

    // 0x18149b553: xor r9, r15
    r9 = t56;

    // 0x18149b556: or r9, rcx
    r9 = t57;

    // 0x18149b56b: not bl
    rbx = t58;

    // 0x18149b56d: setne cl
    rcx = t59;

    // 0x18149b570: and cl, bl
    rcx = t60;

    // 0x18149b572: mov ebx, eax
    rbx = t17;

    // 0x18149b574: xor bl, cl
    rbx = t61;

    // 0x18149b576: and bl, al
    rbx = t62;

    // 0x18149b578: mov rax, rdx
    rax = v3599;

    // 0x18149b596: xor bl, cl
    rbx = t63;

    // 0x18149b598: movzx eax, bl
    rax = t64;

    // 0x18149b59f: imul r8, rax
    r8 = t65;

    // 0x18149b5a3: add rsi, r8
    rsi = t66;

    // 0x18149b736: mov rdx, qword ptr [rbp - 8]
    rdx = v2857;

    // 0x18149b7f0: mov r8, rdi
    r8 = v5115;

    // 0x18149b80e: mov r9, r8
    r9 = v5209;

    // 0x18149b843: mov r9, r10
    r9 = v5319;

    // 0x18149b850: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3005;

    // 0x18149b862: mov rcx, r10
    rcx = v5337;

    // 0x18149b865: mov r8, qword ptr [rbp - 0x20]
    r8 = v2952;

    // 0x18149b86c: add rcx, rax
    rcx = v5343;

    // 0x18149b88c: mov rcx, r8
    rcx = v5341;

    // 0x18149b8ae: add rcx, rax
    rcx = v5398;

    // 0x18149b8be: imul rsi, qword ptr [rbp - 0x30]
    rsi = t67;

    // 0x18149b8c3: add rax, rsi
    rax = t68;

    // 0x18149b8d7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4044;

    // 0x18149b8db: mov rax, rsi
    rax = v5486;

    // 0x18149b8f5: add rcx, rsi
    rcx = v5499;

    // 0x18149b91d: mov rax, qword ptr [rbp - 0x48]
    rax = v3183;

    // 0x18149b924: mov rcx, r14
    rcx = v5568;

    // 0x18149b92b: mov rdx, rcx
    rdx = v5577;

    // 0x18149b93b: mov rcx, rax
    rcx = v5566;

    // 0x18149b93e: mov r9, r13
    r9 = v5588;

    // 0x18149b941: mov rdi, rdx
    rdi = v5584;

    // 0x18149b948: sub r13, rdx
    r13 = v5588;

    // 0x18149b94b: sub r13, rdx
    r13 = v5612;

    // 0x18149b951: mov rdx, rcx
    rdx = v5595;

    // 0x18149b95b: mov rax, r8
    rax = v5632;

    // 0x18149b962: mov rbx, rax
    rbx = v5641;

    // 0x18149b965: sub rax, r8
    rax = v5641;

    // 0x18149b968: sub rax, r8
    rax = v5650;

    // 0x18149b975: sub r9, rdi
    r9 = v5597;

    // 0x18149b978: sub rbx, r8
    rbx = v5648;

    // 0x18149b97b: mov r12, r9
    r12 = v5685;

    // 0x18149b982: mov r15, rdx
    r15 = v5630;

    // 0x18149b985: mov r10, rdx
    r10 = v5630;

    // 0x18149b993: mov rsi, r13
    rsi = v5620;

    // 0x18149b99a: mov rdx, rbx
    rdx = v5693;

    // 0x18149b9a5: add r13, rax
    r13 = v5658;

    // 0x18149b9b2: mov rcx, r13
    rcx = v5753;

    // 0x18149b9c8: mov rax, rbx
    rax = v5693;

    // 0x18149b9cf: add rax, r13
    rax = v5753;

    // 0x18149b9d2: add rbx, r9
    rbx = v5685;

    // 0x18149b9d5: add rbx, r11
    rbx = v5772;

    // 0x18149b9d8: add rbx, r12
    rbx = v5703;

    // 0x18149b9db: add rdx, rsi
    rdx = v5730;

    // 0x18149b9de: add rdx, rbx
    rdx = v5826;

    // 0x18149b9ec: sub rdx, r10
    rdx = v5842;

    // 0x18149b9f3: sub rdx, rsi
    rdx = v5864;

    // 0x18149ba10: or rdx, rax
    rdx = v5884;

    // 0x18149ba1b: lea rcx, [rdx + rax]
    rcx = v5930;

    // 0x18149ba41: mov r14, qword ptr [rbp - 0x20]
    r14 = v5584;

    // 0x18149ba49: or r14, r8
    r14 = v5975;

    // 0x18149ba90: mov r12, rcx
    r12 = v6047;

    // 0x18149bac0: mov rsi, rdx
    rsi = v5916;

    // 0x18149bac3: xor rsi, rax
    rsi = v6178;

    // 0x18149baca: mov rcx, rsi
    rcx = v6189;

    // 0x18149bad1: mov rbx, rsi
    rbx = v6189;

    // 0x18149baf5: mov rsi, rdx
    rsi = v5916;

    // 0x18149baf8: xor rsi, rax
    rsi = v6245;

    // 0x18149baff: mov rcx, rsi
    rcx = v6256;

    // 0x18149bb06: mov r8, rsi
    r8 = v6256;

    // 0x18149bb24: mov rdi, rdx
    rdi = v5916;

    // 0x18149bb27: xor rdi, rsi
    rdi = v6303;

    // 0x18149bb2e: mov rcx, rdi
    rcx = v6314;

    // 0x18149bb35: mov rax, rdi
    rax = v6314;

    // 0x18149bb60: xor rdx, rsi
    rdx = v6370;

    // 0x18149bb67: mov rcx, rdx
    rcx = v6379;

    // 0x18149bb6e: mov rdi, rdx
    rdi = v6379;

    // 0x18149bba2: mov rax, qword ptr [rbp - 0x70]
    rax = v5285;

    // 0x18149bba6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5453;

    // 0x18149bbc2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3601;

    // 0x18149bbd6: mov r11, qword ptr [rbp - 0x30]
    r11 = v4134;

    // 0x18149bbda: imul rsi, r11
    rsi = t69;

    // 0x18149bbe2: add rcx, rsi
    rcx = t70;

    // 0x18149bbf9: or rax, qword ptr [rbp - 0x38]
    rax = v6540;

    // 0x18149bc04: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5666;

    // 0x18149bc0b: imul rdx, rax
    rdx = v6571;

    // 0x18149bc0f: mov rax, qword ptr [rbp - 0x90]
    rax = v5546;

    // 0x18149bc16: sub rcx, rax
    rcx = t71;

    // 0x18149bc1c: sub rcx, rdx
    rcx = t72;

    // 0x18149bc29: add rdx, rcx
    rdx = t73;

    // 0x18149bc30: mov r13, qword ptr [rbp - 0x60]
    r13 = v4159;

    // 0x18149bc39: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5471;

    // 0x18149bc42: mov r14, qword ptr [rbp - 0x10]
    r14 = v2896;

    // 0x18149bc5a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3640;

    // 0x18149bc61: lea eax, [r9 + rcx]
    rax = t74;

    // 0x18149bc65: and eax, r10d
    rax = t75;

    // 0x18149bc68: mov rsi, r9
    rsi = v6634;

    // 0x18149bc7e: mov r8d, ecx
    r8 = t76;

    // 0x18149bc81: mov r10, rcx
    r10 = v6647;

    // 0x18149bc84: shr r8d, 0x1c
    r8 = t77;

    // 0x18149bc8c: seta cl
    rcx = t78;

    // 0x18149bc8f: add r8d, ecx
    r8 = t79;

    // 0x18149bc92: add esi, r8d
    rsi = t79;

    // 0x18149bc95: and r12d, esi
    r12 = t80;

    // 0x18149bc98: shl rsi, 0x1c
    rsi = t81;

    // 0x18149bc9c: or rax, rsi
    rax = t82;

    // 0x18149bca6: seta bl
    rbx = t83;

    // 0x18149bcac: sete sil
    rsi = t84;

    // 0x18149bcb0: and cl, sil
    rcx = t85;

    // 0x18149bcb3: or cl, bl
    rcx = t86;

    // 0x18149bcb5: add cl, r9b
    rcx = t86;

    // 0x18149bcc2: and rdx, rax
    rdx = t87;

    // 0x18149bcc5: movzx eax, cl
    rax = t88;

    // 0x18149bcc8: shl rax, 0x38
    rax = t89;

    // 0x18149bccc: or rdx, rax
    rdx = t90;

    // 0x18149bcd6: sub rax, rdx
    rax = t91;

    // 0x18149bcdd: sub rdx, r12
    rdx = t92;

    // 0x18149bce0: imul rax, r11
    rax = t93;

    // 0x18149bce4: add rax, rdx
    rax = t94;

    // 0x18149bce7: mov r9, rax
    r9 = v6859;

    // 0x18149bcea: lea ecx, [r10*8]
    rcx = t95;

    // 0x18149bcf2: shr edi, cl
    rdi = t96;

    // 0x18149bcf4: mov ecx, edi
    rcx = t96;

    // 0x18149bcf6: and cl, r15b
    rcx = t97;

    // 0x18149bcf9: lea eax, [rdi + r15]
    rax = t98;

    // 0x18149bcfd: mov edx, eax
    rdx = t98;

    // 0x18149bcff: lea esi, [rcx + rcx]
    rsi = t99;

    // 0x18149bd02: sub al, sil
    rax = t100;

    // 0x18149bd0f: and dl, 0x1f
    rdx = t101;

    // 0x18149bd19: shr dil, 5
    rdi = t102;

    // 0x18149bd1d: shr cl, 4
    rcx = t103;

    // 0x18149bd22: adc dil, sil
    rdi = t104;

    // 0x18149bd25: and al, 0x1f
    rax = t105;

    // 0x18149bd29: sbb dil, cl
    rdi = t106;

    // 0x18149bd2c: shl dil, 5
    rdi = t107;

    // 0x18149bd30: or dil, al
    rdi = t108;

    // 0x18149bd37: mov eax, dword ptr [r13 + r12]
    rax = t109;

    // 0x18149bd3c: mov ecx, eax
    rcx = t109;

    // 0x18149bd45: and ecx, r15d
    rcx = t110;

    // 0x18149bd48: add ecx, ecx
    rcx = t111;

    // 0x18149bd4a: lea edx, [rax + r15]
    rdx = t112;

    // 0x18149bd4e: mov esi, edx
    rsi = t112;

    // 0x18149bd50: sub edx, ecx
    rdx = t113;

    // 0x18149bd52: mov ecx, eax
    rcx = t109;

    // 0x18149bd59: and ecx, edi
    rcx = t114;

    // 0x18149bd5b: and esi, edi
    rsi = t115;

    // 0x18149bd5d: shr eax, 0x11
    rax = t116;

    // 0x18149bd62: adc ax, 0
    rax = t117;

    // 0x18149bd66: and edx, edi
    rdx = t118;

    // 0x18149bd6a: sbb ax, 0
    rax = t119;

    // 0x18149bd6e: shl eax, 0x11
    rax = t120;

    // 0x18149bd71: or eax, edx
    rax = t121;

    // 0x18149bd86: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3601;

    // 0x18149bdab: imul rcx, r11
    rcx = t122;

    // 0x18149bdaf: add rdx, rcx
    rdx = t123;

    // 0x18149bdbd: mov rbx, r14
    rbx = v6628;

    // 0x18149bdc0: mov r13d, dword ptr [rdx + r12]
    r13 = t121;

    // 0x18149bdc4: mov ecx, r13d
    rcx = t121;

    // 0x18149bdcc: and ecx, eax
    rcx = t124;

    // 0x18149bdd4: mov ecx, r13d
    rcx = t121;

    // 0x18149bdd7: shr ecx, 0x11
    rcx = t125;

    // 0x18149bde0: lea edx, [r13 + 1]
    rdx = t126;

    // 0x18149bde4: and edx, eax
    rdx = t127;

    // 0x18149bde9: mov eax, ecx
    rax = t125;

    // 0x18149bdeb: adc ax, 0
    rax = t128;

    // 0x18149bdef: shl eax, 0x11
    rax = t129;

    // 0x18149bdf2: mov r9, rax
    r9 = v7287;

    // 0x18149bdff: mov r8, qword ptr [rbp - 0x48]
    r8 = v3183;

    // 0x18149be03: mov rdi, r8
    rdi = v7298;

    // 0x18149be06: xor rdi, rsi
    rdi = v7296;

    // 0x18149be0d: mov rcx, rdi
    rcx = v7309;

    // 0x18149be14: mov rax, rdi
    rax = v7309;

    // 0x18149be1e: or r9d, edx
    r9 = t130;

    // 0x18149be39: mov rsi, r8
    rsi = v7298;

    // 0x18149be3c: xor rsi, rdx
    rsi = v7368;

    // 0x18149be43: mov rcx, rsi
    rcx = v7379;

    // 0x18149be4a: mov rdi, rsi
    rdi = v7379;

    // 0x18149be75: mov rdi, r8
    rdi = v7298;

    // 0x18149be78: mov r9, r8
    r9 = v7298;

    // 0x18149be7b: xor rdi, rsi
    rdi = v7435;

    // 0x18149be82: mov rcx, rdi
    rcx = v7448;

    // 0x18149be89: mov r8, rdi
    r8 = v7448;

    // 0x18149bebd: mov r11, qword ptr [rbp - 0x38]
    r11 = v3517;

    // 0x18149bec1: imul r14, r11
    r14 = v7508;

    // 0x18149bed8: mov rdi, r9
    rdi = v7439;

    // 0x18149bedb: mov r10, r9
    r10 = v7439;

    // 0x18149bede: xor rdi, rdx
    rdi = v7532;

    // 0x18149bee5: mov rcx, rdi
    rcx = v7545;

    // 0x18149beec: mov r8, rdi
    r8 = v7545;

    // 0x18149bf12: mov r9, rdx
    r9 = v7609;

    // 0x18149bf1f: mov r8, r10
    r8 = v7536;

    // 0x18149bf22: xor r8, rdi
    r8 = v7613;

    // 0x18149bf29: mov rcx, r8
    rcx = v7624;

    // 0x18149bf30: mov rdx, r8
    rdx = v7624;

    // 0x18149bf3d: mov r15, r9
    r15 = v7653;

    // 0x18149bf58: mov rdi, r13
    rdi = v7219;

    // 0x18149bf5b: xor rdi, rsi
    rdi = t131;

    // 0x18149bf5e: imul rdi, rsi
    rdi = t132;

    // 0x18149bf62: mov rcx, rdi
    rcx = v7702;

    // 0x18149bf65: shr rcx, 0x3c
    rcx = t133;

    // 0x18149bf69: mov rax, rdi
    rax = v7702;

    // 0x18149bf6c: shr rax, 0x20
    rax = t134;

    // 0x18149bf70: shr rax, cl
    rax = t135;

    // 0x18149bf80: xor rax, rdi
    rax = t136;

    // 0x18149bf83: imul rax, rsi
    rax = t137;

    // 0x18149bf91: mov rdi, r13
    rdi = v7219;

    // 0x18149bf94: xor rdi, rsi
    rdi = t138;

    // 0x18149bf97: imul rdi, rsi
    rdi = t139;

    // 0x18149bf9b: mov rcx, rdi
    rcx = v7763;

    // 0x18149bf9e: shr rcx, 0x3c
    rcx = t140;

    // 0x18149bfa2: mov rdx, rdi
    rdx = v7763;

    // 0x18149bfa5: shr rdx, 0x20
    rdx = t141;

    // 0x18149bfa9: shr rdx, cl
    rdx = t142;

    // 0x18149bfac: xor rdx, rdi
    rdx = t143;

    // 0x18149bfaf: imul rdx, rsi
    rdx = t144;

    // 0x18149bfb3: xor rdx, rax
    rdx = t145;

    // 0x18149bfc0: mov rdi, r13
    rdi = v7219;

    // 0x18149bfc3: xor rdi, rsi
    rdi = t146;

    // 0x18149bfc6: imul rdi, rsi
    rdi = t147;

    // 0x18149bfca: mov rcx, rdi
    rcx = v7821;

    // 0x18149bfcd: shr rcx, 0x3c
    rcx = t148;

    // 0x18149bfd1: mov r9, rdi
    r9 = v7821;

    // 0x18149bfd4: shr r9, 0x20
    r9 = t149;

    // 0x18149bfd8: shr r9, cl
    r9 = t150;

    // 0x18149bfe5: xor rcx, rdx
    rcx = t151;

    // 0x18149bfe8: xor r9, rdi
    r9 = t152;

    // 0x18149bfeb: imul r9, rsi
    r9 = t153;

    // 0x18149bfef: xor r9, rax
    r9 = t154;

    // 0x18149bffc: xor rdx, r9
    rdx = t155;

    // 0x18149c009: mov rdi, r11
    rdi = v7510;

    // 0x18149c00c: imul rdi, rsi
    rdi = v7886;

    // 0x18149c017: mov rsi, rbx
    rsi = v7217;

    // 0x18149c01d: sub rdi, r10
    rdi = v7890;

    // 0x18149c039: or rdx, rcx
    rdx = t156;

    // 0x18149c03c: sete dl
    rdx = t157;

    // 0x18149c049: mov r11, r13
    r11 = v7219;

    // 0x18149c04c: xor r11, r9
    r11 = t158;

    // 0x18149c04f: imul r11, r9
    r11 = t159;

    // 0x18149c053: mov rcx, r11
    rcx = v7970;

    // 0x18149c056: shr rcx, 0x3c
    rcx = t160;

    // 0x18149c05a: mov rbx, r11
    rbx = v7970;

    // 0x18149c05d: shr rbx, 0x20
    rbx = t161;

    // 0x18149c061: shr rbx, cl
    rbx = t162;

    // 0x18149c064: xor rbx, r11
    rbx = t163;

    // 0x18149c067: imul rbx, r9
    rbx = t164;

    // 0x18149c06b: and dl, sil
    rdx = t165;

    // 0x18149c06e: xor rbx, rax
    rbx = t166;

    // 0x18149c081: sete r12b
    r12 = t167;

    // 0x18149c08f: mov rbx, r13
    rbx = v7219;

    // 0x18149c092: xor rbx, r11
    rbx = t168;

    // 0x18149c095: imul rbx, r11
    rbx = t169;

    // 0x18149c099: mov rcx, rbx
    rcx = v8054;

    // 0x18149c09c: shr rcx, 0x3c
    rcx = t170;

    // 0x18149c0a0: mov r9, rbx
    r9 = v8054;

    // 0x18149c0a3: shr r9, 0x20
    r9 = t171;

    // 0x18149c0a7: shr r9, cl
    r9 = t172;

    // 0x18149c0b4: xor r9, rbx
    r9 = t173;

    // 0x18149c0b7: imul r9, r11
    r9 = t174;

    // 0x18149c0bb: xor r9, rax
    r9 = t175;

    // 0x18149c0be: add r9, rdi
    r9 = t176;

    // 0x18149c0c1: sub r9, r8
    r9 = v8121;

    // 0x18149c0ce: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5408;

    // 0x18149c0d5: mov rbx, r15
    rbx = v8139;

    // 0x18149c0d8: xor rbx, r11
    rbx = v8137;

    // 0x18149c0df: mov rcx, rbx
    rcx = v8150;

    // 0x18149c0e6: mov rdx, rbx
    rdx = v8150;

    // 0x18149c0fa: add rsi, r9
    rsi = t177;

    // 0x18149c10e: mov r11, r15
    r11 = v8139;

    // 0x18149c111: xor r11, r9
    r11 = v8200;

    // 0x18149c118: mov rcx, r11
    rcx = v8211;

    // 0x18149c11f: mov rbx, r11
    rbx = v8211;

    // 0x18149c14a: mov rax, r15
    rax = v8139;

    // 0x18149c14d: xor rax, r11
    rax = v8267;

    // 0x18149c154: mov rcx, rax
    rcx = v8278;

    // 0x18149c15b: mov rbx, rax
    rbx = v8278;

    // 0x18149c190: mov rbx, r15
    rbx = v8139;

    // 0x18149c193: xor rbx, r9
    rbx = v8347;

    // 0x18149c19a: mov rcx, rbx
    rcx = v8358;

    // 0x18149c1a1: mov r11, rbx
    r11 = v8358;

    // 0x18149c1b2: mov r12, qword ptr [rbp - 0x10]
    r12 = v2896;

    // 0x18149c1d6: mov rbx, rcx
    rbx = v8430;

    // 0x18149c1e7: mov r9, r15
    r9 = v8139;

    // 0x18149c1ea: xor r9, rax
    r9 = v8450;

    // 0x18149c1f1: mov rcx, r9
    rcx = v8461;

    // 0x18149c1f8: mov r11, r9
    r11 = v8461;

    // 0x18149c20f: sub r11, r8
    r11 = v8508;

    // 0x18149c212: sub r11, rsi
    r11 = v8516;

    // 0x18149c222: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4134;

    // 0x18149c226: and dl, r12b
    rdx = t178;

    // 0x18149c229: add rsi, r8
    rsi = v7946;

    // 0x18149c230: sub rdi, rsi
    rdi = v7915;

    // 0x18149c233: sub rdi, rax
    rdi = v8563;

    // 0x18149c24a: add r14, r10
    r14 = v8589;

    // 0x18149c24d: add r14, rsi
    r14 = v8597;

    // 0x18149c250: add r14, rax
    r14 = v8605;

    // 0x18149c26b: add rax, rcx
    rax = v8623;

    // 0x18149c27a: mov rax, rdx
    rax = v8667;

    // 0x18149c27d: or rax, rcx
    rax = v8669;

    // 0x18149c283: add rax, rdx
    rax = v8680;

    // 0x18149c28c: add rdx, rcx
    rdx = v8669;

    // 0x18149c2af: or rax, rsi
    rax = v8745;

    // 0x18149c2b5: mov rsi, rdx
    rsi = v8768;

    // 0x18149c2b8: or rsi, rcx
    rsi = v8669;

    // 0x18149c2be: add rsi, rdx
    rsi = v8779;

    // 0x18149c2c8: add rdx, rcx
    rdx = v8669;

    // 0x18149c2e1: or rsi, rdi
    rsi = v8844;

    // 0x18149c2e4: sub rsi, rax
    rsi = v8858;

    // 0x18149c2ec: add rsi, rax
    rsi = v8761;

    // 0x18149c2f9: mov rax, r15
    rax = v8139;

    // 0x18149c2fc: xor rax, r11
    rax = v8885;

    // 0x18149c303: mov rcx, rax
    rcx = v8896;

    // 0x18149c30a: mov rdi, rax
    rdi = v8896;

    // 0x18149c321: xor r15, r8
    r15 = v8932;

    // 0x18149c328: mov rcx, r15
    rcx = v8941;

    // 0x18149c32f: mov rax, r15
    rax = v8941;

    // 0x18149c347: mov r12, rax
    r12 = v8981;

    // 0x18149c354: lea r10d, [r8 + r13]
    r10 = t179;

    // 0x18149c358: add r10d, 0xa06e259e
    r10 = t180;

    // 0x18149c364: and r10d, ecx
    r10 = t181;

    // 0x18149c367: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3517;

    // 0x18149c36b: or rdx, qword ptr [rbp - 0x60]
    rdx = v9025;

    // 0x18149c36f: mov r11, qword ptr [rbp - 0x78]
    r11 = v2805;

    // 0x18149c373: sub r11, rsi
    r11 = v9034;

    // 0x18149c376: imul r11, rdx
    r11 = v9036;

    // 0x18149c38b: mov rax, qword ptr [rbp - 0xe0]
    rax = v7339;

    // 0x18149c392: imul rcx, rax
    rcx = t182;

    // 0x18149c396: sub rcx, rsi
    rcx = v9063;

    // 0x18149c399: sub rcx, r11
    rcx = t183;

    // 0x18149c39c: mov r15, qword ptr [rbp - 0x28]
    r15 = v7933;

    // 0x18149c3a4: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3640;

    // 0x18149c3ab: sub rbx, rsi
    rbx = v9089;

    // 0x18149c3ae: sub rbx, r11
    rbx = t184;

    // 0x18149c3b1: sub rbx, rcx
    rbx = v9099;

    // 0x18149c3b4: mov r9, rbx
    r9 = v9107;

    // 0x18149c3ce: adc r8w, word ptr [rbp - 0xa4]
    r8 = t185;

    // 0x18149c3d6: mov r14, qword ptr [rbp - 0x88]
    r14 = v7202;

    // 0x18149c3e5: shl r8d, 0x11
    r8 = t186;

    // 0x18149c3e9: or r8d, r10d
    r8 = t187;

    // 0x18149c3ec: sub r8, rsi
    r8 = v9172;

    // 0x18149c3ef: sub r8, r11
    r8 = t188;

    // 0x18149c3f2: add r11, rsi
    r11 = v9044;

    // 0x18149c3f5: sub r8, rcx
    r8 = v9187;

    // 0x18149c3f8: add r11, rcx
    r11 = v9195;

    // 0x18149c3fb: sub r8, r9
    r8 = v9203;

    // 0x18149c3fe: sub rbx, r9
    rbx = v9107;

    // 0x18149c401: add r11, r9
    r11 = v9211;

    // 0x18149c404: mov r13, qword ptr [rbp - 0x18]
    r13 = v8430;

    // 0x18149c40c: sub rbx, r8
    rbx = v9227;

    // 0x18149c40f: add r11, r8
    r11 = v9235;

    // 0x18149c412: mov rax, qword ptr [rbp - 0x30]
    rax = v8631;

    // 0x18149c41a: add r11, rbx
    r11 = v9257;

    // 0x18149c41d: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2673;

    // 0x18149c424: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8648;

    // 0x18149c42f: mov r9, qword ptr [rbp - 0x120]
    r9 = v2831;

    // 0x18149c436: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3024;

    // 0x18149c43d: sub r9, rsi
    r9 = t189;

    // 0x18149c440: mov rcx, rdx
    rcx = v9027;

    // 0x18149c443: or rcx, r15
    rcx = v9317;

    // 0x18149c446: imul r9, rcx
    r9 = v9309;

    // 0x18149c44a: add r9, rsi
    r9 = t190;

    // 0x18149c457: mov r10, qword ptr [rbp - 8]
    r10 = v2857;

    // 0x18149c46b: mov r15, r12
    r15 = v8987;

    // 0x18149c48b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2992;

    // 0x18149c492: xor rsi, rdi
    rsi = t191;

    // 0x18149c495: xor r8, rdi
    r8 = t192;

    // 0x18149c498: sub rsi, r9
    rsi = t193;

    // 0x18149c49b: mov r14, qword ptr [rbp - 0x58]
    r14 = v8085;

    // 0x18149c49f: mov rdi, r14
    rdi = v9411;

    // 0x18149c4a6: sub r8, r9
    r8 = t194;

    // 0x18149c4a9: add r9, rdi
    r9 = v9330;

    // 0x18149c4ac: sub r8, rdi
    r8 = v9419;

    // 0x18149c4af: sub rsi, rdi
    rsi = v9403;

    // 0x18149c4b6: add r9, r8
    r9 = v9427;

    // 0x18149c4b9: sub rsi, r8
    rsi = v9443;

    // 0x18149c4c0: mov r11, rax
    r11 = v9265;

    // 0x18149c4c3: add rsi, r9
    rsi = v9455;

    // 0x18149c4c6: mov r13, rbx
    r13 = v9279;

    // 0x18149c4cd: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6049;

    // 0x18149c4d4: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5999;

    // 0x18149c4d8: add rsi, rdi
    rsi = v9500;

    // 0x18149c4f3: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6117;

    // 0x18149c501: or rdx, rsi
    rdx = v9520;

    // 0x18149c504: mov rax, qword ptr [rbp - 0xe8]
    rax = v6143;

    // 0x18149c50f: add rax, qword ptr [rbp - 0x100]
    rax = v6097;

    // 0x18149c516: mov r12, rdx
    r12 = v9552;

    // 0x18149c51f: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6540;

    // 0x18149c523: imul rax, rbx
    rax = v9586;

    // 0x18149c527: mov rsi, r12
    rsi = v9578;

    // 0x18149c52d: mov r9, qword ptr [rbp - 0x128]
    r9 = v2844;

    // 0x18149c534: add r9, rsi
    r9 = t195;

    // 0x18149c537: imul r9, rcx
    r9 = v9612;

    // 0x18149c54f: sub rdi, r9
    rdi = t196;

    // 0x18149c55c: add rcx, rdi
    rcx = t197;

    // 0x18149c56f: mov rsi, rcx
    rsi = v9659;

    // 0x18149c576: sub rdi, r9
    rdi = t198;

    // 0x18149c579: sub rdi, rsi
    rdi = v9690;

    // 0x18149c586: add r8, rdi
    r8 = t199;

    // 0x18149c593: add rax, r9
    rax = t200;

    // 0x18149c596: sub rcx, rsi
    rcx = v9659;

    // 0x18149c599: add rax, rsi
    rax = v9735;

    // 0x18149c5a1: sub rcx, r8
    rcx = v9743;

    // 0x18149c5a4: add rax, r8
    rax = v9751;

    // 0x18149c5ab: add rax, rcx
    rax = v9771;

    // 0x18149c5b5: mov rsi, r10
    rsi = v9340;

    // 0x18149c5c2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6634;

    // 0x18149c5c9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4044;

    // 0x18149c5d0: sub rsi, rdi
    rsi = v9832;

    // 0x18149c5d7: add rsi, rdi
    rsi = v9823;

    // 0x18149c5da: mov r11, rsi
    r11 = v9851;

    // 0x18149c5e7: mov r8, qword ptr [rbp - 0x130]
    r8 = v2966;

    // 0x18149c5ee: imul r9, r8
    r9 = t201;

    // 0x18149c5f2: sub r8, rsi
    r8 = v9863;

    // 0x18149c5f5: imul r8, qword ptr [rbp - 0xd8]
    r8 = v9869;

    // 0x18149c5fd: mov rax, qword ptr [rbp - 0x48]
    rax = v3183;

    // 0x18149c604: imul rax, qword ptr [rbp - 0x108]
    rax = v9883;

    // 0x18149c613: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3005;

    // 0x18149c61a: add rcx, r12
    rcx = v9906;

    // 0x18149c61d: mov rsi, rcx
    rsi = v9916;

    // 0x18149c620: mov r10, qword ptr [rbp - 0x60]
    r10 = v7653;

    // 0x18149c628: sub rcx, rsi
    rcx = v9916;

    // 0x18149c635: add rax, rcx
    rax = v9940;

    // 0x18149c638: add r12, qword ptr [rbp - 0xb0]
    r12 = v5408;

    // 0x18149c64c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7933;

    // 0x18149c658: sub r12, rsi
    r12 = v9950;

    // 0x18149c65b: sub r12, rax
    r12 = v9984;

    // 0x18149c65e: mov rax, r12
    rax = v9992;

    // 0x18149c669: add rdi, r12
    rdi = v9960;

    // 0x18149c66c: sub rdi, rax
    rdi = v10017;

    // 0x18149c680: mov rax, qword ptr [rbp - 0x38]
    rax = v3517;

    // 0x18149c689: or rdi, r10
    rdi = v9926;

    // 0x18149c6b0: add r13, rdx
    r13 = v10099;

    // 0x18149c6b7: sub rdx, r13
    rdx = v10095;

    // 0x18149c6c4: add rbx, rdx
    rbx = v10121;

    // 0x18149c6c7: mov rdi, r14
    rdi = v9411;

    // 0x18149c6ce: sub rdx, rbx
    rdx = v10113;

    // 0x18149c6db: add r14, rdx
    r14 = v10145;

    // 0x18149c6e8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6626;

    // 0x18149c6f7: sub rax, r11
    rax = v10159;

    // 0x18149c6fa: sub rax, r8
    rax = t202;

    // 0x18149c701: sub r9, r11
    r9 = v9865;

    // 0x18149c704: sub r9, r8
    r9 = t203;

    // 0x18149c707: sub r9, rax
    r9 = v10202;

    // 0x18149c70a: mov rcx, r9
    rcx = v10210;

    // 0x18149c711: sub rdx, r11
    rdx = v10157;

    // 0x18149c714: sub rdx, r8
    rdx = t204;

    // 0x18149c717: sub rdx, rax
    rdx = v10232;

    // 0x18149c71a: sub rdx, rcx
    rdx = v10240;

    // 0x18149c71d: mov r15, qword ptr [rbp - 0x18]
    r15 = v8430;

    // 0x18149c725: mov r11, rdx
    r11 = v10258;

    // 0x18149c728: mov rdx, qword ptr [rbp - 8]
    rdx = v10035;

    // 0x18149c734: mov r10, qword ptr [rbp - 0x30]
    r10 = v8631;

    // 0x18149c738: or r15, r10
    r15 = v10281;

    // 0x18149c743: or r15, rdi
    r15 = v10131;

    // 0x18149c750: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2919;

    // 0x18149c75f: add r14, rdx
    r14 = v10314;

    // 0x18149c762: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x18149c770: add r8, qword ptr [rbp - 0x50]
    r8 = v9877;

    // 0x18149c774: add r8, rax
    r8 = v10345;

    // 0x18149c777: sub r9, rcx
    r9 = v10210;

    // 0x18149c77a: add r8, rcx
    r8 = v10353;

    // 0x18149c77d: sub r9, r11
    r9 = v10361;

    // 0x18149c780: add r8, r11
    r8 = v10369;

    // 0x18149c787: add r8, r9
    r8 = v10385;

    // 0x18149c79b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2979;

    // 0x18149c7a2: imul rax, rcx
    rax = t205;

    // 0x18149c7aa: add rax, rcx
    rax = v10418;

    // 0x18149c7b4: mov rax, qword ptr [rbp - 0x78]
    rax = v10002;

    // 0x18149c7b8: sub r12, rax
    r12 = v9992;

    // 0x18149c7bb: mov rcx, qword ptr [rbp - 8]
    rcx = v10266;

    // 0x18149c7bf: sub r12, rcx
    r12 = v10449;

    // 0x18149c7c6: add rsi, qword ptr [rbp - 0x98]
    rsi = v9552;

    // 0x18149c7d1: add rsi, qword ptr [rbp - 0x20]
    rsi = v9969;

    // 0x18149c7d5: add rsi, rax
    rsi = v10447;

    // 0x18149c7d8: add rsi, rcx
    rsi = v10457;

    // 0x18149c7db: add rsi, r12
    rsi = v10467;

    // 0x18149c7ef: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x18149c808: add rcx, rax
    rcx = v10546;

    // 0x18149c835: add rax, qword ptr [rbp - 0x80]
    rax = v2818;

    // 0x18149c839: add rax, r13
    rax = v10594;

    // 0x18149c83c: add rax, rbx
    rax = v10602;

    // 0x18149c83f: add rax, qword ptr [rbp - 0x18]
    rax = v10610;

    // 0x18149c843: mov rcx, rax
    rcx = v10618;

    // 0x18149c857: mov r12, rdi
    r12 = v10332;

    // 0x18149c861: pop rbp
    rbp = v2057;

    // 0x180f6a3ec: mov rbp, rsp
    rbp = v10661;

    // 0x180f6a3f6: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180f6a402: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x180f6a40e: mov r10, qword ptr [r12 + 0x170]
    r10 = v10511;

    // 0x180f6a416: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v10569;

    // 0x180f6a46c: imul rcx, rdx
    rcx = v10786;

    // 0x180f6a494: xor rax, rdi
    rax = t206;

    // 0x180f6a4a8: seta al
    rax = t207;

    // 0x180f6a4cf: mov rdi, r10
    rdi = v10709;

    // 0x180f6a4d2: xor rdi, rsi
    rdi = v10904;

    // 0x180f6a4d9: mov rcx, rdi
    rcx = v10915;

    // 0x180f6a4e0: mov r8, rdi
    r8 = v10915;

    // 0x180f6a4e7: shr r8, cl
    r8 = v10930;

    // 0x180f6a4f7: mov r9, r10
    r9 = v10709;

    // 0x180f6a4fa: mov r11, r10
    r11 = v10709;

    // 0x180f6a4fd: xor r9, rdi
    r9 = v10951;

    // 0x180f6a504: mov rcx, r9
    rcx = v10964;

    // 0x180f6a50b: mov r10, r9
    r10 = v10964;

    // 0x180f6a54f: mov rdi, r11
    rdi = v10955;

    // 0x180f6a552: xor rdi, rsi
    rdi = v11055;

    // 0x180f6a559: mov rcx, rdi
    rcx = v11077;

    // 0x180f6a560: mov r9, rdi
    r9 = v11077;

    // 0x180f6a5a0: mov rdi, r11
    rdi = v10955;

    // 0x180f6a5a3: xor rdi, rsi
    rdi = v11175;

    // 0x180f6a5aa: mov rcx, rdi
    rcx = v11186;

    // 0x180f6a5b1: mov r10, rdi
    r10 = v11186;

    // 0x180f6a5e6: mov r13, qword ptr [r12 + 8]
    r13 = v2059;

    // 0x180f6a5f5: mov rdi, r13
    rdi = v11283;

    // 0x180f6a5f8: xor rdi, rsi
    rdi = t208;

    // 0x180f6a5fb: imul rdi, rsi
    rdi = t209;

    // 0x180f6a5ff: mov rcx, rdi
    rcx = v11296;

    // 0x180f6a602: shr rcx, 0x3c
    rcx = t210;

    // 0x180f6a606: mov r8, rdi
    r8 = v11296;

    // 0x180f6a609: shr r8, 0x20
    r8 = t211;

    // 0x180f6a60d: shr r8, cl
    r8 = t212;

    // 0x180f6a610: xor r8, rdi
    r8 = t213;

    // 0x180f6a613: imul r8, rsi
    r8 = t214;

    // 0x180f6a621: mov rbx, r13
    rbx = v11283;

    // 0x180f6a624: xor rbx, rsi
    rbx = t215;

    // 0x180f6a627: imul rbx, rsi
    rbx = t216;

    // 0x180f6a62b: mov rcx, rbx
    rcx = v11347;

    // 0x180f6a62e: shr rcx, 0x3c
    rcx = t217;

    // 0x180f6a632: mov rdi, rbx
    rdi = v11347;

    // 0x180f6a635: shr rdi, 0x20
    rdi = t218;

    // 0x180f6a639: shr rdi, cl
    rdi = t219;

    // 0x180f6a63c: xor rdi, rbx
    rdi = t220;

    // 0x180f6a63f: imul rdi, rsi
    rdi = t221;

    // 0x180f6a643: xor rdi, r8
    rdi = t222;

    // 0x180f6a646: mov r9, r8
    r9 = v11332;

    // 0x180f6a653: mov r14, r13
    r14 = v11283;

    // 0x180f6a656: xor r14, rbx
    r14 = t223;

    // 0x180f6a659: imul r14, rbx
    r14 = t224;

    // 0x180f6a65d: mov rcx, r14
    rcx = v11407;

    // 0x180f6a660: shr rcx, 0x3c
    rcx = t225;

    // 0x180f6a664: mov rsi, r14
    rsi = v11407;

    // 0x180f6a667: shr rsi, 0x20
    rsi = t226;

    // 0x180f6a66b: shr rsi, cl
    rsi = t227;

    // 0x180f6a678: xor rcx, rdi
    rcx = t228;

    // 0x180f6a67b: mov r8, rcx
    r8 = v11438;

    // 0x180f6a685: xor rsi, r14
    rsi = t229;

    // 0x180f6a688: imul rsi, rbx
    rsi = t230;

    // 0x180f6a68c: xor rsi, r9
    rsi = t231;

    // 0x180f6a6a0: mov rbx, r13
    rbx = v11283;

    // 0x180f6a6a3: xor rbx, rdi
    rbx = t232;

    // 0x180f6a6a6: imul rbx, rdi
    rbx = t233;

    // 0x180f6a6aa: mov rcx, rbx
    rcx = v11498;

    // 0x180f6a6ad: shr rcx, 0x3c
    rcx = t234;

    // 0x180f6a6b1: mov r14, rbx
    r14 = v11498;

    // 0x180f6a6b4: shr r14, 0x20
    r14 = t235;

    // 0x180f6a6b8: shr r14, cl
    r14 = t236;

    // 0x180f6a6c5: xor rcx, rsi
    rcx = t237;

    // 0x180f6a6cf: xor r14, rbx
    r14 = t238;

    // 0x180f6a6d2: imul r14, rdi
    r14 = t239;

    // 0x180f6a6d6: xor r14, r9
    r14 = t240;

    // 0x180f6a6e3: xor rsi, r14
    rsi = t241;

    // 0x180f6a6f5: or rcx, r8
    rcx = t242;

    // 0x180f6a6f8: or rcx, rsi
    rcx = t243;

    // 0x180f6a700: sete cl
    rcx = t244;

    // 0x180f6a703: and ecx, edx
    rcx = t245;

    // 0x180f6a70c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v10548;

    // 0x180f6a71e: mov rdi, rcx
    rdi = v11635;

    // 0x180f6a721: mov rsi, rcx
    rsi = v11635;

    // 0x180f6a72b: mov rcx, rdi
    rcx = v11650;

    // 0x180f6a732: mov r8, rdi
    r8 = v11650;

    // 0x180f6a746: mov r14, rsi
    r14 = v11641;

    // 0x180f6a750: mov rcx, r14
    rcx = v11690;

    // 0x180f6a75e: mov r12, r14
    r12 = v11690;

    // 0x180f6a794: mov rbx, rsi
    rbx = v11641;

    // 0x180f6a79e: mov rcx, rbx
    rcx = v11790;

    // 0x180f6a7a5: mov r14, rbx
    r14 = v11790;

    // 0x180f6a7b6: mov rdi, r8
    rdi = v11737;

    // 0x180f6a7d0: mov r8, r15
    r8 = v10711;

    // 0x180f6a7f1: mov r14, rsi
    r14 = v11641;

    // 0x180f6a7fb: mov rcx, r14
    rcx = v11903;

    // 0x180f6a802: mov r12, r14
    r12 = v11903;

    // 0x180f6a837: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10955;

    // 0x180f6a83e: mov r14, rdi
    r14 = v11978;

    // 0x180f6a841: xor r14, rdx
    r14 = v11976;

    // 0x180f6a848: mov rcx, r14
    rcx = v11989;

    // 0x180f6a84f: mov r12, r14
    r12 = v11989;

    // 0x180f6a86a: mov rdx, rdi
    rdx = v11978;

    // 0x180f6a86d: xor rdx, r14
    rdx = v12029;

    // 0x180f6a874: mov rcx, rdx
    rcx = v12040;

    // 0x180f6a87b: mov r9, rdx
    r9 = v12040;

    // 0x180f6a88f: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v10891;

    // 0x180f6a8b9: mov rax, rdi
    rax = v11978;

    // 0x180f6a8bc: xor rax, rdx
    rax = v12114;

    // 0x180f6a8c3: mov rcx, rax
    rcx = v12125;

    // 0x180f6a8ca: mov r12, rax
    r12 = v12125;

    // 0x180f6a8f0: mov rax, rcx
    rax = v12189;

    // 0x180f6a904: mov rdx, rdi
    rdx = v11978;

    // 0x180f6a907: xor rdx, r8
    rdx = v12204;

    // 0x180f6a90e: mov rcx, rdx
    rcx = v12215;

    // 0x180f6a915: mov r12, rdx
    r12 = v12215;

    // 0x180f6a966: or rax, rdx
    rax = v12324;

    // 0x180f6a977: or r10, qword ptr [rbp - 0x98]
    r10 = v11617;

    // 0x180f6a97e: or r10, rax
    r10 = t246;

    // 0x180f6a985: mov rax, qword ptr [rbp - 0x20]
    rax = v11270;

    // 0x180f6a98d: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v11162;

    // 0x180f6a9a0: or rdx, rax
    rdx = v12413;

    // 0x180f6a9a3: or rdx, r10
    rdx = t247;

    // 0x180f6a9b7: imul rax, rdx
    rax = t248;

    // 0x180f6a9c5: add rcx, rax
    rcx = t249;

    // 0x180f6a9c8: mov rax, qword ptr [rbp - 0xd8]
    rax = v10646;

    // 0x180f6a9de: mov rcx, qword ptr [rax]
    rcx = v9281;

    // 0x180f6a9e8: mov rcx, qword ptr [rax + 0x38]
    rcx = v9271;

    // 0x180f6a9f3: mov rcx, qword ptr [rax + 0x50]
    rcx = v2234;

    // 0x180f6a9fe: mov rcx, qword ptr [rax + 0x78]
    rcx = v9477;

    // 0x180f6aa09: mov rcx, qword ptr [rax + 0x80]
    rcx = v9783;

    // 0x180f6aa14: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x180f6aa22: mov rcx, qword ptr [rax + 0xc8]
    rcx = v10397;

    // 0x180f6aa30: mov rcx, qword ptr [rax + 0xf0]
    rcx = v10428;

    // 0x180f6aa4c: mov rcx, qword ptr [rax + 0x178]
    rcx = v2057;

    // 0x180f6aa80: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10806;

    // 0x180f6aa84: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10844;

    // 0x180f6aa96: mov r8, qword ptr [rbp - 0x90]
    r8 = v10711;

    // 0x180f6aaa0: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10757;

    // 0x180f6aaa4: mov rax, rbx
    rax = v12682;

    // 0x180f6aac0: imul rdx, rax
    rdx = v12696;

    // 0x180f6aac4: mov r10, qword ptr [rbp - 0x58]
    r10 = v10683;

    // 0x180f6aaef: mov r15, rdx
    r15 = v12759;

    // 0x180f6ab10: mov r8, rbx
    r8 = v12682;

    // 0x180f6ab23: imul rbx, rax
    rbx = v12822;

    // 0x180f6ab37: mov r10, rax
    r10 = v12844;

    // 0x180f6ab46: mov r8d, r13d
    r8 = t250;

    // 0x180f6ab49: and r8d, edx
    r8 = t251;

    // 0x180f6ab4c: lea r14d, [r13 + 0x108]
    r14 = t252;

    // 0x180f6ab53: and r14d, edx
    r14 = t253;

    // 0x180f6ab56: mov rax, r13
    rax = v11283;

    // 0x180f6ab59: shr rax, 0x17
    rax = t254;

    // 0x180f6ab5d: mov r12d, eax
    r12 = t255;

    // 0x180f6ab60: and r12d, edx
    r12 = t256;

    // 0x180f6ab66: adc eax, 0
    rax = t257;

    // 0x180f6ab69: mov r8d, eax
    r8 = t257;

    // 0x180f6ab6c: and r8d, edx
    r8 = t258;

    // 0x180f6ab6f: shl rax, 0x17
    rax = t259;

    // 0x180f6ab73: or rax, r14
    rax = t260;

    // 0x180f6ab76: mov r14, r13
    r14 = v11283;

    // 0x180f6ab79: shr r14, 0x2e
    r14 = t261;

    // 0x180f6ab8e: adc r14d, 0
    r14 = t262;

    // 0x180f6abab: and r8, rax
    r8 = t263;

    // 0x180f6abae: shl r14, 0x2e
    r14 = t264;

    // 0x180f6abbc: mov rdx, rdi
    rdx = v11978;

    // 0x180f6abbf: xor rdx, rax
    rdx = v13019;

    // 0x180f6abc6: mov rcx, rdx
    rcx = v13030;

    // 0x180f6abcd: mov rsi, rdx
    rsi = v13030;

    // 0x180f6abde: sub r8, r12
    r8 = t265;

    // 0x180f6abe1: add r8, r14
    r8 = t266;

    // 0x180f6abf3: imul r8, qword ptr [rbp - 0xa8]
    r8 = v13069;

    // 0x180f6ac0a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11144;

    // 0x180f6ac25: mov rbx, r13
    rbx = v11283;

    // 0x180f6ac28: xor rbx, rdx
    rbx = t267;

    // 0x180f6ac2b: imul rbx, rdx
    rbx = t268;

    // 0x180f6ac2f: mov rcx, rbx
    rcx = v13168;

    // 0x180f6ac32: shr rcx, 0x3c
    rcx = t269;

    // 0x180f6ac36: mov rsi, rbx
    rsi = v13168;

    // 0x180f6ac39: shr rsi, 0x20
    rsi = t270;

    // 0x180f6ac3d: shr rsi, cl
    rsi = t271;

    // 0x180f6ac4c: mov r11, qword ptr [rbp - 0x48]
    r11 = v11257;

    // 0x180f6ac53: xor rsi, rbx
    rsi = t272;

    // 0x180f6ac56: imul rsi, rdx
    rsi = t273;

    // 0x180f6ac5a: xor rsi, qword ptr [rbp - 0x118]
    rsi = t274;

    // 0x180f6ac73: sub rax, r15
    rax = v13252;

    // 0x180f6ac76: mov r14, qword ptr [rbp - 0xc8]
    r14 = v12357;

    // 0x180f6ac7d: imul rax, r14
    rax = v13254;

    // 0x180f6ac81: add rax, r15
    rax = v13264;

    // 0x180f6ac84: mov rcx, rsi
    rcx = v13230;

    // 0x180f6ac87: sub rcx, rax
    rcx = t275;

    // 0x180f6ac94: add r10, rcx
    r10 = t276;

    // 0x180f6ac97: mov r15, qword ptr [rbp - 0x98]
    r15 = v11617;

    // 0x180f6ac9e: imul r10, r15
    r10 = t277;

    // 0x180f6aca2: add r10, rax
    r10 = t278;

    // 0x180f6acaf: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11641;

    // 0x180f6acba: mov rcx, rdx
    rcx = v13321;

    // 0x180f6acc1: mov rbx, rdx
    rbx = v13321;

    // 0x180f6ace3: sub rsi, r10
    rsi = t279;

    // 0x180f6ace6: imul rsi, qword ptr [rbp - 0x30]
    rsi = v13370;

    // 0x180f6aceb: sub rbx, r10
    rbx = t280;

    // 0x180f6acee: sub rbx, rsi
    rbx = t281;

    // 0x180f6acfb: mov rdx, rdi
    rdx = v11978;

    // 0x180f6acfe: xor rdx, rax
    rdx = v13398;

    // 0x180f6ad05: mov rcx, rdx
    rcx = v13409;

    // 0x180f6ad0c: mov rdi, rdx
    rdi = v13409;

    // 0x180f6ad20: add rcx, rbx
    rcx = t282;

    // 0x180f6ad31: mov r9, qword ptr [rbp - 0xc0]
    r9 = v12306;

    // 0x180f6ad3c: lea rax, [rsi + rcx]
    rax = v13378;

    // 0x180f6ad40: add rax, r10
    rax = t283;

    // 0x180f6ad43: mov rdx, rdi
    rdx = v13459;

    // 0x180f6ad46: sub rdx, r10
    rdx = t284;

    // 0x180f6ad49: sub rdx, rsi
    rdx = t285;

    // 0x180f6ad4c: sub rdx, rcx
    rdx = v13503;

    // 0x180f6ad59: sub rcx, rax
    rcx = t286;

    // 0x180f6ad5c: imul rcx, qword ptr [rbp - 0x38]
    rcx = v13521;

    // 0x180f6ad61: sub rdx, rcx
    rdx = t287;

    // 0x180f6ad6e: add rsi, rdx
    rsi = t288;

    // 0x180f6ad71: add rax, qword ptr [rbp - 0xd0]
    rax = t289;

    // 0x180f6ad78: add rax, rcx
    rax = t290;

    // 0x180f6ad85: add rcx, rax
    rcx = t291;

    // 0x180f6ad88: mov r10, qword ptr [rbp - 0x10]
    r10 = v12422;

    // 0x180f6ad90: add rcx, rsi
    rcx = v13569;

    // 0x180f6ad97: mov rbx, qword ptr [rbp - 0x90]
    rbx = v10711;

    // 0x180f6ada6: mov rax, qword ptr [rbp - 0xb8]
    rax = v12563;

    // 0x180f6adad: shr rax, cl
    rax = t292;

    // 0x180f6adb4: mov rcx, r11
    rcx = v13212;

    // 0x180f6adc9: add rdx, rax
    rdx = v13623;

    // 0x180f6adcc: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v12511;

    // 0x180f6add3: sub rsi, rax
    rsi = t293;

    // 0x180f6ade4: add rax, rsi
    rax = v13663;

    // 0x180f6ade7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v12384;

    // 0x180f6adeb: or rcx, r10
    rcx = v13685;

    // 0x180f6adf2: imul rax, rcx
    rax = t294;

    // 0x180f6adf6: add rax, rdx
    rax = t295;

    // 0x180f6ae07: mov rdx, r13
    rdx = v11283;

    // 0x180f6ae0a: and rdx, rax
    rdx = t296;

    // 0x180f6ae0d: lea rsi, [r13 + 8]
    rsi = t297;

    // 0x180f6ae11: and rsi, rax
    rsi = t298;

    // 0x180f6ae14: mov r12, qword ptr [rbp - 0x100]
    r12 = v12589;

    // 0x180f6ae1b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v12537;

    // 0x180f6ae22: sub rcx, r12
    rcx = t299;

    // 0x180f6ae29: or r15, r14
    r15 = t300;

    // 0x180f6ae2c: shr r13, 0x28
    r13 = t301;

    // 0x180f6ae33: adc r13d, 0
    r13 = t302;

    // 0x180f6ae37: shl r13, 0x28
    r13 = t303;

    // 0x180f6ae3b: or r13, rsi
    r13 = t304;

    // 0x180f6ae3e: sub r13, r12
    r13 = t305;

    // 0x180f6ae41: mov rsi, r13
    rsi = v13809;

    // 0x180f6ae44: sub rsi, r11
    rsi = v13817;

    // 0x180f6ae47: imul rsi, r15
    rsi = t306;

    // 0x180f6ae4b: lea rdx, [r11 + r12]
    rdx = v13748;

    // 0x180f6ae4f: add rdx, rsi
    rdx = t307;

    // 0x180f6ae52: add rsi, r11
    rsi = v13827;

    // 0x180f6ae6f: xor rdi, qword ptr [rbp - 0x80]
    rdi = t308;

    // 0x180f6ae73: sub rcx, rsi
    rcx = t309;

    // 0x180f6ae76: add rsi, r12
    rsi = t310;

    // 0x180f6ae83: imul r10, rdi
    r10 = t311;

    // 0x180f6ae87: sub rdi, rsi
    rdi = t312;

    // 0x180f6ae8a: sub r10, rsi
    r10 = t313;

    // 0x180f6ae8d: mov rax, qword ptr [rbp - 0x30]
    rax = v12324;

    // 0x180f6ae91: or rax, r9
    rax = v13913;

    // 0x180f6ae94: imul rcx, rax
    rcx = v13875;

    // 0x180f6ae98: mov rsi, rax
    rsi = v13915;

    // 0x180f6ae9b: add rdx, rcx
    rdx = t314;

    // 0x180f6ae9e: sub rdi, rcx
    rdi = t315;

    // 0x180f6aea1: sub r10, rcx
    r10 = t316;

    // 0x180f6aea4: mov r8, qword ptr [rbp - 0x38]
    r8 = v12337;

    // 0x180f6aea8: imul rdi, r8
    rdi = v13936;

    // 0x180f6aeac: add rdx, rdi
    rdx = t317;

    // 0x180f6aeaf: sub r10, rdi
    r10 = t318;

    // 0x180f6aeb2: mov r11, qword ptr [rbp - 0x10]
    r11 = v12422;

    // 0x180f6aeba: add r10, rdx
    r10 = v13958;

    // 0x180f6aedb: mov r9, qword ptr [rbp - 0xb8]
    r9 = v12563;

    // 0x180f6aee2: and rdx, r9
    rdx = t319;

    // 0x180f6aee5: mov r14, qword ptr [rbp - 0x20]
    r14 = v12550;

    // 0x180f6aee9: sub r14, rdx
    r14 = t320;

    // 0x180f6aeec: mov rax, rsi
    rax = v13926;

    // 0x180f6aeef: mov rcx, rsi
    rcx = v13926;

    // 0x180f6aef2: or rax, r15
    rax = t321;

    // 0x180f6aef5: mov r10, qword ptr [rbp - 0x48]
    r10 = v13212;

    // 0x180f6aef9: or rax, r10
    rax = v14041;

    // 0x180f6aefc: imul rax, r14
    rax = t322;

    // 0x180f6af14: sub rsi, rdx
    rsi = t323;

    // 0x180f6af17: sub rsi, rax
    rsi = t324;

    // 0x180f6af24: add rdi, rsi
    rdi = t325;

    // 0x180f6af27: add rdx, rax
    rdx = t326;

    // 0x180f6af2a: sub r14, rax
    r14 = t327;

    // 0x180f6af2d: mov rsi, r8
    rsi = v13952;

    // 0x180f6af30: imul rdi, r8
    rdi = v14096;

    // 0x180f6af34: add rdx, rdi
    rdx = t328;

    // 0x180f6af37: mov rax, r14
    rax = v14112;

    // 0x180f6af3a: sub rax, rdi
    rax = t329;

    // 0x180f6af41: add rax, rdx
    rax = v14126;

    // 0x180f6af48: mov rdx, r9
    rdx = v14018;

    // 0x180f6af4b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v12844;

    // 0x180f6af52: sub r8, r9
    r8 = t330;

    // 0x180f6af55: imul r8, r15
    r8 = t331;

    // 0x180f6af59: mov rax, qword ptr [rbp - 0x40]
    rax = v11641;

    // 0x180f6af5d: sub rax, r9
    rax = t332;

    // 0x180f6af60: sub rax, r8
    rax = t333;

    // 0x180f6af63: imul rax, rcx
    rax = v14193;

    // 0x180f6af6b: add rax, r8
    rax = t334;

    // 0x180f6af6e: add rdx, rax
    rdx = t335;

    // 0x180f6af71: or r11, rsi
    r11 = v14120;

    // 0x180f6af74: neg rax
    rax = t336;

    // 0x180f6af77: imul rax, r11
    rax = v14239;

    // 0x180f6af7b: add rax, rdx
    rax = t337;

    // 0x180f6af82: mov rax, r10
    rax = v14048;

    // 0x180f6af85: mov r8, qword ptr [rbp - 0x88]
    r8 = v10955;

    // 0x180f6afac: mov rax, r8
    rax = v14272;

    // 0x180f6afaf: mov r8, qword ptr [rbp - 0x120]
    r8 = v12576;

    // 0x180f6afb6: sub r8, rax
    r8 = v14292;

    // 0x180f6afb9: add r14, r8
    r14 = v14294;

    // 0x180f6afbc: imul r14, qword ptr [rbp - 0x18]
    r14 = t338;

    // 0x180f6afc1: add rsi, rax
    rsi = v14290;

    // 0x180f6afc4: add r14, rsi
    r14 = v14310;

    // 0x180f6afd9: add rsi, r12
    rsi = v13748;

    // 0x180f6afea: add r13, r9
    r13 = v13809;

    // 0x180f6afed: imul r13, r15
    r13 = t339;

    // 0x180f6aff1: add rsi, r13
    rsi = t340;

    // 0x180f6aff4: sub r9, r13
    r9 = t341;

    // 0x180f6affa: imul r9, r11
    r9 = v14374;

    // 0x180f6affe: add r9, rsi
    r9 = t342;

    // 0x180f6b00b: mov r10, qword ptr [rbp - 0xe8]
    r10 = v13197;

    // 0x180f6b03e: mov rdi, rcx
    rdi = v14481;

    // 0x180f6b052: mov rax, r10
    rax = v14410;

    // 0x180f6b055: xor rax, r11
    rax = v14499;

    // 0x180f6b05c: mov rcx, rax
    rcx = v14510;

    // 0x180f6b063: mov rdx, rax
    rdx = v14510;

    // 0x180f6b086: mov rax, r10
    rax = v14410;

    // 0x180f6b089: xor rax, rdi
    rax = v14566;

    // 0x180f6b090: mov rcx, rax
    rcx = v14577;

    // 0x180f6b097: mov r11, rax
    r11 = v14577;

    // 0x180f6b0b5: mov rax, r10
    rax = v14410;

    // 0x180f6b0b8: xor rax, r8
    rax = v14624;

    // 0x180f6b0bf: mov rcx, rax
    rcx = v14635;

    // 0x180f6b0c6: mov rdi, rax
    rdi = v14635;

    // 0x180f6b0cd: shr rdi, cl
    rdi = v14650;

    // 0x180f6b101: mov rdi, r10
    rdi = v14410;

    // 0x180f6b104: xor rdi, rax
    rdi = v14707;

    // 0x180f6b10b: mov rcx, rdi
    rcx = v14718;

    // 0x180f6b112: mov r8, rdi
    r8 = v14718;

    // 0x180f6b164: mov rdx, qword ptr [rbp - 0x128]
    rdx = v12602;

    // 0x180f6b16e: mov r11, qword ptr [rbp - 0x38]
    r11 = v12337;

    // 0x180f6b172: imul rcx, r11
    rcx = v14835;

    // 0x180f6b17f: mov r8, qword ptr [rbp - 0x10]
    r8 = v12422;

    // 0x180f6b187: add rax, rdx
    rax = v14857;

    // 0x180f6b194: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t343;

    // 0x180f6b1a6: add rcx, rdx
    rcx = t344;

    // 0x180f6b1bf: mov rsi, r10
    rsi = v14410;

    // 0x180f6b1c2: mov rdi, qword ptr [rbp - 0x138]
    rdi = v12615;

    // 0x180f6b1c9: sub rsi, rdi
    rsi = t345;

    // 0x180f6b1cc: imul rsi, r11
    rsi = v14917;

    // 0x180f6b1d0: sub rdx, rdi
    rdx = t345;

    // 0x180f6b1d3: add rdi, rsi
    rdi = t346;

    // 0x180f6b1d6: sub rdx, rsi
    rdx = t347;

    // 0x180f6b1dd: add rdx, rdi
    rdx = v14937;

    // 0x180f6b1e0: mov r8, qword ptr [rbp - 0x140]
    r8 = v12641;

    // 0x180f6b1f8: mov r13, qword ptr [rbp - 0x148]
    r13 = v12628;

    // 0x180f6b21d: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10891;

    // 0x180f6b231: mov r15, qword ptr [rbp - 0x158]
    r15 = v12189;

    // 0x180f6b23b: mov r11, qword ptr [rbp - 0x160]
    r11 = v11567;

    // 0x180f6b242: or r11, qword ptr [rbp - 0x168]
    r11 = t348;

    // 0x180f6b24c: mov r8, qword ptr [rbp - 0x90]
    r8 = v10711;

    // 0x180f6b262: or r11, qword ptr [rbp - 0x170]
    r11 = t349;

    // 0x180f6b269: mov r11, qword ptr [rbp - 0xd8]
    r11 = v10646;

    // 0x180f6b270: mov r12, qword ptr [rbp - 0x28]
    r12 = v13583;

    // 0x180f6b277: mov r12, qword ptr [rbp - 0x50]
    r12 = v13709;

    // 0x180f6b27f: mov r10, qword ptr [rbp - 0x80]
    r10 = v13980;

    // 0x180f6b287: mov r10, qword ptr [rbp - 0x20]
    r10 = v14148;

    // 0x180f6b292: mov r10, qword ptr [rbp - 0x150]
    r10 = v12483;

    // 0x180f6b2a0: mov r10, qword ptr [rbp - 0x40]
    r10 = v14251;

    // 0x180f6b2ce: mov r10, r11
    r10 = v15083;

    // 0x180f6b2d1: setne cl
    rcx = t350;

    // 0x180f6b2d4: mov rax, r15
    rax = v15036;

    // 0x180f6b2d7: or rax, rdi
    rax = v15056;

    // 0x180f6b2da: or cl, r8b
    rcx = t350;

    // 0x180f6b2dd: and cl, bl
    rcx = t351;

    // 0x180f6b2df: movzx ecx, cl
    rcx = t352;

    // 0x180f6b2e2: or rax, rcx
    rax = t353;

    // 0x180f6b2e5: or rax, qword ptr [rbp - 0xc0]
    rax = v15249;

    // 0x180f6b2f0: mul rsi
    rax = t354;
    rdx = t355;

    // 0x180f6b2f3: add rdx, r13
    rdx = v15268;

    // 0x180f6b2f6: add rax, qword ptr [rbp - 0x70]
    rax = t356;

    // 0x180f6b2fa: adc rdx, qword ptr [rbp - 0x78]
    rdx = t357;

    // 0x180f6b30c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v13088;

    // 0x180f6b310: mov rcx, qword ptr [rbp - 0x60]
    rcx = v13230;

    // 0x180f6b314: sub rcx, rdx
    rcx = t358;

    // 0x180f6b321: add rax, rcx
    rax = t359;

    // 0x180f6b324: mov rdi, qword ptr [rbp - 0x98]
    rdi = v11617;

    // 0x180f6b32b: imul rax, rdi
    rax = t360;

    // 0x180f6b32f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13459;

    // 0x180f6b336: sub rcx, rax
    rcx = t361;

    // 0x180f6b339: mov rsi, rcx
    rsi = v15356;

    // 0x180f6b346: add rcx, rsi
    rcx = t362;

    // 0x180f6b350: add rdx, rax
    rdx = t363;

    // 0x180f6b35d: add rax, rdx
    rax = t364;

    // 0x180f6b360: mov r11, qword ptr [rbp - 0x10]
    r11 = v12422;

    // 0x180f6b368: add rax, rcx
    rax = v15394;

    // 0x180f6b37c: mov rax, qword ptr [rbp - 0x48]
    rax = v13212;

    // 0x180f6b38e: add rcx, rdx
    rcx = v15435;

    // 0x180f6b391: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v15437;

    // 0x180f6b3ad: imul rsi, rdi
    rsi = t365;

    // 0x180f6b3b1: sub rdx, rsi
    rdx = t366;

    // 0x180f6b3be: add rdi, rdx
    rdi = t367;

    // 0x180f6b3c1: imul rdi, qword ptr [rbp - 0x30]
    rdi = v15485;

    // 0x180f6b3c6: sub rdx, rdi
    rdx = t368;

    // 0x180f6b3d3: add r8, rdx
    r8 = t369;

    // 0x180f6b3d6: imul r8, qword ptr [rbp - 0x38]
    r8 = v15507;

    // 0x180f6b3db: sub rdx, r8
    rdx = t370;

    // 0x180f6b3e8: add r9, rdx
    r9 = t371;

    // 0x180f6b3ef: add rax, qword ptr [rbp - 0xe0]
    rax = v12524;

    // 0x180f6b3f9: add rax, rsi
    rax = t372;

    // 0x180f6b3fc: add rax, rdi
    rax = t373;

    // 0x180f6b3ff: add rax, r8
    rax = t374;

    // 0x180f6b402: add rax, r9
    rax = v15573;

    // 0x180f6b40f: add rcx, rax
    rcx = t375;

    // 0x180f6b412: add rcx, qword ptr [rbp - 0x28]
    rcx = t376;

    // 0x180f6b416: mov r12, r10
    r12 = v15218;

    // 0x180f6b420: pop rbp
    rbp = v10656;

    // 0x1803c464e: mov rsp, r12
    rsp = v15607;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15098;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15111;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15124;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v15137;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15150;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14322;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14393;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14879;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14903;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v14957;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t377;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801987f6: mov rdi, rcx
    rdi = v15649;

    // 0x180198803: mov r8, rcx
    r8 = v15649;

    // 0x180198806: imul r8, rax
    r8 = t378;

    // 0x18019880a: mov r14, r8
    r14 = v15788;

    // 0x18019880d: shr r14, 0x20
    r14 = t379;

    // 0x180198811: mov rcx, r8
    rcx = v15788;

    // 0x180198814: shr rcx, 0x3c
    rcx = t380;

    // 0x180198818: shr r14, cl
    r14 = t381;

    // 0x18019881b: mov rsi, rdx
    rsi = v15651;

    // 0x18019881e: xor r14, r8
    r14 = t382;

    // 0x180198821: imul r14, rax
    r14 = t383;

    // 0x180198825: xor r14, rdi
    r14 = t384;

    // 0x180198832: imul rax, r14
    rax = t385;

    // 0x18019883d: neg rax
    rax = t386;

    // 0x180198840: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019884e: imul rax, r14
    rax = t387;

    // 0x180198859: neg rax
    rax = t388;

    // 0x18019885c: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019886a: imul rax, r14
    rax = t389;

    // 0x180198875: neg rax
    rax = t390;

    // 0x180198878: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180198886: imul rax, r14
    rax = t391;

    // 0x180198894: xor r8, rdi
    r8 = t392;

    // 0x180198897: xor r8, rax
    r8 = t393;

    // 0x1801988a4: imul rax, r14
    rax = t394;

    // 0x1801988af: sub r9, rax
    r9 = t395;

    // 0x1801988b2: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t403;
    *(uint8_t*)0x7fff001fee7e = t404;
    *(uint8_t*)0x7fff001fee7d = t405;
    *(uint8_t*)0x7fff001fee7c = t406;
    *(uint8_t*)0x7fff001fee7b = t407;
    *(uint8_t*)0x7fff001fee7a = t408;
    *(uint8_t*)0x7fff001fee79 = t409;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t417;
    *(uint8_t*)0x7fff001feebe = t418;
    *(uint8_t*)0x7fff001feebd = t419;
    *(uint8_t*)0x7fff001feebc = t420;
    *(uint8_t*)0x7fff001feebb = t421;
    *(uint8_t*)0x7fff001feeba = t422;
    *(uint8_t*)0x7fff001feeb9 = t423;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t424;
    *(uint8_t*)0x7fff001feec6 = t425;
    *(uint8_t*)0x7fff001feec5 = t426;
    *(uint8_t*)0x7fff001feec4 = t427;
    *(uint8_t*)0x7fff001feec3 = t428;
    *(uint8_t*)0x7fff001feec2 = t429;
    *(uint8_t*)0x7fff001feec1 = t430;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t431;
    *(uint8_t*)0x7fff001feee6 = t432;
    *(uint8_t*)0x7fff001feee5 = t433;
    *(uint8_t*)0x7fff001feee4 = t434;
    *(uint8_t*)0x7fff001feee3 = t435;
    *(uint8_t*)0x7fff001feee2 = t436;
    *(uint8_t*)0x7fff001feee1 = t437;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t438;
    *(uint8_t*)0x7fff001feefe = t439;
    *(uint8_t*)0x7fff001feefd = t440;
    *(uint8_t*)0x7fff001feefc = t441;
    *(uint8_t*)0x7fff001feefb = t442;
    *(uint8_t*)0x7fff001feefa = t443;
    *(uint8_t*)0x7fff001feef9 = t444;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t445;
    *(uint8_t*)0x7fff001fef0e = t446;
    *(uint8_t*)0x7fff001fef0d = t447;
    *(uint8_t*)0x7fff001fef0c = t448;
    *(uint8_t*)0x7fff001fef0b = t449;
    *(uint8_t*)0x7fff001fef0a = t450;
    *(uint8_t*)0x7fff001fef09 = t451;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t452;
    *(uint8_t*)0x7fff001fef36 = t453;
    *(uint8_t*)0x7fff001fef35 = t454;
    *(uint8_t*)0x7fff001fef34 = t455;
    *(uint8_t*)0x7fff001fef33 = t456;
    *(uint8_t*)0x7fff001fef32 = t457;
    *(uint8_t*)0x7fff001fef31 = t458;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t459;
    *(uint8_t*)0x7fff001fef66 = t460;
    *(uint8_t*)0x7fff001fef65 = t461;
    *(uint8_t*)0x7fff001fef64 = t462;
    *(uint8_t*)0x7fff001fef63 = t463;
    *(uint8_t*)0x7fff001fef62 = t464;
    *(uint8_t*)0x7fff001fef61 = t465;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t466;
    *(uint8_t*)0x7fff001fef7e = t467;
    *(uint8_t*)0x7fff001fef7d = t468;
    *(uint8_t*)0x7fff001fef7c = t469;
    *(uint8_t*)0x7fff001fef7b = t470;
    *(uint8_t*)0x7fff001fef7a = t471;
    *(uint8_t*)0x7fff001fef79 = t472;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t473;
    *(uint8_t*)0x7fff001fefbe = t474;
    *(uint8_t*)0x7fff001fefbd = t475;
    *(uint8_t*)0x7fff001fefbc = t476;
    *(uint8_t*)0x7fff001fefbb = t477;
    *(uint8_t*)0x7fff001fefba = t478;
    *(uint8_t*)0x7fff001fefb9 = t479;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180403103: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a363b8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a363c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18149b14b: push rbp
    *(uint8_t*)0x7fff001fee37 = t473;
    *(uint8_t*)0x7fff001fee36 = t474;
    *(uint8_t*)0x7fff001fee35 = t475;
    *(uint8_t*)0x7fff001fee34 = t476;
    *(uint8_t*)0x7fff001fee33 = t477;
    *(uint8_t*)0x7fff001fee32 = t478;
    *(uint8_t*)0x7fff001fee31 = t479;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18149b15a: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x18149b166: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t480;
    *(uint8_t*)0x7fff001fedbe = t481;
    *(uint8_t*)0x7fff001fedbd = t482;
    *(uint8_t*)0x7fff001fedbc = t483;
    *(uint8_t*)0x7fff001fedbb = t484;
    *(uint8_t*)0x7fff001fedba = t485;
    *(uint8_t*)0x7fff001fedb9 = t486;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x18149b16f: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v2818;

    // 0x18149b178: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t487;
    *(uint8_t*)0x7fff001fed16 = t488;
    *(uint8_t*)0x7fff001fed15 = t489;
    *(uint8_t*)0x7fff001fed14 = t490;
    *(uint8_t*)0x7fff001fed13 = t491;
    *(uint8_t*)0x7fff001fed12 = t492;
    *(uint8_t*)0x7fff001fed11 = t493;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x18149b187: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t494;
    *(uint8_t*)0x7fff001fed0e = t495;
    *(uint8_t*)0x7fff001fed0d = t496;
    *(uint8_t*)0x7fff001fed0c = t497;
    *(uint8_t*)0x7fff001fed0b = t498;
    *(uint8_t*)0x7fff001fed0a = t499;
    *(uint8_t*)0x7fff001fed09 = t500;
    *(uint64_t*)0x7fff001fed08 = v2844;

    // 0x18149b1af: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe14851ac57399456;

    // 0x18149b1b2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2857;

    // 0x18149b1bd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2896;

    // 0x18149b1d1: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v2919;

    // 0x18149b203: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t501;
    *(uint8_t*)0x7fff001fed06 = t502;
    *(uint8_t*)0x7fff001fed05 = t503;
    *(uint8_t*)0x7fff001fed04 = t504;
    *(uint8_t*)0x7fff001fed03 = t505;
    *(uint8_t*)0x7fff001fed02 = t506;
    *(uint8_t*)0x7fff001fed01 = t507;
    *(uint64_t*)0x7fff001fed00 = v2966;

    // 0x18149b212: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t508;
    *(uint8_t*)0x7fff001fecf6 = t509;
    *(uint8_t*)0x7fff001fecf5 = t510;
    *(uint8_t*)0x7fff001fecf4 = t511;
    *(uint8_t*)0x7fff001fecf3 = t512;
    *(uint8_t*)0x7fff001fecf2 = t513;
    *(uint8_t*)0x7fff001fecf1 = t514;
    *(uint64_t*)0x7fff001fecf0 = v2979;

    // 0x18149b221: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t515;
    *(uint8_t*)0x7fff001fed1e = t516;
    *(uint8_t*)0x7fff001fed1d = t517;
    *(uint8_t*)0x7fff001fed1c = t518;
    *(uint8_t*)0x7fff001fed1b = t519;
    *(uint8_t*)0x7fff001fed1a = t520;
    *(uint8_t*)0x7fff001fed19 = t521;
    *(uint64_t*)0x7fff001fed18 = v2992;

    // 0x18149b230: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3005;

    // 0x18149b250: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t522;
    *(uint8_t*)0x7fff001fed26 = t523;
    *(uint8_t*)0x7fff001fed25 = t524;
    *(uint8_t*)0x7fff001fed24 = t525;
    *(uint8_t*)0x7fff001fed23 = t526;
    *(uint8_t*)0x7fff001fed22 = t527;
    *(uint8_t*)0x7fff001fed21 = t528;
    *(uint64_t*)0x7fff001fed20 = v3024;

    // 0x18149b271: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2952;

    // 0x18149b2a9: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18149b2b0: cmp r9, rax
    *(bytes<0>*)<sym> = v3122;

    // 0x18149b336: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3183;

    // 0x18149b3c7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3517;

    // 0x18149b406: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3601;

    // 0x18149b429: mov r11d, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x18149b42c: shr r11d, 0x11
    *(bytes<0>*)<sym> = t530;

    // 0x18149b435: mov eax, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x18149b438: and eax, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x18149b43a: lea ecx, [r9 + 0x18001]
    *(bytes<0>*)<sym> = t532;

    // 0x18149b441: and ecx, ebx
    *(bytes<0>*)<sym> = t533;

    // 0x18149b443: cmp ecx, eax
    *(bytes<0>*)<sym> = t534;

    // 0x18149b44a: dec r11d
    *(bytes<0>*)<sym> = t535;

    // 0x18149b44d: shr r11d, 0xe
    *(bytes<0>*)<sym> = t536;

    // 0x18149b451: and r11d, 1
    *(bytes<0>*)<sym> = t537;

    // 0x18149b455: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t538;
    *(uint8_t*)0x7fff001fed7e = t539;
    *(uint8_t*)0x7fff001fed7d = t540;
    *(uint8_t*)0x7fff001fed7c = t541;
    *(uint8_t*)0x7fff001fed7b = t542;
    *(uint8_t*)0x7fff001fed7a = t543;
    *(uint8_t*)0x7fff001fed79 = t544;
    *(uint64_t*)0x7fff001fed78 = v3640;

    // 0x18149b45c: mov eax, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x18149b45f: shr eax, 0x1f
    *(bytes<0>*)<sym> = t545;

    // 0x18149b467: mov r9d, r9d
    *(bytes<0>*)<sym> = t529;

    // 0x18149b4d4: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x18149b567: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4044;

    // 0x18149b582: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4088;

    // 0x18149b598: movzx eax, bl
    *(bytes<0>*)<sym> = t546;
    *(bytes<0>*)<sym> = t547;

    // 0x18149b59b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t548;
    *(uint8_t*)0x7fff001fee06 = t549;
    *(uint8_t*)0x7fff001fee05 = t550;
    *(uint8_t*)0x7fff001fee04 = t551;
    *(uint8_t*)0x7fff001fee03 = t552;
    *(uint8_t*)0x7fff001fee02 = t553;
    *(uint8_t*)0x7fff001fee01 = t554;
    *(uint64_t*)0x7fff001fee00 = v4134;

    // 0x18149b5ab: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4159;

    // 0x18149b5bc: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe8;

    // 0x18149b5c1: cmp al, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x18149b5f6: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18149b5fc: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18149b6a6: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18149b6b3: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18149b6c1: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18149b726: cmp esi, eax
    *(bytes<0>*)<sym> = 0xffff1360;

    // 0x18149b72d: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xfffee9f8;

    // 0x18149b787: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x1664f;

    // 0x18149b792: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x1a;

    // 0x18149b81b: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfe6fc000;

    // 0x18149b826: cmp esi, edi
    *(bytes<0>*)<sym> = 0x4e58000;

    // 0x18149b834: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v5285;

    // 0x18149b838: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfffebd6a;

    // 0x18149b8a7: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5408;

    // 0x18149b8ca: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5453;

    // 0x18149b8d3: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5471;

    // 0x18149b8ff: cmp rcx, rax
    *(bytes<0>*)<sym> = v5509;

    // 0x18149b90c: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5546;

    // 0x18149b944: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5584;

    // 0x18149b96e: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v5666;

    // 0x18149b9c1: cmp rax, rcx
    *(bytes<0>*)<sym> = v5658;

    // 0x18149ba03: cmp rax, rcx
    *(bytes<0>*)<sym> = v5884;

    // 0x18149ba2c: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18149ba4f: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v5999;

    // 0x18149ba5b: cmp r14, r8
    *(bytes<0>*)<sym> = v5999;

    // 0x18149ba69: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v6049;

    // 0x18149ba77: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v6069;

    // 0x18149ba89: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v6097;

    // 0x18149ba96: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v6117;

    // 0x18149ba9d: cmp rax, rsi
    *(bytes<0>*)<sym> = v6097;

    // 0x18149baa4: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v6143;

    // 0x18149bbf5: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6540;

    // 0x18149bbfd: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v6553;

    // 0x18149bc61: lea eax, [r9 + rcx]
    *(bytes<0>*)<sym> = t555;

    // 0x18149bc65: and eax, r10d
    *(bytes<0>*)<sym> = t556;

    // 0x18149bc6b: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v6634;

    // 0x18149bc7e: mov r8d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x18149bc84: shr r8d, 0x1c
    *(bytes<0>*)<sym> = t557;

    // 0x18149bc8a: cmp edx, eax
    *(bytes<0>*)<sym> = t558;

    // 0x18149bc8f: add r8d, ecx
    *(bytes<0>*)<sym> = t559;

    // 0x18149bc95: and r12d, esi
    *(bytes<0>*)<sym> = t560;

    // 0x18149bca3: cmp ebx, r12d
    *(bytes<0>*)<sym> = t561;

    // 0x18149bca9: test r8d, r8d
    *(bytes<0>*)<sym> = v6721;

    // 0x18149bcc5: movzx eax, cl
    *(bytes<0>*)<sym> = t562;
    *(bytes<0>*)<sym> = t563;

    // 0x18149bcea: lea ecx, [r10*8]
    *(bytes<0>*)<sym> = t564;

    // 0x18149bcf2: shr edi, cl
    *(bytes<0>*)<sym> = t565;

    // 0x18149bcf9: lea eax, [rdi + r15]
    *(bytes<0>*)<sym> = t566;

    // 0x18149bcff: lea esi, [rcx + rcx]
    *(bytes<0>*)<sym> = t567;

    // 0x18149bd20: cmp dl, bl
    *(bytes<0>*)<sym> = t568;

    // 0x18149bd27: cmp dl, al
    *(bytes<0>*)<sym> = t569;

    // 0x18149bd37: mov eax, dword ptr [r13 + r12]
    *(bytes<0>*)<sym> = t570;

    // 0x18149bd3e: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v6626;

    // 0x18149bd45: and ecx, r15d
    *(bytes<0>*)<sym> = t571;

    // 0x18149bd48: add ecx, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x18149bd4a: lea edx, [rax + r15]
    *(bytes<0>*)<sym> = t573;

    // 0x18149bd50: sub edx, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x18149bd59: and ecx, edi
    *(bytes<0>*)<sym> = t575;

    // 0x18149bd5b: and esi, edi
    *(bytes<0>*)<sym> = t576;

    // 0x18149bd5d: shr eax, 0x11
    *(bytes<0>*)<sym> = t577;

    // 0x18149bd60: cmp esi, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x18149bd66: and edx, edi
    *(bytes<0>*)<sym> = t579;

    // 0x18149bd68: cmp esi, edx
    *(bytes<0>*)<sym> = t580;

    // 0x18149bd6e: shl eax, 0x11
    *(bytes<0>*)<sym> = t581;

    // 0x18149bd71: or eax, edx
    *(bytes<0>*)<sym> = t582;

    // 0x18149bd73: mov dword ptr [r13 + r12], eax
    *(uint8_t*)0x7fff001fedf3 = t583;
    *(uint8_t*)0x7fff001fedf2 = t584;
    *(uint8_t*)0x7fff001fedf1 = t585;
    *(uint32_t*)0x7fff001fedf0 = v7128;

    // 0x18149bdb6: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7202;

    // 0x18149bdcc: and ecx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x18149bdce: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = t587;
    *(uint8_t*)0x7fff001fed8a = t588;
    *(uint8_t*)0x7fff001fed89 = t589;
    *(uint32_t*)0x7fff001fed88 = v7225;

    // 0x18149bdd7: shr ecx, 0x11
    *(bytes<0>*)<sym> = t590;

    // 0x18149bdda: mov dword ptr [rbp - 0xa4], ecx
    *(uint8_t*)0x7fff001fed8f = t591;
    *(uint8_t*)0x7fff001fed8e = t592;
    *(uint8_t*)0x7fff001fed8d = t593;
    *(uint8_t*)0x7fff001fed8c = t594;
    *(uint32_t*)0x7fff001fed8c = v7242;

    // 0x18149bde0: lea edx, [r13 + 1]
    *(bytes<0>*)<sym> = t595;

    // 0x18149bde4: and edx, eax
    *(bytes<0>*)<sym> = t596;

    // 0x18149bde6: cmp edx, 1
    *(bytes<0>*)<sym> = t597;

    // 0x18149bdef: shl eax, 0x11
    *(bytes<0>*)<sym> = t598;

    // 0x18149be1e: or r9d, edx
    *(bytes<0>*)<sym> = t599;

    // 0x18149be21: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t600;
    *(uint8_t*)0x7fff001fed56 = t601;
    *(uint8_t*)0x7fff001fed55 = t602;
    *(uint8_t*)0x7fff001fed54 = t603;
    *(uint8_t*)0x7fff001fed53 = t604;
    *(uint8_t*)0x7fff001fed52 = t605;
    *(uint8_t*)0x7fff001fed51 = t606;
    *(uint64_t*)0x7fff001fed50 = v7339;

    // 0x18149bf0c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x37d41f70671dd612;

    // 0x18149bf40: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v7653;

    // 0x18149c031: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v7933;

    // 0x18149c07e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t607;

    // 0x18149c0b0: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v8085;

    // 0x18149c1c6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x57358aa65e95357a;

    // 0x18149c1d9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8430;

    // 0x18149c263: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8631;

    // 0x18149c26e: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8648;

    // 0x18149c291: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18149c298: cmp rdx, rax
    *(bytes<0>*)<sym> = v8704;

    // 0x18149c2cd: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18149c2d4: cmp rdx, rsi
    *(bytes<0>*)<sym> = v8803;

    // 0x18149c354: lea r10d, [r8 + r13]
    *(bytes<0>*)<sym> = t608;

    // 0x18149c358: add r10d, 0xa06e259e
    *(bytes<0>*)<sym> = t609;

    // 0x18149c364: and r10d, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x18149c37a: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v9027;

    // 0x18149c3c7: cmp r10d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t611;

    // 0x18149c3e1: mov dword ptr [r14 + r13], eax
    *(uint8_t*)0x7fff001fedf3 = t604;
    *(uint8_t*)0x7fff001fedf2 = t605;
    *(uint8_t*)0x7fff001fedf1 = t606;
    *(uint32_t*)0x7fff001fedf0 = v7338;

    // 0x18149c3e5: shl r8d, 0x11
    *(bytes<0>*)<sym> = t612;

    // 0x18149c3e9: or r8d, r10d
    *(bytes<0>*)<sym> = t613;

    // 0x18149c428: mov qword ptr [rbx], rsi
    *(uint64_t*)0x7fff001fee40 = v9281;

    // 0x18149c42b: mov qword ptr [rbx + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t614;
    *(uint8_t*)0x7fff001fee7e = t615;
    *(uint8_t*)0x7fff001fee7d = t616;
    *(uint8_t*)0x7fff001fee7c = t617;
    *(uint8_t*)0x7fff001fee7b = t618;
    *(uint8_t*)0x7fff001fee7a = t619;
    *(uint8_t*)0x7fff001fee79 = t620;
    *(uint64_t*)0x7fff001fee78 = v9271;

    // 0x18149c4c9: mov qword ptr [rbx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t621;
    *(uint8_t*)0x7fff001feebe = t622;
    *(uint8_t*)0x7fff001feebd = t623;
    *(uint8_t*)0x7fff001feebc = t624;
    *(uint8_t*)0x7fff001feebb = t625;
    *(uint8_t*)0x7fff001feeba = t626;
    *(uint8_t*)0x7fff001feeb9 = t627;
    *(uint64_t*)0x7fff001feeb8 = v9477;

    // 0x18149c4ec: cmp rsi, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v9520;

    // 0x18149c58c: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v9552;

    // 0x18149c5ae: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t628;
    *(uint8_t*)0x7fff001feec6 = t629;
    *(uint8_t*)0x7fff001feec5 = t630;
    *(uint8_t*)0x7fff001feec4 = t631;
    *(uint8_t*)0x7fff001feec3 = t632;
    *(uint8_t*)0x7fff001feec2 = t633;
    *(uint8_t*)0x7fff001feec1 = t634;
    *(uint64_t*)0x7fff001feec0 = v9783;

    // 0x18149c60c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9891;

    // 0x18149c654: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9969;

    // 0x18149c665: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10002;

    // 0x18149c67c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10035;

    // 0x18149c68c: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v10065;

    // 0x18149c6f3: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v9859;

    // 0x18149c730: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10266;

    // 0x18149c73f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v10290;

    // 0x18149c769: mov qword ptr [rdi + 0x88], r14
    *(uint64_t*)0x7fff001feec8 = v10324;

    // 0x18149c78a: mov qword ptr [rdi + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t635;
    *(uint8_t*)0x7fff001fef0e = t636;
    *(uint8_t*)0x7fff001fef0d = t637;
    *(uint8_t*)0x7fff001fef0c = t638;
    *(uint8_t*)0x7fff001fef0b = t639;
    *(uint8_t*)0x7fff001fef0a = t640;
    *(uint8_t*)0x7fff001fef09 = t641;
    *(uint64_t*)0x7fff001fef08 = v10397;

    // 0x18149c7ad: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t642;
    *(uint8_t*)0x7fff001fef36 = t643;
    *(uint8_t*)0x7fff001fef35 = t644;
    *(uint8_t*)0x7fff001fef34 = t645;
    *(uint8_t*)0x7fff001fef33 = t646;
    *(uint8_t*)0x7fff001fef32 = t647;
    *(uint8_t*)0x7fff001fef31 = t648;
    *(uint64_t*)0x7fff001fef30 = v10428;

    // 0x18149c7de: mov qword ptr [rdi + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v10511;

    // 0x18149c80b: mov qword ptr [rdi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10548;

    // 0x18149c81f: mov qword ptr [rdi + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10569;

    // 0x180f6a3eb: push rbp
    *(uint8_t*)0x7fff001fee37 = t649;
    *(uint8_t*)0x7fff001fee36 = t650;
    *(uint8_t*)0x7fff001fee35 = t651;
    *(uint8_t*)0x7fff001fee34 = t652;
    *(uint8_t*)0x7fff001fee33 = t653;
    *(uint8_t*)0x7fff001fee32 = t654;
    *(uint8_t*)0x7fff001fee31 = t655;
    *(uint64_t*)0x7fff001fee30 = v10656;

    // 0x180f6a3fe: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v10683;

    // 0x180f6a40a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t656;
    *(uint8_t*)0x7fff001fedb6 = t657;
    *(uint8_t*)0x7fff001fedb5 = t658;
    *(uint8_t*)0x7fff001fedb4 = t659;
    *(uint8_t*)0x7fff001fedb3 = t660;
    *(uint8_t*)0x7fff001fedb2 = t661;
    *(uint8_t*)0x7fff001fedb1 = t662;
    *(uint64_t*)0x7fff001fedb0 = v10696;

    // 0x180f6a435: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6b50050f6ef995bf;

    // 0x180f6a438: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180f6a448: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6b50050f6ef995c0;

    // 0x180f6a458: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10757;

    // 0x180f6a476: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v10806;

    // 0x180f6a497: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t663;
    *(uint8_t*)0x7fff001fedc6 = t664;
    *(uint8_t*)0x7fff001fedc5 = t665;
    *(uint8_t*)0x7fff001fedc4 = t666;
    *(uint8_t*)0x7fff001fedc3 = t667;
    *(uint8_t*)0x7fff001fedc2 = t668;
    *(uint8_t*)0x7fff001fedc1 = t669;
    *(uint64_t*)0x7fff001fedc0 = v10844;

    // 0x180f6a4a5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4cddc798c0c9c38c;

    // 0x180f6a4b7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1598028ba0b5bc94;

    // 0x180f6a4be: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10891;

    // 0x180f6a532: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v11024;

    // 0x180f6a53a: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v11042;

    // 0x180f6a548: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10955;

    // 0x180f6a574: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v10993;

    // 0x180f6a587: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11144;

    // 0x180f6a58f: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v11162;

    // 0x180f6a5d3: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xac067d697d1c8e98;

    // 0x180f6a5da: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v11257;

    // 0x180f6a5e2: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v11270;

    // 0x180f6a67e: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t670;
    *(uint8_t*)0x7fff001fecce = t671;
    *(uint8_t*)0x7fff001feccd = t672;
    *(uint8_t*)0x7fff001feccc = t673;
    *(uint8_t*)0x7fff001feccb = t674;
    *(uint8_t*)0x7fff001fecca = t675;
    *(uint8_t*)0x7fff001fecc9 = t676;
    *(uint64_t*)0x7fff001fecc8 = v11438;

    // 0x180f6a68f: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t677;
    *(uint8_t*)0x7fff001fed1e = t678;
    *(uint8_t*)0x7fff001fed1d = t679;
    *(uint8_t*)0x7fff001fed1c = t680;
    *(uint8_t*)0x7fff001fed1b = t681;
    *(uint8_t*)0x7fff001fed1a = t682;
    *(uint8_t*)0x7fff001fed19 = t683;
    *(uint64_t*)0x7fff001fed18 = v11394;

    // 0x180f6a6c8: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t684;
    *(uint8_t*)0x7fff001fecc6 = t685;
    *(uint8_t*)0x7fff001fecc5 = t686;
    *(uint8_t*)0x7fff001fecc4 = t687;
    *(uint8_t*)0x7fff001fecc3 = t688;
    *(uint8_t*)0x7fff001fecc2 = t689;
    *(uint8_t*)0x7fff001fecc1 = t690;
    *(uint64_t*)0x7fff001fecc0 = v11529;

    // 0x180f6a6e6: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t691;
    *(uint8_t*)0x7fff001fecd6 = t692;
    *(uint8_t*)0x7fff001fecd5 = t693;
    *(uint8_t*)0x7fff001fecd4 = t694;
    *(uint8_t*)0x7fff001fecd3 = t695;
    *(uint8_t*)0x7fff001fecd2 = t696;
    *(uint8_t*)0x7fff001fecd1 = t697;
    *(uint64_t*)0x7fff001fecd0 = v11567;

    // 0x180f6a703: and ecx, edx
    *(bytes<0>*)<sym> = t698;

    // 0x180f6a705: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t699;
    *(uint8_t*)0x7fff001fed9e = t700;
    *(uint8_t*)0x7fff001fed9d = t701;
    *(uint8_t*)0x7fff001fed9c = t702;
    *(uint8_t*)0x7fff001fed9b = t703;
    *(uint8_t*)0x7fff001fed9a = t704;
    *(uint8_t*)0x7fff001fed99 = t705;
    *(uint64_t*)0x7fff001fed98 = v11617;

    // 0x180f6a757: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v10646;

    // 0x180f6a790: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v11641;

    // 0x180f6a7b9: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x5f;
    *(uint8_t*)0x7fff001fed26 = 0x5e;
    *(uint8_t*)0x7fff001fed25 = 0xfd;
    *(uint8_t*)0x7fff001fed24 = 0x7;
    *(uint8_t*)0x7fff001fed23 = 0xdb;
    *(uint8_t*)0x7fff001fed22 = 0xf8;
    *(uint8_t*)0x7fff001fed21 = 0xc1;
    *(uint64_t*)0x7fff001fed20 = v11737;

    // 0x180f6a7d3: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xd8;
    *(uint8_t*)0x7fff001feda6 = 0xca;
    *(uint8_t*)0x7fff001feda5 = 0x5;
    *(uint8_t*)0x7fff001feda4 = 0xa1;
    *(uint8_t*)0x7fff001feda3 = 0x32;
    *(uint8_t*)0x7fff001feda2 = 0xed;
    *(uint8_t*)0x7fff001feda1 = 0x39;
    *(uint64_t*)0x7fff001feda0 = v10711;

    // 0x180f6a7da: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180f6a826: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7588ae8a56d64865;

    // 0x180f6a8a6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdc0011a9bc434881;

    // 0x180f6a8ac: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180f6a8ea: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8f674a52b5f0c060;

    // 0x180f6a8f3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12189;

    // 0x180f6a93a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb6b20f9cad1ae423;

    // 0x180f6a942: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x180f6a94f: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12306;

    // 0x180f6a95a: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12324;

    // 0x180f6a962: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12337;

    // 0x180f6a96d: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12357;

    // 0x180f6a981: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t706;
    *(uint8_t*)0x7fff001fee1e = t707;
    *(uint8_t*)0x7fff001fee1d = t708;
    *(uint8_t*)0x7fff001fee1c = t709;
    *(uint8_t*)0x7fff001fee1b = t710;
    *(uint8_t*)0x7fff001fee1a = t711;
    *(uint8_t*)0x7fff001fee19 = t712;
    *(uint64_t*)0x7fff001fee18 = v12384;

    // 0x180f6a99c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12422;

    // 0x180f6a9a6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t713;
    *(uint8_t*)0x7fff001fed96 = t714;
    *(uint8_t*)0x7fff001fed95 = t715;
    *(uint8_t*)0x7fff001fed94 = t716;
    *(uint8_t*)0x7fff001fed93 = t717;
    *(uint8_t*)0x7fff001fed92 = t718;
    *(uint8_t*)0x7fff001fed91 = t719;
    *(uint64_t*)0x7fff001fed90 = v12447;

    // 0x180f6a9d7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12483;

    // 0x180f6a9e1: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0x1e;
    *(uint8_t*)0x7fff001fed65 = 0x97;
    *(uint8_t*)0x7fff001fed64 = 0x59;
    *(uint8_t*)0x7fff001fed63 = 0x9;
    *(uint8_t*)0x7fff001fed62 = 0x63;
    *(uint8_t*)0x7fff001fed61 = 0x91;
    *(uint64_t*)0x7fff001fed60 = v12498;

    // 0x180f6a9ec: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t720;
    *(uint8_t*)0x7fff001fed46 = t721;
    *(uint8_t*)0x7fff001fed45 = t722;
    *(uint8_t*)0x7fff001fed44 = t723;
    *(uint8_t*)0x7fff001fed43 = t724;
    *(uint8_t*)0x7fff001fed42 = t725;
    *(uint8_t*)0x7fff001fed41 = t726;
    *(uint64_t*)0x7fff001fed40 = v12511;

    // 0x180f6a9f7: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v12524;

    // 0x180f6aa02: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t727;
    *(uint8_t*)0x7fff001fed2e = t728;
    *(uint8_t*)0x7fff001fed2d = t729;
    *(uint8_t*)0x7fff001fed2c = t730;
    *(uint8_t*)0x7fff001fed2b = t731;
    *(uint8_t*)0x7fff001fed2a = t732;
    *(uint8_t*)0x7fff001fed29 = t733;
    *(uint64_t*)0x7fff001fed28 = v12537;

    // 0x180f6aa10: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t734;
    *(uint8_t*)0x7fff001fee16 = t735;
    *(uint8_t*)0x7fff001fee15 = t736;
    *(uint8_t*)0x7fff001fee14 = t737;
    *(uint8_t*)0x7fff001fee13 = t738;
    *(uint8_t*)0x7fff001fee12 = t739;
    *(uint8_t*)0x7fff001fee11 = t740;
    *(uint64_t*)0x7fff001fee10 = v12550;

    // 0x180f6aa1b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t741;
    *(uint8_t*)0x7fff001fed7e = t742;
    *(uint8_t*)0x7fff001fed7d = t743;
    *(uint8_t*)0x7fff001fed7c = t744;
    *(uint8_t*)0x7fff001fed7b = t745;
    *(uint8_t*)0x7fff001fed7a = t746;
    *(uint8_t*)0x7fff001fed79 = t747;
    *(uint64_t*)0x7fff001fed78 = v12563;

    // 0x180f6aa29: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t748;
    *(uint8_t*)0x7fff001fed16 = t749;
    *(uint8_t*)0x7fff001fed15 = t750;
    *(uint8_t*)0x7fff001fed14 = t751;
    *(uint8_t*)0x7fff001fed13 = t752;
    *(uint8_t*)0x7fff001fed12 = t753;
    *(uint8_t*)0x7fff001fed11 = t754;
    *(uint64_t*)0x7fff001fed10 = v12576;

    // 0x180f6aa37: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t755;
    *(uint8_t*)0x7fff001fed36 = t756;
    *(uint8_t*)0x7fff001fed35 = t757;
    *(uint8_t*)0x7fff001fed34 = t758;
    *(uint8_t*)0x7fff001fed33 = t759;
    *(uint8_t*)0x7fff001fed32 = t760;
    *(uint8_t*)0x7fff001fed31 = t761;
    *(uint64_t*)0x7fff001fed30 = v12589;

    // 0x180f6aa45: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v12602;

    // 0x180f6aa53: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t762;
    *(uint8_t*)0x7fff001fecfe = t763;
    *(uint8_t*)0x7fff001fecfd = t764;
    *(uint8_t*)0x7fff001fecfc = t765;
    *(uint8_t*)0x7fff001fecfb = t766;
    *(uint8_t*)0x7fff001fecfa = t767;
    *(uint8_t*)0x7fff001fecf9 = t768;
    *(uint64_t*)0x7fff001fecf8 = v12615;

    // 0x180f6aa61: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12628;

    // 0x180f6aa6f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12641;

    // 0x180f6aa88: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fecb7 = t769;
    *(uint8_t*)0x7fff001fecb6 = t770;
    *(uint8_t*)0x7fff001fecb5 = t771;
    *(uint8_t*)0x7fff001fecb4 = t772;
    *(uint8_t*)0x7fff001fecb3 = t773;
    *(uint8_t*)0x7fff001fecb2 = t774;
    *(uint8_t*)0x7fff001fecb1 = t775;
    *(uint64_t*)0x7fff001fecb0 = v12658;

    // 0x180f6aadb: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x82;
    *(uint8_t*)0x7fff001fed06 = 0xac;
    *(uint8_t*)0x7fff001fed05 = 0x63;
    *(uint8_t*)0x7fff001fed04 = 0x51;
    *(uint8_t*)0x7fff001fed03 = 0xbc;
    *(uint8_t*)0x7fff001fed02 = 0x2d;
    *(uint8_t*)0x7fff001fed01 = 0x4a;
    *(uint64_t*)0x7fff001fed00 = v12739;

    // 0x180f6aaf2: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xa7;
    *(uint8_t*)0x7fff001fedc6 = 0xec;
    *(uint8_t*)0x7fff001fedc5 = 0x81;
    *(uint8_t*)0x7fff001fedc4 = 0x22;
    *(uint8_t*)0x7fff001fedc3 = 0xf8;
    *(uint8_t*)0x7fff001fedc2 = 0x10;
    *(uint8_t*)0x7fff001fedc1 = 0xc1;
    *(uint64_t*)0x7fff001fedc0 = v12759;

    // 0x180f6aaff: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v12782;

    // 0x180f6ab3a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc7;
    *(uint8_t*)0x7fff001fed3e = 0xf3;
    *(uint8_t*)0x7fff001fed3d = 0xfe;
    *(uint8_t*)0x7fff001fed3c = 0xd0;
    *(uint8_t*)0x7fff001fed3b = 0x38;
    *(uint8_t*)0x7fff001fed3a = 0x31;
    *(uint8_t*)0x7fff001fed39 = 0x2f;
    *(uint64_t*)0x7fff001fed38 = v12844;

    // 0x180f6ab46: mov r8d, r13d
    *(bytes<0>*)<sym> = t776;

    // 0x180f6ab49: and r8d, edx
    *(bytes<0>*)<sym> = t777;

    // 0x180f6ab4c: lea r14d, [r13 + 0x108]
    *(bytes<0>*)<sym> = t778;

    // 0x180f6ab53: and r14d, edx
    *(bytes<0>*)<sym> = t779;

    // 0x180f6ab5d: mov r12d, eax
    *(bytes<0>*)<sym> = t780;

    // 0x180f6ab60: and r12d, edx
    *(bytes<0>*)<sym> = t781;

    // 0x180f6ab63: cmp r14d, r8d
    *(bytes<0>*)<sym> = t782;

    // 0x180f6ab66: adc eax, 0
    *(bytes<0>*)<sym> = t783;

    // 0x180f6ab6c: and r8d, edx
    *(bytes<0>*)<sym> = t784;

    // 0x180f6ab7d: cmp r8d, r12d
    *(bytes<0>*)<sym> = t785;

    // 0x180f6ab8e: adc r14d, 0
    *(bytes<0>*)<sym> = t786;

    // 0x180f6abef: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x34;
    *(uint8_t*)0x7fff001fedce = 0x8c;
    *(uint8_t*)0x7fff001fedcd = 0x8c;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0xf8;
    *(uint8_t*)0x7fff001fedca = 0xad;
    *(uint8_t*)0x7fff001fedc9 = 0xa;
    *(uint64_t*)0x7fff001fedc8 = v13088;

    // 0x180f6ac12: movdqu xmmword ptr [rbx + r10], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint8_t*)0x7fff001fecb7 = 0xa7;
    *(uint8_t*)0x7fff001fecb6 = 0xec;
    *(uint8_t*)0x7fff001fecb5 = 0x81;
    *(uint8_t*)0x7fff001fecb4 = 0x22;
    *(uint8_t*)0x7fff001fecb3 = 0xf8;
    *(uint8_t*)0x7fff001fecb2 = 0x10;
    *(uint8_t*)0x7fff001fecb1 = 0xc1;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffffa7ec8122f810c110;

    // 0x180f6ac45: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13197;

    // 0x180f6ac61: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t787;
    *(uint8_t*)0x7fff001fedd6 = t788;
    *(uint8_t*)0x7fff001fedd5 = t789;
    *(uint8_t*)0x7fff001fedd4 = t790;
    *(uint8_t*)0x7fff001fedd3 = t791;
    *(uint8_t*)0x7fff001fedd2 = t792;
    *(uint8_t*)0x7fff001fedd1 = t793;
    *(uint64_t*)0x7fff001fedd0 = v13230;

    // 0x180f6ad2d: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xdb;
    *(uint8_t*)0x7fff001fedde = 0x32;
    *(uint8_t*)0x7fff001feddd = 0xd6;
    *(uint8_t*)0x7fff001feddc = 0x81;
    *(uint8_t*)0x7fff001feddb = 0x32;
    *(uint8_t*)0x7fff001fedda = 0x1b;
    *(uint8_t*)0x7fff001fedd9 = 0x7d;
    *(uint64_t*)0x7fff001fedd8 = v13459;

    // 0x180f6ad93: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t794;
    *(uint8_t*)0x7fff001fee0e = t795;
    *(uint8_t*)0x7fff001fee0d = t796;
    *(uint8_t*)0x7fff001fee0c = t797;
    *(uint8_t*)0x7fff001fee0b = t798;
    *(uint8_t*)0x7fff001fee0a = t799;
    *(uint8_t*)0x7fff001fee09 = t800;
    *(uint64_t*)0x7fff001fee08 = v13583;

    // 0x180f6adb0: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13212;

    // 0x180f6adee: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t801;
    *(uint8_t*)0x7fff001fee1e = t802;
    *(uint8_t*)0x7fff001fee1d = t803;
    *(uint8_t*)0x7fff001fee1c = t804;
    *(uint8_t*)0x7fff001fee1b = t805;
    *(uint8_t*)0x7fff001fee1a = t806;
    *(uint8_t*)0x7fff001fee19 = t807;
    *(uint64_t*)0x7fff001fee18 = v13687;

    // 0x180f6adf9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t808;
    *(uint8_t*)0x7fff001fede6 = t809;
    *(uint8_t*)0x7fff001fede5 = t810;
    *(uint8_t*)0x7fff001fede4 = t811;
    *(uint8_t*)0x7fff001fede3 = t812;
    *(uint8_t*)0x7fff001fede2 = t813;
    *(uint8_t*)0x7fff001fede1 = t814;
    *(uint64_t*)0x7fff001fede0 = v13709;

    // 0x180f6ae30: cmp rsi, rdx
    *(bytes<0>*)<sym> = t815;

    // 0x180f6ae33: adc r13d, 0
    *(bytes<0>*)<sym> = t816;

    // 0x180f6aebd: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t817;
    *(uint8_t*)0x7fff001fedb6 = t818;
    *(uint8_t*)0x7fff001fedb5 = t819;
    *(uint8_t*)0x7fff001fedb4 = t820;
    *(uint8_t*)0x7fff001fedb3 = t821;
    *(uint8_t*)0x7fff001fedb2 = t822;
    *(uint8_t*)0x7fff001fedb1 = t823;
    *(uint64_t*)0x7fff001fedb0 = v13980;

    // 0x180f6af44: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t824;
    *(uint8_t*)0x7fff001fee16 = t825;
    *(uint8_t*)0x7fff001fee15 = t826;
    *(uint8_t*)0x7fff001fee14 = t827;
    *(uint8_t*)0x7fff001fee13 = t828;
    *(uint8_t*)0x7fff001fee12 = t829;
    *(uint8_t*)0x7fff001fee11 = t830;
    *(uint64_t*)0x7fff001fee10 = v14148;

    // 0x180f6af67: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14039;

    // 0x180f6af7e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t831;
    *(uint8_t*)0x7fff001fedf6 = t832;
    *(uint8_t*)0x7fff001fedf5 = t833;
    *(uint8_t*)0x7fff001fedf4 = t834;
    *(uint8_t*)0x7fff001fedf3 = t835;
    *(uint8_t*)0x7fff001fedf2 = t836;
    *(uint8_t*)0x7fff001fedf1 = t837;
    *(uint64_t*)0x7fff001fedf0 = v14251;

    // 0x180f6b02b: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x180f6b274: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = t838;
    *(uint8_t*)0x7fff001fee46 = t839;
    *(uint8_t*)0x7fff001fee45 = t840;
    *(uint8_t*)0x7fff001fee44 = t841;
    *(uint8_t*)0x7fff001fee43 = t842;
    *(uint8_t*)0x7fff001fee42 = t843;
    *(uint8_t*)0x7fff001fee41 = t844;
    *(uint64_t*)0x7fff001fee40 = v15085;

    // 0x180f6b27b: mov qword ptr [r11 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t845;
    *(uint8_t*)0x7fff001fee7e = t846;
    *(uint8_t*)0x7fff001fee7d = t847;
    *(uint8_t*)0x7fff001fee7c = t848;
    *(uint8_t*)0x7fff001fee7b = t849;
    *(uint8_t*)0x7fff001fee7a = t850;
    *(uint8_t*)0x7fff001fee79 = t851;
    *(uint64_t*)0x7fff001fee78 = v15098;

    // 0x180f6b283: mov qword ptr [r11 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t852;
    *(uint8_t*)0x7fff001feebe = t853;
    *(uint8_t*)0x7fff001feebd = t854;
    *(uint8_t*)0x7fff001feebc = t855;
    *(uint8_t*)0x7fff001feebb = t856;
    *(uint8_t*)0x7fff001feeba = t857;
    *(uint8_t*)0x7fff001feeb9 = t858;
    *(uint64_t*)0x7fff001feeb8 = v15111;

    // 0x180f6b28b: mov qword ptr [r11 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t859;
    *(uint8_t*)0x7fff001feec6 = t860;
    *(uint8_t*)0x7fff001feec5 = t861;
    *(uint8_t*)0x7fff001feec4 = t862;
    *(uint8_t*)0x7fff001feec3 = t863;
    *(uint8_t*)0x7fff001feec2 = t864;
    *(uint8_t*)0x7fff001feec1 = t865;
    *(uint64_t*)0x7fff001feec0 = v15124;

    // 0x180f6b299: mov qword ptr [r11 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v15137;

    // 0x180f6b2a4: mov qword ptr [r11 + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t866;
    *(uint8_t*)0x7fff001feee6 = t867;
    *(uint8_t*)0x7fff001feee5 = t868;
    *(uint8_t*)0x7fff001feee4 = t869;
    *(uint8_t*)0x7fff001feee3 = t870;
    *(uint8_t*)0x7fff001feee2 = t871;
    *(uint8_t*)0x7fff001feee1 = t872;
    *(uint64_t*)0x7fff001feee0 = v15150;

    // 0x180f6b2ab: mov qword ptr [r11 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = t873;
    *(uint8_t*)0x7fff001fef0e = t874;
    *(uint8_t*)0x7fff001fef0d = t875;
    *(uint8_t*)0x7fff001fef0c = t876;
    *(uint8_t*)0x7fff001fef0b = t877;
    *(uint8_t*)0x7fff001fef0a = t878;
    *(uint8_t*)0x7fff001fef09 = t879;
    *(uint64_t*)0x7fff001fef08 = v14322;

    // 0x180f6b2b2: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t880;
    *(uint8_t*)0x7fff001fef36 = t881;
    *(uint8_t*)0x7fff001fef35 = t882;
    *(uint8_t*)0x7fff001fef34 = t883;
    *(uint8_t*)0x7fff001fef33 = t884;
    *(uint8_t*)0x7fff001fef32 = t885;
    *(uint8_t*)0x7fff001fef31 = t886;
    *(uint64_t*)0x7fff001fef30 = v14393;

    // 0x180f6b2b9: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14879;

    // 0x180f6b2c0: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14903;

    // 0x180f6b2c7: mov qword ptr [r11 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t887;
    *(uint8_t*)0x7fff001fefbe = t888;
    *(uint8_t*)0x7fff001fefbd = t889;
    *(uint8_t*)0x7fff001fefbc = t890;
    *(uint8_t*)0x7fff001fefbb = t891;
    *(uint8_t*)0x7fff001fefba = t892;
    *(uint8_t*)0x7fff001fefb9 = t893;
    *(uint64_t*)0x7fff001fefb8 = v14957;

    // 0x180f6b2df: movzx ecx, cl
    *(bytes<0>*)<sym> = t894;
    *(bytes<0>*)<sym> = t895;

    // 0x180f6b2fe: mov qword ptr [r11 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t896;
    *(uint8_t*)0x7fff001fefce = t897;
    *(uint8_t*)0x7fff001fefcd = t898;
    *(uint8_t*)0x7fff001fefcc = t899;
    *(uint8_t*)0x7fff001fefcb = t900;
    *(uint8_t*)0x7fff001fefca = t901;
    *(uint8_t*)0x7fff001fefc9 = t902;
    *(uint64_t*)0x7fff001fefc8 = v15288;

    // 0x180f6b305: mov qword ptr [r11 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t903;
    *(uint8_t*)0x7fff001fefc6 = t904;
    *(uint8_t*)0x7fff001fefc5 = t905;
    *(uint8_t*)0x7fff001fefc4 = t906;
    *(uint8_t*)0x7fff001fefc3 = t907;
    *(uint8_t*)0x7fff001fefc2 = t908;
    *(uint8_t*)0x7fff001fefc1 = t909;
    *(uint64_t*)0x7fff001fefc0 = v15280;

    // 0x180f6b36b: mov qword ptr [r10 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t910;
    *(uint8_t*)0x7fff001fefde = t911;
    *(uint8_t*)0x7fff001fefdd = t912;
    *(uint8_t*)0x7fff001fefdc = t913;
    *(uint8_t*)0x7fff001fefdb = t914;
    *(uint8_t*)0x7fff001fefda = t915;
    *(uint8_t*)0x7fff001fefd9 = t916;
    *(uint64_t*)0x7fff001fefd8 = v15408;

    // 0x1803c4651: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4656;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t917;

    // 0x1803c465e: call 0x1801987eb
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1803c4663;

    // 0x1801987eb: push r15
    *(uint8_t*)0x7fff001feff7 = t918;
    *(uint8_t*)0x7fff001feff6 = t919;
    *(uint8_t*)0x7fff001feff5 = t920;
    *(uint8_t*)0x7fff001feff4 = t921;
    *(uint8_t*)0x7fff001feff3 = t922;
    *(uint8_t*)0x7fff001feff2 = t923;
    *(uint8_t*)0x7fff001feff1 = t924;
    *(uint64_t*)0x7fff001feff0 = v15657;

    // 0x1801987ed: push r14
    *(uint8_t*)0x7fff001fefef = t925;
    *(uint8_t*)0x7fff001fefee = t926;
    *(uint8_t*)0x7fff001fefed = t927;
    *(uint8_t*)0x7fff001fefec = t928;
    *(uint8_t*)0x7fff001fefeb = t929;
    *(uint8_t*)0x7fff001fefea = t930;
    *(uint8_t*)0x7fff001fefe9 = t931;
    *(uint64_t*)0x7fff001fefe8 = v15661;

    // 0x1801987ef: push rsi
    *(uint8_t*)0x7fff001fefe7 = t932;
    *(uint8_t*)0x7fff001fefe6 = t933;
    *(uint8_t*)0x7fff001fefe5 = t934;
    *(uint8_t*)0x7fff001fefe4 = t935;
    *(uint8_t*)0x7fff001fefe3 = t936;
    *(uint8_t*)0x7fff001fefe2 = t937;
    *(uint8_t*)0x7fff001fefe1 = t938;
    *(uint64_t*)0x7fff001fefe0 = v15677;

    // 0x1801987f0: push rdi
    *(uint8_t*)0x7fff001fefdf = t939;
    *(uint8_t*)0x7fff001fefde = t940;
    *(uint8_t*)0x7fff001fefdd = t941;
    *(uint8_t*)0x7fff001fefdc = t942;
    *(uint8_t*)0x7fff001fefdb = t943;
    *(uint8_t*)0x7fff001fefda = t944;
    *(uint8_t*)0x7fff001fefd9 = t945;
    *(uint64_t*)0x7fff001fefd8 = v15635;

    // 0x1801987f1: push rbx
    *(uint8_t*)0x7fff001fefd7 = t946;
    *(uint8_t*)0x7fff001fefd6 = t947;
    *(uint8_t*)0x7fff001fefd5 = t948;
    *(uint8_t*)0x7fff001fefd4 = t949;
    *(uint8_t*)0x7fff001fefd3 = t950;
    *(uint8_t*)0x7fff001fefd2 = t951;
    *(uint8_t*)0x7fff001fefd1 = t952;
    *(uint64_t*)0x7fff001fefd0 = v15669;

    // 0x1801988b2: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0x88;
    *(uint64_t*)0x7fff001fefa8 = 0x1801988b5;

    // 0x72be157378b9838f: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t953;
    *(uint8_t*)0x1a7219e5c171a142 = t953;

    // 0x72be157378b98391: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t954;
    *(uint8_t*)0x1a7219e5c171a142 = t954;

    // 0x72be157378b98393: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t955;
    *(uint8_t*)0x1a7219e5c171a142 = t955;

    // 0x72be157378b98395: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t956;
    *(uint8_t*)0x1a7219e5c171a142 = t956;

    // 0x72be157378b98397: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t957;
    *(uint8_t*)0x1a7219e5c171a142 = t957;

    // 0x72be157378b98399: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t958;
    *(uint8_t*)0x1a7219e5c171a142 = t958;

    // 0x72be157378b9839b: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t959;
    *(uint8_t*)0x1a7219e5c171a142 = t959;

    // 0x72be157378b9839d: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t960;
    *(uint8_t*)0x1a7219e5c171a142 = t960;

    // 0x72be157378b9839f: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t961;
    *(uint8_t*)0x1a7219e5c171a142 = t961;

    // 0x72be157378b983a1: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t962;
    *(uint8_t*)0x1a7219e5c171a142 = t962;

    // 0x72be157378b983a3: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t963;
    *(uint8_t*)0x1a7219e5c171a142 = t963;

    // 0x72be157378b983a5: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t964;
    *(uint8_t*)0x1a7219e5c171a142 = t964;

    // 0x72be157378b983a7: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t965;
    *(uint8_t*)0x1a7219e5c171a142 = t965;

    // 0x72be157378b983a9: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t966;
    *(uint8_t*)0x1a7219e5c171a142 = t966;

    // 0x72be157378b983ab: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t967;
    *(uint8_t*)0x1a7219e5c171a142 = t967;

    // 0x72be157378b983ad: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t968;
    *(uint8_t*)0x1a7219e5c171a142 = t968;

    // 0x72be157378b983af: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t969;
    *(uint8_t*)0x1a7219e5c171a142 = t969;

    // 0x72be157378b983b1: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t970;
    *(uint8_t*)0x1a7219e5c171a142 = t970;

    // 0x72be157378b983b3: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t971;
    *(uint8_t*)0x1a7219e5c171a142 = t971;

    // 0x72be157378b983b5: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t972;
    *(uint8_t*)0x1a7219e5c171a142 = t972;

    // 0x72be157378b983b7: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t973;
    *(uint8_t*)0x1a7219e5c171a142 = t973;

    // 0x72be157378b983b9: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t974;
    *(uint8_t*)0x1a7219e5c171a142 = t974;

    // 0x72be157378b983bb: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t975;
    *(uint8_t*)0x1a7219e5c171a142 = t975;

    // 0x72be157378b983bd: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t976;
    *(uint8_t*)0x1a7219e5c171a142 = t976;

    // 0x72be157378b983bf: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t977;
    *(uint8_t*)0x1a7219e5c171a142 = t977;

    // 0x72be157378b983c1: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t978;
    *(uint8_t*)0x1a7219e5c171a142 = t978;

    // 0x72be157378b983c3: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t979;
    *(uint8_t*)0x1a7219e5c171a142 = t979;

    // 0x72be157378b983c5: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t980;
    *(uint8_t*)0x1a7219e5c171a142 = t980;

    // 0x72be157378b983c7: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t981;
    *(uint8_t*)0x1a7219e5c171a142 = t981;

    // 0x72be157378b983c9: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t982;
    *(uint8_t*)0x1a7219e5c171a142 = t982;

    // 0x72be157378b983cb: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t983;
    *(uint8_t*)0x1a7219e5c171a142 = t983;

    // 0x72be157378b983cd: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t984;
    *(uint8_t*)0x1a7219e5c171a142 = t984;

    // 0x72be157378b983cf: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t985;
    *(uint8_t*)0x1a7219e5c171a142 = t985;

    // 0x72be157378b983d1: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t986;
    *(uint8_t*)0x1a7219e5c171a142 = t986;

    // 0x72be157378b983d3: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t987;
    *(uint8_t*)0x1a7219e5c171a142 = t987;

    // 0x72be157378b983d5: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t988;
    *(uint8_t*)0x1a7219e5c171a142 = t988;

    // 0x72be157378b983d7: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t989;
    *(uint8_t*)0x1a7219e5c171a142 = t989;

    // 0x72be157378b983d9: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t990;
    *(uint8_t*)0x1a7219e5c171a142 = t990;

    // 0x72be157378b983db: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t991;
    *(uint8_t*)0x1a7219e5c171a142 = t991;

    // 0x72be157378b983dd: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t992;
    *(uint8_t*)0x1a7219e5c171a142 = t992;

    // 0x72be157378b983df: add byte ptr [rax], al
    *(uint8_t*)0x1a7219e5c171a142 = t993;
    *(uint8_t*)0x1a7219e5c171a142 = t993;
```
