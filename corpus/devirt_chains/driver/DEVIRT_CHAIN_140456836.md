# Devirtualized pseudocode — chain driver_140456836

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140456836` |
| seed | `0x47ecae06b864a600` |
| insns_emulated | `4000` |
| expected_insns | `6404` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142924c29` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3644 |
| raw mem_writes | 2625 |
| stmts after lifting | 6269 |
| constant-only writes before fold | 3845 |
| constant-only writes after fold  | 3845 |
| byte-stores coalesced | 278 |
| stmts killed by DCE | 2959 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0xb041388dda308c9a
   r12 = 0xff00000000000000
   r13 = 0x7fff001fee40
   rsp = 0x7fff001febb0
   rip = 0x142924c30
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = zext<?>(v3041)
    t3 = concat(extract<63:8>(v2053), 0x1)
    t4 = zext<?>(v3067)
    t5 = concat(extract<63:8>(v3068), 0x1)
    t6 = concat(extract<63:8>(v3042), 0x6)
    t7 = zext<?>(v3109)
    t8 = concat(extract<63:8>(v3042), 0xc)
    t9 = concat(extract<63:8>(v3042), 0x4)
   t10 = concat(extract<63:8>(v3042), 0x5)
   t11 = concat(extract<63:8>(v2053), 0xfc)
   t12 = zext<?>(v3150)
   t13 = concat(extract<63:8>(v2053), 0xe0)
   t14 = concat(extract<63:8>(v2053), 0xe6)
   t15 = concat(extract<63:8>(v3110), 0x6)
   t16 = concat(extract<63:8>(v3151), 0x4)
   t17 = concat(extract<63:8>(v3042), 0x0)
   t18 = concat(extract<63:8>(v3042), 0x1)
   t19 = concat(extract<63:8>(v3042), 0xfe)
   t20 = concat(extract<63:8>(v3042), 0xff)
   t21 = concat(extract<63:8>(v3042), 0xc0)
   t22 = concat(extract<63:8>(v2053), 0x26)
   t23 = zext<?>(v4157)
   t24 = zext<?>(v4160)
   t25 = zext<?>(v4168)
   t26 = (v4176 & v4155)
   t27 = (v4169 + (v4178 * 0x8))
   t28 = (v4189 & v4191)
   t29 = (v4187 + v4191)
   t30 = (v4200 - v4193)
   t31 = (v4223 >> 0x26)
   t32 = zext<?>(v4232)
   t33 = (v4240 >> 0x23)
   t34 = zext<?>(v4249)
   t35 = zext<?>(v4252)
   t36 = zext<?>(v4260)
   t37 = zext<?>(v4263)
   t38 = zext<?>(v4271)
   t39 = (v4202 & v4353)
   t40 = (v4362 & v4353)
   t41 = (v4191 >> 0x26)
   t42 = zext<?>(v4386)
   t43 = zext<?>(v4405)
   t44 = zext<?>(v4433)
   t45 = zext<?>(v4442)
   t46 = zext<?>(v4450)
   t47 = (v4508 << 0x26)
   t48 = (v4510 | v4364)
   t49 = (v4737 & v4733)
   t50 = (v4735 >> 0x15)
   t51 = (v4775 & v4733)
   t52 = (v5070 >> 0x2a)
   t53 = zext<?>(v5079)
   t54 = zext<?>(v5117)
   t55 = zext<?>(v5142)
   t56 = (v5618 + v5620)
   t57 = (v5622 & v5632)
   t58 = (v5634 + v5634)
   t59 = (v5649 + v5620)
   t60 = (v5651 - v5641)
   t61 = (v5695 & v5697)
   t62 = (v5630 & v5697)
   t63 = (v5659 & v5697)
   t64 = (v5620 >> 0x26)
   t65 = concat(0x0, (((~(v5736) & ~(v5740)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v5744)
   t67 = zext<?>(v5747)
   t68 = zext<?>(v5750)
   t69 = (v5661 & v5697)
   t70 = concat(0x0, (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5799)
   t72 = zext<?>(v5830)
   t73 = zext<?>(v5839)
   t74 = (v5758 + v5681)
   t75 = zext<?>(v5856)
   t76 = (v5857 << 0x26)
   t77 = (v5848 + v5865)
   t78 = (v5872 - v5691)
   t79 = (v5980 + 0x18)
   t80 = (v5982 & v5697)
   t81 = zext<?>(v6007)
   t82 = (v6008 << 0x26)
   t83 = (v5990 - v5972)
   t84 = (v6023 + v6016)
   t85 = (v6731 ^ v6727)
   t86 = (v6733 * v6727)
   t87 = (v6744 >> 0x3c)
   t88 = (v6753 >> 0x20)
   t89 = (v6755 >> (zext<64>(extract<7:0>(v6746)) & 0x3f))
   t90 = (v6762 ^ v6740)
   t91 = (v6778 ^ v6776)
   t92 = (v6780 * v6776)
   t93 = (v6791 >> 0x3c)
   t94 = (v6800 >> 0x20)
   t95 = (v6802 >> (zext<64>(extract<7:0>(v6793)) & 0x3f))
   t96 = (v6769 * v6727)
   t97 = (v6809 ^ v6787)
   t98 = (v6820 * v6776)
   t99 = (v6816 ^ v6827)
  t100 = (v6840 ^ v6838)
  t101 = (v6842 * v6838)
  t102 = (v6853 >> 0x3c)
  t103 = (v6862 >> 0x20)
  t104 = (v6864 >> (zext<64>(extract<7:0>(v6855)) & 0x3f))
  t105 = (v6878 ^ v6831)
  t106 = (v6871 ^ v6849)
  t107 = (v6887 * v6838)
  t108 = (v6894 ^ v6827)
  t109 = (v6905 ^ v6898)
  t110 = (v6907 | v6880)
  t111 = concat(0x0, ((v6961 == 1) ? 0x1 : 0x0))
  t112 = (v6967 ^ v6965)
  t113 = (v6969 * v6965)
  t114 = (v6980 >> 0x3c)
  t115 = (v6989 >> 0x20)
  t116 = (v6991 >> (zext<64>(extract<7:0>(v6982)) & 0x3f))
  t117 = (v6998 ^ v6976)
  t118 = (v7005 * v6965)
  t119 = concat(0x0, (((v6961 == 1) ? 0x1 : 0x0) & 0x1))
  t120 = (v7012 ^ v6827)
  t121 = concat(0x0, ((v7045 == 1) ? 0x1 : 0x0))
  t122 = (v7051 ^ v7049)
  t123 = (v7053 * v7049)
  t124 = (v7064 >> 0x3c)
  t125 = (v7073 >> 0x20)
  t126 = (v7075 >> (zext<64>(extract<7:0>(v7066)) & 0x3f))
  t127 = (v7082 ^ v7060)
  t128 = (v7089 * v7049)
  t129 = (v7096 ^ v6827)
  t130 = (v7100 - v7107)
  t131 = (v7123 + v7115)
  t132 = zext<?>(v7134)
  t133 = zext<?>(v7137)
  t134 = (v7125 * v7138)
  t135 = (v7156 + v7107)
  t136 = -(v7281)
  t137 = (v7291 - v7160)
  t138 = (v7598 - v7318)
  t139 = (v7610 + v7600)
  t140 = (v7283 - v7630)
  t141 = (v7657 + v7649)
  t142 = (v8038 ^ v3402)
  t143 = -(v8115)
  t144 = (v8065 + v8134)
  t145 = (v8134 - v8150)
  t146 = (v8154 + v8162)
  t147 = (v8166 * v7138)
  t148 = (v8154 - v8168)
  t149 = (v8239 + v8229)
  t150 = (v7160 + v3263)
  t151 = (v8255 + v7630)
  t152 = (v8279 + v8271)
  t153 = (v8329 + v8150)
  t154 = (v8337 + v8168)
  t155 = (v8164 - v8168)
  t156 = (v8345 + v8370)
  t157 = (v8353 - v8370)
  t158 = (v8424 - v8417)
  t159 = (v8434 + v8426)
  t160 = (v8468 | v8363)
  t161 = (v8500 * v8436)
  t162 = (v8513 + v8507)
  t163 = (v8561 | v8466)
  t164 = (v8593 * v8575)
  t165 = (v8599 + v8595)
  t166 = (v8601 * v3361)
  t167 = (v8613 + v3374)
  t168 = (v8615 + v8627)
  t169 = (v8656 + v8673)
  t170 = (v9019 | v8363)
  t171 = (v9099 * v9109)
  t172 = (v9116 + v9091)
  t173 = (v9141 - v9139)
  t174 = (v9151 + v9139)
  t175 = (v9174 * v8575)
  t176 = (v9180 + v9176)
  t177 = (v9182 * v3415)
  t178 = concat(extract<63:8>(v9176), 0x0)
  t179 = (v9323 | v9017)
  t180 = (v9344 * v9337)
  t181 = (v9337 * v9350)
  t182 = extract<127:64>((zext<?>(v9337) * 0x82b78e0ac511fb82))
  t183 = (v9353 + v9346)
  t184 = (v9352 + v9365)
  t185 = ((v9375 + v9357) + zext<?>(v9369))
  t186 = (v9460 * v4517)
  t187 = (v9466 - v9453)
  t188 = (v9468 + v9476)
  t189 = (v9486 * v9478)
  t190 = (v9453 + v9488)
  t191 = (v9462 - v9492)
  t192 = (v9500 + v9476)
  t193 = (v9478 - v9488)
  t194 = (v9544 + v9536)
  t195 = (v9807 * v9017)
  t196 = (v9797 - v9815)
  t197 = (v9827 + v9819)
  t198 = (v9819 - v9837)
  t199 = (v9849 + v9841)
  t200 = (v9871 + v9863)
  t201 = (v9893 + v9885)
  t202 = (v9915 + v9815)
  t203 = (v9923 + v9837)
  t204 = (v9963 + v9955)
  t205 = (v9965 + v8304)
  t206 = (v14673 ^ v14669)
  t207 = (v14675 * v14669)
  t208 = (v14686 >> 0x3c)
  t209 = (v14695 >> 0x20)
  t210 = (v14697 >> (zext<64>(extract<7:0>(v14688)) & 0x3f))
  t211 = (v14704 ^ v14682)
  t212 = (v14720 ^ v14718)
  t213 = (v14722 * v14718)
  t214 = (v14733 >> 0x3c)
  t215 = (v14742 >> 0x20)
  t216 = (v14744 >> (zext<64>(extract<7:0>(v14735)) & 0x3f))
  t217 = (v14711 * v14669)
  t218 = (v14751 ^ v14729)
  t219 = (v14762 * v14718)
  t220 = (v14758 ^ v14769)
  t221 = (v14782 ^ v14780)
  t222 = (v14784 * v14780)
  t223 = (v14795 >> 0x3c)
  t224 = (v14804 >> 0x20)
  t225 = (v14806 >> (zext<64>(extract<7:0>(v14797)) & 0x3f))
  t226 = (v14820 ^ v14773)
  t227 = (v14813 ^ v14791)
  t228 = (v14842 * v14780)
  t229 = (v14849 ^ v14769)
  t230 = (v14860 ^ v14853)
  t231 = (v14862 | v14829)
  t232 = concat(0x0, ((v14896 == 1) ? 0x1 : 0x0))
  t233 = (v14902 ^ v14900)
  t234 = (v14906 * v14900)
  t235 = (v14917 >> 0x3c)
  t236 = (v14926 >> 0x20)
  t237 = (v14928 >> (zext<64>(extract<7:0>(v14919)) & 0x3f))
  t238 = (v14935 ^ v14913)
  t239 = (v14942 * v14900)
  t240 = (v14949 ^ v14769)
  t241 = (v14960 ^ v14953)
  t242 = concat(0x0, ((v14974 == 1) ? 0x1 : 0x0))
  t243 = (v14993 ^ v14991)
  t244 = (v14995 * v14991)
  t245 = (v15006 >> 0x3c)
  t246 = (v15015 >> 0x20)
  t247 = (v15017 >> (zext<64>(extract<7:0>(v15008)) & 0x3f))
  t248 = zext<?>(v15031)
  t249 = (v15024 ^ v15002)
  t250 = (v15050 * v14991)
  t251 = (v15057 ^ v14769)
  t252 = (v15061 - v14880)
  t253 = (v15076 + v15068)
  t254 = (v15078 * v15032)
  t255 = (v15094 ^ v15090)
  t256 = (v15096 * v15090)
  t257 = (v15107 >> 0x3c)
  t258 = (v15116 >> 0x20)
  t259 = (v15118 >> (zext<64>(extract<7:0>(v15109)) & 0x3f))
  t260 = (v15086 + v14880)
  t261 = (v15125 ^ v15103)
  t262 = (v15140 * v15090)
  t263 = (v15153 ^ v15151)
  t264 = (v15155 * v15151)
  t265 = (v15166 >> 0x3c)
  t266 = (v15175 >> 0x20)
  t267 = (v15177 >> (zext<64>(extract<7:0>(v15168)) & 0x3f))
  t268 = (v15184 ^ v15162)
  t269 = (v15191 * v15151)
  t270 = (v15147 ^ v15198)
  t271 = (v15209 ^ v15202)
  t272 = (v15233 ^ v15231)
  t273 = (v15235 * v15231)
  t274 = (v15246 >> 0x3c)
  t275 = (v15255 >> 0x20)
  t276 = (v15257 >> (zext<64>(extract<7:0>(v15248)) & 0x3f))
  t277 = (v15264 ^ v15242)
  t278 = (v15271 * v15231)
  t279 = (v15278 ^ v15198)
  t280 = (v15289 ^ v15282)
  t281 = (v15320 - v15132)
  t282 = (v15349 | v15291)
  t283 = concat(extract<63:8>(v14904), ((v15356 == 1) ? 0x1 : 0x0))
  t284 = concat(extract<63:8>(v14904), (((v15356 == 1) ? 0x1 : 0x0) & 0x1))
  t285 = (v15369 ^ v15367)
  t286 = (v15371 * v15367)
  t287 = (v15382 >> 0x3c)
  t288 = (v15391 >> 0x20)
  t289 = (v15393 >> (zext<64>(extract<7:0>(v15384)) & 0x3f))
  t290 = (v15400 ^ v15378)
  t291 = (v15407 * v15367)
  t292 = (v15414 ^ v15198)
  t293 = (v15425 ^ v15418)
  t294 = concat(0x0, ((v15432 == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v15450)
  t296 = zext<?>(v15453)
  t297 = (v15092 ^ v15474)
  t298 = (v15476 * v15474)
  t299 = (v15487 >> 0x3c)
  t300 = (v15496 >> 0x20)
  t301 = (v15498 >> (zext<64>(extract<7:0>(v15489)) & 0x3f))
  t302 = (v15505 ^ v15483)
  t303 = (v15512 * v15474)
  t304 = (v15519 ^ v15198)
  t305 = (v15541 - v15132)
  t306 = (v15543 - v15347)
  t307 = (v15559 + v15551)
  t308 = (v15347 + v15132)
  t309 = (v15561 * v15461)
  t310 = (v15569 + v15617)
  t311 = (v15715 - v15621)
  t312 = concat(extract<63:8>(v14904), 0x1)
  t313 = concat(extract<63:8>(v15621), 0x1)
  t314 = (v15971 * v15988)
  t315 = (v15994 >> 0x28)
  t316 = zext<?>(v16003)
  t317 = (v16026 & v16028)
  t318 = (v16037 & v16028)
  t319 = (0xffffffffffffffff + v15990)
  t320 = (v16061 & v16028)
  t321 = zext<?>(v16093)
  t322 = zext<?>(v16121)
  t323 = zext<?>(v16129)
  t324 = zext<?>(v16137)
  t325 = (v16154 + v15988)
  t326 = (v16156 >> 0x3f)
  t327 = zext<?>(v16171)
  t328 = concat(0x0, extract<7:0>(v16137))
  t329 = concat(0x0, (extract<7:0>(v16137) & extract<7:0>(v16164)))
  t330 = concat(0x0, ((extract<7:0>(v16137) & extract<7:0>(v16164)) ^ extract<7:0>(v16137)))
  t331 = (v16091 << 0x28)
  t332 = (v16202 | v16039)
  t333 = (v16218 ^ v16216)
  t334 = (v16220 * v16216)
  t335 = (v16231 >> 0x3c)
  t336 = (v16240 >> 0x20)
  t337 = (v16242 >> (zext<64>(extract<7:0>(v16233)) & 0x3f))
  t338 = (v16249 ^ v16227)
  t339 = (v16265 ^ v16263)
  t340 = (v16267 * v16263)
  t341 = (v16278 >> 0x3c)
  t342 = (v16287 >> 0x20)
  t343 = (v16289 >> (zext<64>(extract<7:0>(v16280)) & 0x3f))
  t344 = (v16256 * v16216)
  t345 = (v16296 ^ v16274)
  t346 = (v16307 * v16263)
  t347 = (v16303 ^ v16314)
  t348 = (v16327 ^ v16325)
  t349 = (v16329 * v16325)
  t350 = (v16340 >> 0x3c)
  t351 = (v16349 >> 0x20)
  t352 = (v16351 >> (zext<64>(extract<7:0>(v16342)) & 0x3f))
  t353 = (v16365 ^ v16318)
  t354 = (v16358 ^ v16336)
  t355 = (v16374 * v16325)
  t356 = (v16381 ^ v16314)
  t357 = (v16392 ^ v16385)
  t358 = (v16394 | v16367)
  t359 = (v16209 ^ v16408)
  t360 = (v16410 * v16408)
  t361 = (v16421 >> 0x3c)
  t362 = (v16430 >> 0x20)
  t363 = (v16432 >> (zext<64>(extract<7:0>(v16423)) & 0x3f))
  t364 = (v16439 ^ v16417)
  t365 = (v16446 * v16408)
  t366 = (v16453 ^ v16314)
  t367 = (v16464 ^ v16457)
  t368 = (v16466 | v16401)
  t369 = concat(0x0, ~(((extract<7:0>(v16137) & extract<7:0>(v16164)) ^ extract<7:0>(v16137))))
  t370 = concat(extract<63:8>(v16401), ((v16478 == 0) ? 0x1 : 0x0))
  t371 = concat(extract<63:8>(v16401), (((v16478 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16137) & extract<7:0>(v16164)) ^ extract<7:0>(v16137)))))
  t372 = concat(0x0, (((v16478 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16137) & extract<7:0>(v16164)) ^ extract<7:0>(v16137)))))
  t373 = concat(0x0, ((((v16478 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16137) & extract<7:0>(v16164)) ^ extract<7:0>(v16137)))) & extract<7:0>(v16164)))
  t374 = (v15738 + v15621)
  t375 = concat(0x0, (((((v16478 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16137) & extract<7:0>(v16164)) ^ extract<7:0>(v16137)))) & extract<7:0>(v16164)) ^ (((v16478 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16137) & extract<7:0>(v16164)) ^ extract<7:0>(v16137))))))
  t376 = zext<?>(v16660)
  t377 = zext<?>(v16672)
  t378 = (v16680 - v16545)
  t379 = (v16682 * v16673)
  t380 = (v16707 - v16545)
  t381 = (v16709 - v16690)
  t382 = (v16725 + v16717)
  t383 = (v16545 + v10016)
  t384 = (v16735 + v16690)
  t385 = (v16751 + v16743)
  t386 = (v16753 + v16770)
  t387 = (v16804 * v16806)
  t388 = (v16808 + v16816)
  t389 = (v16797 + v16832)
  t390 = (v16806 - v16836)
  t391 = (v16844 + v16812)
  t392 = (v16879 * v16881)
  t393 = (v16871 ^ v10231)
  t394 = (v16816 + v16887)
  t395 = (v16894 - v16883)
  t396 = (v16902 - v16832)
  t397 = (v16924 - v16883)
  t398 = (v16926 - v16920)
  t399 = (v16946 | v16694)
  t400 = (v16971 | v16973)
  t401 = (v16975 * v16942)
  t402 = (v16883 + v16836)
  t403 = (v16986 + v16920)
  t404 = (v17002 + v16994)
  t405 = (v17004 + v16982)
  t406 = (v17033 * v17035)
  t407 = (v17061 * v17035)
  t408 = (v17085 * v17083)
  t409 = (v17087 + v17037)
  t410 = (v17099 * v17035)
  t411 = (v17107 & v17105)
  t412 = (v17109 + v17101)
  t413 = (v17079 * v17031)
  t414 = (v17035 * v17083)
  t415 = (v17116 + v17151)
  t416 = (v17164 + v17124)
  t417 = (v17180 + v17124)
  t418 = (v16973 | v16918)
  t419 = (v17172 * v17190)
  t420 = (v17091 + v17197)
  t421 = (v17182 - v17197)
  t422 = (v17220 * v16964)
  t423 = (v17228 + v17212)
  t424 = concat(extract<63:8>(v17287), (v16659 ^ 0x1))
  t425 = zext<?>(v17304)
  t426 = (v17296 | v17305)
  t427 = (v17325 * v17307)
  t428 = (v17331 + v17327)
  t429 = (v17333 * v10055)
  t430 = (v17356 | v15211)
  t431 = (v17365 - v16887)
  t432 = concat(extract<63:8>(v17232), 0x0)
  t433 = (v17358 | v15291)
  t434 = concat(0xfc96466f8b7bd9, ((v17411 == 0) ? 0x1 : 0x0))
  t435 = concat(0xfc96466f8b7bd9, (((v17411 == 0) ? 0x1 : 0x0) & 0xd0))
  t436 = zext<?>(v17430)
  t437 = (v17431 | v16964)
  t438 = (v17433 * v17367)
  t439 = (v17440 + v16887)
  t440 = (v17594 | v14822)
  t441 = (v17603 - v17576)
  t442 = (v17605 + v17613)
  t443 = (v17596 | v14862)
  t444 = concat(extract<63:8>(v17615), ((v17630 == 0) ? 0x1 : 0x0))
  t445 = (v17643 * v17623)
  t446 = (v22699 + v17576)
  t447 = (v22736 - v22701)
  t448 = (v22720 + v22738)
  t449 = (v22726 + v22738)
  t450 = (v22732 + v22738)
  t451 = (v22756 - v22774)
  t452 = (v22764 - v22774)
  t453 = (v22774 + v22746)
  t454 = (v22778 * v22802)
  t455 = (v22786 - v22804)
  t456 = (v22794 + v22804)
  t457 = (v22824 + v22816)
  t458 = (v22826 + v22836)
  t459 = (v22859 * v22861)
  t460 = (v22867 * v22861)
  t461 = (v22873 + v22869)
  t462 = (v22883 + v22863)
  t463 = (v22875 * v22893)
  t464 = (v22885 + v22895)
  t465 = (v22918 * v22893)
  t466 = (v22924 + v22920)
  t467 = (v22926 * v10244)
  t468 = (v22942 * v22938)
  t469 = (v22938 + v22944)
  t470 = (v22948 + 0x1)
  t471 = (v22969 * v22967)
  t472 = (v22973 - v22963)
  t473 = (v22977 + v22967)
  t474 = (v22985 + 0x1)
  t475 = (v22987 * v22802)
  t476 = (v22994 + v22963)
  t477 = (v22971 + v22998)
  t478 = -(v22998)
  t479 = (v23022 + v23006)
  t480 = concat(extract<63:8>(v22963), 0x1)
  t481 = concat(extract<63:8>(v22963), 0xff)
  t482 = extract<63:56>(v2048)
  t483 = extract<55:48>(v2048)
  t484 = extract<47:40>(v2048)
  t485 = extract<39:32>(v2048)
  t486 = extract<31:24>(v2048)
  t487 = extract<23:16>(v2048)
  t488 = extract<15:8>(v2048)
  t489 = extract<63:56>(v2050)
  t490 = extract<55:48>(v2050)
  t491 = extract<47:40>(v2050)
  t492 = extract<39:32>(v2050)
  t493 = extract<31:24>(v2050)
  t494 = extract<23:16>(v2050)
  t495 = extract<15:8>(v2050)
  t496 = extract<63:56>(v2054)
  t497 = extract<55:48>(v2054)
  t498 = extract<47:40>(v2054)
  t499 = extract<39:32>(v2054)
  t500 = extract<31:24>(v2054)
  t501 = extract<23:16>(v2054)
  t502 = extract<15:8>(v2054)
  t503 = extract<63:56>(v2058)
  t504 = extract<55:48>(v2058)
  t505 = extract<47:40>(v2058)
  t506 = extract<39:32>(v2058)
  t507 = extract<31:24>(v2058)
  t508 = extract<23:16>(v2058)
  t509 = extract<15:8>(v2058)
  t510 = extract<63:56>(v2056)
  t511 = extract<55:48>(v2056)
  t512 = extract<47:40>(v2056)
  t513 = extract<39:32>(v2056)
  t514 = extract<31:24>(v2056)
  t515 = extract<23:16>(v2056)
  t516 = extract<15:8>(v2056)
  t517 = extract<63:56>(v2051)
  t518 = extract<55:48>(v2051)
  t519 = extract<47:40>(v2051)
  t520 = extract<39:32>(v2051)
  t521 = extract<31:24>(v2051)
  t522 = extract<23:16>(v2051)
  t523 = extract<15:8>(v2051)
  t524 = extract<63:56>(v2053)
  t525 = extract<55:48>(v2053)
  t526 = extract<47:40>(v2053)
  t527 = extract<39:32>(v2053)
  t528 = extract<31:24>(v2053)
  t529 = extract<23:16>(v2053)
  t530 = extract<15:8>(v2053)
  t531 = extract<63:56>(v2055)
  t532 = extract<55:48>(v2055)
  t533 = extract<47:40>(v2055)
  t534 = extract<39:32>(v2055)
  t535 = extract<31:24>(v2055)
  t536 = extract<23:16>(v2055)
  t537 = extract<15:8>(v2055)
  t538 = extract<63:56>(v2057)
  t539 = extract<55:48>(v2057)
  t540 = extract<47:40>(v2057)
  t541 = extract<39:32>(v2057)
  t542 = extract<31:24>(v2057)
  t543 = extract<23:16>(v2057)
  t544 = extract<15:8>(v2057)
  t545 = extract<63:56>(v2403)
  t546 = extract<55:48>(v2403)
  t547 = extract<47:40>(v2403)
  t548 = extract<39:32>(v2403)
  t549 = extract<31:24>(v2403)
  t550 = extract<23:16>(v2403)
  t551 = extract<15:8>(v2403)
  t552 = extract<63:56>(v2059)
  t553 = extract<55:48>(v2059)
  t554 = extract<47:40>(v2059)
  t555 = extract<39:32>(v2059)
  t556 = extract<31:24>(v2059)
  t557 = extract<23:16>(v2059)
  t558 = extract<15:8>(v2059)
  t559 = extract<63:56>(v2049)
  t560 = extract<55:48>(v2049)
  t561 = extract<47:40>(v2049)
  t562 = extract<39:32>(v2049)
  t563 = extract<31:24>(v2049)
  t564 = extract<23:16>(v2049)
  t565 = extract<15:8>(v2049)
  t566 = extract<31:0>(v3039)
  t567 = extract<31:0>(v3059)
  t568 = extract<31:0>(v3101)
  t569 = extract<31:0>(v3142)
  t570 = extract<63:56>(v3318)
  t571 = extract<55:48>(v3318)
  t572 = extract<47:40>(v3318)
  t573 = extract<39:32>(v3318)
  t574 = extract<31:24>(v3318)
  t575 = extract<23:16>(v3318)
  t576 = extract<15:8>(v3318)
  t577 = extract<63:56>(v3335)
  t578 = extract<55:48>(v3335)
  t579 = extract<47:40>(v3335)
  t580 = extract<39:32>(v3335)
  t581 = extract<31:24>(v3335)
  t582 = extract<23:16>(v3335)
  t583 = extract<15:8>(v3335)
  t584 = extract<63:56>(v3361)
  t585 = extract<55:48>(v3361)
  t586 = extract<47:40>(v3361)
  t587 = extract<39:32>(v3361)
  t588 = extract<31:24>(v3361)
  t589 = extract<23:16>(v3361)
  t590 = extract<15:8>(v3361)
  t591 = extract<63:56>(v3374)
  t592 = extract<55:48>(v3374)
  t593 = extract<47:40>(v3374)
  t594 = extract<39:32>(v3374)
  t595 = extract<31:24>(v3374)
  t596 = extract<23:16>(v3374)
  t597 = extract<15:8>(v3374)
  t598 = extract<63:56>(v3389)
  t599 = extract<55:48>(v3389)
  t600 = extract<47:40>(v3389)
  t601 = extract<39:32>(v3389)
  t602 = extract<31:24>(v3389)
  t603 = extract<23:16>(v3389)
  t604 = extract<15:8>(v3389)
  t605 = extract<63:56>(v3402)
  t606 = extract<55:48>(v3402)
  t607 = extract<47:40>(v3402)
  t608 = extract<39:32>(v3402)
  t609 = extract<31:24>(v3402)
  t610 = extract<23:16>(v3402)
  t611 = extract<15:8>(v3402)
  t612 = extract<63:56>(v3415)
  t613 = extract<55:48>(v3415)
  t614 = extract<47:40>(v3415)
  t615 = extract<39:32>(v3415)
  t616 = extract<31:24>(v3415)
  t617 = extract<23:16>(v3415)
  t618 = extract<15:8>(v3415)
  t619 = extract<63:56>(v3428)
  t620 = extract<55:48>(v3428)
  t621 = extract<47:40>(v3428)
  t622 = extract<39:32>(v3428)
  t623 = extract<31:24>(v3428)
  t624 = extract<23:16>(v3428)
  t625 = extract<15:8>(v3428)
  t626 = extract<63:56>(v3441)
  t627 = extract<55:48>(v3441)
  t628 = extract<47:40>(v3441)
  t629 = extract<39:32>(v3441)
  t630 = extract<31:24>(v3441)
  t631 = extract<23:16>(v3441)
  t632 = extract<15:8>(v3441)
  t633 = extract<63:56>(v3454)
  t634 = extract<55:48>(v3454)
  t635 = extract<47:40>(v3454)
  t636 = extract<39:32>(v3454)
  t637 = extract<31:24>(v3454)
  t638 = extract<23:16>(v3454)
  t639 = extract<15:8>(v3454)
  t640 = extract<63:56>(v3493)
  t641 = extract<55:48>(v3493)
  t642 = extract<47:40>(v3493)
  t643 = extract<39:32>(v3493)
  t644 = extract<31:24>(v3493)
  t645 = extract<23:16>(v3493)
  t646 = extract<15:8>(v3493)
  t647 = extract<63:56>(v3865)
  t648 = extract<55:48>(v3865)
  t649 = extract<47:40>(v3865)
  t650 = extract<39:32>(v3865)
  t651 = extract<31:24>(v3865)
  t652 = extract<23:16>(v3865)
  t653 = extract<15:8>(v3865)
  t654 = extract<63:56>(v3909)
  t655 = extract<55:48>(v3909)
  t656 = extract<47:40>(v3909)
  t657 = extract<39:32>(v3909)
  t658 = extract<31:24>(v3909)
  t659 = extract<23:16>(v3909)
  t660 = extract<15:8>(v3909)
  t661 = extract<31:0>(v4155)
  t662 = (v4157 & 0x7ffff)
  t663 = (v4160 << 0x3)
  t664 = extract<63:56>(v4204)
  t665 = extract<55:48>(v4204)
  t666 = extract<47:40>(v4204)
  t667 = extract<39:32>(v4204)
  t668 = extract<31:24>(v4204)
  t669 = extract<23:16>(v4204)
  t670 = extract<15:8>(v4204)
  t671 = (extract<31:0>(v4225) & 0x7ffff)
  t672 = extract<31:0>(v4242)
  t673 = (v4249 & 0x7)
  t674 = extract<31:0>((v4253 + (v4233 * 0x8)))
  t675 = (extract<31:0>(v4242) & 0x1fc00000)
  t676 = (v4263 | v4260)
  t677 = (v4187 - v4169)
  t678 = (v4271 + zext<?>(v4380))
  t679 = (v4355 - v4187)
  t680 = ((v4386 + extract<31:0>(v4371)) + zext<?>(v4397))
  t681 = (v4355 - v4364)
  t682 = extract<63:56>(v4364)
  t683 = extract<55:48>(v4364)
  t684 = extract<47:40>(v4364)
  t685 = extract<39:32>(v4364)
  t686 = extract<31:24>(v4364)
  t687 = extract<23:16>(v4364)
  t688 = extract<15:8>(v4364)
  t689 = (v4405 - zext<?>(v4416))
  t690 = (v4386 & extract<31:0>(v4371))
  t691 = (v4433 - v4442)
  t692 = extract<63:56>(v4451)
  t693 = extract<55:48>(v4451)
  t694 = extract<47:40>(v4451)
  t695 = extract<39:32>(v4451)
  t696 = extract<31:24>(v4450)
  t697 = extract<23:16>(v4450)
  t698 = extract<15:8>(v4450)
  t699 = extract<63:56>(v4517)
  t700 = extract<55:48>(v4517)
  t701 = extract<47:40>(v4517)
  t702 = extract<39:32>(v4517)
  t703 = extract<31:24>(v4517)
  t704 = extract<23:16>(v4517)
  t705 = extract<15:8>(v4517)
  t706 = (0x1fffff & extract<31:0>(v5072))
  t707 = extract<31:0>(v4782)
  t708 = (extract<31:0>(v5072) >> 0x15)
  t709 = (v5699 - v5706)
  t710 = extract<31:0>((v5742 + v5720))
  t711 = extract<31:0>((0x1f91a86 + (v5745 * 0x2)))
  t712 = (v5747 & 0x139a428)
  t713 = (v5758 - v5713)
  t714 = (extract<31:0>(v5780) | v5750)
  t715 = (v5713 - v5632)
  t716 = extract<63:56>(v5815)
  t717 = extract<55:48>(v5815)
  t718 = extract<47:40>(v5815)
  t719 = extract<39:32>(v5815)
  t720 = extract<31:24>(v5815)
  t721 = extract<23:16>(v5815)
  t722 = extract<15:8>(v5815)
  t723 = ((extract<31:0>(v5742) + extract<31:0>(v5720)) + zext<?>(v5809))
  t724 = (v5830 - v5799)
  t725 = (v5839 + 0x3995f57)
  t726 = (v5990 - v4364)
  t727 = (v4450 + zext<?>(v5999))
  t728 = (v7023 - v7030)
  t729 = (((v6961 == 1) ? 0x1 : 0x0) & 0x1)
  t730 = zext<?>(v7133)
  t731 = (extract<31:0>(v7047) & v7134)
  t732 = extract<63:56>(v7138)
  t733 = extract<55:48>(v7138)
  t734 = extract<47:40>(v7138)
  t735 = extract<39:32>(v7138)
  t736 = extract<31:24>(v7137)
  t737 = extract<23:16>(v7137)
  t738 = extract<15:8>(v7137)
  t739 = extract<63:56>(v7630)
  t740 = extract<55:48>(v7630)
  t741 = extract<47:40>(v7630)
  t742 = extract<39:32>(v7630)
  t743 = extract<31:24>(v7630)
  t744 = extract<23:16>(v7630)
  t745 = extract<15:8>(v7630)
  t746 = extract<63:56>(v8304)
  t747 = extract<55:48>(v8304)
  t748 = extract<47:40>(v8304)
  t749 = extract<39:32>(v8304)
  t750 = extract<31:24>(v8304)
  t751 = extract<23:16>(v8304)
  t752 = extract<15:8>(v8304)
  t753 = extract<63:56>(v8475)
  t754 = extract<55:48>(v8475)
  t755 = extract<47:40>(v8475)
  t756 = extract<39:32>(v8475)
  t757 = extract<31:24>(v8475)
  t758 = extract<23:16>(v8475)
  t759 = extract<15:8>(v8475)
  t760 = extract<63:56>(v8890)
  t761 = extract<55:48>(v8890)
  t762 = extract<47:40>(v8890)
  t763 = extract<39:32>(v8890)
  t764 = extract<31:24>(v8890)
  t765 = extract<23:16>(v8890)
  t766 = extract<15:8>(v8890)
  t767 = extract<63:56>(v8405)
  t768 = extract<55:48>(v8405)
  t769 = extract<47:40>(v8405)
  t770 = extract<39:32>(v8405)
  t771 = extract<31:24>(v8405)
  t772 = extract<23:16>(v8405)
  t773 = extract<15:8>(v8405)
  t774 = extract<63:56>(v8521)
  t775 = extract<55:48>(v8521)
  t776 = extract<47:40>(v8521)
  t777 = extract<39:32>(v8521)
  t778 = extract<31:24>(v8521)
  t779 = extract<23:16>(v8521)
  t780 = extract<15:8>(v8521)
  t781 = extract<63:56>(v8609)
  t782 = extract<55:48>(v8609)
  t783 = extract<47:40>(v8609)
  t784 = extract<39:32>(v8609)
  t785 = extract<31:24>(v8609)
  t786 = extract<23:16>(v8609)
  t787 = extract<15:8>(v8609)
  t788 = extract<63:56>(v8690)
  t789 = extract<55:48>(v8690)
  t790 = extract<47:40>(v8690)
  t791 = extract<39:32>(v8690)
  t792 = extract<31:24>(v8690)
  t793 = extract<23:16>(v8690)
  t794 = extract<15:8>(v8690)
  t795 = extract<63:56>(v9120)
  t796 = extract<55:48>(v9120)
  t797 = extract<47:40>(v9120)
  t798 = extract<39:32>(v9120)
  t799 = extract<31:24>(v9120)
  t800 = extract<23:16>(v9120)
  t801 = extract<15:8>(v9120)
  t802 = extract<63:56>(v9155)
  t803 = extract<55:48>(v9155)
  t804 = extract<47:40>(v9155)
  t805 = extract<39:32>(v9155)
  t806 = extract<31:24>(v9155)
  t807 = extract<23:16>(v9155)
  t808 = extract<15:8>(v9155)
  t809 = extract<63:56>(v9190)
  t810 = extract<55:48>(v9190)
  t811 = extract<47:40>(v9190)
  t812 = extract<39:32>(v9190)
  t813 = extract<31:24>(v9190)
  t814 = extract<23:16>(v9190)
  t815 = extract<15:8>(v9190)
  t816 = extract<63:56>(v9558)
  t817 = extract<55:48>(v9558)
  t818 = extract<47:40>(v9558)
  t819 = extract<39:32>(v9558)
  t820 = extract<31:24>(v9558)
  t821 = extract<23:16>(v9558)
  t822 = extract<15:8>(v9558)
  t823 = extract<63:56>(v9989)
  t824 = extract<55:48>(v9989)
  t825 = extract<47:40>(v9989)
  t826 = extract<39:32>(v9989)
  t827 = extract<31:24>(v9989)
  t828 = extract<23:16>(v9989)
  t829 = extract<15:8>(v9989)
  t830 = extract<63:56>(v10016)
  t831 = extract<55:48>(v10016)
  t832 = extract<47:40>(v10016)
  t833 = extract<39:32>(v10016)
  t834 = extract<31:24>(v10016)
  t835 = extract<23:16>(v10016)
  t836 = extract<15:8>(v10016)
  t837 = extract<63:56>(v10029)
  t838 = extract<55:48>(v10029)
  t839 = extract<47:40>(v10029)
  t840 = extract<39:32>(v10029)
  t841 = extract<31:24>(v10029)
  t842 = extract<23:16>(v10029)
  t843 = extract<15:8>(v10029)
  t844 = extract<63:56>(v10042)
  t845 = extract<55:48>(v10042)
  t846 = extract<47:40>(v10042)
  t847 = extract<39:32>(v10042)
  t848 = extract<31:24>(v10042)
  t849 = extract<23:16>(v10042)
  t850 = extract<15:8>(v10042)
  t851 = extract<63:56>(v10055)
  t852 = extract<55:48>(v10055)
  t853 = extract<47:40>(v10055)
  t854 = extract<39:32>(v10055)
  t855 = extract<31:24>(v10055)
  t856 = extract<23:16>(v10055)
  t857 = extract<15:8>(v10055)
  t858 = extract<63:56>(v10068)
  t859 = extract<55:48>(v10068)
  t860 = extract<47:40>(v10068)
  t861 = extract<39:32>(v10068)
  t862 = extract<31:24>(v10068)
  t863 = extract<23:16>(v10068)
  t864 = extract<15:8>(v10068)
  t865 = extract<63:56>(v10218)
  t866 = extract<55:48>(v10218)
  t867 = extract<47:40>(v10218)
  t868 = extract<39:32>(v10218)
  t869 = extract<31:24>(v10218)
  t870 = extract<23:16>(v10218)
  t871 = extract<15:8>(v10218)
  t872 = extract<63:56>(v10231)
  t873 = extract<55:48>(v10231)
  t874 = extract<47:40>(v10231)
  t875 = extract<39:32>(v10231)
  t876 = extract<31:24>(v10231)
  t877 = extract<23:16>(v10231)
  t878 = extract<15:8>(v10231)
  t879 = extract<63:56>(v10244)
  t880 = extract<55:48>(v10244)
  t881 = extract<47:40>(v10244)
  t882 = extract<39:32>(v10244)
  t883 = extract<31:24>(v10244)
  t884 = extract<23:16>(v10244)
  t885 = extract<15:8>(v10244)
  t886 = extract<63:56>(v10257)
  t887 = extract<55:48>(v10257)
  t888 = extract<47:40>(v10257)
  t889 = extract<39:32>(v10257)
  t890 = extract<31:24>(v10257)
  t891 = extract<23:16>(v10257)
  t892 = extract<15:8>(v10257)
  t893 = extract<63:56>(v10270)
  t894 = extract<55:48>(v10270)
  t895 = extract<47:40>(v10270)
  t896 = extract<39:32>(v10270)
  t897 = extract<31:24>(v10270)
  t898 = extract<23:16>(v10270)
  t899 = extract<15:8>(v10270)
  t900 = extract<63:56>(v10309)
  t901 = extract<55:48>(v10309)
  t902 = extract<47:40>(v10309)
  t903 = extract<39:32>(v10309)
  t904 = extract<31:24>(v10309)
  t905 = extract<23:16>(v10309)
  t906 = extract<15:8>(v10309)
  t907 = extract<63:56>(v14822)
  t908 = extract<55:48>(v14822)
  t909 = extract<47:40>(v14822)
  t910 = extract<39:32>(v14822)
  t911 = extract<31:24>(v14822)
  t912 = extract<23:16>(v14822)
  t913 = extract<15:8>(v14822)
  t914 = extract<63:56>(v14862)
  t915 = extract<55:48>(v14862)
  t916 = extract<47:40>(v14862)
  t917 = extract<39:32>(v14862)
  t918 = extract<31:24>(v14862)
  t919 = extract<23:16>(v14862)
  t920 = extract<15:8>(v14862)
  t921 = extract<63:56>(v14969)
  t922 = extract<55:48>(v14969)
  t923 = extract<47:40>(v14969)
  t924 = extract<39:32>(v14969)
  t925 = extract<31:24>(v14969)
  t926 = extract<23:16>(v14969)
  t927 = extract<15:8>(v14969)
  t928 = (extract<31:0>(v14989) & extract<31:0>(v14898))
  t929 = extract<63:56>(v15032)
  t930 = extract<55:48>(v15032)
  t931 = extract<47:40>(v15032)
  t932 = extract<39:32>(v15032)
  t933 = extract<31:24>(v15031)
  t934 = extract<23:16>(v15031)
  t935 = extract<15:8>(v15031)
  t936 = extract<63:56>(v15211)
  t937 = extract<55:48>(v15211)
  t938 = extract<47:40>(v15211)
  t939 = extract<39:32>(v15211)
  t940 = extract<31:24>(v15211)
  t941 = extract<23:16>(v15211)
  t942 = extract<15:8>(v15211)
  t943 = extract<63:56>(v15291)
  t944 = extract<55:48>(v15291)
  t945 = extract<47:40>(v15291)
  t946 = extract<39:32>(v15291)
  t947 = extract<31:24>(v15291)
  t948 = extract<23:16>(v15291)
  t949 = extract<15:8>(v15291)
  t950 = extract<63:56>(v15427)
  t951 = extract<55:48>(v15427)
  t952 = extract<47:40>(v15427)
  t953 = extract<39:32>(v15427)
  t954 = extract<31:24>(v15427)
  t955 = extract<23:16>(v15427)
  t956 = extract<15:8>(v15427)
  t957 = (((v15356 == 1) ? 0x1 : 0x0) & 0x1)
  t958 = zext<?>(v15449)
  t959 = (extract<31:0>(v15447) & v15450)
  t960 = extract<63:56>(v15454)
  t961 = extract<55:48>(v15454)
  t962 = extract<47:40>(v15454)
  t963 = extract<39:32>(v15454)
  t964 = extract<31:24>(v15453)
  t965 = extract<23:16>(v15453)
  t966 = extract<15:8>(v15453)
  t967 = extract<63:56>(v15523)
  t968 = extract<55:48>(v15523)
  t969 = extract<47:40>(v15523)
  t970 = extract<39:32>(v15523)
  t971 = extract<31:24>(v15523)
  t972 = extract<23:16>(v15523)
  t973 = extract<15:8>(v15523)
  t974 = extract<63:56>(v15621)
  t975 = extract<55:48>(v15621)
  t976 = extract<47:40>(v15621)
  t977 = extract<39:32>(v15621)
  t978 = extract<31:24>(v15621)
  t979 = extract<23:16>(v15621)
  t980 = extract<15:8>(v15621)
  t981 = extract<31:0>(v15996)
  t982 = (v16076 - v16039)
  t983 = (v16003 + zext<?>(v16085))
  t984 = (v16093 - 0x1)
  t985 = (v16121 >> 0x17)
  t986 = (v16129 & 0x1)
  t987 = extract<31:0>(v16164)
  t988 = (((((v16478 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16137) & extract<7:0>(v16164)) ^ extract<7:0>(v16137)))) & extract<7:0>(v16164)) ^ (((v16478 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v16137) & extract<7:0>(v16164)) ^ extract<7:0>(v16137)))))
  t989 = zext<?>(v16659)
  t990 = extract<31:24>(v16660)
  t991 = extract<23:16>(v16660)
  t992 = extract<15:8>(v16660)
  t993 = (0x1 & v16660)
  t994 = extract<63:56>(v16673)
  t995 = extract<55:48>(v16673)
  t996 = extract<47:40>(v16673)
  t997 = extract<39:32>(v16673)
  t998 = extract<31:24>(v16672)
  t999 = extract<23:16>(v16672)
  t1000 = extract<15:8>(v16672)
  t1001 = extract<63:56>(v16774)
  t1002 = extract<55:48>(v16774)
  t1003 = extract<47:40>(v16774)
  t1004 = extract<39:32>(v16774)
  t1005 = extract<31:24>(v16774)
  t1006 = extract<23:16>(v16774)
  t1007 = extract<15:8>(v16774)
  t1008 = extract<63:56>(v17012)
  t1009 = extract<55:48>(v17012)
  t1010 = extract<47:40>(v17012)
  t1011 = extract<39:32>(v17012)
  t1012 = extract<31:24>(v17012)
  t1013 = extract<23:16>(v17012)
  t1014 = extract<15:8>(v17012)
  t1015 = extract<63:56>(v17061)
  t1016 = extract<55:48>(v17061)
  t1017 = extract<47:40>(v17061)
  t1018 = extract<39:32>(v17061)
  t1019 = extract<63:56>(v17190)
  t1020 = extract<55:48>(v17190)
  t1021 = extract<47:40>(v17190)
  t1022 = extract<39:32>(v17190)
  t1023 = extract<31:24>(v17190)
  t1024 = extract<23:16>(v17190)
  t1025 = extract<15:8>(v17190)
  t1026 = extract<63:56>(v17232)
  t1027 = extract<55:48>(v17232)
  t1028 = extract<47:40>(v17232)
  t1029 = extract<39:32>(v17232)
  t1030 = extract<31:24>(v17232)
  t1031 = extract<23:16>(v17232)
  t1032 = extract<15:8>(v17232)
  t1033 = (v16659 ^ 0x1)
  t1034 = zext<?>(v17303)
  t1035 = extract<63:56>(v17307)
  t1036 = extract<55:48>(v17307)
  t1037 = extract<47:40>(v17307)
  t1038 = extract<39:32>(v17307)
  t1039 = extract<31:24>(v17307)
  t1040 = extract<23:16>(v17307)
  t1041 = extract<15:8>(v17307)
  t1042 = extract<63:56>(v17341)
  t1043 = extract<55:48>(v17341)
  t1044 = extract<47:40>(v17341)
  t1045 = extract<39:32>(v17341)
  t1046 = extract<31:24>(v17341)
  t1047 = extract<23:16>(v17341)
  t1048 = extract<15:8>(v17341)
  t1049 = (((v17411 == 0) ? 0x1 : 0x0) & 0xd0)
  t1050 = zext<?>(v17429)
  t1051 = extract<63:56>(v17444)
  t1052 = extract<55:48>(v17444)
  t1053 = extract<47:40>(v17444)
  t1054 = extract<39:32>(v17444)
  t1055 = extract<31:24>(v17444)
  t1056 = extract<23:16>(v17444)
  t1057 = extract<15:8>(v17444)
  t1058 = extract<63:56>(v17650)
  t1059 = extract<55:48>(v17650)
  t1060 = extract<47:40>(v17650)
  t1061 = extract<39:32>(v17650)
  t1062 = extract<31:24>(v17650)
  t1063 = extract<23:16>(v17650)
  t1064 = extract<15:8>(v17650)
  t1065 = extract<63:56>(v22609)
  t1066 = extract<55:48>(v22609)
  t1067 = extract<47:40>(v22609)
  t1068 = extract<39:32>(v22609)
  t1069 = extract<31:24>(v22609)
  t1070 = extract<23:16>(v22609)
  t1071 = extract<15:8>(v22609)
  t1072 = extract<63:56>(v22622)
  t1073 = extract<55:48>(v22622)
  t1074 = extract<47:40>(v22622)
  t1075 = extract<39:32>(v22622)
  t1076 = extract<31:24>(v22622)
  t1077 = extract<23:16>(v22622)
  t1078 = extract<15:8>(v22622)
  t1079 = extract<63:56>(v22635)
  t1080 = extract<55:48>(v22635)
  t1081 = extract<47:40>(v22635)
  t1082 = extract<39:32>(v22635)
  t1083 = extract<31:24>(v22635)
  t1084 = extract<23:16>(v22635)
  t1085 = extract<15:8>(v22635)
  t1086 = extract<63:56>(v22648)
  t1087 = extract<55:48>(v22648)
  t1088 = extract<47:40>(v22648)
  t1089 = extract<39:32>(v22648)
  t1090 = extract<31:24>(v22648)
  t1091 = extract<23:16>(v22648)
  t1092 = extract<15:8>(v22648)
  t1093 = extract<63:56>(v22661)
  t1094 = extract<55:48>(v22661)
  t1095 = extract<47:40>(v22661)
  t1096 = extract<39:32>(v22661)
  t1097 = extract<31:24>(v22661)
  t1098 = extract<23:16>(v22661)
  t1099 = extract<15:8>(v22661)
  t1100 = extract<63:56>(v22840)
  t1101 = extract<55:48>(v22840)
  t1102 = extract<47:40>(v22840)
  t1103 = extract<39:32>(v22840)
  t1104 = extract<31:24>(v22840)
  t1105 = extract<23:16>(v22840)
  t1106 = extract<15:8>(v22840)
  t1107 = extract<63:56>(v22899)
  t1108 = extract<55:48>(v22899)
  t1109 = extract<47:40>(v22899)
  t1110 = extract<39:32>(v22899)
  t1111 = extract<31:24>(v22899)
  t1112 = extract<23:16>(v22899)
  t1113 = extract<15:8>(v22899)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141982d8f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405be788: mov rbp, rsp
    rbp = v2770;

    // 0x1405be792: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1405be79e: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1405be7e4: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1405be7f3: mov rax, rdx
    rax = v2878;

    // 0x1405be7f6: mov r15, rdx
    r15 = v2878;

    // 0x1405be80c: imul rdx, rdi
    rdx = v2902;

    // 0x1405be868: sete r13b
    r13 = t1;

    // 0x1405be86c: lea esi, [rdi + r13]
    rsi = t2;

    // 0x1405be876: adc r13b, dil
    r13 = t3;

    // 0x1405be879: mov edi, r13d
    rdi = t4;

    // 0x1405be87c: and dil, 7
    rdi = t5;

    // 0x1405be88e: add sil, 6
    rsi = t6;

    // 0x1405be892: mov r9d, esi
    r9 = t7;

    // 0x1405be895: add sil, sil
    rsi = t8;

    // 0x1405be898: or sil, r10b
    rsi = t8;

    // 0x1405be89b: and sil, 5
    rsi = t9;

    // 0x1405be89f: add sil, r8b
    rsi = t10;

    // 0x1405be8a2: sub r13b, sil
    r13 = t11;

    // 0x1405be8a5: mov r10d, r13d
    r10 = t12;

    // 0x1405be8a8: shl r13b, 3
    r13 = t13;

    // 0x1405be8ac: or r13b, bl
    r13 = t14;

    // 0x1405be8af: and r9b, 7
    r9 = t15;

    // 0x1405be8b3: and r10b, 7
    r10 = t16;

    // 0x1405be8d2: sete sil
    rsi = t17;

    // 0x1405be8d6: and sil, r8b
    rsi = t17;

    // 0x1405be8d9: or sil, dl
    rsi = t18;

    // 0x1405be8e1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1405be8ec: not sil
    rsi = t19;

    // 0x1405be8ef: add sil, bl
    rsi = t20;

    // 0x1405be8f2: shl sil, 6
    rsi = t21;

    // 0x1405be8f6: and r13b, 0x3f
    r13 = t22;

    // 0x1405be8fa: or r13b, sil
    r13 = t14;

    // 0x1405be904: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1405be922: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1405be937: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1405be943: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1405be952: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1405be95a: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1405be966: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1405be975: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1405be984: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1405be990: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1405be99c: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1405be9c6: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1405bea1e: mov rcx, r11
    rcx = v3387;

    // 0x1405beb1d: mov rax, qword ptr [rbp - 0x28]
    rax = v3428;

    // 0x1405beb46: mov rax, qword ptr [rbp - 0x10]
    rax = v3441;

    // 0x1405bebe1: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x1405bec1e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3493;

    // 0x1405bec25: mov edx, edi
    rdx = t23;

    // 0x1405bec27: and edx, ebx
    rdx = t24;

    // 0x1405bec29: shl edx, 3
    rdx = t25;

    // 0x1405bec36: and rsi, rdi
    rsi = t26;

    // 0x1405bec39: mov r10, rdi
    r10 = v4155;

    // 0x1405bec3c: lea r11, [rdx + rsi*8]
    r11 = t27;

    // 0x1405bec40: mov r8, r11
    r8 = v4187;

    // 0x1405bec43: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3389;

    // 0x1405bec47: and r8, rsi
    r8 = t28;

    // 0x1405bec4a: lea rax, [r11 + rsi]
    rax = t29;

    // 0x1405bec4e: mov rdi, rax
    rdi = v4200;

    // 0x1405bec51: sub rax, r8
    rax = t30;

    // 0x1405bec58: mov r9, r10
    r9 = v4185;

    // 0x1405bec5b: shr r9, 0x26
    r9 = t31;

    // 0x1405bec5f: and r9d, ebx
    r9 = t32;

    // 0x1405bec62: mov r8, r10
    r8 = v4185;

    // 0x1405bec65: shr r8, 0x23
    r8 = t33;

    // 0x1405bec69: mov r10d, r8d
    r10 = t34;

    // 0x1405bec6c: and r10d, 7
    r10 = t35;

    // 0x1405bec70: lea ebx, [r10 + r9*8]
    rbx = t36;

    // 0x1405bec74: and r8d, 0x1fc00000
    r8 = t37;

    // 0x1405bec7b: or r8d, ebx
    r8 = t38;

    // 0x1405bec7e: mov r10, qword ptr [rbp - 0x20]
    r10 = v3991;

    // 0x1405bec86: mov r9, qword ptr [rbp - 0x10]
    r9 = v4029;

    // 0x1405becc0: and rdi, r9
    rdi = t39;

    // 0x1405becc3: mov rcx, rax
    rcx = v4204;

    // 0x1405becc6: and rcx, r9
    rcx = t40;

    // 0x1405becc9: shr rsi, 0x26
    rsi = t41;

    // 0x1405becd0: adc r8d, 0
    r8 = t42;

    // 0x1405becd7: mov eax, r8d
    rax = t42;

    // 0x1405becda: adc eax, esi
    rax = t43;

    // 0x1405bece3: sbb eax, 0
    rax = t44;

    // 0x1405bece6: and r8d, esi
    r8 = t45;

    // 0x1405bece9: sub eax, r8d
    rax = t46;

    // 0x1405becec: mov rsi, rax
    rsi = v4451;

    // 0x1405bed1d: mov rdx, rsi
    rdx = v4459;

    // 0x1405bed20: shl rdx, 0x26
    rdx = t47;

    // 0x1405bed24: or rdx, rcx
    rdx = t48;

    // 0x1405bed2b: imul rax, qword ptr [rbp - 0x80]
    rax = v4500;

    // 0x1405bed47: mov rdi, rsi
    rdi = v4567;

    // 0x1405bed51: mov rcx, rbx
    rcx = v4287;

    // 0x1405bed80: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2792;

    // 0x1405bed8a: imul rdx, rdi
    rdx = v4629;

    // 0x1405bedab: add r8, rcx
    r8 = v4702;

    // 0x1405bedb7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3415;

    // 0x1405bedbe: mov r11, rdi
    r11 = v4735;

    // 0x1405bedc1: and r11, rax
    r11 = t49;

    // 0x1405bedc4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2876;

    // 0x1405bedcb: mov r15, rcx
    r15 = v4746;

    // 0x1405bedd1: mov r9, rcx
    r9 = v4746;

    // 0x1405bedd4: mov rbx, rcx
    rbx = v4746;

    // 0x1405bedde: shr rdi, 0x15
    rdi = t50;

    // 0x1405bede2: and rdi, rax
    rdi = t51;

    // 0x1405bede5: mov rax, r11
    rax = v4739;

    // 0x1405bedf3: mov r14, r11
    r14 = v4739;

    // 0x1405bedfa: mov r13, r14
    r13 = v4808;

    // 0x1405bee01: add r13, rax
    r13 = v4791;

    // 0x1405bee04: mov r10, rdi
    r10 = v4782;

    // 0x1405bee0b: mov rax, r10
    rax = v4831;

    // 0x1405bee12: add rax, r13
    rax = v4821;

    // 0x1405bee2e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3348;

    // 0x1405bee61: mov rax, r13
    rax = v4946;

    // 0x1405bee72: mov r13, rdx
    r13 = v4881;

    // 0x1405bee99: mov rcx, rbx
    rcx = v4759;

    // 0x1405bee9c: mov r12, rbx
    r12 = v4759;

    // 0x1405beeb0: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3415;

    // 0x1405beeb7: mov rax, rdx
    rax = v5068;

    // 0x1405beeba: shr rax, 0x2a
    rax = t52;

    // 0x1405beebe: and esi, eax
    rsi = t53;

    // 0x1405beecc: mov rsi, r8
    rsi = v4872;

    // 0x1405beed6: mov ebx, edi
    rbx = t54;

    // 0x1405beee8: shr eax, 0x15
    rax = t55;

    // 0x1405beef1: mov r12, qword ptr [rbp - 0x90]
    r12 = v4854;

    // 0x1405bef34: mov r9, qword ptr [rbp - 0x30]
    r9 = v3348;

    // 0x1405bef38: mov rax, r9
    rax = v5299;

    // 0x1405bef5a: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4946;

    // 0x1405bef64: mov rax, r9
    rax = v5299;

    // 0x1405bef73: mov r11, r9
    r11 = v5381;

    // 0x1405befaf: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4059;

    // 0x1405befba: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4297;

    // 0x1405beffc: or rax, rdx
    rax = v5584;

    // 0x1405befff: mov r10, rax
    r10 = v5598;

    // 0x1405bf013: mov r11, qword ptr [rbp - 0x100]
    r11 = v3335;

    // 0x1405bf01a: add rcx, r11
    rcx = t56;

    // 0x1405bf01d: mov r9, rcx
    r9 = v5622;

    // 0x1405bf02a: and rcx, rdx
    rcx = t57;

    // 0x1405bf02d: add rcx, rcx
    rcx = t58;

    // 0x1405bf03a: add rax, r11
    rax = t59;

    // 0x1405bf03d: mov rdi, rax
    rdi = v5651;

    // 0x1405bf040: sub rax, rcx
    rax = t60;

    // 0x1405bf043: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4912;

    // 0x1405bf05f: imul rcx, qword ptr [rbp - 0x80]
    rcx = v5689;

    // 0x1405bf064: mov r10, r11
    r10 = v5620;

    // 0x1405bf071: and r10, r14
    r10 = t61;

    // 0x1405bf074: and r9, r14
    r9 = t62;

    // 0x1405bf077: and rdi, r14
    rdi = t63;

    // 0x1405bf07a: shr r11, 0x26
    r11 = t64;

    // 0x1405bf084: seta r8b
    r8 = t65;

    // 0x1405bf088: lea r9d, [r8 + r11]
    r9 = t66;

    // 0x1405bf08c: lea ebx, [r9*2 + 0x1f91a86]
    rbx = t67;

    // 0x1405bf094: and ebx, 0x139a428
    rbx = t68;

    // 0x1405bf09a: and rax, r14
    rax = t69;

    // 0x1405bf0a3: seta r9b
    r9 = t70;

    // 0x1405bf0a7: mov r10, r12
    r10 = v5481;

    // 0x1405bf0aa: mov r12, qword ptr [rbp - 0x10]
    r12 = v4029;

    // 0x1405bf0ae: mov r13, qword ptr [rbp - 0x48]
    r13 = v4312;

    // 0x1405bf0b7: or r9d, ebx
    r9 = t71;

    // 0x1405bf0bd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4517;

    // 0x1405bf0c1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4327;

    // 0x1405bf0c9: adc r8d, r11d
    r8 = t72;

    // 0x1405bf0cc: sub r8d, r9d
    r8 = t73;

    // 0x1405bf0cf: add rax, rsi
    rax = t74;

    // 0x1405bf0d2: add r8d, 0x3995f57
    r8 = t75;

    // 0x1405bf0d9: shl r8, 0x26
    r8 = t76;

    // 0x1405bf0dd: add rax, r8
    rax = t77;

    // 0x1405bf0e0: sub rax, rcx
    rax = t78;

    // 0x1405bf0f3: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3559;

    // 0x1405bf0fe: add rdx, rax
    rdx = v5898;

    // 0x1405bf10b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4714;

    // 0x1405bf11d: mov r12, qword ptr [rbp - 0x78]
    r12 = v2805;

    // 0x1405bf124: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4089;

    // 0x1405bf138: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4567;

    // 0x1405bf13f: imul rcx, r13
    rcx = v5958;

    // 0x1405bf146: mov rax, qword ptr [rbp - 0x68]
    rax = v4204;

    // 0x1405bf14a: add rax, 0x18
    rax = t79;

    // 0x1405bf14e: and rax, r14
    rax = t80;

    // 0x1405bf155: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4451;

    // 0x1405bf159: adc edi, 0
    rdi = t81;

    // 0x1405bf15c: shl rdi, 0x26
    rdi = t82;

    // 0x1405bf160: sub rax, rcx
    rax = t83;

    // 0x1405bf163: add rax, rdi
    rax = t84;

    // 0x1405bf18b: mov r9, rcx
    r9 = v6064;

    // 0x1405bf198: mov rcx, rsi
    rcx = v6043;

    // 0x1405bf19b: add rsi, rdx
    rsi = v6074;

    // 0x1405bf1b8: add rax, rcx
    rax = v6103;

    // 0x1405bf1bb: mov r10, rcx
    r10 = v6076;

    // 0x1405bf1c2: mov rcx, rax
    rcx = v6105;

    // 0x1405bf1d9: mov rdi, r10
    rdi = v6113;

    // 0x1405bf1ea: mov rdx, rsi
    rdx = v6151;

    // 0x1405bf225: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2876;

    // 0x1405bf22c: mov rsi, r14
    rsi = v6268;

    // 0x1405bf22f: xor rsi, rdx
    rsi = v6266;

    // 0x1405bf236: mov rcx, rsi
    rcx = v6279;

    // 0x1405bf23d: mov rdi, rsi
    rdi = v6279;

    // 0x1405bf25c: mov r10, rdi
    r10 = v6340;

    // 0x1405bf269: mov rsi, r14
    rsi = v6268;

    // 0x1405bf26c: xor rsi, rax
    rsi = v6346;

    // 0x1405bf273: mov rcx, rsi
    rcx = v6357;

    // 0x1405bf27a: mov rdx, rsi
    rdx = v6357;

    // 0x1405bf28e: mov r8, r14
    r8 = v6268;

    // 0x1405bf291: xor r8, rdi
    r8 = v6386;

    // 0x1405bf298: mov rcx, r8
    rcx = v6397;

    // 0x1405bf29f: mov r9, r8
    r9 = v6397;

    // 0x1405bf2f1: mov r8, r14
    r8 = v6268;

    // 0x1405bf2f4: xor r8, rsi
    r8 = v6512;

    // 0x1405bf2fb: mov rcx, r8
    rcx = v6523;

    // 0x1405bf302: mov r9, r8
    r9 = v6523;

    // 0x1405bf340: mov r8, r14
    r8 = v6268;

    // 0x1405bf343: xor r8, rdi
    r8 = v6615;

    // 0x1405bf34a: mov rcx, r8
    rcx = v6626;

    // 0x1405bf351: mov r9, r8
    r9 = v6626;

    // 0x1405bf385: mov r10, rcx
    r10 = v6707;

    // 0x1405bf396: mov r11, qword ptr [rbp - 0x60]
    r11 = v3454;

    // 0x1405bf39a: mov rdx, r11
    rdx = v6729;

    // 0x1405bf39d: xor rdx, rdi
    rdx = t85;

    // 0x1405bf3a0: imul rdx, rdi
    rdx = t86;

    // 0x1405bf3a4: mov rcx, rdx
    rcx = v6740;

    // 0x1405bf3a7: shr rcx, 0x3c
    rcx = t87;

    // 0x1405bf3ab: mov rsi, rdx
    rsi = v6740;

    // 0x1405bf3ae: shr rsi, 0x20
    rsi = t88;

    // 0x1405bf3b2: shr rsi, cl
    rsi = t89;

    // 0x1405bf3b5: xor rsi, rdx
    rsi = t90;

    // 0x1405bf3c2: mov r9, r11
    r9 = v6729;

    // 0x1405bf3c5: xor r9, r8
    r9 = t91;

    // 0x1405bf3c8: imul r9, r8
    r9 = t92;

    // 0x1405bf3cc: mov rcx, r9
    rcx = v6787;

    // 0x1405bf3cf: shr rcx, 0x3c
    rcx = t93;

    // 0x1405bf3d3: mov rdx, r9
    rdx = v6787;

    // 0x1405bf3d6: shr rdx, 0x20
    rdx = t94;

    // 0x1405bf3da: shr rdx, cl
    rdx = t95;

    // 0x1405bf3dd: imul rsi, rdi
    rsi = t96;

    // 0x1405bf3e1: xor rdx, r9
    rdx = t97;

    // 0x1405bf3e4: imul rdx, r8
    rdx = t98;

    // 0x1405bf3e8: xor rsi, rdx
    rsi = t99;

    // 0x1405bf3f5: mov r8, r11
    r8 = v6729;

    // 0x1405bf3f8: xor r8, rdi
    r8 = t100;

    // 0x1405bf3fb: imul r8, rdi
    r8 = t101;

    // 0x1405bf3ff: mov rcx, r8
    rcx = v6849;

    // 0x1405bf402: shr rcx, 0x3c
    rcx = t102;

    // 0x1405bf406: mov r9, r8
    r9 = v6849;

    // 0x1405bf409: shr r9, 0x20
    r9 = t103;

    // 0x1405bf40d: shr r9, cl
    r9 = t104;

    // 0x1405bf41a: xor rcx, rsi
    rcx = t105;

    // 0x1405bf41d: xor r9, r8
    r9 = t106;

    // 0x1405bf420: imul r9, rdi
    r9 = t107;

    // 0x1405bf424: xor r9, rdx
    r9 = t108;

    // 0x1405bf431: xor rdi, r9
    rdi = t109;

    // 0x1405bf438: mov r10, qword ptr [rbp - 0x80]
    r10 = v2863;

    // 0x1405bf44c: sub rsi, rax
    rsi = v6929;

    // 0x1405bf457: imul rsi, r8
    rsi = v6931;

    // 0x1405bf45b: or rdi, rcx
    rdi = t110;

    // 0x1405bf45e: sete bl
    rbx = t111;

    // 0x1405bf46b: mov r8, r11
    r8 = v6729;

    // 0x1405bf46e: xor r8, rdi
    r8 = t112;

    // 0x1405bf471: imul r8, rdi
    r8 = t113;

    // 0x1405bf475: mov rcx, r8
    rcx = v6976;

    // 0x1405bf478: shr rcx, 0x3c
    rcx = t114;

    // 0x1405bf47c: mov r9, r8
    r9 = v6976;

    // 0x1405bf47f: shr r9, 0x20
    r9 = t115;

    // 0x1405bf483: shr r9, cl
    r9 = t116;

    // 0x1405bf486: xor r9, r8
    r9 = t117;

    // 0x1405bf489: imul r9, rdi
    r9 = t118;

    // 0x1405bf48d: and bl, r10b
    rbx = t119;

    // 0x1405bf490: xor r9, rdx
    r9 = t120;

    // 0x1405bf4a3: sete r10b
    r10 = t121;

    // 0x1405bf4b1: mov r9, r11
    r9 = v6729;

    // 0x1405bf4b4: xor r9, rdi
    r9 = t122;

    // 0x1405bf4b7: imul r9, rdi
    r9 = t123;

    // 0x1405bf4bb: mov rcx, r9
    rcx = v7060;

    // 0x1405bf4be: shr rcx, 0x3c
    rcx = t124;

    // 0x1405bf4c2: mov r8, r9
    r8 = v7060;

    // 0x1405bf4c5: shr r8, 0x20
    r8 = t125;

    // 0x1405bf4c9: shr r8, cl
    r8 = t126;

    // 0x1405bf4cc: xor r8, r9
    r8 = t127;

    // 0x1405bf4cf: imul r8, rdi
    r8 = t128;

    // 0x1405bf4d3: xor r8, rdx
    r8 = t129;

    // 0x1405bf4d6: add rsi, rax
    rsi = v6952;

    // 0x1405bf4d9: sub r8, rsi
    r8 = t130;

    // 0x1405bf4e6: add r15, r8
    r15 = t131;

    // 0x1405bf4e9: movzx eax, bl
    rax = t132;

    // 0x1405bf4ec: and r10d, eax
    r10 = t133;

    // 0x1405bf4f3: imul r15, r10
    r15 = t134;

    // 0x1405bf4f7: add r15, rsi
    r15 = t135;

    // 0x1405bf504: mov rsi, r14
    rsi = v6268;

    // 0x1405bf507: xor rsi, rdx
    rsi = v7168;

    // 0x1405bf50e: mov rcx, rsi
    rcx = v7179;

    // 0x1405bf515: mov rax, rsi
    rax = v7179;

    // 0x1405bf529: mov r8, r14
    r8 = v6268;

    // 0x1405bf52c: xor r8, rdi
    r8 = v7208;

    // 0x1405bf533: mov rcx, r8
    rcx = v7219;

    // 0x1405bf53a: mov r11, r8
    r11 = v7219;

    // 0x1405bf552: mov r8, r13
    r8 = v5966;

    // 0x1405bf55b: mov r10, r15
    r10 = v7160;

    // 0x1405bf55e: neg r10
    r10 = t136;

    // 0x1405bf56b: sub rdx, r15
    rdx = t137;

    // 0x1405bf575: imul rdx, rcx
    rdx = v7293;

    // 0x1405bf579: mov r9, rdx
    r9 = v7314;

    // 0x1405bf59f: mov rsi, r14
    rsi = v6268;

    // 0x1405bf5a2: xor rsi, rdx
    rsi = v7343;

    // 0x1405bf5a9: mov rcx, rsi
    rcx = v7354;

    // 0x1405bf5b0: mov rdi, rsi
    rdi = v7354;

    // 0x1405bf5e6: mov rsi, r14
    rsi = v6268;

    // 0x1405bf5e9: mov r13, r14
    r13 = v6268;

    // 0x1405bf5ec: xor rsi, rdx
    rsi = v7417;

    // 0x1405bf5f3: mov rcx, rsi
    rcx = v7430;

    // 0x1405bf5fa: mov rdi, rsi
    rdi = v7430;

    // 0x1405bf62d: mov rsi, r13
    rsi = v7421;

    // 0x1405bf630: xor rsi, rdx
    rsi = v7493;

    // 0x1405bf637: mov rcx, rsi
    rcx = v7504;

    // 0x1405bf63e: mov rdi, rsi
    rdi = v7504;

    // 0x1405bf66b: mov rbx, r10
    rbx = v7283;

    // 0x1405bf66e: sub rbx, r9
    rbx = t138;

    // 0x1405bf67e: add r11, rbx
    r11 = t139;

    // 0x1405bf685: add r9, r11
    r9 = v7318;

    // 0x1405bf68f: sub r10, r9
    r10 = t140;

    // 0x1405bf69c: add rax, r10
    rax = t141;

    // 0x1405bf69f: mov r9, rax
    r9 = v7659;

    // 0x1405bf6ac: mov r8, qword ptr [rbp - 0x18]
    r8 = v6076;

    // 0x1405bf6b0: mov rsi, r8
    rsi = v7671;

    // 0x1405bf6b3: xor rsi, rdx
    rsi = v7669;

    // 0x1405bf6ba: mov rcx, rsi
    rcx = v7682;

    // 0x1405bf6c1: mov rax, rsi
    rax = v7682;

    // 0x1405bf6d5: mov r10, r8
    r10 = v7671;

    // 0x1405bf6d8: mov r14, r8
    r14 = v7671;

    // 0x1405bf6db: xor r10, rdi
    r10 = v7711;

    // 0x1405bf6e2: mov rcx, r10
    rcx = v7724;

    // 0x1405bf6e9: mov r8, r10
    r8 = v7724;

    // 0x1405bf701: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3559;

    // 0x1405bf741: mov rdx, r14
    rdx = v7715;

    // 0x1405bf744: xor rdx, rax
    rdx = v7837;

    // 0x1405bf74b: mov rcx, rdx
    rcx = v7848;

    // 0x1405bf752: mov rsi, rdx
    rsi = v7848;

    // 0x1405bf778: mov r10, rcx
    r10 = v7912;

    // 0x1405bf78c: mov rdx, r14
    rdx = v7715;

    // 0x1405bf78f: xor rdx, rax
    rdx = v7927;

    // 0x1405bf796: mov rcx, rdx
    rcx = v7938;

    // 0x1405bf79d: mov rsi, rdx
    rsi = v7938;

    // 0x1405bf7d6: mov rcx, r12
    rcx = v5937;

    // 0x1405bf811: mov rdx, r14
    rdx = v7715;

    // 0x1405bf814: mov r10, r14
    r10 = v7715;

    // 0x1405bf817: xor rdx, rax
    rdx = v8073;

    // 0x1405bf81e: mov rcx, rdx
    rcx = v8086;

    // 0x1405bf825: mov r9, rdx
    r9 = v8086;

    // 0x1405bf82f: xor r12, qword ptr [rbp - 0x118]
    r12 = t142;

    // 0x1405bf836: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6707;

    // 0x1405bf84c: sub rax, r12
    rax = t143;

    // 0x1405bf84f: add rsi, rax
    rsi = t144;

    // 0x1405bf852: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8142;

    // 0x1405bf857: sub rax, rsi
    rax = t145;

    // 0x1405bf85a: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3318;

    // 0x1405bf861: lea r14, [rax + rdi]
    r14 = t146;

    // 0x1405bf865: mov rdi, r14
    rdi = v8164;

    // 0x1405bf868: imul rdi, qword ptr [rbp - 0x30]
    rdi = t147;

    // 0x1405bf86d: sub rax, rdi
    rax = t148;

    // 0x1405bf870: add rax, r10
    rax = v8172;

    // 0x1405bf88e: sub rbx, r11
    rbx = v7600;

    // 0x1405bf891: mov r8, qword ptr [rbp - 0x148]
    r8 = v7799;

    // 0x1405bf898: sub rbx, r8
    rbx = v8219;

    // 0x1405bf8a8: add rdx, rbx
    rdx = t149;

    // 0x1405bf8ab: add r15, qword ptr [rbp - 0x128]
    r15 = t150;

    // 0x1405bf8b2: add r15, qword ptr [rbp - 0x88]
    r15 = t151;

    // 0x1405bf8b9: add r15, r8
    r15 = v8263;

    // 0x1405bf8c6: add r8, r15
    r8 = t152;

    // 0x1405bf8d5: mov r10, r9
    r10 = v8291;

    // 0x1405bf8d8: add r8, rdx
    r8 = v8281;

    // 0x1405bf8ed: add rdx, r12
    rdx = v8115;

    // 0x1405bf8f0: add rdx, rsi
    rdx = t153;

    // 0x1405bf8f3: add rdx, rdi
    rdx = t154;

    // 0x1405bf8f6: sub r14, rdi
    r14 = t155;

    // 0x1405bf8f9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7580;

    // 0x1405bf8fd: or rcx, qword ptr [rbp - 0x60]
    rcx = v7301;

    // 0x1405bf901: imul rax, rcx
    rax = v8180;

    // 0x1405bf905: add rdx, rax
    rdx = t156;

    // 0x1405bf908: sub r14, rax
    r14 = t157;

    // 0x1405bf90b: mov rax, r9
    rax = v8291;

    // 0x1405bf90e: mov r9, qword ptr [rbp - 0x40]
    r9 = v7786;

    // 0x1405bf912: or rax, r9
    rax = v8392;

    // 0x1405bf919: add r14, rdx
    r14 = v8374;

    // 0x1405bf926: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2805;

    // 0x1405bf92d: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3335;

    // 0x1405bf934: sub rdi, rax
    rdi = t158;

    // 0x1405bf941: add rdx, rdi
    rdx = t159;

    // 0x1405bf950: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2833;

    // 0x1405bf957: or rsi, r12
    rsi = v8450;

    // 0x1405bf95a: mov r8, qword ptr [rbp - 0x30]
    r8 = v7138;

    // 0x1405bf95e: or rsi, r8
    rsi = v8466;

    // 0x1405bf961: or rsi, rcx
    rsi = t160;

    // 0x1405bf96b: or rsi, r9
    rsi = v8475;

    // 0x1405bf96e: or rsi, r10
    rsi = v8493;

    // 0x1405bf971: imul rsi, rdx
    rsi = t161;

    // 0x1405bf982: add rdi, rsi
    rdi = t162;

    // 0x1405bf985: mov rax, qword ptr [rbp - 0x68]
    rax = v6586;

    // 0x1405bf98d: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6499;

    // 0x1405bf994: or rdx, r9
    rdx = v8540;

    // 0x1405bf99e: or rdx, r8
    rdx = t163;

    // 0x1405bf9a1: or rdx, r10
    rdx = v8568;

    // 0x1405bf9b5: imul rax, rdx
    rax = t164;

    // 0x1405bf9c3: add r9, rax
    r9 = t165;

    // 0x1405bf9c6: imul r9, qword ptr [rbp - 0x170]
    r9 = t166;

    // 0x1405bf9d8: add rax, qword ptr [rbp - 0x168]
    rax = t167;

    // 0x1405bf9e9: mov r8, qword ptr [rbp - 0x108]
    r8 = v3387;

    // 0x1405bf9f4: add rax, rsi
    rax = t168;

    // 0x1405bf9f7: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3529;

    // 0x1405bf9fe: or r11, r12
    r11 = v8639;

    // 0x1405bfa1c: mov rsi, r11
    rsi = v8641;

    // 0x1405bfa1f: or rsi, r10
    rsi = v8664;

    // 0x1405bfa22: imul rax, rsi
    rax = v8631;

    // 0x1405bfa26: mov r10, rsi
    r10 = v8666;

    // 0x1405bfa30: add r12, rax
    r12 = t169;

    // 0x1405bfa69: imul r8, r10
    r8 = v8712;

    // 0x1405bfaa2: mov r13, qword ptr [rbp - 0xb0]
    r13 = v6136;

    // 0x1405bfaa9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v6315;

    // 0x1405bfad9: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2673;

    // 0x1405bfae0: mov r8, qword ptr [rbp - 0x18]
    r8 = v8304;

    // 0x1405bfb05: mov r12, rsi
    r12 = v8888;

    // 0x1405bfb1e: or rax, rbx
    rax = v9004;

    // 0x1405bfb21: mov r9, qword ptr [rbp - 0x40]
    r9 = v7786;

    // 0x1405bfb25: mov rsi, r9
    rsi = v9013;

    // 0x1405bfb28: mov r14, qword ptr [rbp - 0x30]
    r14 = v7138;

    // 0x1405bfb2c: or rsi, r14
    rsi = v9017;

    // 0x1405bfb2f: or rsi, rcx
    rsi = t170;

    // 0x1405bfb32: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2876;

    // 0x1405bfb3c: mov rcx, rdi
    rcx = v9035;

    // 0x1405bfb3f: mov r11, qword ptr [rbp - 0x58]
    r11 = v6707;

    // 0x1405bfb47: mov r8, qword ptr [rbp - 0xc0]
    r8 = v5598;

    // 0x1405bfb51: add rax, rcx
    rax = v9006;

    // 0x1405bfb54: sub r8, rcx
    r8 = v9053;

    // 0x1405bfb57: sub rdi, rcx
    rdi = v9035;

    // 0x1405bfb5a: mov r15, qword ptr [rbp - 0x10]
    r15 = v6939;

    // 0x1405bfb5e: imul r8, r15
    r8 = v9069;

    // 0x1405bfb68: mov r13, qword ptr [rbp - 0x88]
    r13 = v8302;

    // 0x1405bfb6f: or rsi, r13
    rsi = v9026;

    // 0x1405bfb72: imul rdi, rsi
    rdi = t171;

    // 0x1405bfb76: add rdi, rax
    rdi = t172;

    // 0x1405bfb81: mov rax, qword ptr [rbp - 0x120]
    rax = v3318;

    // 0x1405bfb88: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3402;

    // 0x1405bfb8f: sub rcx, rax
    rcx = t173;

    // 0x1405bfb92: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v9143;

    // 0x1405bfb9a: add rcx, rax
    rcx = t174;

    // 0x1405bfbaf: imul rax, rdx
    rax = t175;

    // 0x1405bfbbd: add rcx, rax
    rcx = t176;

    // 0x1405bfbc0: imul rcx, qword ptr [rbp - 0xd8]
    rcx = t177;

    // 0x1405bfbc8: mov al, byte ptr [rbp - 0x90]
    rax = t178;

    // 0x1405bfbce: and al, byte ptr [rbp - 2]
    rax = t178;

    // 0x1405bfbd1: and al, byte ptr [rbp - 0x98]
    rax = t178;

    // 0x1405bfbdd: mov r10, qword ptr [rbp - 0x78]
    r10 = v2805;

    // 0x1405bfbea: mov rax, qword ptr [rbp - 0xf8]
    rax = v4567;

    // 0x1405bfbf5: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3559;

    // 0x1405bfc01: or rdi, rax
    rdi = v9241;

    // 0x1405bfc0d: mov r8, qword ptr [rbp - 0x150]
    r8 = v7912;

    // 0x1405bfc17: mov rax, qword ptr [rbp - 0x28]
    rax = v6499;

    // 0x1405bfc1e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6586;

    // 0x1405bfc29: or rax, rdx
    rax = v9314;

    // 0x1405bfc2c: or rax, rsi
    rax = v9316;

    // 0x1405bfc2f: or rax, r14
    rax = t179;

    // 0x1405bfc32: or rax, r8
    rax = v9330;

    // 0x1405bfc3f: imul rsi, rax
    rsi = t180;

    // 0x1405bfc4d: mul rdx
    rax = t181;
    rdx = t182;

    // 0x1405bfc50: add rdx, rsi
    rdx = t183;

    // 0x1405bfc5d: add rax, rsi
    rax = t184;

    // 0x1405bfc6a: adc rsi, rdx
    rsi = t185;

    // 0x1405bfc75: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3480;

    // 0x1405bfc80: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3467;

    // 0x1405bfc8e: add rdx, rcx
    rdx = v9404;

    // 0x1405bfc91: add rdx, rsi
    rdx = v9398;

    // 0x1405bfcbb: imul rcx, qword ptr [rbp - 0x70]
    rcx = t186;

    // 0x1405bfcc0: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3493;

    // 0x1405bfcc7: sub rsi, rax
    rsi = t187;

    // 0x1405bfcd4: add rsi, rdx
    rsi = t188;

    // 0x1405bfcd7: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8475;

    // 0x1405bfcde: imul rdi, rsi
    rdi = t189;

    // 0x1405bfce2: add rax, rdi
    rax = t190;

    // 0x1405bfce5: sub rcx, rax
    rcx = t191;

    // 0x1405bfce8: add rcx, rdx
    rcx = t192;

    // 0x1405bfceb: sub rsi, rdi
    rsi = t193;

    // 0x1405bfcf2: sub rsi, rcx
    rsi = v9516;

    // 0x1405bfcf5: add rcx, rax
    rcx = v9492;

    // 0x1405bfd02: add rax, rcx
    rax = t194;

    // 0x1405bfd09: add rax, rsi
    rax = v9546;

    // 0x1405bfd1e: mov rax, qword ptr [rbp - 0xb8]
    rax = v6448;

    // 0x1405bfd28: mov r8, qword ptr [rbp - 0x60]
    r8 = v7301;

    // 0x1405bfd2c: imul rcx, r8
    rcx = v9581;

    // 0x1405bfd33: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7544;

    // 0x1405bfd4a: mov r10, qword ptr [rbp - 0x50]
    r10 = v7580;

    // 0x1405bfd52: add rax, rcx
    rax = v9595;

    // 0x1405bfd55: mov rcx, rax
    rcx = v9629;

    // 0x1405bfd5b: mov rdx, rcx
    rdx = v9639;

    // 0x1405bfd5e: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3263;

    // 0x1405bfd79: mov rbx, r9
    rbx = v9013;

    // 0x1405bfd7c: sub rcx, rsi
    rcx = v9639;

    // 0x1405bfd96: add rax, rsi
    rax = v9701;

    // 0x1405bfdaa: add rcx, rdx
    rcx = v9719;

    // 0x1405bfdf0: add rcx, rdx
    rcx = v9783;

    // 0x1405bfdf3: imul rcx, r15
    rcx = v9785;

    // 0x1405bfe07: imul rdi, r14
    rdi = t195;

    // 0x1405bfe0b: sub rdx, rdi
    rdx = t196;

    // 0x1405bfe18: add rsi, rdx
    rsi = t197;

    // 0x1405bfe1b: imul rsi, r8
    rsi = v9829;

    // 0x1405bfe1f: sub rdx, rsi
    rdx = t198;

    // 0x1405bfe2c: add r8, rdx
    r8 = t199;

    // 0x1405bfe33: sub rdx, r8
    rdx = v9841;

    // 0x1405bfe40: add r9, rdx
    r9 = t200;

    // 0x1405bfe47: sub rdx, r9
    rdx = v9863;

    // 0x1405bfe54: add r11, rdx
    r11 = t201;

    // 0x1405bfe5b: add rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x1405bfe62: add rax, rdi
    rax = t202;

    // 0x1405bfe65: add rax, rsi
    rax = t203;

    // 0x1405bfe68: add rax, r8
    rax = v9931;

    // 0x1405bfe6b: add rax, r9
    rax = v9939;

    // 0x1405bfe6e: add rax, r11
    rax = v9947;

    // 0x1405bfe7b: add rcx, rax
    rcx = t204;

    // 0x1405bfe7e: add rcx, qword ptr [rbp - 0x18]
    rcx = t205;

    // 0x1405bfe89: pop rbp
    rbp = v2057;

    // 0x142922228: mov rbp, rsp
    rbp = v9994;

    // 0x14292222b: sub rsp, 0x280
    rsp = 0x7fff001febb0;

    // 0x142922232: mov rax, qword ptr [r12]
    rax = v8890;

    // 0x14292223d: mov rax, qword ptr [r12 + 8]
    rax = v8405;

    // 0x142922249: mov rax, qword ptr [r12 + 0x30]
    rax = v8521;

    // 0x142922255: mov rax, qword ptr [r12 + 0x50]
    rax = v8609;

    // 0x142922261: mov rax, qword ptr [r12 + 0x88]
    rax = v8690;

    // 0x142922270: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v8734;

    // 0x142922278: mov rdx, qword ptr [r12 + 0x198]
    rdx = v9731;

    // 0x1429222ab: mov r8, rcx
    r8 = v10132;

    // 0x1429222c6: mov rcx, rdi
    rcx = v10081;

    // 0x1429222e8: imul rax, r8
    rax = v10189;

    // 0x1429222f4: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x142922303: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v9120;

    // 0x142922312: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v9155;

    // 0x142922321: mov rcx, qword ptr [r12 + 0x100]
    rcx = v9190;

    // 0x142922330: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14292233f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14292234b: mov rcx, qword ptr [r12 + 0x168]
    rcx = v9421;

    // 0x14292235a: mov rcx, qword ptr [r12 + 0x160]
    rcx = v9408;

    // 0x142922369: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9558;

    // 0x142922378: movdqu xmm0, xmmword ptr [rax + rsi]
    zmm0 = 0x0;

    // 0x14292238a: mov r11, rax
    r11 = v10326;

    // 0x1429223b1: mov r8, rdx
    r8 = v10083;

    // 0x1429223bf: mov rax, rsi
    rax = v10156;

    // 0x142922408: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x0;

    // 0x14292240d: imul rdx, rcx
    rdx = v10434;

    // 0x14292241a: mov rax, r13
    rax = v10518;

    // 0x14292242d: mov rdi, rsi
    rdi = v10540;

    // 0x142922438: mov r8, r9
    r8 = v10203;

    // 0x142922449: mov rcx, r13
    rcx = v10518;

    // 0x142922454: mov rcx, rsi
    rcx = v10540;

    // 0x14292245b: mov r10, r9
    r10 = v10203;

    // 0x14292247c: mov rax, r13
    rax = v10518;

    // 0x14292248a: mov rdi, rsi
    rdi = v10540;

    // 0x142922495: mov r10, r9
    r10 = v10203;

    // 0x1429224c5: mov r8, r13
    r8 = v10518;

    // 0x1429224cc: mov rcx, rsi
    rcx = v10540;

    // 0x1429224d3: mov rdi, r9
    rdi = v10203;

    // 0x14292253a: mov rdi, r9
    rdi = v10203;

    // 0x142922541: mov rdx, r13
    rdx = v10518;

    // 0x14292254f: mov r10, rsi
    r10 = v10540;

    // 0x14292260d: mov r10, rbx
    r10 = v11351;

    // 0x142922614: or r12, r10
    r12 = v11355;

    // 0x142922662: or r12, rax
    r12 = v11480;

    // 0x142922670: mov rax, rcx
    rax = v11520;

    // 0x142922684: or r12, rax
    r12 = v11524;

    // 0x1429226c3: or r12, rax
    r12 = v11642;

    // 0x1429226c6: mov rdx, rsi
    rdx = v10540;

    // 0x1429226cd: mov rax, r9
    rax = v10203;

    // 0x1429226db: mov rdx, rbx
    rdx = v11693;

    // 0x1429226ef: or r12, rdx
    r12 = v11697;

    // 0x1429226f2: mov r11, r13
    r11 = v10518;

    // 0x142922700: mov r15, r13
    r15 = v10518;

    // 0x142922707: mov rdx, rsi
    rdx = v10540;

    // 0x14292270e: mov r10, r9
    r10 = v10203;

    // 0x142922747: or r12, rax
    r12 = v11849;

    // 0x14292274a: mov rdx, r14
    rdx = v10197;

    // 0x142922751: mov rax, r13
    rax = v10518;

    // 0x14292275f: mov rdx, rbx
    rdx = v11900;

    // 0x142922773: or r12, rdx
    r12 = v11904;

    // 0x14292277d: mov rdx, r14
    rdx = v10197;

    // 0x142922784: mov r10, r13
    r10 = v10518;

    // 0x1429227ba: mov rdx, r12
    rdx = v11920;

    // 0x1429227c0: or rdx, rax
    rdx = v12038;

    // 0x1429227cd: mov rax, rdx
    rax = v12056;

    // 0x1429227d0: mov r10, rdx
    r10 = v12056;

    // 0x1429227d3: xor rax, rdi
    rax = v12063;

    // 0x1429227da: mov rcx, rax
    rcx = v12076;

    // 0x1429227e1: mov rdx, rax
    rdx = v12076;

    // 0x1429227ee: mov rbx, rdx
    rbx = v12105;

    // 0x1429227fb: mov rdx, r10
    rdx = v12067;

    // 0x1429227fe: mov r12, r10
    r12 = v12067;

    // 0x142922801: xor rdx, rax
    rdx = v12114;

    // 0x142922808: mov rcx, rdx
    rcx = v12127;

    // 0x14292280f: mov r10, rdx
    r10 = v12127;

    // 0x14292287a: mov rcx, r14
    rcx = v10197;

    // 0x1429228a7: mov rax, r14
    rax = v10197;

    // 0x142922935: mov rax, r14
    rax = v10197;

    // 0x14292293c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10693;

    // 0x14292295c: mov rcx, r14
    rcx = v10197;

    // 0x142922993: mov rcx, r9
    rcx = v10203;

    // 0x14292299a: mov rax, rsi
    rax = v10540;

    // 0x1429229a6: mov rcx, rdi
    rcx = v12834;

    // 0x1429229ad: or r10, rcx
    r10 = v12838;

    // 0x1429229b4: mov rcx, r9
    rcx = v10203;

    // 0x1429229bc: mov rdx, rsi
    rdx = v10540;

    // 0x1429229fa: or r10, rax
    r10 = v12967;

    // 0x142922a0d: mov rcx, rdx
    rcx = v13007;

    // 0x142922a21: or r10, rcx
    r10 = v13011;

    // 0x142922a64: or r10, rax
    r10 = v13143;

    // 0x142922a77: mov rdx, rdi
    rdx = v13178;

    // 0x142922a8b: or r10, rdx
    r10 = v13182;

    // 0x142922a95: mov rdx, r14
    rdx = v10197;

    // 0x142922a9f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v11020;

    // 0x142922ad7: or r10, rax
    r10 = v13318;

    // 0x142922ada: mov rcx, r14
    rcx = v10197;

    // 0x142922ae1: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10522;

    // 0x142922aef: mov rdx, rdi
    rdx = v13353;

    // 0x142922b03: or r10, rdx
    r10 = v13357;

    // 0x142922b14: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10594;

    // 0x142922b4a: or r10, rax
    r10 = v13491;

    // 0x142922b57: mov rdx, r10
    rdx = v13498;

    // 0x142922b5a: xor rdx, rax
    rdx = v13505;

    // 0x142922b61: mov rcx, rdx
    rcx = v13516;

    // 0x142922b68: mov rsi, rdx
    rsi = v13516;

    // 0x142922b75: mov r8, rsi
    r8 = v13545;

    // 0x142922b82: mov rsi, r10
    rsi = v13498;

    // 0x142922b85: xor rsi, rdx
    rsi = v13554;

    // 0x142922b8c: mov rcx, rsi
    rcx = v13565;

    // 0x142922b93: mov rdi, rsi
    rdi = v13565;

    // 0x142922bab: mov r11, r8
    r11 = v13594;

    // 0x142922bc0: mov r8, rcx
    r8 = v13635;

    // 0x142922bdb: mov rdx, r12
    rdx = v12118;

    // 0x142922bde: xor rdx, rax
    rdx = v13650;

    // 0x142922be5: mov rcx, rdx
    rcx = v13672;

    // 0x142922bec: mov rsi, rdx
    rsi = v13672;

    // 0x142922bfd: mov r9, qword ptr [rbp - 0x28]
    r9 = v12167;

    // 0x142922c1e: mov rsi, r10
    rsi = v13498;

    // 0x142922c21: xor rsi, rdx
    rsi = v13733;

    // 0x142922c28: mov rcx, rsi
    rcx = v13744;

    // 0x142922c2f: mov rdi, rsi
    rdi = v13744;

    // 0x142922c6e: mov rsi, r12
    rsi = v12118;

    // 0x142922c71: xor rsi, rdx
    rsi = v13830;

    // 0x142922c78: mov rcx, rsi
    rcx = v13841;

    // 0x142922c7f: mov rdi, rsi
    rdi = v13841;

    // 0x142922c86: shr rdi, cl
    rdi = v13856;

    // 0x142922cb5: mov rsi, r10
    rsi = v13498;

    // 0x142922cb8: xor rsi, rdx
    rsi = v13916;

    // 0x142922cbf: mov rcx, rsi
    rcx = v13927;

    // 0x142922cc6: mov rdi, rsi
    rdi = v13927;

    // 0x142922d0d: mov r9, rcx
    r9 = v14039;

    // 0x142922d14: mov rdx, qword ptr [rbp - 0x168]
    rdx = v10205;

    // 0x142922d1b: mov rax, rdx
    rax = v14059;

    // 0x142922d1e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10081;

    // 0x142922d29: mov rdi, qword ptr [rbp - 0x68]
    rdi = v10326;

    // 0x142922d30: mov r8, qword ptr [rbp - 0x48]
    r8 = v10503;

    // 0x142922d44: mov rax, qword ptr [rbp - 0x58]
    rax = v10482;

    // 0x142922d48: imul rax, r9
    rax = v14111;

    // 0x142922d4f: mov rax, rdi
    rax = v14081;

    // 0x142922d55: mov r9, rsi
    r9 = v14063;

    // 0x142922d5b: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10132;

    // 0x142922d5f: imul rcx, rsi
    rcx = v14117;

    // 0x142922d66: mov rcx, rax
    rcx = v14151;

    // 0x142922d81: mov r14, qword ptr [rbp - 0x40]
    r14 = v10083;

    // 0x142922d88: mov rcx, qword ptr [rbp - 0x70]
    rcx = v10405;

    // 0x142922da5: imul rcx, rax
    rcx = v14188;

    // 0x142922de4: mov rsi, r15
    rsi = v14163;

    // 0x142922de7: xor rsi, rax
    rsi = v14276;

    // 0x142922dee: mov rcx, rsi
    rcx = v14287;

    // 0x142922df5: mov rdx, rsi
    rdx = v14287;

    // 0x142922e0c: mov rdi, r15
    rdi = v14163;

    // 0x142922e0f: xor rdi, rsi
    rdi = v14323;

    // 0x142922e16: mov rcx, rdi
    rcx = v14334;

    // 0x142922e1d: mov r8, rdi
    r8 = v14334;

    // 0x142922e3c: mov rsi, r15
    rsi = v14163;

    // 0x142922e3f: xor rsi, rax
    rsi = v14378;

    // 0x142922e46: mov rcx, rsi
    rcx = v14389;

    // 0x142922e4d: mov r9, rsi
    r9 = v14389;

    // 0x142922e78: mov rsi, r15
    rsi = v14163;

    // 0x142922e7b: xor rsi, rax
    rsi = v14445;

    // 0x142922e82: mov rcx, rsi
    rcx = v14456;

    // 0x142922e89: mov r9, rsi
    r9 = v14456;

    // 0x142922ec3: or rcx, rdi
    rcx = v14438;

    // 0x142922edb: mov r9, r15
    r9 = v14163;

    // 0x142922ede: xor r9, rdi
    r9 = v14567;

    // 0x142922ee5: mov rcx, r9
    rcx = v14578;

    // 0x142922eec: mov r11, r9
    r11 = v14578;

    // 0x142922f1e: mov rbx, rcx
    rbx = v14649;

    // 0x142922f2f: mov r8, qword ptr [rbp - 0x138]
    r8 = v10231;

    // 0x142922f36: mov rdx, r8
    rdx = v14671;

    // 0x142922f39: xor rdx, rdi
    rdx = t206;

    // 0x142922f3c: imul rdx, rdi
    rdx = t207;

    // 0x142922f40: mov rcx, rdx
    rcx = v14682;

    // 0x142922f43: shr rcx, 0x3c
    rcx = t208;

    // 0x142922f47: mov rsi, rdx
    rsi = v14682;

    // 0x142922f4a: shr rsi, 0x20
    rsi = t209;

    // 0x142922f4e: shr rsi, cl
    rsi = t210;

    // 0x142922f51: xor rsi, rdx
    rsi = t211;

    // 0x142922f5e: mov r11, r8
    r11 = v14671;

    // 0x142922f61: xor r11, r9
    r11 = t212;

    // 0x142922f64: imul r11, r9
    r11 = t213;

    // 0x142922f68: mov rcx, r11
    rcx = v14729;

    // 0x142922f6b: shr rcx, 0x3c
    rcx = t214;

    // 0x142922f6f: mov rdx, r11
    rdx = v14729;

    // 0x142922f72: shr rdx, 0x20
    rdx = t215;

    // 0x142922f76: shr rdx, cl
    rdx = t216;

    // 0x142922f79: imul rsi, rdi
    rsi = t217;

    // 0x142922f7d: xor rdx, r11
    rdx = t218;

    // 0x142922f80: imul rdx, r9
    rdx = t219;

    // 0x142922f84: xor rsi, rdx
    rsi = t220;

    // 0x142922f91: mov r9, r8
    r9 = v14671;

    // 0x142922f94: xor r9, rdi
    r9 = t221;

    // 0x142922f97: imul r9, rdi
    r9 = t222;

    // 0x142922f9b: mov rcx, r9
    rcx = v14791;

    // 0x142922f9e: shr rcx, 0x3c
    rcx = t223;

    // 0x142922fa2: mov r11, r9
    r11 = v14791;

    // 0x142922fa5: shr r11, 0x20
    r11 = t224;

    // 0x142922fa9: shr r11, cl
    r11 = t225;

    // 0x142922fb6: xor rcx, rsi
    rcx = t226;

    // 0x142922fb9: mov r13, rcx
    r13 = v14822;

    // 0x142922fc3: xor r11, r9
    r11 = t227;

    // 0x142922fc6: imul r11, rdi
    r11 = t228;

    // 0x142922fca: xor r11, rdx
    r11 = t229;

    // 0x142922fd7: xor rcx, r11
    rcx = t230;

    // 0x142922fde: imul rax, rbx
    rax = v14532;

    // 0x142922fe4: or rcx, r13
    rcx = t231;

    // 0x142922fe7: sete sil
    rsi = t232;

    // 0x142922ff5: mov r9, r8
    r9 = v14671;

    // 0x142922ff8: mov rbx, r8
    rbx = v14671;

    // 0x142922ffb: xor r9, rdi
    r9 = t233;

    // 0x142922ffe: imul r9, rdi
    r9 = t234;

    // 0x142923002: mov rcx, r9
    rcx = v14913;

    // 0x142923005: shr rcx, 0x3c
    rcx = t235;

    // 0x142923009: mov r11, r9
    r11 = v14913;

    // 0x14292300c: shr r11, 0x20
    r11 = t236;

    // 0x142923010: shr r11, cl
    r11 = t237;

    // 0x142923013: xor r11, r9
    r11 = t238;

    // 0x142923016: imul r11, rdi
    r11 = t239;

    // 0x14292301a: xor r11, rdx
    r11 = t240;

    // 0x142923029: xor rdi, r11
    rdi = t241;

    // 0x142923033: sete cl
    rcx = t242;

    // 0x142923036: mov r8, rcx
    r8 = v14987;

    // 0x142923043: mov r9, rbx
    r9 = v14904;

    // 0x142923046: xor r9, rdi
    r9 = t243;

    // 0x142923049: imul r9, rdi
    r9 = t244;

    // 0x14292304d: mov rcx, r9
    rcx = v15002;

    // 0x142923050: shr rcx, 0x3c
    rcx = t245;

    // 0x142923054: mov r11, r9
    r11 = v15002;

    // 0x142923057: shr r11, 0x20
    r11 = t246;

    // 0x14292305b: shr r11, cl
    r11 = t247;

    // 0x14292305e: and r8d, esi
    r8 = t248;

    // 0x142923065: xor r11, r9
    r11 = t249;

    // 0x142923068: imul r11, rdi
    r11 = t250;

    // 0x14292306c: xor r11, rdx
    r11 = t251;

    // 0x14292306f: sub r11, rax
    r11 = t252;

    // 0x14292307c: add rdx, r11
    rdx = t253;

    // 0x14292307f: imul rdx, r8
    rdx = t254;

    // 0x14292308d: mov r8, qword ptr [rbp - 0x30]
    r8 = v10270;

    // 0x142923091: mov r9, r8
    r9 = v15092;

    // 0x142923094: xor r9, rdi
    r9 = t255;

    // 0x142923097: imul r9, rdi
    r9 = t256;

    // 0x14292309b: mov rcx, r9
    rcx = v15103;

    // 0x14292309e: shr rcx, 0x3c
    rcx = t257;

    // 0x1429230a2: mov rsi, r9
    rsi = v15103;

    // 0x1429230a5: shr rsi, 0x20
    rsi = t258;

    // 0x1429230a9: shr rsi, cl
    rsi = t259;

    // 0x1429230ac: add rdx, rax
    rdx = t260;

    // 0x1429230af: xor rsi, r9
    rsi = t261;

    // 0x1429230b2: imul rsi, rdi
    rsi = t262;

    // 0x1429230c0: mov r9, r8
    r9 = v15092;

    // 0x1429230c3: xor r9, rdi
    r9 = t263;

    // 0x1429230c6: imul r9, rdi
    r9 = t264;

    // 0x1429230ca: mov rcx, r9
    rcx = v15162;

    // 0x1429230cd: shr rcx, 0x3c
    rcx = t265;

    // 0x1429230d1: mov rax, r9
    rax = v15162;

    // 0x1429230d4: shr rax, 0x20
    rax = t266;

    // 0x1429230d8: shr rax, cl
    rax = t267;

    // 0x1429230db: xor rax, r9
    rax = t268;

    // 0x1429230de: imul rax, rdi
    rax = t269;

    // 0x1429230e2: xor rsi, rax
    rsi = t270;

    // 0x1429230ef: xor rcx, rsi
    rcx = t271;

    // 0x1429230f2: mov r11, rcx
    r11 = v15211;

    // 0x142923106: mov rdi, r8
    rdi = v15092;

    // 0x142923109: xor rdi, rsi
    rdi = t272;

    // 0x14292310c: imul rdi, rsi
    rdi = t273;

    // 0x142923110: mov rcx, rdi
    rcx = v15242;

    // 0x142923113: shr rcx, 0x3c
    rcx = t274;

    // 0x142923117: mov r9, rdi
    r9 = v15242;

    // 0x14292311a: shr r9, 0x20
    r9 = t275;

    // 0x14292311e: shr r9, cl
    r9 = t276;

    // 0x142923121: xor r9, rdi
    r9 = t277;

    // 0x142923124: imul r9, rsi
    r9 = t278;

    // 0x142923128: xor r9, rax
    r9 = t279;

    // 0x142923135: xor rdi, r9
    rdi = t280;

    // 0x14292313f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10390;

    // 0x142923152: sub r9, rdx
    r9 = t281;

    // 0x14292315c: imul r9, rcx
    r9 = v15322;

    // 0x142923160: mov r13, r9
    r13 = v15343;

    // 0x142923163: mov rcx, r11
    rcx = v15218;

    // 0x142923166: or rcx, rdi
    rcx = t282;

    // 0x142923169: sete bl
    rbx = t283;

    // 0x14292316c: and bl, sil
    rbx = t284;

    // 0x142923179: mov rdi, r8
    rdi = v15092;

    // 0x14292317c: xor rdi, rsi
    rdi = t285;

    // 0x14292317f: imul rdi, rsi
    rdi = t286;

    // 0x142923183: mov rcx, rdi
    rcx = v15378;

    // 0x142923186: shr rcx, 0x3c
    rcx = t287;

    // 0x14292318a: mov r9, rdi
    r9 = v15378;

    // 0x14292318d: shr r9, 0x20
    r9 = t288;

    // 0x142923191: shr r9, cl
    r9 = t289;

    // 0x142923194: xor r9, rdi
    r9 = t290;

    // 0x142923197: imul r9, rsi
    r9 = t291;

    // 0x14292319b: xor r9, rax
    r9 = t292;

    // 0x1429231a8: xor rcx, r9
    rcx = t293;

    // 0x1429231b7: sete sil
    rsi = t294;

    // 0x1429231bb: movzx ecx, bl
    rcx = t295;

    // 0x1429231be: and esi, ecx
    rsi = t296;

    // 0x1429231c0: mov r9, rsi
    r9 = v15454;

    // 0x1429231d1: xor r8, rsi
    r8 = t297;

    // 0x1429231d4: imul r8, rsi
    r8 = t298;

    // 0x1429231d8: mov rcx, r8
    rcx = v15483;

    // 0x1429231db: shr rcx, 0x3c
    rcx = t299;

    // 0x1429231df: mov rdi, r8
    rdi = v15483;

    // 0x1429231e2: shr rdi, 0x20
    rdi = t300;

    // 0x1429231e6: shr rdi, cl
    rdi = t301;

    // 0x1429231e9: xor rdi, r8
    rdi = t302;

    // 0x1429231ec: imul rdi, rsi
    rdi = t303;

    // 0x1429231f0: xor rdi, rax
    rdi = t304;

    // 0x1429231fa: mov rax, rdi
    rax = v15523;

    // 0x1429231fd: sub rax, rdx
    rax = t305;

    // 0x142923200: sub rax, r13
    rax = t306;

    // 0x14292320d: add rsi, rax
    rsi = t307;

    // 0x142923210: add r13, rdx
    r13 = t308;

    // 0x14292321d: mov rdi, r15
    rdi = v14163;

    // 0x142923220: xor rdi, rdx
    rdi = v15577;

    // 0x142923227: mov rcx, rdi
    rcx = v15588;

    // 0x14292322e: mov rax, rdi
    rax = v15588;

    // 0x142923238: imul rsi, r9
    rsi = t309;

    // 0x14292323c: add r13, rsi
    r13 = t310;

    // 0x142923254: mov rsi, r15
    rsi = v14163;

    // 0x142923257: xor rsi, rdx
    rsi = v15651;

    // 0x14292325e: mov rcx, rsi
    rcx = v15662;

    // 0x142923265: mov r9, rsi
    r9 = v15662;

    // 0x142923276: mov r11, r14
    r11 = v14167;

    // 0x14292327c: mov r14, qword ptr [rbp - 0x78]
    r14 = v10132;

    // 0x14292328d: sub r12, r13
    r12 = t311;

    // 0x142923297: imul r12, rcx
    r12 = v15717;

    // 0x1429232b2: setne bl
    rbx = t312;

    // 0x1429232c2: mov rsi, r15
    rsi = v14163;

    // 0x1429232c5: xor rsi, rdx
    rsi = v15775;

    // 0x1429232cc: mov rcx, rsi
    rcx = v15786;

    // 0x1429232d3: mov r9, rsi
    r9 = v15786;

    // 0x1429232fb: setne r13b
    r13 = t313;

    // 0x14292330d: mov rsi, r15
    rsi = v14163;

    // 0x142923310: xor rsi, rdx
    rsi = v15859;

    // 0x142923317: mov rcx, rsi
    rcx = v15870;

    // 0x14292331e: mov r9, rsi
    r9 = v15870;

    // 0x142923332: or r13b, bl
    r13 = t313;

    // 0x14292334b: setne bl
    rbx = t312;

    // 0x14292336b: mov rax, r15
    rax = v14163;

    // 0x142923372: mov r8, qword ptr [rbp - 0x160]
    r8 = v10257;

    // 0x142923379: imul rdx, r8
    rdx = t314;

    // 0x14292337d: mov rcx, rdx
    rcx = v15990;

    // 0x142923380: shr rcx, 0x28
    rcx = t315;

    // 0x142923384: add ecx, eax
    rcx = t316;

    // 0x142923386: or r13b, bl
    r13 = t313;

    // 0x142923389: and r13b, r14b
    r13 = t313;

    // 0x14292338c: mov rax, rdx
    rax = v15990;

    // 0x142923399: and rax, rdi
    rax = t317;

    // 0x14292339c: lea rsi, [rdx + r15]
    rsi = v15990;

    // 0x1429233a0: and rsi, rdi
    rsi = t318;

    // 0x1429233a9: lea rax, [rdx + r15 - 1]
    rax = t319;

    // 0x1429233b9: and rax, rdi
    rax = t320;

    // 0x1429233bf: lea edi, [rcx + r9]
    rdi = t316;

    // 0x1429233c3: adc ecx, r9d
    rcx = t321;

    // 0x1429233e0: dec ecx
    rcx = t322;

    // 0x1429233e2: shr ecx, 0x17
    rcx = t323;

    // 0x1429233e5: and ecx, 1
    rcx = t324;

    // 0x1429233e8: mov r14, r15
    r14 = v14163;

    // 0x1429233ef: mov r15, r11
    r15 = v16113;

    // 0x1429233f2: add r15, r8
    r15 = t325;

    // 0x1429233f5: shr r15, 0x3f
    r15 = t326;

    // 0x1429233f9: xor r15d, r14d
    r15 = t327;

    // 0x1429233ff: xor bl, cl
    rbx = t328;

    // 0x142923401: and bl, r15b
    rbx = t329;

    // 0x142923404: xor bl, cl
    rbx = t330;

    // 0x142923406: shl rdi, 0x28
    rdi = t331;

    // 0x14292340a: or rdi, rsi
    rdi = t332;

    // 0x142923417: mov rsi, rdi
    rsi = v16209;

    // 0x14292341a: xor rsi, r9
    rsi = t333;

    // 0x14292341d: imul rsi, r9
    rsi = t334;

    // 0x142923421: mov rcx, rsi
    rcx = v16227;

    // 0x142923424: shr rcx, 0x3c
    rcx = t335;

    // 0x142923428: mov rax, rsi
    rax = v16227;

    // 0x14292342b: shr rax, 0x20
    rax = t336;

    // 0x14292342f: shr rax, cl
    rax = t337;

    // 0x142923432: xor rax, rsi
    rax = t338;

    // 0x14292343f: mov rdx, rdi
    rdx = v16209;

    // 0x142923442: xor rdx, r8
    rdx = t339;

    // 0x142923445: imul rdx, r8
    rdx = t340;

    // 0x142923449: mov rcx, rdx
    rcx = v16274;

    // 0x14292344c: shr rcx, 0x3c
    rcx = t341;

    // 0x142923450: mov rsi, rdx
    rsi = v16274;

    // 0x142923453: shr rsi, 0x20
    rsi = t342;

    // 0x142923457: shr rsi, cl
    rsi = t343;

    // 0x14292345a: imul rax, r9
    rax = t344;

    // 0x14292345e: xor rsi, rdx
    rsi = t345;

    // 0x142923461: imul rsi, r8
    rsi = t346;

    // 0x142923465: xor rax, rsi
    rax = t347;

    // 0x142923472: mov r8, rdi
    r8 = v16209;

    // 0x142923475: xor r8, rdx
    r8 = t348;

    // 0x142923478: imul r8, rdx
    r8 = t349;

    // 0x14292347c: mov rcx, r8
    rcx = v16336;

    // 0x14292347f: shr rcx, 0x3c
    rcx = t350;

    // 0x142923483: mov r9, r8
    r9 = v16336;

    // 0x142923486: shr r9, 0x20
    r9 = t351;

    // 0x14292348a: shr r9, cl
    r9 = t352;

    // 0x142923497: xor rcx, rax
    rcx = t353;

    // 0x14292349a: xor r9, r8
    r9 = t354;

    // 0x14292349d: imul r9, rdx
    r9 = t355;

    // 0x1429234a1: xor r9, rsi
    r9 = t356;

    // 0x1429234ae: xor rax, r9
    rax = t357;

    // 0x1429234b1: or rax, rcx
    rax = t358;

    // 0x1429234be: xor rdi, rdx
    rdi = t359;

    // 0x1429234c1: imul rdi, rdx
    rdi = t360;

    // 0x1429234c5: mov rcx, rdi
    rcx = v16417;

    // 0x1429234c8: shr rcx, 0x3c
    rcx = t361;

    // 0x1429234cc: mov r8, rdi
    r8 = v16417;

    // 0x1429234cf: shr r8, 0x20
    r8 = t362;

    // 0x1429234d3: shr r8, cl
    r8 = t363;

    // 0x1429234d6: xor r8, rdi
    r8 = t364;

    // 0x1429234d9: imul r8, rdx
    r8 = t365;

    // 0x1429234dd: xor r8, rsi
    r8 = t366;

    // 0x1429234ea: xor rcx, r8
    rcx = t367;

    // 0x1429234ed: or rcx, rax
    rcx = t368;

    // 0x1429234f0: not bl
    rbx = t369;

    // 0x1429234f2: setne al
    rax = t370;

    // 0x1429234f5: and al, bl
    rax = t371;

    // 0x1429234f7: xor r14b, al
    r14 = t372;

    // 0x142923504: mov rdi, qword ptr [rbp - 0x90]
    rdi = v12118;

    // 0x14292350b: xor rdi, rsi
    rdi = v16498;

    // 0x142923512: mov rcx, rdi
    rcx = v16509;

    // 0x142923519: mov rdx, rdi
    rdx = v16509;

    // 0x142923520: shr rdx, cl
    rdx = v16524;

    // 0x142923523: and r14b, r15b
    r14 = t373;

    // 0x142923526: add r12, qword ptr [rbp - 0x18]
    r12 = t374;

    // 0x14292353f: xor r10, rsi
    r10 = v16571;

    // 0x142923546: mov rcx, r10
    rcx = v16580;

    // 0x14292354d: mov rdi, r10
    rdi = v16580;

    // 0x142923575: xor r14b, al
    r14 = t375;

    // 0x142923578: movzx eax, r14b
    rax = t376;

    // 0x142923583: and ecx, eax
    rcx = t377;

    // 0x14292358f: sub rax, r12
    rax = t378;

    // 0x142923592: imul rax, rcx
    rax = t379;

    // 0x142923596: mov r8, rcx
    r8 = v16673;

    // 0x14292359d: mov rcx, rdi
    rcx = v16633;

    // 0x1429235a0: sub rcx, r12
    rcx = t380;

    // 0x1429235a3: sub rcx, rax
    rcx = t381;

    // 0x1429235b0: add rdx, rcx
    rdx = t382;

    // 0x1429235b3: add r12, qword ptr [rbp - 0x178]
    r12 = t383;

    // 0x1429235ba: add r12, rax
    r12 = t384;

    // 0x1429235c7: add rcx, r12
    rcx = t385;

    // 0x1429235ca: mov r12, qword ptr [rbp - 0x20]
    r12 = v14039;

    // 0x1429235d2: imul rdx, r12
    rdx = v16727;

    // 0x1429235d6: add rcx, rdx
    rcx = t386;

    // 0x1429235e7: mov r9, qword ptr [rbp - 0x40]
    r9 = v10083;

    // 0x1429235f8: mov r11, qword ptr [rbp - 0xd0]
    r11 = v10029;

    // 0x1429235ff: imul rdx, r11
    rdx = t387;

    // 0x14292360d: mov rsi, rcx
    rsi = v16812;

    // 0x142923613: add rdx, rsi
    rdx = t388;

    // 0x142923616: imul rdx, qword ptr [rbp - 0x70]
    rdx = v16824;

    // 0x14292361b: add rax, rdx
    rax = t389;

    // 0x14292361e: sub r11, rax
    r11 = t390;

    // 0x142923621: add r11, rcx
    r11 = t391;

    // 0x14292363e: mov rdi, r11
    rdi = v16852;

    // 0x142923641: mov r9, qword ptr [rbp - 0x68]
    r9 = v15032;

    // 0x142923645: imul rdi, r9
    rdi = t392;

    // 0x142923649: xor rcx, qword ptr [rbp - 0x138]
    rcx = t393;

    // 0x142923650: add rsi, rcx
    rsi = t394;

    // 0x142923653: sub rsi, rdi
    rsi = t395;

    // 0x142923656: sub rsi, rdx
    rsi = t396;

    // 0x142923659: mov r14, qword ptr [rbp - 0x60]
    r14 = v15330;

    // 0x14292365d: imul rsi, r14
    rsi = v16910;

    // 0x142923661: mov rdx, r11
    rdx = v16852;

    // 0x142923664: sub rdx, rdi
    rdx = t397;

    // 0x142923667: sub rdx, rsi
    rdx = t398;

    // 0x14292366a: mov r11, rdx
    r11 = v16934;

    // 0x14292366d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15725;

    // 0x142923678: or rdx, r8
    rdx = t399;

    // 0x14292367b: mov r8, rdx
    r8 = v16964;

    // 0x14292367e: mov r15, qword ptr [rbp - 0x58]
    r15 = v15454;

    // 0x142923682: or r8, r15
    r8 = t400;

    // 0x142923685: imul r8, r11
    r8 = t401;

    // 0x142923689: add rdi, rax
    rdi = t402;

    // 0x14292368c: add rdi, rsi
    rdi = t403;

    // 0x142923699: add rax, rdi
    rax = t404;

    // 0x14292369c: add rax, r8
    rax = t405;

    // 0x1429236b4: mov r13, qword ptr [rbp - 0x130]
    r13 = v10042;

    // 0x1429236bb: imul r10, r13
    r10 = t406;

    // 0x1429236c1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v14627;

    // 0x1429236c8: or rsi, qword ptr [rbp - 0xc0]
    rsi = v14547;

    // 0x1429236d2: mov rdi, rax
    rdi = v17057;

    // 0x1429236d5: or rdi, r9
    rdi = v16881;

    // 0x1429236df: imul rdi, r13
    rdi = t407;

    // 0x1429236ed: mov rsi, rdi
    rsi = v17079;

    // 0x1429236f0: imul rsi, r9
    rsi = t408;

    // 0x1429236f4: add rsi, r10
    rsi = t409;

    // 0x1429236fb: imul r11, r13
    r11 = t410;

    // 0x142923706: mov r10, r13
    r10 = v17035;

    // 0x142923709: and r10, rbx
    r10 = t411;

    // 0x14292370c: add r10, r11
    r10 = t412;

    // 0x14292370f: imul rdi, r8
    rdi = t413;

    // 0x142923713: imul r13, r9
    r13 = t414;

    // 0x142923717: mov r11, qword ptr [rbp - 0x40]
    r11 = v10083;

    // 0x14292372f: add r10, r8
    r10 = t415;

    // 0x142923732: add r10, rdi
    r10 = t416;

    // 0x142923735: mov r8, r13
    r8 = v17128;

    // 0x142923738: add r8, rdi
    r8 = t417;

    // 0x14292373b: or r15, r14
    r15 = t418;

    // 0x14292373e: imul r10, r15
    r10 = t419;

    // 0x142923749: add rsi, r10
    rsi = t420;

    // 0x14292374c: sub r8, r10
    r8 = t421;

    // 0x14292374f: imul r8, rdx
    r8 = t422;

    // 0x142923753: add r8, rsi
    r8 = t423;

    // 0x14292375f: mov rdi, qword ptr [rbp - 0x188]
    rdi = v15835;

    // 0x142923771: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15941;

    // 0x142923777: or rdi, qword ptr [rbp - 0x170]
    rdi = v10102;

    // 0x14292377e: mov esi, dword ptr [rbp - 0x18]
    rsi = t376;

    // 0x142923781: mov ebx, esi
    rbx = t376;

    // 0x142923783: xor bl, 1
    rbx = t424;

    // 0x142923786: or rdi, r12
    rdi = v16763;

    // 0x142923789: movzx esi, bl
    rsi = t425;

    // 0x14292378c: or rdi, rsi
    rdi = t426;

    // 0x14292379d: imul rsi, rdi
    rsi = t427;

    // 0x1429237ab: add rdi, rsi
    rdi = t428;

    // 0x1429237ae: imul rdi, qword ptr [rbp - 0x98]
    rdi = t429;

    // 0x1429237bd: mov r9, qword ptr [rbp - 0x198]
    r9 = v15427;

    // 0x1429237c4: or r9, qword ptr [rbp - 0x1a0]
    r9 = t430;

    // 0x1429237cb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v10068;

    // 0x1429237d2: sub rdi, rcx
    rdi = t431;

    // 0x1429237d5: mov rsi, r11
    rsi = v17132;

    // 0x1429237e2: mov r8b, byte ptr [rbp - 0x50]
    r8 = t432;

    // 0x1429237e9: or r9, qword ptr [rbp - 0x1a8]
    r9 = t433;

    // 0x1429237f0: setne sil
    rsi = t434;

    // 0x1429237f4: or sil, r8b
    rsi = t434;

    // 0x1429237f7: and sil, bl
    rsi = t435;

    // 0x1429237fa: movzx esi, sil
    rsi = t436;

    // 0x1429237fe: or rsi, rdx
    rsi = t437;

    // 0x142923801: imul rsi, rdi
    rsi = t438;

    // 0x142923805: add rsi, rcx
    rsi = t439;

    // 0x142923816: mov r8, qword ptr [rbp - 0x180]
    r8 = v14163;

    // 0x14292381d: mov rsi, r8
    rsi = v17465;

    // 0x142923820: xor rsi, rdx
    rsi = v17463;

    // 0x142923827: mov rcx, rsi
    rcx = v17476;

    // 0x14292382e: mov rdi, rsi
    rdi = v17476;

    // 0x142923849: mov rsi, r8
    rsi = v17465;

    // 0x14292384c: xor rsi, rdx
    rsi = v17516;

    // 0x142923853: mov rcx, rsi
    rcx = v17527;

    // 0x142923856: mov r8, rsi
    r8 = v17527;

    // 0x142923882: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v14969;

    // 0x142923889: or rsi, qword ptr [rbp - 0x1b8]
    rsi = t440;

    // 0x142923890: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10218;

    // 0x142923897: sub rcx, rdx
    rcx = t441;

    // 0x1429238a4: add rcx, rdx
    rcx = t442;

    // 0x1429238a7: mov rdx, rcx
    rdx = v17615;

    // 0x1429238aa: or rsi, qword ptr [rbp - 0x80]
    rsi = t443;

    // 0x1429238ae: setne cl
    rcx = t444;

    // 0x1429238b6: or rax, r15
    rax = v17190;

    // 0x1429238b9: imul rax, rdx
    rax = t445;

    // 0x1429238cb: mov r10, qword ptr [rbp - 0x88]
    r10 = v12379;

    // 0x1429238d2: mov rax, r10
    rax = v17667;

    // 0x1429238d5: xor rax, rsi
    rax = v17665;

    // 0x1429238dc: mov rcx, rax
    rcx = v17678;

    // 0x1429238e3: mov rdx, rax
    rdx = v17678;

    // 0x1429238fa: mov r8, r10
    r8 = v17667;

    // 0x1429238fd: xor r8, rdi
    r8 = v17714;

    // 0x142923904: mov rcx, r8
    rcx = v17725;

    // 0x14292390b: mov rax, r8
    rax = v17725;

    // 0x14292392d: mov r8, r10
    r8 = v17667;

    // 0x142923930: xor r8, rdi
    r8 = v17776;

    // 0x142923937: mov rcx, r8
    rcx = v17787;

    // 0x14292393e: mov rsi, r8
    rsi = v17787;

    // 0x142923969: mov r8, r10
    r8 = v17667;

    // 0x14292396c: xor r8, rdi
    r8 = v17843;

    // 0x142923973: mov rcx, r8
    rcx = v17854;

    // 0x14292397a: mov rdx, r8
    rdx = v17854;

    // 0x142923991: or rcx, r9
    rcx = v17818;

    // 0x1429239ab: or rax, rcx
    rax = v17892;

    // 0x1429239b7: mov rax, qword ptr [rbp - 0x1c0]
    rax = v13130;

    // 0x1429239d4: mov rdi, rax
    rdi = v17956;

    // 0x1429239d7: xor rdi, rsi
    rdi = v17958;

    // 0x1429239de: mov rcx, rdi
    rcx = v17969;

    // 0x1429239e5: mov rdx, rdi
    rdx = v17969;

    // 0x142923a00: mov rdi, rax
    rdi = v17956;

    // 0x142923a03: xor rdi, rsi
    rdi = v18009;

    // 0x142923a0a: mov rcx, rdi
    rcx = v18020;

    // 0x142923a11: mov r8, rdi
    r8 = v18020;

    // 0x142923a3c: mov r8, rax
    r8 = v17956;

    // 0x142923a3f: xor r8, rdi
    r8 = v18076;

    // 0x142923a46: mov rcx, r8
    rcx = v18087;

    // 0x142923a4d: mov r9, r8
    r9 = v18087;

    // 0x142923a78: xor rax, r8
    rax = v18143;

    // 0x142923a7f: mov rcx, rax
    rcx = v18152;

    // 0x142923a86: mov r9, rax
    r9 = v18152;

    // 0x142923a90: or rdi, rsi
    rdi = v18069;

    // 0x142923aac: or rax, rdi
    rax = v18181;

    // 0x142923ab2: mov r11, rcx
    r11 = v18229;

    // 0x142923ad8: mov rdi, rax
    rdi = v18261;

    // 0x142923adb: xor rdi, rsi
    rdi = v18263;

    // 0x142923ae2: mov rcx, rdi
    rcx = v18274;

    // 0x142923ae9: mov rdx, rdi
    rdx = v18274;

    // 0x142923b04: mov r8, rax
    r8 = v18261;

    // 0x142923b07: xor r8, rsi
    r8 = v18314;

    // 0x142923b0e: mov rcx, r8
    rcx = v18325;

    // 0x142923b15: mov rdi, r8
    rdi = v18325;

    // 0x142923b33: mov r9, rax
    r9 = v18261;

    // 0x142923b36: xor r9, r8
    r9 = v18372;

    // 0x142923b3d: mov rcx, r9
    rcx = v18383;

    // 0x142923b44: mov rsi, r9
    rsi = v18383;

    // 0x142923b6f: xor rax, rdi
    rax = v18439;

    // 0x142923b76: mov rcx, rax
    rcx = v18448;

    // 0x142923b7d: mov r8, rax
    r8 = v18448;

    // 0x142923b94: or rcx, r10
    rcx = v18414;

    // 0x142923bb7: or rax, rcx
    rax = v18486;

    // 0x142923bbd: mov r10, rdx
    r10 = v18543;

    // 0x142923be3: mov r9, rdx
    r9 = v18575;

    // 0x142923be6: xor r9, rdi
    r9 = v18577;

    // 0x142923bed: mov rcx, r9
    rcx = v18588;

    // 0x142923bf4: mov r8, r9
    r8 = v18588;

    // 0x142923c1a: mov r9, rdx
    r9 = v18575;

    // 0x142923c1d: xor r9, rdi
    r9 = v18637;

    // 0x142923c24: mov rcx, r9
    rcx = v18648;

    // 0x142923c2b: mov rsi, r9
    rsi = v18648;

    // 0x142923c56: mov r9, rdx
    r9 = v18575;

    // 0x142923c59: xor r9, r8
    r9 = v18704;

    // 0x142923c60: mov rcx, r9
    rcx = v18715;

    // 0x142923c67: mov r10, r9
    r10 = v18715;

    // 0x142923c92: xor rdx, r9
    rdx = v18771;

    // 0x142923c99: mov rcx, rdx
    rcx = v18780;

    // 0x142923ca0: mov r10, rdx
    r10 = v18780;

    // 0x142923caa: or r8, rdi
    r8 = v18697;

    // 0x142923cc6: or rcx, r8
    rcx = v18809;

    // 0x142923ccc: mov rsi, rdx
    rsi = v18857;

    // 0x142923cd6: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v11836;

    // 0x142923cf3: mov r9, rdx
    r9 = v18889;

    // 0x142923cf6: xor r9, r8
    r9 = v18891;

    // 0x142923cfd: mov rcx, r9
    rcx = v18902;

    // 0x142923d04: mov rdi, r9
    rdi = v18902;

    // 0x142923d29: mov r9, rdx
    r9 = v18889;

    // 0x142923d2c: xor r9, rax
    r9 = v18951;

    // 0x142923d33: mov rcx, r9
    rcx = v18962;

    // 0x142923d3a: mov r8, r9
    r8 = v18962;

    // 0x142923d58: mov r10, rdx
    r10 = v18889;

    // 0x142923d5b: xor r10, r9
    r10 = v19009;

    // 0x142923d62: mov rcx, r10
    rcx = v19020;

    // 0x142923d69: mov rax, r10
    rax = v19020;

    // 0x142923d94: xor rdx, r8
    rdx = v19076;

    // 0x142923d9b: mov rcx, rdx
    rcx = v19085;

    // 0x142923da2: mov r9, rdx
    r9 = v19085;

    // 0x142923db9: or rcx, r11
    rcx = v19051;

    // 0x142923dd3: or rax, rcx
    rax = v19123;

    // 0x142923e06: mov r9, rax
    r9 = v19212;

    // 0x142923e09: xor r9, r8
    r9 = v19214;

    // 0x142923e10: mov rcx, r9
    rcx = v19225;

    // 0x142923e17: mov rdi, r9
    rdi = v19225;

    // 0x142923e2b: mov r11, rax
    r11 = v19212;

    // 0x142923e2e: xor r11, r10
    r11 = v19254;

    // 0x142923e35: mov rcx, r11
    rcx = v19265;

    // 0x142923e3c: mov rsi, r11
    rsi = v19265;

    // 0x142923e6e: mov r9, rax
    r9 = v19212;

    // 0x142923e71: xor r9, rdi
    r9 = v19332;

    // 0x142923e78: mov rcx, r9
    rcx = v19343;

    // 0x142923e7f: mov r10, r9
    r10 = v19343;

    // 0x142923ea0: or rdi, r8
    rdi = v19325;

    // 0x142923ead: xor rax, r8
    rax = v19406;

    // 0x142923eb4: mov rcx, rax
    rcx = v19415;

    // 0x142923ebb: mov r9, rax
    r9 = v19415;

    // 0x142923ede: or rax, rdi
    rax = v19399;

    // 0x142923ee4: mov r11, rcx
    r11 = v19485;

    // 0x142923ef8: mov r10, qword ptr [rbp - 0xf0]
    r10 = v10783;

    // 0x142923eff: mov rdi, r10
    rdi = v19502;

    // 0x142923f02: xor rdi, rsi
    rdi = v19500;

    // 0x142923f09: mov rcx, rdi
    rcx = v19513;

    // 0x142923f10: mov rax, rdi
    rax = v19513;

    // 0x142923f2b: mov rdi, r10
    rdi = v19502;

    // 0x142923f2e: xor rdi, rsi
    rdi = v19553;

    // 0x142923f35: mov rcx, rdi
    rcx = v19564;

    // 0x142923f3c: mov r8, rdi
    r8 = v19564;

    // 0x142923f67: mov r8, r10
    r8 = v19502;

    // 0x142923f6a: xor r8, rdi
    r8 = v19620;

    // 0x142923f71: mov rcx, r8
    rcx = v19631;

    // 0x142923f78: mov r9, r8
    r9 = v19631;

    // 0x142923fa3: mov r9, r10
    r9 = v19502;

    // 0x142923fa6: xor r9, r8
    r9 = v19687;

    // 0x142923fad: mov rcx, r9
    rcx = v19698;

    // 0x142923fb0: mov r10, r9
    r10 = v19698;

    // 0x142923fbe: or rdi, rsi
    rdi = v19613;

    // 0x142923fe2: or rcx, rdi
    rcx = v19727;

    // 0x142923fe8: mov r11, rdx
    r11 = v19791;

    // 0x142923ff2: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v12954;

    // 0x14292400f: mov rsi, rdx
    rsi = v19823;

    // 0x142924012: xor rsi, r8
    rsi = v19825;

    // 0x142924019: mov rcx, rsi
    rcx = v19836;

    // 0x142924020: mov rdi, rsi
    rdi = v19836;

    // 0x142924037: mov r10, rdx
    r10 = v19823;

    // 0x14292403a: xor r10, r9
    r10 = v19872;

    // 0x142924041: mov rcx, r10
    rcx = v19883;

    // 0x142924048: mov rsi, r10
    rsi = v19883;

    // 0x14292406a: mov r9, rdx
    r9 = v19823;

    // 0x14292406d: xor r9, r8
    r9 = v19934;

    // 0x142924074: mov rcx, r9
    rcx = v19945;

    // 0x14292407b: mov r10, r9
    r10 = v19945;

    // 0x1429240a9: or rdi, rcx
    rdi = v19976;

    // 0x1429240b6: xor rdx, r8
    rdx = v20017;

    // 0x1429240bd: mov rcx, rdx
    rcx = v20026;

    // 0x1429240c4: mov r9, rdx
    r9 = v20026;

    // 0x1429240ee: or rcx, rdi
    rcx = v20010;

    // 0x142924111: mov r9, rsi
    r9 = v20124;

    // 0x142924114: xor r9, r8
    r9 = v20126;

    // 0x14292411b: mov rcx, r9
    rcx = v20137;

    // 0x142924122: mov rdi, r9
    rdi = v20137;

    // 0x14292413d: mov r10, rsi
    r10 = v20124;

    // 0x142924140: xor r10, r8
    r10 = v20177;

    // 0x142924147: mov rcx, r10
    rcx = v20188;

    // 0x14292414e: mov r9, r10
    r9 = v20188;

    // 0x14292416c: mov r11, rsi
    r11 = v20124;

    // 0x14292416f: xor r11, r10
    r11 = v20235;

    // 0x142924176: mov rcx, r11
    rcx = v20246;

    // 0x14292417d: mov r8, r11
    r8 = v20246;

    // 0x1429241a8: xor rsi, r9
    rsi = v20302;

    // 0x1429241af: mov rcx, rsi
    rcx = v20311;

    // 0x1429241b6: mov r10, rsi
    r10 = v20311;

    // 0x1429241cd: or rcx, rbx
    rcx = v20277;

    // 0x1429241f3: or rsi, rcx
    rsi = v20349;

    // 0x1429241fe: mov rax, qword ptr [rbp - 0x220]
    rax = v11467;

    // 0x14292421e: mov r9, rax
    r9 = v20455;

    // 0x142924221: xor r9, r8
    r9 = v20457;

    // 0x142924228: mov rcx, r9
    rcx = v20468;

    // 0x14292422f: mov rdx, r9
    rdx = v20468;

    // 0x142924251: mov r8, rax
    r8 = v20455;

    // 0x142924254: xor r8, rsi
    r8 = v20517;

    // 0x14292425b: mov rcx, r8
    rcx = v20528;

    // 0x142924262: mov r9, r8
    r9 = v20528;

    // 0x14292428d: mov r8, rax
    r8 = v20455;

    // 0x142924290: xor r8, r10
    r8 = v20584;

    // 0x142924297: mov rcx, r8
    rcx = v20595;

    // 0x14292429e: mov r9, r8
    r9 = v20595;

    // 0x1429242c9: xor rax, r9
    rax = v20651;

    // 0x1429242d0: mov rcx, rax
    rcx = v20660;

    // 0x1429242d7: mov r11, rax
    r11 = v20660;

    // 0x1429242e1: or r8, rsi
    r8 = v20577;

    // 0x1429242fd: or rax, r8
    rax = v20689;

    // 0x14292430b: mov rax, qword ptr [rbp - 0x100]
    rax = v11629;

    // 0x142924328: mov r8, rax
    r8 = v20765;

    // 0x14292432b: xor r8, rdx
    r8 = v20767;

    // 0x142924332: mov rcx, r8
    rcx = v20778;

    // 0x142924339: mov rsi, r8
    rsi = v20778;

    // 0x142924354: mov r11, rax
    r11 = v20765;

    // 0x142924357: xor r11, r8
    r11 = v20818;

    // 0x14292435e: mov rcx, r11
    rcx = v20829;

    // 0x142924365: mov rdx, r11
    rdx = v20829;

    // 0x142924383: mov rbx, rax
    rbx = v20765;

    // 0x142924386: xor rbx, r11
    rbx = v20876;

    // 0x14292438d: mov rcx, rbx
    rcx = v20887;

    // 0x142924394: mov r8, rbx
    r8 = v20887;

    // 0x1429243bf: xor rax, rsi
    rax = v20943;

    // 0x1429243c6: mov rcx, rax
    rcx = v20952;

    // 0x1429243cd: mov r11, rax
    r11 = v20952;

    // 0x1429243e4: or rcx, r12
    rcx = v20918;

    // 0x142924406: or rax, rcx
    rax = v20990;

    // 0x142924414: mov rax, qword ptr [rbp - 0x1f0]
    rax = v13305;

    // 0x142924431: mov r12, rax
    r12 = v21073;

    // 0x142924434: xor r12, rbx
    r12 = v21075;

    // 0x14292443b: mov rcx, r12
    rcx = v21086;

    // 0x142924442: mov r8, r12
    r8 = v21086;

    // 0x142924464: mov r12, rax
    r12 = v21073;

    // 0x142924467: xor r12, rdx
    r12 = v21140;

    // 0x14292446e: mov rcx, r12
    rcx = v21151;

    // 0x142924475: mov rbx, r12
    rbx = v21151;

    // 0x142924493: mov r13, rax
    r13 = v21073;

    // 0x142924496: xor r13, r12
    r13 = v21198;

    // 0x14292449d: mov rcx, r13
    rcx = v21209;

    // 0x1429244a4: mov rdx, r13
    rdx = v21209;

    // 0x1429244cf: xor rax, rbx
    rax = v21265;

    // 0x1429244d6: mov rcx, rax
    rcx = v21274;

    // 0x1429244dd: mov r12, rax
    r12 = v21274;

    // 0x1429244f4: or rcx, rsi
    rcx = v21240;

    // 0x14292450e: or rax, rcx
    rax = v21312;

    // 0x142924545: mov r13, rsi
    r13 = v21395;

    // 0x142924548: xor r13, rdi
    r13 = v21397;

    // 0x14292454f: mov rcx, r13
    rcx = v21408;

    // 0x142924556: mov r8, r13
    r8 = v21408;

    // 0x14292456a: mov rax, rsi
    rax = v21395;

    // 0x14292456d: xor rax, r11
    rax = v21437;

    // 0x142924574: mov rcx, rax
    rcx = v21448;

    // 0x14292457b: mov rdx, rax
    rdx = v21448;

    // 0x1429245ad: mov r8, rsi
    r8 = v21395;

    // 0x1429245b0: xor r8, rax
    r8 = v21515;

    // 0x1429245b7: mov rcx, r8
    rcx = v21526;

    // 0x1429245be: mov r11, r8
    r11 = v21526;

    // 0x1429245df: or rax, rdi
    rax = v21508;

    // 0x1429245ec: xor rsi, rdi
    rsi = v21589;

    // 0x1429245f3: mov rcx, rsi
    rcx = v21598;

    // 0x1429245fa: mov r8, rsi
    r8 = v21598;

    // 0x14292461d: or rcx, rax
    rcx = v21582;

    // 0x14292463f: mov rdi, rsi
    rdi = v21687;

    // 0x142924642: xor rdi, rdx
    rdi = v21689;

    // 0x142924649: mov rcx, rdi
    rcx = v21700;

    // 0x142924650: mov rax, rdi
    rax = v21700;

    // 0x142924675: mov r11, rsi
    r11 = v21687;

    // 0x142924678: xor r11, rdi
    r11 = v21756;

    // 0x14292467f: mov rcx, r11
    rcx = v21767;

    // 0x142924686: mov rdx, r11
    rdx = v21767;

    // 0x1429246a4: mov r11, rsi
    r11 = v21687;

    // 0x1429246a7: xor r11, r9
    r11 = v21814;

    // 0x1429246ae: mov rcx, r11
    rcx = v21825;

    // 0x1429246b5: mov r12, r11
    r12 = v21825;

    // 0x1429246e3: xor rsi, r10
    rsi = v20584;

    // 0x1429246ea: mov rcx, rsi
    rcx = v21897;

    // 0x1429246f1: mov r9, rsi
    r9 = v21897;

    // 0x1429246fb: or rdx, rdi
    rdx = v21856;

    // 0x142924718: or rax, rdx
    rax = v21926;

    // 0x14292472b: mov rax, qword ptr [rbp - 0x210]
    rax = v13478;

    // 0x142924748: mov r8, rax
    r8 = v22016;

    // 0x14292474b: xor r8, rdx
    r8 = v22018;

    // 0x142924752: mov rcx, r8
    rcx = v22029;

    // 0x142924759: mov rdi, r8
    rdi = v22029;

    // 0x14292476d: mov r11, rax
    r11 = v22016;

    // 0x142924770: xor r11, r9
    r11 = v22058;

    // 0x142924777: mov rcx, r11
    rcx = v22069;

    // 0x14292477e: mov r12, r11
    r12 = v22069;

    // 0x1429247b0: mov r9, rax
    r9 = v22016;

    // 0x1429247b3: xor r9, rdx
    r9 = v22136;

    // 0x1429247ba: mov rcx, r9
    rcx = v22147;

    // 0x1429247c1: mov r11, r9
    r11 = v22147;

    // 0x1429247e2: or rdx, r8
    rdx = v22129;

    // 0x1429247ef: xor rax, r8
    rax = v22210;

    // 0x1429247f6: mov rcx, rax
    rcx = v22219;

    // 0x1429247fd: mov r9, rax
    r9 = v22219;

    // 0x142924820: or rax, rdx
    rax = v22203;

    // 0x142924827: mov rax, qword ptr [rbp - 0x230]
    rax = v12025;

    // 0x142924844: mov r9, rdx
    r9 = v22308;

    // 0x142924847: xor r9, rax
    r9 = v22310;

    // 0x14292484e: mov rcx, r9
    rcx = v22321;

    // 0x142924855: mov r8, r9
    r8 = v22321;

    // 0x142924869: mov r11, qword ptr [rbp - 0x208]
    r11 = v14219;

    // 0x142924870: mov r12, qword ptr [rbp - 0x200]
    r12 = v14257;

    // 0x14292488c: mov r9, rdx
    r9 = v22308;

    // 0x14292488f: xor r9, rax
    r9 = v22378;

    // 0x142924896: mov rcx, r9
    rcx = v22389;

    // 0x14292489d: mov r11, r9
    r11 = v22389;

    // 0x1429248c8: mov r9, rdx
    r9 = v22308;

    // 0x1429248cb: xor r9, rax
    r9 = v22445;

    // 0x1429248d2: mov rcx, r9
    rcx = v22456;

    // 0x1429248d9: mov r11, r9
    r11 = v22456;

    // 0x142924904: xor rdx, r9
    rdx = v22512;

    // 0x14292490b: mov rcx, rdx
    rcx = v22521;

    // 0x142924912: mov r11, rdx
    r11 = v22521;

    // 0x14292491c: or rax, r12
    rax = v22438;

    // 0x14292493e: or rcx, rax
    rcx = v22550;

    // 0x142924941: mov r13, qword ptr [rbp - 0x240]
    r13 = v8966;

    // 0x142924948: mov rax, qword ptr [rbp - 0x28]
    rax = v16774;

    // 0x142924950: mov rax, qword ptr [rbp - 0x90]
    rax = v17012;

    // 0x14292495b: mov rax, qword ptr [rbp - 0x130]
    rax = v17232;

    // 0x142924966: mov rax, qword ptr [rbp - 0x98]
    rax = v17341;

    // 0x142924971: mov rax, qword ptr [rbp - 0x50]
    rax = v17444;

    // 0x14292498d: mov r9, qword ptr [rbp - 0x80]
    r9 = v17650;

    // 0x142924991: add r9, qword ptr [rbp - 0xa0]
    r9 = t446;

    // 0x1429249d4: sub rsi, r9
    rsi = t447;

    // 0x1429249d7: mov r8, r9
    r8 = v22701;

    // 0x1429249da: add rcx, rsi
    rcx = t448;

    // 0x1429249dd: add rax, rsi
    rax = t449;

    // 0x1429249e0: add rdx, rsi
    rdx = t450;

    // 0x1429249e3: mov r9, qword ptr [rbp - 0x38]
    r9 = v15725;

    // 0x1429249e7: imul rcx, r9
    rcx = v22748;

    // 0x1429249eb: sub rax, rcx
    rax = t451;

    // 0x1429249ee: sub rdx, rcx
    rdx = t452;

    // 0x1429249f1: add rcx, r8
    rcx = t453;

    // 0x1429249f4: mov r15, qword ptr [rbp - 0x48]
    r15 = v16673;

    // 0x1429249f8: imul rax, r15
    rax = t454;

    // 0x1429249fc: sub rdx, rax
    rdx = t455;

    // 0x1429249ff: add rcx, rax
    rcx = t456;

    // 0x142924a0c: add rax, rcx
    rax = t457;

    // 0x142924a0f: mov r11, qword ptr [rbp - 0x20]
    r11 = v16763;

    // 0x142924a13: imul rdx, r11
    rdx = v22808;

    // 0x142924a17: add rax, rdx
    rax = t458;

    // 0x142924a2b: mov rdx, qword ptr [rbp - 0x138]
    rdx = v10231;

    // 0x142924a32: imul rax, rdx
    rax = t459;

    // 0x142924a40: imul rcx, rdx
    rcx = t460;

    // 0x142924a4e: add rdx, rcx
    rdx = t461;

    // 0x142924a5b: add rcx, rax
    rcx = t462;

    // 0x142924a5e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v17307;

    // 0x142924a62: imul rdx, rsi
    rdx = t463;

    // 0x142924a66: add rcx, rdx
    rcx = t464;

    // 0x142924a7a: imul rax, rsi
    rax = t465;

    // 0x142924a88: add r8, rax
    r8 = t466;

    // 0x142924a8b: imul r8, qword ptr [rbp - 0x248]
    r8 = t467;

    // 0x142924a9d: mov rsi, qword ptr [rbp - 0x160]
    rsi = v10257;

    // 0x142924aa4: mov rcx, rsi
    rcx = v22940;

    // 0x142924aa7: imul rcx, rax
    rcx = t468;

    // 0x142924aab: add rax, rcx
    rax = t469;

    // 0x142924aae: inc rax
    rax = t470;

    // 0x142924ab1: imul rax, r9
    rax = v22956;

    // 0x142924abf: mov rdx, rsi
    rdx = v22940;

    // 0x142924ac2: mov r9, rsi
    r9 = v22940;

    // 0x142924ac5: imul rdx, rcx
    rdx = t471;

    // 0x142924ac9: sub rdx, rax
    rdx = t472;

    // 0x142924acc: lea rsi, [rdx + rcx]
    rsi = t473;

    // 0x142924ad0: inc rsi
    rsi = t474;

    // 0x142924ad3: imul rsi, r15
    rsi = t475;

    // 0x142924ad7: add rsi, rax
    rsi = t476;

    // 0x142924ada: add r9, rsi
    r9 = t477;

    // 0x142924add: neg rsi
    rsi = t478;

    // 0x142924ae0: imul rsi, r11
    rsi = v23014;

    // 0x142924ae4: add rsi, r9
    rsi = t479;

    // 0x142924ae7: mov al, byte ptr [rbp - 0x88]
    rax = t480;

    // 0x142924aed: neg al
    rax = t481;

    // 0x142924aef: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v18229;

    // 0x142924b05: mov rax, qword ptr [rbp - 0xa8]
    rax = v18543;

    // 0x142924b18: mov rax, qword ptr [rbp - 0xd8]
    rax = v18857;

    // 0x142924b24: mov rax, qword ptr [rbp - 0xc8]
    rax = v19166;

    // 0x142924b34: mov rax, qword ptr [rbp - 0xe8]
    rax = v19485;

    // 0x142924b41: mov r9, rax
    r9 = v23149;

    // 0x142924b4e: and rcx, rax
    rcx = v23158;

    // 0x142924b54: mov r9, qword ptr [rbp - 0xf0]
    r9 = v19791;

    // 0x142924b62: mov r11, r9
    r11 = v23184;

    // 0x142924b6f: and rcx, r9
    rcx = v23193;

    // 0x142924b7c: movabs r11, 0xffffffffffffff
    r11 = 0xffffffffffffff;

    // 0x142924b86: and rcx, r11
    rcx = v23224;

    // 0x142924b89: or rcx, r14
    rcx = 0xffffffffffffffff;

    // 0x142924b9d: shl r15d, 8
    r15 = 0xffffff00;

    // 0x142924bd1: shl rbx, 0x20
    rbx = 0xffffffff00000000;

    // 0x142924bd8: and r14, rax
    r14 = v23158;

    // 0x142924be5: and r14, r9
    r14 = v23193;

    // 0x142924bf1: and r14, r11
    r14 = v23224;

    // 0x142924bf7: shl r12, 0x38
    r12 = 0xff00000000000000;

    // 0x142924bfb: or r14, r12
    r14 = 0xffffffffffffffff;

    // 0x142924c08: imul rdi, rcx
    rdi = 0x63f37a57d0beb06e;

    // 0x142924c16: mov rax, rcx
    rax = v23233;

    // 0x142924c1c: mov r9, rax
    r9 = v23459;

    // 0x142924c1f: add rdx, rdi
    rdx = 0xb041388dda308c9a;

    // 0x142924c26: add r10, rdx
    r10 = 0x63f37a57d0beb06d;

    // 0x142924c29: mov rax, qword ptr [rbp - 0x170]
    rax = v10102;

    // 0x14045683e: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x140456843;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t482;
    *(uint8_t*)0x7fff001fee4e = t483;
    *(uint8_t*)0x7fff001fee4d = t484;
    *(uint8_t*)0x7fff001fee4c = t485;
    *(uint8_t*)0x7fff001fee4b = t486;
    *(uint8_t*)0x7fff001fee4a = t487;
    *(uint8_t*)0x7fff001fee49 = t488;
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
    *(uint8_t*)0x7fff001fee77 = t489;
    *(uint8_t*)0x7fff001fee76 = t490;
    *(uint8_t*)0x7fff001fee75 = t491;
    *(uint8_t*)0x7fff001fee74 = t492;
    *(uint8_t*)0x7fff001fee73 = t493;
    *(uint8_t*)0x7fff001fee72 = t494;
    *(uint8_t*)0x7fff001fee71 = t495;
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
    *(uint8_t*)0x7fff001fee97 = t496;
    *(uint8_t*)0x7fff001fee96 = t497;
    *(uint8_t*)0x7fff001fee95 = t498;
    *(uint8_t*)0x7fff001fee94 = t499;
    *(uint8_t*)0x7fff001fee93 = t500;
    *(uint8_t*)0x7fff001fee92 = t501;
    *(uint8_t*)0x7fff001fee91 = t502;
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
    *(uint8_t*)0x7fff001feecf = t503;
    *(uint8_t*)0x7fff001feece = t504;
    *(uint8_t*)0x7fff001feecd = t505;
    *(uint8_t*)0x7fff001feecc = t506;
    *(uint8_t*)0x7fff001feecb = t507;
    *(uint8_t*)0x7fff001feeca = t508;
    *(uint8_t*)0x7fff001feec9 = t509;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t510;
    *(uint8_t*)0x7fff001fee26 = t511;
    *(uint8_t*)0x7fff001fee25 = t512;
    *(uint8_t*)0x7fff001fee24 = t513;
    *(uint8_t*)0x7fff001fee23 = t514;
    *(uint8_t*)0x7fff001fee22 = t515;
    *(uint8_t*)0x7fff001fee21 = t516;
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
    *(uint8_t*)0x7fff001fef2f = t517;
    *(uint8_t*)0x7fff001fef2e = t518;
    *(uint8_t*)0x7fff001fef2d = t519;
    *(uint8_t*)0x7fff001fef2c = t520;
    *(uint8_t*)0x7fff001fef2b = t521;
    *(uint8_t*)0x7fff001fef2a = t522;
    *(uint8_t*)0x7fff001fef29 = t523;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t524;
    *(uint8_t*)0x7fff001fef3e = t525;
    *(uint8_t*)0x7fff001fef3d = t526;
    *(uint8_t*)0x7fff001fef3c = t527;
    *(uint8_t*)0x7fff001fef3b = t528;
    *(uint8_t*)0x7fff001fef3a = t529;
    *(uint8_t*)0x7fff001fef39 = t530;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t531;
    *(uint8_t*)0x7fff001fef46 = t532;
    *(uint8_t*)0x7fff001fef45 = t533;
    *(uint8_t*)0x7fff001fef44 = t534;
    *(uint8_t*)0x7fff001fef43 = t535;
    *(uint8_t*)0x7fff001fef42 = t536;
    *(uint8_t*)0x7fff001fef41 = t537;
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
    *(uint8_t*)0x7fff001fef67 = t538;
    *(uint8_t*)0x7fff001fef66 = t539;
    *(uint8_t*)0x7fff001fef65 = t540;
    *(uint8_t*)0x7fff001fef64 = t541;
    *(uint8_t*)0x7fff001fef63 = t542;
    *(uint8_t*)0x7fff001fef62 = t543;
    *(uint8_t*)0x7fff001fef61 = t544;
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
    *(uint8_t*)0x7fff001fef97 = t545;
    *(uint8_t*)0x7fff001fef96 = t546;
    *(uint8_t*)0x7fff001fef95 = t547;
    *(uint8_t*)0x7fff001fef94 = t548;
    *(uint8_t*)0x7fff001fef93 = t549;
    *(uint8_t*)0x7fff001fef92 = t550;
    *(uint8_t*)0x7fff001fef91 = t551;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t552;
    *(uint8_t*)0x7fff001fef9e = t553;
    *(uint8_t*)0x7fff001fef9d = t554;
    *(uint8_t*)0x7fff001fef9c = t555;
    *(uint8_t*)0x7fff001fef9b = t556;
    *(uint8_t*)0x7fff001fef9a = t557;
    *(uint8_t*)0x7fff001fef99 = t558;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t559;
    *(uint8_t*)0x7fff001fefb6 = t560;
    *(uint8_t*)0x7fff001fefb5 = t561;
    *(uint8_t*)0x7fff001fefb4 = t562;
    *(uint8_t*)0x7fff001fefb3 = t563;
    *(uint8_t*)0x7fff001fefb2 = t564;
    *(uint8_t*)0x7fff001fefb1 = t565;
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

    // 0x14045684d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141982da0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141982db1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405be787: push rbp
    *(uint8_t*)0x7fff001fee37 = t538;
    *(uint8_t*)0x7fff001fee36 = t539;
    *(uint8_t*)0x7fff001fee35 = t540;
    *(uint8_t*)0x7fff001fee34 = t541;
    *(uint8_t*)0x7fff001fee33 = t542;
    *(uint8_t*)0x7fff001fee32 = t543;
    *(uint8_t*)0x7fff001fee31 = t544;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405be79a: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x1405be7bf: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4649a9be3452fd01;

    // 0x1405be7c6: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v2833;

    // 0x1405be7d9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4649a9be3452fd02;

    // 0x1405be7e0: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2863;

    // 0x1405be816: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v2876;

    // 0x1405be833: mov dword ptr [rbp - 0xf0], edx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1405be84c: mov dword ptr [rbp - 0xec], esi
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x1405be865: test r10b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405be86c: lea esi, [rdi + r13]
    *(bytes<0>*)<sym> = t566;

    // 0x1405be873: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1405be879: mov edi, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x1405be883: cmp bl, r8b
    *(bytes<0>*)<sym> = 0x6;

    // 0x1405be892: mov r9d, esi
    *(bytes<0>*)<sym> = t568;

    // 0x1405be8a5: mov r10d, r13d
    *(bytes<0>*)<sym> = t569;

    // 0x1405be8ba: test dl, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x1405be8c0: cmp r9b, 6
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405be8c9: cmp r10b, dil
    *(bytes<0>*)<sym> = 0x3;

    // 0x1405be8cf: test sil, sil
    *(bytes<0>*)<sym> = 0x5;

    // 0x1405be8dc: cmp dil, r9b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1405be8e5: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v3263;

    // 0x1405be8fd: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t524;
    *(uint8_t*)0x7fff001fecbe = t525;
    *(uint8_t*)0x7fff001fecbd = t526;
    *(uint8_t*)0x7fff001fecbc = t527;
    *(uint8_t*)0x7fff001fecbb = t528;
    *(uint8_t*)0x7fff001fecba = t529;
    *(uint8_t*)0x7fff001fecb9 = t530;
    *(uint64_t*)0x7fff001fecb8 = v3300;

    // 0x1405be909: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t570;
    *(uint8_t*)0x7fff001fed16 = t571;
    *(uint8_t*)0x7fff001fed15 = t572;
    *(uint8_t*)0x7fff001fed14 = t573;
    *(uint8_t*)0x7fff001fed13 = t574;
    *(uint8_t*)0x7fff001fed12 = t575;
    *(uint8_t*)0x7fff001fed11 = t576;
    *(uint64_t*)0x7fff001fed10 = v3318;

    // 0x1405be927: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t577;
    *(uint8_t*)0x7fff001fed36 = t578;
    *(uint8_t*)0x7fff001fed35 = t579;
    *(uint8_t*)0x7fff001fed34 = t580;
    *(uint8_t*)0x7fff001fed33 = t581;
    *(uint8_t*)0x7fff001fed32 = t582;
    *(uint8_t*)0x7fff001fed31 = t583;
    *(uint64_t*)0x7fff001fed30 = v3335;

    // 0x1405be933: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3348;

    // 0x1405be93c: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t584;
    *(uint8_t*)0x7fff001fecc6 = t585;
    *(uint8_t*)0x7fff001fecc5 = t586;
    *(uint8_t*)0x7fff001fecc4 = t587;
    *(uint8_t*)0x7fff001fecc3 = t588;
    *(uint8_t*)0x7fff001fecc2 = t589;
    *(uint8_t*)0x7fff001fecc1 = t590;
    *(uint64_t*)0x7fff001fecc0 = v3361;

    // 0x1405be94b: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t591;
    *(uint8_t*)0x7fff001fecce = t592;
    *(uint8_t*)0x7fff001feccd = t593;
    *(uint8_t*)0x7fff001feccc = t594;
    *(uint8_t*)0x7fff001feccb = t595;
    *(uint8_t*)0x7fff001fecca = t596;
    *(uint8_t*)0x7fff001fecc9 = t597;
    *(uint64_t*)0x7fff001fecc8 = v3374;

    // 0x1405be962: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t598;
    *(uint8_t*)0x7fff001fedc6 = t599;
    *(uint8_t*)0x7fff001fedc5 = t600;
    *(uint8_t*)0x7fff001fedc4 = t601;
    *(uint8_t*)0x7fff001fedc3 = t602;
    *(uint8_t*)0x7fff001fedc2 = t603;
    *(uint8_t*)0x7fff001fedc1 = t604;
    *(uint64_t*)0x7fff001fedc0 = v3389;

    // 0x1405be96e: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t605;
    *(uint8_t*)0x7fff001fed1e = t606;
    *(uint8_t*)0x7fff001fed1d = t607;
    *(uint8_t*)0x7fff001fed1c = t608;
    *(uint8_t*)0x7fff001fed1b = t609;
    *(uint8_t*)0x7fff001fed1a = t610;
    *(uint8_t*)0x7fff001fed19 = t611;
    *(uint64_t*)0x7fff001fed18 = v3402;

    // 0x1405be97d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t612;
    *(uint8_t*)0x7fff001fed5e = t613;
    *(uint8_t*)0x7fff001fed5d = t614;
    *(uint8_t*)0x7fff001fed5c = t615;
    *(uint8_t*)0x7fff001fed5b = t616;
    *(uint8_t*)0x7fff001fed5a = t617;
    *(uint8_t*)0x7fff001fed59 = t618;
    *(uint64_t*)0x7fff001fed58 = v3415;

    // 0x1405be98c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t619;
    *(uint8_t*)0x7fff001fee0e = t620;
    *(uint8_t*)0x7fff001fee0d = t621;
    *(uint8_t*)0x7fff001fee0c = t622;
    *(uint8_t*)0x7fff001fee0b = t623;
    *(uint8_t*)0x7fff001fee0a = t624;
    *(uint8_t*)0x7fff001fee09 = t625;
    *(uint64_t*)0x7fff001fee08 = v3428;

    // 0x1405be998: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t626;
    *(uint8_t*)0x7fff001fee26 = t627;
    *(uint8_t*)0x7fff001fee25 = t628;
    *(uint8_t*)0x7fff001fee24 = t629;
    *(uint8_t*)0x7fff001fee23 = t630;
    *(uint8_t*)0x7fff001fee22 = t631;
    *(uint8_t*)0x7fff001fee21 = t632;
    *(uint64_t*)0x7fff001fee20 = v3441;

    // 0x1405be9a4: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t633;
    *(uint8_t*)0x7fff001fedd6 = t634;
    *(uint8_t*)0x7fff001fedd5 = t635;
    *(uint8_t*)0x7fff001fedd4 = t636;
    *(uint8_t*)0x7fff001fedd3 = t637;
    *(uint8_t*)0x7fff001fedd2 = t638;
    *(uint8_t*)0x7fff001fedd1 = t639;
    *(uint64_t*)0x7fff001fedd0 = v3454;

    // 0x1405be9b0: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v3467;

    // 0x1405be9bf: mov qword ptr [rbp - 0x180], rdi
    *(uint64_t*)0x7fff001fecb0 = v3480;

    // 0x1405be9ce: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t640;
    *(uint8_t*)0x7fff001fed26 = t641;
    *(uint8_t*)0x7fff001fed25 = t642;
    *(uint8_t*)0x7fff001fed24 = t643;
    *(uint8_t*)0x7fff001fed23 = t644;
    *(uint8_t*)0x7fff001fed22 = t645;
    *(uint8_t*)0x7fff001fed21 = t646;
    *(uint64_t*)0x7fff001fed20 = v3493;

    // 0x1405be9ef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb52b9400adfcda87;

    // 0x1405be9f6: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3529;

    // 0x1405bea0a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb52b9400adfcda88;

    // 0x1405bea21: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v3387;

    // 0x1405bea3f: mov qword ptr [r8 + r15], rax
    *(uint8_t*)0x7fff001fecf7 = t612;
    *(uint8_t*)0x7fff001fecf6 = t613;
    *(uint8_t*)0x7fff001fecf5 = t614;
    *(uint8_t*)0x7fff001fecf4 = t615;
    *(uint8_t*)0x7fff001fecf3 = t616;
    *(uint8_t*)0x7fff001fecf2 = t617;
    *(uint8_t*)0x7fff001fecf1 = t618;
    *(uint64_t*)0x7fff001fecf0 = v3415;

    // 0x1405bea64: mov qword ptr [r8 + r15], rdx
    *(uint8_t*)0x7fff001fecf7 = t584;
    *(uint8_t*)0x7fff001fecf6 = t585;
    *(uint8_t*)0x7fff001fecf5 = t586;
    *(uint8_t*)0x7fff001fecf4 = t587;
    *(uint8_t*)0x7fff001fecf3 = t588;
    *(uint8_t*)0x7fff001fecf2 = t589;
    *(uint8_t*)0x7fff001fecf1 = t590;
    *(uint64_t*)0x7fff001fecf0 = v3361;

    // 0x1405bea89: mov qword ptr [r8 + r15], r10
    *(uint8_t*)0x7fff001fecf7 = t605;
    *(uint8_t*)0x7fff001fecf6 = t606;
    *(uint8_t*)0x7fff001fecf5 = t607;
    *(uint8_t*)0x7fff001fecf4 = t608;
    *(uint8_t*)0x7fff001fecf3 = t609;
    *(uint8_t*)0x7fff001fecf2 = t610;
    *(uint8_t*)0x7fff001fecf1 = t611;
    *(uint64_t*)0x7fff001fecf0 = v3402;

    // 0x1405beaae: mov qword ptr [r8 + r15], rsi
    *(uint64_t*)0x7fff001fecf0 = v3348;

    // 0x1405bead3: mov qword ptr [r8 + r15], rbx
    *(uint8_t*)0x7fff001fecf7 = t591;
    *(uint8_t*)0x7fff001fecf6 = t592;
    *(uint8_t*)0x7fff001fecf5 = t593;
    *(uint8_t*)0x7fff001fecf4 = t594;
    *(uint8_t*)0x7fff001fecf3 = t595;
    *(uint8_t*)0x7fff001fecf2 = t596;
    *(uint8_t*)0x7fff001fecf1 = t597;
    *(uint64_t*)0x7fff001fecf0 = v3374;

    // 0x1405beaf8: mov qword ptr [r8 + r15], r9
    *(uint8_t*)0x7fff001fecf7 = t633;
    *(uint8_t*)0x7fff001fecf6 = t634;
    *(uint8_t*)0x7fff001fecf5 = t635;
    *(uint8_t*)0x7fff001fecf4 = t636;
    *(uint8_t*)0x7fff001fecf3 = t637;
    *(uint8_t*)0x7fff001fecf2 = t638;
    *(uint8_t*)0x7fff001fecf1 = t639;
    *(uint64_t*)0x7fff001fecf0 = v3454;

    // 0x1405beb21: mov qword ptr [r8 + r15], rax
    *(uint8_t*)0x7fff001fecf7 = t647;
    *(uint8_t*)0x7fff001fecf6 = t648;
    *(uint8_t*)0x7fff001fecf5 = t649;
    *(uint8_t*)0x7fff001fecf4 = t650;
    *(uint8_t*)0x7fff001fecf3 = t651;
    *(uint8_t*)0x7fff001fecf2 = t652;
    *(uint8_t*)0x7fff001fecf1 = t653;
    *(uint64_t*)0x7fff001fecf0 = v3865;

    // 0x1405beb4a: mov qword ptr [rdi + r15], rax
    *(uint8_t*)0x7fff001fecf7 = t654;
    *(uint8_t*)0x7fff001fecf6 = t655;
    *(uint8_t*)0x7fff001fecf5 = t656;
    *(uint8_t*)0x7fff001fecf4 = t657;
    *(uint8_t*)0x7fff001fecf3 = t658;
    *(uint8_t*)0x7fff001fecf2 = t659;
    *(uint8_t*)0x7fff001fecf1 = t660;
    *(uint64_t*)0x7fff001fecf0 = v3909;

    // 0x1405beb91: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3991;

    // 0x1405bebb2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4029;

    // 0x1405bebd0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4059;

    // 0x1405bebeb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4089;

    // 0x1405bec25: mov edx, edi
    *(bytes<0>*)<sym> = t661;

    // 0x1405bec27: and edx, ebx
    *(bytes<0>*)<sym> = t662;

    // 0x1405bec29: shl edx, 3
    *(bytes<0>*)<sym> = t663;

    // 0x1405bec54: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t664;
    *(uint8_t*)0x7fff001fedce = t665;
    *(uint8_t*)0x7fff001fedcd = t666;
    *(uint8_t*)0x7fff001fedcc = t667;
    *(uint8_t*)0x7fff001fedcb = t668;
    *(uint8_t*)0x7fff001fedca = t669;
    *(uint8_t*)0x7fff001fedc9 = t670;
    *(uint64_t*)0x7fff001fedc8 = v4204;

    // 0x1405bec5f: and r9d, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x1405bec69: mov r10d, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x1405bec6c: and r10d, 7
    *(bytes<0>*)<sym> = t673;

    // 0x1405bec70: lea ebx, [r10 + r9*8]
    *(bytes<0>*)<sym> = t674;

    // 0x1405bec74: and r8d, 0x1fc00000
    *(bytes<0>*)<sym> = t675;

    // 0x1405bec7b: or r8d, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x1405bec98: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v4297;

    // 0x1405beca3: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v4312;

    // 0x1405becab: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4327;

    // 0x1405becaf: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v3559;

    // 0x1405beccd: cmp r11, rdx
    *(bytes<0>*)<sym> = t677;

    // 0x1405becd0: adc r8d, 0
    *(bytes<0>*)<sym> = t678;

    // 0x1405becd4: cmp rdi, r11
    *(bytes<0>*)<sym> = t679;

    // 0x1405becda: adc eax, esi
    *(bytes<0>*)<sym> = t680;

    // 0x1405becdc: cmp rdi, rcx
    *(bytes<0>*)<sym> = t681;

    // 0x1405becdf: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t682;
    *(uint8_t*)0x7fff001fedde = t683;
    *(uint8_t*)0x7fff001feddd = t684;
    *(uint8_t*)0x7fff001feddc = t685;
    *(uint8_t*)0x7fff001feddb = t686;
    *(uint8_t*)0x7fff001fedda = t687;
    *(uint8_t*)0x7fff001fedd9 = t688;
    *(uint64_t*)0x7fff001fedd8 = v4364;

    // 0x1405bece3: sbb eax, 0
    *(bytes<0>*)<sym> = t689;

    // 0x1405bece6: and r8d, esi
    *(bytes<0>*)<sym> = t690;

    // 0x1405bece9: sub eax, r8d
    *(bytes<0>*)<sym> = t691;

    // 0x1405becef: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t692;
    *(uint8_t*)0x7fff001fee16 = t693;
    *(uint8_t*)0x7fff001fee15 = t694;
    *(uint8_t*)0x7fff001fee14 = t695;
    *(uint8_t*)0x7fff001fee13 = t696;
    *(uint8_t*)0x7fff001fee12 = t697;
    *(uint8_t*)0x7fff001fee11 = t698;
    *(uint64_t*)0x7fff001fee10 = v4451;

    // 0x1405bed27: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t699;
    *(uint8_t*)0x7fff001fedc6 = t700;
    *(uint8_t*)0x7fff001fedc5 = t701;
    *(uint8_t*)0x7fff001fedc4 = t702;
    *(uint8_t*)0x7fff001fedc3 = t703;
    *(uint8_t*)0x7fff001fedc2 = t704;
    *(uint8_t*)0x7fff001fedc1 = t705;
    *(uint64_t*)0x7fff001fedc0 = v4517;

    // 0x1405bed3c: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xc95bd41030d682a;

    // 0x1405bed3f: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1405bed4a: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v4567;

    // 0x1405bed54: movups xmmword ptr [r10 + rbx], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x1405bedae: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v4714;

    // 0x1405bedec: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v4791;

    // 0x1405bee22: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v4854;

    // 0x1405bee4e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4912;

    // 0x1405bee64: mov qword ptr [rbp - 0xa8], r13
    *(uint64_t*)0x7fff001fed88 = v4946;

    // 0x1405bee6b: mov qword ptr [rbp - 0x160], r12
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x1405bee7c: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1405bee82: mov dword ptr [rbp - 0xb0], r12d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1405bee8e: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bee93: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1405beebe: and esi, eax
    *(bytes<0>*)<sym> = t706;

    // 0x1405beed6: mov ebx, edi
    *(bytes<0>*)<sym> = t707;

    // 0x1405beee8: shr eax, 0x15
    *(bytes<0>*)<sym> = t708;

    // 0x1405beef8: cmp qword ptr [rbp - 0x98], r12
    *(bytes<0>*)<sym> = v4791;

    // 0x1405bef19: cmp r8, r12
    *(bytes<0>*)<sym> = v4872;

    // 0x1405bef90: test r13d, 0x7ffffff
    *(bytes<0>*)<sym> = 0xc0000;

    // 0x1405befa9: cmp edi, esi
    *(bytes<0>*)<sym> = 0xfff40000;

    // 0x1405befc1: mov qword ptr [r10 + r12], rdi
    *(uint64_t*)0x7fff001fecf0 = v5479;

    // 0x1405befca: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405befd2: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bf002: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v5598;

    // 0x1405bf081: cmp r10, r9
    *(bytes<0>*)<sym> = t709;

    // 0x1405bf088: lea r9d, [r8 + r11]
    *(bytes<0>*)<sym> = t710;

    // 0x1405bf08c: lea ebx, [r9*2 + 0x1f91a86]
    *(bytes<0>*)<sym> = t711;

    // 0x1405bf094: and ebx, 0x139a428
    *(bytes<0>*)<sym> = t712;

    // 0x1405bf0a0: cmp rax, rdi
    *(bytes<0>*)<sym> = t713;

    // 0x1405bf0b2: mov qword ptr [r13 + r10], r12
    *(uint64_t*)0x7fff001fecf0 = v5784;

    // 0x1405bf0b7: or r9d, ebx
    *(bytes<0>*)<sym> = t714;

    // 0x1405bf0ba: cmp rdi, rdx
    *(bytes<0>*)<sym> = t715;

    // 0x1405bf0c5: mov qword ptr [rdi + r10], rdx
    *(uint8_t*)0x7fff001fecf7 = t716;
    *(uint8_t*)0x7fff001fecf6 = t717;
    *(uint8_t*)0x7fff001fecf5 = t718;
    *(uint8_t*)0x7fff001fecf4 = t719;
    *(uint8_t*)0x7fff001fecf3 = t720;
    *(uint8_t*)0x7fff001fecf2 = t721;
    *(uint8_t*)0x7fff001fecf1 = t722;
    *(uint64_t*)0x7fff001fecf0 = v5815;

    // 0x1405bf0c9: adc r8d, r11d
    *(bytes<0>*)<sym> = t723;

    // 0x1405bf0cc: sub r8d, r9d
    *(bytes<0>*)<sym> = t724;

    // 0x1405bf0d2: add r8d, 0x3995f57
    *(bytes<0>*)<sym> = t725;

    // 0x1405bf10f: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fecf0 = v5912;

    // 0x1405bf151: cmp rax, qword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t726;

    // 0x1405bf159: adc edi, 0
    *(bytes<0>*)<sym> = t727;

    // 0x1405bf1be: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6076;

    // 0x1405bf1cc: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v6136;

    // 0x1405bf1e3: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bf205: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xfffffff81cf24942;

    // 0x1405bf20e: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xffffffe008a08004;

    // 0x1405bf24e: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v6315;

    // 0x1405bf2ba: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v6448;

    // 0x1405bf2e3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6499;

    // 0x1405bf329: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6586;

    // 0x1405bf371: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x62451d7bffc80ebe;

    // 0x1405bf377: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6690;

    // 0x1405bf388: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6707;

    // 0x1405bf453: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6939;

    // 0x1405bf4a0: cmp r9, rcx
    *(bytes<0>*)<sym> = t728;

    // 0x1405bf4e9: movzx eax, bl
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x1405bf4ec: and r10d, eax
    *(bytes<0>*)<sym> = t731;

    // 0x1405bf4ef: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t732;
    *(uint8_t*)0x7fff001fee06 = t733;
    *(uint8_t*)0x7fff001fee05 = t734;
    *(uint8_t*)0x7fff001fee04 = t735;
    *(uint8_t*)0x7fff001fee03 = t736;
    *(uint8_t*)0x7fff001fee02 = t737;
    *(uint8_t*)0x7fff001fee01 = t738;
    *(uint64_t*)0x7fff001fee00 = v7138;

    // 0x1405bf571: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7301;

    // 0x1405bf589: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x69f5501232905fbf;

    // 0x1405bf5ce: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x11a7bde7ab64da13;

    // 0x1405bf618: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xad2507d6e6b854df;

    // 0x1405bf652: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v7544;

    // 0x1405bf667: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7580;

    // 0x1405bf688: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t739;
    *(uint8_t*)0x7fff001fedae = t740;
    *(uint8_t*)0x7fff001fedad = t741;
    *(uint8_t*)0x7fff001fedac = t742;
    *(uint8_t*)0x7fff001fedab = t743;
    *(uint8_t*)0x7fff001fedaa = t744;
    *(uint8_t*)0x7fff001feda9 = t745;
    *(uint64_t*)0x7fff001feda8 = v7630;

    // 0x1405bf710: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7786;

    // 0x1405bf718: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v7799;

    // 0x1405bf72c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x41864995eac7bcd3;

    // 0x1405bf772: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x826edf1e225e67ec;

    // 0x1405bf77b: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v7912;

    // 0x1405bf7c3: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x993f6ea7e7bb0894;

    // 0x1405bf7c9: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1405bf887: mov qword ptr [rbp - 0x158], r9
    *(uint64_t*)0x7fff001fecd8 = v8201;

    // 0x1405bf8db: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t746;
    *(uint8_t*)0x7fff001fee1e = t747;
    *(uint8_t*)0x7fff001fee1d = t748;
    *(uint8_t*)0x7fff001fee1c = t749;
    *(uint8_t*)0x7fff001fee1b = t750;
    *(uint8_t*)0x7fff001fee1a = t751;
    *(uint8_t*)0x7fff001fee19 = t752;
    *(uint64_t*)0x7fff001fee18 = v8304;

    // 0x1405bf964: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t753;
    *(uint8_t*)0x7fff001fed4e = t754;
    *(uint8_t*)0x7fff001fed4d = t755;
    *(uint8_t*)0x7fff001fed4c = t756;
    *(uint8_t*)0x7fff001fed4b = t757;
    *(uint8_t*)0x7fff001fed4a = t758;
    *(uint8_t*)0x7fff001fed49 = t759;
    *(uint64_t*)0x7fff001fed48 = v8475;

    // 0x1405bf9a4: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v8302;

    // 0x1405bfa29: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v8666;

    // 0x1405bfa85: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bfa91: cmp r15w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bfab0: mov qword ptr [r13 + r15], r10
    *(uint64_t*)0x7fff001fecf0 = v8803;

    // 0x1405bfac5: test r8w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bfad5: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405bfae4: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001fee47 = t760;
    *(uint8_t*)0x7fff001fee46 = t761;
    *(uint8_t*)0x7fff001fee45 = t762;
    *(uint8_t*)0x7fff001fee44 = t763;
    *(uint8_t*)0x7fff001fee43 = t764;
    *(uint8_t*)0x7fff001fee42 = t765;
    *(uint8_t*)0x7fff001fee41 = t766;
    *(uint64_t*)0x7fff001fee40 = v8890;

    // 0x1405bfae7: mov qword ptr [rsi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t767;
    *(uint8_t*)0x7fff001fee4e = t768;
    *(uint8_t*)0x7fff001fee4d = t769;
    *(uint8_t*)0x7fff001fee4c = t770;
    *(uint8_t*)0x7fff001fee4b = t771;
    *(uint8_t*)0x7fff001fee4a = t772;
    *(uint8_t*)0x7fff001fee49 = t773;
    *(uint64_t*)0x7fff001fee48 = v8405;

    // 0x1405bfaeb: mov qword ptr [rsi + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t774;
    *(uint8_t*)0x7fff001fee76 = t775;
    *(uint8_t*)0x7fff001fee75 = t776;
    *(uint8_t*)0x7fff001fee74 = t777;
    *(uint8_t*)0x7fff001fee73 = t778;
    *(uint8_t*)0x7fff001fee72 = t779;
    *(uint8_t*)0x7fff001fee71 = t780;
    *(uint64_t*)0x7fff001fee70 = v8521;

    // 0x1405bfaef: mov qword ptr [rsi + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t781;
    *(uint8_t*)0x7fff001fee96 = t782;
    *(uint8_t*)0x7fff001fee95 = t783;
    *(uint8_t*)0x7fff001fee94 = t784;
    *(uint8_t*)0x7fff001fee93 = t785;
    *(uint8_t*)0x7fff001fee92 = t786;
    *(uint8_t*)0x7fff001fee91 = t787;
    *(uint64_t*)0x7fff001fee90 = v8609;

    // 0x1405bfaf3: mov qword ptr [rsi + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t788;
    *(uint8_t*)0x7fff001feece = t789;
    *(uint8_t*)0x7fff001feecd = t790;
    *(uint8_t*)0x7fff001feecc = t791;
    *(uint8_t*)0x7fff001feecb = t792;
    *(uint8_t*)0x7fff001feeca = t793;
    *(uint8_t*)0x7fff001feec9 = t794;
    *(uint64_t*)0x7fff001feec8 = v8690;

    // 0x1405bfafe: mov qword ptr [rsi + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8734;

    // 0x1405bfb79: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t795;
    *(uint8_t*)0x7fff001fef36 = t796;
    *(uint8_t*)0x7fff001fef35 = t797;
    *(uint8_t*)0x7fff001fef34 = t798;
    *(uint8_t*)0x7fff001fef33 = t799;
    *(uint8_t*)0x7fff001fef32 = t800;
    *(uint8_t*)0x7fff001fef31 = t801;
    *(uint64_t*)0x7fff001fef30 = v9120;

    // 0x1405bfb9d: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t802;
    *(uint8_t*)0x7fff001fef3e = t803;
    *(uint8_t*)0x7fff001fef3d = t804;
    *(uint8_t*)0x7fff001fef3c = t805;
    *(uint8_t*)0x7fff001fef3b = t806;
    *(uint8_t*)0x7fff001fef3a = t807;
    *(uint8_t*)0x7fff001fef39 = t808;
    *(uint64_t*)0x7fff001fef38 = v9155;

    // 0x1405bfc6d: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t809;
    *(uint8_t*)0x7fff001fef46 = t810;
    *(uint8_t*)0x7fff001fef45 = t811;
    *(uint8_t*)0x7fff001fef44 = t812;
    *(uint8_t*)0x7fff001fef43 = t813;
    *(uint8_t*)0x7fff001fef42 = t814;
    *(uint8_t*)0x7fff001fef41 = t815;
    *(uint64_t*)0x7fff001fef40 = v9190;

    // 0x1405bfc94: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9408;

    // 0x1405bfc9c: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v9421;

    // 0x1405bfd0c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t816;
    *(uint8_t*)0x7fff001fefb6 = t817;
    *(uint8_t*)0x7fff001fefb5 = t818;
    *(uint8_t*)0x7fff001fefb4 = t819;
    *(uint8_t*)0x7fff001fefb3 = t820;
    *(uint8_t*)0x7fff001fefb2 = t821;
    *(uint8_t*)0x7fff001fefb1 = t822;
    *(uint64_t*)0x7fff001fefb0 = v9558;

    // 0x1405bfdad: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfc;
    *(uint8_t*)0x7fff001fefde = 0x96;
    *(uint8_t*)0x7fff001fefdd = 0x46;
    *(uint8_t*)0x7fff001fefdc = 0x6f;
    *(uint8_t*)0x7fff001fefdb = 0x8b;
    *(uint8_t*)0x7fff001fefda = 0x7b;
    *(uint8_t*)0x7fff001fefd9 = 0xd9;
    *(uint64_t*)0x7fff001fefd8 = v9731;

    // 0x1405bfdc2: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0x11;
    *(uint8_t*)0x7fff001fefe5 = 0xbe;
    *(uint8_t*)0x7fff001fefe4 = 0x8a;
    *(uint8_t*)0x7fff001fefe3 = 0x31;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0x12;
    *(uint64_t*)0x7fff001fefe0 = v9752;

    // 0x142922227: push rbp
    *(uint8_t*)0x7fff001fee37 = t823;
    *(uint8_t*)0x7fff001fee36 = t824;
    *(uint8_t*)0x7fff001fee35 = t825;
    *(uint8_t*)0x7fff001fee34 = t826;
    *(uint8_t*)0x7fff001fee33 = t827;
    *(uint8_t*)0x7fff001fee32 = t828;
    *(uint8_t*)0x7fff001fee31 = t829;
    *(uint64_t*)0x7fff001fee30 = v9989;

    // 0x142922236: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t830;
    *(uint8_t*)0x7fff001fecbe = t831;
    *(uint8_t*)0x7fff001fecbd = t832;
    *(uint8_t*)0x7fff001fecbc = t833;
    *(uint8_t*)0x7fff001fecbb = t834;
    *(uint8_t*)0x7fff001fecba = t835;
    *(uint8_t*)0x7fff001fecb9 = t836;
    *(uint64_t*)0x7fff001fecb8 = v10016;

    // 0x142922242: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t837;
    *(uint8_t*)0x7fff001fed66 = t838;
    *(uint8_t*)0x7fff001fed65 = t839;
    *(uint8_t*)0x7fff001fed64 = t840;
    *(uint8_t*)0x7fff001fed63 = t841;
    *(uint8_t*)0x7fff001fed62 = t842;
    *(uint8_t*)0x7fff001fed61 = t843;
    *(uint64_t*)0x7fff001fed60 = v10029;

    // 0x14292224e: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t844;
    *(uint8_t*)0x7fff001fed06 = t845;
    *(uint8_t*)0x7fff001fed05 = t846;
    *(uint8_t*)0x7fff001fed04 = t847;
    *(uint8_t*)0x7fff001fed03 = t848;
    *(uint8_t*)0x7fff001fed02 = t849;
    *(uint8_t*)0x7fff001fed01 = t850;
    *(uint64_t*)0x7fff001fed00 = v10042;

    // 0x14292225a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t851;
    *(uint8_t*)0x7fff001fed9e = t852;
    *(uint8_t*)0x7fff001fed9d = t853;
    *(uint8_t*)0x7fff001fed9c = t854;
    *(uint8_t*)0x7fff001fed9b = t855;
    *(uint8_t*)0x7fff001fed9a = t856;
    *(uint8_t*)0x7fff001fed99 = t857;
    *(uint64_t*)0x7fff001fed98 = v10055;

    // 0x142922269: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t858;
    *(uint8_t*)0x7fff001fed96 = t859;
    *(uint8_t*)0x7fff001fed95 = t860;
    *(uint8_t*)0x7fff001fed94 = t861;
    *(uint8_t*)0x7fff001fed93 = t862;
    *(uint8_t*)0x7fff001fed92 = t863;
    *(uint8_t*)0x7fff001fed91 = t864;
    *(uint64_t*)0x7fff001fed90 = v10068;

    // 0x14292228c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x31af892e69c1d98f;

    // 0x142922292: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10102;

    // 0x1429222a5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x31af892e69c1d990;

    // 0x1429222ae: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10132;

    // 0x1429222c9: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v10081;

    // 0x1429222fc: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v10205;

    // 0x14292230b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t865;
    *(uint8_t*)0x7fff001fed7e = t866;
    *(uint8_t*)0x7fff001fed7d = t867;
    *(uint8_t*)0x7fff001fed7c = t868;
    *(uint8_t*)0x7fff001fed7b = t869;
    *(uint8_t*)0x7fff001fed7a = t870;
    *(uint8_t*)0x7fff001fed79 = t871;
    *(uint64_t*)0x7fff001fed78 = v10218;

    // 0x14292231a: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t872;
    *(uint8_t*)0x7fff001fecfe = t873;
    *(uint8_t*)0x7fff001fecfd = t874;
    *(uint8_t*)0x7fff001fecfc = t875;
    *(uint8_t*)0x7fff001fecfb = t876;
    *(uint8_t*)0x7fff001fecfa = t877;
    *(uint8_t*)0x7fff001fecf9 = t878;
    *(uint64_t*)0x7fff001fecf8 = v10231;

    // 0x142922329: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t879;
    *(uint8_t*)0x7fff001febee = t880;
    *(uint8_t*)0x7fff001febed = t881;
    *(uint8_t*)0x7fff001febec = t882;
    *(uint8_t*)0x7fff001febeb = t883;
    *(uint8_t*)0x7fff001febea = t884;
    *(uint8_t*)0x7fff001febe9 = t885;
    *(uint64_t*)0x7fff001febe8 = v10244;

    // 0x142922338: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t886;
    *(uint8_t*)0x7fff001fecd6 = t887;
    *(uint8_t*)0x7fff001fecd5 = t888;
    *(uint8_t*)0x7fff001fecd4 = t889;
    *(uint8_t*)0x7fff001fecd3 = t890;
    *(uint8_t*)0x7fff001fecd2 = t891;
    *(uint8_t*)0x7fff001fecd1 = t892;
    *(uint64_t*)0x7fff001fecd0 = v10257;

    // 0x142922347: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t893;
    *(uint8_t*)0x7fff001fee06 = t894;
    *(uint8_t*)0x7fff001fee05 = t895;
    *(uint8_t*)0x7fff001fee04 = t896;
    *(uint8_t*)0x7fff001fee03 = t897;
    *(uint8_t*)0x7fff001fee02 = t898;
    *(uint8_t*)0x7fff001fee01 = t899;
    *(uint64_t*)0x7fff001fee00 = v10270;

    // 0x142922353: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10283;

    // 0x142922362: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10296;

    // 0x142922371: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t900;
    *(uint8_t*)0x7fff001febd6 = t901;
    *(uint8_t*)0x7fff001febd5 = t902;
    *(uint8_t*)0x7fff001febd4 = t903;
    *(uint8_t*)0x7fff001febd3 = t904;
    *(uint8_t*)0x7fff001febd2 = t905;
    *(uint8_t*)0x7fff001febd1 = t906;
    *(uint64_t*)0x7fff001febd0 = v10309;

    // 0x14292238d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10326;

    // 0x14292239b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x62024b3149cb73a7;

    // 0x1429223ae: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x62024b3149cb73a8;

    // 0x1429223b4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10083;

    // 0x1429223bb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v10390;

    // 0x1429223c5: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v10405;

    // 0x1429223e6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10444;

    // 0x142922404: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10482;

    // 0x142922411: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v10503;

    // 0x142922421: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10522;

    // 0x142922450: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10594;

    // 0x142922462: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922470: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922483: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10693;

    // 0x1429224aa: mov qword ptr [rbp - 0x240], r12
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x7f;
    *(uint8_t*)0x7fff001febf4 = 0xff;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x1f;
    *(uint8_t*)0x7fff001febf1 = 0xee;
    *(uint64_t*)0x7fff001febf0 = v8966;

    // 0x1429224bb: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10783;

    // 0x1429224da: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429224e7: mov dword ptr [rbp - 0xe8], edx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1429224ed: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922548: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v11020;

    // 0x142922559: mov dword ptr [rbp - 0xd8], ebx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x14292255f: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922565: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922573: mov dword ptr [rbp - 0xc8], eax
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1429225c8: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429225d4: mov dword ptr [rbp - 0xa8], ebx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1429225da: cmp bl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429225e2: mov dword ptr [rbp - 0x13c], eax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x14292262f: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11409;

    // 0x142922636: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292263d: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14292264a: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v11467;

    // 0x142922695: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11571;

    // 0x14292269c: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429226a0: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429226ab: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v11629;

    // 0x142922715: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922720: mov qword ptr [rbp - 0x1e0], rbx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v11802;

    // 0x142922727: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292272f: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v11836;

    // 0x14292278e: mov qword ptr [rbp - 0x238], rbx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v11967;

    // 0x142922795: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292279a: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429227a5: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v12025;

    // 0x142922824: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v12167;

    // 0x142922835: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922869: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292286d: cmp r10b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14292289d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12379;

    // 0x1429228b1: mov dword ptr [rbp - 0x150], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1429228b7: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429228bb: cmp r11b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429228cf: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x14292290a: mov dword ptr [rbp - 0x144], ebx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x142922910: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922915: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922929: mov dword ptr [rbp - 0x140], eax
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x142922963: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14292296f: mov dword ptr [rbp - 0x154], edx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x142922975: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922987: mov dword ptr [rbp - 0x14c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x1429229c7: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v12885;

    // 0x1429229ce: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429229d8: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x1429229ef: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v12954;

    // 0x142922a2f: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922a3b: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v13087;

    // 0x142922a42: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922a59: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v13130;

    // 0x142922a9c: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922aaf: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v13262;

    // 0x142922ab6: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922acc: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13305;

    // 0x142922b11: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x142922b22: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v13435;

    // 0x142922b29: cmp dil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922b3f: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v13478;

    // 0x142922bba: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922bc3: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13635;

    // 0x142922bd4: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v12118;

    // 0x142922c0e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922c43: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v13616;

    // 0x142922c56: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922c5e: mov dword ptr [rbp - 0x158], edx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x142922c9f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922ca8: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x142922ce6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142922cec: mov dword ptr [rbp - 0x118], edx
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x1;

    // 0x142922cfb: mov dword ptr [rbp - 0x128], eax
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x1;

    // 0x142922d10: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v14039;

    // 0x142922daf: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = 0xc6;
    *(uint8_t*)0x7fff001fec2e = 0xa2;
    *(uint8_t*)0x7fff001fec2d = 0xbd;
    *(uint8_t*)0x7fff001fec2c = 0x8e;
    *(uint8_t*)0x7fff001fec2b = 0x59;
    *(uint8_t*)0x7fff001fec2a = 0x5a;
    *(uint8_t*)0x7fff001fec29 = 0x9d;
    *(uint64_t*)0x7fff001fec28 = v14219;

    // 0x142922dd3: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x2b;
    *(uint8_t*)0x7fff001fec36 = 0xab;
    *(uint8_t*)0x7fff001fec35 = 0x38;
    *(uint8_t*)0x7fff001fec34 = 0x9b;
    *(uint8_t*)0x7fff001fec33 = 0x26;
    *(uint8_t*)0x7fff001fec32 = 0x2c;
    *(uint8_t*)0x7fff001fec31 = 0xdf;
    *(uint64_t*)0x7fff001fec30 = v14257;

    // 0x142922ead: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x8d;
    *(uint8_t*)0x7fff001fed26 = 0x22;
    *(uint8_t*)0x7fff001fed25 = 0xdf;
    *(uint8_t*)0x7fff001fed24 = 0x67;
    *(uint8_t*)0x7fff001fed23 = 0xac;
    *(uint8_t*)0x7fff001fed22 = 0xc7;
    *(uint8_t*)0x7fff001fed21 = 0x45;
    *(uint64_t*)0x7fff001fed20 = v14512;

    // 0x142922ec6: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v14547;

    // 0x142922f0d: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v14627;

    // 0x142922f21: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v14649;

    // 0x142922fbc: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t907;
    *(uint8_t*)0x7fff001fec7e = t908;
    *(uint8_t*)0x7fff001fec7d = t909;
    *(uint8_t*)0x7fff001fec7c = t910;
    *(uint8_t*)0x7fff001fec7b = t911;
    *(uint8_t*)0x7fff001fec7a = t912;
    *(uint8_t*)0x7fff001fec79 = t913;
    *(uint64_t*)0x7fff001fec78 = v14822;

    // 0x142922fda: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t914;
    *(uint8_t*)0x7fff001fedb6 = t915;
    *(uint8_t*)0x7fff001fedb5 = t916;
    *(uint8_t*)0x7fff001fedb4 = t917;
    *(uint8_t*)0x7fff001fedb3 = t918;
    *(uint8_t*)0x7fff001fedb2 = t919;
    *(uint8_t*)0x7fff001fedb1 = t920;
    *(uint64_t*)0x7fff001fedb0 = v14862;

    // 0x14292302c: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = t921;
    *(uint8_t*)0x7fff001fec86 = t922;
    *(uint8_t*)0x7fff001fec85 = t923;
    *(uint8_t*)0x7fff001fec84 = t924;
    *(uint8_t*)0x7fff001fec83 = t925;
    *(uint8_t*)0x7fff001fec82 = t926;
    *(uint8_t*)0x7fff001fec81 = t927;
    *(uint64_t*)0x7fff001fec80 = v14969;

    // 0x14292305e: and r8d, esi
    *(bytes<0>*)<sym> = t928;

    // 0x142923061: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t929;
    *(uint8_t*)0x7fff001fedce = t930;
    *(uint8_t*)0x7fff001fedcd = t931;
    *(uint8_t*)0x7fff001fedcc = t932;
    *(uint8_t*)0x7fff001fedcb = t933;
    *(uint8_t*)0x7fff001fedca = t934;
    *(uint8_t*)0x7fff001fedc9 = t935;
    *(uint64_t*)0x7fff001fedc8 = v15032;

    // 0x1429230f5: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t936;
    *(uint8_t*)0x7fff001fec96 = t937;
    *(uint8_t*)0x7fff001fec95 = t938;
    *(uint8_t*)0x7fff001fec94 = t939;
    *(uint8_t*)0x7fff001fec93 = t940;
    *(uint8_t*)0x7fff001fec92 = t941;
    *(uint8_t*)0x7fff001fec91 = t942;
    *(uint64_t*)0x7fff001fec90 = v15211;

    // 0x142923138: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t943;
    *(uint8_t*)0x7fff001fec8e = t944;
    *(uint8_t*)0x7fff001fec8d = t945;
    *(uint8_t*)0x7fff001fec8c = t946;
    *(uint8_t*)0x7fff001fec8b = t947;
    *(uint8_t*)0x7fff001fec8a = t948;
    *(uint8_t*)0x7fff001fec89 = t949;
    *(uint64_t*)0x7fff001fec88 = v15291;

    // 0x142923158: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15330;

    // 0x1429231ab: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t950;
    *(uint8_t*)0x7fff001fec9e = t951;
    *(uint8_t*)0x7fff001fec9d = t952;
    *(uint8_t*)0x7fff001fec9c = t953;
    *(uint8_t*)0x7fff001fec9b = t954;
    *(uint8_t*)0x7fff001fec9a = t955;
    *(uint8_t*)0x7fff001fec99 = t956;
    *(uint64_t*)0x7fff001fec98 = v15427;

    // 0x1429231bb: movzx ecx, bl
    *(bytes<0>*)<sym> = t957;
    *(bytes<0>*)<sym> = t958;

    // 0x1429231be: and esi, ecx
    *(bytes<0>*)<sym> = t959;

    // 0x1429231c3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t960;
    *(uint8_t*)0x7fff001fedde = t961;
    *(uint8_t*)0x7fff001feddd = t962;
    *(uint8_t*)0x7fff001feddc = t963;
    *(uint8_t*)0x7fff001feddb = t964;
    *(uint8_t*)0x7fff001fedda = t965;
    *(uint8_t*)0x7fff001fedd9 = t966;
    *(uint64_t*)0x7fff001fedd8 = v15454;

    // 0x1429231f3: mov qword ptr [rbp - 0x228], rdi
    *(uint8_t*)0x7fff001fec0f = t967;
    *(uint8_t*)0x7fff001fec0e = t968;
    *(uint8_t*)0x7fff001fec0d = t969;
    *(uint8_t*)0x7fff001fec0c = t970;
    *(uint8_t*)0x7fff001fec0b = t971;
    *(uint8_t*)0x7fff001fec0a = t972;
    *(uint8_t*)0x7fff001fec09 = t973;
    *(uint64_t*)0x7fff001fec08 = v15523;

    // 0x14292323f: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t974;
    *(uint8_t*)0x7fff001fee1e = t975;
    *(uint8_t*)0x7fff001fee1d = t976;
    *(uint8_t*)0x7fff001fee1c = t977;
    *(uint8_t*)0x7fff001fee1b = t978;
    *(uint8_t*)0x7fff001fee1a = t979;
    *(uint8_t*)0x7fff001fee19 = t980;
    *(uint64_t*)0x7fff001fee18 = v15621;

    // 0x142923293: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15725;

    // 0x1429232ab: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x36;
    *(uint8_t*)0x7fff001feca6 = 0x77;
    *(uint8_t*)0x7fff001feca5 = 0x15;
    *(uint8_t*)0x7fff001feca4 = 0xb4;
    *(uint8_t*)0x7fff001feca3 = 0xd4;
    *(uint8_t*)0x7fff001feca2 = 0x4a;
    *(uint8_t*)0x7fff001feca1 = 0xed;
    *(uint64_t*)0x7fff001feca0 = v15751;

    // 0x1429232b5: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1429232f4: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x7e;
    *(uint8_t*)0x7fff001fecae = 0x19;
    *(uint8_t*)0x7fff001fecad = 0xb1;
    *(uint8_t*)0x7fff001fecac = 0x9a;
    *(uint8_t*)0x7fff001fecab = 0x92;
    *(uint8_t*)0x7fff001fecaa = 0x90;
    *(uint8_t*)0x7fff001feca9 = 0x64;
    *(uint64_t*)0x7fff001feca8 = v15835;

    // 0x1429232ff: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142923341: cmp r9, rax
    *(bytes<0>*)<sym> = 0x40af544540444c14;

    // 0x142923347: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v15941;

    // 0x14292334e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142923384: add ecx, eax
    *(bytes<0>*)<sym> = t981;

    // 0x1429233a6: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429233ae: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14163;

    // 0x1429233bc: cmp rax, rsi
    *(bytes<0>*)<sym> = t982;

    // 0x1429233c3: adc ecx, r9d
    *(bytes<0>*)<sym> = t983;

    // 0x1429233e0: dec ecx
    *(bytes<0>*)<sym> = t984;

    // 0x1429233e2: shr ecx, 0x17
    *(bytes<0>*)<sym> = t985;

    // 0x1429233e5: and ecx, 1
    *(bytes<0>*)<sym> = t986;

    // 0x1429233f9: xor r15d, r14d
    *(bytes<0>*)<sym> = t987;

    // 0x14292356e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xd1;
    *(uint8_t*)0x7fff001fed56 = 0xb0;
    *(uint8_t*)0x7fff001fed55 = 0x28;
    *(uint8_t*)0x7fff001fed54 = 0xf1;
    *(uint8_t*)0x7fff001fed53 = 0x45;
    *(uint8_t*)0x7fff001fed52 = 0xb4;
    *(uint8_t*)0x7fff001fed51 = 0x4b;
    *(uint64_t*)0x7fff001fed50 = v16633;

    // 0x142923578: movzx eax, r14b
    *(bytes<0>*)<sym> = t988;
    *(bytes<0>*)<sym> = t989;

    // 0x14292357c: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001fee1b = t990;
    *(uint8_t*)0x7fff001fee1a = t991;
    *(uint8_t*)0x7fff001fee19 = t992;
    *(uint32_t*)0x7fff001fee18 = v16660;

    // 0x142923583: and ecx, eax
    *(bytes<0>*)<sym> = t993;

    // 0x142923599: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t994;
    *(uint8_t*)0x7fff001fedee = t995;
    *(uint8_t*)0x7fff001feded = t996;
    *(uint8_t*)0x7fff001fedec = t997;
    *(uint8_t*)0x7fff001fedeb = t998;
    *(uint8_t*)0x7fff001fedea = t999;
    *(uint8_t*)0x7fff001fede9 = t1000;
    *(uint64_t*)0x7fff001fede8 = v16673;

    // 0x1429235d9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t1001;
    *(uint8_t*)0x7fff001fee0e = t1002;
    *(uint8_t*)0x7fff001fee0d = t1003;
    *(uint8_t*)0x7fff001fee0c = t1004;
    *(uint8_t*)0x7fff001fee0b = t1005;
    *(uint8_t*)0x7fff001fee0a = t1006;
    *(uint8_t*)0x7fff001fee09 = t1007;
    *(uint64_t*)0x7fff001fee08 = v16774;

    // 0x142923674: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16763;

    // 0x14292369f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1008;
    *(uint8_t*)0x7fff001feda6 = t1009;
    *(uint8_t*)0x7fff001feda5 = t1010;
    *(uint8_t*)0x7fff001feda4 = t1011;
    *(uint8_t*)0x7fff001feda3 = t1012;
    *(uint8_t*)0x7fff001feda2 = t1013;
    *(uint8_t*)0x7fff001feda1 = t1014;
    *(uint64_t*)0x7fff001feda0 = v17012;

    // 0x1429236d8: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t1015;
    *(uint8_t*)0x7fff001fed66 = t1016;
    *(uint8_t*)0x7fff001fed65 = t1017;
    *(uint8_t*)0x7fff001fed64 = t1018;
    *(uint8_t*)0x7fff001fed63 = t933;
    *(uint8_t*)0x7fff001fed62 = t934;
    *(uint8_t*)0x7fff001fed61 = t935;
    *(uint64_t*)0x7fff001fed60 = v17061;

    // 0x142923728: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v17151;

    // 0x142923742: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t1019;
    *(uint8_t*)0x7fff001fed86 = t1020;
    *(uint8_t*)0x7fff001fed85 = t1021;
    *(uint8_t*)0x7fff001fed84 = t1022;
    *(uint8_t*)0x7fff001fed83 = t1023;
    *(uint8_t*)0x7fff001fed82 = t1024;
    *(uint8_t*)0x7fff001fed81 = t1025;
    *(uint64_t*)0x7fff001fed80 = v17190;

    // 0x142923756: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t1026;
    *(uint8_t*)0x7fff001fed06 = t1027;
    *(uint8_t*)0x7fff001fed05 = t1028;
    *(uint8_t*)0x7fff001fed04 = t1029;
    *(uint8_t*)0x7fff001fed03 = t1030;
    *(uint8_t*)0x7fff001fed02 = t1031;
    *(uint8_t*)0x7fff001fed01 = t1032;
    *(uint64_t*)0x7fff001fed00 = v17232;

    // 0x142923789: movzx esi, bl
    *(bytes<0>*)<sym> = t1033;
    *(bytes<0>*)<sym> = t1034;

    // 0x14292378f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t1035;
    *(uint8_t*)0x7fff001fee06 = t1036;
    *(uint8_t*)0x7fff001fee05 = t1037;
    *(uint8_t*)0x7fff001fee04 = t1038;
    *(uint8_t*)0x7fff001fee03 = t1039;
    *(uint8_t*)0x7fff001fee02 = t1040;
    *(uint8_t*)0x7fff001fee01 = t1041;
    *(uint64_t*)0x7fff001fee00 = v17307;

    // 0x1429237b6: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t1042;
    *(uint8_t*)0x7fff001fed9e = t1043;
    *(uint8_t*)0x7fff001fed9d = t1044;
    *(uint8_t*)0x7fff001fed9c = t1045;
    *(uint8_t*)0x7fff001fed9b = t1046;
    *(uint8_t*)0x7fff001fed9a = t1047;
    *(uint8_t*)0x7fff001fed99 = t1048;
    *(uint64_t*)0x7fff001fed98 = v17341;

    // 0x1429237dc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0xfc;
    *(uint8_t*)0x7fff001fedf6 = 0x96;
    *(uint8_t*)0x7fff001fedf5 = 0x46;
    *(uint8_t*)0x7fff001fedf4 = 0x6f;
    *(uint8_t*)0x7fff001fedf3 = 0x8b;
    *(uint8_t*)0x7fff001fedf2 = 0x7b;
    *(uint8_t*)0x7fff001fedf1 = 0xd9;
    *(uint64_t*)0x7fff001fedf0 = v17377;

    // 0x1429237fa: movzx esi, sil
    *(bytes<0>*)<sym> = t1049;
    *(bytes<0>*)<sym> = t1050;

    // 0x142923808: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t1051;
    *(uint8_t*)0x7fff001fede6 = t1052;
    *(uint8_t*)0x7fff001fede5 = t1053;
    *(uint8_t*)0x7fff001fede4 = t1054;
    *(uint8_t*)0x7fff001fede3 = t1055;
    *(uint8_t*)0x7fff001fede2 = t1056;
    *(uint8_t*)0x7fff001fede1 = t1057;
    *(uint64_t*)0x7fff001fede0 = v17444;

    // 0x14292387b: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x5c;
    *(uint8_t*)0x7fff001fed96 = 0xc6;
    *(uint8_t*)0x7fff001fed95 = 0x28;
    *(uint8_t*)0x7fff001fed94 = 0xd3;
    *(uint8_t*)0x7fff001fed93 = 0xa1;
    *(uint8_t*)0x7fff001fed92 = 0x5f;
    *(uint8_t*)0x7fff001fed91 = 0xa9;
    *(uint64_t*)0x7fff001fed90 = v17576;

    // 0x1429238bd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1058;
    *(uint8_t*)0x7fff001fedb6 = t1059;
    *(uint8_t*)0x7fff001fedb5 = t1060;
    *(uint8_t*)0x7fff001fedb4 = t1061;
    *(uint8_t*)0x7fff001fedb3 = t1062;
    *(uint8_t*)0x7fff001fedb2 = t1063;
    *(uint8_t*)0x7fff001fedb1 = t1064;
    *(uint64_t*)0x7fff001fedb0 = v17650;

    // 0x142923ab5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18229;

    // 0x142923bc0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v18543;

    // 0x142923ccf: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18857;

    // 0x142923dde: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v19166;

    // 0x142923ee7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19485;

    // 0x142923feb: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19791;

    // 0x1429241fb: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x142924305: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x1;

    // 0x14292440d: mov dword ptr [rbp - 0x108], r11d
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x1;

    // 0x14292451b: mov dword ptr [rbp - 0x100], r12d
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x142924877: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001febb7 = 0x2b;
    *(uint8_t*)0x7fff001febb6 = 0xab;
    *(uint8_t*)0x7fff001febb5 = 0x38;
    *(uint8_t*)0x7fff001febb4 = 0x9b;
    *(uint8_t*)0x7fff001febb3 = 0x26;
    *(uint8_t*)0x7fff001febb2 = 0x2c;
    *(uint8_t*)0x7fff001febb1 = 0xdf;
    *(uint64_t*)0x7fff001febb0 = v22354;

    // 0x14292494c: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t1065;
    *(uint8_t*)0x7fff001fee46 = t1066;
    *(uint8_t*)0x7fff001fee45 = t1067;
    *(uint8_t*)0x7fff001fee44 = t1068;
    *(uint8_t*)0x7fff001fee43 = t1069;
    *(uint8_t*)0x7fff001fee42 = t1070;
    *(uint8_t*)0x7fff001fee41 = t1071;
    *(uint64_t*)0x7fff001fee40 = v22609;

    // 0x142924957: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t1072;
    *(uint8_t*)0x7fff001fee4e = t1073;
    *(uint8_t*)0x7fff001fee4d = t1074;
    *(uint8_t*)0x7fff001fee4c = t1075;
    *(uint8_t*)0x7fff001fee4b = t1076;
    *(uint8_t*)0x7fff001fee4a = t1077;
    *(uint8_t*)0x7fff001fee49 = t1078;
    *(uint64_t*)0x7fff001fee48 = v22622;

    // 0x142924962: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t1079;
    *(uint8_t*)0x7fff001fee76 = t1080;
    *(uint8_t*)0x7fff001fee75 = t1081;
    *(uint8_t*)0x7fff001fee74 = t1082;
    *(uint8_t*)0x7fff001fee73 = t1083;
    *(uint8_t*)0x7fff001fee72 = t1084;
    *(uint8_t*)0x7fff001fee71 = t1085;
    *(uint64_t*)0x7fff001fee70 = v22635;

    // 0x14292496d: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t1086;
    *(uint8_t*)0x7fff001fee96 = t1087;
    *(uint8_t*)0x7fff001fee95 = t1088;
    *(uint8_t*)0x7fff001fee94 = t1089;
    *(uint8_t*)0x7fff001fee93 = t1090;
    *(uint8_t*)0x7fff001fee92 = t1091;
    *(uint8_t*)0x7fff001fee91 = t1092;
    *(uint64_t*)0x7fff001fee90 = v22648;

    // 0x142924975: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t1093;
    *(uint8_t*)0x7fff001feece = t1094;
    *(uint8_t*)0x7fff001feecd = t1095;
    *(uint8_t*)0x7fff001feecc = t1096;
    *(uint8_t*)0x7fff001feecb = t1097;
    *(uint8_t*)0x7fff001feeca = t1098;
    *(uint8_t*)0x7fff001feec9 = t1099;
    *(uint64_t*)0x7fff001feec8 = v22661;

    // 0x142924a1a: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1100;
    *(uint8_t*)0x7fff001fef36 = t1101;
    *(uint8_t*)0x7fff001fef35 = t1102;
    *(uint8_t*)0x7fff001fef34 = t1103;
    *(uint8_t*)0x7fff001fef33 = t1104;
    *(uint8_t*)0x7fff001fef32 = t1105;
    *(uint8_t*)0x7fff001fef31 = t1106;
    *(uint64_t*)0x7fff001fef30 = v22840;

    // 0x142924a69: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t1107;
    *(uint8_t*)0x7fff001fef3e = t1108;
    *(uint8_t*)0x7fff001fef3d = t1109;
    *(uint8_t*)0x7fff001fef3c = t1110;
    *(uint8_t*)0x7fff001fef3b = t1111;
    *(uint8_t*)0x7fff001fef3a = t1112;
    *(uint8_t*)0x7fff001fef39 = t1113;
    *(uint64_t*)0x7fff001fef38 = v22899;
```
