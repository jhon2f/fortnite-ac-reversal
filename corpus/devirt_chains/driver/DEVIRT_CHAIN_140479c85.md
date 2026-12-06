# Devirtualized pseudocode — chain driver_140479c85

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140479c85` |
| seed | `0x6fe88607c397c8c2` |
| insns_emulated | `2879` |
| expected_insns | `2818` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403f752b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2559 |
| raw mem_writes | 2760 |
| stmts after lifting | 5319 |
| constant-only writes before fold | 2975 |
| constant-only writes after fold  | 2975 |
| byte-stores coalesced | 265 |
| stmts killed by DCE | 1775 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff460
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2975)
    t2 = zext<?>(v2978)
    t3 = zext<?>(v2986)
    t4 = zext<?>(v2995)
    t5 = zext<?>(v2998)
    t6 = zext<?>(v3007)
    t7 = zext<?>(v3020)
    t8 = zext<?>(v3028)
    t9 = zext<?>(v3037)
   t10 = zext<?>(v3040)
   t11 = zext<?>(v3051)
   t12 = zext<?>(v3062)
   t13 = zext<?>(v3076)
   t14 = zext<?>(v3086)
   t15 = zext<?>(v3094)
   t16 = zext<?>(v3102)
   t17 = concat(0x0, (((~(v3121) & ~(v3125)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, (((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3159)
   t20 = zext<?>(v3162)
   t21 = (v3171 << 0x1e)
   t22 = (v3103 | v3173)
   t23 = (v3187 >> 0x1e)
   t24 = zext<?>(v3207)
   t25 = zext<?>(v3215)
   t26 = zext<?>(v3224)
   t27 = zext<?>(v3249)
   t28 = (v2792 >> 0x1d)
   t29 = zext<?>(v3276)
   t30 = zext<?>(v3279)
   t31 = zext<?>(v3289)
   t32 = concat(0x0, (((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v3315)
   t34 = zext<?>(v3331)
   t35 = zext<?>(v3340)
   t36 = zext<?>(v3349)
   t37 = concat(extract<63:8>(v3163), (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3368)
   t39 = zext<?>(v3377)
   t40 = zext<?>(v3386)
   t41 = concat(extract<63:8>(v3387), ((v3401 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, (((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)))
   t44 = concat(0x0, ((((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)) - zext<?>(v3421)))
   t45 = concat(0x0, -(((((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)) - zext<?>(v3421))))
   t46 = zext<?>(v3444)
   t47 = (v3445 << 0x3c)
   t48 = (v3180 & v3454)
   t49 = (v3456 | v3447)
   t50 = zext<?>(v3843)
   t51 = (v3857 * v3844)
   t52 = (v3859 + v2057)
   t53 = (v5592 * v5588)
   t54 = (v5598 * v5588)
   t55 = (v5594 + v5586)
   t56 = (v5612 - v5586)
   t57 = (v5614 + v3463)
   t58 = (v5701 * v5697)
   t59 = (v5703 + v5695)
   t60 = (v5715 - v5695)
   t61 = (v5725 * v5697)
   t62 = (v5717 + v5727)
   t63 = zext<?>(v5805)
   t64 = concat(0x0, ((v5824 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5834)
   t66 = zext<?>(v5845)
   t67 = zext<?>(v5852)
   t68 = zext<?>(v5860)
   t69 = zext<?>(v5869)
   t70 = zext<?>(v5872)
   t71 = zext<?>(v5881)
   t72 = (v5873 << 0x1e)
   t73 = (v5896 | v5889)
   t74 = (v5907 >> 0x3c)
   t75 = (v5905 >> 0x3b)
   t76 = concat(extract<63:8>(v5916), (extract<7:0>(v5916) & 0xa))
   t77 = concat(0x186539, ((v5932 == 1) ? 0x1 : 0x0))
   t78 = concat(0x43235, ((v5945 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, (((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)))
   t80 = concat(0x0, ((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)))
   t81 = concat(0x43235, (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v6010)
   t83 = zext<?>(v6018)
   t84 = concat(extract<63:8>(v5685), ((v6032 == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v5870), ((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)))
   t86 = concat(extract<63:8>(v5870), (((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)))
   t87 = concat(extract<63:8>(v5870), ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa)))
   t88 = concat(0x0, (((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)))
   t89 = concat(0x0, ((((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)) - ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa))))
   t90 = (v5898 & v6073)
   t91 = concat(0x0, (((((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)) - ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa))) + 0x5))
   t92 = zext<?>(v6091)
   t93 = (v6092 << 0x3c)
   t94 = (v6075 | v6094)
   t95 = concat(extract<63:8>(v6094), 0x1)
   t96 = concat(extract<63:8>(v6094), 0xfe)
   t97 = (v6101 >> 0xa)
   t98 = (v6168 - v6121)
   t99 = (v6178 + v6121)
  t100 = (v6203 * v3844)
  t101 = (v6218 + v6205)
  t102 = (v6241 - v6121)
  t103 = (v6251 + v6121)
  t104 = (v6304 * v6300)
  t105 = (v6306 + v6298)
  t106 = (v6318 - v6298)
  t107 = (v6328 * v6300)
  t108 = (v6320 + v6330)
  t109 = (v7385 ^ v7383)
  t110 = (v7387 * v7383)
  t111 = (v7398 >> 0x3c)
  t112 = (v7407 >> 0x20)
  t113 = (v7409 >> (zext<64>(extract<7:0>(v7400)) & 0x3f))
  t114 = (v7416 ^ v7394)
  t115 = (v7423 * v7383)
  t116 = (v7436 ^ v7434)
  t117 = (v7438 * v7434)
  t118 = (v7449 >> 0x3c)
  t119 = (v7458 >> 0x20)
  t120 = (v7460 >> (zext<64>(extract<7:0>(v7451)) & 0x3f))
  t121 = (v7467 ^ v7445)
  t122 = (v7474 * v7434)
  t123 = (v7481 ^ v7430)
  t124 = concat(0x0, ((v7527 == 1) ? 0x1 : 0x0))
  t125 = (v7544 ^ v7542)
  t126 = (v7557 * v7542)
  t127 = (v7568 >> 0x3c)
  t128 = (v7577 >> 0x20)
  t129 = (v7579 >> (zext<64>(extract<7:0>(v7570)) & 0x3f))
  t130 = (v7586 ^ v7564)
  t131 = (v7593 * v7542)
  t132 = (v7600 ^ v7430)
  t133 = concat(0xd43058ede8b734, ((v7630 == 1) ? 0x1 : 0x0))
  t134 = (v7381 ^ v7638)
  t135 = (v7640 * v7638)
  t136 = (v7651 >> 0x3c)
  t137 = (v7660 >> 0x20)
  t138 = (v7662 >> (zext<64>(extract<7:0>(v7653)) & 0x3f))
  t139 = (v7669 ^ v7647)
  t140 = (v7676 * v7638)
  t141 = zext<?>(v7687)
  t142 = concat(extract<63:8>(v7688), (((v7527 == 1) ? 0x1 : 0x0) & ((v7630 == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v7688), 0x0)
  t144 = (v7683 ^ v7430)
  t145 = concat(0x0, ((v7726 == 1) ? 0x1 : 0x0))
  t146 = (v9144 + v9136)
  t147 = (v9146 - v8063)
  t148 = (v9542 ^ v9538)
  t149 = (v9544 * v9538)
  t150 = (v9555 >> 0x3c)
  t151 = (v9564 >> 0x20)
  t152 = (v9566 >> (zext<64>(extract<7:0>(v9557)) & 0x3f))
  t153 = (v9582 ^ v9580)
  t154 = (v9586 * v9580)
  t155 = (v9597 >> 0x3c)
  t156 = (v9606 >> 0x20)
  t157 = (v9608 >> (zext<64>(extract<7:0>(v9599)) & 0x3f))
  t158 = (v9573 ^ v9551)
  t159 = (v9622 * v9538)
  t160 = (v9615 ^ v9593)
  t161 = (v9633 * v9580)
  t162 = (v9629 ^ v9640)
  t163 = (v9651 + v9644)
  t164 = (v9663 ^ v9661)
  t165 = (v9665 * v9661)
  t166 = (v9676 >> 0x3c)
  t167 = (v9685 >> 0x20)
  t168 = (v9687 >> (zext<64>(extract<7:0>(v9678)) & 0x3f))
  t169 = (v9694 ^ v9672)
  t170 = (v9701 * v9661)
  t171 = (v9708 ^ v9640)
  t172 = (v9719 ^ v9712)
  t173 = (v9730 ^ v9728)
  t174 = (v9732 * v9728)
  t175 = (v9743 >> 0x3c)
  t176 = (v9752 >> 0x20)
  t177 = (v9754 >> (zext<64>(extract<7:0>(v9745)) & 0x3f))
  t178 = (v9761 ^ v9739)
  t179 = (v9768 * v9728)
  t180 = (v9775 ^ v9640)
  t181 = (v9786 ^ v9779)
  t182 = (v9788 | v9721)
  t183 = concat(0x0, ((v9807 == 1) ? 0x1 : 0x0))
  t184 = (v9813 ^ v9811)
  t185 = (v9815 * v9811)
  t186 = (v9826 >> 0x3c)
  t187 = (v9835 >> 0x20)
  t188 = (v9837 >> (zext<64>(extract<7:0>(v9828)) & 0x3f))
  t189 = (v9844 ^ v9822)
  t190 = (v9851 * v9811)
  t191 = (v9858 ^ v9640)
  t192 = concat(0x0, ((v9884 == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v9888)
  t194 = (v9889 * v9653)
  t195 = (v10170 - v9936)
  t196 = (v10172 + 0x5fd1e)
  t197 = (v9936 + v10657)
  t198 = (v10680 - v10672)
  t199 = (v10690 + v10682)
  t200 = (v10736 - v10728)
  t201 = (v10830 - v10728)
  t202 = (v10848 + v10840)
  t203 = (v10889 ^ v10887)
  t204 = (v10891 * v10887)
  t205 = (v10902 >> 0x3c)
  t206 = (v10911 >> 0x20)
  t207 = (v10913 >> (zext<64>(extract<7:0>(v10904)) & 0x3f))
  t208 = (v10933 - v10728)
  t209 = (v10920 ^ v10898)
  t210 = (v10951 * v10887)
  t211 = (v10958 ^ v7430)
  t212 = (v10980 - v10728)
  t213 = (v11020 + v11012)
  t214 = (v11062 + v11054)
  t215 = (v11099 * v11101)
  t216 = (v11151 * v11101)
  t217 = (v11159 + v11153)
  t218 = (v11174 + v11166)
  t219 = (v11184 + v11153)
  t220 = (v11194 * v11101)
  t221 = (v11101 * v11131)
  t222 = (v11350 * v11352)
  t223 = zext<?>(v11378)
  t224 = (v11428 * v11352)
  t225 = (v11352 * v11408)
  t226 = (v11763 * v11765)
  t227 = -(v11379)
  t228 = -(v11921)
  t229 = (v12205 * v12207)
  t230 = (v12354 * v12356)
  t231 = zext<?>(v12529)
  t232 = concat(extract<63:8>(v12530), (((v7726 == 1) ? 0x1 : 0x0) & ((v7630 == 1) ? 0x1 : 0x0)))
  t233 = (v12644 * v12646)
  t234 = (v12672 * v12646)
  t235 = (v12674 + v7890)
  t236 = (v12656 * v12646)
  t237 = (v12726 * v12646)
  t238 = (v12901 + v10962)
  t239 = (v12999 + v12991)
  t240 = (v13068 + v10659)
  t241 = (v13261 + v11078)
  t242 = zext<?>(v13375)
  t243 = zext<?>(v13586)
  t244 = zext<?>(v13617)
  t245 = zext<?>(v13648)
  t246 = zext<?>(v13979)
  t247 = zext<?>(v14070)
  t248 = (v14123 + v14121)
  t249 = (v14144 + v14121)
  t250 = (v14125 + 0x140003dc3)
  t251 = (v14173 + v14165)
  t252 = (v14213 ^ v14211)
  t253 = (v14234 - v14215)
  t254 = (v14244 + v14236)
  t255 = concat(0x0, (((~(v14279) & ~(v14283)) == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, (((~(v14298) & ~(v14302)) == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, ((v14319 == 1) ? 0x1 : 0x0))
  t258 = (v14338 | v14285)
  t259 = (v14246 * v14340)
  t260 = (v14215 + v14209)
  t261 = (v14351 + v14347)
  t262 = (v14367 ^ v14211)
  t263 = (v14226 - v14369)
  t264 = (v14384 + v14376)
  t265 = (v14386 * v14340)
  t266 = (v14369 + v14209)
  t267 = (v14400 + v14396)
  t268 = (v14489 ^ v14211)
  t269 = (v14491 + v14209)
  t270 = (v14517 - v14498)
  t271 = (v14527 + v14519)
  t272 = (v14702 ^ v14211)
  t273 = (v14704 + v14694)
  t274 = (v14719 + v14711)
  t275 = (v14729 ^ v14211)
  t276 = (v14731 + v14694)
  t277 = (v14721 * v14306)
  t278 = (v14738 - v14746)
  t279 = (v14760 + v14752)
  t280 = (v14762 * v14285)
  t281 = (v14770 + v14746)
  t282 = concat(0x0, (((~(v14793) & ~(v14797)) == 1) ? 0x1 : 0x0))
  t283 = concat(v13629, v13630, v13631, v13632, v13633, v13634, v13635, v13636)
  t284 = (v14818 >> 0x2a)
  t285 = (v14829 * v14827)
  t286 = extract<127:64>((zext<?>(v14829) * 0xb4f4cc0000000000))
  t287 = zext<?>(v14838)
  t288 = zext<?>(v14843)
  t289 = (v14852 & v14816)
  t290 = zext<?>(v14861)
  t291 = zext<?>(v14875)
  t292 = (v14854 * v14883)
  t293 = extract<127:64>((zext<?>(v14854) * 0xc8630efb682d3d33))
  t294 = zext<?>(v14890)
  t295 = zext<?>(v14899)
  t296 = (v14774 + v14197)
  t297 = (v14908 + 0xfffffffffffffef8)
  t298 = -(v14774)
  t299 = (v14929 * v14803)
  t300 = (v14952 ^ v14799)
  t301 = (v14885 + v14836)
  t302 = zext<?>(v14969)
  t303 = (v14978 & v14961)
  t304 = (v14980 + v14980)
  t305 = (v14961 + v14995)
  t306 = (v14997 - v14987)
  t307 = zext<?>(v15009)
  t308 = (v15017 >> 0x22)
  t309 = zext<?>(v15026)
  t310 = (v14999 & v15034)
  t311 = (v14961 >> 0x21)
  t312 = zext<?>(v15050)
  t313 = zext<?>(v15066)
  t314 = (v15001 & v15034)
  t315 = zext<?>(v15090)
  t316 = zext<?>(v15099)
  t317 = (v15100 << 0x22)
  t318 = (v15108 | v15075)
  t319 = (v14954 + v15133)
  t320 = (v15154 - v15146)
  t321 = (v15164 + v15156)
  t322 = (v15174 + v15146)
  t323 = (v15166 * v14285)
  t324 = (v15184 + v15186)
  t325 = zext<?>(v15827)
  t326 = zext<?>(v15830)
  t327 = (v15859 * v15831)
  t328 = (v16073 - v16065)
  t329 = (v16083 + v16075)
  t330 = zext<?>(v16398)
  t331 = concat(extract<63:8>(v16399), ((((~(v14279) & ~(v14283)) == 1) ? 0x1 : 0x0) & extract<7:0>(v15825)))
  t332 = (v16408 - v16105)
  t333 = zext<?>(v16419)
  t334 = (v16410 * v16420)
  t335 = (v16550 - v16105)
  t336 = (v16557 - v16437)
  t337 = (v16639 + v16578)
  t338 = zext<?>(v16870)
  t339 = concat(extract<63:8>(v16871), ((((~(v14793) & ~(v14797)) == 1) ? 0x1 : 0x0) & extract<7:0>(v15825)))
  t340 = zext<?>(v16880)
  t341 = concat(extract<63:8>(v16881), (extract<7:0>(v15825) ^ 0x1))
  t342 = (v16894 + v16565)
  t343 = (v16904 - v16896)
  t344 = zext<?>(v16915)
  t345 = (v16906 * v16916)
  t346 = (v17028 - v16105)
  t347 = (v17035 - v16437)
  t348 = (v17051 - v16929)
  t349 = (v17067 + v17059)
  t350 = (v16896 + v15896)
  t351 = (v17077 + v16929)
  t352 = (v17093 + v17085)
  t353 = zext<?>(v17116)
  t354 = zext<?>(v17121)
  t355 = (v17122 | v14325)
  t356 = (v17136 + v14498)
  t357 = (v17150 * v17157)
  t358 = (v17172 - v17159)
  t359 = (v17174 * v17165)
  t360 = (v17157 - v17159)
  t361 = (v17186 - v17182)
  t362 = (v17159 + v17138)
  t363 = (v17202 + v17182)
  t364 = (v17194 * v17222)
  t365 = (v17210 + v17229)
  t366 = (v17243 - v17241)
  t367 = (v17129 | v17220)
  t368 = (v17260 | v17165)
  t369 = (v17245 * v17274)
  t370 = (v17281 + v17241)
  t371 = concat(extract<63:8>(v17059), ((v14258 == 1) ? 0x1 : 0x0))
  t372 = concat(extract<63:8>(v17117), (v17115 | ((v14258 == 1) ? 0x1 : 0x0)))
  t373 = concat(0xfb77fbf7bfffff, (0x1 | ((v14258 == 1) ? 0x1 : 0x0)))
  t374 = concat(0xfb77fbf7bfffff, ((0x1 | ((v14258 == 1) ? 0x1 : 0x0)) & (v17115 | ((v14258 == 1) ? 0x1 : 0x0))))
  t375 = zext<?>(v17368)
  t376 = (v17369 | v17222)
  t377 = (v17378 - v17380)
  t378 = (v17382 * v17371)
  t379 = (v17390 + v17380)
  t380 = (v17415 | v17220)
  t381 = (v17424 | v17165)
  t382 = (v17450 * v17442)
  t383 = (v17480 * v17274)
  t384 = (v17482 + v17138)
  t385 = (v17509 * v17274)
  t386 = (v17542 + v15896)
  t387 = (v17562 + v17560)
  t388 = (v17544 * v17220)
  t389 = (v17564 + v17572)
  t390 = (v17595 * v17413)
  t391 = (v17597 * v17603)
  t392 = (v17609 + v17605)
  t393 = (v17631 + v17623)
  t394 = (v17633 * v16420)
  t395 = (v17623 - v17641)
  t396 = (v17655 + v17653)
  t397 = (v17677 + v17669)
  t398 = (v17679 * v17220)
  t399 = (v17669 - v17687)
  t400 = (v17699 + v17691)
  t401 = (v17599 + v15133)
  t402 = (v17721 + v17641)
  t403 = (v17737 + v17687)
  t404 = (v17761 + v17753)
  t405 = (v17763 + v17107)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2050)
  t414 = extract<55:48>(v2050)
  t415 = extract<47:40>(v2050)
  t416 = extract<39:32>(v2050)
  t417 = extract<31:24>(v2050)
  t418 = extract<23:16>(v2050)
  t419 = extract<15:8>(v2050)
  t420 = extract<63:56>(v2054)
  t421 = extract<55:48>(v2054)
  t422 = extract<47:40>(v2054)
  t423 = extract<39:32>(v2054)
  t424 = extract<31:24>(v2054)
  t425 = extract<23:16>(v2054)
  t426 = extract<15:8>(v2054)
  t427 = extract<63:56>(v2058)
  t428 = extract<55:48>(v2058)
  t429 = extract<47:40>(v2058)
  t430 = extract<39:32>(v2058)
  t431 = extract<31:24>(v2058)
  t432 = extract<23:16>(v2058)
  t433 = extract<15:8>(v2058)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2051)
  t442 = extract<55:48>(v2051)
  t443 = extract<47:40>(v2051)
  t444 = extract<39:32>(v2051)
  t445 = extract<31:24>(v2051)
  t446 = extract<23:16>(v2051)
  t447 = extract<15:8>(v2051)
  t448 = extract<63:56>(v2053)
  t449 = extract<55:48>(v2053)
  t450 = extract<47:40>(v2053)
  t451 = extract<39:32>(v2053)
  t452 = extract<31:24>(v2053)
  t453 = extract<23:16>(v2053)
  t454 = extract<15:8>(v2053)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v2403)
  t470 = extract<55:48>(v2403)
  t471 = extract<47:40>(v2403)
  t472 = extract<39:32>(v2403)
  t473 = extract<31:24>(v2403)
  t474 = extract<23:16>(v2403)
  t475 = extract<15:8>(v2403)
  t476 = extract<63:56>(v2059)
  t477 = extract<55:48>(v2059)
  t478 = extract<47:40>(v2059)
  t479 = extract<39:32>(v2059)
  t480 = extract<31:24>(v2059)
  t481 = extract<23:16>(v2059)
  t482 = extract<15:8>(v2059)
  t483 = extract<63:56>(v2049)
  t484 = extract<55:48>(v2049)
  t485 = extract<47:40>(v2049)
  t486 = extract<39:32>(v2049)
  t487 = extract<31:24>(v2049)
  t488 = extract<23:16>(v2049)
  t489 = extract<15:8>(v2049)
  t490 = extract<31:0>(v2792)
  t491 = (v2975 & 0x43235a5)
  t492 = (v2978 + v2978)
  t493 = (v2995 - v2986)
  t494 = (v2998 + 0x43235a5)
  t495 = (v3007 | 0x3)
  t496 = -(v2986)
  t497 = extract<31:0>((v2792 + v3029))
  t498 = (v3037 + 0x43235a8)
  t499 = (v3040 - v3020)
  t500 = extract<63:56>(v2792)
  t501 = extract<55:48>(v2792)
  t502 = extract<47:40>(v2792)
  t503 = extract<39:32>(v2792)
  t504 = extract<31:24>(v2792)
  t505 = extract<23:16>(v2792)
  t506 = extract<15:8>(v2792)
  t507 = (v3062 & 0x3fffffff)
  t508 = (v3007 & 0x3fffffff)
  t509 = (v3040 & 0x3fffffff)
  t510 = (v3051 & 0x3fffffff)
  t511 = (v3086 - v3094)
  t512 = extract<63:56>(v3087)
  t513 = extract<55:48>(v3087)
  t514 = extract<47:40>(v3087)
  t515 = extract<39:32>(v3087)
  t516 = extract<31:24>(v3086)
  t517 = extract<23:16>(v3086)
  t518 = extract<15:8>(v3086)
  t519 = (v3102 - v3094)
  t520 = extract<31:0>(v3140)
  t521 = (v3159 - extract<31:0>(v3157))
  t522 = extract<63:56>(v3189)
  t523 = extract<55:48>(v3189)
  t524 = extract<47:40>(v3189)
  t525 = extract<39:32>(v3189)
  t526 = extract<31:24>(v3189)
  t527 = extract<23:16>(v3189)
  t528 = extract<15:8>(v3189)
  t529 = (extract<31:0>(v3189) & 0x3)
  t530 = (0x43235a5 + extract<31:0>(v2792))
  t531 = (v3215 & 0x3fffffff)
  t532 = (v3224 - v3076)
  t533 = extract<31:24>(v3224)
  t534 = extract<23:16>(v3224)
  t535 = extract<15:8>(v3224)
  t536 = (v3207 + zext<?>(v3234))
  t537 = extract<63:56>(v3258)
  t538 = extract<55:48>(v3258)
  t539 = extract<47:40>(v3258)
  t540 = extract<39:32>(v3258)
  t541 = extract<31:24>(v3258)
  t542 = extract<23:16>(v3258)
  t543 = extract<15:8>(v3258)
  t544 = extract<31:0>(v3258)
  t545 = (v3276 & 0x4)
  t546 = (v3249 - v3279)
  t547 = (v3086 - v3224)
  t548 = (v3289 - extract<31:0>(v3313))
  t549 = (((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0)
  t550 = extract<31:0>(v3313)
  t551 = (extract<31:0>(v3140) + v3315)
  t552 = (v3331 + 0x2)
  t553 = (v3315 + 0x2)
  t554 = (v3162 - v3340)
  t555 = (v3279 - v3249)
  t556 = (v3368 + extract<31:0>(v3313))
  t557 = (v3377 - extract<31:0>(v3157))
  t558 = (v3386 - 0x2)
  t559 = (v3340 - v3349)
  t560 = -(((((((~(v3151) & ~(v3155)) == 1) ? 0x1 : 0x0) & ((v3401 == 1) ? 0x1 : 0x0)) | (((~(v3360) & ~(v3364)) == 1) ? 0x1 : 0x0)) - zext<?>(v3421)))
  t561 = zext<?>(v3443)
  t562 = extract<63:56>(v3463)
  t563 = extract<55:48>(v3463)
  t564 = extract<47:40>(v3463)
  t565 = extract<39:32>(v3463)
  t566 = extract<31:24>(v3463)
  t567 = extract<23:16>(v3463)
  t568 = extract<15:8>(v3463)
  t569 = extract<63:56>(v3830)
  t570 = extract<55:48>(v3830)
  t571 = extract<47:40>(v3830)
  t572 = extract<39:32>(v3830)
  t573 = extract<31:24>(v3830)
  t574 = extract<23:16>(v3830)
  t575 = extract<15:8>(v3830)
  t576 = extract<31:0>(v3830)
  t577 = extract<63:56>(v3844)
  t578 = extract<55:48>(v3844)
  t579 = extract<47:40>(v3844)
  t580 = extract<39:32>(v3844)
  t581 = extract<63:56>(v3863)
  t582 = extract<55:48>(v3863)
  t583 = extract<47:40>(v3863)
  t584 = extract<39:32>(v3863)
  t585 = extract<31:24>(v3863)
  t586 = extract<23:16>(v3863)
  t587 = extract<15:8>(v3863)
  t588 = extract<63:56>(v4778)
  t589 = extract<55:48>(v4778)
  t590 = extract<47:40>(v4778)
  t591 = extract<39:32>(v4778)
  t592 = extract<31:24>(v4778)
  t593 = extract<23:16>(v4778)
  t594 = extract<15:8>(v4778)
  t595 = extract<63:56>(v4791)
  t596 = extract<55:48>(v4791)
  t597 = extract<47:40>(v4791)
  t598 = extract<39:32>(v4791)
  t599 = extract<31:24>(v4791)
  t600 = extract<23:16>(v4791)
  t601 = extract<15:8>(v4791)
  t602 = extract<63:56>(v4804)
  t603 = extract<55:48>(v4804)
  t604 = extract<47:40>(v4804)
  t605 = extract<39:32>(v4804)
  t606 = extract<31:24>(v4804)
  t607 = extract<23:16>(v4804)
  t608 = extract<15:8>(v4804)
  t609 = extract<63:56>(v4817)
  t610 = extract<55:48>(v4817)
  t611 = extract<47:40>(v4817)
  t612 = extract<39:32>(v4817)
  t613 = extract<31:24>(v4817)
  t614 = extract<23:16>(v4817)
  t615 = extract<15:8>(v4817)
  t616 = extract<63:56>(v4830)
  t617 = extract<55:48>(v4830)
  t618 = extract<47:40>(v4830)
  t619 = extract<39:32>(v4830)
  t620 = extract<31:24>(v4830)
  t621 = extract<23:16>(v4830)
  t622 = extract<15:8>(v4830)
  t623 = extract<63:56>(v4843)
  t624 = extract<55:48>(v4843)
  t625 = extract<47:40>(v4843)
  t626 = extract<39:32>(v4843)
  t627 = extract<31:24>(v4843)
  t628 = extract<23:16>(v4843)
  t629 = extract<15:8>(v4843)
  t630 = extract<63:56>(v4858)
  t631 = extract<55:48>(v4858)
  t632 = extract<47:40>(v4858)
  t633 = extract<39:32>(v4858)
  t634 = extract<31:24>(v4858)
  t635 = extract<23:16>(v4858)
  t636 = extract<15:8>(v4858)
  t637 = (extract<31:0>(v5803) & 0x30ca730c)
  t638 = (v3224 - 0x43235a5)
  t639 = (extract<31:0>(v5832) + extract<31:0>(v5830))
  t640 = extract<31:0>((v5835 + v5843))
  t641 = (v5845 & 0x3fffffff)
  t642 = (v5845 - v5805)
  t643 = (v5860 - v5869)
  t644 = (0x3fffffff & v5872)
  t645 = (v5852 - 0x18653986)
  t646 = (v5834 & 0x3fffffff)
  t647 = (v5881 - v5852)
  t648 = extract<63:56>(v5685)
  t649 = extract<55:48>(v5685)
  t650 = extract<47:40>(v5685)
  t651 = extract<39:32>(v5685)
  t652 = extract<31:24>(v5685)
  t653 = extract<23:16>(v5685)
  t654 = extract<15:8>(v5685)
  t655 = extract<63:56>(v5763)
  t656 = extract<55:48>(v5763)
  t657 = extract<47:40>(v5763)
  t658 = extract<39:32>(v5763)
  t659 = extract<31:24>(v5763)
  t660 = extract<23:16>(v5763)
  t661 = extract<15:8>(v5763)
  t662 = (v5805 | v5869)
  t663 = -(v6010)
  t664 = (v6018 & 0x3fffffff)
  t665 = (((((((v5824 == 1) ? 0x1 : 0x0) & ((v5945 == 1) ? 0x1 : 0x0)) | ((v5932 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5909)) - ((((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) & ((v6032 == 1) ? 0x1 : 0x0)) | (((~(v5965) & ~(v5969)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5916) & 0xa))) + 0x5)
  t666 = zext<?>(v6090)
  t667 = extract<63:56>(v6184)
  t668 = extract<55:48>(v6184)
  t669 = extract<47:40>(v6184)
  t670 = extract<39:32>(v6184)
  t671 = extract<31:24>(v6184)
  t672 = extract<23:16>(v6184)
  t673 = extract<15:8>(v6184)
  t674 = extract<63:56>(v6222)
  t675 = extract<55:48>(v6222)
  t676 = extract<47:40>(v6222)
  t677 = extract<39:32>(v6222)
  t678 = extract<31:24>(v6222)
  t679 = extract<23:16>(v6222)
  t680 = extract<15:8>(v6222)
  t681 = extract<63:56>(v6255)
  t682 = extract<55:48>(v6255)
  t683 = extract<47:40>(v6255)
  t684 = extract<39:32>(v6255)
  t685 = extract<31:24>(v6255)
  t686 = extract<23:16>(v6255)
  t687 = extract<15:8>(v6255)
  t688 = extract<63:56>(v6368)
  t689 = extract<55:48>(v6368)
  t690 = extract<47:40>(v6368)
  t691 = extract<39:32>(v6368)
  t692 = extract<31:24>(v6368)
  t693 = extract<23:16>(v6368)
  t694 = extract<15:8>(v6368)
  t695 = extract<63:56>(v6758)
  t696 = extract<55:48>(v6758)
  t697 = extract<47:40>(v6758)
  t698 = extract<39:32>(v6758)
  t699 = extract<31:24>(v6758)
  t700 = extract<23:16>(v6758)
  t701 = extract<15:8>(v6758)
  t702 = (v7505 - v7512)
  t703 = extract<63:56>(v7381)
  t704 = extract<55:48>(v7381)
  t705 = extract<47:40>(v7381)
  t706 = extract<39:32>(v7381)
  t707 = extract<31:24>(v7381)
  t708 = extract<23:16>(v7381)
  t709 = extract<15:8>(v7381)
  t710 = extract<63:56>(v7430)
  t711 = extract<55:48>(v7430)
  t712 = extract<47:40>(v7430)
  t713 = extract<39:32>(v7430)
  t714 = extract<31:24>(v7430)
  t715 = extract<23:16>(v7430)
  t716 = extract<15:8>(v7430)
  t717 = (v7604 - v7622)
  t718 = ((v7630 == 1) ? 0x1 : 0x0)
  t719 = extract<31:0>(v7529)
  t720 = (v7704 - v7711)
  t721 = ((v7726 == 1) ? 0x1 : 0x0)
  t722 = extract<31:0>(v7728)
  t723 = extract<63:56>(v7836)
  t724 = extract<55:48>(v7836)
  t725 = extract<47:40>(v7836)
  t726 = extract<39:32>(v7836)
  t727 = extract<31:24>(v7836)
  t728 = extract<23:16>(v7836)
  t729 = extract<15:8>(v7836)
  t730 = extract<63:56>(v7864)
  t731 = extract<55:48>(v7864)
  t732 = extract<47:40>(v7864)
  t733 = extract<39:32>(v7864)
  t734 = extract<31:24>(v7864)
  t735 = extract<23:16>(v7864)
  t736 = extract<15:8>(v7864)
  t737 = extract<63:56>(v7877)
  t738 = extract<55:48>(v7877)
  t739 = extract<47:40>(v7877)
  t740 = extract<39:32>(v7877)
  t741 = extract<31:24>(v7877)
  t742 = extract<23:16>(v7877)
  t743 = extract<15:8>(v7877)
  t744 = extract<63:56>(v7892)
  t745 = extract<55:48>(v7892)
  t746 = extract<47:40>(v7892)
  t747 = extract<39:32>(v7892)
  t748 = extract<31:24>(v7892)
  t749 = extract<23:16>(v7892)
  t750 = extract<15:8>(v7892)
  t751 = extract<63:56>(v7905)
  t752 = extract<55:48>(v7905)
  t753 = extract<47:40>(v7905)
  t754 = extract<39:32>(v7905)
  t755 = extract<31:24>(v7905)
  t756 = extract<23:16>(v7905)
  t757 = extract<15:8>(v7905)
  t758 = extract<63:56>(v7931)
  t759 = extract<55:48>(v7931)
  t760 = extract<47:40>(v7931)
  t761 = extract<39:32>(v7931)
  t762 = extract<31:24>(v7931)
  t763 = extract<23:16>(v7931)
  t764 = extract<15:8>(v7931)
  t765 = extract<63:56>(v7944)
  t766 = extract<55:48>(v7944)
  t767 = extract<47:40>(v7944)
  t768 = extract<39:32>(v7944)
  t769 = extract<31:24>(v7944)
  t770 = extract<23:16>(v7944)
  t771 = extract<15:8>(v7944)
  t772 = extract<63:56>(v7957)
  t773 = extract<55:48>(v7957)
  t774 = extract<47:40>(v7957)
  t775 = extract<39:32>(v7957)
  t776 = extract<31:24>(v7957)
  t777 = extract<23:16>(v7957)
  t778 = extract<15:8>(v7957)
  t779 = extract<63:56>(v7996)
  t780 = extract<55:48>(v7996)
  t781 = extract<47:40>(v7996)
  t782 = extract<39:32>(v7996)
  t783 = extract<31:24>(v7996)
  t784 = extract<23:16>(v7996)
  t785 = extract<15:8>(v7996)
  t786 = (v9862 - v9869)
  t787 = (extract<31:0>(v9886) & extract<31:0>(v9809))
  t788 = extract<63:56>(v10659)
  t789 = extract<55:48>(v10659)
  t790 = extract<47:40>(v10659)
  t791 = extract<39:32>(v10659)
  t792 = extract<31:24>(v10659)
  t793 = extract<23:16>(v10659)
  t794 = extract<15:8>(v10659)
  t795 = extract<63:56>(v10962)
  t796 = extract<55:48>(v10962)
  t797 = extract<47:40>(v10962)
  t798 = extract<39:32>(v10962)
  t799 = extract<31:24>(v10962)
  t800 = extract<23:16>(v10962)
  t801 = extract<15:8>(v10962)
  t802 = extract<63:56>(v11078)
  t803 = extract<55:48>(v11078)
  t804 = extract<47:40>(v11078)
  t805 = extract<39:32>(v11078)
  t806 = extract<31:24>(v11078)
  t807 = extract<23:16>(v11078)
  t808 = extract<15:8>(v11078)
  t809 = extract<63:56>(v11316)
  t810 = extract<55:48>(v11316)
  t811 = extract<47:40>(v11316)
  t812 = extract<39:32>(v11316)
  t813 = extract<31:24>(v11316)
  t814 = extract<23:16>(v11316)
  t815 = extract<15:8>(v11316)
  t816 = extract<31:0>(v11376)
  t817 = extract<63:56>(v11480)
  t818 = extract<55:48>(v11480)
  t819 = extract<47:40>(v11480)
  t820 = extract<39:32>(v11480)
  t821 = extract<31:24>(v11480)
  t822 = extract<23:16>(v11480)
  t823 = extract<15:8>(v11480)
  t824 = extract<63:56>(v11886)
  t825 = extract<55:48>(v11886)
  t826 = extract<47:40>(v11886)
  t827 = extract<39:32>(v11886)
  t828 = extract<31:24>(v11886)
  t829 = extract<23:16>(v11886)
  t830 = extract<15:8>(v11886)
  t831 = extract<63:56>(v12039)
  t832 = extract<55:48>(v12039)
  t833 = extract<47:40>(v12039)
  t834 = extract<39:32>(v12039)
  t835 = extract<31:24>(v11376)
  t836 = extract<23:16>(v11376)
  t837 = extract<15:8>(v11376)
  t838 = extract<63:56>(v12806)
  t839 = extract<55:48>(v12806)
  t840 = extract<47:40>(v12806)
  t841 = extract<39:32>(v12806)
  t842 = extract<31:24>(v12806)
  t843 = extract<23:16>(v12806)
  t844 = extract<15:8>(v12806)
  t845 = extract<63:56>(v13076)
  t846 = extract<55:48>(v13076)
  t847 = extract<47:40>(v13076)
  t848 = extract<39:32>(v13076)
  t849 = extract<31:24>(v13076)
  t850 = extract<23:16>(v13076)
  t851 = extract<15:8>(v13076)
  t852 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v12815, v12816, v12817, v12818, v12819, v12820, v12821, v12822)
  t853 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t854 = concat(v12075, v12076, v12077, v12078, v12079, v12080, v12081, v12082, v12048, v12049, v12050, v12051, v12052, v12053, v12054, v12055)
  t855 = concat(v11889, v11890, v11891, v11892, v11893, v11894, v11895, v11896, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t856 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v11489, v11490, v11491, v11492, v11493, v11494, v11495, v11496)
  t857 = concat(v11338, v11339, v11340, v11341, v11342, v11343, v11344, v11345, v11327, v11328, v11329, v11330, v11331, v11332, v11333, v11334)
  t858 = extract<63:56>(v14125)
  t859 = extract<55:48>(v14125)
  t860 = extract<47:40>(v14125)
  t861 = extract<39:32>(v14125)
  t862 = extract<31:24>(v14125)
  t863 = extract<23:16>(v14125)
  t864 = extract<15:8>(v14125)
  t865 = extract<63:56>(v14146)
  t866 = extract<55:48>(v14146)
  t867 = extract<47:40>(v14146)
  t868 = extract<39:32>(v14146)
  t869 = extract<31:24>(v14146)
  t870 = extract<23:16>(v14146)
  t871 = extract<15:8>(v14146)
  t872 = extract<63:56>(v13285)
  t873 = extract<55:48>(v13285)
  t874 = extract<47:40>(v13285)
  t875 = extract<39:32>(v13285)
  t876 = extract<31:24>(v13285)
  t877 = extract<23:16>(v13285)
  t878 = extract<15:8>(v13285)
  t879 = (v14211 - v14254)
  t880 = ((v14258 == 1) ? 0x1 : 0x0)
  t881 = (v14211 - v14268)
  t882 = (v14211 - v14287)
  t883 = (v14211 - v14308)
  t884 = extract<63:56>(v14408)
  t885 = extract<55:48>(v14408)
  t886 = extract<47:40>(v14408)
  t887 = extract<39:32>(v14408)
  t888 = extract<31:24>(v14408)
  t889 = extract<23:16>(v14408)
  t890 = extract<15:8>(v14408)
  t891 = extract<63:56>(v14498)
  t892 = extract<55:48>(v14498)
  t893 = extract<47:40>(v14498)
  t894 = extract<39:32>(v14498)
  t895 = extract<31:24>(v14498)
  t896 = extract<23:16>(v14498)
  t897 = extract<15:8>(v14498)
  t898 = extract<63:56>(v14529)
  t899 = extract<55:48>(v14529)
  t900 = extract<47:40>(v14529)
  t901 = extract<39:32>(v14529)
  t902 = extract<31:24>(v14529)
  t903 = extract<23:16>(v14529)
  t904 = extract<15:8>(v14529)
  t905 = extract<63:56>(v14550)
  t906 = extract<55:48>(v14550)
  t907 = extract<47:40>(v14550)
  t908 = extract<39:32>(v14550)
  t909 = extract<31:24>(v14550)
  t910 = extract<23:16>(v14550)
  t911 = extract<15:8>(v14550)
  t912 = extract<63:56>(v14569)
  t913 = extract<55:48>(v14569)
  t914 = extract<47:40>(v14569)
  t915 = extract<39:32>(v14569)
  t916 = extract<31:24>(v14569)
  t917 = extract<23:16>(v14569)
  t918 = extract<15:8>(v14569)
  t919 = (v14211 - v14782)
  t920 = (extract<31:0>(v14820) * 0xbeda0)
  t921 = (v14838 + extract<95:64>((zext<?>(v14829) * 0xb4f4cc0000000000)))
  t922 = extract<31:0>(v14816)
  t923 = (v14861 << 0x14)
  t924 = (v14875 - extract<31:0>(v14816))
  t925 = (extract<95:64>((zext<?>(v14854) * 0xc8630efb682d3d33)) + v14890)
  t926 = extract<63:56>(v14910)
  t927 = extract<55:48>(v14910)
  t928 = extract<47:40>(v14910)
  t929 = extract<39:32>(v14910)
  t930 = extract<31:24>(v14910)
  t931 = extract<23:16>(v14910)
  t932 = extract<15:8>(v14910)
  t933 = extract<63:56>(v14937)
  t934 = extract<55:48>(v14937)
  t935 = extract<47:40>(v14937)
  t936 = extract<39:32>(v14937)
  t937 = extract<31:24>(v14937)
  t938 = extract<23:16>(v14937)
  t939 = extract<15:8>(v14937)
  t940 = ((v14899 + v14843) + zext<?>(v14963))
  t941 = (v14969 << 0x1e)
  t942 = (extract<31:0>(v15019) | v15009)
  t943 = (extract<31:0>(v15043) & 0x24aaa415)
  t944 = (v15036 - v14995)
  t945 = (v15026 + zext<?>(v15060))
  t946 = (v15036 - v15075)
  t947 = (v15066 - (v15050 + zext<?>(v15084)))
  t948 = (v15090 + 0x1255520a)
  t949 = extract<63:56>(v15115)
  t950 = extract<55:48>(v15115)
  t951 = extract<47:40>(v15115)
  t952 = extract<39:32>(v15115)
  t953 = extract<31:24>(v15115)
  t954 = extract<23:16>(v15115)
  t955 = extract<15:8>(v15115)
  t956 = extract<63:56>(v15232)
  t957 = extract<55:48>(v15232)
  t958 = extract<47:40>(v15232)
  t959 = extract<39:32>(v15232)
  t960 = extract<31:24>(v15232)
  t961 = extract<23:16>(v15232)
  t962 = extract<15:8>(v15232)
  t963 = extract<31:0>(v15825)
  t964 = (v15827 & extract<31:0>(v14750))
  t965 = extract<63:56>(v15831)
  t966 = extract<55:48>(v15831)
  t967 = extract<47:40>(v15831)
  t968 = extract<39:32>(v15831)
  t969 = extract<31:24>(v15830)
  t970 = extract<23:16>(v15830)
  t971 = extract<15:8>(v15830)
  t972 = extract<63:56>(v15896)
  t973 = extract<55:48>(v15896)
  t974 = extract<47:40>(v15896)
  t975 = extract<39:32>(v15896)
  t976 = extract<31:24>(v15896)
  t977 = extract<23:16>(v15896)
  t978 = extract<15:8>(v15896)
  t979 = extract<63:56>(v15909)
  t980 = extract<55:48>(v15909)
  t981 = extract<47:40>(v15909)
  t982 = extract<39:32>(v15909)
  t983 = extract<31:24>(v15909)
  t984 = extract<23:16>(v15909)
  t985 = extract<15:8>(v15909)
  t986 = extract<63:56>(v15922)
  t987 = extract<55:48>(v15922)
  t988 = extract<47:40>(v15922)
  t989 = extract<39:32>(v15922)
  t990 = extract<31:24>(v15922)
  t991 = extract<23:16>(v15922)
  t992 = extract<15:8>(v15922)
  t993 = extract<63:56>(v15935)
  t994 = extract<55:48>(v15935)
  t995 = extract<47:40>(v15935)
  t996 = extract<39:32>(v15935)
  t997 = extract<31:24>(v15935)
  t998 = extract<23:16>(v15935)
  t999 = extract<15:8>(v15935)
  t1000 = extract<31:0>(v14285)
  t1001 = ((((~(v14279) & ~(v14283)) == 1) ? 0x1 : 0x0) & extract<7:0>(v15825))
  t1002 = zext<?>(v16418)
  t1003 = extract<63:56>(v16420)
  t1004 = extract<55:48>(v16420)
  t1005 = extract<47:40>(v16420)
  t1006 = extract<39:32>(v16420)
  t1007 = extract<31:24>(v16419)
  t1008 = extract<23:16>(v16419)
  t1009 = extract<15:8>(v16419)
  t1010 = extract<63:56>(v16105)
  t1011 = extract<55:48>(v16105)
  t1012 = extract<47:40>(v16105)
  t1013 = extract<39:32>(v16105)
  t1014 = extract<31:24>(v16105)
  t1015 = extract<23:16>(v16105)
  t1016 = extract<15:8>(v16105)
  t1017 = extract<63:56>(v16437)
  t1018 = extract<55:48>(v16437)
  t1019 = extract<47:40>(v16437)
  t1020 = extract<39:32>(v16437)
  t1021 = extract<31:24>(v16437)
  t1022 = extract<23:16>(v16437)
  t1023 = extract<15:8>(v16437)
  t1024 = extract<31:0>(v16868)
  t1025 = ((((~(v14793) & ~(v14797)) == 1) ? 0x1 : 0x0) & extract<7:0>(v15825))
  t1026 = zext<?>(v16914)
  t1027 = extract<63:56>(v16916)
  t1028 = extract<55:48>(v16916)
  t1029 = extract<47:40>(v16916)
  t1030 = extract<39:32>(v16916)
  t1031 = extract<31:24>(v16915)
  t1032 = extract<23:16>(v16915)
  t1033 = extract<15:8>(v16915)
  t1034 = extract<63:56>(v16997)
  t1035 = extract<55:48>(v16997)
  t1036 = extract<47:40>(v16997)
  t1037 = extract<39:32>(v16997)
  t1038 = extract<31:24>(v16997)
  t1039 = extract<23:16>(v16997)
  t1040 = extract<15:8>(v16997)
  t1041 = (extract<7:0>(v15825) ^ 0x1)
  t1042 = zext<?>(v17115)
  t1043 = (v17116 & 0x1)
  t1044 = extract<63:56>(v17107)
  t1045 = extract<55:48>(v17107)
  t1046 = extract<47:40>(v17107)
  t1047 = extract<39:32>(v17107)
  t1048 = extract<31:24>(v17107)
  t1049 = extract<23:16>(v17107)
  t1050 = extract<15:8>(v17107)
  t1051 = extract<63:56>(v17233)
  t1052 = extract<55:48>(v17233)
  t1053 = extract<47:40>(v17233)
  t1054 = extract<39:32>(v17233)
  t1055 = extract<31:24>(v17233)
  t1056 = extract<23:16>(v17233)
  t1057 = extract<15:8>(v17233)
  t1058 = extract<63:56>(v17285)
  t1059 = extract<55:48>(v17285)
  t1060 = extract<47:40>(v17285)
  t1061 = extract<39:32>(v17285)
  t1062 = extract<31:24>(v17285)
  t1063 = extract<23:16>(v17285)
  t1064 = extract<15:8>(v17285)
  t1065 = ((0x1 | ((v14258 == 1) ? 0x1 : 0x0)) & (v17115 | ((v14258 == 1) ? 0x1 : 0x0)))
  t1066 = zext<?>(v17367)
  t1067 = extract<63:56>(v17394)
  t1068 = extract<55:48>(v17394)
  t1069 = extract<47:40>(v17394)
  t1070 = extract<39:32>(v17394)
  t1071 = extract<31:24>(v17394)
  t1072 = extract<23:16>(v17394)
  t1073 = extract<15:8>(v17394)
  t1074 = extract<63:56>(v17461)
  t1075 = extract<55:48>(v17461)
  t1076 = extract<47:40>(v17461)
  t1077 = extract<39:32>(v17461)
  t1078 = extract<31:24>(v17461)
  t1079 = extract<23:16>(v17461)
  t1080 = extract<15:8>(v17461)
  t1081 = extract<63:56>(v17486)
  t1082 = extract<55:48>(v17486)
  t1083 = extract<47:40>(v17486)
  t1084 = extract<39:32>(v17486)
  t1085 = extract<31:24>(v17486)
  t1086 = extract<23:16>(v17486)
  t1087 = extract<15:8>(v17486)
  t1088 = extract<63:56>(v17521)
  t1089 = extract<55:48>(v17521)
  t1090 = extract<47:40>(v17521)
  t1091 = extract<39:32>(v17521)
  t1092 = extract<31:24>(v17521)
  t1093 = extract<23:16>(v17521)
  t1094 = extract<15:8>(v17521)
  t1095 = extract<63:56>(v17576)
  t1096 = extract<55:48>(v17576)
  t1097 = extract<47:40>(v17576)
  t1098 = extract<39:32>(v17576)
  t1099 = extract<31:24>(v17576)
  t1100 = extract<23:16>(v17576)
  t1101 = extract<15:8>(v17576)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142c0ce47: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142191a3d: mov rbp, rsp
    rbp = v2770;

    // 0x142191a47: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x142191a4f: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142191aa5: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142191ad8: mov rdi, rsi
    rdi = v2914;

    // 0x142191aeb: imul r8, rdx
    r8 = v2934;

    // 0x142191aff: mov edi, r11d
    rdi = t1;

    // 0x142191b02: and edi, r10d
    rdi = t2;

    // 0x142191b05: add edi, edi
    rdi = t3;

    // 0x142191b07: mov ebx, r11d
    rbx = t4;

    // 0x142191b0a: sub ebx, edi
    rbx = t5;

    // 0x142191b0c: add ebx, r10d
    rbx = t6;

    // 0x142191b15: mov r8d, ebx
    r8 = t6;

    // 0x142191b18: or ebx, 3
    rbx = t7;

    // 0x142191b1b: neg edi
    rdi = t8;

    // 0x142191b1d: lea r13d, [r11 + rdi]
    r13 = t9;

    // 0x142191b21: add r13d, 0x43235a8
    r13 = t10;

    // 0x142191b28: mov r9d, r13d
    r9 = t10;

    // 0x142191b2b: sub r13d, ebx
    r13 = t11;

    // 0x142191b34: mov ebx, r11d
    rbx = t12;

    // 0x142191b3e: and ebx, r10d
    rbx = t13;

    // 0x142191b41: mov rdi, r8
    rdi = v3018;

    // 0x142191b44: and edi, r10d
    rdi = t14;

    // 0x142191b47: and r9d, r10d
    r9 = t15;

    // 0x142191b4a: and r13d, r10d
    r13 = t16;

    // 0x142191b58: mov r14, rdi
    r14 = v3087;

    // 0x142191b62: seta r8b
    r8 = t17;

    // 0x142191b6b: seta dil
    rdi = t18;

    // 0x142191b6f: mov r9d, r8d
    r9 = t19;

    // 0x142191b72: sub r9d, edi
    r9 = t20;

    // 0x142191b75: mov r10, r9
    r10 = v3163;

    // 0x142191b78: shl r10, 0x1e
    r10 = t21;

    // 0x142191b7c: or r13, r10
    r13 = t22;

    // 0x142191b7f: mov r10, r11
    r10 = v2792;

    // 0x142191b82: shr r10, 0x1e
    r10 = t23;

    // 0x142191b8d: and r10d, 3
    r10 = t24;

    // 0x142191b91: add r15d, r11d
    r15 = t25;

    // 0x142191b94: and r15d, eax
    r15 = t26;

    // 0x142191b9a: mov eax, r15d
    rax = t26;

    // 0x142191ba1: adc r10d, 0
    r10 = t27;

    // 0x142191ba5: shr r11, 0x1d
    r11 = t28;

    // 0x142191bb0: mov ebx, r11d
    rbx = t29;

    // 0x142191bb3: and ebx, 4
    rbx = t30;

    // 0x142191bb6: mov r11d, r10d
    r11 = t27;

    // 0x142191bb9: sub r11d, ebx
    r11 = t31;

    // 0x142191bc2: seta r15b
    r15 = t32;

    // 0x142191bc6: sub r11d, r15d
    r11 = t33;

    // 0x142191bcd: add r8d, r11d
    r8 = t34;

    // 0x142191bd0: add r8d, 2
    r8 = t35;

    // 0x142191bd4: add r11d, 2
    r11 = t36;

    // 0x142191bdb: seta r9b
    r9 = t37;

    // 0x142191bdf: sub ebx, r10d
    rbx = t38;

    // 0x142191be2: add ebx, r15d
    rbx = t39;

    // 0x142191be5: sub ebx, edi
    rbx = t40;

    // 0x142191bea: sete bl
    rbx = t41;

    // 0x142191bed: and dil, bl
    rdi = t42;

    // 0x142191bf0: or dil, r9b
    rdi = t43;

    // 0x142191bf6: sbb dil, 0
    rdi = t44;

    // 0x142191bfa: neg dil
    rdi = t45;

    // 0x142191bfd: movzx edi, dil
    rdi = t46;

    // 0x142191c01: shl rdi, 0x3c
    rdi = t47;

    // 0x142191c0f: and r13, r8
    r13 = t48;

    // 0x142191c12: or r13, rdi
    r13 = t49;

    // 0x142191c23: mov r14, qword ptr [rbp - 8]
    r14 = v2794;

    // 0x142191c3a: imul rdi, rdx
    rdi = v3502;

    // 0x142191c48: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142191c5a: mov rdi, r15
    rdi = v3541;

    // 0x142191c5d: xor rdi, rsi
    rdi = v3543;

    // 0x142191c64: mov rcx, rdi
    rcx = v3554;

    // 0x142191c6b: mov rdx, rdi
    rdx = v3554;

    // 0x142191c82: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142191cb6: mov rdi, r15
    rdi = v3541;

    // 0x142191cb9: xor rdi, rsi
    rdi = v3645;

    // 0x142191cc0: mov rcx, rdi
    rcx = v3656;

    // 0x142191cc7: mov r9, rdi
    r9 = v3656;

    // 0x142191cdb: mov r10, r15
    r10 = v3541;

    // 0x142191cde: xor r10, r8
    r10 = v3685;

    // 0x142191ce5: mov rcx, r10
    rcx = v3696;

    // 0x142191cec: mov r11, r10
    r11 = v3696;

    // 0x142191d1e: mov r8, r15
    r8 = v3541;

    // 0x142191d21: xor r8, rsi
    r8 = v3763;

    // 0x142191d28: mov rcx, r8
    rcx = v3774;

    // 0x142191d2f: mov r10, r8
    r10 = v3774;

    // 0x142191d50: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142191d59: mov esi, eax
    rsi = t50;

    // 0x142191d6c: imul rax, rsi
    rax = t51;

    // 0x142191d70: add rax, qword ptr [r12 + 0x120]
    rax = t52;

    // 0x142191da8: mov r8, r15
    r8 = v3541;

    // 0x142191dab: xor r8, rdi
    r8 = v3926;

    // 0x142191db2: mov rcx, r8
    rcx = v3937;

    // 0x142191db9: mov r10, r8
    r10 = v3937;

    // 0x142191e0c: mov r10, r15
    r10 = v3541;

    // 0x142191e0f: xor r10, r8
    r10 = v4039;

    // 0x142191e16: mov rcx, r10
    rcx = v4050;

    // 0x142191e1d: mov rdx, r10
    rdx = v4050;

    // 0x142191e24: shr rdx, cl
    rdx = v4065;

    // 0x142191e38: mov r10, r15
    r10 = v3541;

    // 0x142191e3b: xor r10, r8
    r10 = v4090;

    // 0x142191e42: mov rcx, r10
    rcx = v4101;

    // 0x142191e49: mov r11, r10
    r11 = v4101;

    // 0x142191e74: mov r11, r15
    r11 = v3541;

    // 0x142191e77: xor r11, r8
    r11 = v4157;

    // 0x142191e7e: mov rcx, r11
    rcx = v4168;

    // 0x142191e85: mov rbx, r11
    rbx = v4168;

    // 0x142191ea9: mov r13, r14
    r13 = v3483;

    // 0x142191ebc: sub r8, rsi
    r8 = v4246;

    // 0x142191ebf: imul r8, rax
    r8 = v4248;

    // 0x142191ed3: mov r11, r15
    r11 = v3541;

    // 0x142191ed6: xor r11, r10
    r11 = v4269;

    // 0x142191edd: mov rcx, r11
    rcx = v4280;

    // 0x142191ee4: mov r14, r11
    r14 = v4280;

    // 0x142191f17: mov r11, r15
    r11 = v3541;

    // 0x142191f1a: xor r11, r10
    r11 = v4353;

    // 0x142191f21: mov rcx, r11
    rcx = v4364;

    // 0x142191f28: mov r9, r11
    r9 = v4364;

    // 0x142191f4d: add r8, rsi
    r8 = v4256;

    // 0x142191f50: mov rcx, r9
    rcx = v4424;

    // 0x142191f67: add r10, r8
    r10 = v4442;

    // 0x142191f74: mov rdi, r15
    rdi = v3541;

    // 0x142191f77: xor rdi, rdx
    rdi = v4482;

    // 0x142191f7e: mov rcx, rdi
    rcx = v4493;

    // 0x142191f85: mov rsi, rdi
    rsi = v4493;

    // 0x142191f99: mov r11, r15
    r11 = v3541;

    // 0x142191f9c: xor r11, r8
    r11 = v4522;

    // 0x142191fa3: mov rcx, r11
    rcx = v4533;

    // 0x142191faa: mov rbx, r11
    rbx = v4533;

    // 0x142191fb1: shr rbx, cl
    rbx = v4548;

    // 0x142191fdc: mov r8, r15
    r8 = v3541;

    // 0x142191fdf: xor r8, rdi
    r8 = v4600;

    // 0x142191fe6: mov rcx, r8
    rcx = v4611;

    // 0x142191fed: mov r11, r8
    r11 = v4611;

    // 0x142191ff4: shr r11, cl
    r11 = v4626;

    // 0x142192040: mov r8, r15
    r8 = v3541;

    // 0x142192043: xor r8, rdi
    r8 = v4714;

    // 0x14219204a: mov rcx, r8
    rcx = v4725;

    // 0x142192051: mov rbx, r8
    rbx = v4725;

    // 0x142192062: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14219206a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142192073: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14219207c: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14219208b: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14219209a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1421920a9: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1421920c2: mov rax, qword ptr [rbp - 0x20]
    rax = v3463;

    // 0x1421920c6: mov r14, qword ptr [rbp - 0x18]
    r14 = v2954;

    // 0x1421920f5: mov r11, rcx
    r11 = v4914;

    // 0x142192106: mov rdx, r15
    rdx = v3541;

    // 0x142192109: xor rdx, rax
    rdx = v4934;

    // 0x142192110: mov rcx, rdx
    rcx = v4945;

    // 0x142192117: mov rdi, rdx
    rdi = v4945;

    // 0x142192132: mov rax, rdi
    rax = v4985;

    // 0x14219213c: sub rax, r13
    rax = v5005;

    // 0x142192156: mov rsi, r15
    rsi = v3541;

    // 0x142192159: xor rsi, rdx
    rsi = v5042;

    // 0x142192160: mov rcx, rsi
    rcx = v5053;

    // 0x142192167: mov rax, rsi
    rax = v5053;

    // 0x14219217b: mov r9, r15
    r9 = v3541;

    // 0x14219217e: xor r9, r8
    r9 = v5082;

    // 0x142192185: mov rcx, r9
    rcx = v5093;

    // 0x14219218c: mov rbx, r9
    rbx = v5093;

    // 0x1421921be: mov rsi, r15
    rsi = v3541;

    // 0x1421921c1: xor rsi, rdx
    rsi = v5160;

    // 0x1421921c8: mov rcx, rsi
    rcx = v5171;

    // 0x1421921cf: mov r9, rsi
    r9 = v5171;

    // 0x1421921f4: mov rdx, qword ptr [rbp - 8]
    rdx = v2794;

    // 0x142192205: add rdx, r10
    rdx = v4474;

    // 0x142192231: mov r13, r15
    r13 = v3541;

    // 0x142192234: xor r13, r8
    r13 = v5290;

    // 0x14219223b: mov rcx, r13
    rcx = v5301;

    // 0x142192242: mov r9, r13
    r9 = v5301;

    // 0x142192256: mov r12, qword ptr [rbp - 0x30]
    r12 = v3522;

    // 0x14219225a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3615;

    // 0x142192283: mov r11, r8
    r11 = v5389;

    // 0x142192290: xor r15, r9
    r15 = v5393;

    // 0x142192297: mov rcx, r15
    rcx = v5402;

    // 0x14219229e: mov r8, r15
    r8 = v5402;

    // 0x1421922b8: mov rax, r8
    rax = v5451;

    // 0x1421922be: sub rax, qword ptr [rbp - 0x70]
    rax = v5460;

    // 0x1421922c2: sub rax, rdi
    rax = v5468;

    // 0x1421922c5: sub rax, rsi
    rax = v5476;

    // 0x1421922d9: add rdx, rsi
    rdx = v5502;

    // 0x1421922f1: add rax, rcx
    rax = v5520;

    // 0x1421922f8: mov rax, qword ptr [rbp - 0x60]
    rax = v4395;

    // 0x1421922fc: or rax, qword ptr [rbp - 0x68]
    rax = v4228;

    // 0x142192300: mov rdi, rax
    rdi = v5564;

    // 0x142192303: mov rsi, rax
    rsi = v5564;

    // 0x14219230a: mov rax, qword ptr [rbp - 0x78]
    rax = v4778;

    // 0x14219230e: imul rdi, rax
    rdi = v5586;

    // 0x14219231c: imul rdx, rdi
    rdx = t53;

    // 0x14219232a: imul rcx, rdi
    rcx = t54;

    // 0x14219232e: add rdx, rax
    rdx = t55;

    // 0x142192331: mov rdi, rcx
    rdi = v5600;

    // 0x142192334: sub rdi, rax
    rdi = t56;

    // 0x142192337: add rdi, qword ptr [rbp - 0x20]
    rdi = t57;

    // 0x14219233b: mov rax, qword ptr [rbp - 0x50]
    rax = v4688;

    // 0x142192343: add rdx, rdi
    rdx = v5604;

    // 0x142192346: sub rcx, rdi
    rcx = v5600;

    // 0x142192349: mov rdi, r11
    rdi = v5433;

    // 0x14219234c: or rdi, qword ptr [rbp - 0x10]
    rdi = v5264;

    // 0x142192350: or rdi, qword ptr [rbp - 0x18]
    rdi = v4914;

    // 0x142192358: mov r11, rdi
    r11 = v5661;

    // 0x14219235f: add rcx, rdx
    rcx = v5636;

    // 0x142192362: mov rdx, rsi
    rdx = v5573;

    // 0x142192365: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4791;

    // 0x142192369: imul rdx, rdi
    rdx = v5695;

    // 0x142192377: imul r9, rdx
    r9 = t58;

    // 0x14219237b: add r9, rdi
    r9 = t59;

    // 0x14219237e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3830;

    // 0x142192382: sub rsi, rdi
    rsi = t60;

    // 0x14219238f: imul r10, rdx
    r10 = t61;

    // 0x142192393: add rsi, r10
    rsi = t62;

    // 0x14219239a: add r9, rsi
    r9 = v5707;

    // 0x14219239d: sub r10, rsi
    r10 = v5727;

    // 0x1421923a4: add r10, r9
    r10 = v5743;

    // 0x1421923a7: mov rax, qword ptr [rbp - 8]
    rax = v2794;

    // 0x1421923b6: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3258;

    // 0x1421923bd: and r13d, 0x30ca730c
    r13 = t63;

    // 0x1421923cf: setb r9b
    r9 = t64;

    // 0x1421923d3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v3189;

    // 0x1421923da: add r14d, r9d
    r14 = t65;

    // 0x1421923e3: lea r11d, [r14 + r15]
    r11 = t66;

    // 0x1421923e7: mov ebx, r11d
    rbx = t66;

    // 0x1421923ef: and ebx, edi
    rbx = t67;

    // 0x1421923f1: sub r11d, r13d
    r11 = t68;

    // 0x1421923f4: mov esi, dword ptr [rbp - 0x44]
    rsi = t69;

    // 0x1421923f7: sub r11d, esi
    r11 = t70;

    // 0x1421923fa: and edi, r11d
    rdi = t71;

    // 0x1421923fd: shl r11, 0x1e
    r11 = t72;

    // 0x142192401: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3087;

    // 0x142192408: or rdx, r11
    rdx = t73;

    // 0x14219240b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2792;

    // 0x142192412: mov r11, r12
    r11 = v5905;

    // 0x142192415: shr r11, 0x3c
    r11 = t74;

    // 0x142192419: shr r12, 0x3b
    r12 = t75;

    // 0x14219241d: and r12b, 0xa
    r12 = t76;

    // 0x142192424: setb r15b
    r15 = t77;

    // 0x14219242f: sete al
    rax = t78;

    // 0x142192432: and r9b, al
    r9 = t79;

    // 0x142192435: or r9b, r15b
    r9 = t80;

    // 0x14219243a: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x142192441: mov r15, qword ptr [rbp - 0x28]
    r15 = v5543;

    // 0x14219244c: seta al
    rax = t81;

    // 0x142192453: or r13d, esi
    r13 = t82;

    // 0x142192456: neg r13d
    r13 = t83;

    // 0x142192460: sete cl
    rcx = t84;

    // 0x142192463: and sil, cl
    rsi = t85;

    // 0x142192466: or sil, al
    rsi = t86;

    // 0x142192469: or sil, r12b
    rsi = t87;

    // 0x14219246c: add r9b, r11b
    r9 = t88;

    // 0x14219246f: sub r9b, sil
    r9 = t89;

    // 0x14219247c: and rdx, rax
    rdx = t90;

    // 0x14219247f: add r9b, 5
    r9 = t91;

    // 0x142192483: movzx eax, r9b
    rax = t92;

    // 0x142192487: shl rax, 0x3c
    rax = t93;

    // 0x14219248b: or rdx, rax
    rdx = t94;

    // 0x14219248e: mov al, byte ptr [rbp - 0x38]
    rax = t95;

    // 0x142192491: not al
    rax = t96;

    // 0x142192493: mov rcx, qword ptr [rbp - 8]
    rcx = v5784;

    // 0x142192497: shr rdx, cl
    rdx = t97;

    // 0x14219249a: mov r10, rdx
    r10 = v6114;

    // 0x1421924a3: mov r12, qword ptr [rbp - 0x30]
    r12 = v5433;

    // 0x1421924a7: or rax, r12
    rax = v6132;

    // 0x1421924aa: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2890;

    // 0x1421924b1: mov r14, qword ptr [rbp - 0x10]
    r14 = v5264;

    // 0x1421924b5: or rcx, r14
    rcx = v6141;

    // 0x1421924b8: mov r11, qword ptr [rbp - 0x18]
    r11 = v4914;

    // 0x1421924bc: or rcx, r11
    rcx = v6145;

    // 0x1421924bf: or rcx, rax
    rcx = v6154;

    // 0x1421924c2: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4804;

    // 0x1421924c9: sub rdx, r10
    rdx = t98;

    // 0x1421924cc: imul rdx, rcx
    rdx = v6170;

    // 0x1421924d0: mov r9, rcx
    r9 = v6161;

    // 0x1421924d3: add rdx, r10
    rdx = t99;

    // 0x1421924e7: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t100;

    // 0x1421924ef: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2833;

    // 0x1421924f6: or rdx, rax
    rdx = v6209;

    // 0x1421924f9: imul rdx, qword ptr [rbp - 0xc8]
    rdx = v3863;

    // 0x142192501: add rdx, rcx
    rdx = t101;

    // 0x14219250b: mov rax, qword ptr [rbp - 0x98]
    rax = v4830;

    // 0x142192512: sub rax, r10
    rax = t102;

    // 0x142192515: imul rax, r9
    rax = v6243;

    // 0x142192519: add rax, r10
    rax = t103;

    // 0x14219252d: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3998;

    // 0x142192542: add rcx, rdx
    rcx = v6282;

    // 0x142192545: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5564;

    // 0x142192549: imul rcx, rsi
    rcx = v6284;

    // 0x14219254d: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4843;

    // 0x142192554: imul rsi, r9
    rsi = v6298;

    // 0x142192562: imul rax, rsi
    rax = t104;

    // 0x142192566: add rax, r9
    rax = t105;

    // 0x142192569: mov r10, qword ptr [rbp - 0xb0]
    r10 = v4817;

    // 0x142192570: sub r10, r9
    r10 = t106;

    // 0x14219257d: imul r9, rsi
    r9 = t107;

    // 0x142192581: add r10, r9
    r10 = t108;

    // 0x142192584: mov r13, qword ptr [rbp - 0x50]
    r13 = v4688;

    // 0x14219258c: add rax, r10
    rax = v6310;

    // 0x14219258f: sub r9, r10
    r9 = v6330;

    // 0x142192597: add r9, rax
    r9 = v6348;

    // 0x1421925b6: mov r9, rdi
    r9 = v6276;

    // 0x1421925c3: sub rsi, rax
    rsi = v6403;

    // 0x1421925c6: imul rsi, qword ptr [rbp - 0x68]
    rsi = v6405;

    // 0x1421925cb: add rsi, rax
    rsi = v6413;

    // 0x1421925ce: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4424;

    // 0x1421925ea: add rax, rsi
    rax = v6417;

    // 0x1421925ed: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4985;

    // 0x142192604: mov r10, r11
    r10 = v6152;

    // 0x14219260e: add rax, rsi
    rax = v6449;

    // 0x142192611: sub r8, rsi
    r8 = v6483;

    // 0x142192625: sub r8, rsi
    r8 = v6499;

    // 0x142192639: add rax, rsi
    rax = v6539;

    // 0x14219264d: add rsi, rdi
    rsi = v6557;

    // 0x142192679: sub rdx, rdi
    rdx = v6594;

    // 0x14219268d: sub rdx, rax
    rdx = v6616;

    // 0x1421926a1: sub rdx, r8
    rdx = v6638;

    // 0x1421926b5: add rsi, qword ptr [rbp - 0x108]
    rsi = v3592;

    // 0x1421926bf: add rsi, rdi
    rsi = v6690;

    // 0x1421926c2: add rsi, rax
    rsi = v6698;

    // 0x1421926c5: add rsi, r8
    rsi = v6706;

    // 0x1421926c8: add rsi, r9
    rsi = v6714;

    // 0x1421926db: mov r12, rbx
    r12 = v5971;

    // 0x1421926e5: pop rbp
    rbp = v2057;

    // 0x141cd4b57: mov rbp, rsp
    rbp = v6763;

    // 0x141cd4b61: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141cd4b69: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141cd4b78: mov rbx, qword ptr [r12 + 0x198]
    rbx = v6569;

    // 0x141cd4b80: mov r9, r12
    r9 = v6748;

    // 0x141cd4bc2: mov r8, rcx
    r8 = v6871;

    // 0x141cd4bf2: add r13, rcx
    r13 = v6940;

    // 0x141cd4c4b: mov r11, rdi
    r11 = v6787;

    // 0x141cd4c4e: xor r11, rdx
    r11 = v7046;

    // 0x141cd4c55: mov rcx, r11
    rcx = v7057;

    // 0x141cd4c5c: mov rax, r11
    rax = v7057;

    // 0x141cd4c73: mov r15, rdi
    r15 = v6787;

    // 0x141cd4c76: xor r15, r11
    r15 = v7093;

    // 0x141cd4c7d: mov rcx, r15
    rcx = v7104;

    // 0x141cd4c84: mov rsi, r15
    rsi = v7104;

    // 0x141cd4cbe: mov r15, rdi
    r15 = v6787;

    // 0x141cd4cc1: xor r15, rax
    r15 = v7184;

    // 0x141cd4cc8: mov rcx, r15
    rcx = v7195;

    // 0x141cd4ccf: mov rdx, r15
    rdx = v7195;

    // 0x141cd4ce3: mov r8, rsi
    r8 = v7144;

    // 0x141cd4d0c: mov rax, rdi
    rax = v6787;

    // 0x141cd4d0f: xor rax, rsi
    rax = v7284;

    // 0x141cd4d16: mov rcx, rax
    rcx = v7295;

    // 0x141cd4d1d: mov rdx, rax
    rdx = v7295;

    // 0x141cd4d4d: mov r8, qword ptr [r9 + 0x158]
    r8 = v6255;

    // 0x141cd4d5e: mov rsi, r8
    rsi = v7381;

    // 0x141cd4d61: xor rsi, rdx
    rsi = t109;

    // 0x141cd4d64: imul rsi, rdx
    rsi = t110;

    // 0x141cd4d68: mov rcx, rsi
    rcx = v7394;

    // 0x141cd4d6b: shr rcx, 0x3c
    rcx = t111;

    // 0x141cd4d6f: mov r9, rsi
    r9 = v7394;

    // 0x141cd4d72: shr r9, 0x20
    r9 = t112;

    // 0x141cd4d76: shr r9, cl
    r9 = t113;

    // 0x141cd4d79: xor r9, rsi
    r9 = t114;

    // 0x141cd4d7c: imul r9, rdx
    r9 = t115;

    // 0x141cd4d8a: mov rax, r8
    rax = v7381;

    // 0x141cd4d8d: xor rax, rdx
    rax = t116;

    // 0x141cd4d90: imul rax, rdx
    rax = t117;

    // 0x141cd4d94: mov rcx, rax
    rcx = v7445;

    // 0x141cd4d97: shr rcx, 0x3c
    rcx = t118;

    // 0x141cd4d9b: mov rsi, rax
    rsi = v7445;

    // 0x141cd4d9e: shr rsi, 0x20
    rsi = t119;

    // 0x141cd4da2: shr rsi, cl
    rsi = t120;

    // 0x141cd4da5: xor rsi, rax
    rsi = t121;

    // 0x141cd4da8: imul rsi, rdx
    rsi = t122;

    // 0x141cd4db9: xor rsi, r9
    rsi = t123;

    // 0x141cd4dcb: sete bl
    rbx = t124;

    // 0x141cd4ddf: mov rax, r8
    rax = v7381;

    // 0x141cd4de9: xor rax, rdx
    rax = t125;

    // 0x141cd4dec: imul rax, rdx
    rax = t126;

    // 0x141cd4df0: mov rcx, rax
    rcx = v7564;

    // 0x141cd4df3: shr rcx, 0x3c
    rcx = t127;

    // 0x141cd4df7: mov rsi, rax
    rsi = v7564;

    // 0x141cd4dfa: shr rsi, 0x20
    rsi = t128;

    // 0x141cd4dfe: shr rsi, cl
    rsi = t129;

    // 0x141cd4e01: xor rsi, rax
    rsi = t130;

    // 0x141cd4e04: imul rsi, rdx
    rsi = t131;

    // 0x141cd4e08: xor rsi, r9
    rsi = t132;

    // 0x141cd4e1c: sete al
    rax = t133;

    // 0x141cd4e2c: xor r8, r11
    r8 = t134;

    // 0x141cd4e2f: imul r8, r11
    r8 = t135;

    // 0x141cd4e33: mov rcx, r8
    rcx = v7647;

    // 0x141cd4e36: shr rcx, 0x3c
    rcx = t136;

    // 0x141cd4e3a: mov rsi, r8
    rsi = v7647;

    // 0x141cd4e3d: shr rsi, 0x20
    rsi = t137;

    // 0x141cd4e41: shr rsi, cl
    rsi = t138;

    // 0x141cd4e44: xor rsi, r8
    rsi = t139;

    // 0x141cd4e47: imul rsi, r11
    rsi = t140;

    // 0x141cd4e4b: mov ecx, ebx
    rcx = t141;

    // 0x141cd4e4d: and cl, al
    rcx = t142;

    // 0x141cd4e4f: and cl, r10b
    rcx = t143;

    // 0x141cd4e52: xor rsi, r9
    rsi = t144;

    // 0x141cd4e64: sete dl
    rdx = t145;

    // 0x141cd4e6a: or r12, qword ptr [rbp - 0x28]
    r12 = v7182;

    // 0x141cd4e71: or rdi, r15
    rdi = v7379;

    // 0x141cd4e8b: mov rdx, rax
    rdx = v7760;

    // 0x141cd4e8e: or rdx, rcx
    rdx = v7778;

    // 0x141cd4e98: or rdi, rdx
    rdi = v7751;

    // 0x141cd4ea5: imul rax, rdi
    rax = v7818;

    // 0x141cd4eb6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6748;

    // 0x141cd4ebd: imul rcx, qword ptr [rdx + 0xe8]
    rcx = v6184;

    // 0x141cd4ecc: mov rax, qword ptr [rdx]
    rax = v5973;

    // 0x141cd4ed6: mov rax, qword ptr [rdx + 8]
    rax = v5685;

    // 0x141cd4ede: mov rax, qword ptr [rdx + 0x30]
    rax = v5763;

    // 0x141cd4eed: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x141cd4ef8: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x141cd4f03: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x141cd4f11: mov rax, qword ptr [rdx + 0xf8]
    rax = v2053;

    // 0x141cd4f1f: mov rax, qword ptr [rdx + 0x120]
    rax = v6222;

    // 0x141cd4f2a: mov rax, qword ptr [rdx + 0x150]
    rax = v2403;

    // 0x141cd4f54: mov rax, qword ptr [rdx + 0x170]
    rax = v6368;

    // 0x141cd4f6c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6967;

    // 0x141cd4f7e: mov r14, qword ptr [rbp - 0x40]
    r14 = v6800;

    // 0x141cd4f85: mov r13, qword ptr [rbp - 0x20]
    r13 = v6899;

    // 0x141cd4f89: mov rcx, r13
    rcx = v8035;

    // 0x141cd4f9c: mov r12, qword ptr [rbp - 0x10]
    r12 = v6871;

    // 0x141cd4fa4: mov r10, qword ptr [rbp - 0x18]
    r10 = v6785;

    // 0x141cd4fab: add rax, rdx
    rax = v8065;

    // 0x141cd4fd0: mov rcx, r13
    rcx = v8035;

    // 0x141cd4fea: add rax, rdx
    rax = v8129;

    // 0x141cd500f: mov rcx, r13
    rcx = v8035;

    // 0x141cd5029: add rax, rdx
    rax = v8193;

    // 0x141cd504e: mov rcx, r13
    rcx = v8035;

    // 0x141cd5068: add rax, rdx
    rax = v8257;

    // 0x141cd50ab: mov r11, r9
    r11 = v7890;

    // 0x141cd50d5: mov rcx, r13
    rcx = v8035;

    // 0x141cd50db: sub rcx, rsi
    rcx = v8377;

    // 0x141cd50ee: add rdx, rsi
    rdx = v8403;

    // 0x141cd50f5: add rdx, rdi
    rdx = v8411;

    // 0x141cd50f8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6841;

    // 0x141cd5102: mov rbx, r8
    rbx = v8315;

    // 0x141cd5108: mov r15, rcx
    r15 = v8442;

    // 0x141cd510b: imul r15, rax
    r15 = v8290;

    // 0x141cd513d: mov rsi, r13
    rsi = v8035;

    // 0x141cd5150: imul rdi, rcx
    rdi = v8499;

    // 0x141cd5199: mov rsi, r13
    rsi = v8035;

    // 0x141cd519f: sub rsi, rdi
    rsi = v8590;

    // 0x141cd51b2: add rdx, rdi
    rdx = v8616;

    // 0x141cd51b9: add rdx, r8
    rdx = v8624;

    // 0x141cd51de: mov rsi, r13
    rsi = v8035;

    // 0x141cd51f1: imul rdi, rcx
    rdi = v8680;

    // 0x141cd523a: mov rsi, r13
    rsi = v8035;

    // 0x141cd5240: sub rsi, rdi
    rsi = v8771;

    // 0x141cd5253: add rdx, rdi
    rdx = v8797;

    // 0x141cd525a: add rdx, r8
    rdx = v8805;

    // 0x141cd527f: mov rsi, rax
    rsi = v8290;

    // 0x141cd5292: imul rdi, rcx
    rdi = v8861;

    // 0x141cd52b7: mov rsi, r13
    rsi = v8035;

    // 0x141cd52ca: imul rdi, rcx
    rdi = v8914;

    // 0x141cd52ef: mov rsi, rax
    rsi = v8290;

    // 0x141cd5302: imul rdi, rcx
    rdi = v8984;

    // 0x141cd5328: mov rsi, r13
    rsi = v8035;

    // 0x141cd533b: imul rdi, rcx
    rdi = v9037;

    // 0x141cd5392: mov r8, qword ptr [rbp - 0x88]
    r8 = v7892;

    // 0x141cd5399: add r8, rsi
    r8 = t146;

    // 0x141cd539c: sub r8, r10
    r8 = t147;

    // 0x141cd539f: sub r8, rdi
    r8 = v9154;

    // 0x141cd53a5: sub rsi, rdi
    rsi = v9170;

    // 0x141cd53ab: add rdx, rdi
    rdx = v9186;

    // 0x141cd53b6: sub rsi, r8
    rsi = v9178;

    // 0x141cd53b9: add rdx, r8
    rdx = v9194;

    // 0x141cd53bc: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7044;

    // 0x141cd53c7: add rdx, rsi
    rdx = v9225;

    // 0x141cd53dc: mov rdx, r10
    rdx = v8063;

    // 0x141cd541a: sub rsi, rdi
    rsi = v9310;

    // 0x141cd542e: add rdx, rdi
    rdx = v9318;

    // 0x141cd5431: lea rsi, [rdx + rbp]
    rsi = v6775;

    // 0x141cd5464: imul rsi, rcx
    rsi = v9404;

    // 0x141cd54c6: imul rax, rcx
    rax = v9518;

    // 0x141cd54d7: mov rax, qword ptr [rbp - 0x80]
    rax = v7905;

    // 0x141cd54db: mov rdi, rax
    rdi = v9540;

    // 0x141cd54de: xor rdi, rdx
    rdi = t148;

    // 0x141cd54e1: imul rdi, rdx
    rdi = t149;

    // 0x141cd54e5: mov rcx, rdi
    rcx = v9551;

    // 0x141cd54e8: shr rcx, 0x3c
    rcx = t150;

    // 0x141cd54ec: mov rsi, rdi
    rsi = v9551;

    // 0x141cd54ef: shr rsi, 0x20
    rsi = t151;

    // 0x141cd54f3: shr rsi, cl
    rsi = t152;

    // 0x141cd5500: mov r9, rax
    r9 = v9540;

    // 0x141cd5503: mov r11, rax
    r11 = v9540;

    // 0x141cd5506: xor r9, r8
    r9 = t153;

    // 0x141cd5509: imul r9, r8
    r9 = t154;

    // 0x141cd550d: mov rcx, r9
    rcx = v9593;

    // 0x141cd5510: shr rcx, 0x3c
    rcx = t155;

    // 0x141cd5514: mov rax, r9
    rax = v9593;

    // 0x141cd5517: shr rax, 0x20
    rax = t156;

    // 0x141cd551b: shr rax, cl
    rax = t157;

    // 0x141cd551e: xor rsi, rdi
    rsi = t158;

    // 0x141cd5521: imul rsi, rdx
    rsi = t159;

    // 0x141cd5525: xor rax, r9
    rax = t160;

    // 0x141cd5528: imul rax, r8
    rax = t161;

    // 0x141cd552c: xor rsi, rax
    rsi = t162;

    // 0x141cd5539: add rdx, rsi
    rdx = t163;

    // 0x141cd5546: mov rdi, r11
    rdi = v9584;

    // 0x141cd5549: xor rdi, rsi
    rdi = t164;

    // 0x141cd554c: imul rdi, rsi
    rdi = t165;

    // 0x141cd5550: mov rcx, rdi
    rcx = v9672;

    // 0x141cd5553: shr rcx, 0x3c
    rcx = t166;

    // 0x141cd5557: mov r8, rdi
    r8 = v9672;

    // 0x141cd555a: shr r8, 0x20
    r8 = t167;

    // 0x141cd555e: shr r8, cl
    r8 = t168;

    // 0x141cd5561: xor r8, rdi
    r8 = t169;

    // 0x141cd5564: imul r8, rsi
    r8 = t170;

    // 0x141cd5568: xor r8, rax
    r8 = t171;

    // 0x141cd5575: xor rdi, r8
    rdi = t172;

    // 0x141cd5582: mov r8, r11
    r8 = v9584;

    // 0x141cd5585: xor r8, rsi
    r8 = t173;

    // 0x141cd5588: imul r8, rsi
    r8 = t174;

    // 0x141cd558c: mov rcx, r8
    rcx = v9739;

    // 0x141cd558f: shr rcx, 0x3c
    rcx = t175;

    // 0x141cd5593: mov r9, r8
    r9 = v9739;

    // 0x141cd5596: shr r9, 0x20
    r9 = t176;

    // 0x141cd559a: shr r9, cl
    r9 = t177;

    // 0x141cd559d: xor r9, r8
    r9 = t178;

    // 0x141cd55a0: imul r9, rsi
    r9 = t179;

    // 0x141cd55a4: xor r9, rax
    r9 = t180;

    // 0x141cd55b1: xor rcx, r9
    rcx = t181;

    // 0x141cd55b6: or rcx, rdi
    rcx = t182;

    // 0x141cd55b9: sete sil
    rsi = t183;

    // 0x141cd55c7: mov r8, r11
    r8 = v9584;

    // 0x141cd55ca: xor r8, rdi
    r8 = t184;

    // 0x141cd55cd: imul r8, rdi
    r8 = t185;

    // 0x141cd55d1: mov rcx, r8
    rcx = v9822;

    // 0x141cd55d4: shr rcx, 0x3c
    rcx = t186;

    // 0x141cd55d8: mov r11, r8
    r11 = v9822;

    // 0x141cd55db: shr r11, 0x20
    r11 = t187;

    // 0x141cd55df: shr r11, cl
    r11 = t188;

    // 0x141cd55e2: xor r11, r8
    r11 = t189;

    // 0x141cd55e5: imul r11, rdi
    r11 = t190;

    // 0x141cd55e9: xor r11, rax
    r11 = t191;

    // 0x141cd55fc: sete r9b
    r9 = t192;

    // 0x141cd5600: and r9d, esi
    r9 = t193;

    // 0x141cd560d: mov rdi, rbx
    rdi = v9462;

    // 0x141cd5610: xor rdi, rax
    rdi = v9896;

    // 0x141cd5617: mov rcx, rdi
    rcx = v9907;

    // 0x141cd561e: mov rsi, rdi
    rsi = v9907;

    // 0x141cd5628: imul r9, rdx
    r9 = t194;

    // 0x141cd563d: mov rdx, rbx
    rdx = v9462;

    // 0x141cd5640: xor rdx, rax
    rdx = v9951;

    // 0x141cd5647: mov rcx, rdx
    rcx = v9962;

    // 0x141cd564e: mov rdi, rdx
    rdi = v9962;

    // 0x141cd5679: mov r8, rbx
    r8 = v9462;

    // 0x141cd5683: xor r8, rdi
    r8 = v10018;

    // 0x141cd568a: mov rcx, r8
    rcx = v10040;

    // 0x141cd5691: mov rdx, r8
    rdx = v10040;

    // 0x141cd56af: mov r8, rbx
    r8 = v9462;

    // 0x141cd56b2: xor r8, rdi
    r8 = v10087;

    // 0x141cd56b9: mov rcx, r8
    rcx = v10098;

    // 0x141cd56c0: mov r11, r8
    r11 = v10098;

    // 0x141cd56fb: sub r8, r9
    r8 = t195;

    // 0x141cd56fe: add r8, 0x5fd1e
    r8 = t196;

    // 0x141cd5728: mov rsi, rdx
    rsi = v10204;

    // 0x141cd5732: mov rcx, rsi
    rcx = v10219;

    // 0x141cd5739: mov rdi, rsi
    rdi = v10219;

    // 0x141cd5754: mov rsi, rdx
    rsi = v10204;

    // 0x141cd575e: mov rcx, rsi
    rcx = v10270;

    // 0x141cd5765: mov r10, rsi
    r10 = v10270;

    // 0x141cd57a7: mov r10, rdx
    r10 = v10204;

    // 0x141cd57b1: mov rcx, r10
    rcx = v10379;

    // 0x141cd57b8: mov rbx, r10
    rbx = v10379;

    // 0x141cd57f6: mov r10, rdx
    r10 = v10204;

    // 0x141cd5800: mov rcx, r10
    rcx = v10475;

    // 0x141cd5807: mov rbx, r10
    rbx = v10475;

    // 0x141cd583d: mov r10, rcx
    r10 = v10566;

    // 0x141cd5851: mov rcx, rdx
    rcx = v10579;

    // 0x141cd5858: mov rsi, rdx
    rsi = v10579;

    // 0x141cd587e: mov rax, qword ptr [rbp - 0xd0]
    rax = v7851;

    // 0x141cd5885: lea r13, [r9 + rax]
    r13 = t197;

    // 0x141cd5890: add r9, r8
    r9 = v9936;

    // 0x141cd5893: mov rax, rsi
    rax = v10639;

    // 0x141cd5896: sub rax, r9
    rax = t198;

    // 0x141cd58a3: add rdi, rax
    rdi = t199;

    // 0x141cd58aa: mov r12, r14
    r12 = v8026;

    // 0x141cd58b0: mov r10, qword ptr [rbp - 0x78]
    r10 = v8440;

    // 0x141cd58bb: add r9, rdi
    r9 = v10672;

    // 0x141cd58c8: sub rbx, r9
    rbx = t200;

    // 0x141cd58cf: mov rax, qword ptr [rbp - 0x60]
    rax = v7264;

    // 0x141cd58e5: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6787;

    // 0x141cd58ec: xor r14, rax
    r14 = v10761;

    // 0x141cd58f3: mov rcx, r14
    rcx = v10772;

    // 0x141cd58fa: mov rdx, r14
    rdx = v10772;

    // 0x141cd5913: mov rcx, rdx
    rcx = v10812;

    // 0x141cd5916: sub rcx, r9
    rcx = t201;

    // 0x141cd5919: sub rcx, rbx
    rcx = v10832;

    // 0x141cd5926: add rax, rcx
    rax = t202;

    // 0x141cd5930: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7366;

    // 0x141cd5944: mov r14, qword ptr [rbp - 0xe0]
    r14 = v7381;

    // 0x141cd594b: xor r14, r10
    r14 = t203;

    // 0x141cd594e: imul r14, r10
    r14 = t204;

    // 0x141cd5952: mov rcx, r14
    rcx = v10898;

    // 0x141cd5955: shr rcx, 0x3c
    rcx = t205;

    // 0x141cd5959: mov r15, r14
    r15 = v10898;

    // 0x141cd595c: shr r15, 0x20
    r15 = t206;

    // 0x141cd5960: shr r15, cl
    r15 = t207;

    // 0x141cd5975: sub rsi, r9
    rsi = t208;

    // 0x141cd5978: sub rsi, rdx
    rsi = v10935;

    // 0x141cd597b: xor r15, r14
    r15 = t209;

    // 0x141cd597e: imul r15, r10
    r15 = t210;

    // 0x141cd5982: xor r15, qword ptr [rbp - 0x58]
    r15 = t211;

    // 0x141cd598a: mov rcx, r15
    rcx = v10962;

    // 0x141cd598d: sub rcx, r9
    rcx = t212;

    // 0x141cd5990: sub rcx, rbx
    rcx = v10982;

    // 0x141cd5993: sub rcx, rax
    rcx = v10990;

    // 0x141cd5996: mov r10, qword ptr [rbp - 0x90]
    r10 = v7778;

    // 0x141cd59a1: sub rcx, rsi
    rcx = v10998;

    // 0x141cd59ae: add rax, rcx
    rax = t213;

    // 0x141cd59b1: add r8, r13
    r8 = v10659;

    // 0x141cd59b4: add r8, rdi
    r8 = v11030;

    // 0x141cd59b7: add r8, rdx
    r8 = v11038;

    // 0x141cd59ba: add r8, rsi
    r8 = v11046;

    // 0x141cd59c7: add r11, r8
    r11 = t214;

    // 0x141cd59ca: mov r14, qword ptr [rbp - 0x98]
    r14 = v7760;

    // 0x141cd59d5: add r11, rax
    r11 = v11064;

    // 0x141cd59ea: mov r15, qword ptr [rbp - 0x50]
    r15 = v7864;

    // 0x141cd59ee: imul rcx, r15
    rcx = t215;

    // 0x141cd59f2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10610;

    // 0x141cd59f6: or rdx, qword ptr [rbp - 0x20]
    rdx = v10310;

    // 0x141cd5a0c: mov rsi, rdx
    rsi = v11127;

    // 0x141cd5a13: add rsi, rcx
    rsi = v11103;

    // 0x141cd5a1e: imul rax, r15
    rax = t216;

    // 0x141cd5a2f: add rdi, rax
    rdi = t217;

    // 0x141cd5a3c: add rcx, rdi
    rcx = t218;

    // 0x141cd5a49: add r9, rax
    r9 = t219;

    // 0x141cd5a56: imul rax, r15
    rax = t220;

    // 0x141cd5a5a: imul r15, r8
    r15 = t221;

    // 0x141cd5a5e: add rcx, rdx
    rcx = v11176;

    // 0x141cd5a61: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10710;

    // 0x141cd5a69: sub rdx, rcx
    rdx = v11147;

    // 0x141cd5a6c: add r9, rdx
    r9 = v11186;

    // 0x141cd5a6f: add rax, rdx
    rax = v11196;

    // 0x141cd5a72: add r15, rdx
    r15 = v11200;

    // 0x141cd5a75: add rcx, rsi
    rcx = v11139;

    // 0x141cd5a78: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10869;

    // 0x141cd5a80: sub rax, r9
    rax = v11234;

    // 0x141cd5a83: sub r15, r9
    r15 = v11242;

    // 0x141cd5a86: add rcx, r9
    rcx = v11250;

    // 0x141cd5a8d: mov r9, r10
    r9 = v11006;

    // 0x141cd5a90: sub r15, rax
    r15 = v11272;

    // 0x141cd5a93: add rcx, rax
    rcx = v11280;

    // 0x141cd5a9a: mov r10, r14
    r10 = v11072;

    // 0x141cd5a9d: add rcx, r15
    rcx = v11302;

    // 0x141cd5aa0: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6748;

    // 0x141cd5abe: mov rcx, qword ptr [rbp - 0x138]
    rcx = v7877;

    // 0x141cd5ac5: imul r8, rcx
    r8 = t222;

    // 0x141cd5ac9: mov rax, rdx
    rax = v11258;

    // 0x141cd5acc: or rax, rdi
    rax = v11212;

    // 0x141cd5acf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11109;

    // 0x141cd5ad3: or rdx, rax
    rdx = v11360;

    // 0x141cd5ad6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7944;

    // 0x141cd5ada: mov ebx, esi
    rbx = t223;

    // 0x141cd5adc: sub rsi, qword ptr [rbp - 0xc0]
    rsi = v11376;

    // 0x141cd5af9: mov rdi, rdx
    rdi = v11404;

    // 0x141cd5b00: add rdi, r8
    rdi = v11354;

    // 0x141cd5b11: imul r8, rcx
    r8 = t224;

    // 0x141cd5b15: imul rcx, rsi
    rcx = t225;

    // 0x141cd5b19: add r8, rdx
    r8 = v11430;

    // 0x141cd5b1c: add rcx, rdx
    rcx = v11434;

    // 0x141cd5b1f: mov r14, r9
    r14 = v11292;

    // 0x141cd5b26: add rdi, r8
    rdi = v11416;

    // 0x141cd5b29: sub rcx, r8
    rcx = v11446;

    // 0x141cd5b30: add rcx, rdi
    rcx = v11460;

    // 0x141cd5b42: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6800;

    // 0x141cd5b49: mov rdi, qword ptr [rbp - 0x148]
    rdi = v8465;

    // 0x141cd5b50: sub rdx, rdi
    rdx = v11503;

    // 0x141cd5b60: mov r13, qword ptr [rbp - 0x20]
    r13 = v10310;

    // 0x141cd5b68: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v7890;

    // 0x141cd5b6f: sub rdx, rdi
    rdx = v11536;

    // 0x141cd5b72: add rdi, rsi
    rdi = v11532;

    // 0x141cd5b75: sub rdx, rsi
    rdx = v11538;

    // 0x141cd5b78: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7793;

    // 0x141cd5b7f: mov r11, rax
    r11 = v11360;

    // 0x141cd5b86: or rsi, rax
    rsi = v11360;

    // 0x141cd5b89: mov r9, qword ptr [rbp - 0x18]
    r9 = v10610;

    // 0x141cd5b8d: or rsi, r9
    rsi = v11584;

    // 0x141cd5b94: add rdx, rdi
    rdx = v11546;

    // 0x141cd5ba9: mov r15, qword ptr [rbp - 0x140]
    r15 = v8646;

    // 0x141cd5bb0: sub rdi, r15
    rdi = v11618;

    // 0x141cd5bc0: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7892;

    // 0x141cd5bc7: mov rax, qword ptr [rbp - 0xa8]
    rax = v8827;

    // 0x141cd5bce: sub rdi, rax
    rdi = v11645;

    // 0x141cd5bd5: mov rcx, qword ptr [rbp - 0x160]
    rcx = v7931;

    // 0x141cd5bdc: sub rcx, r15
    rcx = v11661;

    // 0x141cd5bdf: sub rcx, rdx
    rcx = v11663;

    // 0x141cd5be6: or rsi, r13
    rsi = v11530;

    // 0x141cd5bed: add rsi, rax
    rsi = v11647;

    // 0x141cd5bff: mov r8, qword ptr [rbp - 0x150]
    r8 = v8450;

    // 0x141cd5c06: imul rsi, r8
    rsi = v11713;

    // 0x141cd5c0a: mov rdi, qword ptr [rbp - 0x158]
    rdi = v8275;

    // 0x141cd5c11: sub rsi, rdi
    rsi = v11717;

    // 0x141cd5c18: add rsi, rdi
    rsi = v11721;

    // 0x141cd5c25: imul rdi, r8
    rdi = v11743;

    // 0x141cd5c29: sub rdi, rsi
    rdi = v11745;

    // 0x141cd5c30: mov rax, r9
    rax = v11584;

    // 0x141cd5c3d: mov r9, qword ptr [rbp - 0x80]
    r9 = v7905;

    // 0x141cd5c41: imul r8, r9
    r8 = t226;

    // 0x141cd5c45: sub r9, rsi
    r9 = v11765;

    // 0x141cd5c48: sub r8, rsi
    r8 = v11767;

    // 0x141cd5c4b: add rsi, rdi
    rsi = v11757;

    // 0x141cd5c4e: sub r9, rdi
    r9 = v11771;

    // 0x141cd5c51: sub r8, rdi
    r8 = v11779;

    // 0x141cd5c54: mov rdi, r9
    rdi = v11795;

    // 0x141cd5c5b: add rsi, rdi
    rsi = v11813;

    // 0x141cd5c5e: sub r8, rdi
    r8 = v11803;

    // 0x141cd5c61: sub r9, rdi
    r9 = v11795;

    // 0x141cd5c68: add rsi, r8
    rsi = v11841;

    // 0x141cd5c6b: sub r9, r8
    r9 = v11833;

    // 0x141cd5c6e: mov r11, r10
    r11 = v11314;

    // 0x141cd5c75: add r9, rsi
    r9 = v11845;

    // 0x141cd5c80: mov rsi, qword ptr [rbp - 0x168]
    rsi = v7836;

    // 0x141cd5c99: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6787;

    // 0x141cd5ca4: sub rdi, rbx
    rdi = t227;

    // 0x141cd5ca7: mov r8, r13
    r8 = v11530;

    // 0x141cd5cae: add rbx, r8
    rbx = v11379;

    // 0x141cd5cb1: mov r9, qword ptr [rbp - 0x38]
    r9 = v9249;

    // 0x141cd5cb5: sub r9, rbx
    r9 = t228;

    // 0x141cd5cbc: mov r10, rax
    r10 = v11761;

    // 0x141cd5cbf: add r8, r9
    r8 = v11939;

    // 0x141cd5cc2: sub rdi, r8
    rdi = v11907;

    // 0x141cd5cc5: sub rsi, rbx
    rsi = t228;

    // 0x141cd5cc8: lea rax, [rbx + r9]
    rax = v11921;

    // 0x141cd5ccc: sub rsi, r9
    rsi = v11961;

    // 0x141cd5ccf: mov r8, rdi
    r8 = v11953;

    // 0x141cd5cd2: mov r9, qword ptr [rbp - 0x10]
    r9 = v10710;

    // 0x141cd5cda: add rax, r8
    rax = v11969;

    // 0x141cd5cdd: sub rsi, r8
    rsi = v11971;

    // 0x141cd5ce0: sub rdi, r8
    rdi = v11953;

    // 0x141cd5ce3: mov r14, qword ptr [rbp - 0x48]
    r14 = v10869;

    // 0x141cd5ceb: add rax, rsi
    rax = v11987;

    // 0x141cd5cee: sub rdi, rsi
    rdi = v12003;

    // 0x141cd5cf1: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7793;

    // 0x141cd5cfc: add rdi, rax
    rdi = v12017;

    // 0x141cd5d07: add rcx, rdx
    rcx = v11657;

    // 0x141cd5d0a: add rcx, r15
    rcx = v11625;

    // 0x141cd5d1f: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6800;

    // 0x141cd5d26: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8147;

    // 0x141cd5d2d: sub rax, rdx
    rax = v12089;

    // 0x141cd5d30: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11389;

    // 0x141cd5d34: add rdx, rcx
    rdx = v12106;

    // 0x141cd5d37: sub rax, rcx
    rax = v12098;

    // 0x141cd5d4b: add rsi, rdx
    rsi = v12108;

    // 0x141cd5d60: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9462;

    // 0x141cd5d6b: mov rcx, qword ptr [rbp - 0x170]
    rcx = v8083;

    // 0x141cd5d72: sub rax, rcx
    rax = v12161;

    // 0x141cd5d79: add rax, rcx
    rax = v12165;

    // 0x141cd5d8a: sub rdx, rax
    rdx = v12189;

    // 0x141cd5d9b: mov rdi, qword ptr [rbp - 0x180]
    rdi = v7957;

    // 0x141cd5da2: imul rsi, rdi
    rsi = t229;

    // 0x141cd5da6: sub rdi, rax
    rdi = v12207;

    // 0x141cd5da9: sub rsi, rax
    rsi = v12209;

    // 0x141cd5dac: add rax, rdx
    rax = v12201;

    // 0x141cd5daf: sub rdi, rdx
    rdi = v12213;

    // 0x141cd5db2: sub rsi, rdx
    rsi = v12221;

    // 0x141cd5db5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11360;

    // 0x141cd5dbd: add rax, rcx
    rax = v12255;

    // 0x141cd5dc0: sub rsi, rcx
    rsi = v12245;

    // 0x141cd5dc3: sub rdi, rcx
    rdi = v12237;

    // 0x141cd5dc6: mov r13, qword ptr [rbp - 0x90]
    r13 = v7778;

    // 0x141cd5dd1: add rax, rsi
    rax = v12285;

    // 0x141cd5dd4: sub rdi, rsi
    rdi = v12275;

    // 0x141cd5ddb: add rdi, rax
    rdi = v12289;

    // 0x141cd5de6: mov rax, qword ptr [rbp - 0x178]
    rax = v8211;

    // 0x141cd5ded: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8827;

    // 0x141cd5df4: sub rsi, rax
    rsi = v12330;

    // 0x141cd5df7: mov r15, qword ptr [rbp - 0x30]
    r15 = v11109;

    // 0x141cd5dff: add rsi, rax
    rsi = v12328;

    // 0x141cd5e0c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7381;

    // 0x141cd5e13: imul rax, rcx
    rax = t230;

    // 0x141cd5e17: sub rcx, rsi
    rcx = v12356;

    // 0x141cd5e1a: mov rdx, rcx
    rdx = v12362;

    // 0x141cd5e21: sub rax, rsi
    rax = v12358;

    // 0x141cd5e24: sub rax, rdx
    rax = v12376;

    // 0x141cd5e2b: sub rcx, rdx
    rcx = v12362;

    // 0x141cd5e2e: sub rcx, rax
    rcx = v12396;

    // 0x141cd5e35: add rdx, rsi
    rdx = v12346;

    // 0x141cd5e38: add rdx, rax
    rdx = v12392;

    // 0x141cd5e3b: add rdx, rcx
    rdx = v12412;

    // 0x141cd5e48: mov rdi, qword ptr [rbp - 0x188]
    rdi = v7983;

    // 0x141cd5e4f: sub rdi, rcx
    rdi = v12444;

    // 0x141cd5e57: mov r9, qword ptr [rbp - 0x190]
    r9 = v7970;

    // 0x141cd5e6e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8440;

    // 0x141cd5e74: or rdx, qword ptr [rbp - 0xe8]
    rdx = v6841;

    // 0x141cd5e7b: mov rsi, rdx
    rsi = v12495;

    // 0x141cd5e7e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7044;

    // 0x141cd5e87: or rax, rsi
    rax = v12502;

    // 0x141cd5e8a: mov r10, qword ptr [rbp - 0x118]
    r10 = v10442;

    // 0x141cd5e98: mov esi, dword ptr [rbp - 0x6c]
    rsi = t231;

    // 0x141cd5e9b: and sil, byte ptr [rbp - 1]
    rsi = t232;

    // 0x141cd5ea5: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v7529;

    // 0x141cd5eae: or rax, r14
    rax = v12513;

    // 0x141cd5eb1: or rax, rsi
    rax = v12557;

    // 0x141cd5ebb: or rax, r10
    rax = v12571;

    // 0x141cd5ebe: mov rsi, r9
    rsi = v12458;

    // 0x141cd5ec1: imul rsi, rax
    rsi = v12585;

    // 0x141cd5ec8: add rdx, rsi
    rdx = v12587;

    // 0x141cd5ecb: add rax, rcx
    rax = v12442;

    // 0x141cd5eef: mov rdi, qword ptr [rbp - 0x198]
    rdi = v7996;

    // 0x141cd5ef6: imul rsi, rdi
    rsi = t233;

    // 0x141cd5f08: mov rcx, r15
    rcx = v12652;

    // 0x141cd5f0f: add rcx, rsi
    rcx = v12648;

    // 0x141cd5f16: imul rsi, rdi
    rsi = t234;

    // 0x141cd5f1a: add rsi, qword ptr [rbp - 0xb8]
    rsi = t235;

    // 0x141cd5f25: add rsi, r15
    rsi = v12678;

    // 0x141cd5f28: mov r8, r15
    r8 = v12686;

    // 0x141cd5f2b: mov r15, qword ptr [rbp - 0x10]
    r15 = v10710;

    // 0x141cd5f33: add rcx, rsi
    rcx = v12664;

    // 0x141cd5f36: sub r8, rsi
    r8 = v12698;

    // 0x141cd5f39: imul rax, rdi
    rax = t236;

    // 0x141cd5f47: imul rdx, rdi
    rdx = t237;

    // 0x141cd5f4b: add rax, r8
    rax = v12722;

    // 0x141cd5f4e: add rdx, r8
    rdx = v12728;

    // 0x141cd5f51: mov rsi, rax
    rsi = v12732;

    // 0x141cd5f54: mov r11, r14
    r11 = v12011;

    // 0x141cd5f5b: add rcx, rsi
    rcx = v12706;

    // 0x141cd5f5e: sub rdx, rsi
    rdx = v12740;

    // 0x141cd5f61: sub rax, rsi
    rax = v12732;

    // 0x141cd5f68: add rcx, rdx
    rcx = v12756;

    // 0x141cd5f6b: sub rax, rdx
    rax = v12772;

    // 0x141cd5f6e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v7760;

    // 0x141cd5f79: add rax, rcx
    rax = v12784;

    // 0x141cd5f84: mov r9, qword ptr [rbp - 0xd0]
    r9 = v7851;

    // 0x141cd5f8b: mov r8, qword ptr [rbp - 0x38]
    r8 = v9249;

    // 0x141cd5f8f: sub r9, r8
    r9 = v12825;

    // 0x141cd5f9f: mov r10, qword ptr [rbp - 0x20]
    r10 = v10310;

    // 0x141cd5fa7: add r8, rax
    r8 = v12849;

    // 0x141cd5faa: sub r9, rax
    r9 = v12829;

    // 0x141cd5fc1: mov r14, qword ptr [rbp - 0x18]
    r14 = v10610;

    // 0x141cd5fc9: add r8, rax
    r8 = v12889;

    // 0x141cd5fcc: sub r9, rax
    r9 = v12861;

    // 0x141cd5fe4: mov rbx, r11
    rbx = v12750;

    // 0x141cd5fe7: mov rcx, r9
    rcx = v12901;

    // 0x141cd5fea: sub rcx, rax
    rcx = v12933;

    // 0x141cd5ffa: add r9, qword ptr [rbp - 0x60]
    r9 = t238;

    // 0x141cd5ffe: mov rcx, r8
    rcx = v12893;

    // 0x141cd6001: add rcx, rax
    rcx = v12927;

    // 0x141cd6004: sub r9, rax
    r9 = v12953;

    // 0x141cd600b: add rcx, rdx
    rcx = v12979;

    // 0x141cd600e: sub r9, rdx
    r9 = v12971;

    // 0x141cd601b: add rax, r9
    rax = t239;

    // 0x141cd6022: mov r9, rsi
    r9 = v12800;

    // 0x141cd6025: add rax, rcx
    rax = v12983;

    // 0x141cd605d: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v7918;

    // 0x141cd6067: add rax, qword ptr [rbp - 0x120]
    rax = t240;

    // 0x141cd6080: mov rcx, r10
    rcx = v12847;

    // 0x141cd609f: add rcx, r10
    rcx = v13109;

    // 0x141cd60a6: sub r10, rcx
    r10 = v13105;

    // 0x141cd60b3: add rdx, r10
    rdx = v13131;

    // 0x141cd60ba: sub r10, rdx
    r10 = v13123;

    // 0x141cd60c7: add rsi, r10
    rsi = v13153;

    // 0x141cd60ce: sub r10, rsi
    r10 = v13145;

    // 0x141cd60db: add rdi, r10
    rdi = v13175;

    // 0x141cd60e2: sub r10, rdi
    r10 = v13167;

    // 0x141cd60ef: add r8, r10
    r8 = v13197;

    // 0x141cd60f6: add rax, r11
    rax = v13066;

    // 0x141cd60f9: add rax, rcx
    rax = v13211;

    // 0x141cd60fc: add rax, rdx
    rax = v13219;

    // 0x141cd60ff: add rax, rsi
    rax = v13227;

    // 0x141cd6102: add rax, rdi
    rax = v13235;

    // 0x141cd6105: add rax, r8
    rax = v13243;

    // 0x141cd6115: add rcx, qword ptr [rbp - 0x58]
    rcx = t241;

    // 0x141cd6120: pop rbp
    rbp = v6758;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13045;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13076;

    // 0x14038d65a: mov rsp, r12
    rsp = v11324;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t244;
    zmm0 = t245;
    zmm0 = t246;
    zmm0 = t247;

    // 0x14038d691: mov r12, rsp
    r12 = v14093;

    // 0x1429ac1e2: mov rax, qword ptr [r12]
    rax = v11078;

    // 0x1429ac1f0: add rcx, rax
    rcx = t248;

    // 0x1429ac201: add rdx, rax
    rdx = t249;

    // 0x1429ac20c: add rcx, qword ptr [r12 + 0xc0]
    rcx = t250;

    // 0x1429ac21e: add rax, rcx
    rax = t251;

    // 0x141154f8e: mov rbp, rsp
    rbp = v14185;

    // 0x141154f98: mov r8, r12
    r8 = v14102;

    // 0x141154fa3: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v14146;

    // 0x141154fb5: xor rdi, r14
    rdi = t252;

    // 0x141154fbf: mov rdx, rcx
    rdx = v14222;

    // 0x141154fc5: mov rsi, rdx
    rsi = v14226;

    // 0x141154fc8: sub rsi, rdi
    rsi = t253;

    // 0x141154fd5: add r9, rsi
    r9 = t254;

    // 0x141154ff9: seta r15b
    r15 = t255;

    // 0x14115500d: seta r10b
    r10 = t256;

    // 0x141155011: mov r13, r10
    r13 = v14304;

    // 0x141155024: setb r10b
    r10 = t257;

    // 0x14115502f: mov rsi, r10
    rsi = v14325;

    // 0x141155032: or rsi, r15
    rsi = t258;

    // 0x141155035: imul r9, rsi
    r9 = t259;

    // 0x141155039: add rdi, rax
    rdi = t260;

    // 0x14115503c: add rdi, r9
    rdi = t261;

    // 0x141155049: xor r10, r14
    r10 = t262;

    // 0x14115504c: sub rdx, r10
    rdx = t263;

    // 0x141155059: add r9, rdx
    r9 = t264;

    // 0x141155064: imul r9, rsi
    r9 = t265;

    // 0x141155068: add r10, rax
    r10 = t266;

    // 0x14115506b: add r10, r9
    r10 = t267;

    // 0x14115507c: mov r9, r12
    r9 = v14394;

    // 0x141155082: add r9, r9
    r9 = v14431;

    // 0x141155085: add rdx, r12
    rdx = v14427;

    // 0x141155088: mov rsi, rdx
    rsi = v14446;

    // 0x14115508b: sub rdx, r9
    rdx = v14446;

    // 0x141155098: mov r9, r12
    r9 = v14394;

    // 0x1411550ae: xor r11, r14
    r11 = t268;

    // 0x1411550b1: add r11, rax
    r11 = t269;

    // 0x1411550c5: sub r10, r11
    r10 = t270;

    // 0x1411550c8: mov r11, qword ptr [r8 + 8]
    r11 = v11316;

    // 0x1411550cc: add r11, r10
    r11 = t271;

    // 0x1411550dd: add r11, r10
    r11 = v14519;

    // 0x1411550e7: add r10, qword ptr [r8 + 0x150]
    r10 = v14519;

    // 0x1411550f5: mov r10, r12
    r10 = v14394;

    // 0x1411550fc: mov r11, r12
    r11 = v14394;

    // 0x14115513e: xor rcx, r14
    rcx = t272;

    // 0x141155141: add rcx, rax
    rcx = t273;

    // 0x14115514e: add rdx, rcx
    rdx = t274;

    // 0x14115515b: xor rcx, r14
    rcx = t275;

    // 0x14115515e: add rcx, rax
    rcx = t276;

    // 0x141155161: imul rdx, r13
    rdx = t277;

    // 0x141155165: mov r10, r13
    r10 = v14306;

    // 0x141155168: sub rcx, rdx
    rcx = t278;

    // 0x141155175: add r11, rcx
    r11 = t279;

    // 0x141155178: imul r11, r15
    r11 = t280;

    // 0x14115517c: add r11, rdx
    r11 = t281;

    // 0x14115518e: mov r13, r14
    r13 = v14211;

    // 0x141155191: seta cl
    rcx = t282;

    // 0x141155194: mov r14, rcx
    r14 = v14801;

    // 0x14115519e: mov r9, qword ptr [r8 + 0xf0]
    r9 = t283;

    // 0x1411551a5: mov rsi, r9
    rsi = v14816;

    // 0x1411551a8: shr rsi, 0x2a
    rsi = t284;

    // 0x1411551b6: mov rax, rsi
    rax = v14820;

    // 0x1411551b9: mul rcx
    rax = t285;
    rdx = t286;

    // 0x1411551bc: mov rcx, rax
    rcx = v14831;

    // 0x1411551bf: imul ebx, esi, 0xbeda0
    rbx = t287;

    // 0x1411551c5: add ebx, edx
    rbx = t288;

    // 0x1411551d1: and rax, r9
    rax = t289;

    // 0x1411551d4: mov esi, r9d
    rsi = t290;

    // 0x1411551de: shl esi, 0x14
    rsi = t291;

    // 0x1411551eb: mul rdx
    rax = t292;
    rdx = t293;

    // 0x1411551ee: sub esi, r9d
    rsi = t294;

    // 0x1411551f1: add edx, esi
    rdx = t295;

    // 0x1411551f3: lea rsi, [r11 + rbp]
    rsi = t296;

    // 0x1411551f7: add rsi, -0x108
    rsi = t297;

    // 0x141155205: neg r11
    r11 = t298;

    // 0x141155208: imul r11, r14
    r11 = t299;

    // 0x14115521d: xor rsi, r13
    rsi = t300;

    // 0x141155220: add rax, rcx
    rax = t301;

    // 0x141155223: adc edx, ebx
    rdx = t302;

    // 0x14115522f: and r9, rax
    r9 = t303;

    // 0x141155232: add r9, r9
    r9 = t304;

    // 0x14115523f: lea rcx, [rax + r11]
    rcx = t305;

    // 0x141155243: mov rbx, rcx
    rbx = v14997;

    // 0x141155246: sub rcx, r9
    rcx = t306;

    // 0x141155249: shl edx, 0x1e
    rdx = t307;

    // 0x14115524c: mov r9, rax
    r9 = v14961;

    // 0x14115524f: shr r9, 0x22
    r9 = t308;

    // 0x141155253: or r9d, edx
    r9 = t309;

    // 0x141155260: and rbx, rdx
    rbx = t310;

    // 0x141155263: shr rax, 0x21
    rax = t311;

    // 0x141155267: and eax, 0x24aaa415
    rax = t312;

    // 0x14115526f: adc r9d, 0
    r9 = t313;

    // 0x141155273: and rcx, rdx
    rcx = t314;

    // 0x141155279: sbb r9d, eax
    r9 = t315;

    // 0x14115527c: add r9d, 0x1255520a
    r9 = t316;

    // 0x141155283: shl r9, 0x22
    r9 = t317;

    // 0x141155287: or r9, rcx
    r9 = t318;

    // 0x14115529f: add rsi, rax
    rsi = t319;

    // 0x1411552a2: mov rax, r9
    rax = v15115;

    // 0x1411552a5: sub rax, rsi
    rax = t320;

    // 0x1411552b2: add r9, rax
    r9 = t321;

    // 0x1411552bf: add rax, rsi
    rax = t322;

    // 0x1411552c2: mov rbx, rax
    rbx = v15176;

    // 0x1411552c5: imul r9, r15
    r9 = t323;

    // 0x1411552d7: mov r11, rax
    r11 = v15190;

    // 0x1411552da: xor r11, rsi
    r11 = v15192;

    // 0x1411552e1: mov rcx, r11
    rcx = v15203;

    // 0x1411552e8: mov rdx, r11
    rdx = v15203;

    // 0x1411552ef: shr rdx, cl
    rdx = v15218;

    // 0x1411552f2: add rbx, r9
    rbx = t324;

    // 0x14115530d: mov r9, rax
    r9 = v15190;

    // 0x141155310: xor r9, rsi
    r9 = v15262;

    // 0x141155317: mov rcx, r9
    rcx = v15273;

    // 0x14115531e: mov r11, r9
    r11 = v15273;

    // 0x141155325: shr r11, cl
    r11 = v15288;

    // 0x141155349: mov rbx, rax
    rbx = v15190;

    // 0x14115534c: xor rbx, r11
    rbx = v15330;

    // 0x141155353: mov rcx, rbx
    rcx = v15341;

    // 0x14115535a: mov r9, rbx
    r9 = v15341;

    // 0x141155378: mov rbx, rax
    rbx = v15190;

    // 0x14115537b: xor rbx, r11
    rbx = v15388;

    // 0x141155382: mov rcx, rbx
    rcx = v15399;

    // 0x141155389: mov r14, rbx
    r14 = v15399;

    // 0x1411553c9: xor rax, r9
    rax = v15480;

    // 0x1411553d0: mov rcx, rax
    rcx = v15489;

    // 0x1411553d7: mov r11, rax
    r11 = v15489;

    // 0x1411553de: shr r11, cl
    r11 = v15504;

    // 0x141155409: mov r11, r12
    r11 = v14394;

    // 0x14115540c: xor r11, r9
    r11 = v15562;

    // 0x141155413: mov rcx, r11
    rcx = v15573;

    // 0x14115541a: mov rdx, r11
    rdx = v15573;

    // 0x141155439: mov r9, r12
    r9 = v14394;

    // 0x14115543c: xor r9, rsi
    r9 = v15617;

    // 0x141155443: mov rcx, r9
    rcx = v15628;

    // 0x14115544a: mov r11, r9
    r11 = v15628;

    // 0x141155475: mov rbx, r12
    rbx = v14394;

    // 0x141155478: xor rbx, r11
    rbx = v15684;

    // 0x14115547f: mov rcx, rbx
    rcx = v15695;

    // 0x141155486: mov r9, rbx
    r9 = v15695;

    // 0x1411554a4: mov rbx, r12
    rbx = v14394;

    // 0x1411554a7: xor rbx, r11
    rbx = v15742;

    // 0x1411554ae: mov rcx, rbx
    rcx = v15753;

    // 0x1411554b5: mov r14, rbx
    r14 = v15753;

    // 0x1411554e6: mov r14, r13
    r14 = v14799;

    // 0x1411554e9: mov ebx, r14d
    rbx = t325;

    // 0x1411554ec: and ebx, r10d
    rbx = t326;

    // 0x141155500: sub rsi, rax
    rsi = v15849;

    // 0x14115550a: imul rsi, rbx
    rsi = t327;

    // 0x141155517: mov rcx, qword ptr [r8]
    rcx = v14125;

    // 0x14115551e: mov rcx, qword ptr [r8 + 0x30]
    rcx = v11480;

    // 0x141155526: mov rcx, qword ptr [r8 + 0x100]
    rcx = v2055;

    // 0x141155534: mov rcx, qword ptr [r8 + 0x170]
    rcx = v12806;

    // 0x14115556e: mov r9, r12
    r9 = v14394;

    // 0x141155571: xor r9, rdi
    r9 = v15978;

    // 0x141155578: mov rcx, r9
    rcx = v15989;

    // 0x14115557f: mov r8, r9
    r8 = v15989;

    // 0x14115559e: add rsi, rax
    rsi = v15867;

    // 0x1411555a1: mov rax, r8
    rax = v16047;

    // 0x1411555a4: sub rax, rsi
    rax = t328;

    // 0x1411555b1: add rcx, rax
    rcx = t329;

    // 0x1411555b8: add rcx, rsi
    rcx = v16065;

    // 0x1411555bb: mov r10, rcx
    r10 = v16097;

    // 0x1411555c8: mov rax, r12
    rax = v14394;

    // 0x1411555cb: xor rax, rsi
    rax = v16107;

    // 0x1411555d2: mov rcx, rax
    rcx = v16118;

    // 0x1411555d9: mov rdx, rax
    rdx = v16118;

    // 0x1411555f0: mov rbx, r12
    rbx = v14394;

    // 0x1411555f3: xor rbx, rdi
    rbx = v16154;

    // 0x1411555fa: mov rcx, rbx
    rcx = v16165;

    // 0x141155601: mov rax, rbx
    rax = v16165;

    // 0x141155623: mov rdi, r12
    rdi = v14394;

    // 0x141155626: xor rdi, rsi
    rdi = v16216;

    // 0x14115562d: mov rcx, rdi
    rcx = v16227;

    // 0x141155634: mov rbx, rdi
    rbx = v16227;

    // 0x14115564b: mov r8, rcx
    r8 = v16258;

    // 0x141155669: mov r9, rcx
    r9 = v16298;

    // 0x14115567a: mov rsi, r12
    rsi = v14394;

    // 0x14115567d: xor rsi, rdx
    rsi = v16318;

    // 0x141155684: mov rcx, rsi
    rcx = v16329;

    // 0x14115568b: mov rdi, rsi
    rdi = v16329;

    // 0x1411556ac: mov rsi, rcx
    rsi = v16378;

    // 0x1411556b3: mov ecx, r15d
    rcx = t330;

    // 0x1411556b6: and cl, r14b
    rcx = t331;

    // 0x1411556c3: sub rdx, r10
    rdx = t332;

    // 0x1411556c6: movzx ecx, cl
    rcx = t333;

    // 0x1411556cd: imul rdx, rcx
    rdx = t334;

    // 0x1411556d1: mov r13, rdx
    r13 = v16433;

    // 0x1411556d4: mov rcx, r9
    rcx = v16305;

    // 0x1411556ee: mov rsi, r12
    rsi = v14394;

    // 0x1411556f1: xor rsi, rdx
    rsi = v16464;

    // 0x1411556f8: mov rcx, rsi
    rcx = v16475;

    // 0x1411556ff: mov rbx, rsi
    rbx = v16475;

    // 0x141155713: mov rdi, qword ptr [rbp - 0x10]
    rdi = v14408;

    // 0x141155717: mov r8, qword ptr [rbp - 0x28]
    r8 = v14676;

    // 0x141155730: sub rbx, r10
    rbx = t335;

    // 0x141155733: mov rdi, r10
    rdi = v16105;

    // 0x14115573a: sub rbx, r13
    rbx = t336;

    // 0x14115573d: mov rsi, r13
    rsi = v16437;

    // 0x14115574e: mov rdx, r12
    rdx = v14394;

    // 0x141155751: xor rdx, rax
    rdx = v16599;

    // 0x141155758: mov rcx, rdx
    rcx = v16610;

    // 0x14115575f: mov r15, rdx
    r15 = v16610;

    // 0x141155773: add r9, rbx
    r9 = t337;

    // 0x141155787: mov rbx, r12
    rbx = v14394;

    // 0x14115578a: xor rbx, rax
    rbx = v16660;

    // 0x141155791: mov rcx, rbx
    rcx = v16671;

    // 0x141155798: mov rdx, rbx
    rdx = v16671;

    // 0x1411557c3: mov r13, r12
    r13 = v14394;

    // 0x1411557c6: xor r13, r15
    r13 = v16727;

    // 0x1411557cd: mov rcx, r13
    rcx = v16738;

    // 0x1411557d4: mov rbx, r13
    rbx = v16738;

    // 0x1411557f2: mov r10, r12
    r10 = v14394;

    // 0x1411557f5: xor r10, r15
    r10 = v16785;

    // 0x1411557fc: mov rcx, r10
    rcx = v16796;

    // 0x141155803: mov r13, r10
    r13 = v16796;

    // 0x14115580a: shr r13, cl
    r13 = v16811;

    // 0x141155834: mov r8, qword ptr [rbp - 0xb0]
    r8 = v14801;

    // 0x14115583b: mov r15d, r8d
    r15 = t338;

    // 0x14115583e: and r15b, r14b
    r15 = t339;

    // 0x141155841: mov ebx, r14d
    rbx = t340;

    // 0x141155848: xor bl, 1
    rbx = t341;

    // 0x14115584b: lea r13, [rsi + r9]
    r13 = v16586;

    // 0x14115584f: add r13, rdi
    r13 = t342;

    // 0x14115585c: sub rsi, r13
    rsi = t343;

    // 0x14115585f: movzx eax, r15b
    rax = t344;

    // 0x141155867: imul rsi, rax
    rsi = t345;

    // 0x14115587f: mov rdi, r12
    rdi = v14394;

    // 0x141155882: xor rdi, r10
    rdi = v16949;

    // 0x141155889: mov rax, rdi
    rax = v16960;

    // 0x141155890: mov r14, qword ptr [rbp - 0x48]
    r14 = v14207;

    // 0x141155894: mov r12, rdi
    r12 = v16960;

    // 0x14115589d: shr r12, cl
    r12 = v16977;

    // 0x1411558a0: mov rax, qword ptr [rbp - 0xc0]
    rax = v14910;

    // 0x1411558a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v14937;

    // 0x1411558ae: mov r15, qword ptr [rbp - 0xa8]
    r15 = v15232;

    // 0x1411558c6: sub r12, qword ptr [rbp - 0x30]
    r12 = t346;

    // 0x1411558ca: sub r12, qword ptr [rbp - 0x38]
    r12 = t347;

    // 0x1411558ce: sub r12, r9
    r12 = v17043;

    // 0x1411558d1: sub r12, rsi
    r12 = t348;

    // 0x1411558de: add rcx, r12
    rcx = t349;

    // 0x1411558e1: add r13, qword ptr [rbp - 0x20]
    r13 = t350;

    // 0x1411558e5: add r13, rsi
    r13 = t351;

    // 0x1411558f2: add rax, r13
    rax = t352;

    // 0x1411558f9: add rax, rcx
    rax = v17095;

    // 0x1411558fc: movzx esi, bl
    rsi = t353;

    // 0x1411558ff: mov ecx, esi
    rcx = t353;

    // 0x141155901: and ecx, 1
    rcx = t354;

    // 0x141155904: or rcx, qword ptr [rbp - 0xf8]
    rcx = t355;

    // 0x141155915: add rdx, qword ptr [rbp - 0xe0]
    rdx = t356;

    // 0x14115591c: mov r9, rcx
    r9 = v17129;

    // 0x14115591f: mov r13, qword ptr [rbp - 0x68]
    r13 = v16018;

    // 0x141155923: or r9, r13
    r9 = v17146;

    // 0x141155926: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v14529;

    // 0x14115592d: imul r9, rbx
    r9 = t357;

    // 0x141155931: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16521;

    // 0x141155935: or rdi, qword ptr [rbp - 0x18]
    rdi = v16420;

    // 0x141155939: mov r10, qword ptr [rbp - 0xf0]
    r10 = v14550;

    // 0x141155940: sub r10, r9
    r10 = t358;

    // 0x141155943: imul r10, rdi
    r10 = t359;

    // 0x141155947: sub rbx, r9
    rbx = t360;

    // 0x14115594a: sub rbx, r10
    rbx = t361;

    // 0x14115594d: add r9, rdx
    r9 = t362;

    // 0x141155950: add r9, r10
    r9 = t363;

    // 0x141155953: mov r10, r11
    r10 = v17010;

    // 0x141155956: mov r15, qword ptr [rbp - 0x40]
    r15 = v16916;

    // 0x14115595a: or r10, r15
    r10 = v17220;

    // 0x14115595d: imul rbx, r10
    rbx = t364;

    // 0x141155961: add r9, rbx
    r9 = t365;

    // 0x141155964: mov rbx, qword ptr [rbp - 0x28]
    rbx = v14676;

    // 0x141155968: mov r8, qword ptr [rbp - 0x70]
    r8 = v15909;

    // 0x14115596c: sub r8, rbx
    r8 = t366;

    // 0x14115596f: or rcx, r15
    rcx = t367;

    // 0x141155972: or rcx, r11
    rcx = v17253;

    // 0x141155975: or rcx, rdi
    rcx = t368;

    // 0x141155978: or rcx, r13
    rcx = v17267;

    // 0x14115597b: imul r8, rcx
    r8 = t369;

    // 0x14115597f: add r8, rbx
    r8 = t370;

    // 0x141155982: mov rbx, qword ptr [rbp - 0x50]
    rbx = v16378;

    // 0x14115598a: mov r12b, byte ptr [rbp - 1]
    r12 = t371;

    // 0x14115598e: or sil, r12b
    rsi = t372;

    // 0x1411559a3: or bl, r12b
    rbx = t373;

    // 0x1411559a6: and bl, sil
    rbx = t374;

    // 0x1411559a9: movzx esi, bl
    rsi = t375;

    // 0x1411559ac: or rsi, r10
    rsi = t376;

    // 0x1411559af: mov r9, qword ptr [rbp - 0xd0]
    r9 = v14816;

    // 0x1411559b6: mov r8, qword ptr [rbp - 0xc8]
    r8 = v15115;

    // 0x1411559bd: sub r9, r8
    r9 = t377;

    // 0x1411559c0: imul r9, rsi
    r9 = t378;

    // 0x1411559c4: add r9, r8
    r9 = t379;

    // 0x1411559ce: mov r8, qword ptr [rbp - 0x88]
    r8 = v15831;

    // 0x1411559d5: mov rsi, r8
    rsi = v17413;

    // 0x1411559d8: or rsi, r15
    rsi = t380;

    // 0x1411559db: or rsi, r11
    rsi = v17417;

    // 0x1411559de: or rsi, rdi
    rsi = t381;

    // 0x1411559e1: mov rdi, qword ptr [rbp - 0x80]
    rdi = v15948;

    // 0x1411559e5: mov r9, qword ptr [rbp - 0x90]
    r9 = v15922;

    // 0x1411559ec: sub r9, rdi
    r9 = v17440;

    // 0x1411559ef: or rsi, r13
    rsi = v17431;

    // 0x1411559f2: imul rsi, r9
    rsi = t382;

    // 0x1411559f6: add rsi, rdi
    rsi = v17457;

    // 0x141155a00: mov rsi, qword ptr [rbp - 0x100]
    rsi = v14569;

    // 0x141155a07: imul rsi, rcx
    rsi = t383;

    // 0x141155a0b: add rsi, rdx
    rsi = t384;

    // 0x141155a15: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v15935;

    // 0x141155a1c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v15963;

    // 0x141155a23: sub rdx, rsi
    rdx = v17505;

    // 0x141155a26: imul rdx, rcx
    rdx = t385;

    // 0x141155a2a: add rdx, rsi
    rdx = v17517;

    // 0x141155a3e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v16047;

    // 0x141155a45: add rdx, qword ptr [rbp - 0x20]
    rdx = t386;

    // 0x141155a49: mov rsi, rdx
    rsi = v17552;

    // 0x141155a56: add rdx, rsi
    rdx = t387;

    // 0x141155a59: imul rcx, r15
    rcx = t388;

    // 0x141155a5d: add rdx, rcx
    rdx = t389;

    // 0x141155a71: mov rdi, r8
    rdi = v17413;

    // 0x141155a74: imul rcx, r8
    rcx = t390;

    // 0x141155a82: imul rdi, rdx
    rdi = t391;

    // 0x141155a90: add rdx, rdi
    rdx = t392;

    // 0x141155a97: sub rdi, rdx
    rdi = v17605;

    // 0x141155aa4: add rsi, rdi
    rsi = t393;

    // 0x141155aa7: imul rsi, qword ptr [rbp - 0x18]
    rsi = t394;

    // 0x141155aac: sub rdi, rsi
    rdi = t395;

    // 0x141155aaf: mov r8, rdi
    r8 = v17645;

    // 0x141155abc: add rdi, r8
    rdi = t396;

    // 0x141155ac4: sub r8, rdi
    r8 = v17653;

    // 0x141155ad1: add r9, r8
    r9 = t397;

    // 0x141155ad4: imul r9, r15
    r9 = t398;

    // 0x141155ad8: sub r8, r9
    r8 = t399;

    // 0x141155ae5: add r10, r8
    r10 = t400;

    // 0x141155aec: add rcx, qword ptr [rbp - 0xd8]
    rcx = t401;

    // 0x141155af3: add rcx, rdx
    rcx = v17713;

    // 0x141155af6: add rcx, rsi
    rcx = t402;

    // 0x141155af9: add rcx, rdi
    rcx = v17729;

    // 0x141155afc: add rcx, r9
    rcx = t403;

    // 0x141155aff: add rcx, r10
    rcx = v17745;

    // 0x141155b0c: add rdx, rcx
    rdx = t404;

    // 0x141155b0f: add rdx, rax
    rdx = t405;

    // 0x141155b12: mov r12, r14
    r12 = v16973;

    // 0x141155b1c: pop rbp
    rbp = v13285;

    // 0x1403f751b: mov rsp, r12
    rsp = v17779;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17233;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17285;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = 0x0;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11886;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v17394;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v17461;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v17486;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v17521;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f752b: ret
    rsp = 0x7fff001ff460;

    // 0x140479c8d: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x140479c92;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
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
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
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
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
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
    *(uint8_t*)0x7fff001feecf = t427;
    *(uint8_t*)0x7fff001feece = t428;
    *(uint8_t*)0x7fff001feecd = t429;
    *(uint8_t*)0x7fff001feecc = t430;
    *(uint8_t*)0x7fff001feecb = t431;
    *(uint8_t*)0x7fff001feeca = t432;
    *(uint8_t*)0x7fff001feec9 = t433;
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
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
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
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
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
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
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

    // 0x140479c9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142c0ce58: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142c0ce69: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142191a3c: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142191a57: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2794;

    // 0x142191a74: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc6152d5c2e3c4b91;

    // 0x142191a7a: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v2833;

    // 0x142191a8b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc6152d5c2e3c4b92;

    // 0x142191a9e: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf03ebf917ed9d20c;

    // 0x142191ab7: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xf03ebf917ed9d20b;

    // 0x142191ac2: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v2890;

    // 0x142191af5: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2954;

    // 0x142191aff: mov edi, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x142191b02: and edi, r10d
    *(bytes<0>*)<sym> = t491;

    // 0x142191b05: add edi, edi
    *(bytes<0>*)<sym> = t492;

    // 0x142191b07: mov ebx, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x142191b0a: sub ebx, edi
    *(bytes<0>*)<sym> = t493;

    // 0x142191b0c: add ebx, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x142191b18: or ebx, 3
    *(bytes<0>*)<sym> = t495;

    // 0x142191b1b: neg edi
    *(bytes<0>*)<sym> = t496;

    // 0x142191b1d: lea r13d, [r11 + rdi]
    *(bytes<0>*)<sym> = t497;

    // 0x142191b21: add r13d, 0x43235a8
    *(bytes<0>*)<sym> = t498;

    // 0x142191b2b: sub r13d, ebx
    *(bytes<0>*)<sym> = t499;

    // 0x142191b34: mov ebx, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x142191b37: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t500;
    *(uint8_t*)0x7fff001fed46 = t501;
    *(uint8_t*)0x7fff001fed45 = t502;
    *(uint8_t*)0x7fff001fed44 = t503;
    *(uint8_t*)0x7fff001fed43 = t504;
    *(uint8_t*)0x7fff001fed42 = t505;
    *(uint8_t*)0x7fff001fed41 = t506;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x142191b3e: and ebx, r10d
    *(bytes<0>*)<sym> = t507;

    // 0x142191b44: and edi, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x142191b47: and r9d, r10d
    *(bytes<0>*)<sym> = t509;

    // 0x142191b4a: and r13d, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x142191b55: cmp edi, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x142191b5b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t512;
    *(uint8_t*)0x7fff001fed4e = t513;
    *(uint8_t*)0x7fff001fed4d = t514;
    *(uint8_t*)0x7fff001fed4c = t515;
    *(uint8_t*)0x7fff001fed4b = t516;
    *(uint8_t*)0x7fff001fed4a = t517;
    *(uint8_t*)0x7fff001fed49 = t518;
    *(uint64_t*)0x7fff001fed48 = v3087;

    // 0x142191b68: cmp r13d, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x142191b6f: mov r9d, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x142191b72: sub r9d, edi
    *(bytes<0>*)<sym> = t521;

    // 0x142191b86: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t522;
    *(uint8_t*)0x7fff001fed56 = t523;
    *(uint8_t*)0x7fff001fed55 = t524;
    *(uint8_t*)0x7fff001fed54 = t525;
    *(uint8_t*)0x7fff001fed53 = t526;
    *(uint8_t*)0x7fff001fed52 = t527;
    *(uint8_t*)0x7fff001fed51 = t528;
    *(uint64_t*)0x7fff001fed50 = v3189;

    // 0x142191b8d: and r10d, 3
    *(bytes<0>*)<sym> = t529;

    // 0x142191b91: add r15d, r11d
    *(bytes<0>*)<sym> = t530;

    // 0x142191b94: and r15d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x142191b97: cmp r15d, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x142191b9d: mov dword ptr [rbp - 0x48], r15d
    *(uint8_t*)0x7fff001fedeb = t533;
    *(uint8_t*)0x7fff001fedea = t534;
    *(uint8_t*)0x7fff001fede9 = t535;
    *(uint32_t*)0x7fff001fede8 = v3224;

    // 0x142191ba1: adc r10d, 0
    *(bytes<0>*)<sym> = t536;

    // 0x142191ba9: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t537;
    *(uint8_t*)0x7fff001fed5e = t538;
    *(uint8_t*)0x7fff001fed5d = t539;
    *(uint8_t*)0x7fff001fed5c = t540;
    *(uint8_t*)0x7fff001fed5b = t541;
    *(uint8_t*)0x7fff001fed5a = t542;
    *(uint8_t*)0x7fff001fed59 = t543;
    *(uint64_t*)0x7fff001fed58 = v3258;

    // 0x142191bb0: mov ebx, r11d
    *(bytes<0>*)<sym> = t544;

    // 0x142191bb3: and ebx, 4
    *(bytes<0>*)<sym> = t545;

    // 0x142191bb9: sub r11d, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x142191bbf: cmp r14d, eax
    *(bytes<0>*)<sym> = t547;

    // 0x142191bc6: sub r11d, r15d
    *(bytes<0>*)<sym> = t548;

    // 0x142191bc9: mov dword ptr [rbp - 0x44], r15d
    *(uint8_t*)0x7fff001fedec = t549;
    *(uint32_t*)0x7fff001fedec = t550;

    // 0x142191bcd: add r8d, r11d
    *(bytes<0>*)<sym> = t551;

    // 0x142191bd0: add r8d, 2
    *(bytes<0>*)<sym> = t552;

    // 0x142191bd4: add r11d, 2
    *(bytes<0>*)<sym> = t553;

    // 0x142191bd8: cmp r9d, r8d
    *(bytes<0>*)<sym> = t554;

    // 0x142191bdf: sub ebx, r10d
    *(bytes<0>*)<sym> = t555;

    // 0x142191be2: add ebx, r15d
    *(bytes<0>*)<sym> = t556;

    // 0x142191be5: sub ebx, edi
    *(bytes<0>*)<sym> = t557;

    // 0x142191be7: cmp ebx, 2
    *(bytes<0>*)<sym> = t558;

    // 0x142191bf3: cmp r8d, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x142191bfd: movzx edi, dil
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x142191c15: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t562;
    *(uint8_t*)0x7fff001fee16 = t563;
    *(uint8_t*)0x7fff001fee15 = t564;
    *(uint8_t*)0x7fff001fee14 = t565;
    *(uint8_t*)0x7fff001fee13 = t566;
    *(uint8_t*)0x7fff001fee12 = t567;
    *(uint8_t*)0x7fff001fee11 = t568;
    *(uint64_t*)0x7fff001fee10 = v3463;

    // 0x142191c44: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3522;

    // 0x142191c8a: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3592;

    // 0x142191ca1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3615;

    // 0x142191d55: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t569;
    *(uint8_t*)0x7fff001fedfe = t570;
    *(uint8_t*)0x7fff001fedfd = t571;
    *(uint8_t*)0x7fff001fedfc = t572;
    *(uint8_t*)0x7fff001fedfb = t573;
    *(uint8_t*)0x7fff001fedfa = t574;
    *(uint8_t*)0x7fff001fedf9 = t575;
    *(uint64_t*)0x7fff001fedf8 = v3830;

    // 0x142191d59: mov esi, eax
    *(bytes<0>*)<sym> = t576;

    // 0x142191d5b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t577;
    *(uint8_t*)0x7fff001fed76 = t578;
    *(uint8_t*)0x7fff001fed75 = t579;
    *(uint8_t*)0x7fff001fed74 = t580;
    *(uint8_t*)0x7fff001fed73 = t573;
    *(uint8_t*)0x7fff001fed72 = t574;
    *(uint8_t*)0x7fff001fed71 = t575;
    *(uint64_t*)0x7fff001fed70 = v3844;

    // 0x142191d78: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t581;
    *(uint8_t*)0x7fff001fed6e = t582;
    *(uint8_t*)0x7fff001fed6d = t583;
    *(uint8_t*)0x7fff001fed6c = t584;
    *(uint8_t*)0x7fff001fed6b = t585;
    *(uint8_t*)0x7fff001fed6a = t586;
    *(uint8_t*)0x7fff001fed69 = t587;
    *(uint64_t*)0x7fff001fed68 = v3863;

    // 0x142191d82: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v3882;

    // 0x142191dd7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfc9fff96702ad84f;

    // 0x142191de4: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3998;

    // 0x142191dfb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3a78bed0a17595de;

    // 0x142191eae: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4228;

    // 0x142191f07: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf101c2a25e216c3f;

    // 0x142191f38: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4395;

    // 0x142191f46: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4424;

    // 0x142192028: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4688;

    // 0x14219205b: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x142192066: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4765;

    // 0x14219206f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t588;
    *(uint8_t*)0x7fff001fedbe = t589;
    *(uint8_t*)0x7fff001fedbd = t590;
    *(uint8_t*)0x7fff001fedbc = t591;
    *(uint8_t*)0x7fff001fedbb = t592;
    *(uint8_t*)0x7fff001fedba = t593;
    *(uint8_t*)0x7fff001fedb9 = t594;
    *(uint64_t*)0x7fff001fedb8 = v4778;

    // 0x142192078: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t595;
    *(uint8_t*)0x7fff001fedb6 = t596;
    *(uint8_t*)0x7fff001fedb5 = t597;
    *(uint8_t*)0x7fff001fedb4 = t598;
    *(uint8_t*)0x7fff001fedb3 = t599;
    *(uint8_t*)0x7fff001fedb2 = t600;
    *(uint8_t*)0x7fff001fedb1 = t601;
    *(uint64_t*)0x7fff001fedb0 = v4791;

    // 0x142192084: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t602;
    *(uint8_t*)0x7fff001feda6 = t603;
    *(uint8_t*)0x7fff001feda5 = t604;
    *(uint8_t*)0x7fff001feda4 = t605;
    *(uint8_t*)0x7fff001feda3 = t606;
    *(uint8_t*)0x7fff001feda2 = t607;
    *(uint8_t*)0x7fff001feda1 = t608;
    *(uint64_t*)0x7fff001feda0 = v4804;

    // 0x142192093: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t609;
    *(uint8_t*)0x7fff001fed86 = t610;
    *(uint8_t*)0x7fff001fed85 = t611;
    *(uint8_t*)0x7fff001fed84 = t612;
    *(uint8_t*)0x7fff001fed83 = t613;
    *(uint8_t*)0x7fff001fed82 = t614;
    *(uint8_t*)0x7fff001fed81 = t615;
    *(uint64_t*)0x7fff001fed80 = v4817;

    // 0x1421920a2: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t616;
    *(uint8_t*)0x7fff001fed9e = t617;
    *(uint8_t*)0x7fff001fed9d = t618;
    *(uint8_t*)0x7fff001fed9c = t619;
    *(uint8_t*)0x7fff001fed9b = t620;
    *(uint8_t*)0x7fff001fed9a = t621;
    *(uint8_t*)0x7fff001fed99 = t622;
    *(uint64_t*)0x7fff001fed98 = v4830;

    // 0x1421920b1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t623;
    *(uint8_t*)0x7fff001fed8e = t624;
    *(uint8_t*)0x7fff001fed8d = t625;
    *(uint8_t*)0x7fff001fed8c = t626;
    *(uint8_t*)0x7fff001fed8b = t627;
    *(uint8_t*)0x7fff001fed8a = t628;
    *(uint8_t*)0x7fff001fed89 = t629;
    *(uint64_t*)0x7fff001fed88 = v4843;

    // 0x1421920ca: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001fed1f = t630;
    *(uint8_t*)0x7fff001fed1e = t631;
    *(uint8_t*)0x7fff001fed1d = t632;
    *(uint8_t*)0x7fff001fed1c = t633;
    *(uint8_t*)0x7fff001fed1b = t634;
    *(uint8_t*)0x7fff001fed1a = t635;
    *(uint8_t*)0x7fff001fed19 = t636;
    *(uint64_t*)0x7fff001fed18 = v4858;

    // 0x1421920e5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xdff07f4d2d5d4d15;

    // 0x1421920f8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4914;

    // 0x14219212b: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4985;

    // 0x142192138: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4701;

    // 0x142192219: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5264;

    // 0x14219225e: mov qword ptr [rcx + r12], r11
    *(uint64_t*)0x7fff001fed18 = v5334;

    // 0x14219227c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47e38f8f3ccf2727;

    // 0x1421922ed: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5433;

    // 0x1421922f4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5543;

    // 0x142192306: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5564;

    // 0x14219235b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5661;

    // 0x1421923b2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0xb6;
    *(uint8_t*)0x7fff001fee2c = 0xa4;
    *(uint8_t*)0x7fff001fee2b = 0xbb;
    *(uint8_t*)0x7fff001fee2a = 0xe;
    *(uint8_t*)0x7fff001fee29 = 0x2c;
    *(uint64_t*)0x7fff001fee28 = v5784;

    // 0x1421923bd: and r13d, 0x30ca730c
    *(bytes<0>*)<sym> = t637;

    // 0x1421923cc: cmp dword ptr [rbp - 0x48], eax
    *(bytes<0>*)<sym> = t638;

    // 0x1421923da: add r14d, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x1421923e3: lea r11d, [r14 + r15]
    *(bytes<0>*)<sym> = t640;

    // 0x1421923ef: and ebx, edi
    *(bytes<0>*)<sym> = t641;

    // 0x1421923f1: sub r11d, r13d
    *(bytes<0>*)<sym> = t642;

    // 0x1421923f4: mov esi, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t550;

    // 0x1421923f7: sub r11d, esi
    *(bytes<0>*)<sym> = t643;

    // 0x1421923fa: and edi, r11d
    *(bytes<0>*)<sym> = t644;

    // 0x142192421: cmp ebx, r15d
    *(bytes<0>*)<sym> = t645;

    // 0x142192428: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t646;

    // 0x142192438: cmp edi, ebx
    *(bytes<0>*)<sym> = t647;

    // 0x142192445: mov qword ptr [rbx], r15
    *(uint64_t*)0x7fff001fee40 = v5973;

    // 0x142192448: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t648;
    *(uint8_t*)0x7fff001fee4e = t649;
    *(uint8_t*)0x7fff001fee4d = t650;
    *(uint8_t*)0x7fff001fee4c = t651;
    *(uint8_t*)0x7fff001fee4b = t652;
    *(uint8_t*)0x7fff001fee4a = t653;
    *(uint8_t*)0x7fff001fee49 = t654;
    *(uint64_t*)0x7fff001fee48 = v5685;

    // 0x14219244f: mov qword ptr [rbx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t655;
    *(uint8_t*)0x7fff001fee76 = t656;
    *(uint8_t*)0x7fff001fee75 = t657;
    *(uint8_t*)0x7fff001fee74 = t658;
    *(uint8_t*)0x7fff001fee73 = t659;
    *(uint8_t*)0x7fff001fee72 = t660;
    *(uint8_t*)0x7fff001fee71 = t661;
    *(uint64_t*)0x7fff001fee70 = v5763;

    // 0x142192453: or r13d, esi
    *(bytes<0>*)<sym> = t662;

    // 0x142192456: neg r13d
    *(bytes<0>*)<sym> = t663;

    // 0x142192459: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = t664;

    // 0x142192483: movzx eax, r9b
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x1421924d6: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t667;
    *(uint8_t*)0x7fff001fef2e = t668;
    *(uint8_t*)0x7fff001fef2d = t669;
    *(uint8_t*)0x7fff001fef2c = t670;
    *(uint8_t*)0x7fff001fef2b = t671;
    *(uint8_t*)0x7fff001fef2a = t672;
    *(uint8_t*)0x7fff001fef29 = t673;
    *(uint64_t*)0x7fff001fef28 = v6184;

    // 0x142192504: mov qword ptr [rbx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t674;
    *(uint8_t*)0x7fff001fef66 = t675;
    *(uint8_t*)0x7fff001fef65 = t676;
    *(uint8_t*)0x7fff001fef64 = t677;
    *(uint8_t*)0x7fff001fef63 = t678;
    *(uint8_t*)0x7fff001fef62 = t679;
    *(uint8_t*)0x7fff001fef61 = t680;
    *(uint64_t*)0x7fff001fef60 = v6222;

    // 0x14219251c: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t681;
    *(uint8_t*)0x7fff001fef9e = t682;
    *(uint8_t*)0x7fff001fef9d = t683;
    *(uint8_t*)0x7fff001fef9c = t684;
    *(uint8_t*)0x7fff001fef9b = t685;
    *(uint8_t*)0x7fff001fef9a = t686;
    *(uint8_t*)0x7fff001fef99 = t687;
    *(uint64_t*)0x7fff001fef98 = v6255;

    // 0x14219259a: mov qword ptr [rbx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t688;
    *(uint8_t*)0x7fff001fefb6 = t689;
    *(uint8_t*)0x7fff001fefb5 = t690;
    *(uint8_t*)0x7fff001fefb4 = t691;
    *(uint8_t*)0x7fff001fefb3 = t692;
    *(uint8_t*)0x7fff001fefb2 = t693;
    *(uint8_t*)0x7fff001fefb1 = t694;
    *(uint64_t*)0x7fff001fefb0 = v6368;

    // 0x142192650: mov qword ptr [rbx + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v6569;

    // 0x141cd4b56: push rbp
    *(uint8_t*)0x7fff001fee37 = t695;
    *(uint8_t*)0x7fff001fee36 = t696;
    *(uint8_t*)0x7fff001fee35 = t697;
    *(uint8_t*)0x7fff001fee34 = t698;
    *(uint8_t*)0x7fff001fee33 = t699;
    *(uint8_t*)0x7fff001fee32 = t700;
    *(uint8_t*)0x7fff001fee31 = t701;
    *(uint64_t*)0x7fff001fee30 = v6758;

    // 0x141cd4b71: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6787;

    // 0x141cd4b83: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v6748;

    // 0x141cd4ba3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x93e013eceaa9772f;

    // 0x141cd4ba9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6841;

    // 0x141cd4bbc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x93e013eceaa97730;

    // 0x141cd4bc5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6871;

    // 0x141cd4bd0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6785;

    // 0x141cd4bd7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6899;

    // 0x141cd4c0f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6967;

    // 0x141cd4c1f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6f75e16611e32a13;

    // 0x141cd4c25: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7003;

    // 0x141cd4c36: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x3b0c6d33136e87a8;

    // 0x141cd4c39: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x1a;
    *(uint8_t*)0x7fff001fedf6 = 0x1;
    *(uint8_t*)0x7fff001fedf5 = 0x95;
    *(uint8_t*)0x7fff001fedf4 = 0x28;
    *(uint8_t*)0x7fff001fedf3 = 0x25;
    *(uint8_t*)0x7fff001fedf2 = 0xbc;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v6800;

    // 0x141cd4cac: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7164;

    // 0x141cd4ce6: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7144;

    // 0x141cd4cfa: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7264;

    // 0x141cd4d3f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc4e0b7148fb6d5da;

    // 0x141cd4d45: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7366;

    // 0x141cd4daf: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7044;

    // 0x141cd4dc8: cmp rsi, rax
    *(bytes<0>*)<sym> = t702;

    // 0x141cd4dce: mov qword ptr [rbp - 0x1a0], rbx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7529;

    // 0x141cd4de2: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t703;
    *(uint8_t*)0x7fff001fed56 = t704;
    *(uint8_t*)0x7fff001fed55 = t705;
    *(uint8_t*)0x7fff001fed54 = t706;
    *(uint8_t*)0x7fff001fed53 = t707;
    *(uint8_t*)0x7fff001fed52 = t708;
    *(uint8_t*)0x7fff001fed51 = t709;
    *(uint64_t*)0x7fff001fed50 = v7381;

    // 0x141cd4e0b: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t710;
    *(uint8_t*)0x7fff001fedde = t711;
    *(uint8_t*)0x7fff001feddd = t712;
    *(uint8_t*)0x7fff001feddc = t713;
    *(uint8_t*)0x7fff001feddb = t714;
    *(uint8_t*)0x7fff001fedda = t715;
    *(uint8_t*)0x7fff001fedd9 = t716;
    *(uint64_t*)0x7fff001fedd8 = v7430;

    // 0x141cd4e19: cmp rsi, rax
    *(bytes<0>*)<sym> = t717;

    // 0x141cd4e1f: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t718;
    *(uint8_t*)0x7fff001fee2f = t718;

    // 0x141cd4e4b: mov ecx, ebx
    *(bytes<0>*)<sym> = t719;

    // 0x141cd4e61: cmp rsi, rax
    *(bytes<0>*)<sym> = t720;

    // 0x141cd4e67: mov dword ptr [rbp - 0x6c], edx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t721;
    *(uint32_t*)0x7fff001fedc4 = t722;

    // 0x141cd4e79: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7760;

    // 0x141cd4e84: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7778;

    // 0x141cd4e91: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7793;

    // 0x141cd4ec5: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t723;
    *(uint8_t*)0x7fff001fecce = t724;
    *(uint8_t*)0x7fff001feccd = t725;
    *(uint8_t*)0x7fff001feccc = t726;
    *(uint8_t*)0x7fff001feccb = t727;
    *(uint8_t*)0x7fff001fecca = t728;
    *(uint8_t*)0x7fff001fecc9 = t729;
    *(uint64_t*)0x7fff001fecc8 = v7836;

    // 0x141cd4ecf: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xe9;
    *(uint8_t*)0x7fff001fed66 = 0x15;
    *(uint8_t*)0x7fff001fed65 = 0x51;
    *(uint8_t*)0x7fff001fed64 = 0x53;
    *(uint8_t*)0x7fff001fed63 = 0xeb;
    *(uint8_t*)0x7fff001fed62 = 0x34;
    *(uint8_t*)0x7fff001fed61 = 0x7c;
    *(uint64_t*)0x7fff001fed60 = v7851;

    // 0x141cd4eda: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t730;
    *(uint8_t*)0x7fff001fede6 = t731;
    *(uint8_t*)0x7fff001fede5 = t732;
    *(uint8_t*)0x7fff001fede4 = t733;
    *(uint8_t*)0x7fff001fede3 = t734;
    *(uint8_t*)0x7fff001fede2 = t735;
    *(uint8_t*)0x7fff001fede1 = t736;
    *(uint64_t*)0x7fff001fede0 = v7864;

    // 0x141cd4ee2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t737;
    *(uint8_t*)0x7fff001fecfe = t738;
    *(uint8_t*)0x7fff001fecfd = t739;
    *(uint8_t*)0x7fff001fecfc = t740;
    *(uint8_t*)0x7fff001fecfb = t741;
    *(uint8_t*)0x7fff001fecfa = t742;
    *(uint8_t*)0x7fff001fecf9 = t743;
    *(uint64_t*)0x7fff001fecf8 = v7877;

    // 0x141cd4ef1: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t744;
    *(uint8_t*)0x7fff001fedae = t745;
    *(uint8_t*)0x7fff001fedad = t746;
    *(uint8_t*)0x7fff001fedac = t747;
    *(uint8_t*)0x7fff001fedab = t748;
    *(uint8_t*)0x7fff001fedaa = t749;
    *(uint8_t*)0x7fff001feda9 = t750;
    *(uint64_t*)0x7fff001feda8 = v7892;

    // 0x141cd4eff: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t751;
    *(uint8_t*)0x7fff001fedb6 = t752;
    *(uint8_t*)0x7fff001fedb5 = t753;
    *(uint8_t*)0x7fff001fedb4 = t754;
    *(uint8_t*)0x7fff001fedb3 = t755;
    *(uint8_t*)0x7fff001fedb2 = t756;
    *(uint8_t*)0x7fff001fedb1 = t757;
    *(uint64_t*)0x7fff001fedb0 = v7905;

    // 0x141cd4f0a: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x3d;
    *(uint64_t*)0x7fff001fec88 = v7918;

    // 0x141cd4f18: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t758;
    *(uint8_t*)0x7fff001fecd6 = t759;
    *(uint8_t*)0x7fff001fecd5 = t760;
    *(uint8_t*)0x7fff001fecd4 = t761;
    *(uint8_t*)0x7fff001fecd3 = t762;
    *(uint8_t*)0x7fff001fecd2 = t763;
    *(uint8_t*)0x7fff001fecd1 = t764;
    *(uint64_t*)0x7fff001fecd0 = v7931;

    // 0x141cd4f26: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t765;
    *(uint8_t*)0x7fff001fee0e = t766;
    *(uint8_t*)0x7fff001fee0d = t767;
    *(uint8_t*)0x7fff001fee0c = t768;
    *(uint8_t*)0x7fff001fee0b = t769;
    *(uint8_t*)0x7fff001fee0a = t770;
    *(uint8_t*)0x7fff001fee09 = t771;
    *(uint64_t*)0x7fff001fee08 = v7944;

    // 0x141cd4f31: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t772;
    *(uint8_t*)0x7fff001fecb6 = t773;
    *(uint8_t*)0x7fff001fecb5 = t774;
    *(uint8_t*)0x7fff001fecb4 = t775;
    *(uint8_t*)0x7fff001fecb3 = t776;
    *(uint8_t*)0x7fff001fecb2 = t777;
    *(uint8_t*)0x7fff001fecb1 = t778;
    *(uint64_t*)0x7fff001fecb0 = v7957;

    // 0x141cd4f3f: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7970;

    // 0x141cd4f4d: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v7983;

    // 0x141cd4f5b: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t779;
    *(uint8_t*)0x7fff001fec9e = t780;
    *(uint8_t*)0x7fff001fec9d = t781;
    *(uint8_t*)0x7fff001fec9c = t782;
    *(uint8_t*)0x7fff001fec9b = t783;
    *(uint8_t*)0x7fff001fec9a = t784;
    *(uint8_t*)0x7fff001fec99 = t785;
    *(uint64_t*)0x7fff001fec98 = v7996;

    // 0x141cd4f70: mov qword ptr [rax + r13], rcx
    *(uint64_t*)0x7fff001ff410 = v8011;

    // 0x141cd4fbc: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8083;

    // 0x141cd4ffb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8147;

    // 0x141cd503a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v8211;

    // 0x141cd5079: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8275;

    // 0x141cd5097: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6f75e16611e32a14;

    // 0x141cd5114: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8450;

    // 0x141cd5129: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8465;

    // 0x141cd5164: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed30 = v8465;

    // 0x141cd51ca: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8646;

    // 0x141cd5205: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed30 = v8646;

    // 0x141cd526b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8827;

    // 0x141cd534f: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fed3f = 0xd7;
    *(uint8_t*)0x7fff001fed3e = 0xf4;
    *(uint8_t*)0x7fff001fed3d = 0x6;
    *(uint8_t*)0x7fff001fed3c = 0x7a;
    *(uint8_t*)0x7fff001fed3b = 0xe8;
    *(uint8_t*)0x7fff001fed3a = 0x2f;
    *(uint8_t*)0x7fff001fed39 = 0x58;
    *(uint128_t*)0x7fff001fed30 = 0xd7f4067ae82f581a0000000000000000;

    // 0x141cd53ae: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8440;

    // 0x141cd53d8: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9249;

    // 0x141cd5443: mov qword ptr [rdx + rsi], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9249;

    // 0x141cd5468: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v7890;

    // 0x141cd54a2: mov word ptr [rsi + rdx], ax
    *(uint8_t*)0x7fff001fed31 = 0x3c;
    *(uint16_t*)0x7fff001fed30 = 0x3cf4;

    // 0x141cd55f9: cmp r11, rax
    *(bytes<0>*)<sym> = t786;

    // 0x141cd5600: and r9d, esi
    *(bytes<0>*)<sym> = t787;

    // 0x141cd567c: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9462;

    // 0x141cd5779: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10310;

    // 0x141cd5796: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10355;

    // 0x141cd57df: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10442;

    // 0x141cd582c: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe3850859e2974b86;

    // 0x141cd5833: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10553;

    // 0x141cd5869: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10610;

    // 0x141cd5877: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x3b;
    *(uint8_t*)0x7fff001fed06 = 0xf5;
    *(uint8_t*)0x7fff001fed05 = 0x4d;
    *(uint8_t*)0x7fff001fed04 = 0xb9;
    *(uint8_t*)0x7fff001fed03 = 0x6e;
    *(uint8_t*)0x7fff001fed02 = 0x8d;
    *(uint8_t*)0x7fff001fed01 = 0xb9;
    *(uint64_t*)0x7fff001fed00 = v10639;

    // 0x141cd5889: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t788;
    *(uint8_t*)0x7fff001fed16 = t789;
    *(uint8_t*)0x7fff001fed15 = t790;
    *(uint8_t*)0x7fff001fed14 = t791;
    *(uint8_t*)0x7fff001fed13 = t792;
    *(uint8_t*)0x7fff001fed12 = t793;
    *(uint8_t*)0x7fff001fed11 = t794;
    *(uint64_t*)0x7fff001fed10 = v10659;

    // 0x141cd58b7: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10710;

    // 0x141cd590f: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x53;
    *(uint8_t*)0x7fff001fedce = 0xdf;
    *(uint8_t*)0x7fff001fedcd = 0x70;
    *(uint8_t*)0x7fff001fedcc = 0xba;
    *(uint8_t*)0x7fff001fedcb = 0x5f;
    *(uint8_t*)0x7fff001fedca = 0xa3;
    *(uint8_t*)0x7fff001fedc9 = 0x3b;
    *(uint64_t*)0x7fff001fedc8 = v10812;

    // 0x141cd5936: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10869;

    // 0x141cd5986: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t795;
    *(uint8_t*)0x7fff001fedd6 = t796;
    *(uint8_t*)0x7fff001fedd5 = t797;
    *(uint8_t*)0x7fff001fedd4 = t798;
    *(uint8_t*)0x7fff001fedd3 = t799;
    *(uint8_t*)0x7fff001fedd2 = t800;
    *(uint8_t*)0x7fff001fedd1 = t801;
    *(uint64_t*)0x7fff001fedd0 = v10962;

    // 0x141cd59d8: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t802;
    *(uint8_t*)0x7fff001fedde = t803;
    *(uint8_t*)0x7fff001feddd = t804;
    *(uint8_t*)0x7fff001feddc = t805;
    *(uint8_t*)0x7fff001feddb = t806;
    *(uint8_t*)0x7fff001fedda = t807;
    *(uint8_t*)0x7fff001fedd9 = t808;
    *(uint64_t*)0x7fff001fedd8 = v11078;

    // 0x141cd59fa: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11109;

    // 0x141cd5aa7: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t802;
    *(uint8_t*)0x7fff001fee46 = t803;
    *(uint8_t*)0x7fff001fee45 = t804;
    *(uint8_t*)0x7fff001fee44 = t805;
    *(uint8_t*)0x7fff001fee43 = t806;
    *(uint8_t*)0x7fff001fee42 = t807;
    *(uint8_t*)0x7fff001fee41 = t808;
    *(uint64_t*)0x7fff001fee40 = v11078;

    // 0x141cd5aab: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t809;
    *(uint8_t*)0x7fff001fee4e = t810;
    *(uint8_t*)0x7fff001fee4d = t811;
    *(uint8_t*)0x7fff001fee4c = t812;
    *(uint8_t*)0x7fff001fee4b = t813;
    *(uint8_t*)0x7fff001fee4a = t814;
    *(uint8_t*)0x7fff001fee49 = t815;
    *(uint64_t*)0x7fff001fee48 = v11316;

    // 0x141cd5ada: mov ebx, esi
    *(bytes<0>*)<sym> = t816;

    // 0x141cd5ae7: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11389;

    // 0x141cd5b33: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t817;
    *(uint8_t*)0x7fff001fee76 = t818;
    *(uint8_t*)0x7fff001fee75 = t819;
    *(uint8_t*)0x7fff001fee74 = t820;
    *(uint8_t*)0x7fff001fee73 = t821;
    *(uint8_t*)0x7fff001fee72 = t822;
    *(uint8_t*)0x7fff001fee71 = t823;
    *(uint64_t*)0x7fff001fee70 = v11480;

    // 0x141cd5b82: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11360;

    // 0x141cd5b97: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v11597;

    // 0x141cd5bf0: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v11694;

    // 0x141cd5c78: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v11867;

    // 0x141cd5c87: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t824;
    *(uint8_t*)0x7fff001fef2e = t825;
    *(uint8_t*)0x7fff001fef2d = t826;
    *(uint8_t*)0x7fff001fef2c = t827;
    *(uint8_t*)0x7fff001fef2b = t828;
    *(uint8_t*)0x7fff001fef2a = t829;
    *(uint8_t*)0x7fff001fef29 = t830;
    *(uint64_t*)0x7fff001fef28 = v11886;

    // 0x141cd5cff: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t831;
    *(uint8_t*)0x7fff001fef36 = t832;
    *(uint8_t*)0x7fff001fef35 = t833;
    *(uint8_t*)0x7fff001fef34 = t834;
    *(uint8_t*)0x7fff001fef33 = t835;
    *(uint8_t*)0x7fff001fef32 = t836;
    *(uint8_t*)0x7fff001fef31 = t837;
    *(uint64_t*)0x7fff001fef30 = v12039;

    // 0x141cd5d0d: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v12066;

    // 0x141cd5d4e: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v12138;

    // 0x141cd5dde: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v12309;

    // 0x141cd5e61: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v12432;

    // 0x141cd5e98: mov esi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t722;

    // 0x141cd5ed1: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12604;

    // 0x141cd5ed9: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v12612;

    // 0x141cd5f7c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t838;
    *(uint8_t*)0x7fff001fefb6 = t839;
    *(uint8_t*)0x7fff001fefb5 = t840;
    *(uint8_t*)0x7fff001fefb4 = t841;
    *(uint8_t*)0x7fff001fefb3 = t842;
    *(uint8_t*)0x7fff001fefb2 = t843;
    *(uint8_t*)0x7fff001fefb1 = t844;
    *(uint64_t*)0x7fff001fefb0 = v12806;

    // 0x141cd6028: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v13015;

    // 0x141cd604b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v13045;

    // 0x141cd606e: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t845;
    *(uint8_t*)0x7fff001fefee = t846;
    *(uint8_t*)0x7fff001fefed = t847;
    *(uint8_t*)0x7fff001fefec = t848;
    *(uint8_t*)0x7fff001fefeb = t849;
    *(uint8_t*)0x7fff001fefea = t850;
    *(uint8_t*)0x7fff001fefe9 = t851;
    *(uint64_t*)0x7fff001fefe8 = v13076;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v13289;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff42f = 0x0;
    *(uint8_t*)0x7fff001ff42e = 0x0;
    *(uint8_t*)0x7fff001ff42d = 0x0;
    *(uint8_t*)0x7fff001ff42c = 0x0;
    *(uint8_t*)0x7fff001ff42b = 0x0;
    *(uint8_t*)0x7fff001ff42a = 0x0;
    *(uint8_t*)0x7fff001ff429 = 0x0;
    *(uint128_t*)0x7fff001ff428 = 0x0;
    *(uint8_t*)0x7fff001ff427 = 0x0;
    *(uint8_t*)0x7fff001ff426 = 0x0;
    *(uint8_t*)0x7fff001ff425 = 0x0;
    *(uint8_t*)0x7fff001ff424 = 0x0;
    *(uint8_t*)0x7fff001ff423 = 0x0;
    *(uint8_t*)0x7fff001ff422 = 0x0;
    *(uint8_t*)0x7fff001ff421 = 0x0;
    *(uint8_t*)0x7fff001ff420 = 0x0;
    *(uint8_t*)0x7fff001ff41f = 0x0;
    *(uint8_t*)0x7fff001ff41e = 0x0;
    *(uint8_t*)0x7fff001ff41d = 0x0;
    *(uint8_t*)0x7fff001ff41c = 0x0;
    *(uint8_t*)0x7fff001ff41b = 0x0;
    *(uint8_t*)0x7fff001ff41a = 0x0;
    *(uint8_t*)0x7fff001ff419 = 0x0;
    *(uint128_t*)0x7fff001ff418 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t852;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff417 = v2644;
    *(uint8_t*)0x7fff001ff416 = v2645;
    *(uint8_t*)0x7fff001ff415 = v2646;
    *(uint8_t*)0x7fff001ff414 = v2647;
    *(uint8_t*)0x7fff001ff413 = v2648;
    *(uint8_t*)0x7fff001ff412 = v2649;
    *(uint8_t*)0x7fff001ff411 = v2650;
    *(uint8_t*)0x7fff001ff40f = v12815;
    *(uint8_t*)0x7fff001ff40e = v12816;
    *(uint8_t*)0x7fff001ff40d = v12817;
    *(uint8_t*)0x7fff001ff40c = v12818;
    *(uint8_t*)0x7fff001ff40b = v12819;
    *(uint8_t*)0x7fff001ff40a = v12820;
    *(uint8_t*)0x7fff001ff409 = v12821;
    *(uint128_t*)0x7fff001ff408 = v13375;
    *(uint8_t*)0x7fff001ff407 = 0x0;
    *(uint8_t*)0x7fff001ff406 = 0x0;
    *(uint8_t*)0x7fff001ff405 = 0x0;
    *(uint8_t*)0x7fff001ff404 = 0x0;
    *(uint8_t*)0x7fff001ff403 = 0x0;
    *(uint8_t*)0x7fff001ff402 = 0x0;
    *(uint8_t*)0x7fff001ff401 = 0x0;
    *(uint8_t*)0x7fff001ff400 = 0x0;
    *(uint8_t*)0x7fff001ff3ff = 0x0;
    *(uint8_t*)0x7fff001ff3fe = 0x0;
    *(uint8_t*)0x7fff001ff3fd = 0x0;
    *(uint8_t*)0x7fff001ff3fc = 0x0;
    *(uint8_t*)0x7fff001ff3fb = 0x0;
    *(uint8_t*)0x7fff001ff3fa = 0x0;
    *(uint8_t*)0x7fff001ff3f9 = 0x0;
    *(uint128_t*)0x7fff001ff3f8 = 0x0;
    *(uint8_t*)0x7fff001ff3f7 = 0x0;
    *(uint8_t*)0x7fff001ff3f6 = 0x0;
    *(uint8_t*)0x7fff001ff3f5 = 0x0;
    *(uint8_t*)0x7fff001ff3f4 = 0x0;
    *(uint8_t*)0x7fff001ff3f3 = 0x0;
    *(uint8_t*)0x7fff001ff3f2 = 0x0;
    *(uint8_t*)0x7fff001ff3f1 = 0x0;
    *(uint8_t*)0x7fff001ff3f0 = 0x0;
    *(uint128_t*)0x7fff001ff3e8 = 0x0;
    *(uint8_t*)0x7fff001ff3e7 = 0x0;
    *(uint8_t*)0x7fff001ff3e6 = 0x0;
    *(uint8_t*)0x7fff001ff3e5 = 0x0;
    *(uint8_t*)0x7fff001ff3e4 = 0x0;
    *(uint8_t*)0x7fff001ff3e3 = 0x0;
    *(uint8_t*)0x7fff001ff3e2 = 0x0;
    *(uint8_t*)0x7fff001ff3e1 = 0x0;
    *(uint8_t*)0x7fff001ff3e0 = 0x0;
    *(uint8_t*)0x7fff001ff3df = 0x0;
    *(uint8_t*)0x7fff001ff3de = 0x0;
    *(uint8_t*)0x7fff001ff3dd = 0x0;
    *(uint8_t*)0x7fff001ff3dc = 0x0;
    *(uint8_t*)0x7fff001ff3db = 0x0;
    *(uint8_t*)0x7fff001ff3da = 0x0;
    *(uint8_t*)0x7fff001ff3d9 = 0x0;
    *(uint128_t*)0x7fff001ff3d8 = 0x0;
    *(uint8_t*)0x7fff001ff3d7 = 0x0;
    *(uint8_t*)0x7fff001ff3d6 = 0x0;
    *(uint8_t*)0x7fff001ff3d5 = 0x0;
    *(uint8_t*)0x7fff001ff3d4 = 0x0;
    *(uint8_t*)0x7fff001ff3d3 = 0x0;
    *(uint8_t*)0x7fff001ff3d2 = 0x0;
    *(uint8_t*)0x7fff001ff3d1 = 0x0;
    *(uint8_t*)0x7fff001ff3d0 = 0x0;
    *(uint8_t*)0x7fff001ff3cf = 0x0;
    *(uint8_t*)0x7fff001ff3ce = 0x0;
    *(uint8_t*)0x7fff001ff3cd = 0x0;
    *(uint8_t*)0x7fff001ff3cc = 0x0;
    *(uint8_t*)0x7fff001ff3cb = 0x0;
    *(uint8_t*)0x7fff001ff3ca = 0x0;
    *(uint8_t*)0x7fff001ff3c9 = 0x0;
    *(uint128_t*)0x7fff001ff3c8 = 0x0;
    *(uint8_t*)0x7fff001ff3c7 = 0x0;
    *(uint8_t*)0x7fff001ff3c6 = 0x0;
    *(uint8_t*)0x7fff001ff3c5 = 0x0;
    *(uint8_t*)0x7fff001ff3c4 = 0x0;
    *(uint8_t*)0x7fff001ff3c3 = 0x0;
    *(uint8_t*)0x7fff001ff3c2 = 0x0;
    *(uint8_t*)0x7fff001ff3c1 = 0x0;
    *(uint8_t*)0x7fff001ff3c0 = 0x0;
    *(uint8_t*)0x7fff001ff3bf = 0x0;
    *(uint8_t*)0x7fff001ff3be = 0x0;
    *(uint8_t*)0x7fff001ff3bd = 0x0;
    *(uint8_t*)0x7fff001ff3bc = 0x0;
    *(uint8_t*)0x7fff001ff3bb = 0x0;
    *(uint8_t*)0x7fff001ff3ba = 0x0;
    *(uint8_t*)0x7fff001ff3b9 = 0x0;
    *(uint128_t*)0x7fff001ff3b8 = 0x0;
    *(uint8_t*)0x7fff001ff3b7 = 0x0;
    *(uint8_t*)0x7fff001ff3b6 = 0x0;
    *(uint8_t*)0x7fff001ff3b5 = 0x0;
    *(uint8_t*)0x7fff001ff3b4 = 0x0;
    *(uint8_t*)0x7fff001ff3b3 = 0x0;
    *(uint8_t*)0x7fff001ff3b2 = 0x0;
    *(uint8_t*)0x7fff001ff3b1 = 0x0;
    *(uint8_t*)0x7fff001ff3b0 = 0x0;
    *(uint8_t*)0x7fff001ff3af = 0x0;
    *(uint8_t*)0x7fff001ff3ae = 0x0;
    *(uint8_t*)0x7fff001ff3ad = 0x0;
    *(uint8_t*)0x7fff001ff3ac = 0x0;
    *(uint8_t*)0x7fff001ff3ab = 0x0;
    *(uint8_t*)0x7fff001ff3aa = 0x0;
    *(uint8_t*)0x7fff001ff3a9 = 0x0;
    *(uint128_t*)0x7fff001ff3a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t853;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff3a7 = v2494;
    *(uint8_t*)0x7fff001ff3a6 = v2495;
    *(uint8_t*)0x7fff001ff3a5 = v2496;
    *(uint8_t*)0x7fff001ff3a4 = v2497;
    *(uint8_t*)0x7fff001ff3a3 = v2498;
    *(uint8_t*)0x7fff001ff3a2 = v2499;
    *(uint8_t*)0x7fff001ff3a1 = v2500;
    *(uint8_t*)0x7fff001ff3a0 = v2501;
    *(uint8_t*)0x7fff001ff39f = v2483;
    *(uint8_t*)0x7fff001ff39e = v2484;
    *(uint8_t*)0x7fff001ff39d = v2485;
    *(uint8_t*)0x7fff001ff39c = v2486;
    *(uint8_t*)0x7fff001ff39b = v2487;
    *(uint8_t*)0x7fff001ff39a = v2488;
    *(uint8_t*)0x7fff001ff399 = v2489;
    *(uint128_t*)0x7fff001ff398 = v13586;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t854;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff397 = v12075;
    *(uint8_t*)0x7fff001ff396 = v12076;
    *(uint8_t*)0x7fff001ff395 = v12077;
    *(uint8_t*)0x7fff001ff394 = v12078;
    *(uint8_t*)0x7fff001ff393 = v12079;
    *(uint8_t*)0x7fff001ff392 = v12080;
    *(uint8_t*)0x7fff001ff391 = v12081;
    *(uint8_t*)0x7fff001ff390 = v12082;
    *(uint8_t*)0x7fff001ff38f = v12048;
    *(uint8_t*)0x7fff001ff38e = v12049;
    *(uint8_t*)0x7fff001ff38d = v12050;
    *(uint8_t*)0x7fff001ff38c = v12051;
    *(uint8_t*)0x7fff001ff38b = v12052;
    *(uint8_t*)0x7fff001ff38a = v12053;
    *(uint8_t*)0x7fff001ff389 = v12054;
    *(uint128_t*)0x7fff001ff388 = v13617;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t855;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff387 = v11889;
    *(uint8_t*)0x7fff001ff386 = v11890;
    *(uint8_t*)0x7fff001ff385 = v11891;
    *(uint8_t*)0x7fff001ff384 = v11892;
    *(uint8_t*)0x7fff001ff383 = v11893;
    *(uint8_t*)0x7fff001ff382 = v11894;
    *(uint8_t*)0x7fff001ff381 = v11895;
    *(uint8_t*)0x7fff001ff380 = v11896;
    *(uint8_t*)0x7fff001ff37f = v2431;
    *(uint8_t*)0x7fff001ff37e = v2432;
    *(uint8_t*)0x7fff001ff37d = v2433;
    *(uint8_t*)0x7fff001ff37c = v2434;
    *(uint8_t*)0x7fff001ff37b = v2435;
    *(uint8_t*)0x7fff001ff37a = v2436;
    *(uint8_t*)0x7fff001ff379 = v2437;
    *(uint128_t*)0x7fff001ff378 = v13648;
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x0;
    *(uint8_t*)0x7fff001ff373 = 0x0;
    *(uint8_t*)0x7fff001ff372 = 0x0;
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint8_t*)0x7fff001ff370 = 0x0;
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint128_t*)0x7fff001ff368 = 0x0;
    *(uint8_t*)0x7fff001ff367 = 0x0;
    *(uint8_t*)0x7fff001ff366 = 0x0;
    *(uint8_t*)0x7fff001ff365 = 0x0;
    *(uint8_t*)0x7fff001ff364 = 0x0;
    *(uint8_t*)0x7fff001ff363 = 0x0;
    *(uint8_t*)0x7fff001ff362 = 0x0;
    *(uint8_t*)0x7fff001ff361 = 0x0;
    *(uint8_t*)0x7fff001ff360 = 0x0;
    *(uint8_t*)0x7fff001ff35f = 0x0;
    *(uint8_t*)0x7fff001ff35e = 0x0;
    *(uint8_t*)0x7fff001ff35d = 0x0;
    *(uint8_t*)0x7fff001ff35c = 0x1;
    *(uint8_t*)0x7fff001ff35b = 0x40;
    *(uint8_t*)0x7fff001ff35a = 0x0;
    *(uint8_t*)0x7fff001ff359 = 0x3d;
    *(uint128_t*)0x7fff001ff358 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint8_t*)0x7fff001ff350 = 0x0;
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint128_t*)0x7fff001ff348 = 0x0;
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x7f;
    *(uint8_t*)0x7fff001ff344 = 0xff;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x1f;
    *(uint8_t*)0x7fff001ff341 = 0xf0;
    *(uint8_t*)0x7fff001ff340 = 0x0;
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint128_t*)0x7fff001ff338 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint8_t*)0x7fff001ff330 = 0x0;
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x2;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint8_t*)0x7fff001ff310 = 0x0;
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint128_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t856;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2d7 = v2143;
    *(uint8_t*)0x7fff001ff2d6 = v2144;
    *(uint8_t*)0x7fff001ff2d5 = v2145;
    *(uint8_t*)0x7fff001ff2d4 = v2146;
    *(uint8_t*)0x7fff001ff2d3 = v2147;
    *(uint8_t*)0x7fff001ff2d2 = v2148;
    *(uint8_t*)0x7fff001ff2d1 = v2149;
    *(uint8_t*)0x7fff001ff2d0 = v2150;
    *(uint8_t*)0x7fff001ff2cf = v11489;
    *(uint8_t*)0x7fff001ff2ce = v11490;
    *(uint8_t*)0x7fff001ff2cd = v11491;
    *(uint8_t*)0x7fff001ff2cc = v11492;
    *(uint8_t*)0x7fff001ff2cb = v11493;
    *(uint8_t*)0x7fff001ff2ca = v11494;
    *(uint8_t*)0x7fff001ff2c9 = v11495;
    *(uint128_t*)0x7fff001ff2c8 = v13979;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t857;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2a7 = v11338;
    *(uint8_t*)0x7fff001ff2a6 = v11339;
    *(uint8_t*)0x7fff001ff2a5 = v11340;
    *(uint8_t*)0x7fff001ff2a4 = v11341;
    *(uint8_t*)0x7fff001ff2a3 = v11342;
    *(uint8_t*)0x7fff001ff2a2 = v11343;
    *(uint8_t*)0x7fff001ff2a1 = v11344;
    *(uint8_t*)0x7fff001ff29f = v11327;
    *(uint8_t*)0x7fff001ff29e = v11328;
    *(uint8_t*)0x7fff001ff29d = v11329;
    *(uint8_t*)0x7fff001ff29c = v11330;
    *(uint8_t*)0x7fff001ff29b = v11331;
    *(uint8_t*)0x7fff001ff29a = v11332;
    *(uint8_t*)0x7fff001ff299 = v11333;
    *(uint128_t*)0x7fff001ff298 = v14070;

    // 0x1429ac1f3: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff29f = t858;
    *(uint8_t*)0x7fff001ff29e = t859;
    *(uint8_t*)0x7fff001ff29d = t860;
    *(uint8_t*)0x7fff001ff29c = t861;
    *(uint8_t*)0x7fff001ff29b = t862;
    *(uint8_t*)0x7fff001ff29a = t863;
    *(uint8_t*)0x7fff001ff299 = t864;
    *(uint64_t*)0x7fff001ff298 = v14125;

    // 0x1429ac204: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff43f = t865;
    *(uint8_t*)0x7fff001ff43e = t866;
    *(uint8_t*)0x7fff001ff43d = t867;
    *(uint8_t*)0x7fff001ff43c = t868;
    *(uint8_t*)0x7fff001ff43b = t869;
    *(uint8_t*)0x7fff001ff43a = t870;
    *(uint8_t*)0x7fff001ff439 = t871;
    *(uint64_t*)0x7fff001ff438 = v14146;

    // 0x141154f8d: push rbp
    *(uint8_t*)0x7fff001ff287 = t872;
    *(uint8_t*)0x7fff001ff286 = t873;
    *(uint8_t*)0x7fff001ff285 = t874;
    *(uint8_t*)0x7fff001ff284 = t875;
    *(uint8_t*)0x7fff001ff283 = t876;
    *(uint8_t*)0x7fff001ff282 = t877;
    *(uint8_t*)0x7fff001ff281 = t878;
    *(uint64_t*)0x7fff001ff280 = v13285;

    // 0x141154fe2: cmp r14, rsi
    *(bytes<0>*)<sym> = t879;

    // 0x141154fe5: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff27f = t880;
    *(uint8_t*)0x7fff001ff27f = t880;

    // 0x141154ff6: cmp r14, rsi
    *(bytes<0>*)<sym> = t881;

    // 0x14115500a: cmp r14, rsi
    *(bytes<0>*)<sym> = t882;

    // 0x141155021: cmp r14, rsi
    *(bytes<0>*)<sym> = t883;

    // 0x141155028: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint64_t*)0x7fff001ff188 = v14325;

    // 0x14115506e: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001ff277 = t884;
    *(uint8_t*)0x7fff001ff276 = t885;
    *(uint8_t*)0x7fff001ff275 = t886;
    *(uint8_t*)0x7fff001ff274 = t887;
    *(uint8_t*)0x7fff001ff273 = t888;
    *(uint8_t*)0x7fff001ff272 = t889;
    *(uint8_t*)0x7fff001ff271 = t890;
    *(uint64_t*)0x7fff001ff270 = v14408;

    // 0x1411550b4: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001ff1a7 = t891;
    *(uint8_t*)0x7fff001ff1a6 = t892;
    *(uint8_t*)0x7fff001ff1a5 = t893;
    *(uint8_t*)0x7fff001ff1a4 = t894;
    *(uint8_t*)0x7fff001ff1a3 = t895;
    *(uint8_t*)0x7fff001ff1a2 = t896;
    *(uint8_t*)0x7fff001ff1a1 = t897;
    *(uint64_t*)0x7fff001ff1a0 = v14498;

    // 0x1411550cf: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001ff19f = t898;
    *(uint8_t*)0x7fff001ff19e = t899;
    *(uint8_t*)0x7fff001ff19d = t900;
    *(uint8_t*)0x7fff001ff19c = t901;
    *(uint8_t*)0x7fff001ff19b = t902;
    *(uint8_t*)0x7fff001ff19a = t903;
    *(uint8_t*)0x7fff001ff199 = t904;
    *(uint64_t*)0x7fff001ff198 = v14529;

    // 0x1411550e0: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001ff197 = t905;
    *(uint8_t*)0x7fff001ff196 = t906;
    *(uint8_t*)0x7fff001ff195 = t907;
    *(uint8_t*)0x7fff001ff194 = t908;
    *(uint8_t*)0x7fff001ff193 = t909;
    *(uint8_t*)0x7fff001ff192 = t910;
    *(uint8_t*)0x7fff001ff191 = t911;
    *(uint64_t*)0x7fff001ff190 = v14550;

    // 0x1411550ee: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001ff187 = t912;
    *(uint8_t*)0x7fff001ff186 = t913;
    *(uint8_t*)0x7fff001ff185 = t914;
    *(uint8_t*)0x7fff001ff184 = t915;
    *(uint8_t*)0x7fff001ff183 = t916;
    *(uint8_t*)0x7fff001ff182 = t917;
    *(uint8_t*)0x7fff001ff181 = t918;
    *(uint64_t*)0x7fff001ff180 = v14569;

    // 0x14115510c: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141155115: cmp rsi, r9
    *(bytes<0>*)<sym> = v14475;

    // 0x14115512d: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001ff25f = 0xf1;
    *(uint8_t*)0x7fff001ff25e = 0x54;
    *(uint8_t*)0x7fff001ff25d = 0x58;
    *(uint8_t*)0x7fff001ff25c = 0x6a;
    *(uint8_t*)0x7fff001ff25b = 0x30;
    *(uint8_t*)0x7fff001ff25a = 0xa1;
    *(uint8_t*)0x7fff001ff259 = 0xa2;
    *(uint64_t*)0x7fff001ff258 = v14676;

    // 0x14115518b: cmp r14, rax
    *(bytes<0>*)<sym> = t919;

    // 0x141155197: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint64_t*)0x7fff001ff1d0 = v14801;

    // 0x1411551bf: imul ebx, esi, 0xbeda0
    *(bytes<0>*)<sym> = t920;

    // 0x1411551c5: add ebx, edx
    *(bytes<0>*)<sym> = t921;

    // 0x1411551d4: mov esi, r9d
    *(bytes<0>*)<sym> = t922;

    // 0x1411551d7: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001ff1b7 = v13629;
    *(uint8_t*)0x7fff001ff1b6 = v13630;
    *(uint8_t*)0x7fff001ff1b5 = v13631;
    *(uint8_t*)0x7fff001ff1b4 = v13632;
    *(uint8_t*)0x7fff001ff1b3 = v13633;
    *(uint8_t*)0x7fff001ff1b2 = v13634;
    *(uint8_t*)0x7fff001ff1b1 = v13635;
    *(uint64_t*)0x7fff001ff1b0 = v14816;

    // 0x1411551de: shl esi, 0x14
    *(bytes<0>*)<sym> = t923;

    // 0x1411551ee: sub esi, r9d
    *(bytes<0>*)<sym> = t924;

    // 0x1411551f1: add edx, esi
    *(bytes<0>*)<sym> = t925;

    // 0x1411551fe: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001ff1c7 = t926;
    *(uint8_t*)0x7fff001ff1c6 = t927;
    *(uint8_t*)0x7fff001ff1c5 = t928;
    *(uint8_t*)0x7fff001ff1c4 = t929;
    *(uint8_t*)0x7fff001ff1c3 = t930;
    *(uint8_t*)0x7fff001ff1c2 = t931;
    *(uint8_t*)0x7fff001ff1c1 = t932;
    *(uint64_t*)0x7fff001ff1c0 = v14910;

    // 0x14115520c: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001ff1cf = t933;
    *(uint8_t*)0x7fff001ff1ce = t934;
    *(uint8_t*)0x7fff001ff1cd = t935;
    *(uint8_t*)0x7fff001ff1cc = t936;
    *(uint8_t*)0x7fff001ff1cb = t937;
    *(uint8_t*)0x7fff001ff1ca = t938;
    *(uint8_t*)0x7fff001ff1c9 = t939;
    *(uint64_t*)0x7fff001ff1c8 = v14937;

    // 0x141155223: adc edx, ebx
    *(bytes<0>*)<sym> = t940;

    // 0x141155249: shl edx, 0x1e
    *(bytes<0>*)<sym> = t941;

    // 0x141155253: or r9d, edx
    *(bytes<0>*)<sym> = t942;

    // 0x141155267: and eax, 0x24aaa415
    *(bytes<0>*)<sym> = t943;

    // 0x14115526c: cmp rbx, r11
    *(bytes<0>*)<sym> = t944;

    // 0x14115526f: adc r9d, 0
    *(bytes<0>*)<sym> = t945;

    // 0x141155276: cmp rbx, rcx
    *(bytes<0>*)<sym> = t946;

    // 0x141155279: sbb r9d, eax
    *(bytes<0>*)<sym> = t947;

    // 0x14115527c: add r9d, 0x1255520a
    *(bytes<0>*)<sym> = t948;

    // 0x14115528a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001ff1bf = t949;
    *(uint8_t*)0x7fff001ff1be = t950;
    *(uint8_t*)0x7fff001ff1bd = t951;
    *(uint8_t*)0x7fff001ff1bc = t952;
    *(uint8_t*)0x7fff001ff1bb = t953;
    *(uint8_t*)0x7fff001ff1ba = t954;
    *(uint8_t*)0x7fff001ff1b9 = t955;
    *(uint64_t*)0x7fff001ff1b8 = v15115;

    // 0x141155298: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x1;
    *(uint8_t*)0x7fff001ff1ab = 0x40;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x3d;
    *(uint64_t*)0x7fff001ff1a8 = v15133;

    // 0x1411552f5: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001ff1df = t956;
    *(uint8_t*)0x7fff001ff1de = t957;
    *(uint8_t*)0x7fff001ff1dd = t958;
    *(uint8_t*)0x7fff001ff1dc = t959;
    *(uint8_t*)0x7fff001ff1db = t960;
    *(uint8_t*)0x7fff001ff1da = t961;
    *(uint8_t*)0x7fff001ff1d9 = t962;
    *(uint64_t*)0x7fff001ff1d8 = v15232;

    // 0x1411553f7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x40fbcdbefab99fc3;

    // 0x1411554e9: mov ebx, r14d
    *(bytes<0>*)<sym> = t963;

    // 0x1411554ec: and ebx, r10d
    *(bytes<0>*)<sym> = t964;

    // 0x1411554ef: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001ff1ff = t965;
    *(uint8_t*)0x7fff001ff1fe = t966;
    *(uint8_t*)0x7fff001ff1fd = t967;
    *(uint8_t*)0x7fff001ff1fc = t968;
    *(uint8_t*)0x7fff001ff1fb = t969;
    *(uint8_t*)0x7fff001ff1fa = t970;
    *(uint8_t*)0x7fff001ff1f9 = t971;
    *(uint64_t*)0x7fff001ff1f8 = v15831;

    // 0x141155513: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x7f;
    *(uint8_t*)0x7fff001ff23c = 0xff;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x1f;
    *(uint8_t*)0x7fff001ff239 = 0xf2;
    *(uint64_t*)0x7fff001ff238 = v14207;

    // 0x14115551a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff267 = t972;
    *(uint8_t*)0x7fff001ff266 = t973;
    *(uint8_t*)0x7fff001ff265 = t974;
    *(uint8_t*)0x7fff001ff264 = t975;
    *(uint8_t*)0x7fff001ff263 = t976;
    *(uint8_t*)0x7fff001ff262 = t977;
    *(uint8_t*)0x7fff001ff261 = t978;
    *(uint64_t*)0x7fff001ff260 = v15896;

    // 0x141155522: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001ff217 = t979;
    *(uint8_t*)0x7fff001ff216 = t980;
    *(uint8_t*)0x7fff001ff215 = t981;
    *(uint8_t*)0x7fff001ff214 = t982;
    *(uint8_t*)0x7fff001ff213 = t983;
    *(uint8_t*)0x7fff001ff212 = t984;
    *(uint8_t*)0x7fff001ff211 = t985;
    *(uint64_t*)0x7fff001ff210 = v15909;

    // 0x14115552d: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001ff1f7 = t986;
    *(uint8_t*)0x7fff001ff1f6 = t987;
    *(uint8_t*)0x7fff001ff1f5 = t988;
    *(uint8_t*)0x7fff001ff1f4 = t989;
    *(uint8_t*)0x7fff001ff1f3 = t990;
    *(uint8_t*)0x7fff001ff1f2 = t991;
    *(uint8_t*)0x7fff001ff1f1 = t992;
    *(uint64_t*)0x7fff001ff1f0 = v15922;

    // 0x14115553b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001ff1e7 = t993;
    *(uint8_t*)0x7fff001ff1e6 = t994;
    *(uint8_t*)0x7fff001ff1e5 = t995;
    *(uint8_t*)0x7fff001ff1e4 = t996;
    *(uint8_t*)0x7fff001ff1e3 = t997;
    *(uint8_t*)0x7fff001ff1e2 = t998;
    *(uint8_t*)0x7fff001ff1e1 = t999;
    *(uint64_t*)0x7fff001ff1e0 = v15935;

    // 0x141155549: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint64_t*)0x7fff001ff200 = v15948;

    // 0x14115555a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint64_t*)0x7fff001ff1e8 = v15963;

    // 0x14115558c: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint64_t*)0x7fff001ff218 = v16018;

    // 0x14115559a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001ff20f = 0x9b;
    *(uint8_t*)0x7fff001ff20e = 0xb1;
    *(uint8_t*)0x7fff001ff20d = 0x9c;
    *(uint8_t*)0x7fff001ff20c = 0xac;
    *(uint8_t*)0x7fff001ff20b = 0x8c;
    *(uint8_t*)0x7fff001ff20a = 0xca;
    *(uint8_t*)0x7fff001ff209 = 0xe1;
    *(uint64_t*)0x7fff001ff208 = v16047;

    // 0x14115564e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001ff22f = 0x13;
    *(uint8_t*)0x7fff001ff22e = 0x57;
    *(uint8_t*)0x7fff001ff22d = 0xc8;
    *(uint8_t*)0x7fff001ff22c = 0xd7;
    *(uint8_t*)0x7fff001ff22b = 0xae;
    *(uint8_t*)0x7fff001ff22a = 0x2a;
    *(uint8_t*)0x7fff001ff229 = 0x73;
    *(uint64_t*)0x7fff001ff228 = v16258;

    // 0x14115566c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001ff227 = 0xfa;
    *(uint8_t*)0x7fff001ff226 = 0x30;
    *(uint8_t*)0x7fff001ff225 = 0xba;
    *(uint8_t*)0x7fff001ff224 = 0xa6;
    *(uint8_t*)0x7fff001ff223 = 0x39;
    *(uint8_t*)0x7fff001ff222 = 0xf4;
    *(uint8_t*)0x7fff001ff221 = 0xdf;
    *(uint64_t*)0x7fff001ff220 = v16298;

    // 0x1411556af: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001ff237 = 0xca;
    *(uint8_t*)0x7fff001ff236 = 0x34;
    *(uint8_t*)0x7fff001ff235 = 0xf3;
    *(uint8_t*)0x7fff001ff234 = 0xa1;
    *(uint8_t*)0x7fff001ff233 = 0x38;
    *(uint8_t*)0x7fff001ff232 = 0x7;
    *(uint8_t*)0x7fff001ff231 = 0x12;
    *(uint64_t*)0x7fff001ff230 = v16378;

    // 0x1411556b3: mov ecx, r15d
    *(bytes<0>*)<sym> = t1000;

    // 0x1411556c6: movzx ecx, cl
    *(bytes<0>*)<sym> = t1001;
    *(bytes<0>*)<sym> = t1002;

    // 0x1411556c9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff26f = t1003;
    *(uint8_t*)0x7fff001ff26e = t1004;
    *(uint8_t*)0x7fff001ff26d = t1005;
    *(uint8_t*)0x7fff001ff26c = t1006;
    *(uint8_t*)0x7fff001ff26b = t1007;
    *(uint8_t*)0x7fff001ff26a = t1008;
    *(uint8_t*)0x7fff001ff269 = t1009;
    *(uint64_t*)0x7fff001ff268 = v16420;

    // 0x14115571b: mov qword ptr [rcx + rdi], r8
    *(uint64_t*)0x7fff001ff178 = v16508;

    // 0x141155722: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint64_t*)0x7fff001ff270 = v16521;

    // 0x141155736: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001ff257 = t1010;
    *(uint8_t*)0x7fff001ff256 = t1011;
    *(uint8_t*)0x7fff001ff255 = t1012;
    *(uint8_t*)0x7fff001ff254 = t1013;
    *(uint8_t*)0x7fff001ff253 = t1014;
    *(uint8_t*)0x7fff001ff252 = t1015;
    *(uint8_t*)0x7fff001ff251 = t1016;
    *(uint64_t*)0x7fff001ff250 = v16105;

    // 0x141155740: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001ff24f = t1017;
    *(uint8_t*)0x7fff001ff24e = t1018;
    *(uint8_t*)0x7fff001ff24d = t1019;
    *(uint8_t*)0x7fff001ff24c = t1020;
    *(uint8_t*)0x7fff001ff24b = t1021;
    *(uint8_t*)0x7fff001ff24a = t1022;
    *(uint8_t*)0x7fff001ff249 = t1023;
    *(uint64_t*)0x7fff001ff248 = v16437;

    // 0x14115583b: mov r15d, r8d
    *(bytes<0>*)<sym> = t1024;

    // 0x141155841: mov ebx, r14d
    *(bytes<0>*)<sym> = t963;

    // 0x14115585f: movzx eax, r15b
    *(bytes<0>*)<sym> = t1025;
    *(bytes<0>*)<sym> = t1026;

    // 0x141155863: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001ff247 = t1027;
    *(uint8_t*)0x7fff001ff246 = t1028;
    *(uint8_t*)0x7fff001ff245 = t1029;
    *(uint8_t*)0x7fff001ff244 = t1030;
    *(uint8_t*)0x7fff001ff243 = t1031;
    *(uint8_t*)0x7fff001ff242 = t1032;
    *(uint8_t*)0x7fff001ff241 = t1033;
    *(uint64_t*)0x7fff001ff240 = v16916;

    // 0x1411558b5: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001ff17f = t1034;
    *(uint8_t*)0x7fff001ff17e = t1035;
    *(uint8_t*)0x7fff001ff17d = t1036;
    *(uint8_t*)0x7fff001ff17c = t1037;
    *(uint8_t*)0x7fff001ff17b = t1038;
    *(uint8_t*)0x7fff001ff17a = t1039;
    *(uint8_t*)0x7fff001ff179 = t1040;
    *(uint64_t*)0x7fff001ff178 = v16997;

    // 0x1411558fc: movzx esi, bl
    *(bytes<0>*)<sym> = t1041;
    *(bytes<0>*)<sym> = t1042;

    // 0x141155901: and ecx, 1
    *(bytes<0>*)<sym> = t1043;

    // 0x141155995: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001ff29f = t1044;
    *(uint8_t*)0x7fff001ff29e = t1045;
    *(uint8_t*)0x7fff001ff29d = t1046;
    *(uint8_t*)0x7fff001ff29c = t1047;
    *(uint8_t*)0x7fff001ff29b = t1048;
    *(uint8_t*)0x7fff001ff29a = t1049;
    *(uint8_t*)0x7fff001ff299 = t1050;
    *(uint64_t*)0x7fff001ff298 = v17107;

    // 0x141155998: mov qword ptr [r14 + 8], r9
    *(uint8_t*)0x7fff001ff2a7 = t1051;
    *(uint8_t*)0x7fff001ff2a6 = t1052;
    *(uint8_t*)0x7fff001ff2a5 = t1053;
    *(uint8_t*)0x7fff001ff2a4 = t1054;
    *(uint8_t*)0x7fff001ff2a3 = t1055;
    *(uint8_t*)0x7fff001ff2a2 = t1056;
    *(uint8_t*)0x7fff001ff2a1 = t1057;
    *(uint64_t*)0x7fff001ff2a0 = v17233;

    // 0x14115599c: mov qword ptr [r14 + 0x30], r8
    *(uint8_t*)0x7fff001ff2cf = t1058;
    *(uint8_t*)0x7fff001ff2ce = t1059;
    *(uint8_t*)0x7fff001ff2cd = t1060;
    *(uint8_t*)0x7fff001ff2cc = t1061;
    *(uint8_t*)0x7fff001ff2cb = t1062;
    *(uint8_t*)0x7fff001ff2ca = t1063;
    *(uint8_t*)0x7fff001ff2c9 = t1064;
    *(uint64_t*)0x7fff001ff2c8 = v17285;

    // 0x1411559a9: movzx esi, bl
    *(bytes<0>*)<sym> = t1065;
    *(bytes<0>*)<sym> = t1066;

    // 0x1411559c7: mov qword ptr [r14 + 0xf0], r9
    *(uint8_t*)0x7fff001ff38f = t1067;
    *(uint8_t*)0x7fff001ff38e = t1068;
    *(uint8_t*)0x7fff001ff38d = t1069;
    *(uint8_t*)0x7fff001ff38c = t1070;
    *(uint8_t*)0x7fff001ff38b = t1071;
    *(uint8_t*)0x7fff001ff38a = t1072;
    *(uint8_t*)0x7fff001ff389 = t1073;
    *(uint64_t*)0x7fff001ff388 = v17394;

    // 0x1411559f9: mov qword ptr [r14 + 0x100], rsi
    *(uint8_t*)0x7fff001ff39f = t1074;
    *(uint8_t*)0x7fff001ff39e = t1075;
    *(uint8_t*)0x7fff001ff39d = t1076;
    *(uint8_t*)0x7fff001ff39c = t1077;
    *(uint8_t*)0x7fff001ff39b = t1078;
    *(uint8_t*)0x7fff001ff39a = t1079;
    *(uint8_t*)0x7fff001ff399 = t1080;
    *(uint64_t*)0x7fff001ff398 = v17461;

    // 0x141155a0e: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001ff3ef = t1081;
    *(uint8_t*)0x7fff001ff3ee = t1082;
    *(uint8_t*)0x7fff001ff3ed = t1083;
    *(uint8_t*)0x7fff001ff3ec = t1084;
    *(uint8_t*)0x7fff001ff3eb = t1085;
    *(uint8_t*)0x7fff001ff3ea = t1086;
    *(uint8_t*)0x7fff001ff3e9 = t1087;
    *(uint64_t*)0x7fff001ff3e8 = v17486;

    // 0x141155a2d: mov qword ptr [r14 + 0x170], rdx
    *(uint8_t*)0x7fff001ff40f = t1088;
    *(uint8_t*)0x7fff001ff40e = t1089;
    *(uint8_t*)0x7fff001ff40d = t1090;
    *(uint8_t*)0x7fff001ff40c = t1091;
    *(uint8_t*)0x7fff001ff40b = t1092;
    *(uint8_t*)0x7fff001ff40a = t1093;
    *(uint8_t*)0x7fff001ff409 = t1094;
    *(uint64_t*)0x7fff001ff408 = v17521;

    // 0x141155a60: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001ff437 = t1095;
    *(uint8_t*)0x7fff001ff436 = t1096;
    *(uint8_t*)0x7fff001ff435 = t1097;
    *(uint8_t*)0x7fff001ff434 = t1098;
    *(uint8_t*)0x7fff001ff433 = t1099;
    *(uint8_t*)0x7fff001ff432 = t1100;
    *(uint8_t*)0x7fff001ff431 = t1101;
    *(uint64_t*)0x7fff001ff430 = v17576;

    // 0x1403f751e: call 0x14038d18e
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x1;
    *(uint8_t*)0x7fff001ff293 = 0x40;
    *(uint8_t*)0x7fff001ff292 = 0x3f;
    *(uint8_t*)0x7fff001ff291 = 0x75;
    *(uint64_t*)0x7fff001ff290 = 0x1403f7523;
```
