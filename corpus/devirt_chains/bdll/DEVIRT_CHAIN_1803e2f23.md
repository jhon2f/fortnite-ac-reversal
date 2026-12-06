# Devirtualized pseudocode — chain bdll_1803e2f23

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e2f23` |
| seed | `0x44c3f53a8c727a02` |
| insns_emulated | `3042` |
| expected_insns | `1125` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803a179e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2708 |
| raw mem_writes | 2821 |
| stmts after lifting | 5529 |
| constant-only writes before fold | 3328 |
| constant-only writes after fold  | 3328 |
| byte-stores coalesced | 295 |
| stmts killed by DCE | 2593 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4037)
    t2 = (v6326 ^ v6322)
    t3 = (v6328 * v6322)
    t4 = (v6339 >> 0x3c)
    t5 = (v6348 >> 0x20)
    t6 = (v6350 >> (zext<64>(extract<7:0>(v6341)) & 0x3f))
    t7 = (v6357 ^ v6335)
    t8 = (v6373 ^ v6371)
    t9 = (v6375 * v6371)
   t10 = (v6386 >> 0x3c)
   t11 = (v6395 >> 0x20)
   t12 = (v6397 >> (zext<64>(extract<7:0>(v6388)) & 0x3f))
   t13 = (v6364 * v6322)
   t14 = (v6404 ^ v6382)
   t15 = (v6415 * v6371)
   t16 = (v6422 ^ v6411)
   t17 = (v6435 ^ v6433)
   t18 = (v6437 * v6433)
   t19 = (v6448 >> 0x3c)
   t20 = (v6457 >> 0x20)
   t21 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
   t22 = (v6473 ^ v6426)
   t23 = (v6466 ^ v6444)
   t24 = (v6482 * v6433)
   t25 = (v6489 ^ v6411)
   t26 = (v6500 ^ v6493)
   t27 = (v6502 | v6475)
   t28 = (v6518 ^ v6516)
   t29 = (v6520 * v6516)
   t30 = (v6531 >> 0x3c)
   t31 = (v6540 >> 0x20)
   t32 = (v6542 >> (zext<64>(extract<7:0>(v6533)) & 0x3f))
   t33 = (v6549 ^ v6527)
   t34 = (v6556 * v6516)
   t35 = (v6563 ^ v6411)
   t36 = (v6574 ^ v6567)
   t37 = (v6576 | v6509)
   t38 = concat(0x0, ((v6614 == 1) ? 0x1 : 0x0))
   t39 = (v6324 ^ v6618)
   t40 = (v6620 * v6618)
   t41 = (v6631 >> 0x3c)
   t42 = (v6640 >> 0x20)
   t43 = (v6642 >> (zext<64>(extract<7:0>(v6633)) & 0x3f))
   t44 = (v6649 ^ v6627)
   t45 = (v6663 * v6618)
   t46 = (v6670 ^ v6411)
   t47 = (v6674 - v5707)
   t48 = (v6681 - v5776)
   t49 = (v6689 - v6039)
   t50 = (v6721 + v6713)
   t51 = (v6809 - v6811)
   t52 = (v6813 + v6800)
   t53 = (v6829 + v6821)
   t54 = (v6890 - v6811)
   t55 = (v6892 + v6881)
   t56 = (v6920 + v6912)
   t57 = (v6951 + v6936)
   t58 = -(v6936)
   t59 = (v7000 + v6953)
   t60 = (v7094 - v7087)
   t61 = (v7087 + v7108)
   t62 = (v7114 - v7112)
   t63 = (v7124 - v7112)
   t64 = (v7152 - v7148)
   t65 = (v7096 - v7108)
   t66 = (v7184 + v7108)
   t67 = (v7176 - v7209)
   t68 = (v7224 - v7148)
   t69 = (v7192 + v7148)
   t70 = (v7240 + v7209)
   t71 = (v7270 ^ v4090)
   t72 = (v7272 - v7290)
   t73 = (v7290 + v7302)
   t74 = (v7308 - v7306)
   t75 = (v7322 - v7306)
   t76 = (v7351 + v7343)
   t77 = (v7367 - v7363)
   t78 = (v7292 - v7302)
   t79 = (v7399 + v7302)
   t80 = (v7391 - v7417)
   t81 = (v7421 - v7363)
   t82 = (v7407 + v7363)
   t83 = (v7437 + v7417)
   t84 = (v7478 ^ v7268)
   t85 = (v7486 - v7493)
   t86 = -(v7493)
   t87 = (v7493 + v7531)
   t88 = -(v7531)
   t89 = (v7555 + v7539)
   t90 = -(v7693)
   t91 = (v7693 + v7703)
   t92 = (v7687 - v7707)
   t93 = (v7725 + v7715)
   t94 = (v7723 + v7735)
   t95 = (v7735 + v7703)
   t96 = -(v7747)
   t97 = (v7898 - v7900)
   t98 = concat(extract<63:8>(v7787), 0x1)
   t99 = (v8628 + v8624)
  t100 = (v8624 + v7559)
  t101 = zext<?>(v8985)
  t102 = zext<?>(v8988)
  t103 = zext<?>(v9000)
  t104 = zext<?>(v9003)
  t105 = zext<?>(v9011)
  t106 = zext<?>(v9020)
  t107 = zext<?>(v9029)
  t108 = zext<?>(v9037)
  t109 = zext<?>(v9046)
  t110 = zext<?>(v9049)
  t111 = zext<?>(v9058)
  t112 = (v9066 >> 0x1e)
  t113 = zext<?>(v9075)
  t114 = zext<?>(v9078)
  t115 = (v9086 >> 0x1d)
  t116 = zext<?>(v9106)
  t117 = concat(0x0, (((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v9139)
  t119 = zext<?>(v9298)
  t120 = zext<?>(v9307)
  t121 = (v9308 << 0x1e)
  t122 = (v9059 | v9318)
  t123 = zext<?>(v9332)
  t124 = zext<?>(v9340)
  t125 = (v9350 >> 0x3c)
  t126 = (v9348 >> 0x3b)
  t127 = concat(extract<63:8>(v9359), (extract<7:0>(v9359) & 0x6))
  t128 = zext<?>(v9373)
  t129 = zext<?>(v9381)
  t130 = concat(extract<63:8>(v9382), ((v9395 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, ((((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0) & ((v9395 == 1) ? 0x1 : 0x0)))
  t132 = concat(extract<63:8>(v9333), (((~(v9408) & ~(v9412)) == 1) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v9333), ((((~(v9408) & ~(v9412)) == 1) ? 0x1 : 0x0) | ((((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0) & ((v9395 == 1) ? 0x1 : 0x0))))
  t134 = concat(extract<63:8>(v9333), (((((~(v9408) & ~(v9412)) == 1) ? 0x1 : 0x0) | ((((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0) & ((v9395 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9359) & 0x6)))
  t135 = concat(extract<63:8>(v9352), (extract<7:0>(v9352) + zext<?>(v9432)))
  t136 = (v9457 & v9325)
  t137 = concat(extract<63:8>(v9352), ((extract<7:0>(v9352) + zext<?>(v9432)) - (((((~(v9408) & ~(v9412)) == 1) ? 0x1 : 0x0) | ((((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0) & ((v9395 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9359) & 0x6))))
  t138 = concat(extract<63:8>(v9352), (((extract<7:0>(v9352) + zext<?>(v9432)) - (((((~(v9408) & ~(v9412)) == 1) ? 0x1 : 0x0) | ((((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0) & ((v9395 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9359) & 0x6))) + 0x3))
  t139 = zext<?>(v9483)
  t140 = (v9484 << 0x3c)
  t141 = (v9459 | v9486)
  t142 = (v9511 - v9513)
  t143 = (v9523 + v9515)
  t144 = zext<?>(v10469)
  t145 = (v11122 ^ v11120)
  t146 = (v11124 * v11120)
  t147 = (v11135 >> 0x3c)
  t148 = (v11144 >> 0x20)
  t149 = (v11146 >> (zext<64>(extract<7:0>(v11137)) & 0x3f))
  t150 = (v10470 ^ v11160)
  t151 = (v11164 * v11160)
  t152 = (v11175 >> 0x3c)
  t153 = (v11184 >> 0x20)
  t154 = (v11186 >> (zext<64>(extract<7:0>(v11177)) & 0x3f))
  t155 = (v11153 ^ v11131)
  t156 = (v11200 * v11120)
  t157 = (v11193 ^ v11171)
  t158 = (v11211 * v11160)
  t159 = (v11207 ^ v11218)
  t160 = (v11229 ^ v11222)
  t161 = (v11242 ^ v11238)
  t162 = (v11244 * v11238)
  t163 = (v11255 >> 0x3c)
  t164 = (v11264 >> 0x20)
  t165 = (v11266 >> (zext<64>(extract<7:0>(v11257)) & 0x3f))
  t166 = (v11273 ^ v11251)
  t167 = (v11280 * v11238)
  t168 = (v11287 ^ v11218)
  t169 = (v11298 ^ v11291)
  t170 = (v11300 | v11231)
  t171 = concat(0x0, ((v11338 == 1) ? 0x1 : 0x0))
  t172 = (v11344 ^ v11342)
  t173 = (v11359 * v11342)
  t174 = (v11370 >> 0x3c)
  t175 = (v11379 >> 0x20)
  t176 = (v11381 >> (zext<64>(extract<7:0>(v11372)) & 0x3f))
  t177 = (v11388 ^ v11366)
  t178 = (v11395 * v11342)
  t179 = (v11402 ^ v11218)
  t180 = concat(0x0, ((v11437 == 1) ? 0x1 : 0x0))
  t181 = (v11445 ^ v11443)
  t182 = (v11447 * v11443)
  t183 = (v11458 >> 0x3c)
  t184 = (v11467 >> 0x20)
  t185 = (v11469 >> (zext<64>(extract<7:0>(v11460)) & 0x3f))
  t186 = (v11476 ^ v11454)
  t187 = (v11505 * v11443)
  t188 = (v11512 ^ v11218)
  t189 = (v11543 ^ v11539)
  t190 = (v11545 * v11539)
  t191 = (v11556 >> 0x3c)
  t192 = (v11565 >> 0x20)
  t193 = (v11567 >> (zext<64>(extract<7:0>(v11558)) & 0x3f))
  t194 = (v11581 + v11531)
  t195 = (v11574 ^ v11552)
  t196 = (v11613 * v11539)
  t197 = (v11626 ^ v11624)
  t198 = (v11628 * v11624)
  t199 = (v11639 >> 0x3c)
  t200 = (v11648 >> 0x20)
  t201 = (v11650 >> (zext<64>(extract<7:0>(v11641)) & 0x3f))
  t202 = (v11657 ^ v11635)
  t203 = (v11664 * v11624)
  t204 = (v11671 ^ v11620)
  t205 = (v11682 ^ v11675)
  t206 = (v11693 ^ v11691)
  t207 = (v11695 * v11691)
  t208 = (v11706 >> 0x3c)
  t209 = (v11715 >> 0x20)
  t210 = (v11717 >> (zext<64>(extract<7:0>(v11708)) & 0x3f))
  t211 = (v11724 ^ v11702)
  t212 = (v11731 * v11691)
  t213 = (v11738 ^ v11620)
  t214 = (v11751 ^ v11749)
  t215 = (v11753 * v11749)
  t216 = (v11764 >> 0x3c)
  t217 = (v11773 >> 0x20)
  t218 = (v11775 >> (zext<64>(extract<7:0>(v11766)) & 0x3f))
  t219 = (v11789 ^ v11742)
  t220 = (v11791 | v11684)
  t221 = (v11782 ^ v11760)
  t222 = (v11805 * v11749)
  t223 = (v11812 ^ v11620)
  t224 = (v11823 ^ v11816)
  t225 = (v11825 | v11798)
  t226 = concat(0x0, ((v11867 == 1) ? 0x1 : 0x0))
  t227 = (v11884 ^ v11882)
  t228 = (v11886 * v11882)
  t229 = (v11897 >> 0x3c)
  t230 = (v11906 >> 0x20)
  t231 = (v11908 >> (zext<64>(extract<7:0>(v11899)) & 0x3f))
  t232 = (v11915 ^ v11893)
  t233 = (v11922 * v11882)
  t234 = (v11929 ^ v11620)
  t235 = (v11977 + v11969)
  t236 = (v12161 - v12154)
  t237 = (v12171 + v12163)
  t238 = (v12191 + v12239)
  t239 = zext<?>(v12255)
  t240 = zext<?>(v12258)
  t241 = zext<?>(v12266)
  t242 = zext<?>(v12275)
  t243 = zext<?>(v12280)
  t244 = zext<?>(v12288)
  t245 = zext<?>(v12297)
  t246 = zext<?>(v12300)
  t247 = zext<?>(v12309)
  t248 = (v12317 >> 0x1c)
  t249 = zext<?>(v12328)
  t250 = concat(0x0, ((v12345 == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, (((~(v12362) & ~(v12366)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v12372)
  t253 = zext<?>(v12383)
  t254 = zext<?>(v12394)
  t255 = zext<?>(v12402)
  t256 = zext<?>(v12411)
  t257 = zext<?>(v12420)
  t258 = (v12412 << 0x1d)
  t259 = (v12310 | v12428)
  t260 = (v12444 >> 0x3a)
  t261 = (v12442 >> 0x39)
  t262 = concat(extract<63:8>(v12453), (extract<7:0>(v12453) & 0x3))
  t263 = concat(extract<63:8>(v12373), ((v12472 == 1) ? 0x1 : 0x0))
  t264 = concat(0x0, (((v12345 == 1) ? 0x1 : 0x0) & ((v12472 == 1) ? 0x1 : 0x0)))
  t265 = concat(0x17fa5d, ((v12487 == 1) ? 0x1 : 0x0))
  t266 = concat(0x17fa5d, (((v12487 == 1) ? 0x1 : 0x0) | (((v12345 == 1) ? 0x1 : 0x0) & ((v12472 == 1) ? 0x1 : 0x0))))
  t267 = zext<?>(v12502)
  t268 = zext<?>(v12510)
  t269 = concat(extract<63:8>(v12511), ((v12524 == 1) ? 0x1 : 0x0))
  t270 = concat(0x0, ((((~(v12362) & ~(v12366)) == 1) ? 0x1 : 0x0) & ((v12524 == 1) ? 0x1 : 0x0)))
  t271 = concat(0x0, (((~(v12537) & ~(v12541)) == 1) ? 0x1 : 0x0))
  t272 = concat(0x0, ((((~(v12537) & ~(v12541)) == 1) ? 0x1 : 0x0) | ((((~(v12362) & ~(v12366)) == 1) ? 0x1 : 0x0) & ((v12524 == 1) ? 0x1 : 0x0))))
  t273 = concat(0x0, (((((~(v12537) & ~(v12541)) == 1) ? 0x1 : 0x0) | ((((~(v12362) & ~(v12366)) == 1) ? 0x1 : 0x0) & ((v12524 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v12453) & 0x3)))
  t274 = concat(0x17fa5d, ((((v12487 == 1) ? 0x1 : 0x0) | (((v12345 == 1) ? 0x1 : 0x0) & ((v12472 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12446)))
  t275 = (v12607 & v12435)
  t276 = concat(0x17fa5d, (((((v12487 == 1) ? 0x1 : 0x0) | (((v12345 == 1) ? 0x1 : 0x0) & ((v12472 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12446)) - (((((~(v12537) & ~(v12541)) == 1) ? 0x1 : 0x0) | ((((~(v12362) & ~(v12366)) == 1) ? 0x1 : 0x0) & ((v12524 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v12453) & 0x3))))
  t277 = concat(0x17fa5d, ((((((v12487 == 1) ? 0x1 : 0x0) | (((v12345 == 1) ? 0x1 : 0x0) & ((v12472 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12446)) - (((((~(v12537) & ~(v12541)) == 1) ? 0x1 : 0x0) | ((((~(v12362) & ~(v12366)) == 1) ? 0x1 : 0x0) & ((v12524 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v12453) & 0x3))) + 0x1))
  t278 = zext<?>(v12632)
  t279 = (v12633 << 0x3a)
  t280 = (v12609 | v12635)
  t281 = (v12665 - v12642)
  t282 = (v12685 - v12642)
  t283 = (v12692 - v12677)
  t284 = (v12708 + v12700)
  t285 = (v12677 + v12642)
  t286 = (v12796 - v12798)
  t287 = (v12814 - v12798)
  t288 = (v12816 - v12810)
  t289 = (v12800 - v12810)
  t290 = (v12810 + v12798)
  t291 = (v12891 - v12798)
  t292 = (v12910 + v12798)
  t293 = (v13000 - v12993)
  t294 = (v13010 + v13002)
  t295 = (v13034 + v13020)
  t296 = (v13061 * v13063)
  t297 = zext<?>(v13447)
  t298 = -(v13448)
  t299 = (v13489 + v11933)
  t300 = (v13545 + v13537)
  t301 = zext<?>(v13841)
  t302 = zext<?>(v14172)
  t303 = zext<?>(v14233)
  t304 = zext<?>(v14294)
  t305 = zext<?>(v14325)
  t306 = zext<?>(v14446)
  t307 = concat(v13853, v13854, v13855, v13856, v13857, v13858, v13859, v13860)
  t308 = zext<?>(v15535)
  t309 = zext<?>(v15540)
  t310 = (v15548 >> 0x1d)
  t311 = concat(0x0, ((v15566 == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v15574)
  t313 = (v15577 << 0x1d)
  t314 = (v15541 | v15579)
  t315 = (v15593 >> 0x3a)
  t316 = concat(0x0, ((v15607 == 1) ? 0x1 : 0x0))
  t317 = concat(0x0, (((v15566 == 1) ? 0x1 : 0x0) & ((v15607 == 1) ? 0x1 : 0x0)))
  t318 = concat(0x0, ((((v15566 == 1) ? 0x1 : 0x0) & ((v15607 == 1) ? 0x1 : 0x0)) + extract<7:0>(v15595)))
  t319 = zext<?>(v15627)
  t320 = (v15628 << 0x3a)
  t321 = (v15586 & v15637)
  t322 = (v15639 | v15630)
  t323 = (v15672 - v15646)
  t324 = zext<?>(v15697)
  t325 = zext<?>(v15700)
  t326 = concat(0x0, ((v15717 == 1) ? 0x1 : 0x0))
  t327 = zext<?>(v15725)
  t328 = (v15734 << 0x1d)
  t329 = (v15701 | v15736)
  t330 = concat(extract<63:8>(v15726), ((v15755 == 1) ? 0x1 : 0x0))
  t331 = concat(0x0, (((v15717 == 1) ? 0x1 : 0x0) & ((v15755 == 1) ? 0x1 : 0x0)))
  t332 = concat(0x0, ((((v15717 == 1) ? 0x1 : 0x0) & ((v15755 == 1) ? 0x1 : 0x0)) + extract<7:0>(v15595)))
  t333 = (v15743 & v15637)
  t334 = zext<?>(v15782)
  t335 = (v15783 << 0x3a)
  t336 = (v15774 | v15785)
  t337 = (v15799 - v15792)
  t338 = (v16198 - v15972)
  t339 = (v16208 - v15533)
  t340 = (v16484 + v15972)
  t341 = (v16488 - v16484)
  t342 = (v16961 ^ v16957)
  t343 = (v16963 * v16957)
  t344 = (v16974 >> 0x3c)
  t345 = (v16983 >> 0x20)
  t346 = (v16985 >> (zext<64>(extract<7:0>(v16976)) & 0x3f))
  t347 = (v17001 ^ v16999)
  t348 = (v17005 * v16999)
  t349 = (v17016 >> 0x3c)
  t350 = (v17025 >> 0x20)
  t351 = (v17027 >> (zext<64>(extract<7:0>(v17018)) & 0x3f))
  t352 = (v16992 ^ v16970)
  t353 = (v17041 * v16957)
  t354 = (v17034 ^ v17012)
  t355 = (v17052 * v16999)
  t356 = (v17048 ^ v17059)
  t357 = (v17070 ^ v17063)
  t358 = (v17081 ^ v17079)
  t359 = (v17083 * v17079)
  t360 = (v17094 >> 0x3c)
  t361 = (v17103 >> 0x20)
  t362 = (v17105 >> (zext<64>(extract<7:0>(v17096)) & 0x3f))
  t363 = (v17112 ^ v17090)
  t364 = (v17119 * v17079)
  t365 = (v17126 ^ v17059)
  t366 = (v17137 ^ v17130)
  t367 = (v17148 ^ v17146)
  t368 = (v17150 * v17146)
  t369 = (v17161 >> 0x3c)
  t370 = (v17170 >> 0x20)
  t371 = (v17172 >> (zext<64>(extract<7:0>(v17163)) & 0x3f))
  t372 = (v17139 | v17072)
  t373 = (v17179 ^ v17157)
  t374 = (v17193 * v17146)
  t375 = (v17200 ^ v17059)
  t376 = (v17211 ^ v17204)
  t377 = (v17213 | v17186)
  t378 = concat(extract<63:8>(v17186), ((v17225 == 1) ? 0x1 : 0x0))
  t379 = zext<?>(v17241)
  t380 = zext<?>(v17244)
  t381 = (v17245 | v16719)
  t382 = (v16781 | v17270)
  t383 = (v17263 | v17288)
  t384 = (v17337 * v16696)
  t385 = (v17344 + v16676)
  t386 = (v17514 - v17506)
  t387 = (v17683 - v17506)
  t388 = (v17690 - v17526)
  t389 = (v17706 + v17698)
  t390 = (v17506 + v14673)
  t391 = (v17716 + v17526)
  t392 = (v17732 + v17724)
  t393 = concat(0x0, ((v17225 == 0) ? 0x1 : 0x0))
  t394 = concat(0x0, (((v17225 == 0) ? 0x1 : 0x0) & 0x34))
  t395 = -(v17799)
  t396 = (v17809 + v17799)
  t397 = zext<?>(v17833)
  t398 = (v17834 | v17754)
  t399 = -(v17845)
  t400 = (v17847 * v17836)
  t401 = (v17855 + v17845)
  t402 = (v17883 * v17836)
  t403 = (v17893 + v17901)
  t404 = -(v18172)
  t405 = (v18176 * v17836)
  t406 = (v18184 + v18172)
  t407 = (v18388 * v18396)
  t408 = (v18396 | v17754)
  t409 = (v18402 * v18364)
  t410 = (v18409 + v18356)
  t411 = -(v18432)
  t412 = (v18436 * v17836)
  t413 = (v18444 + v18432)
  t414 = (v16521 - v18467)
  t415 = (v18481 - v18467)
  t416 = (v18483 - v18477)
  t417 = (v18491 * v17245)
  t418 = (v18499 + v18477)
  t419 = (v18467 + v18503)
  t420 = -(v18503)
  t421 = (v18527 + v18511)
  t422 = (v18560 + v18398)
  t423 = (v18603 + v17746)
  t424 = extract<63:56>(v2059)
  t425 = extract<55:48>(v2059)
  t426 = extract<47:40>(v2059)
  t427 = extract<39:32>(v2059)
  t428 = extract<31:24>(v2059)
  t429 = extract<23:16>(v2059)
  t430 = extract<15:8>(v2059)
  t431 = extract<63:56>(v2050)
  t432 = extract<55:48>(v2050)
  t433 = extract<47:40>(v2050)
  t434 = extract<39:32>(v2050)
  t435 = extract<31:24>(v2050)
  t436 = extract<23:16>(v2050)
  t437 = extract<15:8>(v2050)
  t438 = extract<63:56>(v2056)
  t439 = extract<55:48>(v2056)
  t440 = extract<47:40>(v2056)
  t441 = extract<39:32>(v2056)
  t442 = extract<31:24>(v2056)
  t443 = extract<23:16>(v2056)
  t444 = extract<15:8>(v2056)
  t445 = extract<63:56>(v2048)
  t446 = extract<55:48>(v2048)
  t447 = extract<47:40>(v2048)
  t448 = extract<39:32>(v2048)
  t449 = extract<31:24>(v2048)
  t450 = extract<23:16>(v2048)
  t451 = extract<15:8>(v2048)
  t452 = extract<63:56>(v2049)
  t453 = extract<55:48>(v2049)
  t454 = extract<47:40>(v2049)
  t455 = extract<39:32>(v2049)
  t456 = extract<31:24>(v2049)
  t457 = extract<23:16>(v2049)
  t458 = extract<15:8>(v2049)
  t459 = extract<63:56>(v2055)
  t460 = extract<55:48>(v2055)
  t461 = extract<47:40>(v2055)
  t462 = extract<39:32>(v2055)
  t463 = extract<31:24>(v2055)
  t464 = extract<23:16>(v2055)
  t465 = extract<15:8>(v2055)
  t466 = extract<63:56>(v2054)
  t467 = extract<55:48>(v2054)
  t468 = extract<47:40>(v2054)
  t469 = extract<39:32>(v2054)
  t470 = extract<31:24>(v2054)
  t471 = extract<23:16>(v2054)
  t472 = extract<15:8>(v2054)
  t473 = extract<63:56>(v2051)
  t474 = extract<55:48>(v2051)
  t475 = extract<47:40>(v2051)
  t476 = extract<39:32>(v2051)
  t477 = extract<31:24>(v2051)
  t478 = extract<23:16>(v2051)
  t479 = extract<15:8>(v2051)
  t480 = extract<63:56>(v2247)
  t481 = extract<55:48>(v2247)
  t482 = extract<47:40>(v2247)
  t483 = extract<39:32>(v2247)
  t484 = extract<31:24>(v2247)
  t485 = extract<23:16>(v2247)
  t486 = extract<15:8>(v2247)
  t487 = extract<63:56>(v2058)
  t488 = extract<55:48>(v2058)
  t489 = extract<47:40>(v2058)
  t490 = extract<39:32>(v2058)
  t491 = extract<31:24>(v2058)
  t492 = extract<23:16>(v2058)
  t493 = extract<15:8>(v2058)
  t494 = extract<63:56>(v2053)
  t495 = extract<55:48>(v2053)
  t496 = extract<47:40>(v2053)
  t497 = extract<39:32>(v2053)
  t498 = extract<31:24>(v2053)
  t499 = extract<23:16>(v2053)
  t500 = extract<15:8>(v2053)
  t501 = extract<63:56>(v2057)
  t502 = extract<55:48>(v2057)
  t503 = extract<47:40>(v2057)
  t504 = extract<39:32>(v2057)
  t505 = extract<31:24>(v2057)
  t506 = extract<23:16>(v2057)
  t507 = extract<15:8>(v2057)
  t508 = extract<63:56>(v3972)
  t509 = extract<55:48>(v3972)
  t510 = extract<47:40>(v3972)
  t511 = extract<39:32>(v3972)
  t512 = extract<31:24>(v3972)
  t513 = extract<23:16>(v3972)
  t514 = extract<15:8>(v3972)
  t515 = extract<63:56>(v3985)
  t516 = extract<55:48>(v3985)
  t517 = extract<47:40>(v3985)
  t518 = extract<39:32>(v3985)
  t519 = extract<31:24>(v3985)
  t520 = extract<23:16>(v3985)
  t521 = extract<15:8>(v3985)
  t522 = extract<63:56>(v4011)
  t523 = extract<55:48>(v4011)
  t524 = extract<47:40>(v4011)
  t525 = extract<39:32>(v4011)
  t526 = extract<31:24>(v4011)
  t527 = extract<23:16>(v4011)
  t528 = extract<15:8>(v4011)
  t529 = extract<63:56>(v4024)
  t530 = extract<55:48>(v4024)
  t531 = extract<47:40>(v4024)
  t532 = extract<39:32>(v4024)
  t533 = extract<31:24>(v4024)
  t534 = extract<23:16>(v4024)
  t535 = extract<15:8>(v4024)
  t536 = extract<31:0>(v2055)
  t537 = extract<63:56>(v4038)
  t538 = extract<55:48>(v4038)
  t539 = extract<47:40>(v4038)
  t540 = extract<39:32>(v4038)
  t541 = extract<63:56>(v4051)
  t542 = extract<55:48>(v4051)
  t543 = extract<47:40>(v4051)
  t544 = extract<39:32>(v4051)
  t545 = extract<31:24>(v4051)
  t546 = extract<23:16>(v4051)
  t547 = extract<15:8>(v4051)
  t548 = extract<63:56>(v4064)
  t549 = extract<55:48>(v4064)
  t550 = extract<47:40>(v4064)
  t551 = extract<39:32>(v4064)
  t552 = extract<31:24>(v4064)
  t553 = extract<23:16>(v4064)
  t554 = extract<15:8>(v4064)
  t555 = extract<63:56>(v4077)
  t556 = extract<55:48>(v4077)
  t557 = extract<47:40>(v4077)
  t558 = extract<39:32>(v4077)
  t559 = extract<31:24>(v4077)
  t560 = extract<23:16>(v4077)
  t561 = extract<15:8>(v4077)
  t562 = extract<63:56>(v4103)
  t563 = extract<55:48>(v4103)
  t564 = extract<47:40>(v4103)
  t565 = extract<39:32>(v4103)
  t566 = extract<31:24>(v4103)
  t567 = extract<23:16>(v4103)
  t568 = extract<15:8>(v4103)
  t569 = extract<63:56>(v4116)
  t570 = extract<55:48>(v4116)
  t571 = extract<47:40>(v4116)
  t572 = extract<39:32>(v4116)
  t573 = extract<31:24>(v4116)
  t574 = extract<23:16>(v4116)
  t575 = extract<15:8>(v4116)
  t576 = extract<63:56>(v5097)
  t577 = extract<55:48>(v5097)
  t578 = extract<47:40>(v5097)
  t579 = extract<39:32>(v5097)
  t580 = extract<31:24>(v5097)
  t581 = extract<23:16>(v5097)
  t582 = extract<15:8>(v5097)
  t583 = extract<63:56>(v5234)
  t584 = extract<55:48>(v5234)
  t585 = extract<47:40>(v5234)
  t586 = extract<39:32>(v5234)
  t587 = extract<31:24>(v5234)
  t588 = extract<23:16>(v5234)
  t589 = extract<15:8>(v5234)
  t590 = extract<63:56>(v7272)
  t591 = extract<55:48>(v7272)
  t592 = extract<47:40>(v7272)
  t593 = extract<39:32>(v7272)
  t594 = extract<31:24>(v7272)
  t595 = extract<23:16>(v7272)
  t596 = extract<15:8>(v7272)
  t597 = extract<63:56>(v7004)
  t598 = extract<55:48>(v7004)
  t599 = extract<47:40>(v7004)
  t600 = extract<39:32>(v7004)
  t601 = extract<31:24>(v7004)
  t602 = extract<23:16>(v7004)
  t603 = extract<15:8>(v7004)
  t604 = extract<63:56>(v7260)
  t605 = extract<55:48>(v7260)
  t606 = extract<47:40>(v7260)
  t607 = extract<39:32>(v7260)
  t608 = extract<31:24>(v7260)
  t609 = extract<23:16>(v7260)
  t610 = extract<15:8>(v7260)
  t611 = extract<63:56>(v7459)
  t612 = extract<55:48>(v7459)
  t613 = extract<47:40>(v7459)
  t614 = extract<39:32>(v7459)
  t615 = extract<31:24>(v7459)
  t616 = extract<23:16>(v7459)
  t617 = extract<15:8>(v7459)
  t618 = extract<63:56>(v7559)
  t619 = extract<55:48>(v7559)
  t620 = extract<47:40>(v7559)
  t621 = extract<39:32>(v7559)
  t622 = extract<31:24>(v7559)
  t623 = extract<23:16>(v7559)
  t624 = extract<15:8>(v7559)
  t625 = extract<63:56>(v7787)
  t626 = extract<55:48>(v7787)
  t627 = extract<47:40>(v7787)
  t628 = extract<39:32>(v7787)
  t629 = extract<31:24>(v7787)
  t630 = extract<23:16>(v7787)
  t631 = extract<15:8>(v7787)
  t632 = extract<63:56>(v8113)
  t633 = extract<55:48>(v8113)
  t634 = extract<47:40>(v8113)
  t635 = extract<39:32>(v8113)
  t636 = extract<31:24>(v8113)
  t637 = extract<23:16>(v8113)
  t638 = extract<15:8>(v8113)
  t639 = extract<63:56>(v8485)
  t640 = extract<55:48>(v8485)
  t641 = extract<47:40>(v8485)
  t642 = extract<39:32>(v8485)
  t643 = extract<31:24>(v8485)
  t644 = extract<23:16>(v8485)
  t645 = extract<15:8>(v8485)
  t646 = extract<63:56>(v8630)
  t647 = extract<55:48>(v8630)
  t648 = extract<47:40>(v8630)
  t649 = extract<39:32>(v8630)
  t650 = extract<31:24>(v8630)
  t651 = extract<23:16>(v8630)
  t652 = extract<15:8>(v8630)
  t653 = extract<63:56>(v8649)
  t654 = extract<55:48>(v8649)
  t655 = extract<47:40>(v8649)
  t656 = extract<39:32>(v8649)
  t657 = extract<31:24>(v8649)
  t658 = extract<23:16>(v8649)
  t659 = extract<15:8>(v8649)
  t660 = extract<63:56>(v8970)
  t661 = extract<55:48>(v8970)
  t662 = extract<47:40>(v8970)
  t663 = extract<39:32>(v8970)
  t664 = extract<31:24>(v8970)
  t665 = extract<23:16>(v8970)
  t666 = extract<15:8>(v8970)
  t667 = extract<31:0>(v8970)
  t668 = (v8985 & 0x3fffffff)
  t669 = (v9000 & 0xc3d1a61)
  t670 = (v9003 + v9003)
  t671 = (0xc3d1a61 + extract<31:0>(v8970))
  t672 = (v9020 & 0x3fffffff)
  t673 = -(v9011)
  t674 = extract<31:0>((v8970 + v9038))
  t675 = (v9046 + 0xc3d1a61)
  t676 = (v9049 & 0x3fffffff)
  t677 = extract<31:0>(v9068)
  t678 = (v9075 & 0x3fffffff)
  t679 = extract<63:56>(v9088)
  t680 = extract<55:48>(v9088)
  t681 = extract<47:40>(v9088)
  t682 = extract<39:32>(v9088)
  t683 = extract<31:24>(v9088)
  t684 = extract<23:16>(v9088)
  t685 = extract<15:8>(v9088)
  t686 = (extract<31:0>(v9088) & 0x2d8f004a)
  t687 = (v9058 - v9029)
  t688 = (v9029 - v8988)
  t689 = ((extract<31:0>(v9068) + 0x16c78025) + zext<?>(v9133))
  t690 = extract<63:56>(v9172)
  t691 = extract<55:48>(v9172)
  t692 = extract<47:40>(v9172)
  t693 = extract<39:32>(v9172)
  t694 = extract<31:24>(v9172)
  t695 = extract<23:16>(v9172)
  t696 = extract<15:8>(v9172)
  t697 = extract<63:56>(v9198)
  t698 = extract<55:48>(v9198)
  t699 = extract<47:40>(v9198)
  t700 = extract<39:32>(v9198)
  t701 = extract<31:24>(v9198)
  t702 = extract<23:16>(v9198)
  t703 = extract<15:8>(v9198)
  t704 = extract<63:56>(v9211)
  t705 = extract<55:48>(v9211)
  t706 = extract<47:40>(v9211)
  t707 = extract<39:32>(v9211)
  t708 = extract<31:24>(v9211)
  t709 = extract<23:16>(v9211)
  t710 = extract<15:8>(v9211)
  t711 = extract<63:56>(v9224)
  t712 = extract<55:48>(v9224)
  t713 = extract<47:40>(v9224)
  t714 = extract<39:32>(v9224)
  t715 = extract<31:24>(v9224)
  t716 = extract<23:16>(v9224)
  t717 = extract<15:8>(v9224)
  t718 = extract<63:56>(v9237)
  t719 = extract<55:48>(v9237)
  t720 = extract<47:40>(v9237)
  t721 = extract<39:32>(v9237)
  t722 = extract<31:24>(v9237)
  t723 = extract<23:16>(v9237)
  t724 = extract<15:8>(v9237)
  t725 = extract<63:56>(v9250)
  t726 = extract<55:48>(v9250)
  t727 = extract<47:40>(v9250)
  t728 = extract<39:32>(v9250)
  t729 = extract<31:24>(v9250)
  t730 = extract<23:16>(v9250)
  t731 = extract<15:8>(v9250)
  t732 = extract<63:56>(v9276)
  t733 = extract<55:48>(v9276)
  t734 = extract<47:40>(v9276)
  t735 = extract<39:32>(v9276)
  t736 = extract<31:24>(v9276)
  t737 = extract<23:16>(v9276)
  t738 = extract<15:8>(v9276)
  t739 = (v9139 - v9106)
  t740 = (v9298 - extract<31:0>(v9129))
  t741 = (v9307 & 0x3fffffff)
  t742 = (v9139 & 0x3fffffff)
  t743 = (v9106 | extract<31:0>(v9129))
  t744 = -(v9373)
  t745 = (v9381 & 0x3fffffff)
  t746 = (v9332 - v9340)
  t747 = (v9340 - v9078)
  t748 = (((extract<7:0>(v9352) + zext<?>(v9432)) - (((((~(v9408) & ~(v9412)) == 1) ? 0x1 : 0x0) | ((((~(v9123) & ~(v9127)) == 1) ? 0x1 : 0x0) & ((v9395 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v9359) & 0x6))) + 0x3)
  t749 = zext<?>(v9482)
  t750 = extract<63:56>(v9493)
  t751 = extract<55:48>(v9493)
  t752 = extract<47:40>(v9493)
  t753 = extract<39:32>(v9493)
  t754 = extract<31:24>(v9493)
  t755 = extract<23:16>(v9493)
  t756 = extract<15:8>(v9493)
  t757 = extract<31:0>(v9237)
  t758 = extract<63:56>(v11240)
  t759 = extract<55:48>(v11240)
  t760 = extract<47:40>(v11240)
  t761 = extract<39:32>(v11240)
  t762 = (v11415 - v11422)
  t763 = extract<63:56>(v11933)
  t764 = extract<55:48>(v11933)
  t765 = extract<47:40>(v11933)
  t766 = extract<39:32>(v11933)
  t767 = extract<31:24>(v11933)
  t768 = extract<23:16>(v11933)
  t769 = extract<15:8>(v11933)
  t770 = extract<31:0>(v12253)
  t771 = (v12255 & 0x606e61a)
  t772 = (v12258 + v12258)
  t773 = extract<31:0>((v12253 + v12251))
  t774 = (v12275 & 0x1fffffff)
  t775 = -(v12266)
  t776 = extract<31:0>((v12253 + v12289))
  t777 = (v12297 + 0x606e61a)
  t778 = (v12300 & 0x1fffffff)
  t779 = (extract<31:0>(v12321) & 0xff4bb06)
  t780 = (v12280 - 0x606e61a)
  t781 = (v12309 - v12280)
  t782 = (extract<31:0>(v12370) + extract<31:0>(v12351))
  t783 = (0x17fa5d83 + v12372)
  t784 = (v12383 & 0x1fffffff)
  t785 = (v12383 - v12328)
  t786 = (v12402 - extract<31:0>(v12368))
  t787 = (0x1fffffff & v12411)
  t788 = (v12372 & 0x1fffffff)
  t789 = (v12394 - 0x17fa5d83)
  t790 = (v12328 | extract<31:0>(v12368))
  t791 = -(v12502)
  t792 = (v12510 & 0x1fffffff)
  t793 = (v12420 - v12394)
  t794 = extract<63:56>(v12243)
  t795 = extract<55:48>(v12243)
  t796 = extract<47:40>(v12243)
  t797 = extract<39:32>(v12243)
  t798 = extract<31:24>(v12243)
  t799 = extract<23:16>(v12243)
  t800 = extract<15:8>(v12243)
  t801 = ((((((v12487 == 1) ? 0x1 : 0x0) | (((v12345 == 1) ? 0x1 : 0x0) & ((v12472 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12446)) - (((((~(v12537) & ~(v12541)) == 1) ? 0x1 : 0x0) | ((((~(v12362) & ~(v12366)) == 1) ? 0x1 : 0x0) & ((v12524 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v12453) & 0x3))) + 0x1)
  t802 = zext<?>(v12631)
  t803 = extract<63:56>(v12758)
  t804 = extract<55:48>(v12758)
  t805 = extract<47:40>(v12758)
  t806 = extract<39:32>(v12758)
  t807 = extract<31:24>(v12758)
  t808 = extract<23:16>(v12758)
  t809 = extract<15:8>(v12758)
  t810 = extract<63:56>(v12872)
  t811 = extract<55:48>(v12872)
  t812 = extract<47:40>(v12872)
  t813 = extract<39:32>(v12872)
  t814 = extract<31:24>(v12872)
  t815 = extract<23:16>(v12872)
  t816 = extract<15:8>(v12872)
  t817 = extract<63:56>(v12914)
  t818 = extract<55:48>(v12914)
  t819 = extract<47:40>(v12914)
  t820 = extract<39:32>(v12914)
  t821 = extract<31:24>(v12914)
  t822 = extract<23:16>(v12914)
  t823 = extract<15:8>(v12914)
  t824 = extract<63:56>(v13042)
  t825 = extract<55:48>(v13042)
  t826 = extract<47:40>(v13042)
  t827 = extract<39:32>(v13042)
  t828 = extract<31:24>(v13042)
  t829 = extract<23:16>(v13042)
  t830 = extract<15:8>(v13042)
  t831 = (extract<31:0>(v9250) * 0x4a85b88b)
  t832 = extract<63:56>(v13466)
  t833 = extract<55:48>(v13466)
  t834 = extract<47:40>(v13466)
  t835 = extract<39:32>(v13466)
  t836 = extract<31:24>(v13447)
  t837 = extract<23:16>(v13447)
  t838 = extract<15:8>(v13447)
  t839 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v13475, v13476, v13477, v13478, v13479, v13480, v13481, v13482)
  t840 = concat(v13051, v13052, v13053, v13054, v13055, v13056, v13057, v13058, v12981, v12982, v12983, v12984, v12985, v12986, v12987, v12988)
  t841 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v12923, v12924, v12925, v12926, v12927, v12928, v12929, v12930)
  t842 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v12881, v12882, v12883, v12884, v12885, v12886, v12887, v12888)
  t843 = concat(v12767, v12768, v12769, v12770, v12771, v12772, v12773, v12774, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t844 = concat(v12572, v12573, v12574, v12575, v12576, v12577, v12578, v12579, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t845 = extract<63:56>(v13751)
  t846 = extract<55:48>(v13751)
  t847 = extract<47:40>(v13751)
  t848 = extract<39:32>(v13751)
  t849 = extract<31:24>(v13751)
  t850 = extract<23:16>(v13751)
  t851 = extract<15:8>(v13751)
  t852 = extract<63:56>(v14849)
  t853 = extract<55:48>(v14849)
  t854 = extract<47:40>(v14849)
  t855 = extract<39:32>(v14849)
  t856 = extract<31:24>(v14849)
  t857 = extract<23:16>(v14849)
  t858 = extract<15:8>(v14849)
  t859 = extract<63:56>(v14875)
  t860 = extract<55:48>(v14875)
  t861 = extract<47:40>(v14875)
  t862 = extract<39:32>(v14875)
  t863 = extract<31:24>(v14875)
  t864 = extract<23:16>(v14875)
  t865 = extract<15:8>(v14875)
  t866 = extract<63:56>(v14888)
  t867 = extract<55:48>(v14888)
  t868 = extract<47:40>(v14888)
  t869 = extract<39:32>(v14888)
  t870 = extract<31:24>(v14888)
  t871 = extract<23:16>(v14888)
  t872 = extract<15:8>(v14888)
  t873 = extract<63:56>(v14901)
  t874 = extract<55:48>(v14901)
  t875 = extract<47:40>(v14901)
  t876 = extract<39:32>(v14901)
  t877 = extract<31:24>(v14901)
  t878 = extract<23:16>(v14901)
  t879 = extract<15:8>(v14901)
  t880 = extract<31:0>((0x10 + v15533))
  t881 = (v15535 & 0x1fffffff)
  t882 = (v15540 - 0x10)
  t883 = extract<31:0>((v15572 + v15550))
  t884 = (v15574 & 0x1fffffff)
  t885 = ((((v15566 == 1) ? 0x1 : 0x0) & ((v15607 == 1) ? 0x1 : 0x0)) + extract<7:0>(v15595))
  t886 = zext<?>(v15626)
  t887 = extract<31:0>((0x18 + v15533))
  t888 = (v15697 & 0x1fffffff)
  t889 = (v15700 - 0x18)
  t890 = (extract<31:0>(v15550) + extract<31:0>(v15723))
  t891 = (v15725 & 0x1fffffff)
  t892 = ((((v15717 == 1) ? 0x1 : 0x0) & ((v15755 == 1) ? 0x1 : 0x0)) + extract<7:0>(v15595))
  t893 = zext<?>(v15781)
  t894 = ((v17225 == 0) ? 0x1 : 0x0)
  t895 = ((v17225 == 1) ? 0x1 : 0x0)
  t896 = zext<?>(v17240)
  t897 = (v17241 & 0x1)
  t898 = extract<63:56>(v17245)
  t899 = extract<55:48>(v17245)
  t900 = extract<47:40>(v17245)
  t901 = extract<39:32>(v17245)
  t902 = extract<31:24>(v17244)
  t903 = extract<23:16>(v17244)
  t904 = extract<15:8>(v17244)
  t905 = extract<63:56>(v17270)
  t906 = extract<55:48>(v17270)
  t907 = extract<47:40>(v17270)
  t908 = extract<39:32>(v17270)
  t909 = extract<31:24>(v17270)
  t910 = extract<23:16>(v17270)
  t911 = extract<15:8>(v17270)
  t912 = extract<63:56>(v17813)
  t913 = extract<55:48>(v17813)
  t914 = extract<47:40>(v17813)
  t915 = extract<39:32>(v17813)
  t916 = extract<31:24>(v17813)
  t917 = extract<23:16>(v17813)
  t918 = extract<15:8>(v17813)
  t919 = (((v17225 == 0) ? 0x1 : 0x0) & 0x34)
  t920 = zext<?>(v17832)
  t921 = extract<63:56>(v17746)
  t922 = extract<55:48>(v17746)
  t923 = extract<47:40>(v17746)
  t924 = extract<39:32>(v17746)
  t925 = extract<31:24>(v17746)
  t926 = extract<23:16>(v17746)
  t927 = extract<15:8>(v17746)
  t928 = extract<63:56>(v18196)
  t929 = extract<55:48>(v18196)
  t930 = extract<47:40>(v18196)
  t931 = extract<39:32>(v18196)
  t932 = extract<31:24>(v18196)
  t933 = extract<23:16>(v18196)
  t934 = extract<15:8>(v18196)
  t935 = extract<63:56>(v18280)
  t936 = extract<55:48>(v18280)
  t937 = extract<47:40>(v18280)
  t938 = extract<39:32>(v18280)
  t939 = extract<31:24>(v18280)
  t940 = extract<23:16>(v18280)
  t941 = extract<15:8>(v18280)
  t942 = extract<63:56>(v17859)
  t943 = extract<55:48>(v17859)
  t944 = extract<47:40>(v17859)
  t945 = extract<39:32>(v17859)
  t946 = extract<31:24>(v17859)
  t947 = extract<23:16>(v17859)
  t948 = extract<15:8>(v17859)
  t949 = extract<63:56>(v17905)
  t950 = extract<55:48>(v17905)
  t951 = extract<47:40>(v17905)
  t952 = extract<39:32>(v17905)
  t953 = extract<31:24>(v17905)
  t954 = extract<23:16>(v17905)
  t955 = extract<15:8>(v17905)
  t956 = extract<63:56>(v18413)
  t957 = extract<55:48>(v18413)
  t958 = extract<47:40>(v18413)
  t959 = extract<39:32>(v18413)
  t960 = extract<31:24>(v18413)
  t961 = extract<23:16>(v18413)
  t962 = extract<15:8>(v18413)
  t963 = extract<63:56>(v18448)
  t964 = extract<55:48>(v18448)
  t965 = extract<47:40>(v18448)
  t966 = extract<39:32>(v18448)
  t967 = extract<31:24>(v18448)
  t968 = extract<23:16>(v18448)
  t969 = extract<15:8>(v18448)
  t970 = extract<63:56>(v18531)
  t971 = extract<55:48>(v18531)
  t972 = extract<47:40>(v18531)
  t973 = extract<39:32>(v18531)
  t974 = extract<31:24>(v18531)
  t975 = extract<23:16>(v18531)
  t976 = extract<15:8>(v18531)
  t977 = extract<63:56>(v18568)
  t978 = extract<55:48>(v18568)
  t979 = extract<47:40>(v18568)
  t980 = extract<39:32>(v18568)
  t981 = extract<31:24>(v18568)
  t982 = extract<23:16>(v18568)
  t983 = extract<15:8>(v18568)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18022675b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f08e30: mov rbp, rsp
    rbp = v2770;

    // 0x180f08e3a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180f08e42: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180f08e86: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180f08e98: mov rax, r14
    rax = v2869;

    // 0x180f08eab: imul rdx, rcx
    rdx = v2889;

    // 0x180f08eb9: mov r8, rdi
    r8 = v2865;

    // 0x180f08ebc: xor r8, rsi
    r8 = v2901;

    // 0x180f08ec3: mov rcx, r8
    rcx = v2912;

    // 0x180f08eca: mov rax, r8
    rax = v2912;

    // 0x180f08eef: mov rsi, rdi
    rsi = v2865;

    // 0x180f08ef2: xor rsi, rdx
    rsi = v2979;

    // 0x180f08ef9: mov rcx, rsi
    rcx = v2990;

    // 0x180f08f00: mov rbx, rsi
    rbx = v2990;

    // 0x180f08f1e: mov rdx, rdi
    rdx = v2865;

    // 0x180f08f21: mov r10, rdi
    r10 = v2865;

    // 0x180f08f28: xor rdx, rsi
    rdx = v3037;

    // 0x180f08f2f: mov rcx, rdx
    rcx = v3061;

    // 0x180f08f36: mov r8, rdx
    r8 = v3061;

    // 0x180f08f8e: or rdx, rcx
    rdx = v3092;

    // 0x180f08fa6: xor r10, r8
    r10 = v3193;

    // 0x180f08fad: mov rcx, r10
    rcx = v3202;

    // 0x180f08fb4: mov r11, r10
    r11 = v3202;

    // 0x180f08fea: imul rcx, rdx
    rcx = v3280;

    // 0x180f08fee: mov r10, rdx
    r10 = v3273;

    // 0x180f09013: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2822;

    // 0x180f09023: add rdi, rax
    rdi = v3342;

    // 0x180f09048: imul r8, r10
    r8 = v3403;

    // 0x180f0905c: add rsi, rax
    rsi = v3433;

    // 0x180f0907d: imul r8, r10
    r8 = v3472;

    // 0x180f09099: add rdx, rax
    rdx = v3524;

    // 0x180f090c0: imul r9, r10
    r9 = v3574;

    // 0x180f090d1: add rdx, rax
    rdx = v3614;

    // 0x180f090e5: mov r11, rdi
    r11 = v3641;

    // 0x180f090e8: xor r11, r10
    r11 = v3643;

    // 0x180f090ef: mov rcx, r11
    rcx = v3654;

    // 0x180f090f6: mov r8, r11
    r8 = v3654;

    // 0x180f0910a: mov r14, rdi
    r14 = v3641;

    // 0x180f0910d: xor r14, rax
    r14 = v3683;

    // 0x180f09114: mov rcx, r14
    rcx = v3694;

    // 0x180f0911b: mov r9, r14
    r9 = v3694;

    // 0x180f0914d: mov r10, rdi
    r10 = v3641;

    // 0x180f09150: xor r10, r8
    r10 = v3761;

    // 0x180f09157: mov rcx, r10
    rcx = v3772;

    // 0x180f0915e: mov r11, r10
    r11 = v3772;

    // 0x180f0917f: or r8, rax
    r8 = v3754;

    // 0x180f0918c: xor rdi, rax
    rdi = v3835;

    // 0x180f09193: mov rcx, rdi
    rcx = v3844;

    // 0x180f0919a: mov r10, rdi
    r10 = v3844;

    // 0x180f091e2: or rax, r8
    rax = v3828;

    // 0x180f091e5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f091f0: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180f091fc: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f09208: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f09214: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f0921d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180f0922c: mov eax, dword ptr [r12 + 0xa0]
    rax = t1;

    // 0x180f09238: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180f09244: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180f09253: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180f09271: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180f09280: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180f09296: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2949;

    // 0x180f092ac: mov r14, r10
    r14 = v4133;

    // 0x180f092af: xor r14, r8
    r14 = v4137;

    // 0x180f092b6: mov rcx, r14
    rcx = v4148;

    // 0x180f092bd: mov rbx, r14
    rbx = v4148;

    // 0x180f092d1: mov rax, r10
    rax = v4133;

    // 0x180f092d4: xor rax, rdi
    rax = v4177;

    // 0x180f092db: mov rcx, rax
    rcx = v4188;

    // 0x180f092e9: mov r12, rax
    r12 = v4188;

    // 0x180f092f0: shr r12, cl
    r12 = v4214;

    // 0x180f0931b: mov r14, r10
    r14 = v4133;

    // 0x180f0931e: xor r14, rax
    r14 = v4266;

    // 0x180f09325: mov rcx, r14
    rcx = v4277;

    // 0x180f0932c: mov r12, r14
    r12 = v4277;

    // 0x180f09357: mov rax, r10
    rax = v4133;

    // 0x180f0935a: xor rax, rdx
    rax = v4333;

    // 0x180f09361: mov rcx, rax
    rcx = v4344;

    // 0x180f09368: mov r12, rax
    r12 = v4344;

    // 0x180f093a3: mov r15, r10
    r15 = v4133;

    // 0x180f09440: mov rax, rbx
    rax = v4738;

    // 0x180f0944a: mov rcx, rax
    rcx = v4751;

    // 0x180f09451: mov r8, rax
    r8 = v4751;

    // 0x180f09468: mov rdx, rbx
    rdx = v4738;

    // 0x180f09472: mov rcx, rdx
    rcx = v4798;

    // 0x180f09479: mov r14, rdx
    r14 = v4798;

    // 0x180f0949b: mov rdx, rbx
    rdx = v4738;

    // 0x180f094a5: mov rcx, rdx
    rcx = v4860;

    // 0x180f094ac: mov r10, rdx
    r10 = v4860;

    // 0x180f094f4: mov rdx, rbx
    rdx = v4738;

    // 0x180f094fe: mov rcx, rdx
    rcx = v4967;

    // 0x180f09505: mov r10, rdx
    r10 = v4967;

    // 0x180f0954b: mov rcx, rbx
    rcx = v5064;

    // 0x180f09552: mov rdx, rbx
    rdx = v5064;

    // 0x180f09566: mov r15, qword ptr [rbp - 0x40]
    r15 = v3365;

    // 0x180f0956a: mov r12, qword ptr [rbp - 0x68]
    r12 = v4051;

    // 0x180f095b6: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2865;

    // 0x180f095ba: mov r8, rbx
    r8 = v5192;

    // 0x180f095bd: xor r8, rax
    r8 = v5190;

    // 0x180f095c4: mov rcx, r8
    rcx = v5203;

    // 0x180f095cb: mov rdx, r8
    rdx = v5203;

    // 0x180f095df: mov r15, qword ptr [rbp - 0x60]
    r15 = v4116;

    // 0x180f095f8: mov rsi, rbx
    rsi = v5192;

    // 0x180f095fb: xor rsi, rax
    rsi = v5258;

    // 0x180f09602: mov rcx, rsi
    rcx = v5269;

    // 0x180f09609: mov r8, rsi
    r8 = v5269;

    // 0x180f0962a: mov r15, rax
    r15 = v5318;

    // 0x180f0963e: mov rsi, rbx
    rsi = v5192;

    // 0x180f09641: xor rsi, rax
    rsi = v5338;

    // 0x180f09648: mov rcx, rsi
    rcx = v5349;

    // 0x180f0964f: mov r8, rsi
    r8 = v5349;

    // 0x180f0967e: imul r11, rax
    r11 = v4891;

    // 0x180f09684: mov rax, rcx
    rax = v5398;

    // 0x180f09698: mov r8, rbx
    r8 = v5192;

    // 0x180f0969b: xor r8, rax
    r8 = v5458;

    // 0x180f096a2: mov rcx, r8
    rcx = v5469;

    // 0x180f096a9: mov r10, r8
    r10 = v5469;

    // 0x180f096d6: mov r10, rax
    r10 = v5543;

    // 0x180f096e3: mov r8, rbx
    r8 = v5192;

    // 0x180f096e6: xor r8, rax
    r8 = v5547;

    // 0x180f096ed: mov rcx, r8
    rcx = v5558;

    // 0x180f096f4: mov r14, r8
    r14 = v5558;

    // 0x180f09708: mov r15, qword ptr [rbp - 0x30]
    r15 = v3536;

    // 0x180f09728: mov rax, r14
    rax = v5627;

    // 0x180f0973b: mov rax, rbx
    rax = v5192;

    // 0x180f0973e: xor rax, rdi
    rax = v4177;

    // 0x180f09745: mov rcx, rax
    rcx = v5674;

    // 0x180f0974c: mov rdx, rax
    rdx = v5674;

    // 0x180f09753: shr rdx, cl
    rdx = v5689;

    // 0x180f0975a: add r14, r11
    r14 = v5436;

    // 0x180f0976f: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x180f09773: mov r11, qword ptr [rbp - 8]
    r11 = v2852;

    // 0x180f0978b: imul r12, rax
    r12 = v5768;

    // 0x180f0978f: mov rcx, rdx
    rcx = v5726;

    // 0x180f097a5: mov rdi, rax
    rdi = v5800;

    // 0x180f097b2: mov r8, rbx
    r8 = v5192;

    // 0x180f097b5: xor r8, rsi
    r8 = v5810;

    // 0x180f097bc: mov rcx, r8
    rcx = v5821;

    // 0x180f097c3: mov rdx, r8
    rdx = v5821;

    // 0x180f097da: mov r10, rbx
    r10 = v5192;

    // 0x180f097dd: xor r10, r9
    r10 = v5857;

    // 0x180f097e4: mov rcx, r10
    rcx = v5868;

    // 0x180f097eb: mov r8, r10
    r8 = v5868;

    // 0x180f0980d: mov r9, rbx
    r9 = v5192;

    // 0x180f09810: xor r9, rsi
    r9 = v5919;

    // 0x180f09817: mov rcx, r9
    rcx = v5930;

    // 0x180f0981e: mov r10, r9
    r10 = v5930;

    // 0x180f09835: mov rcx, rax
    rcx = v5961;

    // 0x180f0985d: mov rax, qword ptr [rbp - 0x20]
    rax = v3286;

    // 0x180f09868: imul rdi, rax
    rdi = v5808;

    // 0x180f0987d: mov r9, rbx
    r9 = v5192;

    // 0x180f09880: mov r15, rbx
    r15 = v5192;

    // 0x180f09883: xor r9, r8
    r9 = v6052;

    // 0x180f0988a: mov rcx, r9
    rcx = v6065;

    // 0x180f09891: mov r10, r9
    r10 = v6065;

    // 0x180f098a5: mov rax, qword ptr [rbp - 0x38]
    rax = v3622;

    // 0x180f098b6: mov rax, r11
    rax = v5746;

    // 0x180f098e1: mov rax, rsi
    rax = v6160;

    // 0x180f098f2: mov r8, r15
    r8 = v6056;

    // 0x180f098f5: xor r8, rsi
    r8 = v6180;

    // 0x180f098fc: mov rcx, r8
    rcx = v6191;

    // 0x180f09903: mov r9, r8
    r9 = v6191;

    // 0x180f0990a: shr r9, cl
    r9 = v6206;

    // 0x180f0991b: mov rcx, r9
    rcx = v6231;

    // 0x180f09947: add rcx, rsi
    rcx = v6302;

    // 0x180f09961: mov rax, qword ptr [rbp - 0x90]
    rax = v3972;

    // 0x180f09968: mov r9, rax
    r9 = v6324;

    // 0x180f0996b: xor r9, r8
    r9 = t2;

    // 0x180f0996e: imul r9, r8
    r9 = t3;

    // 0x180f09972: mov rcx, r9
    rcx = v6335;

    // 0x180f09975: shr rcx, 0x3c
    rcx = t4;

    // 0x180f09979: mov r15, r9
    r15 = v6335;

    // 0x180f0997c: shr r15, 0x20
    r15 = t5;

    // 0x180f09980: shr r15, cl
    r15 = t6;

    // 0x180f09983: xor r15, r9
    r15 = t7;

    // 0x180f09990: mov r13, rax
    r13 = v6324;

    // 0x180f09993: xor r13, r9
    r13 = t8;

    // 0x180f09996: imul r13, r9
    r13 = t9;

    // 0x180f0999a: mov rcx, r13
    rcx = v6382;

    // 0x180f0999d: shr rcx, 0x3c
    rcx = t10;

    // 0x180f099a1: mov r10, r13
    r10 = v6382;

    // 0x180f099a4: shr r10, 0x20
    r10 = t11;

    // 0x180f099a8: shr r10, cl
    r10 = t12;

    // 0x180f099ab: imul r15, r8
    r15 = t13;

    // 0x180f099af: xor r10, r13
    r10 = t14;

    // 0x180f099b2: imul r10, r9
    r10 = t15;

    // 0x180f099b6: xor r10, r15
    r10 = t16;

    // 0x180f099c3: mov r9, rax
    r9 = v6324;

    // 0x180f099c6: xor r9, r8
    r9 = t17;

    // 0x180f099c9: imul r9, r8
    r9 = t18;

    // 0x180f099cd: mov rcx, r9
    rcx = v6444;

    // 0x180f099d0: shr rcx, 0x3c
    rcx = t19;

    // 0x180f099d4: mov r13, r9
    r13 = v6444;

    // 0x180f099d7: shr r13, 0x20
    r13 = t20;

    // 0x180f099db: shr r13, cl
    r13 = t21;

    // 0x180f099e8: xor rcx, r10
    rcx = t22;

    // 0x180f099eb: xor r13, r9
    r13 = t23;

    // 0x180f099ee: imul r13, r8
    r13 = t24;

    // 0x180f099f2: xor r13, r15
    r13 = t25;

    // 0x180f099ff: xor r10, r13
    r10 = t26;

    // 0x180f09a02: or r10, rcx
    r10 = t27;

    // 0x180f09a0f: mov r9, rax
    r9 = v6324;

    // 0x180f09a12: xor r9, r8
    r9 = t28;

    // 0x180f09a15: imul r9, r8
    r9 = t29;

    // 0x180f09a19: mov rcx, r9
    rcx = v6527;

    // 0x180f09a1c: shr rcx, 0x3c
    rcx = t30;

    // 0x180f09a20: mov r13, r9
    r13 = v6527;

    // 0x180f09a23: shr r13, 0x20
    r13 = t31;

    // 0x180f09a27: shr r13, cl
    r13 = t32;

    // 0x180f09a2a: xor r13, r9
    r13 = t33;

    // 0x180f09a2d: imul r13, r8
    r13 = t34;

    // 0x180f09a31: xor r13, r15
    r13 = t35;

    // 0x180f09a3e: xor rcx, r13
    rcx = t36;

    // 0x180f09a41: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x180f09a48: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3305;

    // 0x180f09a5a: or rcx, r10
    rcx = t37;

    // 0x180f09a5d: sete r8b
    r8 = t38;

    // 0x180f09a6b: xor rax, r9
    rax = t39;

    // 0x180f09a6e: imul rax, r9
    rax = t40;

    // 0x180f09a72: mov rcx, rax
    rcx = v6627;

    // 0x180f09a75: shr rcx, 0x3c
    rcx = t41;

    // 0x180f09a79: mov r10, rax
    r10 = v6627;

    // 0x180f09a7c: shr r10, 0x20
    r10 = t42;

    // 0x180f09a80: shr r10, cl
    r10 = t43;

    // 0x180f09a86: xor r10, rax
    r10 = t44;

    // 0x180f09a89: imul r10, r9
    r10 = t45;

    // 0x180f09a8d: xor r10, r15
    r10 = t46;

    // 0x180f09a90: sub r10, r14
    r10 = t47;

    // 0x180f09a93: sub r10, r12
    r10 = t48;

    // 0x180f09a96: sub r10, qword ptr [rbp - 0xc8]
    r10 = t49;

    // 0x180f09a9d: sub r10, rsi
    r10 = v6697;

    // 0x180f09aa0: sub r10, r11
    r10 = v6705;

    // 0x180f09aad: add rax, r10
    rax = t50;

    // 0x180f09aba: add r14, rsi
    r14 = v6739;

    // 0x180f09abd: add r14, r11
    r14 = v6747;

    // 0x180f09ad1: add r14, rax
    r14 = v6769;

    // 0x180f09ae2: mov rdx, rdi
    rdx = v6583;

    // 0x180f09ae8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4077;

    // 0x180f09aef: mov rcx, rdi
    rcx = v6807;

    // 0x180f09af2: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3985;

    // 0x180f09af9: sub rcx, rsi
    rcx = t51;

    // 0x180f09afc: add rcx, rax
    rcx = t52;

    // 0x180f09b09: add rax, rcx
    rax = t53;

    // 0x180f09b0c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4941;

    // 0x180f09b10: or rcx, qword ptr [rbp - 0xd8]
    rcx = v5038;

    // 0x180f09b17: mov r14, qword ptr [rbp - 0x30]
    r14 = v5598;

    // 0x180f09b1b: mov r9, qword ptr [rbp - 0xd0]
    r9 = v5166;

    // 0x180f09b22: or r9, r14
    r9 = v6848;

    // 0x180f09b25: or rcx, r9
    rcx = v6852;

    // 0x180f09b28: mov r9, rcx
    r9 = v6859;

    // 0x180f09b3c: mov r10, rdx
    r10 = v6798;

    // 0x180f09b3f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2792;

    // 0x180f09b43: sub rdx, rsi
    rdx = t54;

    // 0x180f09b46: add rdx, rcx
    rdx = t55;

    // 0x180f09b4d: sub rdx, rax
    rdx = v6900;

    // 0x180f09b5a: add r15, rdx
    r15 = t56;

    // 0x180f09b5d: mov r12, qword ptr [rbp - 0x10]
    r12 = v5748;

    // 0x180f09b61: imul r15, r12
    r15 = v6922;

    // 0x180f09b65: add r15, rax
    r15 = v6932;

    // 0x180f09b68: or rbx, r13
    rbx = v6596;

    // 0x180f09b6b: mov rcx, rsi
    rcx = v6811;

    // 0x180f09b6e: add rcx, r15
    rcx = t57;

    // 0x180f09b71: mov rdx, rbx
    rdx = v6944;

    // 0x180f09b74: mov r13, qword ptr [rbp - 0x20]
    r13 = v6021;

    // 0x180f09b78: or rdx, r13
    rdx = v6963;

    // 0x180f09b7b: mov r11, qword ptr [rbp - 8]
    r11 = v6160;

    // 0x180f09b7f: or rdx, r11
    rdx = v6965;

    // 0x180f09b86: neg r15
    r15 = t58;

    // 0x180f09b89: imul r15, rdx
    r15 = v6992;

    // 0x180f09b8d: add r15, rcx
    r15 = t59;

    // 0x180f09b9a: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4436;

    // 0x180f09ba1: add rcx, rax
    rcx = v7012;

    // 0x180f09bcc: mov rax, rdi
    rax = v6807;

    // 0x180f09bcf: sub rax, rdx
    rax = t60;

    // 0x180f09bd2: mov r9, qword ptr [rbp - 0x40]
    r9 = v5418;

    // 0x180f09bd6: mov rcx, r9
    rcx = v7104;

    // 0x180f09bd9: imul rcx, rax
    rcx = v7096;

    // 0x180f09bdd: lea rsi, [rdx + rcx]
    rsi = t61;

    // 0x180f09be1: mov r8, qword ptr [rbp - 0x70]
    r8 = v4011;

    // 0x180f09be5: sub r8, rsi
    r8 = t62;

    // 0x180f09be8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4038;

    // 0x180f09bec: sub rdi, rsi
    rdi = t63;

    // 0x180f09bef: mov r10, r8
    r10 = v7116;

    // 0x180f09bf6: sub rdi, r10
    rdi = v7126;

    // 0x180f09bf9: imul rdi, r12
    rdi = v7140;

    // 0x180f09bfd: sub r8, r10
    r8 = v7116;

    // 0x180f09c00: sub r8, rdi
    r8 = t64;

    // 0x180f09c03: sub rax, rcx
    rax = t65;

    // 0x180f09c06: sub rax, r10
    rax = v7168;

    // 0x180f09c09: add r10, rdx
    r10 = v7087;

    // 0x180f09c0c: add r10, rcx
    r10 = t66;

    // 0x180f09c0f: or r11, r13
    r11 = v6963;

    // 0x180f09c12: mov rcx, r8
    rcx = v7160;

    // 0x180f09c15: imul rcx, r11
    rcx = v7207;

    // 0x180f09c1d: sub rax, rcx
    rax = t67;

    // 0x180f09c20: sub rax, rdi
    rax = t68;

    // 0x180f09c23: add r10, rdi
    r10 = t69;

    // 0x180f09c26: add r10, rcx
    r10 = t70;

    // 0x180f09c2d: add r10, rax
    r10 = v7248;

    // 0x180f09c30: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4103;

    // 0x180f09c37: mov rcx, rsi
    rcx = v7268;

    // 0x180f09c3a: xor rcx, qword ptr [rbp - 0xb0]
    rcx = t71;

    // 0x180f09c45: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3972;

    // 0x180f09c4c: sub rcx, rdi
    rcx = t72;

    // 0x180f09c4f: mov rdx, r9
    rdx = v7104;

    // 0x180f09c52: imul rdx, rcx
    rdx = v7292;

    // 0x180f09c56: lea rax, [rdi + rdx]
    rax = t73;

    // 0x180f09c5a: mov r12, qword ptr [rbp - 0x120]
    r12 = v4024;

    // 0x180f09c61: sub r12, rax
    r12 = t74;

    // 0x180f09c6e: mov r13, qword ptr [rbp - 0x50]
    r13 = v2794;

    // 0x180f09c75: sub r9, rax
    r9 = t75;

    // 0x180f09c78: mov r8, r14
    r8 = v6848;

    // 0x180f09c7f: sub r9, r8
    r9 = v7329;

    // 0x180f09c8c: add rax, r9
    rax = t76;

    // 0x180f09c8f: mov r14, qword ptr [rbp - 0x10]
    r14 = v5748;

    // 0x180f09c93: imul rax, r14
    rax = v7353;

    // 0x180f09c97: sub r12, r8
    r12 = v7310;

    // 0x180f09c9a: sub r12, rax
    r12 = t77;

    // 0x180f09c9d: sub rcx, rdx
    rcx = t78;

    // 0x180f09ca0: sub rcx, r8
    rcx = v7383;

    // 0x180f09ca3: add r8, rdi
    r8 = v7290;

    // 0x180f09ca6: add r8, rdx
    r8 = t79;

    // 0x180f09ca9: mov rdx, r12
    rdx = v7375;

    // 0x180f09cac: imul rdx, r11
    rdx = v7415;

    // 0x180f09cb0: sub rcx, rdx
    rcx = t80;

    // 0x180f09cb3: sub rcx, rax
    rcx = t81;

    // 0x180f09cb6: add r8, rax
    r8 = t82;

    // 0x180f09cb9: add r8, rdx
    r8 = t83;

    // 0x180f09cc0: mov r11, rbx
    r11 = v6944;

    // 0x180f09cc3: add r8, rcx
    r8 = v7445;

    // 0x180f09ce0: xor rcx, rsi
    rcx = t84;

    // 0x180f09ce3: mov rax, qword ptr [rbp - 0x128]
    rax = v4064;

    // 0x180f09cea: sub rcx, rax
    rcx = t85;

    // 0x180f09cf2: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2865;

    // 0x180f09cf6: mov r13, rdx
    r13 = v7507;

    // 0x180f09cf9: sub r13, rax
    r13 = t86;

    // 0x180f09cfc: sub r13, rcx
    r13 = v7511;

    // 0x180f09cff: imul r13, r14
    r13 = v7519;

    // 0x180f09d03: add r13, rcx
    r13 = v7527;

    // 0x180f09d06: add rax, r13
    rax = t87;

    // 0x180f09d09: neg r13
    r13 = t88;

    // 0x180f09d0c: imul r13, qword ptr [rbp - 0x28]
    r13 = v7547;

    // 0x180f09d11: add r13, rax
    r13 = t89;

    // 0x180f09d1e: mov rdi, rdx
    rdi = v7507;

    // 0x180f09d21: xor rdi, r9
    rdi = v7567;

    // 0x180f09d28: mov rcx, rdi
    rcx = v7578;

    // 0x180f09d2f: mov rsi, rdi
    rsi = v7578;

    // 0x180f09d43: mov rbx, rdx
    rbx = v7507;

    // 0x180f09d46: xor rdx, r12
    rdx = v7607;

    // 0x180f09d4d: mov rcx, rdx
    rcx = v7618;

    // 0x180f09d54: mov rax, rdx
    rax = v7618;

    // 0x180f09d8a: mov rdx, rbx
    rdx = v7609;

    // 0x180f09d8d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4077;

    // 0x180f09d94: sub rdx, rcx
    rdx = t90;

    // 0x180f09d97: imul rdx, r14
    rdx = v7695;

    // 0x180f09d9b: add rcx, rdx
    rcx = t91;

    // 0x180f09d9e: sub rax, rcx
    rax = t92;

    // 0x180f09da1: mov rsi, rcx
    rsi = v7707;

    // 0x180f09dae: add rcx, rax
    rcx = t93;

    // 0x180f09db1: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7727;

    // 0x180f09db6: add rsi, rcx
    rsi = t94;

    // 0x180f09db9: add rcx, rdx
    rcx = t95;

    // 0x180f09dbc: mov rax, qword ptr [rbp - 8]
    rax = v6160;

    // 0x180f09dc4: or rax, r11
    rax = v7457;

    // 0x180f09dc7: neg rcx
    rcx = t96;

    // 0x180f09dce: add rcx, rsi
    rcx = v7739;

    // 0x180f09ddb: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2794;

    // 0x180f09de2: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4090;

    // 0x180f09e04: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2822;

    // 0x180f09e0b: or rdi, r9
    rdi = v7844;

    // 0x180f09e0e: or rdi, r11
    rdi = v7457;

    // 0x180f09e11: or rdi, qword ptr [rbp - 0x70]
    rdi = v7200;

    // 0x180f09e15: imul rdi, rsi
    rdi = v7818;

    // 0x180f09e29: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5525;

    // 0x180f09e37: mov rbx, qword ptr [rbp - 0x78]
    rbx = v7272;

    // 0x180f09e3b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4103;

    // 0x180f09e42: sub rbx, r14
    rbx = t97;

    // 0x180f09e45: mov rdi, r9
    rdi = v7844;

    // 0x180f09e54: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3251;

    // 0x180f09e5b: or rsi, qword ptr [rbp - 0x148]
    rsi = v3173;

    // 0x180f09e66: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6136;

    // 0x180f09e7e: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x180f09e85: mov r9, qword ptr [rbp - 0x38]
    r9 = v6777;

    // 0x180f09eb7: setne cl
    rcx = t98;

    // 0x180f09eba: or cl, dil
    rcx = t98;

    // 0x180f09ed6: mov r10, qword ptr [rbp - 0x80]
    r10 = v7457;

    // 0x180f09eda: or rax, r10
    rax = v8100;

    // 0x180f09ee1: add rax, r14
    rax = v7900;

    // 0x180f09eec: mov rax, qword ptr [rbp - 0x48]
    rax = v2865;

    // 0x180f09ef0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4436;

    // 0x180f09ef7: sub rax, rcx
    rax = v8132;

    // 0x180f09efa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6974;

    // 0x180f09efe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5748;

    // 0x180f09f09: add rdx, rcx
    rdx = v8134;

    // 0x180f09f14: mov rdx, qword ptr [rbp - 0x110]
    rdx = v5627;

    // 0x180f09f1b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5726;

    // 0x180f09f32: mov r8, qword ptr [rbp - 0x20]
    r8 = v6021;

    // 0x180f09f36: imul rax, r8
    rax = v8192;

    // 0x180f09f3a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6231;

    // 0x180f09f44: mov rsi, rcx
    rsi = v8216;

    // 0x180f09f6b: mov r9, qword ptr [rbp - 8]
    r9 = v6160;

    // 0x180f09f73: add rax, rcx
    rax = v8254;

    // 0x180f09f88: mov rax, qword ptr [rbp - 0x40]
    rax = v5418;

    // 0x180f09f8c: imul rcx, rax
    rcx = v8287;

    // 0x180f09fa1: imul rdx, rax
    rdx = v8303;

    // 0x180f09fbd: sub rdx, rax
    rdx = v8305;

    // 0x180f09fcd: imul rsi, rdi
    rsi = v8341;

    // 0x180f09fe1: imul rdi, r8
    rdi = v8363;

    // 0x180f09ff9: sub rdx, r8
    rdx = v8375;

    // 0x180f0a00d: add rax, rcx
    rax = v8295;

    // 0x180f0a016: add rax, r8
    rax = v8435;

    // 0x180f0a019: add rax, r9
    rax = v8443;

    // 0x180f0a034: pop rbp
    rbp = v2057;

    // 0x180b3d41c: mov rbp, rsp
    rbp = v8490;

    // 0x180b3d426: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180b3d432: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8159;

    // 0x180b3d441: mov r13, qword ptr [r12 + 0x198]
    r13 = v8268;

    // 0x180b3d47f: mov r8, rcx
    r8 = v8597;

    // 0x180b3d49f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v7004;

    // 0x180b3d4a4: add rcx, rax
    rcx = t99;

    // 0x180b3d4ae: add rax, qword ptr [r12 + 0xc8]
    rax = t100;

    // 0x180b3d4fe: mov r10, r8
    r10 = v8603;

    // 0x180b3d53e: mov rbx, r8
    rbx = v8806;

    // 0x180b3d545: mov rdi, r14
    rdi = v8540;

    // 0x180b3d581: sub rdi, r8
    rdi = v8896;

    // 0x180b3d594: add rcx, r8
    rcx = v8922;

    // 0x180b3d59b: add rcx, r9
    rcx = v8930;

    // 0x180b3d5af: mov r11, qword ptr [r12 + 0x120]
    r11 = v8113;

    // 0x180b3d5c0: mov r15d, r11d
    r15 = t101;

    // 0x180b3d5c3: and r15d, ebx
    r15 = t102;

    // 0x180b3d5c6: mov r8, r12
    r8 = v7969;

    // 0x180b3d5cf: mov edi, r11d
    rdi = t103;

    // 0x180b3d5d2: and edi, r12d
    rdi = t104;

    // 0x180b3d5d5: add edi, edi
    rdi = t105;

    // 0x180b3d5d7: add r12d, r11d
    r12 = t106;

    // 0x180b3d5da: and r12d, ebx
    r12 = t107;

    // 0x180b3d5dd: neg edi
    rdi = t108;

    // 0x180b3d5df: lea r9d, [r11 + rdi]
    r9 = t109;

    // 0x180b3d5e3: add r9d, 0xc3d1a61
    r9 = t110;

    // 0x180b3d5ea: and r9d, ebx
    r9 = t111;

    // 0x180b3d5ed: mov rdi, r11
    rdi = v8970;

    // 0x180b3d5f0: shr rdi, 0x1e
    rdi = t112;

    // 0x180b3d5f4: mov r10d, edi
    r10 = t113;

    // 0x180b3d5f7: and r10d, ebx
    r10 = t114;

    // 0x180b3d5fa: mov r14, r11
    r14 = v8970;

    // 0x180b3d5fd: shr r14, 0x1d
    r14 = t115;

    // 0x180b3d608: and r14d, 0x2d8f004a
    r14 = t116;

    // 0x180b3d615: seta r11b
    r11 = t117;

    // 0x180b3d61c: adc edi, 0x16c78025
    rdi = t118;

    // 0x180b3d629: mov r15, qword ptr [r8]
    r15 = v7971;

    // 0x180b3d633: mov r15, qword ptr [r8 + 8]
    r15 = v2059;

    // 0x180b3d63b: mov r15, qword ptr [r8 + 0x50]
    r15 = v2234;

    // 0x180b3d646: mov r15, qword ptr [r8 + 0x78]
    r15 = v7260;

    // 0x180b3d651: mov r15, qword ptr [r8 + 0x80]
    r15 = v7459;

    // 0x180b3d65f: mov r15, qword ptr [r8 + 0xa0]
    r15 = v2055;

    // 0x180b3d66d: mov r12, qword ptr [r8 + 0xb8]
    r12 = v2054;

    // 0x180b3d67b: mov r15, qword ptr [r8 + 0xf0]
    r15 = v7787;

    // 0x180b3d686: mov r15, qword ptr [r8 + 0xf8]
    r15 = v7881;

    // 0x180b3d694: mov r15, qword ptr [r8 + 0x138]
    r15 = v2053;

    // 0x180b3d6ae: mov edx, edi
    rdx = t118;

    // 0x180b3d6b0: sub edx, r14d
    rdx = t119;

    // 0x180b3d6b3: sub edx, r11d
    rdx = t120;

    // 0x180b3d6b6: mov esi, edx
    rsi = t120;

    // 0x180b3d6b8: shl rdx, 0x1e
    rdx = t121;

    // 0x180b3d6bc: or r9, rdx
    r9 = t122;

    // 0x180b3d6bf: and esi, ebx
    rsi = t123;

    // 0x180b3d6c1: and edi, ebx
    rdi = t124;

    // 0x180b3d6c3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8970;

    // 0x180b3d6c7: mov rdx, rbx
    rdx = v9348;

    // 0x180b3d6ca: shr rdx, 0x3c
    rdx = t125;

    // 0x180b3d6ce: shr rbx, 0x3b
    rbx = t126;

    // 0x180b3d6d2: and bl, 6
    rbx = t127;

    // 0x180b3d6d5: or r14d, r11d
    r14 = t128;

    // 0x180b3d6d8: neg r14d
    r14 = t129;

    // 0x180b3d6e2: sete r14b
    r14 = t130;

    // 0x180b3d6e6: and r11b, r14b
    r11 = t131;

    // 0x180b3d6eb: seta sil
    rsi = t132;

    // 0x180b3d6ef: or sil, r11b
    rsi = t133;

    // 0x180b3d6f2: or sil, bl
    rsi = t134;

    // 0x180b3d6fc: adc dl, 0
    rdx = t135;

    // 0x180b3d709: and rdi, r9
    rdi = t136;

    // 0x180b3d70c: sub dl, sil
    rdx = t137;

    // 0x180b3d70f: add dl, 3
    rdx = t138;

    // 0x180b3d712: movzx eax, dl
    rax = t139;

    // 0x180b3d715: shl rax, 0x3c
    rax = t140;

    // 0x180b3d719: or rdi, rax
    rdi = t141;

    // 0x180b3d723: mov rax, rdi
    rax = v9493;

    // 0x180b3d726: mov rsi, qword ptr [rbp - 8]
    rsi = v8952;

    // 0x180b3d72a: sub rax, rsi
    rax = t142;

    // 0x180b3d737: add rdx, rax
    rdx = t143;

    // 0x180b3d74c: add rax, rdx
    rax = v9543;

    // 0x180b3d76a: mov r10, qword ptr [rbp - 0x20]
    r10 = v8823;

    // 0x180b3d76e: mov rax, r10
    rax = v9577;

    // 0x180b3d781: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8806;

    // 0x180b3d789: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8512;

    // 0x180b3d790: add rdi, rcx
    rdi = v9607;

    // 0x180b3d7a4: mov r8, r13
    r8 = v8538;

    // 0x180b3d7a7: mov rdi, r10
    rdi = v9577;

    // 0x180b3d7aa: mov rax, r10
    rax = v9577;

    // 0x180b3d7c4: add r9, rcx
    r9 = v9671;

    // 0x180b3d7d8: mov rax, r10
    rax = v9577;

    // 0x180b3d7f2: add r9, rcx
    r9 = v9731;

    // 0x180b3d806: mov rax, r10
    rax = v9577;

    // 0x180b3d820: add r13, rcx
    r13 = v9791;

    // 0x180b3d830: mov rax, r10
    rax = v9577;

    // 0x180b3d84a: add r12, rcx
    r12 = v9840;

    // 0x180b3d85a: mov r9, r8
    r9 = v9643;

    // 0x180b3d85d: mov rax, rdi
    rax = v9645;

    // 0x180b3d877: add r10, rcx
    r10 = v9891;

    // 0x180b3d887: mov r14, r9
    r14 = v9865;

    // 0x180b3d88e: mov rcx, rdi
    rcx = v9645;

    // 0x180b3d8b9: mov rdi, r9
    rdi = v9961;

    // 0x180b3d8bc: xor rdi, rsi
    rdi = v9963;

    // 0x180b3d8c3: mov rcx, rdi
    rcx = v9974;

    // 0x180b3d8ca: mov rdx, rdi
    rdx = v9974;

    // 0x180b3d8d4: add r8, rax
    r8 = v9953;

    // 0x180b3d8e8: mov rsi, r9
    rsi = v9961;

    // 0x180b3d8eb: xor rsi, rax
    rsi = v10022;

    // 0x180b3d8f2: mov rcx, rsi
    rcx = v10033;

    // 0x180b3d8f9: mov r11, rsi
    r11 = v10033;

    // 0x180b3d924: mov rdx, r9
    rdx = v9961;

    // 0x180b3d92b: xor rdx, rsi
    rdx = v10089;

    // 0x180b3d932: mov rcx, rdx
    rcx = v10111;

    // 0x180b3d939: mov rdi, rdx
    rdi = v10111;

    // 0x180b3d988: or rcx, rax
    rcx = v10082;

    // 0x180b3d998: xor r9, r14
    r9 = v10231;

    // 0x180b3d99f: mov rcx, r9
    rcx = v10240;

    // 0x180b3d9a6: mov rax, r9
    rax = v10240;

    // 0x180b3d9d1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9615;

    // 0x180b3d9ea: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9679;

    // 0x180b3da03: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9739;

    // 0x180b3da6a: imul rdi, r14
    rdi = v10207;

    // 0x180b3da6e: mov rax, qword ptr [rbp - 0x78]
    rax = v8776;

    // 0x180b3da72: mov r8, qword ptr [rbp - 0x10]
    r8 = v8603;

    // 0x180b3da76: or rax, r8
    rax = v10420;

    // 0x180b3da7c: imul rsi, rax
    rsi = v10431;

    // 0x180b3da94: mov r11d, dword ptr [rax + r15]
    r11 = t144;

    // 0x180b3daa2: mov r12, qword ptr [rbp - 0x70]
    r12 = v9865;

    // 0x180b3dab6: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8706;

    // 0x180b3db13: mov rsi, r9
    rsi = v10335;

    // 0x180b3db16: xor rsi, rdx
    rsi = v10588;

    // 0x180b3db1d: mov rcx, rsi
    rcx = v10599;

    // 0x180b3db24: mov rax, rsi
    rax = v10599;

    // 0x180b3db38: mov r8, r9
    r8 = v10335;

    // 0x180b3db3b: mov r10, r9
    r10 = v10335;

    // 0x180b3db3e: xor r8, rdi
    r8 = v10628;

    // 0x180b3db45: mov rcx, r8
    rcx = v10641;

    // 0x180b3db4c: mov r9, r8
    r9 = v10641;

    // 0x180b3db7e: mov rdi, r10
    rdi = v10632;

    // 0x180b3db81: xor rdi, rsi
    rdi = v10709;

    // 0x180b3db88: mov rcx, rdi
    rcx = v10720;

    // 0x180b3db8f: mov r8, rdi
    r8 = v10720;

    // 0x180b3dbba: mov r8, r10
    r8 = v10632;

    // 0x180b3dbc4: xor r8, rsi
    r8 = v10776;

    // 0x180b3dbcb: mov rcx, r8
    rcx = v10798;

    // 0x180b3dbd2: mov r9, r8
    r9 = v10798;

    // 0x180b3dc06: mov r8, r10
    r8 = v10632;

    // 0x180b3dc09: xor r8, rdi
    r8 = v10870;

    // 0x180b3dc10: mov rcx, r8
    rcx = v10881;

    // 0x180b3dc17: mov r9, r8
    r9 = v10881;

    // 0x180b3dc50: mov rsi, qword ptr [rbp - 8]
    rsi = v9961;

    // 0x180b3dc54: xor rsi, rax
    rsi = v10958;

    // 0x180b3dc5b: mov rcx, rsi
    rcx = v10969;

    // 0x180b3dc62: mov rdx, rsi
    rdx = v10969;

    // 0x180b3dc81: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8806;

    // 0x180b3dc95: sub r13, r10
    r13 = v11049;

    // 0x180b3dca3: mov rax, qword ptr [rbp - 0x90]
    rax = v9159;

    // 0x180b3dcaa: add rax, r10
    rax = v11071;

    // 0x180b3dcb1: add r10, r13
    r10 = v11067;

    // 0x180b3dcb4: mov rax, rdx
    rax = v11009;

    // 0x180b3dcb7: sub rax, r10
    rax = v11100;

    // 0x180b3dcd1: mov rdi, r11
    rdi = v10470;

    // 0x180b3dcd4: xor rdi, rsi
    rdi = t145;

    // 0x180b3dcd7: imul rdi, rsi
    rdi = t146;

    // 0x180b3dcdb: mov rcx, rdi
    rcx = v11131;

    // 0x180b3dcde: shr rcx, 0x3c
    rcx = t147;

    // 0x180b3dce2: mov rdx, rdi
    rdx = v11131;

    // 0x180b3dce5: shr rdx, 0x20
    rdx = t148;

    // 0x180b3dce9: shr rdx, cl
    rdx = t149;

    // 0x180b3dcf6: mov r8, r11
    r8 = v10470;

    // 0x180b3dcf9: xor r11, r9
    r11 = t150;

    // 0x180b3dcfc: imul r11, r9
    r11 = t151;

    // 0x180b3dd00: mov rcx, r11
    rcx = v11171;

    // 0x180b3dd03: shr rcx, 0x3c
    rcx = t152;

    // 0x180b3dd07: mov rax, r11
    rax = v11171;

    // 0x180b3dd0a: shr rax, 0x20
    rax = t153;

    // 0x180b3dd0e: shr rax, cl
    rax = t154;

    // 0x180b3dd11: xor rdx, rdi
    rdx = t155;

    // 0x180b3dd14: imul rdx, rsi
    rdx = t156;

    // 0x180b3dd18: xor rax, r11
    rax = t157;

    // 0x180b3dd1b: imul rax, r9
    rax = t158;

    // 0x180b3dd1f: xor rdx, rax
    rdx = t159;

    // 0x180b3dd2c: xor rsi, rdx
    rsi = t160;

    // 0x180b3dd39: mov r11, r8
    r11 = v11162;

    // 0x180b3dd3c: mov rdi, r8
    rdi = v11162;

    // 0x180b3dd3f: xor rdi, rdx
    rdi = t161;

    // 0x180b3dd42: imul rdi, rdx
    rdi = t162;

    // 0x180b3dd46: mov rcx, rdi
    rcx = v11251;

    // 0x180b3dd49: shr rcx, 0x3c
    rcx = t163;

    // 0x180b3dd4d: mov r9, rdi
    r9 = v11251;

    // 0x180b3dd50: shr r9, 0x20
    r9 = t164;

    // 0x180b3dd54: shr r9, cl
    r9 = t165;

    // 0x180b3dd57: xor r9, rdi
    r9 = t166;

    // 0x180b3dd5a: imul r9, rdx
    r9 = t167;

    // 0x180b3dd5e: xor r9, rax
    r9 = t168;

    // 0x180b3dd6b: xor rcx, r9
    rcx = t169;

    // 0x180b3dd6e: mov rdx, r14
    rdx = v10401;

    // 0x180b3dd71: mov r8, rbx
    r8 = v11029;

    // 0x180b3dd7f: or rcx, rsi
    rcx = t170;

    // 0x180b3dd82: sete dl
    rdx = t171;

    // 0x180b3dd8f: mov rdi, r11
    rdi = v11240;

    // 0x180b3dd92: mov rbx, r11
    rbx = v11240;

    // 0x180b3dd9c: xor rdi, rsi
    rdi = t172;

    // 0x180b3dd9f: imul rdi, rsi
    rdi = t173;

    // 0x180b3dda3: mov rcx, rdi
    rcx = v11366;

    // 0x180b3dda6: shr rcx, 0x3c
    rcx = t174;

    // 0x180b3ddaa: mov r9, rdi
    r9 = v11366;

    // 0x180b3ddad: shr r9, 0x20
    r9 = t175;

    // 0x180b3ddb1: shr r9, cl
    r9 = t176;

    // 0x180b3ddb4: xor r9, rdi
    r9 = t177;

    // 0x180b3ddb7: imul r9, rsi
    r9 = t178;

    // 0x180b3ddbe: mov r11, r8
    r11 = v11406;

    // 0x180b3ddc1: xor r9, rax
    r9 = t179;

    // 0x180b3ddd3: sete dl
    rdx = t180;

    // 0x180b3ddd6: mov r8, rdx
    r8 = v11439;

    // 0x180b3dde3: mov rdi, rbx
    rdi = v11346;

    // 0x180b3dde6: xor rdi, rsi
    rdi = t181;

    // 0x180b3dde9: imul rdi, rsi
    rdi = t182;

    // 0x180b3dded: mov rcx, rdi
    rcx = v11454;

    // 0x180b3ddf0: shr rcx, 0x3c
    rcx = t183;

    // 0x180b3ddf4: mov rdx, rdi
    rdx = v11454;

    // 0x180b3ddf7: shr rdx, 0x20
    rdx = t184;

    // 0x180b3ddfb: shr rdx, cl
    rdx = t185;

    // 0x180b3de05: mov r9, r8
    r9 = v11485;

    // 0x180b3de0c: xor rdx, rdi
    rdx = t186;

    // 0x180b3de0f: imul rdx, rsi
    rdx = t187;

    // 0x180b3de13: xor rdx, rax
    rdx = t188;

    // 0x180b3de16: add r10, r15
    r10 = v11329;

    // 0x180b3de19: sub rdx, r10
    rdx = v11516;

    // 0x180b3de26: mov r8, qword ptr [rbp - 0x58]
    r8 = v9172;

    // 0x180b3de2a: mov rdi, r8
    rdi = v11541;

    // 0x180b3de2d: xor rdi, rsi
    rdi = t189;

    // 0x180b3de30: imul rdi, rsi
    rdi = t190;

    // 0x180b3de34: mov rcx, rdi
    rcx = v11552;

    // 0x180b3de37: shr rcx, 0x3c
    rcx = t191;

    // 0x180b3de3b: mov r14, rdi
    r14 = v11552;

    // 0x180b3de3e: shr r14, 0x20
    r14 = t192;

    // 0x180b3de42: shr r14, cl
    r14 = t193;

    // 0x180b3de4f: add rax, rdx
    rax = t194;

    // 0x180b3de60: sub r11, r10
    r11 = v11595;

    // 0x180b3de63: sub r11, rax
    r11 = v11597;

    // 0x180b3de66: xor r14, rdi
    r14 = t195;

    // 0x180b3de69: imul r14, rsi
    r14 = t196;

    // 0x180b3de77: mov rsi, r8
    rsi = v11541;

    // 0x180b3de7a: xor rsi, rdx
    rsi = t197;

    // 0x180b3de7d: imul rsi, rdx
    rsi = t198;

    // 0x180b3de81: mov rcx, rsi
    rcx = v11635;

    // 0x180b3de84: shr rcx, 0x3c
    rcx = t199;

    // 0x180b3de88: mov rdi, rsi
    rdi = v11635;

    // 0x180b3de8b: shr rdi, 0x20
    rdi = t200;

    // 0x180b3de8f: shr rdi, cl
    rdi = t201;

    // 0x180b3de92: xor rdi, rsi
    rdi = t202;

    // 0x180b3de95: imul rdi, rdx
    rdi = t203;

    // 0x180b3de99: xor rdi, r14
    rdi = t204;

    // 0x180b3dea6: xor rdx, rdi
    rdx = t205;

    // 0x180b3deb3: mov r9, r8
    r9 = v11541;

    // 0x180b3deb6: xor r9, rdi
    r9 = t206;

    // 0x180b3deb9: imul r9, rdi
    r9 = t207;

    // 0x180b3debd: mov rcx, r9
    rcx = v11702;

    // 0x180b3dec0: shr rcx, 0x3c
    rcx = t208;

    // 0x180b3dec4: mov rsi, r9
    rsi = v11702;

    // 0x180b3dec7: shr rsi, 0x20
    rsi = t209;

    // 0x180b3decb: shr rsi, cl
    rsi = t210;

    // 0x180b3dece: xor rsi, r9
    rsi = t211;

    // 0x180b3ded1: imul rsi, rdi
    rsi = t212;

    // 0x180b3ded5: xor rsi, r14
    rsi = t213;

    // 0x180b3dee2: mov r9, r8
    r9 = v11541;

    // 0x180b3dee5: xor r9, rdi
    r9 = t214;

    // 0x180b3dee8: imul r9, rdi
    r9 = t215;

    // 0x180b3deec: mov rcx, r9
    rcx = v11760;

    // 0x180b3deef: shr rcx, 0x3c
    rcx = t216;

    // 0x180b3def3: mov rbx, r9
    rbx = v11760;

    // 0x180b3def6: shr rbx, 0x20
    rbx = t217;

    // 0x180b3defa: shr rbx, cl
    rbx = t218;

    // 0x180b3df07: xor rcx, rsi
    rcx = t219;

    // 0x180b3df0a: or rcx, rdx
    rcx = t220;

    // 0x180b3df0d: xor rbx, r9
    rbx = t221;

    // 0x180b3df10: imul rbx, rdi
    rbx = t222;

    // 0x180b3df14: xor rbx, r14
    rbx = t223;

    // 0x180b3df21: xor rdx, rbx
    rdx = t224;

    // 0x180b3df24: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8603;

    // 0x180b3df34: mov rbx, rsi
    rbx = v11843;

    // 0x180b3df3b: or rdx, rcx
    rdx = t225;

    // 0x180b3df43: sete cl
    rcx = t226;

    // 0x180b3df48: mov rdi, rcx
    rdi = v11873;

    // 0x180b3df55: mov rsi, r8
    rsi = v11541;

    // 0x180b3df58: xor rsi, rdx
    rsi = t227;

    // 0x180b3df5b: imul rsi, rdx
    rsi = t228;

    // 0x180b3df5f: mov rcx, rsi
    rcx = v11893;

    // 0x180b3df62: shr rcx, 0x3c
    rcx = t229;

    // 0x180b3df66: mov r9, rsi
    r9 = v11893;

    // 0x180b3df69: shr r9, 0x20
    r9 = t230;

    // 0x180b3df6d: shr r9, cl
    r9 = t231;

    // 0x180b3df70: xor r9, rsi
    r9 = t232;

    // 0x180b3df73: imul r9, rdx
    r9 = t233;

    // 0x180b3df77: xor r9, r14
    r9 = t234;

    // 0x180b3df81: mov rcx, r9
    rcx = v11933;

    // 0x180b3df84: sub rcx, r10
    rcx = v11951;

    // 0x180b3df87: sub rcx, rax
    rcx = v11953;

    // 0x180b3df8a: sub rcx, r11
    rcx = v11961;

    // 0x180b3df97: add rdx, rcx
    rdx = t235;

    // 0x180b3df9a: add r13, qword ptr [rbp - 0x38]
    r13 = v11073;

    // 0x180b3df9e: add r13, r15
    r13 = v11987;

    // 0x180b3dfa1: add r13, rax
    r13 = v11995;

    // 0x180b3dfa4: add r13, r11
    r13 = v12003;

    // 0x180b3dfb8: add r13, rdx
    r13 = v12025;

    // 0x180b3dfbf: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10318;

    // 0x180b3dfc6: sub r8, rcx
    r8 = v11541;

    // 0x180b3dfc9: mov r13, qword ptr [rbp - 0x18]
    r13 = v11485;

    // 0x180b3dfcd: or r13, qword ptr [rbp - 8]
    r13 = v11311;

    // 0x180b3dfd1: mov rdx, r13
    rdx = v12064;

    // 0x180b3dfd4: or rdx, qword ptr [rbp - 0x20]
    rdx = v11031;

    // 0x180b3dfdf: mov r14, rbx
    r14 = v11849;

    // 0x180b3dfe2: or r14, rdi
    r14 = v11880;

    // 0x180b3dfec: or rdx, r14
    rdx = v12093;

    // 0x180b3dff7: add r8, rcx
    r8 = v12052;

    // 0x180b3e00b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8630;

    // 0x180b3e012: sub rdx, rcx
    rdx = t236;

    // 0x180b3e01f: add rax, rdx
    rax = t237;

    // 0x180b3e043: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8567;

    // 0x180b3e047: or rcx, r15
    rcx = v12212;

    // 0x180b3e04a: or rcx, rdi
    rcx = v12214;

    // 0x180b3e051: imul rax, rcx
    rax = v12173;

    // 0x180b3e055: add r11, rax
    r11 = t238;

    // 0x180b3e05d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8970;

    // 0x180b3e061: mov ecx, esi
    rcx = t239;

    // 0x180b3e063: and ecx, eax
    rcx = t240;

    // 0x180b3e065: add ecx, ecx
    rcx = t241;

    // 0x180b3e067: lea edx, [rsi + rax]
    rdx = t242;

    // 0x180b3e06f: and edx, ebx
    rdx = t243;

    // 0x180b3e071: neg ecx
    rcx = t244;

    // 0x180b3e073: lea r10d, [rsi + rcx]
    r10 = t245;

    // 0x180b3e077: add r10d, 0x606e61a
    r10 = t246;

    // 0x180b3e07e: and r10d, ebx
    r10 = t247;

    // 0x180b3e081: mov rcx, rsi
    rcx = v12253;

    // 0x180b3e084: mov r8, rsi
    r8 = v12253;

    // 0x180b3e087: shr rcx, 0x1c
    rcx = t248;

    // 0x180b3e08b: and ecx, 0xff4bb06
    rcx = t249;

    // 0x180b3e095: setb sil
    rsi = t250;

    // 0x180b3e09f: seta r12b
    r12 = t251;

    // 0x180b3e0a3: mov rax, qword ptr [rbp - 0xf0]
    rax = v9088;

    // 0x180b3e0aa: add eax, esi
    rax = t252;

    // 0x180b3e0b1: add edx, eax
    rdx = t253;

    // 0x180b3e0b3: mov edi, edx
    rdi = t253;

    // 0x180b3e0b5: and edi, ebx
    rdi = t254;

    // 0x180b3e0b7: sub edx, ecx
    rdx = t255;

    // 0x180b3e0b9: sub edx, r12d
    rdx = t256;

    // 0x180b3e0bc: and ebx, edx
    rbx = t257;

    // 0x180b3e0be: shl rdx, 0x1d
    rdx = t258;

    // 0x180b3e0c2: or r10, rdx
    r10 = t259;

    // 0x180b3e0c5: mov rdx, r8
    rdx = v12319;

    // 0x180b3e0c8: mov r9, r8
    r9 = v12319;

    // 0x180b3e0cb: shr r9, 0x3a
    r9 = t260;

    // 0x180b3e0cf: shr rdx, 0x39
    rdx = t261;

    // 0x180b3e0d3: and dl, 3
    rdx = t262;

    // 0x180b3e0db: sete al
    rax = t263;

    // 0x180b3e0de: and sil, al
    rsi = t264;

    // 0x180b3e0e8: setb al
    rax = t265;

    // 0x180b3e0eb: or al, sil
    rax = t266;

    // 0x180b3e0ee: or ecx, r12d
    rcx = t267;

    // 0x180b3e0f1: neg ecx
    rcx = t268;

    // 0x180b3e0f9: sete cl
    rcx = t269;

    // 0x180b3e0fc: and r12b, cl
    r12 = t270;

    // 0x180b3e101: mov rbx, qword ptr [rbp - 0x100]
    rbx = v8996;

    // 0x180b3e108: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12033;

    // 0x180b3e10f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v12133;

    // 0x180b3e11b: seta cl
    rcx = t271;

    // 0x180b3e11e: or cl, r12b
    rcx = t272;

    // 0x180b3e121: add cl, dl
    rcx = t273;

    // 0x180b3e123: add al, r9b
    rax = t274;

    // 0x180b3e130: and rdx, r10
    rdx = t275;

    // 0x180b3e133: sub al, cl
    rax = t276;

    // 0x180b3e135: inc al
    rax = t277;

    // 0x180b3e137: movzx eax, al
    rax = t278;

    // 0x180b3e13a: shl rax, 0x3a
    rax = t279;

    // 0x180b3e13e: or rdx, rax
    rdx = t280;

    // 0x180b3e141: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8776;

    // 0x180b3e145: or rdi, r15
    rdi = v12649;

    // 0x180b3e148: or rdi, r13
    rdi = v12651;

    // 0x180b3e14b: mov r8, qword ptr [rbp - 0x110]
    r8 = v9198;

    // 0x180b3e152: sub r8, rdx
    r8 = t281;

    // 0x180b3e155: mov rax, rdi
    rax = v12658;

    // 0x180b3e158: imul rax, r8
    rax = v12667;

    // 0x180b3e166: mov r13, qword ptr [rbp - 0x70]
    r13 = v9865;

    // 0x180b3e16d: sub rcx, rdx
    rcx = t282;

    // 0x180b3e170: sub rcx, rax
    rcx = t283;

    // 0x180b3e17d: add rsi, rcx
    rsi = t284;

    // 0x180b3e180: lea rcx, [rax + rdx]
    rcx = t285;

    // 0x180b3e184: mov rdx, r8
    rdx = v12667;

    // 0x180b3e18a: mov r9, qword ptr [rbp - 0x28]
    r9 = v11843;

    // 0x180b3e192: add rcx, rsi
    rcx = v12718;

    // 0x180b3e195: sub rdx, rsi
    rdx = v12722;

    // 0x180b3e198: mov r12, qword ptr [rbp - 0xa8]
    r12 = v11880;

    // 0x180b3e1a3: add rdx, rcx
    rdx = v12736;

    // 0x180b3e1c4: mov rsi, qword ptr [rbp - 0x120]
    rsi = v9211;

    // 0x180b3e1cb: mov r8, qword ptr [rbp - 0xb0]
    r8 = v11240;

    // 0x180b3e1d2: sub rsi, r8
    rsi = t286;

    // 0x180b3e1d5: mov rcx, rdi
    rcx = v12658;

    // 0x180b3e1d8: imul rcx, rsi
    rcx = v12800;

    // 0x180b3e1dc: mov rdx, rax
    rdx = v12788;

    // 0x180b3e1df: sub rdx, r8
    rdx = t287;

    // 0x180b3e1e2: sub rdx, rcx
    rdx = t288;

    // 0x180b3e1e5: sub rsi, rcx
    rsi = t289;

    // 0x180b3e1e8: add rcx, r8
    rcx = t290;

    // 0x180b3e1ef: add rcx, rdx
    rcx = v12840;

    // 0x180b3e1f2: sub rsi, rdx
    rsi = v12832;

    // 0x180b3e1f9: add rsi, rcx
    rsi = v12852;

    // 0x180b3e203: mov rdx, qword ptr [rbp - 0x128]
    rdx = v9224;

    // 0x180b3e20a: sub rdx, r8
    rdx = t291;

    // 0x180b3e20d: mov rcx, rdi
    rcx = v12658;

    // 0x180b3e210: or rcx, r14
    rcx = v12901;

    // 0x180b3e213: imul rcx, rdx
    rcx = v12893;

    // 0x180b3e217: add rcx, r8
    rcx = t292;

    // 0x180b3e221: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9237;

    // 0x180b3e228: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10369;

    // 0x180b3e22f: sub rcx, rdx
    rcx = v12933;

    // 0x180b3e237: add rcx, rdx
    rcx = v12935;

    // 0x180b3e249: add r14, qword ptr [rbp - 0x40]
    r14 = v8512;

    // 0x180b3e261: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8649;

    // 0x180b3e268: sub rsi, rcx
    rsi = t293;

    // 0x180b3e275: add rdx, rsi
    rdx = t294;

    // 0x180b3e278: imul rdx, qword ptr [rbp - 0x68]
    rdx = v13012;

    // 0x180b3e291: add rsi, rdx
    rsi = t295;

    // 0x180b3e2a5: mov r8, qword ptr [rbp - 0x80]
    r8 = v9250;

    // 0x180b3e2a9: imul rcx, r8
    rcx = t296;

    // 0x180b3e2ad: mov r10, qword ptr [rbp - 0xe8]
    r10 = v10301;

    // 0x180b3e2b4: sub r8, r10
    r8 = v13063;

    // 0x180b3e2b7: mov rsi, r8
    rsi = v13071;

    // 0x180b3e2ba: mov r14, qword ptr [rbp - 0x20]
    r14 = v11031;

    // 0x180b3e2c6: sub rcx, rdx
    rcx = v13065;

    // 0x180b3e2c9: mov r15, qword ptr [rbp - 8]
    r15 = v11311;

    // 0x180b3e2d1: sub r8, rsi
    r8 = v13071;

    // 0x180b3e2d4: sub r8, rcx
    r8 = v13103;

    // 0x180b3e2d7: sub rax, r10
    rax = v12788;

    // 0x180b3e2da: sub rax, rsi
    rax = v13119;

    // 0x180b3e2dd: add rdx, rcx
    rdx = v13099;

    // 0x180b3e2e0: sub rax, rcx
    rax = v13127;

    // 0x180b3e2ed: mov rdi, r14
    rdi = v13081;

    // 0x180b3e30c: lea r10, [rdi + rcx]
    r10 = v13165;

    // 0x180b3e317: mov r14, r15
    r14 = v13097;

    // 0x180b3e31e: sub rdi, r10
    rdi = v13161;

    // 0x180b3e32b: add r9, rdi
    r9 = v13191;

    // 0x180b3e32e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11485;

    // 0x180b3e33a: add rdx, rsi
    rdx = v13207;

    // 0x180b3e33d: sub rax, rsi
    rax = v13143;

    // 0x180b3e340: sub r8, rsi
    r8 = v13111;

    // 0x180b3e343: mov r15, qword ptr [rbp - 0x28]
    r15 = v11843;

    // 0x180b3e34b: add rdx, rax
    rdx = v13237;

    // 0x180b3e34e: sub r8, rax
    r8 = v13227;

    // 0x180b3e355: add r8, rdx
    r8 = v13241;

    // 0x180b3e35f: mov rax, qword ptr [rbp - 0x148]
    rax = v9263;

    // 0x180b3e366: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10339;

    // 0x180b3e36d: sub rax, rdx
    rax = v13280;

    // 0x180b3e370: mov r8, qword ptr [rbp - 0x10]
    r8 = v12111;

    // 0x180b3e378: add rax, rdx
    rax = v13282;

    // 0x180b3e382: mov rax, qword ptr [rbp - 0x60]
    rax = v8970;

    // 0x180b3e386: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10632;

    // 0x180b3e38d: sub rax, rdx
    rax = v13317;

    // 0x180b3e394: add rax, rdx
    rax = v13319;

    // 0x180b3e39e: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9276;

    // 0x180b3e3a5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10354;

    // 0x180b3e3a9: sub rdx, rcx
    rdx = v13352;

    // 0x180b3e3ac: mov rax, qword ptr [rbp - 0xb8]
    rax = v12073;

    // 0x180b3e3b7: mov rsi, qword ptr [rbp - 0x138]
    rsi = v9493;

    // 0x180b3e3be: sub rsi, rcx
    rsi = v13370;

    // 0x180b3e3c1: add rcx, rax
    rcx = v13366;

    // 0x180b3e3c4: sub rsi, rax
    rsi = v13372;

    // 0x180b3e3c7: sub rdx, rax
    rdx = v13356;

    // 0x180b3e3ce: add rcx, rsi
    rcx = v13404;

    // 0x180b3e3d1: sub rdx, rsi
    rdx = v13396;

    // 0x180b3e3d8: add rdx, rcx
    rdx = v13408;

    // 0x180b3e3e2: imul eax, dword ptr [rbp - 0x80], 0x4a85b88b
    rax = t297;

    // 0x180b3e3e9: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8525;

    // 0x180b3e3f0: sub rdx, rax
    rdx = t298;

    // 0x180b3e3f7: add rdx, rax
    rdx = v13448;

    // 0x180b3e401: mov rdx, qword ptr [rbp - 0x90]
    rdx = v9159;

    // 0x180b3e408: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10384;

    // 0x180b3e40c: sub rdx, rsi
    rdx = v13485;

    // 0x180b3e40f: mov r8, qword ptr [rbp - 0xd0]
    r8 = v11009;

    // 0x180b3e42a: add rdx, qword ptr [rbp - 0xc0]
    rdx = t299;

    // 0x180b3e431: add rsi, rax
    rsi = v13517;

    // 0x180b3e434: sub rdx, rax
    rdx = v13521;

    // 0x180b3e441: add rax, rdx
    rax = t300;

    // 0x180b3e448: add rax, rsi
    rax = v13529;

    // 0x180b3e47d: mov rsi, qword ptr [rbp - 0x158]
    rsi = v9185;

    // 0x180b3e492: sub rdi, r9
    rdi = v13183;

    // 0x180b3e49f: add rax, rdi
    rax = v13647;

    // 0x180b3e4a6: sub rdi, rax
    rdi = v13639;

    // 0x180b3e4b3: add rdx, rdi
    rdx = v13669;

    // 0x180b3e4ba: add r11, rsi
    r11 = v13610;

    // 0x180b3e4bd: add r11, r10
    r11 = v13683;

    // 0x180b3e4c0: add r11, r9
    r11 = v13691;

    // 0x180b3e4c3: add r11, rax
    r11 = v13699;

    // 0x180b3e4c6: add r11, rdx
    r11 = v13707;

    // 0x180b3e4da: mov r12, rbx
    r12 = v12543;

    // 0x180b3e4e4: pop rbp
    rbp = v8485;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v13589;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v13620;

    // 0x180390c4e: mov rsp, r12
    rsp = v13741;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t301;
    zmm0 = t302;
    zmm0 = t303;
    zmm0 = t304;
    zmm0 = t305;
    zmm0 = t306;

    // 0x180390c85: mov r12, rsp
    r12 = v14559;

    // 0x1811c79db: mov rbp, rsp
    rbp = v14651;

    // 0x1811c79e5: mov rax, qword ptr [r12]
    rax = v14591;

    // 0x1811c79f6: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v14612;

    // 0x1811c7a5c: mov rdx, r13
    rdx = v14795;

    // 0x1811c7a62: mov rsi, rdx
    rsi = v14799;

    // 0x1811c7a78: imul r8, rcx
    r8 = v14819;

    // 0x1811c7a82: mov rsi, qword ptr [r12 + 0x38]
    rsi = v12243;

    // 0x1811c7a97: mov rax, qword ptr [r12 + 0x78]
    rax = v12758;

    // 0x1811c7aa0: mov rax, qword ptr [r12 + 0x80]
    rax = v12872;

    // 0x1811c7aac: mov r10, qword ptr [r12 + 0xa0]
    r10 = v12914;

    // 0x1811c7af5: mov r9, qword ptr [r12 + 0x170]
    r9 = t307;

    // 0x1811c7b2b: mov r9, rdx
    r9 = v14799;

    // 0x1811c7b3e: imul r10, rcx
    r10 = v15017;

    // 0x1811c7b63: mov r9, rdx
    r9 = v14799;

    // 0x1811c7b76: imul r10, rcx
    r10 = v15079;

    // 0x1811c7b9b: mov r8, rdx
    r8 = v14799;

    // 0x1811c7bae: imul r9, rcx
    r9 = v15141;

    // 0x1811c7bd3: mov rdi, rdx
    rdi = v14799;

    // 0x1811c7be6: imul r8, rcx
    r8 = v15203;

    // 0x1811c7c0b: mov rdi, rdx
    rdi = v14799;

    // 0x1811c7c1e: imul r8, rcx
    r8 = v15265;

    // 0x1811c7c32: mov rax, qword ptr [rbp - 0x18]
    rax = v14686;

    // 0x1811c7c47: mov rdi, rdx
    rdi = v14799;

    // 0x1811c7c5a: imul r8, rcx
    r8 = v15329;

    // 0x1811c7cc0: imul rdi, rcx
    rdi = v15400;

    // 0x1811c7cdd: mov rdi, r13
    rdi = v14795;

    // 0x1811c7cf0: imul r8, rcx
    r8 = v15500;

    // 0x1811c7d05: mov rax, qword ptr [rbp - 0x40]
    rax = v14875;

    // 0x1811c7d09: lea r8d, [rax + 0x10]
    r8 = t308;

    // 0x1811c7d12: and r8d, edx
    r8 = t309;

    // 0x1811c7d15: mov rsi, rax
    rsi = v15533;

    // 0x1811c7d18: shr rsi, 0x1d
    rsi = t310;

    // 0x1811c7d23: setb r9b
    r9 = t311;

    // 0x1811c7d27: lea r10d, [r9 + rsi]
    r10 = t312;

    // 0x1811c7d2b: mov rdi, r10
    rdi = v15575;

    // 0x1811c7d2e: shl rdi, 0x1d
    rdi = t313;

    // 0x1811c7d32: or r8, rdi
    r8 = t314;

    // 0x1811c7d35: mov rdi, rax
    rdi = v15533;

    // 0x1811c7d38: shr rdi, 0x3a
    rdi = t315;

    // 0x1811c7d43: sete bl
    rbx = t316;

    // 0x1811c7d46: and r9b, bl
    r9 = t317;

    // 0x1811c7d49: add r9b, dil
    r9 = t318;

    // 0x1811c7d4c: movzx r10d, r9b
    r10 = t319;

    // 0x1811c7d50: shl r10, 0x3a
    r10 = t320;

    // 0x1811c7d5e: and r8, r9
    r8 = t321;

    // 0x1811c7d61: or r8, r10
    r8 = t322;

    // 0x1811c7d7e: mov r10, r13
    r10 = v14795;

    // 0x1811c7d81: sub r10, r8
    r10 = t323;

    // 0x1811c7d84: imul r10, rcx
    r10 = v15674;

    // 0x1811c7d8c: lea r8d, [rax + 0x18]
    r8 = t324;

    // 0x1811c7d90: and r8d, edx
    r8 = t325;

    // 0x1811c7d99: setb bl
    rbx = t326;

    // 0x1811c7d9c: add esi, ebx
    rsi = t327;

    // 0x1811c7d9e: mov r10, rsi
    r10 = v15726;

    // 0x1811c7da1: shl r10, 0x1d
    r10 = t328;

    // 0x1811c7da5: or r8, r10
    r8 = t329;

    // 0x1811c7dae: sete sil
    rsi = t330;

    // 0x1811c7db2: and bl, sil
    rbx = t331;

    // 0x1811c7db5: add bl, dil
    rbx = t332;

    // 0x1811c7db8: and r8, r9
    r8 = t333;

    // 0x1811c7dbb: movzx esi, bl
    rsi = t334;

    // 0x1811c7dbe: shl rsi, 0x3a
    rsi = t335;

    // 0x1811c7dc2: or r8, rsi
    r8 = t336;

    // 0x1811c7dc5: mov rsi, r13
    rsi = v14795;

    // 0x1811c7dc8: sub rsi, r8
    rsi = t337;

    // 0x1811c7dcb: imul rsi, rcx
    rsi = v15801;

    // 0x1811c7dcf: mov rsi, qword ptr [rsi + r8]
    rsi = v15664;

    // 0x1811c7dd3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14686;

    // 0x1811c7de0: mov rdi, rdx
    rdi = v15815;

    // 0x1811c7de3: mov r9, rdx
    r9 = v15815;

    // 0x1811c7df4: mov r8, rdi
    r8 = v15854;

    // 0x1811c7dfb: or rcx, r8
    rcx = v15819;

    // 0x1811c7e30: mov r11, rsi
    r11 = v15813;

    // 0x1811c7e3a: mov rcx, r11
    rcx = v15943;

    // 0x1811c7e41: mov r10, r11
    r10 = v15943;

    // 0x1811c7e4b: or rdi, r8
    rdi = v15918;

    // 0x1811c7e5f: mov r11, rsi
    r11 = v15813;

    // 0x1811c7e69: mov rcx, r11
    rcx = v16001;

    // 0x1811c7e70: mov r8, r11
    r8 = v16001;

    // 0x1811c7e9b: mov rbx, rsi
    rbx = v15813;

    // 0x1811c7ea5: mov rcx, rbx
    rcx = v16068;

    // 0x1811c7eac: mov r10, rbx
    r10 = v16068;

    // 0x1811c7eca: mov rbx, rsi
    rbx = v15813;

    // 0x1811c7ed4: mov rcx, rbx
    rcx = v16126;

    // 0x1811c7edb: mov r14, rbx
    r14 = v16126;

    // 0x1811c7f0c: mov r8, rax
    r8 = v15533;

    // 0x1811c7f0f: sub r8, rdi
    r8 = t338;

    // 0x1811c7f19: sub rcx, rax
    rcx = t339;

    // 0x1811c7f23: mov r11, rsi
    r11 = v15813;

    // 0x1811c7f2a: mov rbx, rsi
    rbx = v15813;

    // 0x1811c7faa: add rcx, r8
    rcx = v16200;

    // 0x1811c7fad: mov r9, qword ptr [rbp - 0x10]
    r9 = v14759;

    // 0x1811c7fb1: imul rcx, r9
    rcx = v16474;

    // 0x1811c7fb8: lea rdx, [rcx + rdi]
    rdx = t340;

    // 0x1811c7fbc: sub r13, rcx
    r13 = t341;

    // 0x1811c7fbf: imul r13, qword ptr [rbp - 0x50]
    r13 = v16498;

    // 0x1811c7fcb: mov r12, qword ptr [r13 + rdx]
    r12 = v15664;

    // 0x1811c7fda: mov rsi, r12
    rsi = v16521;

    // 0x1811c7fe4: mov rcx, rsi
    rcx = v16534;

    // 0x1811c7feb: mov rax, rsi
    rax = v16534;

    // 0x1811c8006: mov rsi, r12
    rsi = v16521;

    // 0x1811c8010: mov rcx, rsi
    rcx = v16585;

    // 0x1811c8017: mov r10, rsi
    r10 = v16585;

    // 0x1811c802b: mov r8, r12
    r8 = v16521;

    // 0x1811c8035: mov rcx, r8
    rcx = v16625;

    // 0x1811c803c: mov rbx, r8
    rbx = v16625;

    // 0x1811c806c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14699;

    // 0x1811c80a7: mov rsi, r12
    rsi = v16521;

    // 0x1811c80b1: mov rcx, rsi
    rcx = v16794;

    // 0x1811c80b8: mov rdi, rsi
    rdi = v16794;

    // 0x1811c80f1: mov rsi, r12
    rsi = v16521;

    // 0x1811c80fb: mov rcx, rsi
    rcx = v16881;

    // 0x1811c8102: mov rbx, rsi
    rbx = v16881;

    // 0x1811c8138: mov rsi, qword ptr [rbp - 0x38]
    rsi = v14888;

    // 0x1811c813c: mov rax, rsi
    rax = v16959;

    // 0x1811c813f: xor rax, r9
    rax = t342;

    // 0x1811c8142: imul rax, r9
    rax = t343;

    // 0x1811c8146: mov rcx, rax
    rcx = v16970;

    // 0x1811c8149: shr rcx, 0x3c
    rcx = t344;

    // 0x1811c814d: mov rbx, rax
    rbx = v16970;

    // 0x1811c8150: shr rbx, 0x20
    rbx = t345;

    // 0x1811c8154: shr rbx, cl
    rbx = t346;

    // 0x1811c8161: mov rdx, rsi
    rdx = v16959;

    // 0x1811c8164: mov rdi, rsi
    rdi = v16959;

    // 0x1811c8167: xor rdx, r8
    rdx = t347;

    // 0x1811c816a: imul rdx, r8
    rdx = t348;

    // 0x1811c816e: mov rcx, rdx
    rcx = v17012;

    // 0x1811c8171: shr rcx, 0x3c
    rcx = t349;

    // 0x1811c8175: mov rsi, rdx
    rsi = v17012;

    // 0x1811c8178: shr rsi, 0x20
    rsi = t350;

    // 0x1811c817c: shr rsi, cl
    rsi = t351;

    // 0x1811c817f: xor rbx, rax
    rbx = t352;

    // 0x1811c8182: imul rbx, r9
    rbx = t353;

    // 0x1811c8186: xor rsi, rdx
    rsi = t354;

    // 0x1811c8189: imul rsi, r8
    rsi = t355;

    // 0x1811c818d: xor rbx, rsi
    rbx = t356;

    // 0x1811c819a: xor rdx, rbx
    rdx = t357;

    // 0x1811c81a7: mov r8, rdi
    r8 = v17003;

    // 0x1811c81aa: xor r8, rax
    r8 = t358;

    // 0x1811c81ad: imul r8, rax
    r8 = t359;

    // 0x1811c81b1: mov rcx, r8
    rcx = v17090;

    // 0x1811c81b4: shr rcx, 0x3c
    rcx = t360;

    // 0x1811c81b8: mov r9, r8
    r9 = v17090;

    // 0x1811c81bb: shr r9, 0x20
    r9 = t361;

    // 0x1811c81bf: shr r9, cl
    r9 = t362;

    // 0x1811c81c2: xor r9, r8
    r9 = t363;

    // 0x1811c81c5: imul r9, rax
    r9 = t364;

    // 0x1811c81c9: xor r9, rsi
    r9 = t365;

    // 0x1811c81d6: xor rax, r9
    rax = t366;

    // 0x1811c81e3: mov r9, rdi
    r9 = v17003;

    // 0x1811c81e6: xor r9, r8
    r9 = t367;

    // 0x1811c81e9: imul r9, r8
    r9 = t368;

    // 0x1811c81ed: mov rcx, r9
    rcx = v17157;

    // 0x1811c81f0: shr rcx, 0x3c
    rcx = t369;

    // 0x1811c81f4: mov rbx, r9
    rbx = v17157;

    // 0x1811c81f7: shr rbx, 0x20
    rbx = t370;

    // 0x1811c81fb: shr rbx, cl
    rbx = t371;

    // 0x1811c81fe: or rax, rdx
    rax = t372;

    // 0x1811c8201: xor rbx, r9
    rbx = t373;

    // 0x1811c8204: imul rbx, r8
    rbx = t374;

    // 0x1811c8208: xor rbx, rsi
    rbx = t375;

    // 0x1811c8215: xor rcx, rbx
    rcx = t376;

    // 0x1811c8218: or rcx, rax
    rcx = t377;

    // 0x1811c821b: sete al
    rax = t378;

    // 0x1811c8222: or al, r14b
    rax = t378;

    // 0x1811c8225: movzx eax, al
    rax = t379;

    // 0x1811c8228: and eax, dword ptr [rbp - 0x10]
    rax = t380;

    // 0x1811c822f: or r11, r15
    r11 = v16955;

    // 0x1811c8232: or rax, r13
    rax = t381;

    // 0x1811c8239: or r10, rax
    r10 = t382;

    // 0x1811c8246: mov r15, qword ptr [rbp - 0x48]
    r15 = v14942;

    // 0x1811c824a: mov rsi, r15
    rsi = v17297;

    // 0x1811c824d: xor rsi, rdx
    rsi = v17295;

    // 0x1811c8254: mov rcx, rsi
    rcx = v17308;

    // 0x1811c825b: mov rdi, rsi
    rdi = v17308;

    // 0x1811c8265: or r11, r10
    r11 = t383;

    // 0x1811c8268: imul r11, qword ptr [rbp - 0x68]
    r11 = t384;

    // 0x1811c827e: mov rsi, r15
    rsi = v17297;

    // 0x1811c8281: xor rsi, rdx
    rsi = v17359;

    // 0x1811c8288: mov rcx, rsi
    rcx = v17370;

    // 0x1811c828f: mov r8, rsi
    r8 = v17370;

    // 0x1811c82ad: mov rsi, r15
    rsi = v17297;

    // 0x1811c82b0: xor rsi, rdx
    rsi = v17417;

    // 0x1811c82b7: mov rcx, rsi
    rcx = v17428;

    // 0x1811c82be: mov r9, rsi
    r9 = v17428;

    // 0x1811c82ec: mov rax, qword ptr [rbp - 0x50]
    rax = v14727;

    // 0x1811c82f2: mov r13, qword ptr [rbp - 0x30]
    r13 = v14699;

    // 0x1811c82f9: add r11, qword ptr [rbp - 0x28]
    r11 = t385;

    // 0x1811c8307: sub r8, r11
    r8 = t386;

    // 0x1811c830d: imul r8, rsi
    r8 = v17516;

    // 0x1811c8323: mov r10, r15
    r10 = v17297;

    // 0x1811c8326: mov rax, r15
    rax = v17297;

    // 0x1811c8329: xor r10, rdx
    r10 = v17546;

    // 0x1811c8330: mov rcx, r10
    rcx = v17559;

    // 0x1811c8337: mov r9, r10
    r9 = v17559;

    // 0x1811c8369: xor rax, rdx
    rax = v17625;

    // 0x1811c8370: mov rcx, rax
    rcx = v17634;

    // 0x1811c8377: mov r9, rax
    r9 = v17634;

    // 0x1811c8391: sub r9, r11
    r9 = t387;

    // 0x1811c8394: sub r9, r8
    r9 = t388;

    // 0x1811c83a1: add rax, r9
    rax = t389;

    // 0x1811c83a4: add r11, qword ptr [rbp - 0x60]
    r11 = t390;

    // 0x1811c83a8: add r11, r8
    r11 = t391;

    // 0x1811c83b5: add r8, r11
    r8 = t392;

    // 0x1811c83bc: add r8, rax
    r8 = v17734;

    // 0x1811c83bf: or r10, rsi
    r10 = v17524;

    // 0x1811c83c5: and r14b, byte ptr [rbp - 1]
    r14 = t393;

    // 0x1811c83c9: mov rcx, r13
    rcx = v17497;

    // 0x1811c83d3: or r14b, al
    r14 = t393;

    // 0x1811c83d6: and r14b, cl
    r14 = t394;

    // 0x1811c83d9: mov rax, qword ptr [rbp - 0x20]
    rax = v14970;

    // 0x1811c83dd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v14901;

    // 0x1811c83e4: sub rax, rcx
    rax = t395;

    // 0x1811c83e7: imul rax, r10
    rax = v17801;

    // 0x1811c83eb: add rax, rcx
    rax = t396;

    // 0x1811c83f2: movzx eax, r14b
    rax = t397;

    // 0x1811c83f6: or rax, r10
    rax = t398;

    // 0x1811c83f9: mov r15, qword ptr [rbp - 0xa8]
    r15 = v14914;

    // 0x1811c8400: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v14849;

    // 0x1811c8407: sub r15, rcx
    r15 = t399;

    // 0x1811c840a: imul r15, rax
    r15 = t400;

    // 0x1811c840e: add r15, rcx
    r15 = t401;

    // 0x1811c841b: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v14740;

    // 0x1811c844e: imul rdi, rax
    rdi = t402;

    // 0x1811c8452: add rsi, rdi
    rsi = t403;

    // 0x1811c845f: mov rdx, r12
    rdx = v16521;

    // 0x1811c8469: mov rcx, rdx
    rcx = v17924;

    // 0x1811c8470: mov r9, rdx
    r9 = v17924;

    // 0x1811c8477: shr r9, cl
    r9 = v17939;

    // 0x1811c8487: mov r11, r12
    r11 = v16521;

    // 0x1811c8491: mov rcx, r11
    rcx = v17971;

    // 0x1811c8498: mov rdx, r11
    rdx = v17971;

    // 0x1811c84ba: mov r11, r12
    r11 = v16521;

    // 0x1811c84c4: mov rcx, r11
    rcx = v18033;

    // 0x1811c84cb: mov rbx, r11
    rbx = v18033;

    // 0x1811c8506: mov r11, r12
    r11 = v16521;

    // 0x1811c8510: mov rcx, r11
    rcx = v18116;

    // 0x1811c8517: mov rbx, r11
    rbx = v18116;

    // 0x1811c8538: mov r11, qword ptr [rbp - 0x40]
    r11 = v14875;

    // 0x1811c853c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14686;

    // 0x1811c8540: sub rdx, r11
    rdx = t404;

    // 0x1811c8543: imul rdx, rax
    rdx = t405;

    // 0x1811c8547: add rdx, r11
    rdx = t406;

    // 0x1811c854a: mov rdi, rdx
    rdi = v18188;

    // 0x1811c8555: mov r14, qword ptr [rbp - 0xc0]
    r14 = v14927;

    // 0x1811c855c: mov rcx, r14
    rcx = v18214;

    // 0x1811c8566: or rbx, rcx
    rbx = v18212;

    // 0x1811c8573: mov rcx, rbx
    rcx = v18225;

    // 0x1811c8576: imul rcx, r9
    rcx = v18232;

    // 0x1811c857c: mov r13, qword ptr [rbp - 0x80]
    r13 = v16937;

    // 0x1811c8587: mov r13, qword ptr [rbp - 0x98]
    r13 = v14568;

    // 0x1811c8596: mov rdi, qword ptr [rbp - 0x20]
    rdi = v17813;

    // 0x1811c85b2: mov rdi, qword ptr [rbp - 0x90]
    rdi = v16768;

    // 0x1811c85c5: imul rdx, rbx
    rdx = v18326;

    // 0x1811c85cd: add r9, rdx
    r9 = v18328;

    // 0x1811c85d0: add rdx, r14
    rdx = v18328;

    // 0x1811c85d7: add rcx, r9
    rcx = v18236;

    // 0x1811c85da: sub rdx, r9
    rdx = v18344;

    // 0x1811c85f9: sub r9, rsi
    r9 = v18386;

    // 0x1811c85fc: mov rdi, qword ptr [rbp - 0x70]
    rdi = v17270;

    // 0x1811c8600: imul r9, rdi
    r9 = t407;

    // 0x1811c8604: or rdi, r10
    rdi = t408;

    // 0x1811c8607: imul rdi, rdx
    rdi = t409;

    // 0x1811c860b: add rdi, rcx
    rdi = t410;

    // 0x1811c8615: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14888;

    // 0x1811c8619: mov rdx, qword ptr [rbp - 0x48]
    rdx = v14942;

    // 0x1811c861d: sub rdx, rcx
    rdx = t411;

    // 0x1811c8620: imul rdx, rax
    rdx = t412;

    // 0x1811c8624: add rdx, rcx
    rdx = t413;

    // 0x1811c862e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v14957;

    // 0x1811c8635: sub r12, rcx
    r12 = t414;

    // 0x1811c8638: imul r12, qword ptr [rbp - 0x78]
    r12 = v18469;

    // 0x1811c863d: mov rax, r11
    rax = v18172;

    // 0x1811c8640: sub rax, rcx
    rax = t415;

    // 0x1811c8643: sub rax, r12
    rax = t416;

    // 0x1811c8646: imul rax, qword ptr [rbp - 0x10]
    rax = t417;

    // 0x1811c864b: add rax, r12
    rax = t418;

    // 0x1811c864e: add rcx, rax
    rcx = t419;

    // 0x1811c8651: neg rax
    rax = t420;

    // 0x1811c8654: imul rax, r10
    rax = v18519;

    // 0x1811c8658: add rax, rcx
    rax = t421;

    // 0x1811c8662: add rsi, qword ptr [rbp - 0x60]
    rsi = v14673;

    // 0x1811c8673: add rax, r9
    rax = t422;

    // 0x1811c8687: imul rax, r10
    rax = v18587;

    // 0x1811c869c: add rcx, r8
    rcx = t423;

    // 0x1811c869f: mov r12, r13
    r12 = v18256;

    // 0x1811c86a9: pop rbp
    rbp = v13751;

    // 0x1803a178e: mov rsp, r12
    rsp = v18619;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v18196;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12243;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12758;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12872;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v18280;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v17859;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13042;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v18413;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v18448;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18531;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803a179e: ret
    rsp = 0x7fff001ff0c0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t424;
    *(uint8_t*)0x7fff001fee4e = t425;
    *(uint8_t*)0x7fff001fee4d = t426;
    *(uint8_t*)0x7fff001fee4c = t427;
    *(uint8_t*)0x7fff001fee4b = t428;
    *(uint8_t*)0x7fff001fee4a = t429;
    *(uint8_t*)0x7fff001fee49 = t430;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t431;
    *(uint8_t*)0x7fff001fee7e = t432;
    *(uint8_t*)0x7fff001fee7d = t433;
    *(uint8_t*)0x7fff001fee7c = t434;
    *(uint8_t*)0x7fff001fee7b = t435;
    *(uint8_t*)0x7fff001fee7a = t436;
    *(uint8_t*)0x7fff001fee79 = t437;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t438;
    *(uint8_t*)0x7fff001fee26 = t439;
    *(uint8_t*)0x7fff001fee25 = t440;
    *(uint8_t*)0x7fff001fee24 = t441;
    *(uint8_t*)0x7fff001fee23 = t442;
    *(uint8_t*)0x7fff001fee22 = t443;
    *(uint8_t*)0x7fff001fee21 = t444;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t445;
    *(uint8_t*)0x7fff001feebe = t446;
    *(uint8_t*)0x7fff001feebd = t447;
    *(uint8_t*)0x7fff001feebc = t448;
    *(uint8_t*)0x7fff001feebb = t449;
    *(uint8_t*)0x7fff001feeba = t450;
    *(uint8_t*)0x7fff001feeb9 = t451;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t452;
    *(uint8_t*)0x7fff001feec6 = t453;
    *(uint8_t*)0x7fff001feec5 = t454;
    *(uint8_t*)0x7fff001feec4 = t455;
    *(uint8_t*)0x7fff001feec3 = t456;
    *(uint8_t*)0x7fff001feec2 = t457;
    *(uint8_t*)0x7fff001feec1 = t458;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t459;
    *(uint8_t*)0x7fff001feee6 = t460;
    *(uint8_t*)0x7fff001feee5 = t461;
    *(uint8_t*)0x7fff001feee4 = t462;
    *(uint8_t*)0x7fff001feee3 = t463;
    *(uint8_t*)0x7fff001feee2 = t464;
    *(uint8_t*)0x7fff001feee1 = t465;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t466;
    *(uint8_t*)0x7fff001feefe = t467;
    *(uint8_t*)0x7fff001feefd = t468;
    *(uint8_t*)0x7fff001feefc = t469;
    *(uint8_t*)0x7fff001feefb = t470;
    *(uint8_t*)0x7fff001feefa = t471;
    *(uint8_t*)0x7fff001feef9 = t472;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t473;
    *(uint8_t*)0x7fff001fef0e = t474;
    *(uint8_t*)0x7fff001fef0d = t475;
    *(uint8_t*)0x7fff001fef0c = t476;
    *(uint8_t*)0x7fff001fef0b = t477;
    *(uint8_t*)0x7fff001fef0a = t478;
    *(uint8_t*)0x7fff001fef09 = t479;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t487;
    *(uint8_t*)0x7fff001fef66 = t488;
    *(uint8_t*)0x7fff001fef65 = t489;
    *(uint8_t*)0x7fff001fef64 = t490;
    *(uint8_t*)0x7fff001fef63 = t491;
    *(uint8_t*)0x7fff001fef62 = t492;
    *(uint8_t*)0x7fff001fef61 = t493;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t494;
    *(uint8_t*)0x7fff001fef7e = t495;
    *(uint8_t*)0x7fff001fef7d = t496;
    *(uint8_t*)0x7fff001fef7c = t497;
    *(uint8_t*)0x7fff001fef7b = t498;
    *(uint8_t*)0x7fff001fef7a = t499;
    *(uint8_t*)0x7fff001fef79 = t500;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t501;
    *(uint8_t*)0x7fff001fefbe = t502;
    *(uint8_t*)0x7fff001fefbd = t503;
    *(uint8_t*)0x7fff001fefbc = t504;
    *(uint8_t*)0x7fff001fefbb = t505;
    *(uint8_t*)0x7fff001fefba = t506;
    *(uint8_t*)0x7fff001fefb9 = t507;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e2f3a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18022676c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18022677d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f08e2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t501;
    *(uint8_t*)0x7fff001fee36 = t502;
    *(uint8_t*)0x7fff001fee35 = t503;
    *(uint8_t*)0x7fff001fee34 = t504;
    *(uint8_t*)0x7fff001fee33 = t505;
    *(uint8_t*)0x7fff001fee32 = t506;
    *(uint8_t*)0x7fff001fee31 = t507;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f08e63: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2cdd3b1ebc7cf077;

    // 0x180f08e69: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2822;

    // 0x180f08e7c: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2cdd3b1ebc7cf078;

    // 0x180f08e82: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x180f08eda: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2949;

    // 0x180f08f24: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2865;

    // 0x180f08f64: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3026;

    // 0x180f08f91: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v3173;

    // 0x180f08fd5: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3251;

    // 0x180f08ffd: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xb4a68ff10d5f48b2;

    // 0x180f09003: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3305;

    // 0x180f09026: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3365;

    // 0x180f09081: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3286;

    // 0x180f0908e: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x180f0909c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3536;

    // 0x180f090d4: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3622;

    // 0x180f091bb: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x180f091df: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180f091e9: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3959;

    // 0x180f091f5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t508;
    *(uint8_t*)0x7fff001feda6 = t509;
    *(uint8_t*)0x7fff001feda5 = t510;
    *(uint8_t*)0x7fff001feda4 = t511;
    *(uint8_t*)0x7fff001feda3 = t512;
    *(uint8_t*)0x7fff001feda2 = t513;
    *(uint8_t*)0x7fff001feda1 = t514;
    *(uint64_t*)0x7fff001feda0 = v3972;

    // 0x180f09201: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t515;
    *(uint8_t*)0x7fff001fed1e = t516;
    *(uint8_t*)0x7fff001fed1d = t517;
    *(uint8_t*)0x7fff001fed1c = t518;
    *(uint8_t*)0x7fff001fed1b = t519;
    *(uint8_t*)0x7fff001fed1a = t520;
    *(uint8_t*)0x7fff001fed19 = t521;
    *(uint64_t*)0x7fff001fed18 = v3985;

    // 0x180f0920d: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3998;

    // 0x180f09219: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t522;
    *(uint8_t*)0x7fff001fedc6 = t523;
    *(uint8_t*)0x7fff001fedc5 = t524;
    *(uint8_t*)0x7fff001fedc4 = t525;
    *(uint8_t*)0x7fff001fedc3 = t526;
    *(uint8_t*)0x7fff001fedc2 = t527;
    *(uint8_t*)0x7fff001fedc1 = t528;
    *(uint64_t*)0x7fff001fedc0 = v4011;

    // 0x180f09225: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t529;
    *(uint8_t*)0x7fff001fed16 = t530;
    *(uint8_t*)0x7fff001fed15 = t531;
    *(uint8_t*)0x7fff001fed14 = t532;
    *(uint8_t*)0x7fff001fed13 = t533;
    *(uint8_t*)0x7fff001fed12 = t534;
    *(uint8_t*)0x7fff001fed11 = t535;
    *(uint64_t*)0x7fff001fed10 = v4024;

    // 0x180f0922c: mov eax, dword ptr [r12 + 0xa0]
    *(bytes<0>*)<sym> = t536;

    // 0x180f09234: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t537;
    *(uint8_t*)0x7fff001fedbe = t538;
    *(uint8_t*)0x7fff001fedbd = t539;
    *(uint8_t*)0x7fff001fedbc = t540;
    *(uint8_t*)0x7fff001fedbb = t463;
    *(uint8_t*)0x7fff001fedba = t464;
    *(uint8_t*)0x7fff001fedb9 = t465;
    *(uint64_t*)0x7fff001fedb8 = v4038;

    // 0x180f09240: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t541;
    *(uint8_t*)0x7fff001fedce = t542;
    *(uint8_t*)0x7fff001fedcd = t543;
    *(uint8_t*)0x7fff001fedcc = t544;
    *(uint8_t*)0x7fff001fedcb = t545;
    *(uint8_t*)0x7fff001fedca = t546;
    *(uint8_t*)0x7fff001fedc9 = t547;
    *(uint64_t*)0x7fff001fedc8 = v4051;

    // 0x180f0924c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t548;
    *(uint8_t*)0x7fff001fed0e = t549;
    *(uint8_t*)0x7fff001fed0d = t550;
    *(uint8_t*)0x7fff001fed0c = t551;
    *(uint8_t*)0x7fff001fed0b = t552;
    *(uint8_t*)0x7fff001fed0a = t553;
    *(uint8_t*)0x7fff001fed09 = t554;
    *(uint64_t*)0x7fff001fed08 = v4064;

    // 0x180f0925b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t555;
    *(uint8_t*)0x7fff001fed9e = t556;
    *(uint8_t*)0x7fff001fed9d = t557;
    *(uint8_t*)0x7fff001fed9c = t558;
    *(uint8_t*)0x7fff001fed9b = t559;
    *(uint8_t*)0x7fff001fed9a = t560;
    *(uint8_t*)0x7fff001fed99 = t561;
    *(uint64_t*)0x7fff001fed98 = v4077;

    // 0x180f0926a: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4090;

    // 0x180f09279: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t562;
    *(uint8_t*)0x7fff001fed96 = t563;
    *(uint8_t*)0x7fff001fed95 = t564;
    *(uint8_t*)0x7fff001fed94 = t565;
    *(uint8_t*)0x7fff001fed93 = t566;
    *(uint8_t*)0x7fff001fed92 = t567;
    *(uint8_t*)0x7fff001fed91 = t568;
    *(uint64_t*)0x7fff001fed90 = v4103;

    // 0x180f09288: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t569;
    *(uint8_t*)0x7fff001fedd6 = t570;
    *(uint8_t*)0x7fff001fedd5 = t571;
    *(uint8_t*)0x7fff001fedd4 = t572;
    *(uint8_t*)0x7fff001fedd3 = t573;
    *(uint8_t*)0x7fff001fedd2 = t574;
    *(uint8_t*)0x7fff001fedd1 = t575;
    *(uint64_t*)0x7fff001fedd0 = v4116;

    // 0x180f092e2: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x180f093c9: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v4436;

    // 0x180f093d3: cmp r10w, dx
    *(bytes<0>*)<sym> = 0x5;

    // 0x180f093e2: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f093f2: cmp r14w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09421: cmp r11b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x180f09427: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1;

    // 0x180f094dc: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f094e2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4941;

    // 0x180f09527: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f0952d: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5038;

    // 0x180f0956e: mov qword ptr [rcx + r15], r12
    *(uint8_t*)0x7fff001fece7 = t576;
    *(uint8_t*)0x7fff001fece6 = t577;
    *(uint8_t*)0x7fff001fece5 = t578;
    *(uint8_t*)0x7fff001fece4 = t579;
    *(uint8_t*)0x7fff001fece3 = t580;
    *(uint8_t*)0x7fff001fece2 = t581;
    *(uint8_t*)0x7fff001fece1 = t582;
    *(uint64_t*)0x7fff001fece0 = v5097;

    // 0x180f09575: mov dword ptr [rbp - 0x68], r10d
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x180f09592: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09599: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v5166;

    // 0x180f095a6: mov dword ptr [rbp - 0x84], ecx
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x180f095e3: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001fece7 = t583;
    *(uint8_t*)0x7fff001fece6 = t584;
    *(uint8_t*)0x7fff001fece5 = t585;
    *(uint8_t*)0x7fff001fece4 = t586;
    *(uint8_t*)0x7fff001fece3 = t587;
    *(uint8_t*)0x7fff001fece2 = t588;
    *(uint8_t*)0x7fff001fece1 = t589;
    *(uint64_t*)0x7fff001fece0 = v5234;

    // 0x180f0962d: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5318;

    // 0x180f09670: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5398;

    // 0x180f0967a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5418;

    // 0x180f096cc: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5525;

    // 0x180f09713: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5598;

    // 0x180f09721: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v5627;

    // 0x180f09768: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v5726;

    // 0x180f0977a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5748;

    // 0x180f09838: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v5961;

    // 0x180f09856: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v6001;

    // 0x180f09864: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6021;

    // 0x180f098ac: mov dword ptr [rcx + rax], ebx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180f098cc: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v6136;

    // 0x180f098e4: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6160;

    // 0x180f09917: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v6231;

    // 0x180f09924: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v6039;

    // 0x180f09ad4: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v6777;

    // 0x180f09b2b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6859;

    // 0x180f09b82: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6974;

    // 0x180f09bbc: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f09c19: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v7200;

    // 0x180f09c41: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t590;
    *(uint8_t*)0x7fff001fedbe = t591;
    *(uint8_t*)0x7fff001fedbd = t592;
    *(uint8_t*)0x7fff001fedbc = t593;
    *(uint8_t*)0x7fff001fedbb = t594;
    *(uint8_t*)0x7fff001fedba = t595;
    *(uint8_t*)0x7fff001fedb9 = t596;
    *(uint64_t*)0x7fff001fedb8 = v7272;

    // 0x180f09dc0: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v7457;

    // 0x180f09e89: mov qword ptr [r12], r9
    *(uint64_t*)0x7fff001fee40 = v7971;

    // 0x180f09e8d: mov qword ptr [r12 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t597;
    *(uint8_t*)0x7fff001fee7e = t598;
    *(uint8_t*)0x7fff001fee7d = t599;
    *(uint8_t*)0x7fff001fee7c = t600;
    *(uint8_t*)0x7fff001fee7b = t601;
    *(uint8_t*)0x7fff001fee7a = t602;
    *(uint8_t*)0x7fff001fee79 = t603;
    *(uint64_t*)0x7fff001fee78 = v7004;

    // 0x180f09e92: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t604;
    *(uint8_t*)0x7fff001feebe = t605;
    *(uint8_t*)0x7fff001feebd = t606;
    *(uint8_t*)0x7fff001feebc = t607;
    *(uint8_t*)0x7fff001feebb = t608;
    *(uint8_t*)0x7fff001feeba = t609;
    *(uint8_t*)0x7fff001feeb9 = t610;
    *(uint64_t*)0x7fff001feeb8 = v7260;

    // 0x180f09e97: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t611;
    *(uint8_t*)0x7fff001feec6 = t612;
    *(uint8_t*)0x7fff001feec5 = t613;
    *(uint8_t*)0x7fff001feec4 = t614;
    *(uint8_t*)0x7fff001feec3 = t615;
    *(uint8_t*)0x7fff001feec2 = t616;
    *(uint8_t*)0x7fff001feec1 = t617;
    *(uint64_t*)0x7fff001feec0 = v7459;

    // 0x180f09e9f: mov qword ptr [r12 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t618;
    *(uint8_t*)0x7fff001fef0e = t619;
    *(uint8_t*)0x7fff001fef0d = t620;
    *(uint8_t*)0x7fff001fef0c = t621;
    *(uint8_t*)0x7fff001fef0b = t622;
    *(uint8_t*)0x7fff001fef0a = t623;
    *(uint8_t*)0x7fff001fef09 = t624;
    *(uint64_t*)0x7fff001fef08 = v7559;

    // 0x180f09ea7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t625;
    *(uint8_t*)0x7fff001fef36 = t626;
    *(uint8_t*)0x7fff001fef35 = t627;
    *(uint8_t*)0x7fff001fef34 = t628;
    *(uint8_t*)0x7fff001fef33 = t629;
    *(uint8_t*)0x7fff001fef32 = t630;
    *(uint8_t*)0x7fff001fef31 = t631;
    *(uint64_t*)0x7fff001fef30 = v7787;

    // 0x180f09eaf: mov qword ptr [r12 + 0xf8], r11
    *(uint64_t*)0x7fff001fef38 = v7881;

    // 0x180f09ee4: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t632;
    *(uint8_t*)0x7fff001fef66 = t633;
    *(uint8_t*)0x7fff001fef65 = t634;
    *(uint8_t*)0x7fff001fef64 = t635;
    *(uint8_t*)0x7fff001fef63 = t636;
    *(uint8_t*)0x7fff001fef62 = t637;
    *(uint8_t*)0x7fff001fef61 = t638;
    *(uint64_t*)0x7fff001fef60 = v8113;

    // 0x180f09f0c: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8159;

    // 0x180f09f76: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8268;

    // 0x180b3d41b: push rbp
    *(uint8_t*)0x7fff001fee37 = t639;
    *(uint8_t*)0x7fff001fee36 = t640;
    *(uint8_t*)0x7fff001fee35 = t641;
    *(uint8_t*)0x7fff001fee34 = t642;
    *(uint8_t*)0x7fff001fee33 = t643;
    *(uint8_t*)0x7fff001fee32 = t644;
    *(uint8_t*)0x7fff001fee31 = t645;
    *(uint64_t*)0x7fff001fee30 = v8485;

    // 0x180b3d42e: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v8512;

    // 0x180b3d43a: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8525;

    // 0x180b3d45f: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb982cac90ec288ab;

    // 0x180b3d465: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v8567;

    // 0x180b3d475: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb982cac90ec288ac;

    // 0x180b3d4a7: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t646;
    *(uint8_t*)0x7fff001fed2e = t647;
    *(uint8_t*)0x7fff001fed2d = t648;
    *(uint8_t*)0x7fff001fed2c = t649;
    *(uint8_t*)0x7fff001fed2b = t650;
    *(uint8_t*)0x7fff001fed2a = t651;
    *(uint8_t*)0x7fff001fed29 = t652;
    *(uint64_t*)0x7fff001fed28 = v8630;

    // 0x180b3d4b6: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t653;
    *(uint8_t*)0x7fff001fecf6 = t654;
    *(uint8_t*)0x7fff001fecf5 = t655;
    *(uint8_t*)0x7fff001fecf4 = t656;
    *(uint8_t*)0x7fff001fecf3 = t657;
    *(uint8_t*)0x7fff001fecf2 = t658;
    *(uint8_t*)0x7fff001fecf1 = t659;
    *(uint64_t*)0x7fff001fecf0 = v8649;

    // 0x180b3d4e9: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x68;
    *(uint8_t*)0x7fff001fedae = 0xf3;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xf7;
    *(uint8_t*)0x7fff001fedab = 0xc4;
    *(uint8_t*)0x7fff001fedaa = 0xc1;
    *(uint8_t*)0x7fff001feda9 = 0x50;
    *(uint64_t*)0x7fff001feda8 = v8691;

    // 0x180b3d4f3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8706;

    // 0x180b3d501: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8603;

    // 0x180b3d51f: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xd02975684829bc91;

    // 0x180b3d526: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8776;

    // 0x180b3d537: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xd02975684829bc92;

    // 0x180b3d541: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8806;

    // 0x180b3d54b: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8823;

    // 0x180b3d567: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x68;
    *(uint8_t*)0x7fff001fed06 = 0xf3;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xf8;
    *(uint8_t*)0x7fff001fed03 = 0xc4;
    *(uint8_t*)0x7fff001fed02 = 0xa1;
    *(uint8_t*)0x7fff001fed01 = 0x60;
    *(uint64_t*)0x7fff001fed00 = v8864;

    // 0x180b3d5ab: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v8952;

    // 0x180b3d5b7: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = t660;
    *(uint8_t*)0x7fff001fedd6 = t661;
    *(uint8_t*)0x7fff001fedd5 = t662;
    *(uint8_t*)0x7fff001fedd4 = t663;
    *(uint8_t*)0x7fff001fedd3 = t664;
    *(uint8_t*)0x7fff001fedd2 = t665;
    *(uint8_t*)0x7fff001fedd1 = t666;
    *(uint64_t*)0x7fff001fedd0 = v8970;

    // 0x180b3d5c0: mov r15d, r11d
    *(bytes<0>*)<sym> = t667;

    // 0x180b3d5c3: and r15d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x180b3d5cf: mov edi, r11d
    *(bytes<0>*)<sym> = t667;

    // 0x180b3d5d2: and edi, r12d
    *(bytes<0>*)<sym> = t669;

    // 0x180b3d5d5: add edi, edi
    *(bytes<0>*)<sym> = t670;

    // 0x180b3d5d7: add r12d, r11d
    *(bytes<0>*)<sym> = t671;

    // 0x180b3d5da: and r12d, ebx
    *(bytes<0>*)<sym> = t672;

    // 0x180b3d5dd: neg edi
    *(bytes<0>*)<sym> = t673;

    // 0x180b3d5df: lea r9d, [r11 + rdi]
    *(bytes<0>*)<sym> = t674;

    // 0x180b3d5e3: add r9d, 0xc3d1a61
    *(bytes<0>*)<sym> = t675;

    // 0x180b3d5ea: and r9d, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x180b3d5f4: mov r10d, edi
    *(bytes<0>*)<sym> = t677;

    // 0x180b3d5f7: and r10d, ebx
    *(bytes<0>*)<sym> = t678;

    // 0x180b3d601: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t679;
    *(uint8_t*)0x7fff001fed46 = t680;
    *(uint8_t*)0x7fff001fed45 = t681;
    *(uint8_t*)0x7fff001fed44 = t682;
    *(uint8_t*)0x7fff001fed43 = t683;
    *(uint8_t*)0x7fff001fed42 = t684;
    *(uint8_t*)0x7fff001fed41 = t685;
    *(uint64_t*)0x7fff001fed40 = v9088;

    // 0x180b3d608: and r14d, 0x2d8f004a
    *(bytes<0>*)<sym> = t686;

    // 0x180b3d612: cmp r9d, r12d
    *(bytes<0>*)<sym> = t687;

    // 0x180b3d619: cmp r12d, r15d
    *(bytes<0>*)<sym> = t688;

    // 0x180b3d61c: adc edi, 0x16c78025
    *(bytes<0>*)<sym> = t689;

    // 0x180b3d622: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v8996;

    // 0x180b3d62c: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xa0;
    *(uint8_t*)0x7fff001feda6 = 0x99;
    *(uint8_t*)0x7fff001feda5 = 0xb4;
    *(uint8_t*)0x7fff001feda4 = 0xc7;
    *(uint8_t*)0x7fff001feda3 = 0x8c;
    *(uint8_t*)0x7fff001feda2 = 0xd4;
    *(uint8_t*)0x7fff001feda1 = 0x80;
    *(uint64_t*)0x7fff001feda0 = v9159;

    // 0x180b3d637: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t690;
    *(uint8_t*)0x7fff001fedde = t691;
    *(uint8_t*)0x7fff001feddd = t692;
    *(uint8_t*)0x7fff001feddc = t693;
    *(uint8_t*)0x7fff001feddb = t694;
    *(uint8_t*)0x7fff001fedda = t695;
    *(uint8_t*)0x7fff001fedd9 = t696;
    *(uint64_t*)0x7fff001fedd8 = v9172;

    // 0x180b3d63f: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x1;
    *(uint8_t*)0x7fff001fecdb = 0x7f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb6;
    *(uint64_t*)0x7fff001fecd8 = v9185;

    // 0x180b3d64a: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t697;
    *(uint8_t*)0x7fff001fed26 = t698;
    *(uint8_t*)0x7fff001fed25 = t699;
    *(uint8_t*)0x7fff001fed24 = t700;
    *(uint8_t*)0x7fff001fed23 = t701;
    *(uint8_t*)0x7fff001fed22 = t702;
    *(uint8_t*)0x7fff001fed21 = t703;
    *(uint64_t*)0x7fff001fed20 = v9198;

    // 0x180b3d658: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t704;
    *(uint8_t*)0x7fff001fed16 = t705;
    *(uint8_t*)0x7fff001fed15 = t706;
    *(uint8_t*)0x7fff001fed14 = t707;
    *(uint8_t*)0x7fff001fed13 = t708;
    *(uint8_t*)0x7fff001fed12 = t709;
    *(uint8_t*)0x7fff001fed11 = t710;
    *(uint64_t*)0x7fff001fed10 = v9211;

    // 0x180b3d666: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t711;
    *(uint8_t*)0x7fff001fed0e = t712;
    *(uint8_t*)0x7fff001fed0d = t713;
    *(uint8_t*)0x7fff001fed0c = t714;
    *(uint8_t*)0x7fff001fed0b = t715;
    *(uint8_t*)0x7fff001fed0a = t716;
    *(uint8_t*)0x7fff001fed09 = t717;
    *(uint64_t*)0x7fff001fed08 = v9224;

    // 0x180b3d674: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t718;
    *(uint8_t*)0x7fff001fed1e = t719;
    *(uint8_t*)0x7fff001fed1d = t720;
    *(uint8_t*)0x7fff001fed1c = t721;
    *(uint8_t*)0x7fff001fed1b = t722;
    *(uint8_t*)0x7fff001fed1a = t723;
    *(uint8_t*)0x7fff001fed19 = t724;
    *(uint64_t*)0x7fff001fed18 = v9237;

    // 0x180b3d682: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t725;
    *(uint8_t*)0x7fff001fedb6 = t726;
    *(uint8_t*)0x7fff001fedb5 = t727;
    *(uint8_t*)0x7fff001fedb4 = t728;
    *(uint8_t*)0x7fff001fedb3 = t729;
    *(uint8_t*)0x7fff001fedb2 = t730;
    *(uint8_t*)0x7fff001fedb1 = t731;
    *(uint64_t*)0x7fff001fedb0 = v9250;

    // 0x180b3d68d: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v9263;

    // 0x180b3d69b: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t732;
    *(uint8_t*)0x7fff001fece6 = t733;
    *(uint8_t*)0x7fff001fece5 = t734;
    *(uint8_t*)0x7fff001fece4 = t735;
    *(uint8_t*)0x7fff001fece3 = t736;
    *(uint8_t*)0x7fff001fece2 = t737;
    *(uint8_t*)0x7fff001fece1 = t738;
    *(uint64_t*)0x7fff001fece0 = v9276;

    // 0x180b3d6a9: mov word ptr [rdx + r8], si
    *(uint16_t*)0x7fff001fed90 = 0x55ac;

    // 0x180b3d6b0: sub edx, r14d
    *(bytes<0>*)<sym> = t739;

    // 0x180b3d6b3: sub edx, r11d
    *(bytes<0>*)<sym> = t740;

    // 0x180b3d6bf: and esi, ebx
    *(bytes<0>*)<sym> = t741;

    // 0x180b3d6c1: and edi, ebx
    *(bytes<0>*)<sym> = t742;

    // 0x180b3d6d5: or r14d, r11d
    *(bytes<0>*)<sym> = t743;

    // 0x180b3d6d8: neg r14d
    *(bytes<0>*)<sym> = t744;

    // 0x180b3d6db: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t745;

    // 0x180b3d6e9: cmp esi, edi
    *(bytes<0>*)<sym> = t746;

    // 0x180b3d6f5: cmp edi, r10d
    *(bytes<0>*)<sym> = t747;

    // 0x180b3d6f8: mov qword ptr [rax + r8], r12
    *(uint8_t*)0x7fff001fed97 = t718;
    *(uint8_t*)0x7fff001fed96 = t719;
    *(uint8_t*)0x7fff001fed95 = t720;
    *(uint8_t*)0x7fff001fed94 = t721;
    *(uint8_t*)0x7fff001fed93 = t722;
    *(uint8_t*)0x7fff001fed92 = t723;
    *(uint8_t*)0x7fff001fed91 = t724;
    *(uint64_t*)0x7fff001fed90 = v9237;

    // 0x180b3d712: movzx eax, dl
    *(bytes<0>*)<sym> = t748;
    *(bytes<0>*)<sym> = t749;

    // 0x180b3d71c: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t750;
    *(uint8_t*)0x7fff001fecfe = t751;
    *(uint8_t*)0x7fff001fecfd = t752;
    *(uint8_t*)0x7fff001fecfc = t753;
    *(uint8_t*)0x7fff001fecfb = t754;
    *(uint8_t*)0x7fff001fecfa = t755;
    *(uint8_t*)0x7fff001fecf9 = t756;
    *(uint64_t*)0x7fff001fecf8 = v9493;

    // 0x180b3d759: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001ff078 = v9547;

    // 0x180b3d793: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9615;

    // 0x180b3d7c7: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v9679;

    // 0x180b3d7f5: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9739;

    // 0x180b3d88a: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x66;
    *(uint8_t*)0x7fff001fedc6 = 0x3d;
    *(uint8_t*)0x7fff001fedc5 = 0x7b;
    *(uint8_t*)0x7fff001fedc4 = 0xa1;
    *(uint8_t*)0x7fff001fedc3 = 0x45;
    *(uint8_t*)0x7fff001fedc2 = 0x76;
    *(uint8_t*)0x7fff001fedc1 = 0x6f;
    *(uint64_t*)0x7fff001fedc0 = v9865;

    // 0x180b3d927: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v9961;

    // 0x180b3d94d: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10069;

    // 0x180b3d9c4: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b3d9d9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10301;

    // 0x180b3d9f2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10318;

    // 0x180b3da19: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10339;

    // 0x180b3da2e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10354;

    // 0x180b3da40: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10369;

    // 0x180b3da55: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10384;

    // 0x180b3da94: mov r11d, dword ptr [rax + r15]
    *(bytes<0>*)<sym> = t757;

    // 0x180b3db06: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001fed93 = 0x3;
    *(uint8_t*)0x7fff001fed92 = 0xa1;
    *(uint8_t*)0x7fff001fed91 = 0xda;
    *(uint32_t*)0x7fff001fed90 = 0x3a1da94;

    // 0x180b3dbbd: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10632;

    // 0x180b3dc38: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf6e75ba401aa6894;

    // 0x180b3dc77: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xa5;
    *(uint8_t*)0x7fff001fed66 = 0xc0;
    *(uint8_t*)0x7fff001fed65 = 0x52;
    *(uint8_t*)0x7fff001fed64 = 0xbb;
    *(uint8_t*)0x7fff001fed63 = 0xe;
    *(uint8_t*)0x7fff001fed62 = 0x9e;
    *(uint8_t*)0x7fff001fed61 = 0x3;
    *(uint64_t*)0x7fff001fed60 = v11009;

    // 0x180b3dc87: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11031;

    // 0x180b3dcad: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xa0;
    *(uint8_t*)0x7fff001fedfe = 0x99;
    *(uint8_t*)0x7fff001fedfd = 0xb4;
    *(uint8_t*)0x7fff001fedfc = 0xc7;
    *(uint8_t*)0x7fff001fedfb = 0x8c;
    *(uint8_t*)0x7fff001fedfa = 0xd4;
    *(uint8_t*)0x7fff001fedf9 = 0x80;
    *(uint64_t*)0x7fff001fedf8 = v11073;

    // 0x180b3dd77: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v11311;

    // 0x180b3dd95: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t758;
    *(uint8_t*)0x7fff001fed86 = t759;
    *(uint8_t*)0x7fff001fed85 = t760;
    *(uint8_t*)0x7fff001fed84 = t761;
    *(uint8_t*)0x7fff001fed83 = t722;
    *(uint8_t*)0x7fff001fed82 = t723;
    *(uint8_t*)0x7fff001fed81 = t724;
    *(uint64_t*)0x7fff001fed80 = v11240;

    // 0x180b3ddd0: cmp r9, rcx
    *(bytes<0>*)<sym> = t762;

    // 0x180b3de08: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v11485;

    // 0x180b3df37: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v11843;

    // 0x180b3df7a: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t763;
    *(uint8_t*)0x7fff001fed76 = t764;
    *(uint8_t*)0x7fff001fed75 = t765;
    *(uint8_t*)0x7fff001fed74 = t766;
    *(uint8_t*)0x7fff001fed73 = t767;
    *(uint8_t*)0x7fff001fed72 = t768;
    *(uint8_t*)0x7fff001fed71 = t769;
    *(uint64_t*)0x7fff001fed70 = v11933;

    // 0x180b3dfbb: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x1f;
    *(uint8_t*)0x7fff001fee06 = 0xbf;
    *(uint8_t*)0x7fff001fee05 = 0xc9;
    *(uint8_t*)0x7fff001fee04 = 0x66;
    *(uint8_t*)0x7fff001fee03 = 0xe6;
    *(uint8_t*)0x7fff001fee02 = 0xb8;
    *(uint8_t*)0x7fff001fee01 = 0xf2;
    *(uint64_t*)0x7fff001fee00 = v12033;

    // 0x180b3dfd8: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12073;

    // 0x180b3dfe5: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11880;

    // 0x180b3dfef: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12111;

    // 0x180b3dffa: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12133;

    // 0x180b3e04d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12221;

    // 0x180b3e061: mov ecx, esi
    *(bytes<0>*)<sym> = t770;

    // 0x180b3e063: and ecx, eax
    *(bytes<0>*)<sym> = t771;

    // 0x180b3e065: add ecx, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x180b3e067: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t773;

    // 0x180b3e06f: and edx, ebx
    *(bytes<0>*)<sym> = t774;

    // 0x180b3e071: neg ecx
    *(bytes<0>*)<sym> = t775;

    // 0x180b3e073: lea r10d, [rsi + rcx]
    *(bytes<0>*)<sym> = t776;

    // 0x180b3e077: add r10d, 0x606e61a
    *(bytes<0>*)<sym> = t777;

    // 0x180b3e07e: and r10d, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x180b3e08b: and ecx, 0xff4bb06
    *(bytes<0>*)<sym> = t779;

    // 0x180b3e093: cmp edx, eax
    *(bytes<0>*)<sym> = t780;

    // 0x180b3e09c: cmp r10d, edx
    *(bytes<0>*)<sym> = t781;

    // 0x180b3e0aa: add eax, esi
    *(bytes<0>*)<sym> = t782;

    // 0x180b3e0b1: add edx, eax
    *(bytes<0>*)<sym> = t783;

    // 0x180b3e0b5: and edi, ebx
    *(bytes<0>*)<sym> = t784;

    // 0x180b3e0b7: sub edx, ecx
    *(bytes<0>*)<sym> = t785;

    // 0x180b3e0b9: sub edx, r12d
    *(bytes<0>*)<sym> = t786;

    // 0x180b3e0bc: and ebx, edx
    *(bytes<0>*)<sym> = t787;

    // 0x180b3e0d6: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t788;

    // 0x180b3e0e6: cmp edi, eax
    *(bytes<0>*)<sym> = t789;

    // 0x180b3e0ee: or ecx, r12d
    *(bytes<0>*)<sym> = t790;

    // 0x180b3e0f1: neg ecx
    *(bytes<0>*)<sym> = t791;

    // 0x180b3e0f3: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t792;

    // 0x180b3e0ff: cmp ebx, edi
    *(bytes<0>*)<sym> = t793;

    // 0x180b3e10c: mov qword ptr [rbx], rcx
    *(uint64_t*)0x7fff001fee40 = v12545;

    // 0x180b3e113: mov qword ptr [rbx + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v12558;

    // 0x180b3e117: mov qword ptr [rbx + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t794;
    *(uint8_t*)0x7fff001fee7e = t795;
    *(uint8_t*)0x7fff001fee7d = t796;
    *(uint8_t*)0x7fff001fee7c = t797;
    *(uint8_t*)0x7fff001fee7b = t798;
    *(uint8_t*)0x7fff001fee7a = t799;
    *(uint8_t*)0x7fff001fee79 = t800;
    *(uint64_t*)0x7fff001fee78 = v12243;

    // 0x180b3e137: movzx eax, al
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x180b3e1a6: mov qword ptr [rbx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t803;
    *(uint8_t*)0x7fff001feebe = t804;
    *(uint8_t*)0x7fff001feebd = t805;
    *(uint8_t*)0x7fff001feebc = t806;
    *(uint8_t*)0x7fff001feebb = t807;
    *(uint8_t*)0x7fff001feeba = t808;
    *(uint8_t*)0x7fff001feeb9 = t809;
    *(uint64_t*)0x7fff001feeb8 = v12758;

    // 0x180b3e1fc: mov qword ptr [rbx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t810;
    *(uint8_t*)0x7fff001feec6 = t811;
    *(uint8_t*)0x7fff001feec5 = t812;
    *(uint8_t*)0x7fff001feec4 = t813;
    *(uint8_t*)0x7fff001feec3 = t814;
    *(uint8_t*)0x7fff001feec2 = t815;
    *(uint8_t*)0x7fff001feec1 = t816;
    *(uint64_t*)0x7fff001feec0 = v12872;

    // 0x180b3e21a: mov qword ptr [rbx + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t817;
    *(uint8_t*)0x7fff001feee6 = t818;
    *(uint8_t*)0x7fff001feee5 = t819;
    *(uint8_t*)0x7fff001feee4 = t820;
    *(uint8_t*)0x7fff001feee3 = t821;
    *(uint8_t*)0x7fff001feee2 = t822;
    *(uint8_t*)0x7fff001feee1 = t823;
    *(uint64_t*)0x7fff001feee0 = v12914;

    // 0x180b3e23a: mov qword ptr [rbx + 0xb8], rcx
    *(uint64_t*)0x7fff001feef8 = v12949;

    // 0x180b3e24d: mov qword ptr [rbx + 0xc0], r14
    *(uint64_t*)0x7fff001fef00 = v12972;

    // 0x180b3e294: mov qword ptr [rbx + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t824;
    *(uint8_t*)0x7fff001fef0e = t825;
    *(uint8_t*)0x7fff001fef0d = t826;
    *(uint8_t*)0x7fff001fef0c = t827;
    *(uint8_t*)0x7fff001fef0b = t828;
    *(uint8_t*)0x7fff001fef0a = t829;
    *(uint8_t*)0x7fff001fef09 = t830;
    *(uint64_t*)0x7fff001fef08 = v13042;

    // 0x180b3e358: mov qword ptr [rbx + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v13261;

    // 0x180b3e37b: mov qword ptr [rbx + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v13298;

    // 0x180b3e397: mov qword ptr [rbx + 0x120], rax
    *(uint64_t*)0x7fff001fef60 = v13333;

    // 0x180b3e3db: mov qword ptr [rbx + 0x138], rdx
    *(uint64_t*)0x7fff001fef78 = v13428;

    // 0x180b3e3e2: imul eax, dword ptr [rbp - 0x80], 0x4a85b88b
    *(bytes<0>*)<sym> = t831;

    // 0x180b3e3fa: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t832;
    *(uint8_t*)0x7fff001fefb6 = t833;
    *(uint8_t*)0x7fff001fefb5 = t834;
    *(uint8_t*)0x7fff001fefb4 = t835;
    *(uint8_t*)0x7fff001fefb3 = t836;
    *(uint8_t*)0x7fff001fefb2 = t837;
    *(uint8_t*)0x7fff001fefb1 = t838;
    *(uint64_t*)0x7fff001fefb0 = v13466;

    // 0x180b3e44b: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13559;

    // 0x180b3e46c: mov qword ptr [rbx + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v13589;

    // 0x180b3e48b: mov qword ptr [rbx + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v13620;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v13755;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t839;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v2633;
    *(uint8_t*)0x7fff001ff076 = v2634;
    *(uint8_t*)0x7fff001ff075 = v2635;
    *(uint8_t*)0x7fff001ff074 = v2636;
    *(uint8_t*)0x7fff001ff073 = v2637;
    *(uint8_t*)0x7fff001ff072 = v2638;
    *(uint8_t*)0x7fff001ff071 = v2639;
    *(uint8_t*)0x7fff001ff070 = v2640;
    *(uint8_t*)0x7fff001ff06f = v13475;
    *(uint8_t*)0x7fff001ff06e = v13476;
    *(uint8_t*)0x7fff001ff06d = v13477;
    *(uint8_t*)0x7fff001ff06c = v13478;
    *(uint8_t*)0x7fff001ff06b = v13479;
    *(uint8_t*)0x7fff001ff06a = v13480;
    *(uint8_t*)0x7fff001ff069 = v13481;
    *(uint128_t*)0x7fff001ff068 = v13841;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t840;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v13051;
    *(uint8_t*)0x7fff001fefc6 = v13052;
    *(uint8_t*)0x7fff001fefc5 = v13053;
    *(uint8_t*)0x7fff001fefc4 = v13054;
    *(uint8_t*)0x7fff001fefc3 = v13055;
    *(uint8_t*)0x7fff001fefc2 = v13056;
    *(uint8_t*)0x7fff001fefc1 = v13057;
    *(uint8_t*)0x7fff001fefbf = v12981;
    *(uint8_t*)0x7fff001fefbe = v12982;
    *(uint8_t*)0x7fff001fefbd = v12983;
    *(uint8_t*)0x7fff001fefbc = v12984;
    *(uint8_t*)0x7fff001fefbb = v12985;
    *(uint8_t*)0x7fff001fefba = v12986;
    *(uint8_t*)0x7fff001fefb9 = v12987;
    *(uint128_t*)0x7fff001fefb8 = v14172;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t841;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2365;
    *(uint8_t*)0x7fff001fefa6 = v2366;
    *(uint8_t*)0x7fff001fefa5 = v2367;
    *(uint8_t*)0x7fff001fefa4 = v2368;
    *(uint8_t*)0x7fff001fefa3 = v2369;
    *(uint8_t*)0x7fff001fefa2 = v2370;
    *(uint8_t*)0x7fff001fefa1 = v2371;
    *(uint8_t*)0x7fff001fef9f = v12923;
    *(uint8_t*)0x7fff001fef9e = v12924;
    *(uint8_t*)0x7fff001fef9d = v12925;
    *(uint8_t*)0x7fff001fef9c = v12926;
    *(uint8_t*)0x7fff001fef9b = v12927;
    *(uint8_t*)0x7fff001fef9a = v12928;
    *(uint8_t*)0x7fff001fef99 = v12929;
    *(uint128_t*)0x7fff001fef98 = v14233;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t842;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2316;
    *(uint8_t*)0x7fff001fef86 = v2317;
    *(uint8_t*)0x7fff001fef85 = v2318;
    *(uint8_t*)0x7fff001fef84 = v2319;
    *(uint8_t*)0x7fff001fef83 = v2320;
    *(uint8_t*)0x7fff001fef82 = v2321;
    *(uint8_t*)0x7fff001fef81 = v2322;
    *(uint8_t*)0x7fff001fef7f = v12881;
    *(uint8_t*)0x7fff001fef7e = v12882;
    *(uint8_t*)0x7fff001fef7d = v12883;
    *(uint8_t*)0x7fff001fef7c = v12884;
    *(uint8_t*)0x7fff001fef7b = v12885;
    *(uint8_t*)0x7fff001fef7a = v12886;
    *(uint8_t*)0x7fff001fef79 = v12887;
    *(uint128_t*)0x7fff001fef78 = v14294;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t843;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v12767;
    *(uint8_t*)0x7fff001fef76 = v12768;
    *(uint8_t*)0x7fff001fef75 = v12769;
    *(uint8_t*)0x7fff001fef74 = v12770;
    *(uint8_t*)0x7fff001fef73 = v12771;
    *(uint8_t*)0x7fff001fef72 = v12772;
    *(uint8_t*)0x7fff001fef71 = v12773;
    *(uint8_t*)0x7fff001fef70 = v12774;
    *(uint8_t*)0x7fff001fef6f = v2275;
    *(uint8_t*)0x7fff001fef6e = v2276;
    *(uint8_t*)0x7fff001fef6d = v2277;
    *(uint8_t*)0x7fff001fef6c = v2278;
    *(uint8_t*)0x7fff001fef6b = v2279;
    *(uint8_t*)0x7fff001fef6a = v2280;
    *(uint8_t*)0x7fff001fef69 = v2281;
    *(uint128_t*)0x7fff001fef68 = v14325;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x7f;
    *(uint8_t*)0x7fff001fef4a = 0xff;
    *(uint8_t*)0x7fff001fef49 = 0xb6;
    *(uint128_t*)0x7fff001fef48 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t844;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v12572;
    *(uint8_t*)0x7fff001fef36 = v12573;
    *(uint8_t*)0x7fff001fef35 = v12574;
    *(uint8_t*)0x7fff001fef34 = v12575;
    *(uint8_t*)0x7fff001fef33 = v12576;
    *(uint8_t*)0x7fff001fef32 = v12577;
    *(uint8_t*)0x7fff001fef31 = v12578;
    *(uint8_t*)0x7fff001fef2f = v2146;
    *(uint8_t*)0x7fff001fef2e = v2147;
    *(uint8_t*)0x7fff001fef2d = v2148;
    *(uint8_t*)0x7fff001fef2c = v2149;
    *(uint8_t*)0x7fff001fef2b = v2150;
    *(uint8_t*)0x7fff001fef2a = v2151;
    *(uint8_t*)0x7fff001fef29 = v2152;
    *(uint128_t*)0x7fff001fef28 = v14446;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x2;
    *(uint128_t*)0x7fff001feef8 = 0x1fbfc966e6b8f22a;

    // 0x181338860: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001feef8 = v14591;

    // 0x181338871: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff09f = 0xeb;
    *(uint8_t*)0x7fff001ff09e = 0x9;
    *(uint8_t*)0x7fff001ff09d = 0x5a;
    *(uint8_t*)0x7fff001ff09c = 0x15;
    *(uint8_t*)0x7fff001ff09b = 0x74;
    *(uint8_t*)0x7fff001ff09a = 0x2d;
    *(uint8_t*)0x7fff001ff099 = 0x9c;
    *(uint64_t*)0x7fff001ff098 = v14612;

    // 0x1811c79da: push rbp
    *(uint8_t*)0x7fff001feee7 = t845;
    *(uint8_t*)0x7fff001feee6 = t846;
    *(uint8_t*)0x7fff001feee5 = t847;
    *(uint8_t*)0x7fff001feee4 = t848;
    *(uint8_t*)0x7fff001feee3 = t849;
    *(uint8_t*)0x7fff001feee2 = t850;
    *(uint8_t*)0x7fff001feee1 = t851;
    *(uint64_t*)0x7fff001feee0 = v13751;

    // 0x1811c79e9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fee87 = 0x9a;
    *(uint8_t*)0x7fff001fee86 = 0x7b;
    *(uint8_t*)0x7fff001fee85 = 0xc2;
    *(uint8_t*)0x7fff001fee84 = 0xd0;
    *(uint8_t*)0x7fff001fee83 = 0x65;
    *(uint8_t*)0x7fff001fee82 = 0x83;
    *(uint8_t*)0x7fff001fee81 = 0xd1;
    *(uint64_t*)0x7fff001fee80 = v14673;

    // 0x1811c79f2: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v14686;

    // 0x1811c7a17: cmp r11, rax
    *(bytes<0>*)<sym> = 0x59e09eb61c45138;

    // 0x1811c7a1d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14727;

    // 0x1811c7a35: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2d643ce8136100d0;

    // 0x1811c7a3c: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001feed0 = v14759;

    // 0x1811c7a4a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x2d643ce8136100cf;

    // 0x1811c7a50: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001feede = 0x0;

    // 0x1811c7a87: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fee2f = t852;
    *(uint8_t*)0x7fff001fee2e = t853;
    *(uint8_t*)0x7fff001fee2d = t854;
    *(uint8_t*)0x7fff001fee2c = t855;
    *(uint8_t*)0x7fff001fee2b = t856;
    *(uint8_t*)0x7fff001fee2a = t857;
    *(uint8_t*)0x7fff001fee29 = t858;
    *(uint64_t*)0x7fff001fee28 = v14849;

    // 0x1811c7a93: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x7f;
    *(uint8_t*)0x7fff001fee8a = 0xff;
    *(uint8_t*)0x7fff001fee89 = 0xb6;
    *(uint64_t*)0x7fff001fee88 = v14862;

    // 0x1811c7a9c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001feea7 = t859;
    *(uint8_t*)0x7fff001feea6 = t860;
    *(uint8_t*)0x7fff001feea5 = t861;
    *(uint8_t*)0x7fff001feea4 = t862;
    *(uint8_t*)0x7fff001feea3 = t863;
    *(uint8_t*)0x7fff001feea2 = t864;
    *(uint8_t*)0x7fff001feea1 = t865;
    *(uint64_t*)0x7fff001feea0 = v14875;

    // 0x1811c7aa8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001feeaf = t866;
    *(uint8_t*)0x7fff001feeae = t867;
    *(uint8_t*)0x7fff001feead = t868;
    *(uint8_t*)0x7fff001feeac = t869;
    *(uint8_t*)0x7fff001feeab = t870;
    *(uint8_t*)0x7fff001feeaa = t871;
    *(uint8_t*)0x7fff001feea9 = t872;
    *(uint64_t*)0x7fff001feea8 = v14888;

    // 0x1811c7ab4: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fee37 = t873;
    *(uint8_t*)0x7fff001fee36 = t874;
    *(uint8_t*)0x7fff001fee35 = t875;
    *(uint8_t*)0x7fff001fee34 = t876;
    *(uint8_t*)0x7fff001fee33 = t877;
    *(uint8_t*)0x7fff001fee32 = t878;
    *(uint8_t*)0x7fff001fee31 = t879;
    *(uint64_t*)0x7fff001fee30 = v14901;

    // 0x1811c7ac3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = v14914;

    // 0x1811c7ad2: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14927;

    // 0x1811c7ae9: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v14942;

    // 0x1811c7afd: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fee1f = v13853;
    *(uint8_t*)0x7fff001fee1e = v13854;
    *(uint8_t*)0x7fff001fee1d = v13855;
    *(uint8_t*)0x7fff001fee1c = v13856;
    *(uint8_t*)0x7fff001fee1b = v13857;
    *(uint8_t*)0x7fff001fee1a = v13858;
    *(uint8_t*)0x7fff001fee19 = v13859;
    *(uint64_t*)0x7fff001fee18 = v14957;

    // 0x1811c7b0c: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001feec0 = v14970;

    // 0x1811c7b1a: mov qword ptr [r9 + rdi], r10
    *(uint8_t*)0x7fff001fee0f = t873;
    *(uint8_t*)0x7fff001fee0e = t874;
    *(uint8_t*)0x7fff001fee0d = t875;
    *(uint8_t*)0x7fff001fee0c = t876;
    *(uint8_t*)0x7fff001fee0b = t877;
    *(uint8_t*)0x7fff001fee0a = t878;
    *(uint8_t*)0x7fff001fee09 = t879;
    *(uint64_t*)0x7fff001fee08 = v14901;

    // 0x1811c7b52: mov qword ptr [r9 + rdi], rax
    *(uint64_t*)0x7fff001fee08 = v14914;

    // 0x1811c7b8a: mov qword ptr [r9 + rdi], r8
    *(uint64_t*)0x7fff001fee08 = v14955;

    // 0x1811c7bc2: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fee08 = v14940;

    // 0x1811c7bfa: mov qword ptr [rdi + rsi], rbx
    *(uint64_t*)0x7fff001fee08 = v14942;

    // 0x1811c7c36: mov qword ptr [rdi + rsi], rax
    *(uint64_t*)0x7fff001fee08 = v15295;

    // 0x1811c7c61: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xf0;
    *(uint64_t*)0x7fff001fee40 = v14740;

    // 0x1811c7c75: mov qword ptr [rdi + rsi], r14
    *(uint64_t*)0x7fff001fee08 = v14927;

    // 0x1811c7cc4: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fee08 = v15437;

    // 0x1811c7cd5: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001feeb7 = 0xeb;
    *(uint8_t*)0x7fff001feeb6 = 0x9;
    *(uint8_t*)0x7fff001feeb5 = 0x5a;
    *(uint8_t*)0x7fff001feeb4 = 0x15;
    *(uint8_t*)0x7fff001feeb3 = 0x74;
    *(uint8_t*)0x7fff001feeb2 = 0x2d;
    *(uint8_t*)0x7fff001feeb1 = 0x9c;
    *(uint64_t*)0x7fff001feeb0 = v14699;

    // 0x1811c7d01: mov qword ptr [rsi + r8], rdx
    *(uint64_t*)0x7fff001fee08 = v15418;

    // 0x1811c7d09: lea r8d, [rax + 0x10]
    *(bytes<0>*)<sym> = t880;

    // 0x1811c7d12: and r8d, edx
    *(bytes<0>*)<sym> = t881;

    // 0x1811c7d1f: cmp r8d, 0x10
    *(bytes<0>*)<sym> = t882;

    // 0x1811c7d27: lea r10d, [r9 + rsi]
    *(bytes<0>*)<sym> = t883;

    // 0x1811c7d3c: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t884;

    // 0x1811c7d4c: movzx r10d, r9b
    *(bytes<0>*)<sym> = t885;
    *(bytes<0>*)<sym> = t886;

    // 0x1811c7d88: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fee0f = 0x26;
    *(uint8_t*)0x7fff001fee0e = 0xf7;
    *(uint8_t*)0x7fff001fee0d = 0xac;
    *(uint8_t*)0x7fff001fee0c = 0x21;
    *(uint8_t*)0x7fff001fee0b = 0x60;
    *(uint8_t*)0x7fff001fee0a = 0xb0;
    *(uint8_t*)0x7fff001fee09 = 0xa8;
    *(uint64_t*)0x7fff001fee08 = v15664;

    // 0x1811c7d8c: lea r8d, [rax + 0x18]
    *(bytes<0>*)<sym> = t887;

    // 0x1811c7d90: and r8d, edx
    *(bytes<0>*)<sym> = t888;

    // 0x1811c7d95: cmp r8d, 0x18
    *(bytes<0>*)<sym> = t889;

    // 0x1811c7d9c: add esi, ebx
    *(bytes<0>*)<sym> = t890;

    // 0x1811c7da8: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t891;

    // 0x1811c7dbb: movzx esi, bl
    *(bytes<0>*)<sym> = t892;
    *(bytes<0>*)<sym> = t893;

    // 0x1811c7dec: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811c7e05: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811c7f5b: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x8;

    // 0x1811c7f65: test r15d, r15d
    *(bytes<0>*)<sym> = 0x8429ef4;

    // 0x1811c7f78: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811c7fc4: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xee;
    *(uint64_t*)0x7fff001fee48 = v14568;

    // 0x1811c8057: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001feebf = 0x10;
    *(uint8_t*)0x7fff001feebe = 0xd0;
    *(uint8_t*)0x7fff001feebd = 0x7d;
    *(uint8_t*)0x7fff001feebc = 0xfe;
    *(uint8_t*)0x7fff001feebb = 0xbc;
    *(uint8_t*)0x7fff001feeba = 0x90;
    *(uint8_t*)0x7fff001feeb9 = 0x56;
    *(uint64_t*)0x7fff001feeb8 = v16676;

    // 0x1811c8068: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee7f = 0x55;
    *(uint8_t*)0x7fff001fee7e = 0xf;
    *(uint8_t*)0x7fff001fee7d = 0x39;
    *(uint8_t*)0x7fff001fee7c = 0x51;
    *(uint8_t*)0x7fff001fee7b = 0x4b;
    *(uint8_t*)0x7fff001fee7a = 0xe2;
    *(uint8_t*)0x7fff001fee79 = 0xf9;
    *(uint64_t*)0x7fff001fee78 = v16696;

    // 0x1811c8076: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v16719;

    // 0x1811c808c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x67ca131c6f989e6e;

    // 0x1811c8092: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v16768;

    // 0x1811c80dc: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee5f = 0x3e;
    *(uint8_t*)0x7fff001fee5e = 0xdd;
    *(uint8_t*)0x7fff001fee5d = 0xcd;
    *(uint8_t*)0x7fff001fee5c = 0xdc;
    *(uint8_t*)0x7fff001fee5b = 0x29;
    *(uint8_t*)0x7fff001fee5a = 0xd7;
    *(uint8_t*)0x7fff001fee59 = 0xc7;
    *(uint64_t*)0x7fff001fee58 = v16850;

    // 0x1811c8126: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fee67 = 0xcd;
    *(uint8_t*)0x7fff001fee66 = 0x2;
    *(uint8_t*)0x7fff001fee65 = 0x2f;
    *(uint8_t*)0x7fff001fee64 = 0xd3;
    *(uint8_t*)0x7fff001fee63 = 0x44;
    *(uint8_t*)0x7fff001fee62 = 0xd8;
    *(uint8_t*)0x7fff001fee61 = 0x51;
    *(uint64_t*)0x7fff001fee60 = v16937;

    // 0x1811c821e: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001feedf = t894;
    *(uint8_t*)0x7fff001feedf = t894;

    // 0x1811c8225: movzx eax, al
    *(bytes<0>*)<sym> = t895;
    *(bytes<0>*)<sym> = t896;

    // 0x1811c8228: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t897;

    // 0x1811c822b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feed7 = t898;
    *(uint8_t*)0x7fff001feed6 = t899;
    *(uint8_t*)0x7fff001feed5 = t900;
    *(uint8_t*)0x7fff001feed4 = t901;
    *(uint8_t*)0x7fff001feed3 = t902;
    *(uint8_t*)0x7fff001feed2 = t903;
    *(uint8_t*)0x7fff001feed1 = t904;
    *(uint64_t*)0x7fff001feed0 = v17245;

    // 0x1811c8235: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fee77 = t905;
    *(uint8_t*)0x7fff001fee76 = t906;
    *(uint8_t*)0x7fff001fee75 = t907;
    *(uint8_t*)0x7fff001fee74 = t908;
    *(uint8_t*)0x7fff001fee73 = t909;
    *(uint8_t*)0x7fff001fee72 = t910;
    *(uint8_t*)0x7fff001fee71 = t911;
    *(uint64_t*)0x7fff001fee70 = v17270;

    // 0x1811c8358: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4df30d53a324088b;

    // 0x1811c83ee: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feec7 = t912;
    *(uint8_t*)0x7fff001feec6 = t913;
    *(uint8_t*)0x7fff001feec5 = t914;
    *(uint8_t*)0x7fff001feec4 = t915;
    *(uint8_t*)0x7fff001feec3 = t916;
    *(uint8_t*)0x7fff001feec2 = t917;
    *(uint8_t*)0x7fff001feec1 = t918;
    *(uint64_t*)0x7fff001feec0 = v17813;

    // 0x1811c83f2: movzx eax, r14b
    *(bytes<0>*)<sym> = t919;
    *(bytes<0>*)<sym> = t920;

    // 0x1811c858e: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001feeff = t921;
    *(uint8_t*)0x7fff001feefe = t922;
    *(uint8_t*)0x7fff001feefd = t923;
    *(uint8_t*)0x7fff001feefc = t924;
    *(uint8_t*)0x7fff001feefb = t925;
    *(uint8_t*)0x7fff001feefa = t926;
    *(uint8_t*)0x7fff001feef9 = t927;
    *(uint64_t*)0x7fff001feef8 = v17746;

    // 0x1811c8592: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fef07 = t928;
    *(uint8_t*)0x7fff001fef06 = t929;
    *(uint8_t*)0x7fff001fef05 = t930;
    *(uint8_t*)0x7fff001fef04 = t931;
    *(uint8_t*)0x7fff001fef03 = t932;
    *(uint8_t*)0x7fff001fef02 = t933;
    *(uint8_t*)0x7fff001fef01 = t934;
    *(uint64_t*)0x7fff001fef00 = v18196;

    // 0x1811c859a: mov qword ptr [r13 + 0xa0], rdi
    *(uint8_t*)0x7fff001fef9f = t935;
    *(uint8_t*)0x7fff001fef9e = t936;
    *(uint8_t*)0x7fff001fef9d = t937;
    *(uint8_t*)0x7fff001fef9c = t938;
    *(uint8_t*)0x7fff001fef9b = t939;
    *(uint8_t*)0x7fff001fef9a = t940;
    *(uint8_t*)0x7fff001fef99 = t941;
    *(uint64_t*)0x7fff001fef98 = v18280;

    // 0x1811c85a1: mov qword ptr [r13 + 0xb8], r15
    *(uint8_t*)0x7fff001fefb7 = t942;
    *(uint8_t*)0x7fff001fefb6 = t943;
    *(uint8_t*)0x7fff001fefb5 = t944;
    *(uint8_t*)0x7fff001fefb4 = t945;
    *(uint8_t*)0x7fff001fefb3 = t946;
    *(uint8_t*)0x7fff001fefb2 = t947;
    *(uint8_t*)0x7fff001fefb1 = t948;
    *(uint64_t*)0x7fff001fefb0 = v17859;

    // 0x1811c85a8: mov qword ptr [r13 + 0xc0], rsi
    *(uint8_t*)0x7fff001fefbf = t949;
    *(uint8_t*)0x7fff001fefbe = t950;
    *(uint8_t*)0x7fff001fefbd = t951;
    *(uint8_t*)0x7fff001fefbc = t952;
    *(uint8_t*)0x7fff001fefbb = t953;
    *(uint8_t*)0x7fff001fefba = t954;
    *(uint8_t*)0x7fff001fefb9 = t955;
    *(uint64_t*)0x7fff001fefb8 = v17905;

    // 0x1811c860e: mov qword ptr [r13 + 0xf0], rdi
    *(uint8_t*)0x7fff001fefef = t956;
    *(uint8_t*)0x7fff001fefee = t957;
    *(uint8_t*)0x7fff001fefed = t958;
    *(uint8_t*)0x7fff001fefec = t959;
    *(uint8_t*)0x7fff001fefeb = t960;
    *(uint8_t*)0x7fff001fefea = t961;
    *(uint8_t*)0x7fff001fefe9 = t962;
    *(uint64_t*)0x7fff001fefe8 = v18413;

    // 0x1811c8627: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001ff01f = t963;
    *(uint8_t*)0x7fff001ff01e = t964;
    *(uint8_t*)0x7fff001ff01d = t965;
    *(uint8_t*)0x7fff001ff01c = t966;
    *(uint8_t*)0x7fff001ff01b = t967;
    *(uint8_t*)0x7fff001ff01a = t968;
    *(uint8_t*)0x7fff001ff019 = t969;
    *(uint64_t*)0x7fff001ff018 = v18448;

    // 0x1811c865b: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001ff06f = t970;
    *(uint8_t*)0x7fff001ff06e = t971;
    *(uint8_t*)0x7fff001ff06d = t972;
    *(uint8_t*)0x7fff001ff06c = t973;
    *(uint8_t*)0x7fff001ff06b = t974;
    *(uint8_t*)0x7fff001ff06a = t975;
    *(uint8_t*)0x7fff001ff069 = t976;
    *(uint64_t*)0x7fff001ff068 = v18531;

    // 0x1811c8676: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001ff097 = t977;
    *(uint8_t*)0x7fff001ff096 = t978;
    *(uint8_t*)0x7fff001ff095 = t979;
    *(uint8_t*)0x7fff001ff094 = t980;
    *(uint8_t*)0x7fff001ff093 = t981;
    *(uint8_t*)0x7fff001ff092 = t982;
    *(uint8_t*)0x7fff001ff091 = t983;
    *(uint64_t*)0x7fff001ff090 = v18568;

    // 0x1803a1791: call 0x180390039
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x80;
    *(uint8_t*)0x7fff001feef2 = 0x3a;
    *(uint8_t*)0x7fff001feef1 = 0x17;
    *(uint64_t*)0x7fff001feef0 = 0x1803a1796;
```
