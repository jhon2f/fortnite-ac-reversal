# Devirtualized pseudocode — chain bdll_1803b188c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b188c` |
| seed | `0xce3059fb37328bd` |
| insns_emulated | `3645` |
| expected_insns | `1201` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd512` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1156 |
| raw mem_writes | 6117 |
| stmts after lifting | 2693 |
| constant-only writes before fold | 1457 |
| constant-only writes after fold  | 1457 |
| byte-stores coalesced | 231 |
| stmts killed by DCE | 773 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd514
```

## CSE common sub-expressions

```
    t1 = (v3679 - v3458)
    t2 = (v3681 - v3659)
    t3 = (v3708 + v3700)
    t4 = (v3659 + v3458)
    t5 = zext<?>(v3776)
    t6 = zext<?>(v3779)
    t7 = zext<?>(v3796)
    t8 = zext<?>(v3799)
    t9 = (v3818 >> 0x15)
   t10 = zext<?>(v3829)
   t11 = zext<?>(v3843)
   t12 = concat(0x0, ((v3867 == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3875)
   t14 = zext<?>(v3878)
   t15 = (v3881 << 0x15)
   t16 = (v3800 | v3883)
   t17 = (v3897 >> 0x2a)
   t18 = zext<?>(v3919)
   t19 = zext<?>(v3922)
   t20 = concat(0x0, ((v3949 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v3953)
   t22 = zext<?>(v3956)
   t23 = zext<?>(v3964)
   t24 = concat(0x0, ((v3979 == 0) ? 0x1 : 0x0))
   t25 = zext<?>(v3983)
   t26 = zext<?>(v3991)
   t27 = zext<?>(v4000)
   t28 = (v4003 << 0x2a)
   t29 = (v3890 & v4012)
   t30 = (v4014 | v4005)
   t31 = concat(0x0, (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0)))
   t32 = concat(0x0, (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0))))
   t33 = (v4042 >> 0x3f)
   t34 = zext<?>(v4051)
   t35 = concat(0x0, ((v4064 == 1) ? 0x1 : 0x0))
   t36 = concat(0x0, (((v4064 == 1) ? 0x1 : 0x0) & (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0)))))
   t37 = zext<?>(v4075)
   t38 = concat(extract<63:8>(v4076), ((v4083 == 0) ? 0x1 : 0x0))
   t39 = concat(extract<63:8>(v4076), (((v4083 == 0) ? 0x1 : 0x0) | (((v4064 == 1) ? 0x1 : 0x0) & (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0))))))
   t40 = concat(extract<63:8>(v4076), ((((v4083 == 0) ? 0x1 : 0x0) | (((v4064 == 1) ? 0x1 : 0x0) & (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0))))) ^ extract<7:0>(v4051)))
   t41 = zext<?>(v4102)
   t42 = (v4103 << 0x3f)
   t43 = ((extract<0:0>((v4021 >> 0x3f)) == 0) ? v4021 : (v4021 & (v4021 - 0x8000000000000000)))
   t44 = (v4113 - v4115)
   t45 = (v4117 + v4105)
   t46 = (v4404 - v4384)
   t47 = (v4427 + v4406)
   t48 = (v4442 + v4434)
   t49 = (v4458 + v4384)
   t50 = zext<?>(v4470)
   t51 = zext<?>(v4473)
   t52 = concat(0x0, (((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v4500)
   t54 = zext<?>(v4509)
   t55 = (v4510 << 0x15)
   t56 = (v4474 | v4520)
   t57 = zext<?>(v4534)
   t58 = concat(extract<63:8>(v4535), (((~(v4544) & ~(v4548)) == 1) ? 0x1 : 0x0))
   t59 = concat(0x0, ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) | (((~(v4544) & ~(v4548)) == 1) ? 0x1 : 0x0)))
   t60 = zext<?>(v4560)
   t61 = zext<?>(v4563)
   t62 = zext<?>(v4572)
   t63 = (v4573 << 0x2a)
   t64 = (v4527 & v4590)
   t65 = (v4592 | v4583)
   t66 = zext<?>(v4606)
   t67 = concat(0x0, (((~(v4616) & ~(v4620)) == 1) ? 0x1 : 0x0))
   t68 = concat(extract<63:8>(v4561), (v4559 | (((~(v4616) & ~(v4620)) == 1) ? 0x1 : 0x0)))
   t69 = concat(extract<63:8>(v4561), ((v4559 | (((~(v4616) & ~(v4620)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4051)))
   t70 = zext<?>(v4662)
   t71 = (v4663 << 0x3f)
   t72 = ((extract<0:0>((v4599 >> 0x3f)) == 0) ? v4599 : (v4599 & (v4599 - 0x8000000000000000)))
   t73 = (v4673 - v4462)
   t74 = (v4675 + v4665)
   t75 = (v4837 - v4462)
   t76 = (v4925 - v4918)
   t77 = (v4935 + v4927)
   t78 = (v4918 + v3820)
   t79 = (v5110 + v4406)
   t80 = (v5165 + v5117)
   t81 = (v5403 - v5405)
   t82 = (v5407 - v5399)
   t83 = (v5399 + v5544)
   t84 = (v6311 ^ v6307)
   t85 = (v6313 * v6307)
   t86 = (v6324 >> 0x3c)
   t87 = (v6333 >> 0x20)
   t88 = (v6335 >> (zext<64>(extract<7:0>(v6326)) & 0x3f))
   t89 = (v6342 ^ v6320)
   t90 = (v6361 * v6307)
   t91 = (v6374 ^ v6372)
   t92 = (v6376 * v6372)
   t93 = (v6387 >> 0x3c)
   t94 = (v6396 >> 0x20)
   t95 = (v6398 >> (zext<64>(extract<7:0>(v6389)) & 0x3f))
   t96 = (v6405 ^ v6383)
   t97 = (v6412 * v6372)
   t98 = (v6419 ^ v6368)
   t99 = (v6430 ^ v6423)
  t100 = (v6441 ^ v6439)
  t101 = (v6443 * v6439)
  t102 = (v6454 >> 0x3c)
  t103 = (v6463 >> 0x20)
  t104 = (v6465 >> (zext<64>(extract<7:0>(v6456)) & 0x3f))
  t105 = (v6472 ^ v6450)
  t106 = (v6479 * v6439)
  t107 = (v6486 ^ v6368)
  t108 = (v6497 ^ v6490)
  t109 = (v6499 | v6432)
  t110 = concat(extract<63:8>(v6432), ((v6515 == 1) ? 0x1 : 0x0))
  t111 = (v6521 ^ v6519)
  t112 = (v6523 * v6519)
  t113 = (v6534 >> 0x3c)
  t114 = (v6543 >> 0x20)
  t115 = (v6545 >> (zext<64>(extract<7:0>(v6536)) & 0x3f))
  t116 = concat(extract<63:8>(v6432), (((v6515 == 1) ? 0x1 : 0x0) & 0x1))
  t117 = (v6552 ^ v6530)
  t118 = (v6566 * v6519)
  t119 = (v6573 ^ v6368)
  t120 = concat(0x0, ((v6599 == 1) ? 0x1 : 0x0))
  t121 = (v6607 ^ v6605)
  t122 = (v6609 * v6605)
  t123 = (v6620 >> 0x3c)
  t124 = (v6629 >> 0x20)
  t125 = (v6631 >> (zext<64>(extract<7:0>(v6622)) & 0x3f))
  t126 = zext<?>(v6646)
  t127 = zext<?>(v6649)
  t128 = (v6638 ^ v6616)
  t129 = (v6668 * v6605)
  t130 = (v6675 ^ v6368)
  t131 = (v6699 - v5799)
  t132 = (v6718 - v6506)
  t133 = (v6745 + v6737)
  t134 = (v6747 * v6650)
  t135 = (v6772 + v6755)
  t136 = (v6788 - v6780)
  t137 = (v6802 ^ v6798)
  t138 = (v6804 * v6798)
  t139 = (v6815 >> 0x3c)
  t140 = (v6824 >> 0x20)
  t141 = (v6826 >> (zext<64>(extract<7:0>(v6817)) & 0x3f))
  t142 = (v6842 ^ v6840)
  t143 = (v6846 * v6840)
  t144 = (v6857 >> 0x3c)
  t145 = (v6866 >> 0x20)
  t146 = (v6868 >> (zext<64>(extract<7:0>(v6859)) & 0x3f))
  t147 = (v6833 ^ v6811)
  t148 = (v6882 * v6798)
  t149 = (v6875 ^ v6853)
  t150 = (v6893 * v6840)
  t151 = (v6900 ^ v6889)
  t152 = concat(extract<63:8>(v6800), ((v6947 == 1) ? 0x1 : 0x0))
  t153 = (v6957 ^ v6955)
  t154 = (v6959 * v6955)
  t155 = (v6970 >> 0x3c)
  t156 = (v6979 >> 0x20)
  t157 = (v6981 >> (zext<64>(extract<7:0>(v6972)) & 0x3f))
  t158 = (v6988 ^ v6966)
  t159 = (v6995 * v6955)
  t160 = (v7002 ^ v6889)
  t161 = concat(extract<63:8>(v6577), ((v7021 == 1) ? 0x1 : 0x0))
  t162 = (v7031 ^ v7029)
  t163 = (v7033 * v7029)
  t164 = (v7044 >> 0x3c)
  t165 = (v7053 >> 0x20)
  t166 = (v7055 >> (zext<64>(extract<7:0>(v7046)) & 0x3f))
  t167 = (v7062 ^ v7040)
  t168 = (v7069 * v7029)
  t169 = (v7076 ^ v6889)
  t170 = concat(extract<63:8>(v7080), ((v7095 == 1) ? 0x1 : 0x0))
  t171 = (v7105 ^ v7103)
  t172 = (v7107 * v7103)
  t173 = (v7118 >> 0x3c)
  t174 = (v7127 >> 0x20)
  t175 = (v7129 >> (zext<64>(extract<7:0>(v7120)) & 0x3f))
  t176 = (v7136 ^ v7114)
  t177 = (v7143 * v7103)
  t178 = (v7150 ^ v6889)
  t179 = (v7163 - v5799)
  t180 = (v7171 - v6506)
  t181 = (v7179 - v6755)
  t182 = (v7203 + v7195)
  t183 = (v7221 + v6755)
  t184 = (v7245 + v7237)
  t185 = concat(extract<63:8>(v6577), (((v7021 == 1) ? 0x1 : 0x0) & ((v6947 == 1) ? 0x1 : 0x0)))
  t186 = concat(extract<63:8>(v6577), ((((v7021 == 1) ? 0x1 : 0x0) & ((v6947 == 1) ? 0x1 : 0x0)) & ((v7095 == 1) ? 0x1 : 0x0)))
  t187 = zext<?>(v7270)
  t188 = (v7316 - v7318)
  t189 = (v7361 | v7339)
  t190 = (v7368 | v7375)
  t191 = (v7377 * v7320)
  t192 = (v7384 + v7318)
  t193 = (v7422 - v7420)
  t194 = -(v7445)
  t195 = (v7445 + v7457)
  t196 = (v7424 - v7469)
  t197 = (v7485 - v7469)
  t198 = -(v7469)
  t199 = (v7461 + v7503)
  t200 = (v7477 - v7503)
  t201 = (v7487 - v7420)
  t202 = (v7523 - v7503)
  t203 = (v7515 * v7337)
  t204 = (v7507 + v7539)
  t205 = (v7531 - v7539)
  t206 = (v7700 - v7693)
  t207 = (v7710 + v7702)
  t208 = (v7760 * v7712)
  t209 = (v7780 - v7767)
  t210 = (v7796 + v7788)
  t211 = (v7767 + v7693)
  t212 = (v7814 + v7806)
  t213 = (v7876 | v7883)
  t214 = (v7885 * v3581)
  t215 = (v7960 * v7952)
  t216 = (v7867 | v7883)
  t217 = (v8037 * v8029)
  t218 = -(v8046)
  t219 = concat(0x0, ((v7021 == 1) ? 0x1 : 0x0))
  t220 = concat(0x0, (((v7021 == 1) ? 0x1 : 0x0) & ((v7095 == 1) ? 0x1 : 0x0)))
  t221 = concat(0x0, ((((v7021 == 1) ? 0x1 : 0x0) & ((v7095 == 1) ? 0x1 : 0x0)) & ((v6947 == 1) ? 0x1 : 0x0)))
  t222 = zext<?>(v8201)
  t223 = (v8335 * v8107)
  t224 = (v8345 + v8325)
  t225 = (v8357 - v8349)
  t226 = (v8367 + v8349)
  t227 = (v8432 * v8343)
  t228 = (v8440 + v8422)
  t229 = (v8452 - v8444)
  t230 = (v8462 + v8444)
  t231 = (v8553 - v8537)
  t232 = (v8555 - v8549)
  t233 = (v8573 + v8571)
  t234 = (v7154 - v8537)
  t235 = (v8575 * v8343)
  t236 = (v8583 - v8549)
  t237 = (v8595 - v8591)
  t238 = (v8611 + v8603)
  t239 = (v8629 + v8591)
  t240 = (v8645 + v8637)
  t241 = (v8807 * v8343)
  t242 = (v8797 - v8815)
  t243 = (v8827 + v8819)
  t244 = (v8849 + v8841)
  t245 = (v8879 + v8815)
  t246 = (v8903 + v7295)
  t247 = (v8919 + v8911)
  t248 = (v9121 * v9119)
  t249 = (v9127 >> 0x20)
  t250 = (v9136 >> 0x3c)
  t251 = (v9129 >> (zext<64>(extract<7:0>(v9138)) & 0x3f))
  t252 = (v9145 ^ v9123)
  t253 = (v9152 * v9119)
  t254 = (v9159 ^ v9117)
  t255 = (v9170 * v9163)
  t256 = -(v9172)
  t257 = (v9188 * v9163)
  t258 = -(v9190)
  t259 = (v9206 * v9163)
  t260 = -(v9208)
  t261 = (v9224 * v9163)
  t262 = -(v9226)
  t263 = (v9242 * v9163)
  t264 = (v9248 ^ v9117)
  t265 = (v9250 ^ v9244)
  t266 = (v9264 * v9163)
  t267 = (v9270 - v9266)
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2247)
  t325 = extract<55:48>(v2247)
  t326 = extract<47:40>(v2247)
  t327 = extract<39:32>(v2247)
  t328 = extract<31:24>(v2247)
  t329 = extract<23:16>(v2247)
  t330 = extract<15:8>(v2247)
  t331 = extract<63:56>(v2058)
  t332 = extract<55:48>(v2058)
  t333 = extract<47:40>(v2058)
  t334 = extract<39:32>(v2058)
  t335 = extract<31:24>(v2058)
  t336 = extract<23:16>(v2058)
  t337 = extract<15:8>(v2058)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v3354)
  t353 = extract<55:48>(v3354)
  t354 = extract<47:40>(v3354)
  t355 = extract<39:32>(v3354)
  t356 = extract<31:24>(v3354)
  t357 = extract<23:16>(v3354)
  t358 = extract<15:8>(v3354)
  t359 = extract<63:56>(v3367)
  t360 = extract<55:48>(v3367)
  t361 = extract<47:40>(v3367)
  t362 = extract<39:32>(v3367)
  t363 = extract<31:24>(v3367)
  t364 = extract<23:16>(v3367)
  t365 = extract<15:8>(v3367)
  t366 = extract<63:56>(v3380)
  t367 = extract<55:48>(v3380)
  t368 = extract<47:40>(v3380)
  t369 = extract<39:32>(v3380)
  t370 = extract<31:24>(v3380)
  t371 = extract<23:16>(v3380)
  t372 = extract<15:8>(v3380)
  t373 = extract<63:56>(v3393)
  t374 = extract<55:48>(v3393)
  t375 = extract<47:40>(v3393)
  t376 = extract<39:32>(v3393)
  t377 = extract<31:24>(v3393)
  t378 = extract<23:16>(v3393)
  t379 = extract<15:8>(v3393)
  t380 = extract<63:56>(v3406)
  t381 = extract<55:48>(v3406)
  t382 = extract<47:40>(v3406)
  t383 = extract<39:32>(v3406)
  t384 = extract<31:24>(v3406)
  t385 = extract<23:16>(v3406)
  t386 = extract<15:8>(v3406)
  t387 = extract<63:56>(v3432)
  t388 = extract<55:48>(v3432)
  t389 = extract<47:40>(v3432)
  t390 = extract<39:32>(v3432)
  t391 = extract<31:24>(v3432)
  t392 = extract<23:16>(v3432)
  t393 = extract<15:8>(v3432)
  t394 = extract<63:56>(v3445)
  t395 = extract<55:48>(v3445)
  t396 = extract<47:40>(v3445)
  t397 = extract<39:32>(v3445)
  t398 = extract<31:24>(v3445)
  t399 = extract<23:16>(v3445)
  t400 = extract<15:8>(v3445)
  t401 = extract<63:56>(v3581)
  t402 = extract<55:48>(v3581)
  t403 = extract<47:40>(v3581)
  t404 = extract<39:32>(v3581)
  t405 = extract<31:24>(v3581)
  t406 = extract<23:16>(v3581)
  t407 = extract<15:8>(v3581)
  t408 = extract<63:56>(v3681)
  t409 = extract<55:48>(v3681)
  t410 = extract<47:40>(v3681)
  t411 = extract<39:32>(v3681)
  t412 = extract<31:24>(v3681)
  t413 = extract<23:16>(v3681)
  t414 = extract<15:8>(v3681)
  t415 = extract<63:56>(v3741)
  t416 = extract<55:48>(v3741)
  t417 = extract<47:40>(v3741)
  t418 = extract<39:32>(v3741)
  t419 = extract<31:24>(v3741)
  t420 = extract<23:16>(v3741)
  t421 = extract<15:8>(v3741)
  t422 = extract<31:0>(v3774)
  t423 = (v3776 & 0x1fffff)
  t424 = extract<31:24>(v3779)
  t425 = extract<23:16>(v3779)
  t426 = extract<15:8>(v3779)
  t427 = extract<31:0>((v3458 + v3794))
  t428 = (v3796 & 0x1fffff)
  t429 = extract<31:0>(v3822)
  t430 = extract<63:56>(v3822)
  t431 = extract<55:48>(v3822)
  t432 = extract<47:40>(v3822)
  t433 = extract<39:32>(v3822)
  t434 = extract<31:24>(v3822)
  t435 = extract<23:16>(v3822)
  t436 = extract<15:8>(v3822)
  t437 = (v3829 & 0x1fffff)
  t438 = extract<31:24>(v3843)
  t439 = extract<23:16>(v3843)
  t440 = extract<15:8>(v3843)
  t441 = (v3799 - 0x1fffb0)
  t442 = extract<31:0>((v3873 + v3822))
  t443 = extract<31:0>((v3876 + v3772))
  t444 = extract<63:56>(v3820)
  t445 = extract<55:48>(v3820)
  t446 = extract<47:40>(v3820)
  t447 = extract<39:32>(v3820)
  t448 = extract<31:24>(v3820)
  t449 = extract<23:16>(v3820)
  t450 = extract<15:8>(v3820)
  t451 = extract<31:0>(v3912)
  t452 = (v3919 & 0x1fffff)
  t453 = extract<31:24>(v3922)
  t454 = extract<23:16>(v3922)
  t455 = extract<15:8>(v3922)
  t456 = (v3875 & 0x1fffff)
  t457 = extract<31:0>(v3951)
  t458 = (v3953 & extract<31:0>(v3873))
  t459 = ~(v3878)
  t460 = (v3964 & 0x1fffff)
  t461 = (v3956 | extract<31:0>(v3981))
  t462 = (v3983 + extract<31:0>(v3912))
  t463 = extract<31:0>((v3992 + v3772))
  t464 = (extract<31:0>(v4044) ^ 0x2304699f)
  t465 = (v3991 & 0x1fffff)
  t466 = ~(v4000)
  t467 = (v4075 & 0x1fffff)
  t468 = ((((v4083 == 0) ? 0x1 : 0x0) | (((v4064 == 1) ? 0x1 : 0x0) & (((v3979 == 0) ? 0x1 : 0x0) | (((v3949 == 1) ? 0x1 : 0x0) & ((v3867 == 1) ? 0x1 : 0x0))))) ^ extract<7:0>(v4051))
  t469 = zext<?>(v4101)
  t470 = extract<63:56>(v4406)
  t471 = extract<55:48>(v4406)
  t472 = extract<47:40>(v4406)
  t473 = extract<39:32>(v4406)
  t474 = extract<31:24>(v4406)
  t475 = extract<23:16>(v4406)
  t476 = extract<15:8>(v4406)
  t477 = extract<31:0>((0x1fffc0 + v4402))
  t478 = (v4470 & 0x1fffff)
  t479 = (v3779 - v4473)
  t480 = (extract<31:0>(v4498) + 0x1fffff)
  t481 = (v4500 + extract<31:0>(v4496))
  t482 = (v4509 & 0x1fffff)
  t483 = (v3843 - v4534)
  t484 = ((((~(v4490) & ~(v4494)) == 1) ? 0x1 : 0x0) | (((~(v4544) & ~(v4548)) == 1) ? 0x1 : 0x0))
  t485 = zext<?>(v4559)
  t486 = (extract<31:0>(v3912) + 0x1fffff)
  t487 = (v4563 + v4560)
  t488 = (v4572 & 0x1fffff)
  t489 = (v3922 - v4606)
  t490 = ((v4559 | (((~(v4616) & ~(v4620)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v4051))
  t491 = zext<?>(v4661)
  t492 = extract<63:56>(v4462)
  t493 = extract<55:48>(v4462)
  t494 = extract<47:40>(v4462)
  t495 = extract<39:32>(v4462)
  t496 = extract<31:24>(v4462)
  t497 = extract<23:16>(v4462)
  t498 = extract<15:8>(v4462)
  t499 = (v6577 - v6584)
  t500 = (((v6515 == 1) ? 0x1 : 0x0) & 0x1)
  t501 = zext<?>(v6645)
  t502 = (extract<31:0>(v6603) & v6646)
  t503 = extract<63:56>(v6650)
  t504 = extract<55:48>(v6650)
  t505 = extract<47:40>(v6650)
  t506 = extract<39:32>(v6650)
  t507 = extract<31:24>(v6649)
  t508 = extract<23:16>(v6649)
  t509 = extract<15:8>(v6649)
  t510 = extract<63:56>(v6679)
  t511 = extract<55:48>(v6679)
  t512 = extract<47:40>(v6679)
  t513 = extract<39:32>(v6679)
  t514 = extract<31:24>(v6679)
  t515 = extract<23:16>(v6679)
  t516 = extract<15:8>(v6679)
  t517 = (v6932 - v6939)
  t518 = (v7006 - v7013)
  t519 = ((v7021 == 1) ? 0x1 : 0x0)
  t520 = (v7080 - v7087)
  t521 = ((v7095 == 1) ? 0x1 : 0x0)
  t522 = ((((v7021 == 1) ? 0x1 : 0x0) & ((v6947 == 1) ? 0x1 : 0x0)) & ((v7095 == 1) ? 0x1 : 0x0))
  t523 = zext<?>(v7269)
  t524 = extract<63:56>(v7295)
  t525 = extract<55:48>(v7295)
  t526 = extract<47:40>(v7295)
  t527 = extract<39:32>(v7295)
  t528 = extract<31:24>(v7295)
  t529 = extract<23:16>(v7295)
  t530 = extract<15:8>(v7295)
  t531 = extract<63:56>(v7303)
  t532 = extract<55:48>(v7303)
  t533 = extract<47:40>(v7303)
  t534 = extract<39:32>(v7303)
  t535 = extract<31:24>(v7303)
  t536 = extract<23:16>(v7303)
  t537 = extract<15:8>(v7303)
  t538 = extract<63:56>(v7401)
  t539 = extract<55:48>(v7401)
  t540 = extract<47:40>(v7401)
  t541 = extract<39:32>(v7401)
  t542 = extract<31:24>(v7401)
  t543 = extract<23:16>(v7401)
  t544 = extract<15:8>(v7401)
  t545 = extract<63:56>(v7605)
  t546 = extract<55:48>(v7605)
  t547 = extract<47:40>(v7605)
  t548 = extract<39:32>(v7605)
  t549 = extract<31:24>(v7605)
  t550 = extract<23:16>(v7605)
  t551 = extract<15:8>(v7605)
  t552 = extract<63:56>(v7828)
  t553 = extract<55:48>(v7828)
  t554 = extract<47:40>(v7828)
  t555 = extract<39:32>(v7828)
  t556 = extract<31:24>(v7828)
  t557 = extract<23:16>(v7828)
  t558 = extract<15:8>(v7828)
  t559 = extract<63:56>(v7906)
  t560 = extract<55:48>(v7906)
  t561 = extract<47:40>(v7906)
  t562 = extract<39:32>(v7906)
  t563 = extract<31:24>(v7906)
  t564 = extract<23:16>(v7906)
  t565 = extract<15:8>(v7906)
  t566 = extract<63:56>(v7971)
  t567 = extract<55:48>(v7971)
  t568 = extract<47:40>(v7971)
  t569 = extract<39:32>(v7971)
  t570 = extract<31:24>(v7971)
  t571 = extract<23:16>(v7971)
  t572 = extract<15:8>(v7971)
  t573 = extract<63:56>(v8078)
  t574 = extract<55:48>(v8078)
  t575 = extract<47:40>(v8078)
  t576 = extract<39:32>(v8078)
  t577 = extract<31:24>(v8078)
  t578 = extract<23:16>(v8078)
  t579 = extract<15:8>(v8078)
  t580 = ((((v7021 == 1) ? 0x1 : 0x0) & ((v7095 == 1) ? 0x1 : 0x0)) & ((v6947 == 1) ? 0x1 : 0x0))
  t581 = zext<?>(v8200)
  t582 = extract<63:56>(v8383)
  t583 = extract<55:48>(v8383)
  t584 = extract<47:40>(v8383)
  t585 = extract<39:32>(v8383)
  t586 = extract<31:24>(v8383)
  t587 = extract<23:16>(v8383)
  t588 = extract<15:8>(v8383)
  t589 = extract<63:56>(v8476)
  t590 = extract<55:48>(v8476)
  t591 = extract<47:40>(v8476)
  t592 = extract<39:32>(v8476)
  t593 = extract<31:24>(v8476)
  t594 = extract<23:16>(v8476)
  t595 = extract<15:8>(v8476)
  t596 = extract<63:56>(v8659)
  t597 = extract<55:48>(v8659)
  t598 = extract<47:40>(v8659)
  t599 = extract<39:32>(v8659)
  t600 = extract<31:24>(v8659)
  t601 = extract<23:16>(v8659)
  t602 = extract<15:8>(v8659)
  t603 = extract<63:56>(v8979)
  t604 = extract<55:48>(v8979)
  t605 = extract<47:40>(v8979)
  t606 = extract<39:32>(v8979)
  t607 = extract<31:24>(v8979)
  t608 = extract<23:16>(v8979)
  t609 = extract<15:8>(v8979)
  t610 = extract<63:56>(v8983)
  t611 = extract<55:48>(v8983)
  t612 = extract<47:40>(v8983)
  t613 = extract<39:32>(v8983)
  t614 = extract<31:24>(v8983)
  t615 = extract<23:16>(v8983)
  t616 = extract<15:8>(v8983)
  t617 = extract<63:56>(v8999)
  t618 = extract<55:48>(v8999)
  t619 = extract<47:40>(v8999)
  t620 = extract<39:32>(v8999)
  t621 = extract<31:24>(v8999)
  t622 = extract<23:16>(v8999)
  t623 = extract<15:8>(v8999)
  t624 = extract<63:56>(v8957)
  t625 = extract<55:48>(v8957)
  t626 = extract<47:40>(v8957)
  t627 = extract<39:32>(v8957)
  t628 = extract<31:24>(v8957)
  t629 = extract<23:16>(v8957)
  t630 = extract<15:8>(v8957)
  t631 = extract<63:56>(v8991)
  t632 = extract<55:48>(v8991)
  t633 = extract<47:40>(v8991)
  t634 = extract<39:32>(v8991)
  t635 = extract<31:24>(v8991)
  t636 = extract<23:16>(v8991)
  t637 = extract<15:8>(v8991)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801313b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c63aad: mov rbp, rsp
    rbp = v2809;

    // 0x180c63ab7: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x180c63abf: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2755;

    // 0x180c63ac7: mov r11, qword ptr [r12 + 0x1b0]
    r11 = v2770;

    // 0x180c63ad6: mov rax, rcx
    rax = v2837;

    // 0x180c63ad9: mov r15, rcx
    r15 = v2837;

    // 0x180c63adc: sub rax, r13
    rax = v2839;

    // 0x180c63b02: mov r14, rdx
    r14 = v2882;

    // 0x180c63b31: mov r10, rdx
    r10 = v2944;

    // 0x180c63b45: mov rsi, rdi
    rsi = v2833;

    // 0x180c63b4f: mov rcx, rsi
    rcx = v2970;

    // 0x180c63b56: mov r8, rsi
    r8 = v2970;

    // 0x180c63b67: mov r9, r8
    r9 = v3006;

    // 0x180c63b74: mov rsi, rdi
    rsi = v2833;

    // 0x180c63b77: mov r8, rdi
    r8 = v2833;

    // 0x180c63b81: mov rcx, rsi
    rcx = v3025;

    // 0x180c63b88: mov rdi, rsi
    rdi = v3025;

    // 0x180c63b9c: mov rbx, r9
    rbx = v3010;

    // 0x180c63bb6: mov rdi, r8
    rdi = v3016;

    // 0x180c63bb9: mov r9, r8
    r9 = v3016;

    // 0x180c63bca: mov rcx, rdi
    rcx = v3107;

    // 0x180c63bd1: mov r8, rdi
    r8 = v3107;

    // 0x180c63bf6: or r10, r14
    r10 = v2884;

    // 0x180c63c0f: mov rdi, r9
    rdi = v3087;

    // 0x180c63c19: mov rcx, rdi
    rcx = v3212;

    // 0x180c63c20: mov r8, rdi
    r8 = v3212;

    // 0x180c63c4b: mov rdx, rcx
    rdx = v3273;

    // 0x180c63c82: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180c63c8e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180c63c99: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180c63ca5: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180c63cb1: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180c63cbd: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180c63ccc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180c63cea: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180c63cf9: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180c63d05: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180c63d2b: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180c63d43: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180c63d4b: mov r9, r13
    r9 = v2831;

    // 0x180c63d63: mov rdi, r11
    rdi = v2835;

    // 0x180c63d84: add rdx, rax
    rdx = v3512;

    // 0x180c63d98: mov rax, r13
    rax = v2831;

    // 0x180c63db4: or r9, rcx
    r9 = v3613;

    // 0x180c63dc8: mov rbx, r15
    rbx = v2841;

    // 0x180c63dcb: mov rax, r15
    rax = v2841;

    // 0x180c63dce: sub rax, rsi
    rax = t1;

    // 0x180c63dd5: sub rax, rdx
    rax = t2;

    // 0x180c63de2: add rcx, rax
    rcx = t3;

    // 0x180c63df0: add rdx, rsi
    rdx = t4;

    // 0x180c63df3: add rdx, rcx
    rdx = v3733;

    // 0x180c63e07: mov rcx, rsi
    rcx = v3458;

    // 0x180c63e0a: mov eax, ecx
    rax = t5;

    // 0x180c63e0c: and eax, r10d
    rax = t6;

    // 0x180c63e17: lea r14d, [rsi + rax]
    r14 = t7;

    // 0x180c63e1b: and r14d, r10d
    r14 = t8;

    // 0x180c63e25: mov rdx, rsi
    rdx = v3458;

    // 0x180c63e28: mov r8, rsi
    r8 = v3458;

    // 0x180c63e2b: shr rdx, 0x15
    rdx = t9;

    // 0x180c63e2f: mov ecx, edx
    rcx = t10;

    // 0x180c63e35: and ecx, r10d
    rcx = t11;

    // 0x180c63e43: setb cl
    rcx = t12;

    // 0x180c63e46: lea eax, [rcx + rdx]
    rax = t13;

    // 0x180c63e49: lea r11d, [rax + r10]
    r11 = t14;

    // 0x180c63e4d: mov rsi, r11
    rsi = v3879;

    // 0x180c63e50: shl rsi, 0x15
    rsi = t15;

    // 0x180c63e54: or r14, rsi
    r14 = t16;

    // 0x180c63e57: mov r12, r8
    r12 = v3820;

    // 0x180c63e5a: mov rsi, r8
    rsi = v3820;

    // 0x180c63e61: shr r12, 0x2a
    r12 = t17;

    // 0x180c63e65: mov edx, r12d
    rdx = t18;

    // 0x180c63e68: and edx, r10d
    rdx = t19;

    // 0x180c63e76: sete r8b
    r8 = t20;

    // 0x180c63e7a: mov r15d, r8d
    r15 = t21;

    // 0x180c63e7d: and r15d, ecx
    r15 = t22;

    // 0x180c63e80: not r11d
    r11 = t23;

    // 0x180c63e8d: setne r13b
    r13 = t24;

    // 0x180c63e91: or r15d, r13d
    r15 = t25;

    // 0x180c63e94: add r15d, r12d
    r15 = t26;

    // 0x180c63e97: lea eax, [r15 + r10]
    rax = t27;

    // 0x180c63e9b: mov r11, rax
    r11 = v4001;

    // 0x180c63e9e: shl r11, 0x2a
    r11 = t28;

    // 0x180c63eac: and r14, rdx
    r14 = t29;

    // 0x180c63eaf: or r14, r11
    r14 = t30;

    // 0x180c63eb2: and r8b, cl
    r8 = t31;

    // 0x180c63eb5: or r13b, r8b
    r13 = t32;

    // 0x180c63eb8: mov r11, rsi
    r11 = v3899;

    // 0x180c63ebb: shr r11, 0x3f
    r11 = t33;

    // 0x180c63ebf: xor r11d, edi
    r11 = t34;

    // 0x180c63ec9: sete cl
    rcx = t35;

    // 0x180c63ecc: and cl, r13b
    rcx = t36;

    // 0x180c63ecf: not eax
    rax = t37;

    // 0x180c63ed6: setne al
    rax = t38;

    // 0x180c63ed9: or al, cl
    rax = t39;

    // 0x180c63edb: xor al, r11b
    rax = t40;

    // 0x180c63ede: movzx eax, al
    rax = t41;

    // 0x180c63ee1: shl rax, 0x3f
    rax = t42;

    // 0x180c63ee5: btr r14, 0x3f
    r14 = t43;

    // 0x180c63ef1: sub r14, rcx
    r14 = t44;

    // 0x180c63ef4: add r14, rax
    r14 = t45;

    // 0x180c63efc: mov rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x180c63f16: mov r13, rax
    r13 = v4137;

    // 0x180c63f19: mov rdx, rax
    rdx = v4137;

    // 0x180c63f38: or rcx, rax
    rcx = v4159;

    // 0x180c63f3e: mov r8, rdx
    r8 = v4168;

    // 0x180c63f6e: or rcx, rax
    rcx = v4299;

    // 0x180c63f74: mov rsi, rdx
    rsi = v4168;

    // 0x180c63f8e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3741;

    // 0x180c63fa0: btr rcx, 0x3f
    rcx = v4306;

    // 0x180c63faf: add rcx, rax
    rcx = v4386;

    // 0x180c63fb2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3820;

    // 0x180c63fb6: mov rsi, rdi
    rsi = v4402;

    // 0x180c63fb9: sub rsi, r9
    rsi = t46;

    // 0x180c63fce: add rax, rsi
    rax = t47;

    // 0x180c63fdb: add r15, rax
    r15 = t48;

    // 0x180c63fde: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2882;

    // 0x180c63fe6: imul r15, qword ptr [rbp - 0x18]
    r15 = v4444;

    // 0x180c63feb: add r15, r9
    r15 = t49;

    // 0x180c63fee: lea eax, [rdi + 0x1fffc0]
    rax = t50;

    // 0x180c63ff4: and eax, r10d
    rax = t51;

    // 0x180c63ffd: seta r9b
    r9 = t52;

    // 0x180c64001: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3822;

    // 0x180c64005: add esi, r10d
    rsi = t53;

    // 0x180c64008: add esi, r9d
    rsi = t54;

    // 0x180c6400b: mov edx, esi
    rdx = t54;

    // 0x180c6400d: shl rsi, 0x15
    rsi = t55;

    // 0x180c64011: or rax, rsi
    rax = t56;

    // 0x180c64014: and edx, r10d
    rdx = t57;

    // 0x180c6401d: seta dl
    rdx = t58;

    // 0x180c64020: or r9b, dl
    r9 = t59;

    // 0x180c64023: movzx edx, r9b
    rdx = t60;

    // 0x180c64027: add r12d, r10d
    r12 = t61;

    // 0x180c6402a: add r12d, edx
    r12 = t62;

    // 0x180c6402d: mov r9d, r12d
    r9 = t62;

    // 0x180c64030: shl r12, 0x2a
    r12 = t63;

    // 0x180c6403e: and rax, rdi
    rax = t64;

    // 0x180c64041: or rax, r12
    rax = t65;

    // 0x180c64044: and r9d, r10d
    r9 = t66;

    // 0x180c6405d: seta cl
    rcx = t67;

    // 0x180c64060: or dl, cl
    rdx = t68;

    // 0x180c64062: xor dl, r11b
    rdx = t69;

    // 0x180c64065: movzx ecx, dl
    rcx = t70;

    // 0x180c64068: shl rcx, 0x3f
    rcx = t71;

    // 0x180c6406c: btr rax, 0x3f
    rax = t72;

    // 0x180c64071: sub rax, r15
    rax = t73;

    // 0x180c64074: add rax, rcx
    rax = t74;

    // 0x180c6407b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2831;

    // 0x180c64096: mov rsi, rdx
    rsi = v4723;

    // 0x180c6409d: or r14, rsi
    r14 = v4699;

    // 0x180c640ba: mov r12, rdi
    r12 = v4590;

    // 0x180c640bd: or r14, rsi
    r14 = v4786;

    // 0x180c640cb: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4322;

    // 0x180c640d9: btr r14, 0x3f
    r14 = v4795;

    // 0x180c640e2: sub r14, r15
    r14 = t75;

    // 0x180c640e5: add r14, rcx
    r14 = v4850;

    // 0x180c640f3: mov rax, qword ptr [rbp - 0x10]
    rax = v3499;

    // 0x180c640f7: sub rsi, rax
    rsi = v4866;

    // 0x180c640fa: mov rcx, rbx
    rcx = v4452;

    // 0x180c64101: add rsi, rax
    rsi = v4879;

    // 0x180c64112: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2835;

    // 0x180c64119: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3681;

    // 0x180c6411d: sub rdx, rbx
    rdx = t76;

    // 0x180c6412a: add rax, rdx
    rax = t77;

    // 0x180c64135: add rbx, qword ptr [rbp - 0x38]
    rbx = t78;

    // 0x180c64139: add rbx, rax
    rbx = v4949;

    // 0x180c64158: or rax, r13
    rax = v4971;

    // 0x180c6416f: or rax, r8
    rax = v5033;

    // 0x180c64183: btr rax, 0x3f
    rax = v5054;

    // 0x180c64192: add rax, rcx
    rax = v5092;

    // 0x180c641a2: add r8, qword ptr [rbp - 0x70]
    r8 = t79;

    // 0x180c641b0: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3016;

    // 0x180c641be: mov rcx, r10
    rcx = v5136;

    // 0x180c641c5: mov r11, r10
    r11 = v5136;

    // 0x180c641d9: add rdi, r8
    rdi = t80;

    // 0x180c641e7: mov r13, r11
    r13 = v5186;

    // 0x180c641fb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3486;

    // 0x180c64202: mov r11, rdx
    r11 = v5208;

    // 0x180c6420c: mov rcx, r11
    rcx = v5219;

    // 0x180c64213: mov r9, r11
    r9 = v5219;

    // 0x180c64227: mov r12, rdx
    r12 = v5208;

    // 0x180c64231: mov rcx, r12
    rcx = v5259;

    // 0x180c64238: mov r8, r12
    r8 = v5259;

    // 0x180c6426a: mov r10, rdx
    r10 = v5208;

    // 0x180c64274: mov rcx, r10
    rcx = v5337;

    // 0x180c6427b: mov r11, r10
    r11 = v5337;

    // 0x180c6429c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2882;

    // 0x180c642a4: imul rdi, qword ptr [rbp - 0x18]
    rdi = v5167;

    // 0x180c642a9: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3406;

    // 0x180c642b7: sub r10, r9
    r10 = t81;

    // 0x180c642ba: sub r10, rdi
    r10 = t82;

    // 0x180c642ea: mov r12, rdx
    r12 = v5208;

    // 0x180c642f4: mov rcx, r12
    rcx = v5468;

    // 0x180c642fb: mov r13, r12
    r13 = v5468;

    // 0x180c64305: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4462;

    // 0x180c64309: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4895;

    // 0x180c64341: lea rax, [rdi + rcx]
    rax = t83;

    // 0x180c64354: mov r11, rax
    r11 = v5573;

    // 0x180c6436c: mov rcx, rdx
    rcx = v5602;

    // 0x180c64373: mov rsi, rdx
    rsi = v5602;

    // 0x180c6438e: mov rax, rsi
    rax = v5642;

    // 0x180c64391: sub rax, r9
    rax = v5660;

    // 0x180c643a5: add rdi, r9
    rdi = v5437;

    // 0x180c643a8: mov rcx, r10
    rcx = v5567;

    // 0x180c643bf: mov rax, r15
    rax = v5542;

    // 0x180c643c2: sub rax, r10
    rax = v5722;

    // 0x180c643cc: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2835;

    // 0x180c643d8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2914;

    // 0x180c643ec: sub r8, rdi
    r8 = v5785;

    // 0x180c643ef: imul r8, rdx
    r8 = v5787;

    // 0x180c643f3: mov r14, r8
    r14 = v5795;

    // 0x180c643fa: mov rdx, r10
    rdx = v5567;

    // 0x180c64417: or r15, rax
    r15 = v5743;

    // 0x180c64424: mov r8, r15
    r8 = v5864;

    // 0x180c64427: xor r8, rax
    r8 = v5871;

    // 0x180c6442e: mov rcx, r8
    rcx = v5882;

    // 0x180c64435: mov rdx, r8
    rdx = v5882;

    // 0x180c64450: mov r8, r15
    r8 = v5864;

    // 0x180c64453: xor r8, rax
    r8 = v5922;

    // 0x180c6445a: mov rcx, r8
    rcx = v5933;

    // 0x180c64461: mov r9, r8
    r9 = v5933;

    // 0x180c64495: mov r9, r15
    r9 = v5864;

    // 0x180c64498: xor r9, r8
    r9 = v6009;

    // 0x180c6449f: mov rcx, r9
    rcx = v6020;

    // 0x180c644a6: mov r10, r9
    r10 = v6020;

    // 0x180c644d2: or rcx, rax
    rcx = v5989;

    // 0x180c644e2: mov r9, r15
    r9 = v5864;

    // 0x180c644e5: xor r9, r8
    r9 = v6105;

    // 0x180c644ec: mov rcx, r9
    rcx = v6116;

    // 0x180c644f3: mov r10, r9
    r10 = v6116;

    // 0x180c64529: mov r11, r8
    r11 = v6207;

    // 0x180c64536: mov r10, r15
    r10 = v5864;

    // 0x180c64539: xor r10, r9
    r10 = v6211;

    // 0x180c64540: mov rcx, r10
    rcx = v6222;

    // 0x180c64547: mov r8, r10
    r8 = v6222;

    // 0x180c64557: mov rbx, r11
    rbx = v6253;

    // 0x180c64568: sub r8, rdi
    r8 = v6284;

    // 0x180c64578: mov r9, qword ptr [rbp - 0x80]
    r9 = v3445;

    // 0x180c6457c: mov r10, r9
    r10 = v6309;

    // 0x180c6457f: xor r10, rax
    r10 = t84;

    // 0x180c64582: imul r10, rax
    r10 = t85;

    // 0x180c64586: mov rcx, r10
    rcx = v6320;

    // 0x180c64589: shr rcx, 0x3c
    rcx = t86;

    // 0x180c6458d: mov rdx, r10
    rdx = v6320;

    // 0x180c64590: shr rdx, 0x20
    rdx = t87;

    // 0x180c64594: shr rdx, cl
    rdx = t88;

    // 0x180c645a4: mov r12, rcx
    r12 = v6351;

    // 0x180c645a7: xor rdx, r10
    rdx = t89;

    // 0x180c645aa: imul rdx, rax
    rdx = t90;

    // 0x180c645b8: mov r8, r9
    r8 = v6309;

    // 0x180c645bb: xor r8, rax
    r8 = t91;

    // 0x180c645be: imul r8, rax
    r8 = t92;

    // 0x180c645c2: mov rcx, r8
    rcx = v6383;

    // 0x180c645c5: shr rcx, 0x3c
    rcx = t93;

    // 0x180c645c9: mov r10, r8
    r10 = v6383;

    // 0x180c645cc: shr r10, 0x20
    r10 = t94;

    // 0x180c645d0: shr r10, cl
    r10 = t95;

    // 0x180c645d3: xor r10, r8
    r10 = t96;

    // 0x180c645d6: imul r10, rax
    r10 = t97;

    // 0x180c645da: xor r10, rdx
    r10 = t98;

    // 0x180c645e7: xor rax, r10
    rax = t99;

    // 0x180c645f4: mov r10, r9
    r10 = v6309;

    // 0x180c645f7: xor r10, r8
    r10 = t100;

    // 0x180c645fa: imul r10, r8
    r10 = t101;

    // 0x180c645fe: mov rcx, r10
    rcx = v6450;

    // 0x180c64601: shr rcx, 0x3c
    rcx = t102;

    // 0x180c64605: mov r11, r10
    r11 = v6450;

    // 0x180c64608: shr r11, 0x20
    r11 = t103;

    // 0x180c6460c: shr r11, cl
    r11 = t104;

    // 0x180c6460f: xor r11, r10
    r11 = t105;

    // 0x180c64612: imul r11, r8
    r11 = t106;

    // 0x180c64616: xor r11, rdx
    r11 = t107;

    // 0x180c64623: xor rcx, r11
    rcx = t108;

    // 0x180c64626: imul r12, rbx
    r12 = v6359;

    // 0x180c6462a: or rcx, rax
    rcx = t109;

    // 0x180c6462d: sete al
    rax = t110;

    // 0x180c6463a: mov r10, r9
    r10 = v6309;

    // 0x180c6463d: xor r10, r8
    r10 = t111;

    // 0x180c64640: imul r10, r8
    r10 = t112;

    // 0x180c64644: mov rcx, r10
    rcx = v6530;

    // 0x180c64647: shr rcx, 0x3c
    rcx = t113;

    // 0x180c6464b: mov rbx, r10
    rbx = v6530;

    // 0x180c6464e: shr rbx, 0x20
    rbx = t114;

    // 0x180c64652: shr rbx, cl
    rbx = t115;

    // 0x180c64655: and al, sil
    rax = t116;

    // 0x180c64658: xor rbx, r10
    rbx = t117;

    // 0x180c6465b: imul rbx, r8
    rbx = t118;

    // 0x180c6465f: xor rbx, rdx
    rbx = t119;

    // 0x180c64671: sete sil
    rsi = t120;

    // 0x180c64675: mov r10, rsi
    r10 = v6601;

    // 0x180c64682: mov rsi, r9
    rsi = v6309;

    // 0x180c64685: xor rsi, r8
    rsi = t121;

    // 0x180c64688: imul rsi, r8
    rsi = t122;

    // 0x180c6468c: mov rcx, rsi
    rcx = v6616;

    // 0x180c6468f: shr rcx, 0x3c
    rcx = t123;

    // 0x180c64693: mov r9, rsi
    r9 = v6616;

    // 0x180c64696: shr r9, 0x20
    r9 = t124;

    // 0x180c6469a: shr r9, cl
    r9 = t125;

    // 0x180c6469d: movzx eax, al
    rax = t126;

    // 0x180c646a0: and r10d, eax
    r10 = t127;

    // 0x180c646aa: xor r9, rsi
    r9 = t128;

    // 0x180c646ad: imul r9, r8
    r9 = t129;

    // 0x180c646b1: xor r9, rdx
    r9 = t130;

    // 0x180c646b8: mov rax, r9
    rax = v6679;

    // 0x180c646bb: sub rax, rdi
    rax = v6697;

    // 0x180c646c5: sub rax, r14
    rax = t131;

    // 0x180c646cc: sub rax, r12
    rax = t132;

    // 0x180c646d9: add r13, rax
    r13 = t133;

    // 0x180c646dc: imul r13, r10
    r13 = t134;

    // 0x180c646e8: add rax, rdi
    rax = v6759;

    // 0x180c646eb: add rax, r13
    rax = t135;

    // 0x180c646f8: sub r8, rax
    r8 = t136;

    // 0x180c64705: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3432;

    // 0x180c6470c: mov r14, r10
    r14 = v6800;

    // 0x180c6470f: xor r14, r9
    r14 = t137;

    // 0x180c64712: imul r14, r9
    r14 = t138;

    // 0x180c64716: mov rcx, r14
    rcx = v6811;

    // 0x180c64719: shr rcx, 0x3c
    rcx = t139;

    // 0x180c6471d: mov rsi, r14
    rsi = v6811;

    // 0x180c64720: shr rsi, 0x20
    rsi = t140;

    // 0x180c64724: shr rsi, cl
    rsi = t141;

    // 0x180c64731: mov rdx, r10
    rdx = v6800;

    // 0x180c64734: mov r11, r10
    r11 = v6800;

    // 0x180c64737: xor rdx, r12
    rdx = t142;

    // 0x180c6473a: imul rdx, r12
    rdx = t143;

    // 0x180c6473e: mov rcx, rdx
    rcx = v6853;

    // 0x180c64741: shr rcx, 0x3c
    rcx = t144;

    // 0x180c64745: mov rax, rdx
    rax = v6853;

    // 0x180c64748: shr rax, 0x20
    rax = t145;

    // 0x180c6474c: shr rax, cl
    rax = t146;

    // 0x180c6474f: xor rsi, r14
    rsi = t147;

    // 0x180c64752: imul rsi, r9
    rsi = t148;

    // 0x180c64756: xor rax, rdx
    rax = t149;

    // 0x180c64759: imul rax, r12
    rax = t150;

    // 0x180c6475d: mov r14, qword ptr [rbp - 0x40]
    r14 = v2882;

    // 0x180c64772: xor rax, rsi
    rax = t151;

    // 0x180c64782: sete r10b
    r10 = t152;

    // 0x180c64794: mov rdx, r11
    rdx = v6844;

    // 0x180c64797: xor rdx, rax
    rdx = t153;

    // 0x180c6479a: imul rdx, rax
    rdx = t154;

    // 0x180c6479e: mov rcx, rdx
    rcx = v6966;

    // 0x180c647a1: shr rcx, 0x3c
    rcx = t155;

    // 0x180c647a5: mov r9, rdx
    r9 = v6966;

    // 0x180c647a8: shr r9, 0x20
    r9 = t156;

    // 0x180c647ac: shr r9, cl
    r9 = t157;

    // 0x180c647af: xor r9, rdx
    r9 = t158;

    // 0x180c647b2: imul r9, rax
    r9 = t159;

    // 0x180c647b6: xor r9, rsi
    r9 = t160;

    // 0x180c647c6: sete bl
    rbx = t161;

    // 0x180c647d6: mov rdx, r11
    rdx = v6844;

    // 0x180c647d9: xor rdx, rax
    rdx = t162;

    // 0x180c647dc: imul rdx, rax
    rdx = t163;

    // 0x180c647e0: mov rcx, rdx
    rcx = v7040;

    // 0x180c647e3: shr rcx, 0x3c
    rcx = t164;

    // 0x180c647e7: mov r9, rdx
    r9 = v7040;

    // 0x180c647ea: shr r9, 0x20
    r9 = t165;

    // 0x180c647ee: shr r9, cl
    r9 = t166;

    // 0x180c647f1: xor r9, rdx
    r9 = t167;

    // 0x180c647f4: imul r9, rax
    r9 = t168;

    // 0x180c647f8: xor r9, rsi
    r9 = t169;

    // 0x180c64808: sete r9b
    r9 = t170;

    // 0x180c6481a: mov rdx, r11
    rdx = v6844;

    // 0x180c6481d: xor rdx, rax
    rdx = t171;

    // 0x180c64820: imul rdx, rax
    rdx = t172;

    // 0x180c64824: mov rcx, rdx
    rcx = v7114;

    // 0x180c64827: shr rcx, 0x3c
    rcx = t173;

    // 0x180c6482b: mov r12, rdx
    r12 = v7114;

    // 0x180c6482e: shr r12, 0x20
    r12 = t174;

    // 0x180c64832: shr r12, cl
    r12 = t175;

    // 0x180c64835: xor r12, rdx
    r12 = t176;

    // 0x180c64838: imul r12, rax
    r12 = t177;

    // 0x180c6483c: xor r12, rsi
    r12 = t178;

    // 0x180c6483f: mov rax, r12
    rax = v7154;

    // 0x180c64842: sub rax, rdi
    rax = v7161;

    // 0x180c64845: sub rax, qword ptr [rbp - 0xf0]
    rax = t179;

    // 0x180c6484c: sub rax, qword ptr [rbp - 0x20]
    rax = t180;

    // 0x180c64850: sub rax, r13
    rax = t181;

    // 0x180c64853: sub rax, r8
    rax = v7187;

    // 0x180c64860: add rcx, rax
    rcx = t182;

    // 0x180c64863: add rdi, qword ptr [rbp - 0xe0]
    rdi = v3341;

    // 0x180c6486e: add rdi, r13
    rdi = t183;

    // 0x180c64871: add rdi, r8
    rdi = v7229;

    // 0x180c6487e: add rdx, rdi
    rdx = t184;

    // 0x180c64881: and bl, r10b
    rbx = t185;

    // 0x180c64884: and bl, r9b
    rbx = t186;

    // 0x180c64887: movzx r11d, bl
    r11 = t187;

    // 0x180c64896: add rdx, rcx
    rdx = v7247;

    // 0x180c64899: mov r8, rdx
    r8 = v7295;

    // 0x180c648a0: mov rax, qword ptr [rbp - 0x108]
    rax = v3367;

    // 0x180c648a7: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3486;

    // 0x180c648ae: sub rax, rdi
    rax = t188;

    // 0x180c648b1: or r11, qword ptr [rbp - 0x18]
    r11 = v6915;

    // 0x180c648b5: mov r13, r11
    r13 = v7328;

    // 0x180c648b8: mov r10, qword ptr [rbp - 0xf8]
    r10 = v6650;

    // 0x180c648bf: or r13, r10
    r13 = v7337;

    // 0x180c648c2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5767;

    // 0x180c648c6: mov rcx, rbx
    rcx = v7346;

    // 0x180c648c9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5573;

    // 0x180c648cd: or rcx, rsi
    rcx = v7348;

    // 0x180c648d0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3273;

    // 0x180c648d7: or rcx, rdx
    rcx = v7352;

    // 0x180c648da: or rcx, r13
    rcx = t189;

    // 0x180c648dd: mov r9, qword ptr [rbp - 0x50]
    r9 = v6253;

    // 0x180c648e1: or rcx, r9
    rcx = t190;

    // 0x180c648e4: imul rcx, rax
    rcx = t191;

    // 0x180c648e8: mov r14, qword ptr [rbp - 0x100]
    r14 = v2673;

    // 0x180c648f2: add rcx, rdi
    rcx = t192;

    // 0x180c648f9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3432;

    // 0x180c64900: mov rax, qword ptr [rbp - 0x110]
    rax = v3380;

    // 0x180c64907: sub rax, r8
    rax = t193;

    // 0x180c6490a: mov rcx, rdx
    rcx = v7359;

    // 0x180c6490d: or rcx, rsi
    rcx = v7350;

    // 0x180c64914: lea rdx, [rcx + r8]
    rdx = v7420;

    // 0x180c64918: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5567;

    // 0x180c6491c: sub rsi, rdx
    rsi = t194;

    // 0x180c6491f: imul rsi, rbx
    rsi = v7449;

    // 0x180c64923: add rdx, rsi
    rdx = t195;

    // 0x180c64926: add rsi, rcx
    rsi = v7457;

    // 0x180c64929: sub rax, rsi
    rax = t196;

    // 0x180c6492c: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3354;

    // 0x180c64933: sub rcx, rsi
    rcx = t197;

    // 0x180c64936: neg rsi
    rsi = t198;

    // 0x180c64939: imul rsi, r9
    rsi = v7495;

    // 0x180c6493d: add rdx, rsi
    rdx = t199;

    // 0x180c64940: sub rax, rsi
    rax = t200;

    // 0x180c64943: sub rcx, r8
    rcx = t201;

    // 0x180c64946: sub rcx, rsi
    rcx = t202;

    // 0x180c64949: imul rax, r10
    rax = t203;

    // 0x180c6494d: add rdx, rax
    rdx = t204;

    // 0x180c64950: sub rcx, rax
    rcx = t205;

    // 0x180c64957: mov rax, rcx
    rax = v7559;

    // 0x180c64964: mov rbx, r15
    rbx = v5864;

    // 0x180c64967: xor rbx, rsi
    rbx = v7565;

    // 0x180c6496e: mov rcx, rbx
    rcx = v7576;

    // 0x180c64975: mov rdi, rbx
    rdi = v7576;

    // 0x180c6497f: add rax, rdx
    rax = v7543;

    // 0x180c64997: xor r15, rdx
    r15 = v7635;

    // 0x180c6499e: mov rcx, r15
    rcx = v7644;

    // 0x180c649a5: mov rsi, r15
    rsi = v7644;

    // 0x180c649c6: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3393;

    // 0x180c649cd: sub rsi, rcx
    rsi = t206;

    // 0x180c649da: add rdx, rsi
    rdx = t207;

    // 0x180c649dd: mov rsi, r10
    rsi = v7337;

    // 0x180c649e0: mov r15, qword ptr [rbp - 0x128]
    r15 = v2944;

    // 0x180c649e7: or rsi, r15
    rsi = v7720;

    // 0x180c649ea: mov r8, qword ptr [rbp - 0x68]
    r8 = v6194;

    // 0x180c649ee: mov rdi, r8
    rdi = v7731;

    // 0x180c649f1: mov rax, qword ptr [rbp - 0x70]
    rax = v6083;

    // 0x180c649f5: or rdi, rax
    rdi = v7735;

    // 0x180c649f8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5996;

    // 0x180c649fe: or rbx, rsi
    rbx = v7724;

    // 0x180c64a01: or rdi, rbx
    rdi = v7753;

    // 0x180c64a04: imul rdi, rdx
    rdi = t208;

    // 0x180c64a19: sub rdx, rdi
    rdx = t209;

    // 0x180c64a26: add rsi, rdx
    rsi = t210;

    // 0x180c64a29: add rdi, rcx
    rdi = t211;

    // 0x180c64a36: add rcx, rdi
    rcx = t212;

    // 0x180c64a3d: add rcx, rsi
    rcx = v7816;

    // 0x180c64a52: or rdx, r15
    rdx = v7722;

    // 0x180c64a55: mov rsi, rdx
    rsi = v7858;

    // 0x180c64a58: or rsi, r10
    rsi = v7337;

    // 0x180c64a5b: mov rbx, r11
    rbx = v7328;

    // 0x180c64a5e: or rbx, rsi
    rbx = v7867;

    // 0x180c64a61: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6253;

    // 0x180c64a65: or rbx, rcx
    rbx = t213;

    // 0x180c64a68: imul rbx, qword ptr [rbp - 0x130]
    rbx = t214;

    // 0x180c64a81: add rbx, rdi
    rbx = v7892;

    // 0x180c64a97: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3406;

    // 0x180c64a9e: mov rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x180c64aa5: sub rbx, rax
    rbx = v7948;

    // 0x180c64aa8: or r13, rdx
    r13 = v7339;

    // 0x180c64aab: imul r13, rbx
    r13 = t215;

    // 0x180c64aaf: add r13, rax
    r13 = v7967;

    // 0x180c64ab9: mov rbx, rax
    rbx = v7950;

    // 0x180c64abc: mov r15, qword ptr [rbp - 0x148]
    r15 = v3419;

    // 0x180c64aca: add rbx, r15
    rbx = v7992;

    // 0x180c64ad4: mov rbx, qword ptr [rbp - 0x140]
    rbx = v3562;

    // 0x180c64adb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3432;

    // 0x180c64ae2: add r8, rbx
    r8 = v8027;

    // 0x180c64ae5: or rsi, rcx
    rsi = t216;

    // 0x180c64ae8: mov r15, rcx
    r15 = v7883;

    // 0x180c64aeb: imul rsi, r8
    rsi = t217;

    // 0x180c64aef: sub rbx, rsi
    rbx = t218;

    // 0x180c64af2: add rbx, qword ptr [rbp - 0x38]
    rbx = v8050;

    // 0x180c64af6: add rsi, rdi
    rsi = v8046;

    // 0x180c64afd: add rsi, rbx
    rsi = v8066;

    // 0x180c64b07: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5542;

    // 0x180c64b0b: sub rax, rsi
    rax = v7950;

    // 0x180c64b0e: mov r13, r10
    r13 = v7337;

    // 0x180c64b11: or rdx, r10
    rdx = v7337;

    // 0x180c64b18: mov r8, qword ptr [rbp - 0x98]
    r8 = v4866;

    // 0x180c64b1f: sub r8, rsi
    r8 = v8120;

    // 0x180c64b22: add rsi, rdx
    rsi = v8116;

    // 0x180c64b25: sub r8, rdx
    r8 = v8122;

    // 0x180c64b2c: add r8, rsi
    r8 = v8130;

    // 0x180c64b39: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3473;

    // 0x180c64b40: sub rdi, rax
    rdi = v8162;

    // 0x180c64b48: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3460;

    // 0x180c64b4f: sbb rbx, rdx
    rbx = v8174;

    // 0x180c64b52: mov cl, byte ptr [rbp - 2]
    rcx = t219;

    // 0x180c64b55: and cl, byte ptr [rbp - 1]
    rcx = t220;

    // 0x180c64b58: and cl, byte ptr [rbp - 0x60]
    rcx = t221;

    // 0x180c64b5b: movzx esi, cl
    rsi = t222;

    // 0x180c64b6c: or rsi, rcx
    rsi = v8220;

    // 0x180c64b6f: mov rcx, rbx
    rcx = v8176;

    // 0x180c64b7a: add rsi, rax
    rsi = v8160;

    // 0x180c64ba6: mov r10, qword ptr [rbp - 0x58]
    r10 = v5573;

    // 0x180c64bb8: sub rcx, rax
    rcx = v8309;

    // 0x180c64bbb: mov r11, qword ptr [rbp - 0x10]
    r11 = v5767;

    // 0x180c64bbf: imul rcx, r11
    rcx = v8311;

    // 0x180c64bc3: add rcx, rax
    rcx = v8321;

    // 0x180c64bd3: mov r8, r13
    r8 = v8107;

    // 0x180c64bd6: imul rax, r13
    rax = t223;

    // 0x180c64bda: add rax, rcx
    rax = t224;

    // 0x180c64be7: sub rcx, rax
    rcx = t225;

    // 0x180c64bf4: add rdx, rax
    rdx = t226;

    // 0x180c64bf7: mov r13, qword ptr [rbp - 0x20]
    r13 = v7273;

    // 0x180c64bff: add rdx, rcx
    rdx = v8369;

    // 0x180c64c09: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3297;

    // 0x180c64c1e: sub rax, rcx
    rax = v8408;

    // 0x180c64c21: imul rax, r11
    rax = v8410;

    // 0x180c64c25: add rax, rcx
    rax = v8418;

    // 0x180c64c35: imul rcx, r8
    rcx = t227;

    // 0x180c64c39: add rcx, rax
    rcx = t228;

    // 0x180c64c46: sub rax, rcx
    rax = t229;

    // 0x180c64c53: add rdx, rcx
    rdx = t230;

    // 0x180c64c5a: add rdx, rax
    rdx = v8464;

    // 0x180c64c64: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3341;

    // 0x180c64c6b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5186;

    // 0x180c64c76: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3016;

    // 0x180c64c91: mov rdx, rsi
    rdx = v8497;

    // 0x180c64c94: add rdx, rax
    rdx = v8525;

    // 0x180c64c9b: mov rdi, rdx
    rdi = v8527;

    // 0x180c64cab: imul rdx, r11
    rdx = v8541;

    // 0x180c64caf: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6679;

    // 0x180c64cb3: sub rsi, rdi
    rsi = t231;

    // 0x180c64cb6: sub rsi, rdx
    rsi = t232;

    // 0x180c64cb9: mov r9, rsi
    r9 = v8563;

    // 0x180c64cc6: add rsi, r9
    rsi = t233;

    // 0x180c64cc9: sub r12, rdi
    r12 = t234;

    // 0x180c64ccc: imul rsi, r8
    rsi = t235;

    // 0x180c64cd0: sub r12, rdx
    r12 = t236;

    // 0x180c64cd3: sub r12, rsi
    r12 = t237;

    // 0x180c64ce0: add rdi, r12
    rdi = t238;

    // 0x180c64ce3: add rax, rcx
    rax = v8499;

    // 0x180c64ce9: add rax, rsi
    rax = t239;

    // 0x180c64cf6: add rcx, rax
    rcx = t240;

    // 0x180c64cfd: add rcx, rdi
    rcx = v8647;

    // 0x180c64d11: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5642;

    // 0x180c64d1e: mov rdx, rcx
    rdx = v8690;

    // 0x180c64d2e: imul rax, r11
    rax = v8682;

    // 0x180c64d58: add rax, rcx
    rax = v8739;

    // 0x180c64d5f: sub rcx, rax
    rcx = v8735;

    // 0x180c64d6c: add rdx, rcx
    rdx = v8761;

    // 0x180c64d6f: imul rdx, r11
    rdx = v8763;

    // 0x180c64d83: imul rsi, r15
    rsi = v8785;

    // 0x180c64d97: imul rdi, r8
    rdi = t241;

    // 0x180c64d9b: sub rcx, rdi
    rcx = t242;

    // 0x180c64da8: add r10, rcx
    r10 = t243;

    // 0x180c64db0: sub rcx, r10
    rcx = v8819;

    // 0x180c64dbd: add r11, rcx
    r11 = t244;

    // 0x180c64dc4: add rax, qword ptr [rbp - 0x168]
    rax = v3322;

    // 0x180c64dd1: add rax, rdi
    rax = t245;

    // 0x180c64dd4: add rax, r10
    rax = v8887;

    // 0x180c64dd7: add rax, r11
    rax = v8895;

    // 0x180c64dda: add rax, qword ptr [rbp - 0x28]
    rax = t246;

    // 0x180c64de8: add rcx, rax
    rcx = t247;

    // 0x180c64deb: mov r12, r14
    r12 = v7388;

    // 0x180c64df5: pop rbp
    rbp = v2057;

    // 0x1803ca649: mov rsp, r12
    rsp = v8929;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7401;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7605;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7828;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7906;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7971;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8006;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8078;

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
    rax = v8150;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8973;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8971;

    // 0x180185aad: mov rdx, rcx
    rdx = v8971;

    // 0x180185ab0: imul rdx, rax
    rdx = t248;

    // 0x180185ab4: mov r15, rdx
    r15 = v9123;

    // 0x180185ab7: shr r15, 0x20
    r15 = t249;

    // 0x180185abb: mov rcx, rdx
    rcx = v9123;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t250;

    // 0x180185ac2: shr r15, cl
    r15 = t251;

    // 0x180185ac5: xor r15, rdx
    r15 = t252;

    // 0x180185ac8: imul r15, rax
    r15 = t253;

    // 0x180185acc: xor r15, rbx
    r15 = t254;

    // 0x180185ad9: imul rax, r15
    rax = t255;

    // 0x180185ae4: neg rax
    rax = t256;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t257;

    // 0x180185b00: neg rax
    rax = t258;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t259;

    // 0x180185b1c: neg rax
    rax = t260;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t261;

    // 0x180185b38: neg rax
    rax = t262;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t263;

    // 0x180185b57: xor r8, rbx
    r8 = t264;

    // 0x180185b5a: xor r8, rax
    r8 = t265;

    // 0x180185b67: imul rax, r15
    rax = t266;

    // 0x180185b72: sub r9, rax
    r9 = t267;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t268;
    *(uint8_t*)0x7fff001fee4e = t269;
    *(uint8_t*)0x7fff001fee4d = t270;
    *(uint8_t*)0x7fff001fee4c = t271;
    *(uint8_t*)0x7fff001fee4b = t272;
    *(uint8_t*)0x7fff001fee4a = t273;
    *(uint8_t*)0x7fff001fee49 = t274;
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
    *(uint8_t*)0x7fff001fee7f = t275;
    *(uint8_t*)0x7fff001fee7e = t276;
    *(uint8_t*)0x7fff001fee7d = t277;
    *(uint8_t*)0x7fff001fee7c = t278;
    *(uint8_t*)0x7fff001fee7b = t279;
    *(uint8_t*)0x7fff001fee7a = t280;
    *(uint8_t*)0x7fff001fee79 = t281;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001feebf = t289;
    *(uint8_t*)0x7fff001feebe = t290;
    *(uint8_t*)0x7fff001feebd = t291;
    *(uint8_t*)0x7fff001feebc = t292;
    *(uint8_t*)0x7fff001feebb = t293;
    *(uint8_t*)0x7fff001feeba = t294;
    *(uint8_t*)0x7fff001feeb9 = t295;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t296;
    *(uint8_t*)0x7fff001feec6 = t297;
    *(uint8_t*)0x7fff001feec5 = t298;
    *(uint8_t*)0x7fff001feec4 = t299;
    *(uint8_t*)0x7fff001feec3 = t300;
    *(uint8_t*)0x7fff001feec2 = t301;
    *(uint8_t*)0x7fff001feec1 = t302;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t303;
    *(uint8_t*)0x7fff001feee6 = t304;
    *(uint8_t*)0x7fff001feee5 = t305;
    *(uint8_t*)0x7fff001feee4 = t306;
    *(uint8_t*)0x7fff001feee3 = t307;
    *(uint8_t*)0x7fff001feee2 = t308;
    *(uint8_t*)0x7fff001feee1 = t309;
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
    *(uint8_t*)0x7fff001feeff = t310;
    *(uint8_t*)0x7fff001feefe = t311;
    *(uint8_t*)0x7fff001feefd = t312;
    *(uint8_t*)0x7fff001feefc = t313;
    *(uint8_t*)0x7fff001feefb = t314;
    *(uint8_t*)0x7fff001feefa = t315;
    *(uint8_t*)0x7fff001feef9 = t316;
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
    *(uint8_t*)0x7fff001fef0f = t317;
    *(uint8_t*)0x7fff001fef0e = t318;
    *(uint8_t*)0x7fff001fef0d = t319;
    *(uint8_t*)0x7fff001fef0c = t320;
    *(uint8_t*)0x7fff001fef0b = t321;
    *(uint8_t*)0x7fff001fef0a = t322;
    *(uint8_t*)0x7fff001fef09 = t323;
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
    *(uint8_t*)0x7fff001fef37 = t324;
    *(uint8_t*)0x7fff001fef36 = t325;
    *(uint8_t*)0x7fff001fef35 = t326;
    *(uint8_t*)0x7fff001fef34 = t327;
    *(uint8_t*)0x7fff001fef33 = t328;
    *(uint8_t*)0x7fff001fef32 = t329;
    *(uint8_t*)0x7fff001fef31 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef7f = t338;
    *(uint8_t*)0x7fff001fef7e = t339;
    *(uint8_t*)0x7fff001fef7d = t340;
    *(uint8_t*)0x7fff001fef7c = t341;
    *(uint8_t*)0x7fff001fef7b = t342;
    *(uint8_t*)0x7fff001fef7a = t343;
    *(uint8_t*)0x7fff001fef79 = t344;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t345;
    *(uint8_t*)0x7fff001fefbe = t346;
    *(uint8_t*)0x7fff001fefbd = t347;
    *(uint8_t*)0x7fff001fefbc = t348;
    *(uint8_t*)0x7fff001fefbb = t349;
    *(uint8_t*)0x7fff001fefba = t350;
    *(uint8_t*)0x7fff001fefb9 = t351;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b18a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801313ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801313d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801313ea: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1801313fc: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x180131411: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x180c63aac: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c63ae9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb45509125e120577;

    // 0x180c63aec: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180c63afc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb45509125e120578;

    // 0x180c63b05: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2882;

    // 0x180c63b15: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x656d22701b0cc84;

    // 0x180c63b1b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2914;

    // 0x180c63b2b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x656d22701b0cc83;

    // 0x180c63b34: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2944;

    // 0x180c63bbc: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x5d;
    *(uint8_t*)0x7fff001fed4e = 0xc1;
    *(uint8_t*)0x7fff001fed4d = 0xb2;
    *(uint8_t*)0x7fff001fed4c = 0x44;
    *(uint8_t*)0x7fff001fed4b = 0x33;
    *(uint8_t*)0x7fff001fed4a = 0xa8;
    *(uint8_t*)0x7fff001fed49 = 0x74;
    *(uint64_t*)0x7fff001fed48 = v3016;

    // 0x180c63be5: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3072;

    // 0x180c63c3e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x151c6562b4f916a8;

    // 0x180c63c4e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3273;

    // 0x180c63c6d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x52;
    *(uint8_t*)0x7fff001fecd6 = 0x89;
    *(uint8_t*)0x7fff001fecd5 = 0xc0;
    *(uint8_t*)0x7fff001fecd4 = 0x4d;
    *(uint8_t*)0x7fff001fecd3 = 0xcb;
    *(uint8_t*)0x7fff001fecd2 = 0x6a;
    *(uint8_t*)0x7fff001fecd1 = 0x78;
    *(uint64_t*)0x7fff001fecd0 = v3297;

    // 0x180c63c87: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v3322;

    // 0x180c63c92: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x8;
    *(uint8_t*)0x7fff001fed56 = 0xdd;
    *(uint8_t*)0x7fff001fed55 = 0x37;
    *(uint8_t*)0x7fff001fed54 = 0x9;
    *(uint8_t*)0x7fff001fed53 = 0xee;
    *(uint8_t*)0x7fff001fed52 = 0xc;
    *(uint8_t*)0x7fff001fed51 = 0x2b;
    *(uint64_t*)0x7fff001fed50 = v3341;

    // 0x180c63c9e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t352;
    *(uint8_t*)0x7fff001fed1e = t353;
    *(uint8_t*)0x7fff001fed1d = t354;
    *(uint8_t*)0x7fff001fed1c = t355;
    *(uint8_t*)0x7fff001fed1b = t356;
    *(uint8_t*)0x7fff001fed1a = t357;
    *(uint8_t*)0x7fff001fed19 = t358;
    *(uint64_t*)0x7fff001fed18 = v3354;

    // 0x180c63caa: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t359;
    *(uint8_t*)0x7fff001fed2e = t360;
    *(uint8_t*)0x7fff001fed2d = t361;
    *(uint8_t*)0x7fff001fed2c = t362;
    *(uint8_t*)0x7fff001fed2b = t363;
    *(uint8_t*)0x7fff001fed2a = t364;
    *(uint8_t*)0x7fff001fed29 = t365;
    *(uint64_t*)0x7fff001fed28 = v3367;

    // 0x180c63cb6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t366;
    *(uint8_t*)0x7fff001fed26 = t367;
    *(uint8_t*)0x7fff001fed25 = t368;
    *(uint8_t*)0x7fff001fed24 = t369;
    *(uint8_t*)0x7fff001fed23 = t370;
    *(uint8_t*)0x7fff001fed22 = t371;
    *(uint8_t*)0x7fff001fed21 = t372;
    *(uint64_t*)0x7fff001fed20 = v3380;

    // 0x180c63cc5: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t373;
    *(uint8_t*)0x7fff001fed16 = t374;
    *(uint8_t*)0x7fff001fed15 = t375;
    *(uint8_t*)0x7fff001fed14 = t376;
    *(uint8_t*)0x7fff001fed13 = t377;
    *(uint8_t*)0x7fff001fed12 = t378;
    *(uint8_t*)0x7fff001fed11 = t379;
    *(uint64_t*)0x7fff001fed10 = v3393;

    // 0x180c63cd4: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t380;
    *(uint8_t*)0x7fff001fed5e = t381;
    *(uint8_t*)0x7fff001fed5d = t382;
    *(uint8_t*)0x7fff001fed5c = t383;
    *(uint8_t*)0x7fff001fed5b = t384;
    *(uint8_t*)0x7fff001fed5a = t385;
    *(uint8_t*)0x7fff001fed59 = t386;
    *(uint64_t*)0x7fff001fed58 = v3406;

    // 0x180c63ce3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v3419;

    // 0x180c63cf2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t387;
    *(uint8_t*)0x7fff001fed86 = t388;
    *(uint8_t*)0x7fff001fed85 = t389;
    *(uint8_t*)0x7fff001fed84 = t390;
    *(uint8_t*)0x7fff001fed83 = t391;
    *(uint8_t*)0x7fff001fed82 = t392;
    *(uint8_t*)0x7fff001fed81 = t393;
    *(uint64_t*)0x7fff001fed80 = v3432;

    // 0x180c63d01: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t394;
    *(uint8_t*)0x7fff001fedb6 = t395;
    *(uint8_t*)0x7fff001fedb5 = t396;
    *(uint8_t*)0x7fff001fedb4 = t397;
    *(uint8_t*)0x7fff001fedb3 = t398;
    *(uint8_t*)0x7fff001fedb2 = t399;
    *(uint8_t*)0x7fff001fedb1 = t400;
    *(uint64_t*)0x7fff001fedb0 = v3445;

    // 0x180c63d15: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3460;

    // 0x180c63d24: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3473;

    // 0x180c63d33: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x25;
    *(uint8_t*)0x7fff001fed96 = 0x37;
    *(uint8_t*)0x7fff001fed95 = 0x84;
    *(uint8_t*)0x7fff001fed94 = 0x81;
    *(uint8_t*)0x7fff001fed93 = 0xbf;
    *(uint8_t*)0x7fff001fed92 = 0xd5;
    *(uint8_t*)0x7fff001fed91 = 0xa;
    *(uint64_t*)0x7fff001fed90 = v3486;

    // 0x180c63d3f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3499;

    // 0x180c63d4e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x180c63d55: mov qword ptr [rax + r13], r13
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2831;

    // 0x180c63d69: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x3;
    *(uint8_t*)0x7fff001fecfe = 0x7f;
    *(uint8_t*)0x7fff001fecfd = 0x65;
    *(uint8_t*)0x7fff001fecfc = 0xfb;
    *(uint8_t*)0x7fff001fecfb = 0x89;
    *(uint8_t*)0x7fff001fecfa = 0x9b;
    *(uint8_t*)0x7fff001fecf9 = 0x7b;
    *(uint64_t*)0x7fff001fecf8 = v3542;

    // 0x180c63d7d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3562;

    // 0x180c63d87: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t401;
    *(uint8_t*)0x7fff001fed06 = t402;
    *(uint8_t*)0x7fff001fed05 = t403;
    *(uint8_t*)0x7fff001fed04 = t404;
    *(uint8_t*)0x7fff001fed03 = t405;
    *(uint8_t*)0x7fff001fed02 = t406;
    *(uint8_t*)0x7fff001fed01 = t407;
    *(uint64_t*)0x7fff001fed00 = v3581;

    // 0x180c63da9: cmp rcx, rax
    *(bytes<0>*)<sym> = v3613;

    // 0x180c63dc4: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x36;
    *(uint8_t*)0x7fff001fedee = 0x4c;
    *(uint8_t*)0x7fff001feded = 0x88;
    *(uint8_t*)0x7fff001fedec = 0x7e;
    *(uint8_t*)0x7fff001fedeb = 0x23;
    *(uint8_t*)0x7fff001fedea = 0x4;
    *(uint8_t*)0x7fff001fede9 = 0x69;
    *(uint64_t*)0x7fff001fede8 = v2835;

    // 0x180c63dd1: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t408;
    *(uint8_t*)0x7fff001fede6 = t409;
    *(uint8_t*)0x7fff001fede5 = t410;
    *(uint8_t*)0x7fff001fede4 = t411;
    *(uint8_t*)0x7fff001fede3 = t412;
    *(uint8_t*)0x7fff001fede2 = t413;
    *(uint8_t*)0x7fff001fede1 = t414;
    *(uint64_t*)0x7fff001fede0 = v3681;

    // 0x180c63de5: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3174;

    // 0x180c63df6: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t415;
    *(uint8_t*)0x7fff001fee06 = t416;
    *(uint8_t*)0x7fff001fee05 = t417;
    *(uint8_t*)0x7fff001fee04 = t418;
    *(uint8_t*)0x7fff001fee03 = t419;
    *(uint8_t*)0x7fff001fee02 = t420;
    *(uint8_t*)0x7fff001fee01 = t421;
    *(uint64_t*)0x7fff001fee00 = v3741;

    // 0x180c63e0a: mov eax, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x180c63e0c: and eax, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x180c63e0f: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = t424;
    *(uint8_t*)0x7fff001fedca = t425;
    *(uint8_t*)0x7fff001fedc9 = t426;
    *(uint32_t*)0x7fff001fedc8 = v3779;

    // 0x180c63e17: lea r14d, [rsi + rax]
    *(bytes<0>*)<sym> = t427;

    // 0x180c63e1b: and r14d, r10d
    *(bytes<0>*)<sym> = t428;

    // 0x180c63e1e: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x180c63e2f: mov ecx, edx
    *(bytes<0>*)<sym> = t429;

    // 0x180c63e31: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t430;
    *(uint8_t*)0x7fff001fee16 = t431;
    *(uint8_t*)0x7fff001fee15 = t432;
    *(uint8_t*)0x7fff001fee14 = t433;
    *(uint8_t*)0x7fff001fee13 = t434;
    *(uint8_t*)0x7fff001fee12 = t435;
    *(uint8_t*)0x7fff001fee11 = t436;
    *(uint64_t*)0x7fff001fee10 = v3822;

    // 0x180c63e35: and ecx, r10d
    *(bytes<0>*)<sym> = t437;

    // 0x180c63e38: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = t438;
    *(uint8_t*)0x7fff001fed9a = t439;
    *(uint8_t*)0x7fff001fed99 = t440;
    *(uint32_t*)0x7fff001fed98 = v3843;

    // 0x180c63e40: cmp r14d, eax
    *(bytes<0>*)<sym> = t441;

    // 0x180c63e46: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t442;

    // 0x180c63e49: lea r11d, [rax + r10]
    *(bytes<0>*)<sym> = t443;

    // 0x180c63e5d: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t444;
    *(uint8_t*)0x7fff001fedfe = t445;
    *(uint8_t*)0x7fff001fedfd = t446;
    *(uint8_t*)0x7fff001fedfc = t447;
    *(uint8_t*)0x7fff001fedfb = t448;
    *(uint8_t*)0x7fff001fedfa = t449;
    *(uint8_t*)0x7fff001fedf9 = t450;
    *(uint64_t*)0x7fff001fedf8 = v3820;

    // 0x180c63e65: mov edx, r12d
    *(bytes<0>*)<sym> = t451;

    // 0x180c63e68: and edx, r10d
    *(bytes<0>*)<sym> = t452;

    // 0x180c63e6b: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = t453;
    *(uint8_t*)0x7fff001fee0a = t454;
    *(uint8_t*)0x7fff001fee09 = t455;
    *(uint32_t*)0x7fff001fee08 = v3922;

    // 0x180c63e71: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t456;

    // 0x180c63e7a: mov r15d, r8d
    *(bytes<0>*)<sym> = t457;

    // 0x180c63e7d: and r15d, ecx
    *(bytes<0>*)<sym> = t458;

    // 0x180c63e80: not r11d
    *(bytes<0>*)<sym> = t459;

    // 0x180c63e86: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t460;

    // 0x180c63e91: or r15d, r13d
    *(bytes<0>*)<sym> = t461;

    // 0x180c63e94: add r15d, r12d
    *(bytes<0>*)<sym> = t462;

    // 0x180c63e97: lea eax, [r15 + r10]
    *(bytes<0>*)<sym> = t463;

    // 0x180c63ebf: xor r11d, edi
    *(bytes<0>*)<sym> = t464;

    // 0x180c63ec2: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t465;

    // 0x180c63ecf: not eax
    *(bytes<0>*)<sym> = t466;

    // 0x180c63ed1: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t467;

    // 0x180c63ede: movzx eax, al
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x180c63f0a: mov dword ptr [rbp - 0x88], ecx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180c63f26: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180c63f29: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x10;

    // 0x180c63f4b: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x180c63f4e: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c63f57: mov qword ptr [rbx + r9], rdx
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v4168;

    // 0x180c63f7b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4322;

    // 0x180c63f7f: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c63f92: mov qword ptr [rbx + rdi], rdx
    *(uint8_t*)0xffffffffffffffcf = 0x0;
    *(uint8_t*)0xffffffffffffffce = 0x0;
    *(uint8_t*)0xffffffffffffffcd = 0x0;
    *(uint8_t*)0xffffffffffffffcc = 0x0;
    *(uint8_t*)0xffffffffffffffcb = 0x0;
    *(uint8_t*)0xffffffffffffffca = 0x0;
    *(uint8_t*)0xffffffffffffffc9 = 0x0;
    *(uint64_t*)0xffffffffffffffc8 = v4168;

    // 0x180c63fbc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t470;
    *(uint8_t*)0x7fff001fedc6 = t471;
    *(uint8_t*)0x7fff001fedc5 = t472;
    *(uint8_t*)0x7fff001fedc4 = t473;
    *(uint8_t*)0x7fff001fedc3 = t474;
    *(uint8_t*)0x7fff001fedc2 = t475;
    *(uint8_t*)0x7fff001fedc1 = t476;
    *(uint64_t*)0x7fff001fedc0 = v4406;

    // 0x180c63fee: lea eax, [rdi + 0x1fffc0]
    *(bytes<0>*)<sym> = t477;

    // 0x180c63ff4: and eax, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x180c63ffa: cmp dword ptr [rbp - 0x68], eax
    *(bytes<0>*)<sym> = t479;

    // 0x180c64005: add esi, r10d
    *(bytes<0>*)<sym> = t480;

    // 0x180c64008: add esi, r9d
    *(bytes<0>*)<sym> = t481;

    // 0x180c64014: and edx, r10d
    *(bytes<0>*)<sym> = t482;

    // 0x180c64017: cmp dword ptr [rbp - 0x98], edx
    *(bytes<0>*)<sym> = t483;

    // 0x180c64023: movzx edx, r9b
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x180c64027: add r12d, r10d
    *(bytes<0>*)<sym> = t486;

    // 0x180c6402a: add r12d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x180c64044: and r9d, r10d
    *(bytes<0>*)<sym> = t488;

    // 0x180c64047: cmp dword ptr [rbp - 0x28], r9d
    *(bytes<0>*)<sym> = t489;

    // 0x180c64065: movzx ecx, dl
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x180c6408b: cmp r14d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c640a2: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c640c0: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c640de: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t492;
    *(uint8_t*)0x7fff001fee06 = t493;
    *(uint8_t*)0x7fff001fee05 = t494;
    *(uint8_t*)0x7fff001fee04 = t495;
    *(uint8_t*)0x7fff001fee03 = t496;
    *(uint8_t*)0x7fff001fee02 = t497;
    *(uint8_t*)0x7fff001fee01 = t498;
    *(uint64_t*)0x7fff001fee00 = v4462;

    // 0x180c640ec: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4866;

    // 0x180c64104: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4895;

    // 0x180c64147: cmp eax, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180c6415e: cmp ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c64172: cmp dword ptr [rbp - 8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c641ea: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0xe2;
    *(uint8_t*)0x7fff001feda6 = 0xe8;
    *(uint8_t*)0x7fff001feda5 = 0x40;
    *(uint8_t*)0x7fff001feda4 = 0x2a;
    *(uint8_t*)0x7fff001feda3 = 0x48;
    *(uint8_t*)0x7fff001feda2 = 0x5c;
    *(uint8_t*)0x7fff001feda1 = 0x12;
    *(uint64_t*)0x7fff001feda0 = v5186;

    // 0x180c6430d: mov qword ptr [r14 + rcx], rsi
    *(uint8_t*)0xffffffffffffffc7 = 0x0;
    *(uint8_t*)0xffffffffffffffc6 = 0x0;
    *(uint8_t*)0xffffffffffffffc5 = 0x0;
    *(uint8_t*)0xffffffffffffffc4 = 0x0;
    *(uint8_t*)0xffffffffffffffc3 = 0x0;
    *(uint8_t*)0xffffffffffffffc2 = 0x0;
    *(uint8_t*)0xffffffffffffffc1 = 0x0;
    *(uint64_t*)0xffffffffffffffc0 = v5499;

    // 0x180c64325: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4e1653065e6a5071;

    // 0x180c6433d: movups xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x180c64357: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5573;

    // 0x180c64387: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x2d;
    *(uint8_t*)0x7fff001fedae = 0x46;
    *(uint8_t*)0x7fff001fedad = 0xce;
    *(uint8_t*)0x7fff001fedac = 0xa2;
    *(uint8_t*)0x7fff001fedab = 0xba;
    *(uint8_t*)0x7fff001fedaa = 0x47;
    *(uint8_t*)0x7fff001feda9 = 0x8e;
    *(uint64_t*)0x7fff001feda8 = v5642;

    // 0x180c643bb: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5542;

    // 0x180c643c5: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5567;

    // 0x180c643de: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5767;

    // 0x180c64401: cmp rax, rcx
    *(bytes<0>*)<sym> = v5743;

    // 0x180c64408: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180c64487: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5996;

    // 0x180c644ce: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6083;

    // 0x180c6451a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c64521: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6194;

    // 0x180c6455a: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6253;

    // 0x180c6466e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t499;

    // 0x180c6469d: movzx eax, al
    *(bytes<0>*)<sym> = t500;
    *(bytes<0>*)<sym> = t501;

    // 0x180c646a0: and r10d, eax
    *(bytes<0>*)<sym> = t502;

    // 0x180c646a3: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t503;
    *(uint8_t*)0x7fff001fed3e = t504;
    *(uint8_t*)0x7fff001fed3d = t505;
    *(uint8_t*)0x7fff001fed3c = t506;
    *(uint8_t*)0x7fff001fed3b = t507;
    *(uint8_t*)0x7fff001fed3a = t508;
    *(uint8_t*)0x7fff001fed39 = t509;
    *(uint64_t*)0x7fff001fed38 = v6650;

    // 0x180c646b4: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t510;
    *(uint8_t*)0x7fff001fedb6 = t511;
    *(uint8_t*)0x7fff001fedb5 = t512;
    *(uint8_t*)0x7fff001fedb4 = t513;
    *(uint8_t*)0x7fff001fedb3 = t514;
    *(uint8_t*)0x7fff001fedb2 = t515;
    *(uint8_t*)0x7fff001fedb1 = t516;
    *(uint64_t*)0x7fff001fedb0 = v6679;

    // 0x180c646be: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0xd9;
    *(uint8_t*)0x7fff001fed46 = 0xf;
    *(uint8_t*)0x7fff001fed45 = 0xd5;
    *(uint8_t*)0x7fff001fed44 = 0x59;
    *(uint8_t*)0x7fff001fed43 = 0xf8;
    *(uint8_t*)0x7fff001fed42 = 0x99;
    *(uint8_t*)0x7fff001fed41 = 0x33;
    *(uint64_t*)0x7fff001fed40 = v5799;

    // 0x180c646c8: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v6506;

    // 0x180c646e4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6759;

    // 0x180c6476a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6915;

    // 0x180c6477f: cmp rax, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x180c647c3: cmp r9, rax
    *(bytes<0>*)<sym> = t518;

    // 0x180c647c9: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t519;
    *(uint8_t*)0x7fff001fee2e = t519;

    // 0x180c64805: cmp r9, rax
    *(bytes<0>*)<sym> = t520;

    // 0x180c6480c: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t521;
    *(uint8_t*)0x7fff001fee2f = t521;

    // 0x180c64887: movzx r11d, bl
    *(bytes<0>*)<sym> = t522;
    *(bytes<0>*)<sym> = t523;

    // 0x180c6488e: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7273;

    // 0x180c6489c: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t524;
    *(uint8_t*)0x7fff001fee0e = t525;
    *(uint8_t*)0x7fff001fee0d = t526;
    *(uint8_t*)0x7fff001fee0c = t527;
    *(uint8_t*)0x7fff001fee0b = t528;
    *(uint8_t*)0x7fff001fee0a = t529;
    *(uint8_t*)0x7fff001fee09 = t530;
    *(uint64_t*)0x7fff001fee08 = v7295;

    // 0x180c648ef: mov qword ptr [r14], r8
    *(uint8_t*)0x7fff001fee47 = t531;
    *(uint8_t*)0x7fff001fee46 = t532;
    *(uint8_t*)0x7fff001fee45 = t533;
    *(uint8_t*)0x7fff001fee44 = t534;
    *(uint8_t*)0x7fff001fee43 = t535;
    *(uint8_t*)0x7fff001fee42 = t536;
    *(uint8_t*)0x7fff001fee41 = t537;
    *(uint64_t*)0x7fff001fee40 = v7303;

    // 0x180c648f5: mov qword ptr [r14 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t538;
    *(uint8_t*)0x7fff001fee7e = t539;
    *(uint8_t*)0x7fff001fee7d = t540;
    *(uint8_t*)0x7fff001fee7c = t541;
    *(uint8_t*)0x7fff001fee7b = t542;
    *(uint8_t*)0x7fff001fee7a = t543;
    *(uint8_t*)0x7fff001fee79 = t544;
    *(uint64_t*)0x7fff001fee78 = v7401;

    // 0x180c64982: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t545;
    *(uint8_t*)0x7fff001feebe = t546;
    *(uint8_t*)0x7fff001feebd = t547;
    *(uint8_t*)0x7fff001feebc = t548;
    *(uint8_t*)0x7fff001feebb = t549;
    *(uint8_t*)0x7fff001feeba = t550;
    *(uint8_t*)0x7fff001feeb9 = t551;
    *(uint64_t*)0x7fff001feeb8 = v7605;

    // 0x180c64a40: mov qword ptr [r14 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t552;
    *(uint8_t*)0x7fff001feec6 = t553;
    *(uint8_t*)0x7fff001feec5 = t554;
    *(uint8_t*)0x7fff001feec4 = t555;
    *(uint8_t*)0x7fff001feec3 = t556;
    *(uint8_t*)0x7fff001feec2 = t557;
    *(uint8_t*)0x7fff001feec1 = t558;
    *(uint64_t*)0x7fff001feec0 = v7828;

    // 0x180c64a84: mov qword ptr [r14 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t559;
    *(uint8_t*)0x7fff001feefe = t560;
    *(uint8_t*)0x7fff001feefd = t561;
    *(uint8_t*)0x7fff001feefc = t562;
    *(uint8_t*)0x7fff001feefb = t563;
    *(uint8_t*)0x7fff001feefa = t564;
    *(uint8_t*)0x7fff001feef9 = t565;
    *(uint64_t*)0x7fff001feef8 = v7906;

    // 0x180c64ab2: mov qword ptr [r14 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t566;
    *(uint8_t*)0x7fff001fef36 = t567;
    *(uint8_t*)0x7fff001fef35 = t568;
    *(uint8_t*)0x7fff001fef34 = t569;
    *(uint8_t*)0x7fff001fef33 = t570;
    *(uint8_t*)0x7fff001fef32 = t571;
    *(uint8_t*)0x7fff001fef31 = t572;
    *(uint64_t*)0x7fff001fef30 = v7971;

    // 0x180c64acd: mov qword ptr [r14 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8006;

    // 0x180c64b00: mov qword ptr [r14 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t573;
    *(uint8_t*)0x7fff001fef66 = t574;
    *(uint8_t*)0x7fff001fef65 = t575;
    *(uint8_t*)0x7fff001fef64 = t576;
    *(uint8_t*)0x7fff001fef63 = t577;
    *(uint8_t*)0x7fff001fef62 = t578;
    *(uint8_t*)0x7fff001fef61 = t579;
    *(uint64_t*)0x7fff001fef60 = v8078;

    // 0x180c64b5b: movzx esi, cl
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x180c64b80: mov qword ptr [r14 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8150;

    // 0x180c64b87: mov qword ptr [r14 + 0x188], rcx
    *(uint64_t*)0x7fff001fefc8 = v8252;

    // 0x180c64b8e: mov qword ptr [r14 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8244;

    // 0x180c64c02: mov qword ptr [r14 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t582;
    *(uint8_t*)0x7fff001fefde = t583;
    *(uint8_t*)0x7fff001fefdd = t584;
    *(uint8_t*)0x7fff001fefdc = t585;
    *(uint8_t*)0x7fff001fefdb = t586;
    *(uint8_t*)0x7fff001fefda = t587;
    *(uint8_t*)0x7fff001fefd9 = t588;
    *(uint64_t*)0x7fff001fefd8 = v8383;

    // 0x180c64c5d: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t589;
    *(uint8_t*)0x7fff001fefe6 = t590;
    *(uint8_t*)0x7fff001fefe5 = t591;
    *(uint8_t*)0x7fff001fefe4 = t592;
    *(uint8_t*)0x7fff001fefe3 = t593;
    *(uint8_t*)0x7fff001fefe2 = t594;
    *(uint8_t*)0x7fff001fefe1 = t595;
    *(uint64_t*)0x7fff001fefe0 = v8476;

    // 0x180c64d00: mov qword ptr [r14 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t596;
    *(uint8_t*)0x7fff001fefee = t597;
    *(uint8_t*)0x7fff001fefed = t598;
    *(uint8_t*)0x7fff001fefec = t599;
    *(uint8_t*)0x7fff001fefeb = t600;
    *(uint8_t*)0x7fff001fefea = t601;
    *(uint8_t*)0x7fff001fefe9 = t602;
    *(uint64_t*)0x7fff001fefe8 = v8659;

    // 0x180c64d35: mov qword ptr [r14 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8714;

    // 0x1803ca64c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1803ca651;

    // 0x1803ca659: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1803ca65e;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t603;
    *(uint8_t*)0x7fff001feff6 = t604;
    *(uint8_t*)0x7fff001feff5 = t605;
    *(uint8_t*)0x7fff001feff4 = t606;
    *(uint8_t*)0x7fff001feff3 = t607;
    *(uint8_t*)0x7fff001feff2 = t608;
    *(uint8_t*)0x7fff001feff1 = t609;
    *(uint64_t*)0x7fff001feff0 = v8979;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t610;
    *(uint8_t*)0x7fff001fefee = t611;
    *(uint8_t*)0x7fff001fefed = t612;
    *(uint8_t*)0x7fff001fefec = t613;
    *(uint8_t*)0x7fff001fefeb = t614;
    *(uint8_t*)0x7fff001fefea = t615;
    *(uint8_t*)0x7fff001fefe9 = t616;
    *(uint64_t*)0x7fff001fefe8 = v8983;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8993;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t617;
    *(uint8_t*)0x7fff001fefde = t618;
    *(uint8_t*)0x7fff001fefdd = t619;
    *(uint8_t*)0x7fff001fefdc = t620;
    *(uint8_t*)0x7fff001fefdb = t621;
    *(uint8_t*)0x7fff001fefda = t622;
    *(uint8_t*)0x7fff001fefd9 = t623;
    *(uint64_t*)0x7fff001fefd8 = v8999;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t624;
    *(uint8_t*)0x7fff001fefd6 = t625;
    *(uint8_t*)0x7fff001fefd5 = t626;
    *(uint8_t*)0x7fff001fefd4 = t627;
    *(uint8_t*)0x7fff001fefd3 = t628;
    *(uint8_t*)0x7fff001fefd2 = t629;
    *(uint8_t*)0x7fff001fefd1 = t630;
    *(uint64_t*)0x7fff001fefd0 = v8957;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t631;
    *(uint8_t*)0x7fff001fefce = t632;
    *(uint8_t*)0x7fff001fefcd = t633;
    *(uint8_t*)0x7fff001fefcc = t634;
    *(uint8_t*)0x7fff001fefcb = t635;
    *(uint8_t*)0x7fff001fefca = t636;
    *(uint8_t*)0x7fff001fefc9 = t637;
    *(uint64_t*)0x7fff001fefc8 = v8991;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;
```
