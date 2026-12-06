# Devirtualized pseudocode — chain driver_140424d0a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140424d0a` |
| seed | `0xe9d43b2277b8fad` |
| insns_emulated | `4000` |
| expected_insns | `5744` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142738f20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3477 |
| raw mem_writes | 3623 |
| stmts after lifting | 7100 |
| constant-only writes before fold | 4903 |
| constant-only writes after fold  | 4903 |
| byte-stores coalesced | 375 |
| stmts killed by DCE | 3681 |
| CSE duplicate RHS avoided | 104 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x69999c6a28d9a44d
   rcx = 0xa
   rdx = 0xa908a42403fcbf29
   r12 = 0xe18cd732bb187257
   r13 = 0x0
   rsp = 0x7fff001feae8
   rip = 0x142738f23
```

## CSE common sub-expressions

```
    t1 = (v4281 ^ v4277)
    t2 = (v4283 * v4277)
    t3 = (v4294 >> 0x3c)
    t4 = (v4303 >> 0x20)
    t5 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
    t6 = (v4312 ^ v4290)
    t7 = (v4328 ^ v4326)
    t8 = (v4330 * v4326)
    t9 = (v4341 >> 0x3c)
   t10 = (v4350 >> 0x20)
   t11 = (v4352 >> (zext<64>(extract<7:0>(v4343)) & 0x3f))
   t12 = (v4319 * v4277)
   t13 = (v4359 ^ v4337)
   t14 = (v4370 * v4326)
   t15 = (v4366 ^ v4377)
   t16 = concat(0x0, ((v4467 == 0) ? 0x1 : 0x0))
   t17 = concat(0x58b6e0ccae3559, ((v4467 == 1) ? 0x1 : 0x0))
   t18 = (v4490 ^ v4488)
   t19 = (v4492 * v4488)
   t20 = (v4503 >> 0x3c)
   t21 = (v4512 >> 0x20)
   t22 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t23 = (v4521 ^ v4499)
   t24 = (v4528 * v4488)
   t25 = (v4535 ^ v4377)
   t26 = concat(0x0, ((v4568 == 0) ? 0x1 : 0x0))
   t27 = concat(0x0, ((v4568 == 1) ? 0x1 : 0x0))
   t28 = (v4600 ^ v4598)
   t29 = (v4602 * v4598)
   t30 = (v4613 >> 0x3c)
   t31 = (v4622 >> 0x20)
   t32 = (v4624 >> (zext<64>(extract<7:0>(v4615)) & 0x3f))
   t33 = (v4631 ^ v4609)
   t34 = (v4638 * v4598)
   t35 = concat(0x58b6e0ccae3559, (((v4467 == 1) ? 0x1 : 0x0) & ((v4568 == 1) ? 0x1 : 0x0)))
   t36 = (v4645 ^ v4377)
   t37 = concat(0x0, ((v4692 == 0) ? 0x1 : 0x0))
   t38 = concat(0x0, ((v4692 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4709)
   t40 = (v4721 ^ v4719)
   t41 = (v4723 * v4719)
   t42 = (v4734 >> 0x3c)
   t43 = (v4754 >> 0x20)
   t44 = (v4756 >> (zext<64>(extract<7:0>(v4736)) & 0x3f))
   t45 = (v4763 ^ v4730)
   t46 = (v4770 * v4719)
   t47 = (v4777 ^ v4377)
   t48 = (v4799 - v4424)
   t49 = (v4843 + v4835)
   t50 = (v5390 - v5397)
   t51 = (v5407 + v5399)
   t52 = (v5480 - v5484)
   t53 = (v5517 * v5519)
   t54 = (v5548 | v2811)
   t55 = (v5557 | v5550)
   t56 = (v5566 | v5559)
   t57 = (v5582 * v5575)
   t58 = (v5588 + v5584)
   t59 = (v5613 * v5615)
   t60 = (v5482 - v5673)
   t61 = zext<?>(v5695)
   t62 = concat(extract<63:8>(v5696), (((v4692 == 1) ? 0x1 : 0x0) & ((v4467 == 1) ? 0x1 : 0x0)))
   t63 = concat(extract<63:8>(v5696), 0x0)
   t64 = (v5920 - v5927)
   t65 = (v5937 + v5929)
   t66 = (v5974 + v4781)
   t67 = (v6010 + v6002)
   t68 = (v11038 - v11040)
   t69 = (v11031 - v11054)
   t70 = (v11070 + v11062)
   t71 = zext<?>(v11157)
   t72 = zext<?>(v11165)
   t73 = zext<?>(v11168)
   t74 = zext<?>(v11190)
   t75 = zext<?>(v11208)
   t76 = zext<?>(v11211)
   t77 = zext<?>(v11219)
   t78 = zext<?>(v11227)
   t79 = (v11155 >> 0x1d)
   t80 = zext<?>(v11244)
   t81 = zext<?>(v11247)
   t82 = concat(0x0, (((~(v11290) & ~(v11294)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v11306)
   t84 = zext<?>(v11309)
   t85 = zext<?>(v11320)
   t86 = zext<?>(v11328)
   t87 = concat(0x0, (((~(v11345) & ~(v11349)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v11370)
   t89 = zext<?>(v11379)
   t90 = zext<?>(v11388)
   t91 = (v11380 << 0x1d)
   t92 = (v11228 | v11396)
   t93 = (v11410 >> 0x3a)
   t94 = concat(extract<63:8>(v11396), 0x1)
   t95 = concat(0x0, extract<7:0>(v11412))
   t96 = concat(0x0, (((~(v11446) & ~(v11450)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v11469)
   t98 = concat(extract<63:8>(v11470), ((v11476 == 1) ? 0x1 : 0x0))
   t99 = concat(0x0, ((((~(v11290) & ~(v11294)) == 1) ? 0x1 : 0x0) & ((v11476 == 1) ? 0x1 : 0x0)))
  t100 = concat(0x0, (((((~(v11290) & ~(v11294)) == 1) ? 0x1 : 0x0) & ((v11476 == 1) ? 0x1 : 0x0)) | (((~(v11446) & ~(v11450)) == 1) ? 0x1 : 0x0)))
  t101 = concat(extract<63:8>(v11470), (((~(v11496) & ~(v11500)) == 1) ? 0x1 : 0x0))
  t102 = concat(extract<63:8>(v11371), ((v11524 == 1) ? 0x1 : 0x0))
  t103 = concat(0x0, (extract<7:0>(v11412) + (((((~(v11290) & ~(v11294)) == 1) ? 0x1 : 0x0) & ((v11476 == 1) ? 0x1 : 0x0)) | (((~(v11446) & ~(v11450)) == 1) ? 0x1 : 0x0))))
  t104 = concat(0x0, ((((~(v11345) & ~(v11349)) == 1) ? 0x1 : 0x0) & ((v11524 == 1) ? 0x1 : 0x0)))
  t105 = concat(0x0, (((((~(v11345) & ~(v11349)) == 1) ? 0x1 : 0x0) & ((v11524 == 1) ? 0x1 : 0x0)) | (((~(v11496) & ~(v11500)) == 1) ? 0x1 : 0x0)))
  t106 = concat(0x0, ((((((~(v11345) & ~(v11349)) == 1) ? 0x1 : 0x0) & ((v11524 == 1) ? 0x1 : 0x0)) | (((~(v11496) & ~(v11500)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11412)))
  t107 = concat(0x0, ((extract<7:0>(v11412) + (((((~(v11290) & ~(v11294)) == 1) ? 0x1 : 0x0) & ((v11476 == 1) ? 0x1 : 0x0)) | (((~(v11446) & ~(v11450)) == 1) ? 0x1 : 0x0))) - ((((((~(v11345) & ~(v11349)) == 1) ? 0x1 : 0x0) & ((v11524 == 1) ? 0x1 : 0x0)) | (((~(v11496) & ~(v11500)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11412))))
  t108 = (v11403 & v11574)
  t109 = zext<?>(v11584)
  t110 = (v11585 << 0x3a)
  t111 = (v11576 | v11587)
  t112 = (v11601 * v11594)
  t113 = (v11609 * v11607)
  t114 = (v11615 * v11594)
  t115 = (v11626 + v11611)
  t116 = (v11622 - v11638)
  t117 = (v11673 + v11611)
  t118 = (v11687 - v11656)
  t119 = (v11675 + v11694)
  t120 = (v11603 + v11656)
  t121 = (v11718 - v11656)
  t122 = (v11862 - v11854)
  t123 = (v11872 + v11864)
  t124 = (v11935 + v11929)
  t125 = (v12541 + v12533)
  t126 = (v12473 - v12561)
  t127 = (v12594 - v12557)
  t128 = (v12626 + v12618)
  t129 = (v12525 + v12616)
  t130 = (v12644 - v12616)
  t131 = (v12968 - v12953)
  t132 = (v13315 - v13313)
  t133 = (v13327 + v13317)
  t134 = (v13587 - v13313)
  t135 = (v13327 + v13589)
  t136 = (v13597 - v13581)
  t137 = (v13306 + v13313)
  t138 = (v13613 + v13581)
  t139 = (v13621 + v13631)
  t140 = (v13669 + v13317)
  t141 = (v13669 + v13589)
  t142 = (v13683 - v13679)
  t143 = (v13660 + v13313)
  t144 = (v13699 + v13679)
  t145 = (v13707 + v13715)
  t146 = (v13753 + v13317)
  t147 = (v13753 + v13589)
  t148 = (v13767 - v13763)
  t149 = (v13744 + v13313)
  t150 = (v13783 + v13763)
  t151 = (v13791 + v13799)
  t152 = (v13837 + v13317)
  t153 = (v13837 + v13589)
  t154 = (v13851 - v13847)
  t155 = (v13828 + v13313)
  t156 = (v13867 + v13847)
  t157 = (v13875 + v13883)
  t158 = (v13589 - v13912)
  t159 = (v13912 + v13313)
  t160 = (v13317 - v13951)
  t161 = (v13966 + v13958)
  t162 = (v13313 - v13458)
  t163 = (v13976 + v13951)
  t164 = (v13984 - v13994)
  t165 = (v14009 + v14001)
  t166 = (v14011 + v14019)
  t167 = (v14060 - v14033)
  t168 = (v14076 + v14068)
  t169 = (v14086 + v14033)
  t170 = (v14105 + v14115)
  t171 = (v17656 >> 0x2)
  t172 = zext<?>(v17665)
  t173 = (v17666 * v17648)
  t174 = zext<?>(v17696)
  t175 = zext<?>(v17816)
  t176 = zext<?>(v17819)
  t177 = zext<?>(v17827)
  t178 = zext<?>(v17837)
  t179 = zext<?>(v17845)
  t180 = zext<?>(v17854)
  t181 = zext<?>(v17863)
  t182 = zext<?>(v17866)
  t183 = zext<?>(v17877)
  t184 = zext<?>(v17882)
  t185 = zext<?>(v17890)
  t186 = zext<?>(v17898)
  t187 = zext<?>(v17935)
  t188 = zext<?>(v17938)
  t189 = zext<?>(v17961)
  t190 = zext<?>(v17992)
  t191 = zext<?>(v17995)
  t192 = concat(0x0, (((~(v18026) & ~(v18030)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v18073)
  t194 = zext<?>(v18084)
  t195 = zext<?>(v18117)
  t196 = concat(0x0, ((v18143 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v18151)
  t198 = zext<?>(v18159)
  t199 = zext<?>(v18164)
  t200 = zext<?>(v18173)
  t201 = zext<?>(v18205)
  t202 = concat(0x0, (((~(v18199) & ~(v18203)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v18212)
  t204 = zext<?>(v18221)
  t205 = zext<?>(v18232)
  t206 = zext<?>(v18240)
  t207 = zext<?>(v18292)
  t208 = zext<?>(v18295)
  t209 = zext<?>(v18328)
  t210 = zext<?>(v18362)
  t211 = zext<?>(v18370)
  t212 = concat(0x0, (((~(v18389) & ~(v18393)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v18397)
  t214 = concat(0x0, ((v18412 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v18416)
  t216 = zext<?>(v18424)
  t217 = zext<?>(v18432)
  t218 = concat(0x0, ((v18452 == 1) ? 0x1 : 0x0))
  t219 = concat(0x0, ((v18472 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v18476)
  t221 = zext<?>(v18484)
  t222 = zext<?>(v18567)
  t223 = zext<?>(v18582)
  t224 = concat(extract<63:16>(v18583), (extract<15:0>(v18208) + extract<15:0>(v18173)))
  t225 = concat(0x0, ((v18591 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v18595)
  t227 = concat(0x0, (((~(v18612) & ~(v18616)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v18637)
  t229 = zext<?>(v18645)
  t230 = zext<?>(v18648)
  t231 = zext<?>(v18657)
  t232 = zext<?>(v18666)
  t233 = zext<?>(v18689)
  t234 = zext<?>(v19361)
  t235 = zext<?>(v19587)
  t236 = zext<?>(v19595)
  t237 = zext<?>(v19608)
  t238 = zext<?>(v19619)
  t239 = zext<?>(v19744)
  t240 = zext<?>(v19791)
  t241 = zext<?>(v19810)
  t242 = zext<?>(v19825)
  t243 = concat(0x0, (((~(v20580) & ~(v20584)) == 1) ? 0x1 : 0x0))
  t244 = zext<?>(v20962)
  t245 = zext<?>(v20991)
  t246 = concat(0x0, ((v21053 == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v21292)
  t248 = concat(0x0, (((~(v21322) & ~(v21326)) == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v21339)
  t250 = zext<?>(v21347)
  t251 = zext<?>(v21350)
  t252 = zext<?>(v21370)
  t253 = zext<?>(v21389)
  t254 = zext<?>(v21400)
  t255 = zext<?>(v21415)
  t256 = zext<?>(v21424)
  t257 = zext<?>(v21433)
  t258 = zext<?>(v21448)
  t259 = zext<?>(v21456)
  t260 = zext<?>(v22348)
  t261 = zext<?>(v22357)
  t262 = concat(0x0, (((~(v22555) & ~(v22559)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v22565)
  t264 = zext<?>(v22568)
  t265 = concat(0x0, ((v22589 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v22593)
  t267 = zext<?>(v22601)
  t268 = zext<?>(v22966)
  t269 = concat(0x0, ((v23008 == 1) ? 0x1 : 0x0))
  t270 = concat(0x0, ((v23028 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v23032)
  t272 = zext<?>(v23040)
  t273 = zext<?>(v23314)
  t274 = zext<?>(v23322)
  t275 = zext<?>(v23325)
  t276 = zext<?>(v23340)
  t277 = concat(extract<63:16>(v23343), (extract<15:0>(v21370) + extract<15:0>(v21328)))
  t278 = concat(0x0, ((v23351 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v23355)
  t280 = concat(0x0, (((~(v23374) & ~(v23378)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v23382)
  t282 = zext<?>(v23390)
  t283 = zext<?>(v23399)
  t284 = zext<?>(v23408)
  t285 = zext<?>(v23423)
  t286 = zext<?>(v23776)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v3009)
  t372 = extract<55:48>(v3009)
  t373 = extract<47:40>(v3009)
  t374 = extract<39:32>(v3009)
  t375 = extract<31:24>(v3009)
  t376 = extract<23:16>(v3009)
  t377 = extract<15:8>(v3009)
  t378 = extract<63:56>(v3022)
  t379 = extract<55:48>(v3022)
  t380 = extract<47:40>(v3022)
  t381 = extract<39:32>(v3022)
  t382 = extract<31:24>(v3022)
  t383 = extract<23:16>(v3022)
  t384 = extract<15:8>(v3022)
  t385 = extract<63:56>(v3048)
  t386 = extract<55:48>(v3048)
  t387 = extract<47:40>(v3048)
  t388 = extract<39:32>(v3048)
  t389 = extract<31:24>(v3048)
  t390 = extract<23:16>(v3048)
  t391 = extract<15:8>(v3048)
  t392 = extract<63:56>(v3063)
  t393 = extract<55:48>(v3063)
  t394 = extract<47:40>(v3063)
  t395 = extract<39:32>(v3063)
  t396 = extract<31:24>(v3063)
  t397 = extract<23:16>(v3063)
  t398 = extract<15:8>(v3063)
  t399 = extract<63:56>(v3089)
  t400 = extract<55:48>(v3089)
  t401 = extract<47:40>(v3089)
  t402 = extract<39:32>(v3089)
  t403 = extract<31:24>(v3089)
  t404 = extract<23:16>(v3089)
  t405 = extract<15:8>(v3089)
  t406 = extract<63:56>(v3128)
  t407 = extract<55:48>(v3128)
  t408 = extract<47:40>(v3128)
  t409 = extract<39:32>(v3128)
  t410 = extract<31:24>(v3128)
  t411 = extract<23:16>(v3128)
  t412 = extract<15:8>(v3128)
  t413 = (v4445 - v4452)
  t414 = ((v4467 == 1) ? 0x1 : 0x0)
  t415 = (v4539 - v4546)
  t416 = (v4663 - v4670)
  t417 = extract<31:0>(v4707)
  t418 = ((v4692 == 1) ? 0x1 : 0x0)
  t419 = extract<63:56>(v4781)
  t420 = extract<55:48>(v4781)
  t421 = extract<47:40>(v4781)
  t422 = extract<39:32>(v4781)
  t423 = extract<31:24>(v4781)
  t424 = extract<23:16>(v4781)
  t425 = extract<15:8>(v4781)
  t426 = extract<63:56>(v5428)
  t427 = extract<55:48>(v5428)
  t428 = extract<47:40>(v5428)
  t429 = extract<39:32>(v5428)
  t430 = extract<31:24>(v5428)
  t431 = extract<23:16>(v5428)
  t432 = extract<15:8>(v5428)
  t433 = extract<63:56>(v5498)
  t434 = extract<55:48>(v5498)
  t435 = extract<47:40>(v5498)
  t436 = extract<39:32>(v5498)
  t437 = extract<31:24>(v5498)
  t438 = extract<23:16>(v5498)
  t439 = extract<15:8>(v5498)
  t440 = extract<63:56>(v5529)
  t441 = extract<55:48>(v5529)
  t442 = extract<47:40>(v5529)
  t443 = extract<39:32>(v5529)
  t444 = extract<31:24>(v5529)
  t445 = extract<23:16>(v5529)
  t446 = extract<15:8>(v5529)
  t447 = extract<63:56>(v5625)
  t448 = extract<55:48>(v5625)
  t449 = extract<47:40>(v5625)
  t450 = extract<39:32>(v5625)
  t451 = extract<31:24>(v5625)
  t452 = extract<23:16>(v5625)
  t453 = extract<15:8>(v5625)
  t454 = extract<63:56>(v5687)
  t455 = extract<55:48>(v5687)
  t456 = extract<47:40>(v5687)
  t457 = extract<39:32>(v5687)
  t458 = extract<31:24>(v5687)
  t459 = extract<23:16>(v5687)
  t460 = extract<15:8>(v5687)
  t461 = extract<63:56>(v5951)
  t462 = extract<55:48>(v5951)
  t463 = extract<47:40>(v5951)
  t464 = extract<39:32>(v5951)
  t465 = extract<31:24>(v5951)
  t466 = extract<23:16>(v5951)
  t467 = extract<15:8>(v5951)
  t468 = extract<63:56>(v6297)
  t469 = extract<55:48>(v6297)
  t470 = extract<47:40>(v6297)
  t471 = extract<39:32>(v6297)
  t472 = extract<31:24>(v6297)
  t473 = extract<23:16>(v6297)
  t474 = extract<15:8>(v6297)
  t475 = extract<63:56>(v6337)
  t476 = extract<55:48>(v6337)
  t477 = extract<47:40>(v6337)
  t478 = extract<39:32>(v6337)
  t479 = extract<31:24>(v6337)
  t480 = extract<23:16>(v6337)
  t481 = extract<15:8>(v6337)
  t482 = extract<63:56>(v6350)
  t483 = extract<55:48>(v6350)
  t484 = extract<47:40>(v6350)
  t485 = extract<39:32>(v6350)
  t486 = extract<31:24>(v6350)
  t487 = extract<23:16>(v6350)
  t488 = extract<15:8>(v6350)
  t489 = extract<63:56>(v6520)
  t490 = extract<55:48>(v6520)
  t491 = extract<47:40>(v6520)
  t492 = extract<39:32>(v6520)
  t493 = extract<31:24>(v6520)
  t494 = extract<23:16>(v6520)
  t495 = extract<15:8>(v6520)
  t496 = extract<63:56>(v6546)
  t497 = extract<55:48>(v6546)
  t498 = extract<47:40>(v6546)
  t499 = extract<39:32>(v6546)
  t500 = extract<31:24>(v6546)
  t501 = extract<23:16>(v6546)
  t502 = extract<15:8>(v6546)
  t503 = extract<63:56>(v6559)
  t504 = extract<55:48>(v6559)
  t505 = extract<47:40>(v6559)
  t506 = extract<39:32>(v6559)
  t507 = extract<31:24>(v6559)
  t508 = extract<23:16>(v6559)
  t509 = extract<15:8>(v6559)
  t510 = extract<63:56>(v6598)
  t511 = extract<55:48>(v6598)
  t512 = extract<47:40>(v6598)
  t513 = extract<39:32>(v6598)
  t514 = extract<31:24>(v6598)
  t515 = extract<23:16>(v6598)
  t516 = extract<15:8>(v6598)
  t517 = extract<63:56>(v11132)
  t518 = extract<55:48>(v11132)
  t519 = extract<47:40>(v11132)
  t520 = extract<39:32>(v11132)
  t521 = extract<31:24>(v11132)
  t522 = extract<23:16>(v11132)
  t523 = extract<15:8>(v11132)
  t524 = (0x201b | extract<31:0>(v11155))
  t525 = extract<31:0>((v10376 + v11155))
  t526 = (v11165 + 0x3f)
  t527 = (v11168 - v11157)
  t528 = extract<31:0>(v11155)
  t529 = (v11208 & 0x1fffffff)
  t530 = (v11168 & 0x1fffffff)
  t531 = (v11190 & 0x1fffffff)
  t532 = extract<31:0>(v11237)
  t533 = (v11244 & 0x1fffffff)
  t534 = (v11211 - v11219)
  t535 = (v11306 + extract<31:0>(v11296))
  t536 = (v11309 & 0x1fffffff)
  t537 = (v11227 - v11219)
  t538 = extract<63:56>(v11355)
  t539 = extract<55:48>(v11355)
  t540 = extract<47:40>(v11355)
  t541 = extract<39:32>(v11355)
  t542 = extract<31:24>(v11355)
  t543 = extract<23:16>(v11355)
  t544 = extract<15:8>(v11355)
  t545 = (v11328 + extract<31:0>(v11351))
  t546 = (v11309 - v11370)
  t547 = (0x1fffffff & v11379)
  t548 = (v11247 - v11320)
  t549 = extract<31:0>(v11296)
  t550 = (v11388 - v11320)
  t551 = (v11370 & 0x1fffffff)
  t552 = ((extract<7:0>(v11412) + (((((~(v11290) & ~(v11294)) == 1) ? 0x1 : 0x0) & ((v11476 == 1) ? 0x1 : 0x0)) | (((~(v11446) & ~(v11450)) == 1) ? 0x1 : 0x0))) - ((((((~(v11345) & ~(v11349)) == 1) ? 0x1 : 0x0) & ((v11524 == 1) ? 0x1 : 0x0)) | (((~(v11496) & ~(v11500)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11412)))
  t553 = zext<?>(v11583)
  t554 = extract<63:56>(v11754)
  t555 = extract<55:48>(v11754)
  t556 = extract<47:40>(v11754)
  t557 = extract<39:32>(v11754)
  t558 = extract<31:24>(v11754)
  t559 = extract<23:16>(v11754)
  t560 = extract<15:8>(v11754)
  t561 = extract<63:56>(v12106)
  t562 = extract<55:48>(v12106)
  t563 = extract<47:40>(v12106)
  t564 = extract<39:32>(v12106)
  t565 = extract<31:24>(v12106)
  t566 = extract<23:16>(v12106)
  t567 = extract<15:8>(v12106)
  t568 = extract<63:56>(v12119)
  t569 = extract<55:48>(v12119)
  t570 = extract<47:40>(v12119)
  t571 = extract<39:32>(v12119)
  t572 = extract<31:24>(v12119)
  t573 = extract<23:16>(v12119)
  t574 = extract<15:8>(v12119)
  t575 = extract<63:56>(v11943)
  t576 = extract<55:48>(v11943)
  t577 = extract<47:40>(v11943)
  t578 = extract<39:32>(v11943)
  t579 = extract<31:24>(v11943)
  t580 = extract<23:16>(v11943)
  t581 = extract<15:8>(v11943)
  t582 = extract<63:56>(v12071)
  t583 = extract<55:48>(v12071)
  t584 = extract<47:40>(v12071)
  t585 = extract<39:32>(v12071)
  t586 = extract<31:24>(v12071)
  t587 = extract<23:16>(v12071)
  t588 = extract<15:8>(v12071)
  t589 = extract<63:56>(v12680)
  t590 = extract<55:48>(v12680)
  t591 = extract<47:40>(v12680)
  t592 = extract<39:32>(v12680)
  t593 = extract<31:24>(v12680)
  t594 = extract<23:16>(v12680)
  t595 = extract<15:8>(v12680)
  t596 = extract<63:56>(v12924)
  t597 = extract<55:48>(v12924)
  t598 = extract<47:40>(v12924)
  t599 = extract<39:32>(v12924)
  t600 = extract<31:24>(v12924)
  t601 = extract<23:16>(v12924)
  t602 = extract<15:8>(v12924)
  t603 = extract<63:56>(v12953)
  t604 = extract<55:48>(v12953)
  t605 = extract<47:40>(v12953)
  t606 = extract<39:32>(v12953)
  t607 = extract<31:24>(v12953)
  t608 = extract<23:16>(v12953)
  t609 = extract<15:8>(v12953)
  t610 = extract<63:56>(v13432)
  t611 = extract<55:48>(v13432)
  t612 = extract<47:40>(v13432)
  t613 = extract<39:32>(v13432)
  t614 = extract<31:24>(v13432)
  t615 = extract<23:16>(v13432)
  t616 = extract<15:8>(v13432)
  t617 = extract<63:56>(v13445)
  t618 = extract<55:48>(v13445)
  t619 = extract<47:40>(v13445)
  t620 = extract<39:32>(v13445)
  t621 = extract<31:24>(v13445)
  t622 = extract<23:16>(v13445)
  t623 = extract<15:8>(v13445)
  t624 = extract<63:56>(v13473)
  t625 = extract<55:48>(v13473)
  t626 = extract<47:40>(v13473)
  t627 = extract<39:32>(v13473)
  t628 = extract<31:24>(v13473)
  t629 = extract<23:16>(v13473)
  t630 = extract<15:8>(v13473)
  t631 = extract<63:56>(v13486)
  t632 = extract<55:48>(v13486)
  t633 = extract<47:40>(v13486)
  t634 = extract<39:32>(v13486)
  t635 = extract<31:24>(v13486)
  t636 = extract<23:16>(v13486)
  t637 = extract<15:8>(v13486)
  t638 = extract<63:56>(v13512)
  t639 = extract<55:48>(v13512)
  t640 = extract<47:40>(v13512)
  t641 = extract<39:32>(v13512)
  t642 = extract<31:24>(v13512)
  t643 = extract<23:16>(v13512)
  t644 = extract<15:8>(v13512)
  t645 = extract<63:56>(v13525)
  t646 = extract<55:48>(v13525)
  t647 = extract<47:40>(v13525)
  t648 = extract<39:32>(v13525)
  t649 = extract<31:24>(v13525)
  t650 = extract<23:16>(v13525)
  t651 = extract<15:8>(v13525)
  t652 = extract<63:56>(v13538)
  t653 = extract<55:48>(v13538)
  t654 = extract<47:40>(v13538)
  t655 = extract<39:32>(v13538)
  t656 = extract<31:24>(v13538)
  t657 = extract<23:16>(v13538)
  t658 = extract<15:8>(v13538)
  t659 = extract<31:0>(v17658)
  t660 = extract<31:0>(v17668)
  t661 = extract<31:0>(v17705)
  t662 = (v17816 & 0x7ff)
  t663 = (v17696 & 0x7ff)
  t664 = (v17696 & 0x339)
  t665 = (v17837 + v17837)
  t666 = -(v17845)
  t667 = extract<31:0>((v17719 + v17855))
  t668 = (v17863 + 0x739)
  t669 = extract<31:0>((v17719 + v17875))
  t670 = (v17877 & 0x7ff)
  t671 = (v17866 & 0x7ff)
  t672 = extract<31:0>(v17933)
  t673 = (v17935 >> 0xb)
  t674 = extract<63:56>(v17939)
  t675 = extract<55:48>(v17939)
  t676 = extract<47:40>(v17939)
  t677 = extract<39:32>(v17939)
  t678 = extract<31:24>(v17938)
  t679 = extract<23:16>(v17938)
  t680 = extract<15:8>(v17938)
  t681 = (v17938 & 0x7ff)
  t682 = extract<31:24>(v17961)
  t683 = extract<23:16>(v17961)
  t684 = extract<15:8>(v17961)
  t685 = (v17992 >> 0xa)
  t686 = extract<31:24>(v17995)
  t687 = extract<23:16>(v17995)
  t688 = extract<15:8>(v17995)
  t689 = (extract<15:0>(v17819) - extract<15:0>(v17827))
  t690 = (v17938 + extract<31:0>(v18032))
  t691 = (v18073 & 0x7ff)
  t692 = extract<31:24>(v18084)
  t693 = extract<23:16>(v18084)
  t694 = extract<15:8>(v18084)
  t695 = extract<31:24>(v18117)
  t696 = extract<23:16>(v18117)
  t697 = extract<15:8>(v18117)
  t698 = (v17890 - 0x739)
  t699 = (v17882 >> 0xa)
  t700 = extract<31:0>((v18152 + (v18107 * 0x2)))
  t701 = (v18073 + extract<31:0>(v18149))
  t702 = (v18159 & 0x4f)
  t703 = extract<31:24>(v18173)
  t704 = extract<23:16>(v18173)
  t705 = extract<15:8>(v18173)
  t706 = extract<7:0>(v18173)
  t707 = (extract<15:0>(v17898) - extract<15:0>(v17890))
  t708 = extract<31:0>((0x27 + (v18107 + v18149)))
  t709 = (v18205 - extract<31:0>(v18208))
  t710 = (v18212 - v18173)
  t711 = (v18221 << 0xb)
  t712 = (v18232 | v17898)
  t713 = extract<63:56>(v18241)
  t714 = extract<55:48>(v18241)
  t715 = extract<47:40>(v18241)
  t716 = extract<39:32>(v18241)
  t717 = extract<31:24>(v18240)
  t718 = extract<23:16>(v18240)
  t719 = extract<15:8>(v18240)
  t720 = extract<63:56>(v17933)
  t721 = extract<55:48>(v17933)
  t722 = extract<47:40>(v17933)
  t723 = extract<39:32>(v17933)
  t724 = extract<31:24>(v17933)
  t725 = extract<23:16>(v17933)
  t726 = extract<15:8>(v17933)
  t727 = (v18292 >> 0x16)
  t728 = extract<63:56>(v18296)
  t729 = extract<55:48>(v18296)
  t730 = extract<47:40>(v18296)
  t731 = extract<39:32>(v18296)
  t732 = extract<31:24>(v18295)
  t733 = extract<23:16>(v18295)
  t734 = extract<15:8>(v18295)
  t735 = (extract<31:0>(v17933) >> 0x15)
  t736 = extract<31:24>(v18328)
  t737 = extract<23:16>(v18328)
  t738 = extract<15:8>(v18328)
  t739 = extract<7:0>(v18328)
  t740 = (v18205 & 0x7ff)
  t741 = (v18221 & 0x7ff)
  t742 = (extract<15:0>(v17961) - extract<15:0>(v18084))
  t743 = extract<31:0>(v18032)
  t744 = (v18397 & 0x7ff)
  t745 = (extract<31:0>(v18414) & extract<31:0>(v18032))
  t746 = (v18416 | extract<31:0>(v18395))
  t747 = (v18424 + v18295)
  t748 = (extract<15:0>(v18362) - 0x27)
  t749 = (v18164 & 0x7ff)
  t750 = (extract<31:0>(v18474) & extract<31:0>(v18149))
  t751 = (v18476 | extract<31:0>(v18458))
  t752 = (v18432 & 0xa)
  t753 = extract<31:0>(v18208)
  t754 = (extract<31:0>(v18593) & extract<31:0>(v18208))
  t755 = (extract<15:0>(v18370) - extract<15:0>(v18362))
  t756 = (extract<31:0>(v18635) | v18595)
  t757 = extract<31:0>((v18638 + (v18568 * 0x2)))
  t758 = (v18432 + v18484)
  t759 = (v18648 - v18645)
  t760 = (v18657 << 0x16)
  t761 = extract<63:56>(v18667)
  t762 = extract<55:48>(v18667)
  t763 = extract<47:40>(v18667)
  t764 = extract<39:32>(v18667)
  t765 = extract<31:24>(v18666)
  t766 = extract<23:16>(v18666)
  t767 = extract<15:8>(v18666)
  t768 = (v18240 & 0x3fffff)
  t769 = extract<63:56>(v18690)
  t770 = extract<55:48>(v18690)
  t771 = extract<47:40>(v18690)
  t772 = extract<39:32>(v18690)
  t773 = extract<31:24>(v18689)
  t774 = extract<23:16>(v18689)
  t775 = extract<15:8>(v18689)
  t776 = extract<31:0>(v19359)
  t777 = (v19361 & 0x1)
  t778 = (v19587 + v19587)
  t779 = (v19361 + 0x401)
  t780 = (v19608 - v19595)
  t781 = (v19361 & 0x7ff)
  t782 = extract<31:24>(v19744)
  t783 = extract<23:16>(v19744)
  t784 = extract<15:8>(v19744)
  t785 = extract<63:56>(v19792)
  t786 = extract<55:48>(v19792)
  t787 = extract<47:40>(v19792)
  t788 = extract<39:32>(v19792)
  t789 = extract<31:24>(v19791)
  t790 = extract<23:16>(v19791)
  t791 = extract<15:8>(v19791)
  t792 = (v19608 & 0x7ff)
  t793 = extract<31:24>(v19810)
  t794 = extract<23:16>(v19810)
  t795 = extract<15:8>(v19810)
  t796 = extract<7:0>(v19810)
  t797 = (v19619 & 0x7ff)
  t798 = extract<31:24>(v19825)
  t799 = extract<23:16>(v19825)
  t800 = extract<15:8>(v19825)
  t801 = -(extract<15:0>(v19744))
  t802 = extract<31:0>(v20586)
  t803 = (v17938 + extract<31:0>(v20586))
  t804 = (v20962 & 0x7ff)
  t805 = extract<31:24>(v20991)
  t806 = extract<23:16>(v20991)
  t807 = extract<15:8>(v20991)
  t808 = (v19810 - 0x401)
  t809 = extract<63:56>(v21293)
  t810 = extract<55:48>(v21293)
  t811 = extract<47:40>(v21293)
  t812 = extract<39:32>(v21293)
  t813 = extract<31:24>(v21292)
  t814 = extract<23:16>(v21292)
  t815 = extract<15:8>(v21292)
  t816 = (extract<15:0>(v19825) - extract<15:0>(v19810))
  t817 = (((~(v21322) & ~(v21326)) == 1) ? 0x1 : 0x0)
  t818 = extract<31:0>(v21328)
  t819 = (v19791 >> 0xa)
  t820 = extract<31:0>((v21340 + (v21282 * 0x2)))
  t821 = (v20962 + extract<31:0>(v21061))
  t822 = extract<63:56>(v21351)
  t823 = extract<55:48>(v21351)
  t824 = extract<47:40>(v21351)
  t825 = extract<39:32>(v21351)
  t826 = extract<31:24>(v21350)
  t827 = extract<23:16>(v21350)
  t828 = extract<15:8>(v21350)
  t829 = (v21347 & 0x107)
  t830 = extract<31:24>(v21370)
  t831 = extract<23:16>(v21370)
  t832 = extract<15:8>(v21370)
  t833 = (v21350 + 0x483)
  t834 = (v21389 & 0x7ff)
  t835 = extract<31:24>(v21400)
  t836 = extract<23:16>(v21400)
  t837 = extract<15:8>(v21400)
  t838 = (v21389 - extract<31:0>(v21328))
  t839 = (v21415 - v21370)
  t840 = (0x7ff & v21424)
  t841 = extract<31:24>(v21433)
  t842 = extract<23:16>(v21433)
  t843 = extract<15:8>(v21433)
  t844 = (v21424 << 0xb)
  t845 = (v21448 | v19825)
  t846 = extract<63:56>(v21457)
  t847 = extract<55:48>(v21457)
  t848 = extract<47:40>(v21457)
  t849 = extract<39:32>(v21457)
  t850 = extract<31:24>(v21456)
  t851 = extract<23:16>(v21456)
  t852 = extract<15:8>(v21456)
  t853 = (v18666 + v18689)
  t854 = (v22348 + 0x2800000)
  t855 = -(extract<15:0>(v20991))
  t856 = (v17938 + v22565)
  t857 = (v22568 & 0x7ff)
  t858 = (extract<31:0>(v22591) & v22565)
  t859 = (v22593 | extract<31:0>(v22561))
  t860 = extract<31:24>(v22357)
  t861 = extract<23:16>(v22357)
  t862 = extract<15:8>(v22357)
  t863 = (v18295 + v22601)
  t864 = (v21400 - 0x483)
  t865 = (v21350 & 0x7ff)
  t866 = (extract<31:0>(v23030) & concat(v21068, v21069, v21070, v21071))
  t867 = (v23032 | extract<31:0>(v23014))
  t868 = (v21292 >> 0xa)
  t869 = extract<31:0>((v23315 + (v23306 * 0x2)))
  t870 = (v23322 & 0x16d)
  t871 = (extract<31:0>(v23353) & v23340)
  t872 = (extract<15:0>(v21433) - extract<15:0>(v21400))
  t873 = (extract<31:0>(v23380) | v23355)
  t874 = (v23382 + v23325)
  t875 = (v22966 + v23040)
  t876 = (v23399 - v23390)
  t877 = (v21456 & 0x3fffff)
  t878 = extract<63:56>(v23424)
  t879 = extract<55:48>(v23424)
  t880 = extract<47:40>(v23424)
  t881 = extract<39:32>(v23424)
  t882 = extract<31:24>(v23423)
  t883 = extract<23:16>(v23423)
  t884 = extract<15:8>(v23423)
  t885 = (v23408 << 0x16)
  t886 = extract<63:56>(v23777)
  t887 = extract<55:48>(v23777)
  t888 = extract<47:40>(v23777)
  t889 = extract<39:32>(v23777)
  t890 = extract<31:24>(v23776)
  t891 = extract<23:16>(v23776)
  t892 = extract<15:8>(v23776)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014a937: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14104ab71: mov rbp, rsp
    rbp = v2770;

    // 0x14104ab7b: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14104abb0: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14104abe5: mov r10, rdx
    r10 = v2892;

    // 0x14104abef: mov rax, rdi
    rax = v2843;

    // 0x14104ac37: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14104ac54: movq xmm1, rdx
    zmm1 = 0x0;

    // 0x14104ac59: punpcklqdq xmm0, xmm1
    zmm0 = 0x4218cfe68b48e09a;

    // 0x14104ac5d: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14104ac69: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x14104ac75: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14104ac84: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14104ac93: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x14104ac9b: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14104acb6: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x14104ace0: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x14104ad7b: add r11, rdx
    r11 = v2896;

    // 0x14104ad82: sub rcx, rdx
    rcx = v3307;

    // 0x14104ad92: mov rsi, rax
    rsi = v3348;

    // 0x14104adaf: mov r11, r8
    r11 = v2792;

    // 0x14104add2: mov rbx, rcx
    rbx = v3406;

    // 0x14104addf: mov r8, r9
    r8 = v3061;

    // 0x14104ade2: xor r8, rax
    r8 = v3416;

    // 0x14104ade9: mov rcx, r8
    rcx = v3427;

    // 0x14104adf0: mov rdi, r8
    rdi = v3427;

    // 0x14104adfe: mov r14, r10
    r14 = v2894;

    // 0x14104ae08: add rbx, rdx
    rbx = v3414;

    // 0x14104ae23: mov r8, r9
    r8 = v3061;

    // 0x14104ae26: mov rbx, r9
    rbx = v3061;

    // 0x14104ae29: xor r8, rax
    r8 = v3503;

    // 0x14104ae30: mov rcx, r8
    rcx = v3516;

    // 0x14104ae37: mov rdx, r8
    rdx = v3516;

    // 0x14104ae55: mov r10, rbx
    r10 = v3507;

    // 0x14104ae58: xor r10, r9
    r10 = v3563;

    // 0x14104ae5f: mov rcx, r10
    rcx = v3574;

    // 0x14104ae66: mov r8, r10
    r8 = v3574;

    // 0x14104ae91: mov r9, rbx
    r9 = v3507;

    // 0x14104ae94: xor r9, rdi
    r9 = v3631;

    // 0x14104ae9b: mov rcx, r9
    rcx = v3642;

    // 0x14104aea2: mov r10, r9
    r10 = v3642;

    // 0x14104aeee: mov r9, rbx
    r9 = v3507;

    // 0x14104aef1: xor r9, r8
    r9 = v3738;

    // 0x14104aef8: mov rcx, r9
    rcx = v3749;

    // 0x14104aeff: mov r10, r9
    r10 = v3749;

    // 0x14104af3c: mov rdx, rbx
    rdx = v3507;

    // 0x14104af3f: xor rdx, r8
    rdx = v3828;

    // 0x14104af46: mov rcx, rdx
    rcx = v3839;

    // 0x14104af4d: mov rdi, rdx
    rdi = v3839;

    // 0x14104af64: mov r10, rbx
    r10 = v3507;

    // 0x14104af67: xor r10, r9
    r10 = v3875;

    // 0x14104af6e: mov rcx, r10
    rcx = v3886;

    // 0x14104af75: mov rdx, r10
    rdx = v3886;

    // 0x14104af97: mov r9, rbx
    r9 = v3507;

    // 0x14104af9a: xor r9, r8
    r9 = v3937;

    // 0x14104afa1: mov rcx, r9
    rcx = v3948;

    // 0x14104afa8: mov r10, r9
    r10 = v3948;

    // 0x14104afdd: mov r14, r11
    r14 = v3376;

    // 0x14104aff8: sub rdi, rax
    rdi = v4041;

    // 0x14104affb: imul rdi, r9
    rdi = v4043;

    // 0x14104b010: mov r9, rbx
    r9 = v3507;

    // 0x14104b01a: xor r9, r8
    r9 = v4064;

    // 0x14104b021: mov rcx, r9
    rcx = v4086;

    // 0x14104b028: mov r10, r9
    r10 = v4086;

    // 0x14104b053: mov rsi, r8
    rsi = v4157;

    // 0x14104b060: xor rbx, r8
    rbx = v4161;

    // 0x14104b067: mov rcx, rbx
    rcx = v4170;

    // 0x14104b06e: mov r10, rbx
    r10 = v4170;

    // 0x14104b08f: add rdi, rax
    rdi = v4051;

    // 0x14104b0a6: add rax, rdi
    rax = v4237;

    // 0x14104b0a9: mov r10, rax
    r10 = v4267;

    // 0x14104b0b6: mov r8, qword ptr [rbp - 0x30]
    r8 = v3089;

    // 0x14104b0ba: mov rax, r8
    rax = v4279;

    // 0x14104b0bd: xor rax, rsi
    rax = t1;

    // 0x14104b0c0: imul rax, rsi
    rax = t2;

    // 0x14104b0c4: mov rcx, rax
    rcx = v4290;

    // 0x14104b0c7: shr rcx, 0x3c
    rcx = t3;

    // 0x14104b0cb: mov rdx, rax
    rdx = v4290;

    // 0x14104b0ce: shr rdx, 0x20
    rdx = t4;

    // 0x14104b0d2: shr rdx, cl
    rdx = t5;

    // 0x14104b0d5: xor rdx, rax
    rdx = t6;

    // 0x14104b0e2: mov r9, r8
    r9 = v4279;

    // 0x14104b0e5: xor r9, rdi
    r9 = t7;

    // 0x14104b0e8: imul r9, rdi
    r9 = t8;

    // 0x14104b0ec: mov rcx, r9
    rcx = v4337;

    // 0x14104b0ef: shr rcx, 0x3c
    rcx = t9;

    // 0x14104b0f3: mov rax, r9
    rax = v4337;

    // 0x14104b0f6: shr rax, 0x20
    rax = t10;

    // 0x14104b0fa: shr rax, cl
    rax = t11;

    // 0x14104b0fd: imul rdx, rsi
    rdx = t12;

    // 0x14104b101: xor rax, r9
    rax = t13;

    // 0x14104b104: imul rax, rdi
    rax = t14;

    // 0x14104b10b: mov r15, r11
    r15 = v3376;

    // 0x14104b126: mov r11, r10
    r11 = v4275;

    // 0x14104b137: mov r9, rsi
    r9 = v4439;

    // 0x14104b13a: xor rdx, rax
    rdx = t15;

    // 0x14104b14c: setne sil
    rsi = t16;

    // 0x14104b157: sete bl
    rbx = t17;

    // 0x14104b167: mov rsi, r8
    rsi = v4279;

    // 0x14104b16a: xor rsi, rdx
    rsi = t18;

    // 0x14104b16d: imul rsi, rdx
    rsi = t19;

    // 0x14104b171: mov rcx, rsi
    rcx = v4499;

    // 0x14104b174: shr rcx, 0x3c
    rcx = t20;

    // 0x14104b178: mov rdi, rsi
    rdi = v4499;

    // 0x14104b17b: shr rdi, 0x20
    rdi = t21;

    // 0x14104b17f: shr rdi, cl
    rdi = t22;

    // 0x14104b182: xor rdi, rsi
    rdi = t23;

    // 0x14104b185: imul rdi, rdx
    rdi = t24;

    // 0x14104b189: xor rdi, rax
    rdi = t25;

    // 0x14104b19d: setne sil
    rsi = t26;

    // 0x14104b1a5: sete dl
    rdx = t27;

    // 0x14104b1a8: mov r10, rdx
    r10 = v4583;

    // 0x14104b1b9: mov rsi, r8
    rsi = v4279;

    // 0x14104b1bc: xor rsi, rdx
    rsi = t28;

    // 0x14104b1bf: imul rsi, rdx
    rsi = t29;

    // 0x14104b1c3: mov rcx, rsi
    rcx = v4609;

    // 0x14104b1c6: shr rcx, 0x3c
    rcx = t30;

    // 0x14104b1ca: mov rdi, rsi
    rdi = v4609;

    // 0x14104b1cd: shr rdi, 0x20
    rdi = t31;

    // 0x14104b1d1: shr rdi, cl
    rdi = t32;

    // 0x14104b1d4: xor rdi, rsi
    rdi = t33;

    // 0x14104b1d7: imul rdi, rdx
    rdi = t34;

    // 0x14104b1db: and bl, r10b
    rbx = t35;

    // 0x14104b1e1: xor rdi, rax
    rdi = t36;

    // 0x14104b1f5: setne sil
    rsi = t37;

    // 0x14104b1fd: sete dl
    rdx = t38;

    // 0x14104b200: mov r10d, edx
    r10 = t39;

    // 0x14104b210: mov rsi, r8
    rsi = v4279;

    // 0x14104b213: xor rsi, rdx
    rsi = t40;

    // 0x14104b216: imul rsi, rdx
    rsi = t41;

    // 0x14104b21a: mov rcx, rsi
    rcx = v4730;

    // 0x14104b21d: shr rcx, 0x3c
    rcx = t42;

    // 0x14104b225: mov rdi, rsi
    rdi = v4730;

    // 0x14104b228: shr rdi, 0x20
    rdi = t43;

    // 0x14104b22c: shr rdi, cl
    rdi = t44;

    // 0x14104b22f: xor rdi, rsi
    rdi = t45;

    // 0x14104b232: imul rdi, rdx
    rdi = t46;

    // 0x14104b236: xor rdi, rax
    rdi = t47;

    // 0x14104b240: mov rax, rdi
    rax = v4781;

    // 0x14104b243: mov r12, r11
    r12 = v4424;

    // 0x14104b24a: sub rax, r11
    rax = t48;

    // 0x14104b24d: mov rdx, r9
    rdx = v4443;

    // 0x14104b254: sub rax, r9
    rax = v4814;

    // 0x14104b261: add r14, rax
    r14 = t49;

    // 0x14104b281: mov r13, rsi
    r13 = v4857;

    // 0x14104b284: xor r13, r8
    r13 = v4861;

    // 0x14104b28b: mov rcx, r13
    rcx = v4872;

    // 0x14104b292: mov r9, r13
    r9 = v4872;

    // 0x14104b2a9: mov rax, rsi
    rax = v4857;

    // 0x14104b2ac: xor rax, rdi
    rax = v4908;

    // 0x14104b2b3: mov rcx, rax
    rcx = v4919;

    // 0x14104b2ba: mov r13, rax
    r13 = v4919;

    // 0x14104b2dc: mov rdi, rsi
    rdi = v4857;

    // 0x14104b2df: xor rdi, rax
    rdi = v4970;

    // 0x14104b2e6: mov rcx, rdi
    rcx = v4981;

    // 0x14104b2ed: mov r8, rdi
    r8 = v4981;

    // 0x14104b329: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2894;

    // 0x14104b33a: add rax, r12
    rax = v4801;

    // 0x14104b365: mov rdx, rsi
    rdx = v4857;

    // 0x14104b368: xor rdx, rdi
    rdx = v5127;

    // 0x14104b36f: mov rcx, rdx
    rcx = v5138;

    // 0x14104b376: mov r8, rdx
    r8 = v5138;

    // 0x14104b380: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3319;

    // 0x14104b384: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3473;

    // 0x14104b38b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3707;

    // 0x14104b3b5: mov r8, rdx
    r8 = v5226;

    // 0x14104b3c2: xor rsi, rdx
    rsi = v5230;

    // 0x14104b3c9: mov rcx, rsi
    rcx = v5239;

    // 0x14104b3d0: mov rdi, rsi
    rdi = v5239;

    // 0x14104b3e8: sub rdi, qword ptr [rbp - 0x50]
    rdi = v5286;

    // 0x14104b3ec: sub rdi, r14
    rdi = v5294;

    // 0x14104b3ef: sub rdi, r13
    rdi = v5302;

    // 0x14104b402: mov r14, r8
    r14 = v5228;

    // 0x14104b40c: add rax, r13
    rax = v5339;

    // 0x14104b424: add r15, rcx
    r15 = v5357;

    // 0x14104b435: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3009;

    // 0x14104b43c: sub rax, rdx
    rax = t50;

    // 0x14104b449: add rcx, rax
    rcx = t51;

    // 0x14104b44c: or r14, qword ptr [rbp - 0x28]
    r14 = v5101;

    // 0x14104b454: add rcx, rdx
    rcx = v5397;

    // 0x14104b457: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x14104b464: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2843;

    // 0x14104b47f: mov rax, rcx
    rax = v5472;

    // 0x14104b482: mov r13, rcx
    r13 = v5472;

    // 0x14104b485: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3022;

    // 0x14104b48c: sub rax, rcx
    rax = t52;

    // 0x14104b493: add rax, rcx
    rax = v5484;

    // 0x14104b4a5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3048;

    // 0x14104b4ac: imul rax, rcx
    rax = t53;

    // 0x14104b4b4: add rax, rcx
    rax = v5519;

    // 0x14104b4bf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4570;

    // 0x14104b4c3: or rcx, qword ptr [rbp - 0x108]
    rcx = t54;

    // 0x14104b4ca: mov rax, qword ptr [rbp - 0x88]
    rax = v4469;

    // 0x14104b4d1: or rax, rcx
    rax = t55;

    // 0x14104b4d4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4694;

    // 0x14104b4d8: or rcx, rax
    rcx = t56;

    // 0x14104b4db: or rcx, r14
    rcx = v5568;

    // 0x14104b4e8: imul rax, rcx
    rax = t57;

    // 0x14104b4f6: add rcx, rax
    rcx = t58;

    // 0x14104b513: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3063;

    // 0x14104b51a: imul rax, rcx
    rax = t59;

    // 0x14104b522: add rax, rcx
    rax = v5615;

    // 0x14104b52d: mov rax, qword ptr [rbp - 0x38]
    rax = v3076;

    // 0x14104b539: add r11, rax
    r11 = v5644;

    // 0x14104b544: mov rax, qword ptr [rbp - 0x30]
    rax = v3089;

    // 0x14104b548: sub r13, rax
    r13 = t60;

    // 0x14104b54f: add r13, rax
    r13 = v5673;

    // 0x14104b552: mov eax, dword ptr [rbp - 0x14]
    rax = t61;

    // 0x14104b555: and al, byte ptr [rbp - 1]
    rax = t62;

    // 0x14104b558: and al, byte ptr [rbp - 0x78]
    rax = t63;

    // 0x14104b55e: mov rax, qword ptr [rbp - 0x80]
    rax = v4583;

    // 0x14104b564: mov rdi, rax
    rdi = v5716;

    // 0x14104b567: mov r11, qword ptr [rbp - 0x110]
    r11 = v3102;

    // 0x14104b58a: mov rcx, rax
    rcx = v5727;

    // 0x14104b590: mov r10, rax
    r10 = v5741;

    // 0x14104b593: add rdx, r8
    rdx = v5733;

    // 0x14104b596: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3115;

    // 0x14104b5a5: add rsi, rdx
    rsi = v5748;

    // 0x14104b5a8: add r10, r11
    r10 = v5725;

    // 0x14104b5b8: mov rax, rcx
    rax = v5739;

    // 0x14104b5cc: add rdx, r9
    rdx = v5801;

    // 0x14104b5d3: add rdi, rdx
    rdi = v5805;

    // 0x14104b5d6: mov r8, qword ptr [rbp - 0x120]
    r8 = v2950;

    // 0x14104b5dd: sub r8, r11
    r8 = v5825;

    // 0x14104b5e0: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2984;

    // 0x14104b5e7: sbb rdx, rbx
    rdx = v5835;

    // 0x14104b5ea: add r8, rax
    r8 = v5827;

    // 0x14104b600: add r8, r10
    r8 = v5774;

    // 0x14104b624: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3128;

    // 0x14104b62b: sub rax, rdx
    rax = t64;

    // 0x14104b638: add rcx, rax
    rcx = t65;

    // 0x14104b63f: add rcx, rdx
    rcx = v5927;

    // 0x14104b654: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4028;

    // 0x14104b65b: imul rax, rsi
    rax = v5970;

    // 0x14104b66c: add rax, qword ptr [rbp - 0x90]
    rax = t66;

    // 0x14104b673: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4426;

    // 0x14104b67e: sub rax, rcx
    rax = v5988;

    // 0x14104b68b: add rdx, rax
    rdx = t67;

    // 0x14104b698: imul rax, rsi
    rax = v6020;

    // 0x14104b6a0: add rax, rcx
    rax = v6026;

    // 0x14104b6b0: mov r9, qword ptr [rbp - 0x70]
    r9 = v5048;

    // 0x14104b6b8: add rcx, rdx
    rcx = v6044;

    // 0x14104b6cd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3810;

    // 0x14104b6f0: add rcx, rdx
    rcx = v6091;

    // 0x14104b6f3: imul rcx, rsi
    rcx = v6093;

    // 0x14104b70f: sub rdx, rsi
    rdx = v6105;

    // 0x14104b723: sub rdx, rdi
    rdx = v6127;

    // 0x14104b737: sub rdx, r8
    rdx = v6149;

    // 0x14104b74c: sub rdx, r9
    rdx = v6171;

    // 0x14104b761: add rax, qword ptr [rbp - 0x138]
    rax = v3035;

    // 0x14104b76b: add rax, rsi
    rax = v6223;

    // 0x14104b76e: add rax, rdi
    rax = v6231;

    // 0x14104b771: add rax, r8
    rax = v6239;

    // 0x14104b774: add rax, r9
    rax = v6247;

    // 0x14104b777: add rax, r10
    rax = v6255;

    // 0x14104b791: pop rbp
    rbp = v2057;

    // 0x141ded8a8: mov rbp, rsp
    rbp = v6302;

    // 0x141ded8b2: mov rax, qword ptr [r12]
    rax = v5380;

    // 0x141ded8bd: mov rax, qword ptr [r12 + 8]
    rax = v5428;

    // 0x141ded8c6: mov rax, qword ptr [r12 + 0x30]
    rax = v5498;

    // 0x141ded8d2: mov r8, qword ptr [r12 + 0x198]
    r8 = v6058;

    // 0x141ded90b: mov rdi, rsi
    rdi = v6405;

    // 0x141ded912: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141ded94b: mov rdi, rsi
    rdi = v6420;

    // 0x141ded955: add rax, rdx
    rax = v6478;

    // 0x141ded958: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141ded967: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v5529;

    // 0x141ded976: mov r11, qword ptr [r12 + 0xf0]
    r11 = v5598;

    // 0x141ded985: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141ded994: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141ded9a3: mov rcx, qword ptr [r12 + 0x168]
    rcx = v5888;

    // 0x141ded9b2: mov rcx, qword ptr [r12 + 0x160]
    rcx = v5880;

    // 0x141ded9c1: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5951;

    // 0x141ded9ea: mov rbx, r8
    rbx = v6363;

    // 0x141ded9fb: mov rcx, rsi
    rcx = v6639;

    // 0x141ded9fe: mov r15, rsi
    r15 = v6639;

    // 0x141deda1f: mov rdi, rax
    rdi = v6613;

    // 0x141deda22: mov r9, rax
    r9 = v6613;

    // 0x141deda25: xor rdi, rsi
    rdi = v6680;

    // 0x141deda2c: mov rcx, rdi
    rcx = v6693;

    // 0x141deda33: mov rax, rdi
    rax = v6693;

    // 0x141deda4a: mov r8, r9
    r8 = v6684;

    // 0x141deda4d: xor r8, rdi
    r8 = v6729;

    // 0x141deda54: mov rcx, r8
    rcx = v6740;

    // 0x141deda5b: mov r10, r8
    r10 = v6740;

    // 0x141deda9d: mov r8, r9
    r8 = v6684;

    // 0x141dedaa0: xor r8, rsi
    r8 = v6820;

    // 0x141dedaa7: mov rcx, r8
    rcx = v6842;

    // 0x141dedaae: mov r10, r8
    r10 = v6842;

    // 0x141dedae5: or rcx, rdi
    rcx = v6800;

    // 0x141dedaf6: mov r8, r9
    r8 = v6684;

    // 0x141dedaf9: xor r8, rdi
    r8 = v6945;

    // 0x141dedb00: mov rcx, r8
    rcx = v6956;

    // 0x141dedb07: mov r10, r8
    r10 = v6956;

    // 0x141dedb3f: mov r14, rcx
    r14 = v7037;

    // 0x141dedb4f: mov rcx, r15
    rcx = v6649;

    // 0x141dedb70: mov r11, rax
    r11 = v7075;

    // 0x141dedb73: xor r11, r10
    r11 = v7077;

    // 0x141dedb7a: mov rcx, r11
    rcx = v7088;

    // 0x141dedb81: mov rsi, r11
    rsi = v7088;

    // 0x141dedb98: mov rbx, rax
    rbx = v7075;

    // 0x141dedb9b: xor rbx, r11
    rbx = v7124;

    // 0x141dedba2: mov rcx, rbx
    rcx = v7135;

    // 0x141dedba9: mov r9, rbx
    r9 = v7135;

    // 0x141dedbcb: mov r11, rax
    r11 = v7075;

    // 0x141dedbd2: xor r11, r10
    r11 = v7186;

    // 0x141dedbd9: mov rcx, r11
    rcx = v7208;

    // 0x141dedbe0: mov rbx, r11
    rbx = v7208;

    // 0x141dedbf7: mov r15, rcx
    r15 = v7239;

    // 0x141dedc26: imul r13, r14
    r13 = v6672;

    // 0x141dedc33: or rcx, r15
    rcx = v7246;

    // 0x141dedc44: xor rax, r10
    rax = v7339;

    // 0x141dedc4b: mov rcx, rax
    rcx = v7348;

    // 0x141dedc52: mov rbx, rax
    rbx = v7348;

    // 0x141dedc88: imul r8, rax
    r8 = v7067;

    // 0x141dedca2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6420;

    // 0x141dedcaf: mov r15, qword ptr [rbp - 0x30]
    r15 = v6405;

    // 0x141dedcb7: add rdx, rcx
    rdx = v7485;

    // 0x141dedcc4: mov r10, qword ptr [rcx + rdx]
    r10 = v2843;

    // 0x141dedcd2: mov rsi, r10
    rsi = v7509;

    // 0x141dedcdc: mov rcx, rsi
    rcx = v7522;

    // 0x141dedce3: mov rax, rsi
    rax = v7522;

    // 0x141dedcf7: mov r8, r10
    r8 = v7509;

    // 0x141dedd01: mov rcx, r8
    rcx = v7562;

    // 0x141dedd08: mov r11, r8
    r11 = v7562;

    // 0x141dedd3a: mov rsi, r10
    rsi = v7509;

    // 0x141dedd44: mov rcx, rsi
    rcx = v7640;

    // 0x141dedd4b: mov rdi, rsi
    rdi = v7640;

    // 0x141dedda1: mov rdi, r10
    rdi = v7509;

    // 0x141deddab: mov rcx, rdi
    rcx = v7761;

    // 0x141deddb2: mov r8, rdi
    r8 = v7761;

    // 0x141deddf1: mov rax, r14
    rax = v7044;

    // 0x141deddf4: or rax, rcx
    rax = v7850;

    // 0x141deddf7: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6639;

    // 0x141dede02: imul rcx, rax
    rcx = v7872;

    // 0x141dede0a: mov rdi, rax
    rdi = v7852;

    // 0x141dede14: mov r9, qword ptr [rbp - 0x10]
    r9 = v6424;

    // 0x141dede25: mov r11, rdx
    r11 = v7930;

    // 0x141dede3c: mov rdx, r10
    rdx = v7509;

    // 0x141dede5b: mov rdx, r10
    rdx = v7509;

    // 0x141dede7b: or rax, rcx
    rax = v8075;

    // 0x141dede88: imul rcx, rdi
    rcx = v8091;

    // 0x141dedfe8: mov rax, qword ptr [rbp - 0x10]
    rax = v8113;

    // 0x141dedfec: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8142;

    // 0x141dedff4: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7509;

    // 0x141dee001: mov rax, rdx
    rax = v8709;

    // 0x141dee004: mov r8, rdx
    r8 = v8709;

    // 0x141dee015: mov rsi, rax
    rsi = v8748;

    // 0x141dee01f: mov rsi, r8
    rsi = v8722;

    // 0x141dee053: mov rdi, r8
    rdi = v8722;

    // 0x141dee05d: mov rcx, r8
    rcx = v8846;

    // 0x141dee064: mov rdx, r8
    rdx = v8846;

    // 0x141dee078: mov r10, rdi
    r10 = v8837;

    // 0x141dee082: mov rcx, r10
    rcx = v8886;

    // 0x141dee089: mov r14, r10
    r14 = v8886;

    // 0x141dee0bb: mov r10, rdi
    r10 = v8837;

    // 0x141dee0be: mov r8, rdi
    r8 = v8837;

    // 0x141dee0c8: mov rcx, r8
    rcx = v8966;

    // 0x141dee0cf: mov r9, r8
    r9 = v8966;

    // 0x141dee110: mov r8, r10
    r8 = v8955;

    // 0x141dee113: mov r11, r10
    r11 = v8955;

    // 0x141dee11d: mov rcx, r8
    rcx = v9072;

    // 0x141dee124: mov r9, r8
    r9 = v9072;

    // 0x141dee157: mov r12, qword ptr [rbp - 0x18]
    r12 = v7419;

    // 0x141dee15e: imul rcx, rdi
    rcx = v9024;

    // 0x141dee162: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v6420;

    // 0x141dee169: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7718;

    // 0x141dee17f: mov rax, qword ptr [rbp - 0x68]
    rax = v7930;

    // 0x141dee191: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6363;

    // 0x141dee198: mov r8, qword ptr [rbp - 0x20]
    r8 = v6639;

    // 0x141dee19c: mov rax, r8
    rax = v9229;

    // 0x141dee1af: mov rax, rsi
    rax = v9174;

    // 0x141dee1cc: imul rdx, r12
    rdx = v9243;

    // 0x141dee1e4: mov rdx, r8
    rdx = v9229;

    // 0x141dee207: imul rsi, r12
    rsi = v9325;

    // 0x141dee239: mov rsi, r8
    rsi = v9229;

    // 0x141dee25c: imul rdx, r12
    rdx = v9414;

    // 0x141dee292: mov rdx, r11
    rdx = v9063;

    // 0x141dee29c: mov rcx, rdx
    rcx = v9501;

    // 0x141dee2a3: mov rsi, rdx
    rsi = v9501;

    // 0x141dee2ba: mov r8, qword ptr [rbp - 0x90]
    r8 = v6684;

    // 0x141dee2c1: xor r8, rdx
    r8 = v9537;

    // 0x141dee2c8: mov rcx, r8
    rcx = v9548;

    // 0x141dee2cf: mov rdi, r8
    rdi = v9548;

    // 0x141dee312: mov rcx, rdi
    rcx = v9610;

    // 0x141dee315: sub rcx, rax
    rcx = v9642;

    // 0x141dee32f: mov r12, r9
    r12 = v9216;

    // 0x141dee332: mov r8, r9
    r8 = v9216;

    // 0x141dee33c: mov rcx, r8
    rcx = v9675;

    // 0x141dee343: mov rsi, r8
    rsi = v9675;

    // 0x141dee357: mov r11, r12
    r11 = v9664;

    // 0x141dee361: mov rcx, r11
    rcx = v9715;

    // 0x141dee368: mov rbx, r11
    rbx = v9715;

    // 0x141dee39a: mov r9, r12
    r9 = v9664;

    // 0x141dee3a4: mov rcx, r9
    rcx = v9793;

    // 0x141dee3ab: mov r11, r9
    r11 = v9793;

    // 0x141dee3cc: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6405;

    // 0x141dee3d0: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9285;

    // 0x141dee3ef: imul r15, qword ptr [rbp - 0xb0]
    r15 = v9654;

    // 0x141dee409: mov r9, r12
    r9 = v9664;

    // 0x141dee413: mov rcx, r9
    rcx = v9929;

    // 0x141dee41a: mov r11, r9
    r11 = v9929;

    // 0x141dee445: mov r10, rcx
    r10 = v9990;

    // 0x141dee459: mov r9, r12
    r9 = v9664;

    // 0x141dee463: mov rcx, r9
    rcx = v10021;

    // 0x141dee46a: mov r8, r9
    r8 = v10021;

    // 0x141dee47e: add r15, rax
    r15 = v9898;

    // 0x141dee48e: mov r9, qword ptr [rbp - 0x50]
    r9 = v7509;

    // 0x141dee499: mov rcx, r9
    rcx = v10095;

    // 0x141dee4a0: mov rax, r9
    rax = v10095;

    // 0x141dee4c5: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6363;

    // 0x141dee4cf: lea r13, [r15 + rdi]
    r13 = v10068;

    // 0x141dee4eb: sub rax, rdi
    rax = v10192;

    // 0x141dee4ee: sub rax, r8
    rax = v10211;

    // 0x141dee508: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7075;

    // 0x141dee50c: xor rdx, rax
    rdx = v10237;

    // 0x141dee513: mov rcx, rdx
    rcx = v10248;

    // 0x141dee51a: mov rsi, rdx
    rsi = v10248;

    // 0x141dee539: mov rax, qword ptr [rbp - 0x10]
    rax = v9143;

    // 0x141dee547: mov rax, rsi
    rax = v10288;

    // 0x141dee54d: sub rax, rdi
    rax = v10332;

    // 0x141dee550: sub rax, r8
    rax = v10340;

    // 0x141dee553: sub rax, r14
    rax = v10348;

    // 0x141dee56d: mov r15, r12
    r15 = v9664;

    // 0x141dee570: mov r11, r12
    r11 = v9664;

    // 0x141dee57a: mov rcx, r11
    rcx = v10387;

    // 0x141dee581: mov r9, r11
    r9 = v10387;

    // 0x141dee595: mov rax, r12
    rax = v9664;

    // 0x141dee59f: mov rcx, rax
    rcx = v10427;

    // 0x141dee5a6: mov rdx, rax
    rdx = v10427;

    // 0x141dee5be: mov rax, qword ptr [rbp - 0x18]
    rax = v7419;

    // 0x141dee5c2: mov r12, qword ptr [rbp - 0x30]
    r12 = v6405;

    // 0x141dee5f8: mov rsi, r15
    rsi = v10376;

    // 0x141dee602: mov rcx, rsi
    rcx = v10550;

    // 0x141dee609: mov r9, rsi
    r9 = v10550;

    // 0x141dee645: mov rsi, r15
    rsi = v10376;

    // 0x141dee64f: mov rcx, rsi
    rcx = v10643;

    // 0x141dee656: mov r9, rsi
    r9 = v10643;

    // 0x141dee68f: mov rsi, r15
    rsi = v10376;

    // 0x141dee699: mov rcx, rsi
    rcx = v10729;

    // 0x141dee6a0: mov r9, rsi
    r9 = v10729;

    // 0x141dee6c0: sub r9, rdi
    r9 = v10792;

    // 0x141dee6c3: sub r9, r8
    r9 = v10800;

    // 0x141dee6c6: sub r9, r14
    r9 = v10808;

    // 0x141dee6c9: sub r9, r10
    r9 = v10816;

    // 0x141dee6e0: add r13, r8
    r13 = v10842;

    // 0x141dee6e3: add r13, r14
    r13 = v10850;

    // 0x141dee6e6: add r13, r10
    r13 = v10858;

    // 0x141dee6fa: mov r10, rcx
    r10 = v10767;

    // 0x141dee701: add rdx, rax
    rdx = v10876;

    // 0x141dee712: mov r8, qword ptr [rbp - 0x50]
    r8 = v7509;

    // 0x141dee716: mov rsi, r8
    rsi = v10922;

    // 0x141dee720: mov rcx, rsi
    rcx = v10933;

    // 0x141dee727: mov rdx, rsi
    rdx = v10933;

    // 0x141dee742: mov rcx, r8
    rcx = v10971;

    // 0x141dee749: mov r9, r8
    r9 = v10971;

    // 0x141dee771: mov rcx, r15
    rcx = v10376;

    // 0x141dee774: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6337;

    // 0x141dee778: sub rcx, rdx
    rcx = t68;

    // 0x141dee780: add rdx, rcx
    rdx = v11040;

    // 0x141dee783: sub rax, rdx
    rax = t69;

    // 0x141dee790: add rdi, rax
    rdi = t70;

    // 0x141dee798: add rdx, rdi
    rdx = v11054;

    // 0x141dee79b: add rdi, rcx
    rdi = v11050;

    // 0x141dee79e: mov rax, r10
    rax = v10888;

    // 0x141dee7a1: or rax, qword ptr [rbp - 0x18]
    rax = v10482;

    // 0x141dee7b0: add rdi, rdx
    rdi = v11084;

    // 0x141dee7c0: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6546;

    // 0x141dee7c7: or edx, edi
    rdx = t71;

    // 0x141dee7c9: lea eax, [r15 + rdi]
    rax = t72;

    // 0x141dee7cd: add eax, 0x3f
    rax = t73;

    // 0x141dee7d7: mov ecx, eax
    rcx = t73;

    // 0x141dee7d9: sub eax, edx
    rax = t74;

    // 0x141dee7e2: mov ebx, edi
    rbx = t75;

    // 0x141dee7e4: and ebx, edx
    rbx = t76;

    // 0x141dee7e6: and ecx, edx
    rcx = t77;

    // 0x141dee7e8: and eax, edx
    rax = t78;

    // 0x141dee7f0: shr rdi, 0x1d
    rdi = t79;

    // 0x141dee7f4: mov r13d, edi
    r13 = t80;

    // 0x141dee7f7: and r13d, r11d
    r13 = t81;

    // 0x141dee80d: seta sil
    rsi = t82;

    // 0x141dee814: lea r10d, [r8 + rdi]
    r10 = t83;

    // 0x141dee818: add r10d, esi
    r10 = t84;

    // 0x141dee81b: mov r9d, r10d
    r9 = t84;

    // 0x141dee81e: and r9d, r11d
    r9 = t85;

    // 0x141dee821: or edi, r8d
    rdi = t86;

    // 0x141dee828: seta bl
    rbx = t87;

    // 0x141dee832: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6559;

    // 0x141dee839: mov r14, qword ptr [rbp - 0x28]
    r14 = v9853;

    // 0x141dee841: add edi, ebx
    rdi = t88;

    // 0x141dee843: sub r10d, edi
    r10 = t89;

    // 0x141dee846: and r11d, r10d
    r11 = t90;

    // 0x141dee849: shl r10, 0x1d
    r10 = t91;

    // 0x141dee84d: or rax, r10
    rax = t92;

    // 0x141dee850: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6546;

    // 0x141dee857: shr rcx, 0x3a
    rcx = t93;

    // 0x141dee85e: sete r10b
    r10 = t94;

    // 0x141dee868: or r10b, cl
    r10 = t95;

    // 0x141dee86e: seta r14b
    r14 = t96;

    // 0x141dee872: mov r13, qword ptr [rbp - 0x70]
    r13 = v9374;

    // 0x141dee876: mov r15, qword ptr [rbp - 0x118]
    r15 = v9868;

    // 0x141dee881: add r8d, esi
    r8 = t97;

    // 0x141dee884: sete r8b
    r8 = t98;

    // 0x141dee888: and sil, r8b
    rsi = t99;

    // 0x141dee88b: or sil, r14b
    rsi = t100;

    // 0x141dee891: seta r8b
    r8 = t101;

    // 0x141dee895: mov r9, qword ptr [rbp - 0x68]
    r9 = v9471;

    // 0x141dee899: mov r11, qword ptr [rbp - 0x60]
    r11 = v9883;

    // 0x141dee8a7: sete dil
    rdi = t102;

    // 0x141dee8ab: add dl, cl
    rdx = t95;

    // 0x141dee8ad: add dl, sil
    rdx = t103;

    // 0x141dee8b0: and bl, dil
    rbx = t104;

    // 0x141dee8b3: or bl, r8b
    rbx = t105;

    // 0x141dee8b6: add bl, r10b
    rbx = t106;

    // 0x141dee8b9: sub dl, bl
    rdx = t107;

    // 0x141dee8c5: and rax, rcx
    rax = t108;

    // 0x141dee8c8: movzx ecx, dl
    rcx = t109;

    // 0x141dee8cb: shl rcx, 0x3a
    rcx = t110;

    // 0x141dee8cf: or rax, rcx
    rax = t111;

    // 0x141dee8dc: imul rdx, rax
    rdx = t112;

    // 0x141dee8ea: mov rsi, rax
    rsi = v11594;

    // 0x141dee8ed: imul rsi, rcx
    rsi = t113;

    // 0x141dee8f4: imul rcx, rax
    rcx = t114;

    // 0x141dee8f8: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6350;

    // 0x141dee8ff: add r9, rsi
    r9 = t115;

    // 0x141dee902: mov rax, r9
    rax = v11628;

    // 0x141dee905: imul rax, qword ptr [rbp - 0xe8]
    rax = v11636;

    // 0x141dee90d: sub rcx, rax
    rcx = t116;

    // 0x141dee910: mov r10, qword ptr [rbp - 0x110]
    r10 = v9990;

    // 0x141dee91b: add rcx, rax
    rcx = v11638;

    // 0x141dee91e: mov r14, qword ptr [rbp - 0x10]
    r14 = v10308;

    // 0x141dee922: or r14, qword ptr [rbp - 0x20]
    r14 = v10158;

    // 0x141dee930: add rax, rsi
    rax = t117;

    // 0x141dee93d: mov r8, qword ptr [rbp - 0x38]
    r8 = v6363;

    // 0x141dee944: sub rsi, rcx
    rsi = t118;

    // 0x141dee947: add rax, rsi
    rax = t119;

    // 0x141dee94a: add rdx, rcx
    rdx = t120;

    // 0x141dee94d: mov rsi, r9
    rsi = v11628;

    // 0x141dee950: sub rsi, rcx
    rsi = t121;

    // 0x141dee957: add rdx, rax
    rdx = v11710;

    // 0x141dee95a: sub rsi, rax
    rsi = v11720;

    // 0x141dee95d: mov rax, qword ptr [rbp - 0x40]
    rax = v11102;

    // 0x141dee965: add rsi, rdx
    rsi = v11732;

    // 0x141dee96f: mov r11, qword ptr [rbp - 0x18]
    r11 = v10482;

    // 0x141dee973: mov rdx, r11
    rdx = v11773;

    // 0x141dee976: or rdx, qword ptr [rbp - 0xa8]
    rdx = v7822;

    // 0x141dee97d: or rdx, qword ptr [rbp - 0xb0]
    rdx = v7044;

    // 0x141dee984: or rdx, r14
    rdx = v11784;

    // 0x141dee98b: or rdx, r10
    rdx = v11791;

    // 0x141dee98e: mov r15, qword ptr [rbp - 0x48]
    r15 = v10767;

    // 0x141dee992: or rdx, r15
    rdx = v11809;

    // 0x141dee99f: imul rcx, rdx
    rcx = v11825;

    // 0x141dee9b0: imul r9, qword ptr [rbp - 0x170]
    r9 = v6461;

    // 0x141dee9cc: mov rdi, qword ptr [rbp - 0x168]
    rdi = v6520;

    // 0x141dee9d3: sub rdi, rcx
    rdi = t122;

    // 0x141dee9e0: add rsi, rdi
    rsi = t123;

    // 0x141dee9ef: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9121;

    // 0x141deea05: or rdi, rax
    rdi = v11920;

    // 0x141deea08: imul rdi, rsi
    rdi = v11874;

    // 0x141deea19: add rsi, rdi
    rsi = t124;

    // 0x141deea1c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v7020;

    // 0x141deea23: or rcx, qword ptr [rbp - 0x160]
    rcx = v6807;

    // 0x141deea2a: mov rbx, qword ptr [rbp - 0x158]
    rbx = v6916;

    // 0x141deea31: or rbx, rcx
    rbx = v11953;

    // 0x141deea34: mov r8, qword ptr [rbp - 0x50]
    r8 = v7509;

    // 0x141deea38: mov rcx, r8
    rcx = v11969;

    // 0x141deea3b: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6533;

    // 0x141deea42: sub rcx, rdi
    rcx = v11971;

    // 0x141deea45: or rbx, r14
    rbx = v11666;

    // 0x141deea48: or rbx, r10
    rbx = v11650;

    // 0x141deea5d: sub rcx, rbx
    rcx = v12003;

    // 0x141deea64: add rcx, rbx
    rcx = v11997;

    // 0x141deea67: add rdi, rcx
    rdi = v12019;

    // 0x141deea71: add rcx, rdi
    rcx = v12027;

    // 0x141deea7e: imul rdi, rdx
    rdi = v12055;

    // 0x141deea8f: imul rdx, qword ptr [rbp - 0xb8]
    rdx = v6546;

    // 0x141deea97: mov rdi, qword ptr [rbp - 0x128]
    rdi = v7397;

    // 0x141deea9e: or rdi, qword ptr [rbp - 0x138]
    rdi = v7290;

    // 0x141deeaa5: or rdi, qword ptr [rbp - 0x140]
    rdi = v7239;

    // 0x141deeaac: mov r12, qword ptr [rbp - 0x120]
    r12 = v5436;

    // 0x141deeab3: mov r15, qword ptr [rbp - 0x58]
    r15 = v10901;

    // 0x141deeabb: mov rax, qword ptr [rbp - 0x100]
    rax = v11132;

    // 0x141deeac7: mov rax, qword ptr [rbp - 0xc0]
    rax = v11754;

    // 0x141deeaff: mov rax, qword ptr [rbp - 0x30]
    rax = v6405;

    // 0x141deeb14: or rax, rcx
    rax = v12212;

    // 0x141deeb21: imul rcx, rax
    rcx = v12221;

    // 0x141deeb2f: mul rdx
    rax = v12227;

    // 0x141deeb32: or rdx, rcx
    rdx = v12223;

    // 0x141deeb4f: mov rdx, qword ptr [rbp - 0x178]
    rdx = v6585;

    // 0x141deeb5a: mov rsi, qword ptr [rbp - 0x180]
    rsi = v6572;

    // 0x141deeb68: add rdx, rsi
    rdx = v12269;

    // 0x141deeb6b: add rdx, rcx
    rdx = v12263;

    // 0x141deeb80: mov rdi, r8
    rdi = v11969;

    // 0x141deeb8a: mov rcx, rdi
    rcx = v12316;

    // 0x141deeb91: mov rsi, rdi
    rsi = v12316;

    // 0x141deebad: mov r9, r8
    r9 = v11969;

    // 0x141deebb7: mov rcx, r9
    rcx = v12367;

    // 0x141deebbe: mov r8, r9
    r8 = v12367;

    // 0x141deec0b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10376;

    // 0x141deec20: mov rsi, rdi
    rsi = v12452;

    // 0x141deec42: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7822;

    // 0x141deec51: mov r9, qword ptr [rbp - 0x98]
    r9 = v9610;

    // 0x141deec58: sub r9, rdi
    r9 = v12505;

    // 0x141deec68: add rax, rdx
    rax = v12454;

    // 0x141deec6b: sub rsi, rdx
    rsi = v12462;

    // 0x141deec6e: mov r11, qword ptr [rbp - 0x188]
    r11 = v6598;

    // 0x141deec75: add r11, rsi
    r11 = t125;

    // 0x141deec78: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7044;

    // 0x141deec7f: imul r8, r9
    r8 = v12517;

    // 0x141deec83: imul r9, r11
    r9 = v12543;

    // 0x141deec87: add rdx, r9
    rdx = v12557;

    // 0x141deec8a: sub rcx, rdx
    rcx = t126;

    // 0x141deeca5: mov r14, r10
    r14 = v11650;

    // 0x141deecac: sub rdx, r9
    rdx = t127;

    // 0x141deecaf: lea rsi, [r9 + rcx]
    rsi = v12557;

    // 0x141deecb3: sub rdx, rcx
    rdx = v12608;

    // 0x141deecc0: add rcx, rdx
    rcx = t128;

    // 0x141deecc3: add rax, rsi
    rax = t129;

    // 0x141deecc6: mov rdx, r11
    rdx = v12543;

    // 0x141deecc9: sub rdx, rsi
    rdx = t130;

    // 0x141deeccc: mov r10, qword ptr [rbp - 0x10]
    r10 = v11666;

    // 0x141deecd4: add rax, rcx
    rax = v12636;

    // 0x141deecd7: sub rdx, rcx
    rdx = v12646;

    // 0x141deecdf: add rdx, rax
    rdx = v12660;

    // 0x141deecea: mov rax, qword ptr [rbp - 0x88]
    rax = v10288;

    // 0x141deecf1: sub rax, rdi
    rax = v12699;

    // 0x141deecf7: mov rcx, rax
    rcx = v12709;

    // 0x141deed07: add rdi, qword ptr [rbp - 0xf0]
    rdi = v6324;

    // 0x141deed0e: mov r9, qword ptr [rbp - 0x18]
    r9 = v10482;

    // 0x141deed26: add rcx, rax
    rcx = v12753;

    // 0x141deed3b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7852;

    // 0x141deed42: imul rax, rdx
    rax = v12780;

    // 0x141deed50: imul rcx, rdx
    rcx = v12788;

    // 0x141deed65: sub rcx, rdx
    rcx = v12790;

    // 0x141deed7a: sub rcx, rdi
    rcx = v12808;

    // 0x141deed7d: mov r8, r9
    r8 = v12737;

    // 0x141deed84: sub rcx, r8
    rcx = v12824;

    // 0x141deed96: add rax, rdx
    rax = v12858;

    // 0x141deed99: add rax, rdi
    rax = v12866;

    // 0x141deed9c: add rax, r8
    rax = v12874;

    // 0x141deed9f: add rax, rcx
    rax = v12882;

    // 0x141deedb9: pop rbp
    rbp = v6297;

    // 0x142736ef9: mov rbp, rsp
    rbp = v12929;

    // 0x142736efc: sub rsp, 0x348
    rsp = 0x7fff001feae8;

    // 0x142736f03: mov r13, r12
    r13 = v12091;

    // 0x142736f06: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142736f15: mov r14, qword ptr [r12 + 0x198]
    r14 = v12761;

    // 0x142736f24: sub r15, rcx
    r15 = t131;

    // 0x142736f52: mov rbx, rcx
    rbx = v13025;

    // 0x142736f75: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v12047;

    // 0x142736f97: mov rdi, rsi
    rdi = v13070;

    // 0x142736f9a: xor rdi, rdx
    rdi = v13084;

    // 0x142736fa1: mov rcx, rdi
    rcx = v13095;

    // 0x142736fa8: mov r12, rdi
    r12 = v13095;

    // 0x142736fc3: mov rdi, rsi
    rdi = v13070;

    // 0x142736fc6: xor rdi, rdx
    rdi = v13135;

    // 0x142736fcd: mov rcx, rdi
    rcx = v13146;

    // 0x142736fd4: mov r8, rdi
    r8 = v13146;

    // 0x142736fdb: shr r8, cl
    r8 = v13161;

    // 0x142736fff: mov rdi, rsi
    rdi = v13070;

    // 0x142737002: xor rdi, rdx
    rdi = v13202;

    // 0x142737009: mov rcx, rdi
    rcx = v13213;

    // 0x142737010: mov r8, rdi
    r8 = v13213;

    // 0x142737041: imul r15, rax
    r15 = v12970;

    // 0x142737052: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x14273705d: sub rdx, rax
    rdx = t132;

    // 0x14273706f: or rcx, r9
    rcx = v13195;

    // 0x14273707f: mov r10, rsi
    r10 = v13070;

    // 0x142737082: xor r10, r9
    r10 = v13351;

    // 0x142737089: mov rcx, r10
    rcx = v13362;

    // 0x142737090: mov r11, r10
    r11 = v13362;

    // 0x1427370b1: mov rcx, qword ptr [r13]
    rcx = v12093;

    // 0x1427370bc: mov rcx, qword ptr [r13 + 8]
    rcx = v12106;

    // 0x1427370c7: mov rcx, qword ptr [r13 + 0x30]
    rcx = v12119;

    // 0x1427370d2: mov r10, qword ptr [r13 + 0xa8]
    r10 = v2315;

    // 0x1427370d9: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x1427370e7: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v11943;

    // 0x1427370f5: mov rcx, qword ptr [r13 + 0x100]
    rcx = v5625;

    // 0x142737103: mov rcx, qword ptr [r13 + 0x128]
    rcx = v5654;

    // 0x142737111: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x14273711f: mov rcx, qword ptr [r13 + 0x158]
    rcx = v5687;

    // 0x14273712d: mov rcx, qword ptr [r13 + 0x170]
    rcx = v12680;

    // 0x142737134: mov r12, r13
    r12 = v12951;

    // 0x14273713e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12953;

    // 0x142737149: mov r11, rsi
    r11 = v13070;

    // 0x142737156: lea rsi, [r8 + rdx]
    rsi = t133;

    // 0x14273715a: imul rsi, rcx
    rsi = v13579;

    // 0x14273715e: mov r9, rcx
    r9 = v13572;

    // 0x142737168: sub rcx, rax
    rcx = t134;

    // 0x14273716b: add r8, rcx
    r8 = t135;

    // 0x14273716e: sub r8, rsi
    r8 = t136;

    // 0x142737171: add rdi, rax
    rdi = t137;

    // 0x142737174: add rdi, rsi
    rdi = t138;

    // 0x142737177: mov rbx, qword ptr [rbp - 0x68]
    rbx = v13287;

    // 0x14273717b: imul r8, rbx
    r8 = v13605;

    // 0x14273717f: add rdi, r8
    rdi = t139;

    // 0x1427371ad: lea r8, [rdi + rdx]
    r8 = t140;

    // 0x1427371b1: imul r8, r9
    r8 = v13677;

    // 0x1427371b5: add rdi, rcx
    rdi = t141;

    // 0x1427371b8: sub rdi, r8
    rdi = t142;

    // 0x1427371bb: add rsi, rax
    rsi = t143;

    // 0x1427371be: add rsi, r8
    rsi = t144;

    // 0x1427371c1: imul rdi, rbx
    rdi = v13691;

    // 0x1427371c5: add rsi, rdi
    rsi = t145;

    // 0x1427371f6: lea r8, [rdi + rdx]
    r8 = t146;

    // 0x1427371fa: imul r8, r9
    r8 = v13761;

    // 0x1427371fe: add rdi, rcx
    rdi = t147;

    // 0x142737201: sub rdi, r8
    rdi = t148;

    // 0x142737204: add rsi, rax
    rsi = t149;

    // 0x142737207: add rsi, r8
    rsi = t150;

    // 0x14273720a: imul rdi, rbx
    rdi = v13775;

    // 0x14273720e: add rsi, rdi
    rsi = t151;

    // 0x14273723f: lea r8, [rdi + rdx]
    r8 = t152;

    // 0x142737243: imul r8, r9
    r8 = v13845;

    // 0x142737247: add rdi, rcx
    rdi = t153;

    // 0x14273724a: sub rdi, r8
    rdi = t154;

    // 0x14273724d: add rsi, rax
    rsi = t155;

    // 0x142737250: add rsi, r8
    rsi = t156;

    // 0x142737253: imul rdi, rbx
    rdi = v13859;

    // 0x142737257: add rsi, rdi
    rsi = t157;

    // 0x14273726e: mov rsi, r9
    rsi = v13585;

    // 0x142737271: imul rsi, rdx
    rsi = v13317;

    // 0x142737275: sub rcx, rsi
    rcx = t158;

    // 0x142737278: add rsi, rax
    rsi = t159;

    // 0x14273727b: imul rcx, rbx
    rcx = v13916;

    // 0x142737296: sub rdx, rcx
    rdx = t160;

    // 0x1427372a3: add rsi, rdx
    rsi = t161;

    // 0x1427372a6: sub rax, r10
    rax = t162;

    // 0x1427372a9: add rax, rcx
    rax = t163;

    // 0x1427372b9: sub rax, rcx
    rax = t164;

    // 0x1427372c6: add rdx, rax
    rdx = t165;

    // 0x1427372c9: imul rsi, r9
    rsi = v13968;

    // 0x1427372cd: add rdx, rsi
    rdx = t166;

    // 0x1427372d0: mov r13, qword ptr [rbp - 0x128]
    r13 = v13057;

    // 0x1427372d7: imul rdx, r13
    rdx = v14023;

    // 0x1427372e2: mov rax, rdi
    rax = v14037;

    // 0x1427372f2: sub rax, rdx
    rax = t167;

    // 0x1427372ff: add rsi, rax
    rsi = t168;

    // 0x14273730c: add rcx, rdx
    rcx = t169;

    // 0x14273730f: mov r15, qword ptr [rbp - 0x130]
    r15 = v13025;

    // 0x142737316: imul rsi, r15
    rsi = v14078;

    // 0x14273731a: add rcx, rsi
    rcx = t170;

    // 0x14273731d: mov r8, r11
    r8 = v13566;

    // 0x142737320: mov rax, r11
    rax = v13566;

    // 0x14273732d: mov rdx, r11
    rdx = v14139;

    // 0x142737330: sub rdx, r8
    rdx = v14141;

    // 0x142737333: imul rdx, r9
    rdx = v14143;

    // 0x14273734d: imul rdx, r13
    rdx = v14155;

    // 0x142737361: imul rax, r15
    rax = v14202;

    // 0x14273737b: mov rdi, rsi
    rdi = v14239;

    // 0x1427373b3: mov r10, r14
    r10 = v12966;

    // 0x1427373da: imul rsi, r15
    rsi = v14310;

    // 0x142737401: mov rax, r8
    rax = v14127;

    // 0x142737407: mov r15, rax
    r15 = v14377;

    // 0x14273740e: mov rdx, r8
    rdx = v14127;

    // 0x142737429: mov r13, rdx
    r13 = v14399;

    // 0x142737437: or rcx, rax
    rcx = v14419;

    // 0x14273743a: mov rdx, r11
    rdx = v14139;

    // 0x14273743d: mov rax, r11
    rax = v14139;

    // 0x14273744a: imul rax, r9
    rax = v14475;

    // 0x142737455: mov r11, rdi
    r11 = v14498;

    // 0x142737468: imul r11, rbx
    r11 = v14529;

    // 0x142737495: or r13, rax
    r13 = v14578;

    // 0x142737498: mov r11, qword ptr [rbp - 0x148]
    r11 = v13813;

    // 0x1427374a2: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v13729;

    // 0x1427374c7: imul rdx, r9
    rdx = v14677;

    // 0x1427374d5: imul rdi, rbx
    rdi = v14708;

    // 0x142737515: mov r13, r8
    r13 = v14815;

    // 0x14273752c: mov rbx, r8
    rbx = v14853;

    // 0x1427375c7: mov rax, qword ptr [rbp - 0x1a0]
    rax = v13729;

    // 0x1427375da: mov rcx, qword ptr [rbp - 0x148]
    rcx = v13813;

    // 0x14273761a: mov rax, qword ptr [rbp - 0xd0]
    rax = v14510;

    // 0x142737621: mov rsi, qword ptr [rbp - 0x138]
    rsi = v14537;

    // 0x14273762e: mov rax, qword ptr [rbp - 0x80]
    rax = v14853;

    // 0x142737699: mov rdx, qword ptr [rbp - 0x58]
    rdx = v14608;

    // 0x14273769d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14685;

    // 0x1427376bd: mov rdx, qword ptr [rbp - 0x118]
    rdx = v14127;

    // 0x1427376d9: mov rsi, qword ptr [rbp - 8]
    rsi = v14399;

    // 0x1427376ef: or rsi, rcx
    rsi = v15499;

    // 0x142737723: add rcx, rdx
    rcx = v15588;

    // 0x142737726: mov rax, qword ptr [rbp - 0x198]
    rax = v13897;

    // 0x14273773c: mov r11, rcx
    r11 = v15603;

    // 0x14273773f: mov rdi, rax
    rdi = v15611;

    // 0x142737759: imul rdx, qword ptr [rbp - 0x88]
    rdx = v15670;

    // 0x142737772: imul rax, qword ptr [rbp - 0x68]
    rax = v15703;

    // 0x14273777d: mov r9, rdi
    r9 = v15637;

    // 0x1427377c1: mov r15, r9
    r15 = v15728;

    // 0x1427377cb: mov r14, r9
    r14 = v15826;

    // 0x1427377db: mov r9, r11
    r9 = v15635;

    // 0x1427377ed: mov r11, rdx
    r11 = v15877;

    // 0x1427378a7: mov rax, qword ptr [rbp - 0x198]
    rax = v13897;

    // 0x1427378ba: mov rcx, qword ptr [rbp - 0x138]
    rcx = v15635;

    // 0x1427378c1: mov rsi, rcx
    rsi = v16191;

    // 0x1427378d7: mov rax, rcx
    rax = v16191;

    // 0x1427378f4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14716;

    // 0x1427378f8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v15446;

    // 0x142737902: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15826;

    // 0x14273793a: mov rax, qword ptr [rbp - 0xd0]
    rax = v16195;

    // 0x142737941: mov rdx, qword ptr [rbp - 0x230]
    rdx = v16173;

    // 0x14273798b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v15554;

    // 0x14273798f: mov r8, qword ptr [rbp - 0x38]
    r8 = v15678;

    // 0x1427379cb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v15711;

    // 0x1427379d2: mov rax, qword ptr [rbp - 0x118]
    rax = v14127;

    // 0x1427379ee: mov rcx, qword ptr [rbp - 8]
    rcx = v14399;

    // 0x1427379f9: or rcx, rax
    rcx = v16638;

    // 0x142737a0d: imul rdx, qword ptr [rbp - 0x88]
    rdx = v16690;

    // 0x142737a29: imul rax, qword ptr [rbp - 0x68]
    rax = v16723;

    // 0x142737a35: mov r12, qword ptr [rbp - 0xa8]
    r12 = v13936;

    // 0x142737a47: mov r11, qword ptr [rbp - 0x30]
    r11 = v13645;

    // 0x142737aae: mov r13, rax
    r13 = v16916;

    // 0x142737adc: mov rdx, r13
    rdx = v16924;

    // 0x142737b5c: mov rax, qword ptr [rbp - 0x50]
    rax = v16774;

    // 0x142737c1f: mov rax, qword ptr [rbp - 0x20]
    rax = v17135;

    // 0x142737c2e: mov rax, qword ptr [rbp - 0x118]
    rax = v14127;

    // 0x142737c4a: mov rcx, qword ptr [rbp - 8]
    rcx = v14399;

    // 0x142737c55: or rcx, rax
    rcx = v17596;

    // 0x142737c58: mov rdi, rcx
    rdi = v17628;

    // 0x142737c79: mov rax, qword ptr [rbp - 0xa0]
    rax = v12953;

    // 0x142737c80: shr rax, 2
    rax = t171;

    // 0x142737c84: mov edx, eax
    rdx = t172;

    // 0x142737c86: imul rdx, rcx
    rdx = t173;

    // 0x142737c8a: mov rax, qword ptr [rbp - 0x190]
    rax = v14256;

    // 0x142737c93: mov rcx, rdx
    rcx = v17668;

    // 0x142737c9f: add edx, eax
    rdx = t174;

    // 0x142737ca1: mov r10, rcx
    r10 = v17676;

    // 0x142737ca4: mov r8, rax
    r8 = v17672;

    // 0x142737ca7: mov eax, edx
    rax = t174;

    // 0x142737ca9: sub edx, esi
    rdx = t174;

    // 0x142737cab: sub edx, esi
    rdx = t174;

    // 0x142737cbe: imul rsi, qword ptr [rbp - 0x88]
    rsi = v17740;

    // 0x142737cda: imul rcx, qword ptr [rbp - 0x68]
    rcx = v17773;

    // 0x142737ce9: mov r11, r8
    r11 = v17707;

    // 0x142737cf9: mov esi, r10d
    rsi = t175;

    // 0x142737cfc: and esi, ecx
    rsi = t176;

    // 0x142737cfe: and eax, ecx
    rax = t177;

    // 0x142737d00: mov ecx, edx
    rcx = t174;

    // 0x142737d02: and ecx, 0x339
    rcx = t178;

    // 0x142737d08: add ecx, ecx
    rcx = t179;

    // 0x142737d0a: neg ecx
    rcx = t180;

    // 0x142737d0c: lea r8d, [rdx + rcx]
    r8 = t181;

    // 0x142737d10: add r8d, 0x739
    r8 = t182;

    // 0x142737d1c: lea r15d, [rdx + rcx]
    r15 = t183;

    // 0x142737d25: and edx, ecx
    rdx = t184;

    // 0x142737d27: and r15d, ecx
    r15 = t185;

    // 0x142737d2a: and r8d, ecx
    r8 = t186;

    // 0x142737d45: mov rcx, r10
    rcx = v17705;

    // 0x142737d48: mov edi, ecx
    rdi = t187;

    // 0x142737d4a: shr edi, 0xb
    rdi = t188;

    // 0x142737d4d: mov ebx, edi
    rbx = t188;

    // 0x142737d4f: mov r10, rdi
    r10 = v17939;

    // 0x142737d59: and ebx, r13d
    rbx = t189;

    // 0x142737d6e: mov edi, ecx
    rdi = t190;

    // 0x142737d70: shr edi, 0xa
    rdi = t191;

    // 0x142737d81: seta r11b
    r11 = t192;

    // 0x142737d94: lea r12d, [r9 + r10]
    r12 = t188;

    // 0x142737d98: mov rdi, r9
    rdi = v17908;

    // 0x142737da2: add r12d, r11d
    r12 = t193;

    // 0x142737da5: mov eax, r12d
    rax = t193;

    // 0x142737da8: and eax, r13d
    rax = t194;

    // 0x142737db1: sub r12d, ebx
    r12 = t193;

    // 0x142737db4: sub r12d, esi
    r12 = t193;

    // 0x142737db7: mov eax, r12d
    rax = t193;

    // 0x142737dba: and eax, r13d
    rax = t195;

    // 0x142737dce: setb r9b
    r9 = t196;

    // 0x142737dd2: shr edx, 0xa
    rdx = t197;

    // 0x142737dd5: lea eax, [rdx + r12*2]
    rax = t198;

    // 0x142737dd9: mov r13d, r12d
    r13 = t193;

    // 0x142737ddc: add r13d, r9d
    r13 = t199;

    // 0x142737ddf: and eax, 0x4f
    rax = t200;

    // 0x142737de2: mov edx, eax
    rdx = t200;

    // 0x142737dee: lea eax, [r12 + r9 + 0x27]
    rax = t201;

    // 0x142737df3: seta r10b
    r10 = t202;

    // 0x142737df7: mov r12d, eax
    r12 = t201;

    // 0x142737dfa: sub eax, r10d
    rax = t203;

    // 0x142737dfd: sub eax, edx
    rax = t204;

    // 0x142737dff: mov r15d, eax
    r15 = t204;

    // 0x142737e02: shl eax, 0xb
    rax = t205;

    // 0x142737e05: or eax, r8d
    rax = t206;

    // 0x142737e0c: mov r8, qword ptr [rbp - 0x190]
    r8 = v14256;

    // 0x142737e27: mov esi, ecx
    rsi = t207;

    // 0x142737e29: shr esi, 0x16
    rsi = t208;

    // 0x142737e3e: shr ecx, 0x15
    rcx = t209;

    // 0x142737e4a: lea eax, [rdx + rsi]
    rax = t208;

    // 0x142737e4d: sub eax, r8d
    rax = t208;

    // 0x142737e55: and r12d, ecx
    r12 = t210;

    // 0x142737e58: and r15d, ecx
    r15 = t211;

    // 0x142737e5e: mov esi, dword ptr [rbp - 0x1b8]
    rsi = t194;

    // 0x142737e6b: seta r8b
    r8 = t212;

    // 0x142737e6f: lea ecx, [r11 + rdi]
    rcx = t213;

    // 0x142737e7b: sete dl
    rdx = t214;

    // 0x142737e7e: and edx, r11d
    rdx = t215;

    // 0x142737e81: or edx, r8d
    rdx = t216;

    // 0x142737e84: add edx, eax
    rdx = t217;

    // 0x142737e86: mov r8, rdx
    r8 = v18433;

    // 0x142737e90: setb al
    rax = t218;

    // 0x142737e9c: sete cl
    rcx = t219;

    // 0x142737e9f: and ecx, r9d
    rcx = t220;

    // 0x142737ea2: or ecx, eax
    rcx = t221;

    // 0x142737eca: sub r8d, esi
    r8 = t217;

    // 0x142737ecd: mov eax, r8d
    rax = t217;

    // 0x142737ed0: and eax, 0xa
    rax = t222;

    // 0x142737ed5: mov edi, r10d
    rdi = t223;

    // 0x142737ed8: add di, word ptr [rbp - 0xc]
    rdi = t224;

    // 0x142737edc: sete sil
    rsi = t225;

    // 0x142737ee0: and esi, r10d
    rsi = t226;

    // 0x142737ee9: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v16670;

    // 0x142737ef0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v16698;

    // 0x142737f02: seta dl
    rdx = t227;

    // 0x142737f05: or edx, esi
    rdx = t228;

    // 0x142737f07: lea eax, [rdx + rax*2]
    rax = t229;

    // 0x142737f0a: add r8d, ecx
    r8 = t230;

    // 0x142737f0d: sub r8d, eax
    r8 = t231;

    // 0x142737f10: shl r8d, 0x16
    r8 = t232;

    // 0x142737f20: mov rcx, qword ptr [rbp - 0x78]
    rcx = v18241;

    // 0x142737f24: and ecx, eax
    rcx = t233;

    // 0x142737f34: mov rdi, qword ptr [rbp - 0x110]
    rdi = v12966;

    // 0x142737f3e: mov rax, qword ptr [rbp - 0x118]
    rax = v14127;

    // 0x142737f5a: mov rcx, qword ptr [rbp - 8]
    rcx = v14399;

    // 0x142737f65: or rcx, rax
    rcx = v18731;

    // 0x142737f6f: mov rdx, r15
    rdx = v18770;

    // 0x142737f75: mov rsi, rcx
    rsi = v18763;

    // 0x142737f85: mov rcx, rax
    rcx = v18786;

    // 0x142737f88: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v13458;

    // 0x142737f95: mov r8, qword ptr [rbp - 0x88]
    r8 = v13585;

    // 0x142737f9c: imul rdx, r8
    rdx = v18774;

    // 0x142737fa3: mov r10, qword ptr [rbp - 0x128]
    r10 = v13057;

    // 0x142737faa: imul rcx, r10
    rcx = v18820;

    // 0x142737fce: mov r9, qword ptr [rbp - 0x130]
    r9 = v13025;

    // 0x142737fd5: imul rsi, r9
    rsi = v18861;

    // 0x142737fd9: mov r11, qword ptr [rbp - 0x228]
    r11 = v14041;

    // 0x142737ffa: add r12, rax
    r12 = v18917;

    // 0x14273801e: mov rsi, rdi
    rsi = v18710;

    // 0x142738021: mov rdi, qword ptr [rbp - 0x238]
    rdi = v13460;

    // 0x14273803b: imul rdx, r10
    rdx = v18988;

    // 0x14273804c: mov r10, rsi
    r10 = v18966;

    // 0x142738075: imul rsi, r9
    rsi = v19029;

    // 0x142738090: mov rcx, r15
    rcx = v18770;

    // 0x1427380ad: imul rcx, r8
    rcx = v19126;

    // 0x1427380bd: imul rax, qword ptr [rbp - 0x68]
    rax = v19146;

    // 0x1427380cc: mov rax, qword ptr [rbp - 0x198]
    rax = v13897;

    // 0x1427380dd: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v16803;

    // 0x1427380f8: mov rdx, qword ptr [rbp - 0x190]
    rdx = v14256;

    // 0x142738118: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v13729;

    // 0x142738131: mov r15, qword ptr [rbp - 0x138]
    r15 = v15635;

    // 0x14273813d: mov r12, qword ptr [rbp - 0x188]
    r12 = v17933;

    // 0x142738144: add r10d, r12d
    r10 = t234;

    // 0x142738147: add r10d, edx
    r10 = t234;

    // 0x142738152: sub r10d, r9d
    r10 = t234;

    // 0x14273816a: sub r10d, eax
    r10 = t234;

    // 0x142738186: mov eax, r10d
    rax = t234;

    // 0x142738189: sub eax, r14d
    rax = t234;

    // 0x142738198: sub eax, r11d
    rax = t234;

    // 0x14273819b: mov r14d, eax
    r14 = t234;

    // 0x1427381ac: mov r9d, eax
    r9 = t234;

    // 0x1427381af: sub r14d, edx
    r14 = t234;

    // 0x1427381b2: mov eax, r14d
    rax = t234;

    // 0x1427381b5: and eax, 1
    rax = t235;

    // 0x1427381b8: add eax, eax
    rax = t236;

    // 0x1427381ba: mov edx, r14d
    rdx = t234;

    // 0x1427381c2: add r14d, ebx
    r14 = t237;

    // 0x1427381c5: mov ebx, r14d
    rbx = t237;

    // 0x1427381c8: sub r14d, eax
    r14 = t238;

    // 0x1427381cb: mov r11, qword ptr [rbp - 0xc0]
    r11 = v16924;

    // 0x1427381df: mov rsi, qword ptr [rbp - 8]
    rsi = v19264;

    // 0x1427381ec: mov r8, qword ptr [rbp - 0x18]
    r8 = v19404;

    // 0x142738217: and r9d, eax
    r9 = t239;

    // 0x142738232: and edx, eax
    rdx = t240;

    // 0x14273823b: and ebx, eax
    rbx = t241;

    // 0x142738243: and r14d, eax
    r14 = t242;

    // 0x14273824a: mov rax, qword ptr [rbp - 0x180]
    rax = v14815;

    // 0x14273825a: mov r15, qword ptr [rbp - 0x108]
    r15 = v16954;

    // 0x142738270: mov rdi, rdx
    rdi = v19883;

    // 0x142738292: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15917;

    // 0x14273829e: mov r13, qword ptr [rbp - 0x18]
    r13 = v19669;

    // 0x1427382ce: mov r8, rdx
    r8 = v19941;

    // 0x142738313: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v19696;

    // 0x14273834f: mov r9, rbx
    r9 = v19937;

    // 0x142738355: mov r15, r8
    r15 = v20028;

    // 0x142738393: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v19726;

    // 0x1427383b7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v19696;

    // 0x1427383c1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14853;

    // 0x1427383cb: mov r11, qword ptr [rbp - 0x158]
    r11 = v19883;

    // 0x1427383dd: mov r8, r9
    r8 = v20211;

    // 0x1427383eb: mov r15, r14
    r15 = v19991;

    // 0x1427383f5: mov r10, qword ptr [rbp - 0x98]
    r10 = v20053;

    // 0x142738401: mov rcx, qword ptr [rbp - 0x60]
    rcx = v20165;

    // 0x142738405: mov r14, r13
    r14 = v20248;

    // 0x142738447: mov rsi, qword ptr [rbp - 0x100]
    rsi = v19773;

    // 0x142738455: seta al
    rax = t243;

    // 0x14273846d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v19726;

    // 0x142738477: mov rax, qword ptr [rbp - 0x18]
    rax = v20369;

    // 0x142738481: mov rbx, r11
    rbx = v20388;

    // 0x14273849b: mov r12, qword ptr [rbp - 0x28]
    r12 = v20028;

    // 0x1427384bd: mov r15, qword ptr [rbp - 0x168]
    r15 = v20345;

    // 0x1427384d6: mov r10, qword ptr [rbp - 0x220]
    r10 = v15877;

    // 0x1427384dd: mov rax, qword ptr [rbp - 0x178]
    rax = v17939;

    // 0x1427384e4: add eax, r10d
    rax = t188;

    // 0x1427384e7: add eax, ebx
    rax = t188;

    // 0x1427384e9: add eax, dword ptr [rbp - 0x18]
    rax = t188;

    // 0x14273850f: sub eax, r11d
    rax = t188;

    // 0x142738512: add eax, r9d
    rax = t188;

    // 0x142738515: sub eax, r8d
    rax = t188;

    // 0x142738518: sub eax, r12d
    rax = t188;

    // 0x14273851e: add eax, ebx
    rax = t188;

    // 0x142738520: mov rdx, qword ptr [rbp - 0x160]
    rdx = v19991;

    // 0x142738527: sub eax, edx
    rax = t188;

    // 0x142738529: sub eax, dword ptr [rbp - 0x98]
    rax = t188;

    // 0x14273852f: add eax, edi
    rax = t188;

    // 0x142738534: mov rcx, qword ptr [rbp - 0x60]
    rcx = v20165;

    // 0x142738538: sub eax, ecx
    rax = t188;

    // 0x14273853a: sub eax, dword ptr [rbp - 0xf0]
    rax = t188;

    // 0x142738547: add eax, r13d
    rax = t188;

    // 0x14273854a: sub eax, r15d
    rax = t188;

    // 0x14273854d: sub eax, dword ptr [rbp - 0xe8]
    rax = t188;

    // 0x142738553: add eax, dword ptr [rbp - 0x120]
    rax = t244;

    // 0x142738560: sub eax, r8d
    rax = t244;

    // 0x142738563: sub eax, r14d
    rax = t244;

    // 0x142738566: mov edi, eax
    rdi = t244;

    // 0x142738568: and edi, esi
    rdi = t245;

    // 0x142738570: mov esi, dword ptr [rbp - 0xb0]
    rsi = t239;

    // 0x142738588: sub eax, r9d
    rax = t244;

    // 0x14273858e: mov esi, dword ptr [rbp - 0x1d8]
    rsi = t241;

    // 0x14273859b: setb r9b
    r9 = t246;

    // 0x14273859f: mov rdi, r9
    rdi = v21059;

    // 0x1427385b7: mov r11, qword ptr [rbp - 0x258]
    r11 = v20422;

    // 0x1427385ec: mov rcx, qword ptr [rbp - 0x100]
    rcx = v19773;

    // 0x142738632: sub eax, edx
    rax = t244;

    // 0x142738634: mov edx, eax
    rdx = t244;

    // 0x142738636: and edx, ecx
    rdx = t247;

    // 0x142738641: mov ebx, dword ptr [rbp - 0x40]
    rbx = t242;

    // 0x142738647: seta dl
    rdx = t248;

    // 0x14273864d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v19792;

    // 0x142738654: shr esi, 0xa
    rsi = t249;

    // 0x142738657: lea esi, [rsi + rax*2]
    rsi = t250;

    // 0x14273865a: add eax, edi
    rax = t251;

    // 0x142738663: and esi, 0x107
    rsi = t252;

    // 0x142738669: mov edi, esi
    rdi = t252;

    // 0x142738676: add eax, esi
    rax = t253;

    // 0x142738678: mov esi, eax
    rsi = t253;

    // 0x14273867a: and esi, ecx
    rsi = t254;

    // 0x142738682: sub eax, edx
    rax = t255;

    // 0x142738684: sub eax, edi
    rax = t256;

    // 0x142738686: and ecx, eax
    rcx = t257;

    // 0x14273868e: shl eax, 0xb
    rax = t258;

    // 0x142738691: or eax, ebx
    rax = t259;

    // 0x142738697: mov rax, qword ptr [rbp - 0xd8]
    rax = v15134;

    // 0x14273869e: mov rdi, qword ptr [rbp - 0x230]
    rdi = v16173;

    // 0x1427386ad: mov rcx, qword ptr [rbp - 0x140]
    rcx = v15112;

    // 0x1427386e1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17566;

    // 0x1427386e5: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v17544;

    // 0x1427386f4: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v17012;

    // 0x1427386fb: mov rsi, qword ptr [rbp - 0x158]
    rsi = v19883;

    // 0x142738735: mov r8, qword ptr [rbp - 0x270]
    r8 = v20104;

    // 0x142738743: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v16731;

    // 0x14273874a: mov r9, qword ptr [rbp - 0x288]
    r9 = v18622;

    // 0x142738772: mov rsi, qword ptr [rbp - 0x278]
    rsi = v20032;

    // 0x142738793: mov r9, qword ptr [rbp - 0x260]
    r9 = v20286;

    // 0x1427387a8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v14815;

    // 0x1427387ec: mov rcx, r8
    rcx = v21658;

    // 0x1427387f2: mov rax, qword ptr [rbp - 0x2c8]
    rax = v17325;

    // 0x142738821: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14853;

    // 0x14273883d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v20551;

    // 0x142738853: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v17635;

    // 0x14273885a: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v17748;

    // 0x142738895: mov rcx, qword ptr [rbp - 0x30]
    rcx = v17169;

    // 0x1427388a9: mov rax, qword ptr [rbp - 0x170]
    rax = v18263;

    // 0x1427388b2: mov r8, qword ptr [rbp - 0x50]
    r8 = v17207;

    // 0x1427388b9: mov r12, qword ptr [rbp - 0x48]
    r12 = v17307;

    // 0x1427388f6: mov rdx, qword ptr [rbp - 0x220]
    rdx = v15877;

    // 0x142738914: mov r13, qword ptr [rbp - 0x268]
    r13 = v20828;

    // 0x142738937: mov rdx, qword ptr [rbp - 0x78]
    rdx = v18690;

    // 0x14273893b: mov rdi, qword ptr [rbp - 0x290]
    rdi = v18667;

    // 0x142738942: add edi, edx
    rdi = t260;

    // 0x142738944: add edi, 0x2800000
    rdi = t261;

    // 0x142738964: mov rax, qword ptr [rbp - 0x30]
    rax = v22109;

    // 0x142738971: mov r8, qword ptr [rbp - 0xc0]
    r8 = v20551;

    // 0x14273897f: mov r14, r12
    r14 = v22155;

    // 0x1427389bc: mov r15, qword ptr [rbp - 0xb0]
    r15 = v21264;

    // 0x1427389c8: seta r8b
    r8 = t262;

    // 0x1427389cc: mov rcx, qword ptr [rbp - 0x178]
    rcx = v17939;

    // 0x1427389d3: mov ebx, dword ptr [rbp - 0x120]
    rbx = t263;

    // 0x1427389d9: add ecx, ebx
    rcx = t264;

    // 0x1427389e3: sete al
    rax = t265;

    // 0x1427389e6: and eax, ebx
    rax = t266;

    // 0x1427389e8: or eax, r8d
    rax = t267;

    // 0x1427389f6: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v17781;

    // 0x1427389fd: mov r9, qword ptr [rbp - 0x108]
    r9 = v22012;

    // 0x142738a23: mov r8, r13
    r8 = v22299;

    // 0x142738a2a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v21524;

    // 0x142738a85: mov r8, qword ptr [rbp - 0xa0]
    r8 = v18296;

    // 0x142738a8c: mov r12, qword ptr [rbp - 0xd0]
    r12 = v16195;

    // 0x142738a93: add r8d, r12d
    r8 = t208;

    // 0x142738a96: add r8d, r9d
    r8 = t208;

    // 0x142738a99: add r8d, dword ptr [rbp - 0x48]
    r8 = t208;

    // 0x142738a9d: add r8d, dword ptr [rbp - 0x20]
    r8 = t208;

    // 0x142738aa1: sub r8d, r13d
    r8 = t208;

    // 0x142738aa4: add r8d, r15d
    r8 = t208;

    // 0x142738aa7: sub r8d, edx
    r8 = t208;

    // 0x142738aaa: sub r8d, r11d
    r8 = t208;

    // 0x142738aad: add r8d, dword ptr [rbp - 0x40]
    r8 = t208;

    // 0x142738ab1: sub r8d, dword ptr [rbp - 8]
    r8 = t208;

    // 0x142738ab5: sub r8d, ecx
    r8 = t208;

    // 0x142738ab8: add r8d, esi
    r8 = t208;

    // 0x142738abd: sub r8d, ebx
    r8 = t208;

    // 0x142738ac6: sub r8d, edx
    r8 = t208;

    // 0x142738acc: add r8d, esi
    r8 = t208;

    // 0x142738acf: sub r8d, r14d
    r8 = t208;

    // 0x142738ad5: sub r8d, r10d
    r8 = t208;

    // 0x142738ad8: add r8d, eax
    r8 = t268;

    // 0x142738adf: sub r8d, r10d
    r8 = t268;

    // 0x142738ae2: sub r8d, edi
    r8 = t268;

    // 0x142738ae8: mov rdi, r8
    rdi = v22985;

    // 0x142738af9: setb r8b
    r8 = t269;

    // 0x142738b09: sete al
    rax = t270;

    // 0x142738b0c: and eax, dword ptr [rbp - 0x280]
    rax = t271;

    // 0x142738b12: or eax, r8d
    rax = t272;

    // 0x142738b18: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v21293;

    // 0x142738b32: mov r13, qword ptr [rbp - 0x2a8]
    r13 = v18929;

    // 0x142738b39: mov r12, qword ptr [rbp - 0x298]
    r12 = v19067;

    // 0x142738b6c: sub edi, r11d
    rdi = t268;

    // 0x142738b6f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v21524;

    // 0x142738bc1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v21264;

    // 0x142738bd5: sub edi, ecx
    rdi = t268;

    // 0x142738bd7: shr r15d, 0xa
    r15 = t273;

    // 0x142738bdb: lea ecx, [r15 + rdi*2]
    rcx = t274;

    // 0x142738bdf: and ecx, 0x16d
    rcx = t275;

    // 0x142738be7: mov esi, dword ptr [rbp - 0xc]
    rsi = t276;

    // 0x142738bea: mov ebx, dword ptr [rbp - 0xf0]
    rbx = t252;

    // 0x142738bf0: add bx, si
    rbx = t277;

    // 0x142738bf3: sete dl
    rdx = t278;

    // 0x142738bf6: and edx, esi
    rdx = t279;

    // 0x142738bfa: mov ebx, dword ptr [rbp - 0x100]
    rbx = t257;

    // 0x142738c07: seta sil
    rsi = t280;

    // 0x142738c0b: or esi, edx
    rsi = t281;

    // 0x142738c0d: add esi, ecx
    rsi = t282;

    // 0x142738c0f: add edi, eax
    rdi = t283;

    // 0x142738c11: sub edi, esi
    rdi = t284;

    // 0x142738c13: mov r14, rdi
    r14 = v23409;

    // 0x142738c1b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v21457;

    // 0x142738c1f: and ecx, eax
    rcx = t285;

    // 0x142738c2f: mov r9, qword ptr [rbp - 0x110]
    r9 = v12966;

    // 0x142738c46: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v19097;

    // 0x142738c57: mov r10, qword ptr [rbp - 0x88]
    r10 = v13585;

    // 0x142738c5e: imul rcx, r10
    rcx = v23465;

    // 0x142738c65: imul rax, qword ptr [rbp - 0x68]
    rax = v23487;

    // 0x142738c88: mov r8, qword ptr [rbp - 0x118]
    r8 = v14127;

    // 0x142738c8f: mov rsi, r8
    rsi = v23536;

    // 0x142738c92: xor rsi, rdx
    rsi = v23534;

    // 0x142738c99: mov rcx, rsi
    rcx = v23547;

    // 0x142738ca0: mov rax, rsi
    rax = v23547;

    // 0x142738cb7: mov rdi, r8
    rdi = v23536;

    // 0x142738cba: mov rbx, r8
    rbx = v23536;

    // 0x142738cbd: xor rdi, rsi
    rdi = v23583;

    // 0x142738cc4: mov rcx, rdi
    rcx = v23596;

    // 0x142738ccb: mov r8, rdi
    r8 = v23596;

    // 0x142738cd2: shr r8, cl
    r8 = v23611;

    // 0x142738ce0: mov r11, r8
    r11 = v23636;

    // 0x142738ced: mov rsi, rbx
    rsi = v23587;

    // 0x142738cf0: xor rsi, rdx
    rsi = v23642;

    // 0x142738cf7: mov rcx, rsi
    rcx = v23653;

    // 0x142738cfe: mov rdi, rsi
    rdi = v23653;

    // 0x142738d29: mov rdi, rbx
    rdi = v23587;

    // 0x142738d2c: xor rdi, rsi
    rdi = v23709;

    // 0x142738d33: mov rcx, rdi
    rcx = v23720;

    // 0x142738d3a: mov r8, rdi
    r8 = v23720;

    // 0x142738d5b: shl r14d, 0x16
    r14 = t286;

    // 0x142738d69: mov r12, r9
    r12 = v23444;

    // 0x142738da5: mov rdi, rbx
    rdi = v23587;

    // 0x142738da8: xor rdi, rdx
    rdi = v23865;

    // 0x142738daf: mov rcx, rdi
    rcx = v23876;

    // 0x142738db6: mov r8, rdi
    r8 = v23876;

    // 0x142738de1: mov r11, rax
    r11 = v23937;

    // 0x142738df2: mov r9, qword ptr [rbp - 0x148]
    r9 = v13813;

    // 0x142738df9: mov rax, r9
    rax = v23959;

    // 0x142738dfc: xor rax, rsi
    rax = v23957;

    // 0x142738e03: mov rcx, rax
    rcx = v23970;

    // 0x142738e0a: mov rdx, rax
    rdx = v23970;

    // 0x142738e21: mov r8, r9
    r8 = v23959;

    // 0x142738e24: xor r8, rdi
    r8 = v24006;

    // 0x142738e2b: mov rcx, r8
    rcx = v24017;

    // 0x142738e32: mov rax, r8
    rax = v24017;

    // 0x142738e54: mov rdi, r9
    rdi = v23959;

    // 0x142738e57: xor rdi, rsi
    rdi = v24068;

    // 0x142738e5e: mov rcx, rdi
    rcx = v24079;

    // 0x142738e65: mov r8, rdi
    r8 = v24079;

    // 0x142738ea0: mov rdi, r9
    rdi = v23959;

    // 0x142738ea3: xor rdi, rsi
    rdi = v24151;

    // 0x142738eaa: mov rcx, rdi
    rcx = v24162;

    // 0x142738eb1: mov r8, rdi
    r8 = v24162;

    // 0x142738ec2: xor r8, rax
    r8 = 0xdf27eeab2fabf0ab;

    // 0x142738ed2: imul r13, r11
    r13 = 0x0;

    // 0x142738ee1: mov rax, qword ptr [rbp - 0x128]
    rax = v13057;

    // 0x142738eea: mov rsi, rcx
    rsi = v24235;

    // 0x142738ef1: mov r9, r10
    r9 = v23481;

    // 0x142738ef4: and r9d, eax
    r9 = 0x1;

    // 0x142738efe: movabs rax, 0x69999c6a28d9a44d
    rax = 0x69999c6a28d9a44d;

    // 0x142738f08: mov rdx, rbx
    rdx = v23587;

    // 0x142738f0b: xor rdx, rax
    rdx = v24275;

    // 0x142738f0e: imul rdx, rax
    rdx = 0xa908a42403fcbf29;

    // 0x142738f12: mov rcx, rdx
    rcx = v24286;

    // 0x142738f15: shr rcx, 0x3c
    rcx = 0xa;

    // 0x142738f19: mov rdi, rdx
    rdi = v24286;

    // 0x142738f20: shr rdi, cl
    rdi = 0x2a4229;

    // 0x140424d12: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x140424d17;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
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
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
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
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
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
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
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
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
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

    // 0x140424d21: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014a948: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014a959: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14104ab70: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14104ab8f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfd1443e954306acb;

    // 0x14104ab95: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v2811;

    // 0x14104aba9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x305b2e72a5e34cd8;

    // 0x14104abb8: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v2843;

    // 0x14104abcc: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfd1443e954306acc;

    // 0x14104abdf: cmp r8, rax
    *(bytes<0>*)<sym> = 0xce634ca917ee794a;

    // 0x14104ac30: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v2950;

    // 0x14104ac3b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2969;

    // 0x14104ac48: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v2984;

    // 0x14104ac62: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t371;
    *(uint8_t*)0x7fff001fed56 = t372;
    *(uint8_t*)0x7fff001fed55 = t373;
    *(uint8_t*)0x7fff001fed54 = t374;
    *(uint8_t*)0x7fff001fed53 = t375;
    *(uint8_t*)0x7fff001fed52 = t376;
    *(uint8_t*)0x7fff001fed51 = t377;
    *(uint64_t*)0x7fff001fed50 = v3009;

    // 0x14104ac6e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t378;
    *(uint8_t*)0x7fff001fed4e = t379;
    *(uint8_t*)0x7fff001fed4d = t380;
    *(uint8_t*)0x7fff001fed4c = t381;
    *(uint8_t*)0x7fff001fed4b = t382;
    *(uint8_t*)0x7fff001fed4a = t383;
    *(uint8_t*)0x7fff001fed49 = t384;
    *(uint64_t*)0x7fff001fed48 = v3022;

    // 0x14104ac7d: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3035;

    // 0x14104ac8c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t385;
    *(uint8_t*)0x7fff001fed46 = t386;
    *(uint8_t*)0x7fff001fed45 = t387;
    *(uint8_t*)0x7fff001fed44 = t388;
    *(uint8_t*)0x7fff001fed43 = t389;
    *(uint8_t*)0x7fff001fed42 = t390;
    *(uint8_t*)0x7fff001fed41 = t391;
    *(uint64_t*)0x7fff001fed40 = v3048;

    // 0x14104aca3: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t392;
    *(uint8_t*)0x7fff001fed36 = t393;
    *(uint8_t*)0x7fff001fed35 = t394;
    *(uint8_t*)0x7fff001fed34 = t395;
    *(uint8_t*)0x7fff001fed33 = t396;
    *(uint8_t*)0x7fff001fed32 = t397;
    *(uint8_t*)0x7fff001fed31 = t398;
    *(uint64_t*)0x7fff001fed30 = v3063;

    // 0x14104acb2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3076;

    // 0x14104acbe: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t399;
    *(uint8_t*)0x7fff001fee06 = t400;
    *(uint8_t*)0x7fff001fee05 = t401;
    *(uint8_t*)0x7fff001fee04 = t402;
    *(uint8_t*)0x7fff001fee03 = t403;
    *(uint8_t*)0x7fff001fee02 = t404;
    *(uint8_t*)0x7fff001fee01 = t405;
    *(uint64_t*)0x7fff001fee00 = v3089;

    // 0x14104acca: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3102;

    // 0x14104acd9: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3115;

    // 0x14104ace8: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t406;
    *(uint8_t*)0x7fff001fed06 = t407;
    *(uint8_t*)0x7fff001fed05 = t408;
    *(uint8_t*)0x7fff001fed04 = t409;
    *(uint8_t*)0x7fff001fed03 = t410;
    *(uint8_t*)0x7fff001fed02 = t411;
    *(uint8_t*)0x7fff001fed01 = t412;
    *(uint64_t*)0x7fff001fed00 = v3128;

    // 0x14104ad29: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3212;

    // 0x14104ad44: movdqu xmmword ptr [rcx + r11], xmm0
    *(uint128_t*)0x7fff001fece0 = 0x4218cfe68b48e09a;

    // 0x14104ad7e: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3319;

    // 0x14104ae01: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v2894;

    // 0x14104ae0b: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v3473;

    // 0x14104aed4: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v3707;

    // 0x14104af1d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbf8c6e076b620fed;

    // 0x14104af2b: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3810;

    // 0x14104afe7: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v4028;

    // 0x14104b013: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v3507;

    // 0x14104b04c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x32089604ce50ae4f;

    // 0x14104b07e: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v4201;

    // 0x14104b10e: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3376;

    // 0x14104b112: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2873;

    // 0x14104b12c: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4426;

    // 0x14104b149: cmp rdx, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x14104b150: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4469;

    // 0x14104b15a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t414;
    *(uint8_t*)0x7fff001fee2f = t414;

    // 0x14104b19a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t415;

    // 0x14104b1a1: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4570;

    // 0x14104b1ab: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4583;

    // 0x14104b1f2: cmp rdi, rcx
    *(bytes<0>*)<sym> = t416;

    // 0x14104b1f9: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4694;

    // 0x14104b200: mov r10d, edx
    *(bytes<0>*)<sym> = t417;

    // 0x14104b203: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1c = t418;
    *(uint32_t*)0x7fff001fee1c = t417;

    // 0x14104b221: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x14104b239: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t419;
    *(uint8_t*)0x7fff001feda6 = t420;
    *(uint8_t*)0x7fff001feda5 = t421;
    *(uint8_t*)0x7fff001feda4 = t422;
    *(uint8_t*)0x7fff001feda3 = t423;
    *(uint8_t*)0x7fff001feda2 = t424;
    *(uint8_t*)0x7fff001feda1 = t425;
    *(uint64_t*)0x7fff001feda0 = v4781;

    // 0x14104b246: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4424;

    // 0x14104b250: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4443;

    // 0x14104b321: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5048;

    // 0x14104b34d: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5101;

    // 0x14104b392: mov qword ptr [r15 + rcx], r12
    *(uint64_t*)0x7fff001fece0 = v5169;

    // 0x14104b3af: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe510b1a45e2a72ed;

    // 0x14104b420: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v5332;

    // 0x14104b45b: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v5380;

    // 0x14104b45f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t426;
    *(uint8_t*)0x7fff001fee4e = t427;
    *(uint8_t*)0x7fff001fee4d = t428;
    *(uint8_t*)0x7fff001fee4c = t429;
    *(uint8_t*)0x7fff001fee4b = t430;
    *(uint8_t*)0x7fff001fee4a = t431;
    *(uint8_t*)0x7fff001fee49 = t432;
    *(uint64_t*)0x7fff001fee48 = v5428;

    // 0x14104b496: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t433;
    *(uint8_t*)0x7fff001fee76 = t434;
    *(uint8_t*)0x7fff001fee75 = t435;
    *(uint8_t*)0x7fff001fee74 = t436;
    *(uint8_t*)0x7fff001fee73 = t437;
    *(uint8_t*)0x7fff001fee72 = t438;
    *(uint8_t*)0x7fff001fee71 = t439;
    *(uint64_t*)0x7fff001fee70 = v5498;

    // 0x14104b4b7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t440;
    *(uint8_t*)0x7fff001fef2e = t441;
    *(uint8_t*)0x7fff001fef2d = t442;
    *(uint8_t*)0x7fff001fef2c = t443;
    *(uint8_t*)0x7fff001fef2b = t444;
    *(uint8_t*)0x7fff001fef2a = t445;
    *(uint8_t*)0x7fff001fef29 = t446;
    *(uint64_t*)0x7fff001fef28 = v5529;

    // 0x14104b501: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v5598;

    // 0x14104b525: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t447;
    *(uint8_t*)0x7fff001fef46 = t448;
    *(uint8_t*)0x7fff001fef45 = t449;
    *(uint8_t*)0x7fff001fef44 = t450;
    *(uint8_t*)0x7fff001fef43 = t451;
    *(uint8_t*)0x7fff001fef42 = t452;
    *(uint8_t*)0x7fff001fef41 = t453;
    *(uint64_t*)0x7fff001fef40 = v5625;

    // 0x14104b53c: mov qword ptr [r12 + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v5654;

    // 0x14104b552: mov eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t417;

    // 0x14104b5f0: mov qword ptr [r12 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t454;
    *(uint8_t*)0x7fff001fef9e = t455;
    *(uint8_t*)0x7fff001fef9d = t456;
    *(uint8_t*)0x7fff001fef9c = t457;
    *(uint8_t*)0x7fff001fef9b = t458;
    *(uint8_t*)0x7fff001fef9a = t459;
    *(uint8_t*)0x7fff001fef99 = t460;
    *(uint64_t*)0x7fff001fef98 = v5687;

    // 0x14104b606: mov qword ptr [r12 + 0x160], r8
    *(uint64_t*)0x7fff001fefa0 = v5880;

    // 0x14104b60e: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v5888;

    // 0x14104b642: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t461;
    *(uint8_t*)0x7fff001fefb6 = t462;
    *(uint8_t*)0x7fff001fefb5 = t463;
    *(uint8_t*)0x7fff001fefb4 = t464;
    *(uint8_t*)0x7fff001fefb3 = t465;
    *(uint8_t*)0x7fff001fefb2 = t466;
    *(uint8_t*)0x7fff001fefb1 = t467;
    *(uint64_t*)0x7fff001fefb0 = v5951;

    // 0x14104b6bb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6058;

    // 0x141ded8a7: push rbp
    *(uint8_t*)0x7fff001fee37 = t468;
    *(uint8_t*)0x7fff001fee36 = t469;
    *(uint8_t*)0x7fff001fee35 = t470;
    *(uint8_t*)0x7fff001fee34 = t471;
    *(uint8_t*)0x7fff001fee33 = t472;
    *(uint8_t*)0x7fff001fee32 = t473;
    *(uint8_t*)0x7fff001fee31 = t474;
    *(uint64_t*)0x7fff001fee30 = v6297;

    // 0x141ded8b6: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v6324;

    // 0x141ded8c2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t475;
    *(uint8_t*)0x7fff001fedf6 = t476;
    *(uint8_t*)0x7fff001fedf5 = t477;
    *(uint8_t*)0x7fff001fedf4 = t478;
    *(uint8_t*)0x7fff001fedf3 = t479;
    *(uint8_t*)0x7fff001fedf2 = t480;
    *(uint8_t*)0x7fff001fedf1 = t481;
    *(uint64_t*)0x7fff001fedf0 = v6337;

    // 0x141ded8cb: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t482;
    *(uint8_t*)0x7fff001fed76 = t483;
    *(uint8_t*)0x7fff001fed75 = t484;
    *(uint8_t*)0x7fff001fed74 = t485;
    *(uint8_t*)0x7fff001fed73 = t486;
    *(uint8_t*)0x7fff001fed72 = t487;
    *(uint8_t*)0x7fff001fed71 = t488;
    *(uint64_t*)0x7fff001fed70 = v6350;

    // 0x141ded8f1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcf1e00d793ed75a7;

    // 0x141ded904: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcf1e00d793ed75a8;

    // 0x141ded90e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6405;

    // 0x141ded924: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6424;

    // 0x141ded93d: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v6461;

    // 0x141ded94e: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v6420;

    // 0x141ded960: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6507;

    // 0x141ded96f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t489;
    *(uint8_t*)0x7fff001fecce = t490;
    *(uint8_t*)0x7fff001feccd = t491;
    *(uint8_t*)0x7fff001feccc = t492;
    *(uint8_t*)0x7fff001feccb = t493;
    *(uint8_t*)0x7fff001fecca = t494;
    *(uint8_t*)0x7fff001fecc9 = t495;
    *(uint64_t*)0x7fff001fecc8 = v6520;

    // 0x141ded97e: mov qword ptr [rbp - 0x148], r11
    *(uint64_t*)0x7fff001fece8 = v6533;

    // 0x141ded98d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t496;
    *(uint8_t*)0x7fff001fed7e = t497;
    *(uint8_t*)0x7fff001fed7d = t498;
    *(uint8_t*)0x7fff001fed7c = t499;
    *(uint8_t*)0x7fff001fed7b = t500;
    *(uint8_t*)0x7fff001fed7a = t501;
    *(uint8_t*)0x7fff001fed79 = t502;
    *(uint64_t*)0x7fff001fed78 = v6546;

    // 0x141ded99c: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t503;
    *(uint8_t*)0x7fff001fed06 = t504;
    *(uint8_t*)0x7fff001fed05 = t505;
    *(uint8_t*)0x7fff001fed04 = t506;
    *(uint8_t*)0x7fff001fed03 = t507;
    *(uint8_t*)0x7fff001fed02 = t508;
    *(uint8_t*)0x7fff001fed01 = t509;
    *(uint64_t*)0x7fff001fed00 = v6559;

    // 0x141ded9ab: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v6572;

    // 0x141ded9ba: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v6585;

    // 0x141ded9c9: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t510;
    *(uint8_t*)0x7fff001fecae = t511;
    *(uint8_t*)0x7fff001fecad = t512;
    *(uint8_t*)0x7fff001fecac = t513;
    *(uint8_t*)0x7fff001fecab = t514;
    *(uint8_t*)0x7fff001fecaa = t515;
    *(uint8_t*)0x7fff001feca9 = t516;
    *(uint64_t*)0x7fff001feca8 = v6598;

    // 0x141ded9ed: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6363;

    // 0x141deda01: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6639;

    // 0x141deda85: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v6807;

    // 0x141deda96: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v6684;

    // 0x141dedac2: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6769;

    // 0x141dedadc: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v6916;

    // 0x141dedb27: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dedb2e: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7020;

    // 0x141dedbce: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v7075;

    // 0x141dedbfa: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v7239;

    // 0x141dedc08: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v7175;

    // 0x141dedc1f: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v7290;

    // 0x141dedc2a: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v7044;

    // 0x141dedc73: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v7397;

    // 0x141dedc84: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7419;

    // 0x141dedd5f: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v7609;

    // 0x141deddd0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x90b8cc45ed4ef383;

    // 0x141dedddd: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v7822;

    // 0x141deddfb: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7718;

    // 0x141dede06: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7880;

    // 0x141dede0d: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v7852;

    // 0x141dede28: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7930;

    // 0x141dede3f: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v7509;

    // 0x141dede4b: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x20;

    // 0x141dede62: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dede99: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8113;

    // 0x141dedea8: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v8142;

    // 0x141dedef8: mov qword ptr [rbp - 0x120], r12
    *(uint64_t*)0x7fff001fed10 = v5436;

    // 0x141dedf0e: cmp ax, cx
    *(bytes<0>*)<sym> = 0x24;

    // 0x141dedf17: cmp dx, r10w
    *(bytes<0>*)<sym> = 0xf024;

    // 0x141dedf45: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dedf72: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dedf7d: cmp word ptr [rbp - 0x78], r10w
    *(bytes<0>*)<sym> = 0xff01;

    // 0x141dedf8c: cmp r12w, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141dedfb3: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0xfe02;

    // 0x141dedfbf: test esi, 0x1fff
    *(bytes<0>*)<sym> = 0x1e02;

    // 0x141dee00d: cmp ecx, 0xc
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x141dee028: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x141dee0ff: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9039;

    // 0x141dee145: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9121;

    // 0x141dee153: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9143;

    // 0x141dee1d3: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9285;

    // 0x141dee228: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v9374;

    // 0x141dee284: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9471;

    // 0x141dee2e1: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v9581;

    // 0x141dee2f6: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v9610;

    // 0x141dee3d8: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9853;

    // 0x141dee3e0: mov qword ptr [rbp - 0x118], r13
    *(uint64_t*)0x7fff001fed18 = v9868;

    // 0x141dee3eb: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v9883;

    // 0x141dee438: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf44d46894323328f;

    // 0x141dee448: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v9990;

    // 0x141dee4cb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10158;

    // 0x141dee4e7: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v10068;

    // 0x141dee532: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v10288;

    // 0x141dee53f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10308;

    // 0x141dee5c9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10482;

    // 0x141dee5e0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2b92102df937a560;

    // 0x141dee5e8: mov dword ptr [rbp - 0xdc], ecx
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x141dee62c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1dfd9cfad208a74;

    // 0x141dee635: mov dword ptr [rbp - 0xd4], ecx
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x141dee676: cmp r9, rax
    *(bytes<0>*)<sym> = 0x66b1cd3c36d353d1;

    // 0x141dee67f: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x141dee6fd: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10767;

    // 0x141dee704: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10901;

    // 0x141dee7a5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11102;

    // 0x141dee7b3: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t517;
    *(uint8_t*)0x7fff001fed36 = t518;
    *(uint8_t*)0x7fff001fed35 = t519;
    *(uint8_t*)0x7fff001fed34 = t520;
    *(uint8_t*)0x7fff001fed33 = t521;
    *(uint8_t*)0x7fff001fed32 = t522;
    *(uint8_t*)0x7fff001fed31 = t523;
    *(uint64_t*)0x7fff001fed30 = v11132;

    // 0x141dee7c7: or edx, edi
    *(bytes<0>*)<sym> = t524;

    // 0x141dee7c9: lea eax, [r15 + rdi]
    *(bytes<0>*)<sym> = t525;

    // 0x141dee7cd: add eax, 0x3f
    *(bytes<0>*)<sym> = t526;

    // 0x141dee7d0: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v10376;

    // 0x141dee7d9: sub eax, edx
    *(bytes<0>*)<sym> = t527;

    // 0x141dee7e2: mov ebx, edi
    *(bytes<0>*)<sym> = t528;

    // 0x141dee7e4: and ebx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x141dee7e6: and ecx, edx
    *(bytes<0>*)<sym> = t530;

    // 0x141dee7e8: and eax, edx
    *(bytes<0>*)<sym> = t531;

    // 0x141dee7f4: mov r13d, edi
    *(bytes<0>*)<sym> = t532;

    // 0x141dee7f7: and r13d, r11d
    *(bytes<0>*)<sym> = t533;

    // 0x141dee803: cmp esi, 0x3f
    *(bytes<0>*)<sym> = 0x1fdc;

    // 0x141dee80b: cmp ebx, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x141dee814: lea r10d, [r8 + rdi]
    *(bytes<0>*)<sym> = t532;

    // 0x141dee818: add r10d, esi
    *(bytes<0>*)<sym> = t535;

    // 0x141dee81e: and r9d, r11d
    *(bytes<0>*)<sym> = t536;

    // 0x141dee821: or edi, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x141dee826: cmp eax, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x141dee83d: mov qword ptr [r14 + r12], rcx
    *(uint8_t*)0x7fff001fed67 = t538;
    *(uint8_t*)0x7fff001fed66 = t539;
    *(uint8_t*)0x7fff001fed65 = t540;
    *(uint8_t*)0x7fff001fed64 = t541;
    *(uint8_t*)0x7fff001fed63 = t542;
    *(uint8_t*)0x7fff001fed62 = t543;
    *(uint8_t*)0x7fff001fed61 = t544;
    *(uint64_t*)0x7fff001fed60 = v11355;

    // 0x141dee841: add edi, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x141dee843: sub r10d, edi
    *(bytes<0>*)<sym> = t546;

    // 0x141dee846: and r11d, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x141dee85b: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141dee86b: cmp r13d, r9d
    *(bytes<0>*)<sym> = t548;

    // 0x141dee87d: mov qword ptr [r15 + r12], r13
    *(uint64_t*)0x7fff001fed60 = v11454;

    // 0x141dee881: add r8d, esi
    *(bytes<0>*)<sym> = t549;

    // 0x141dee88e: cmp r11d, r9d
    *(bytes<0>*)<sym> = t550;

    // 0x141dee89d: mov qword ptr [r11 + r12], r9
    *(uint64_t*)0x7fff001fed60 = v11504;

    // 0x141dee8a1: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t551;

    // 0x141dee8c8: movzx ecx, dl
    *(bytes<0>*)<sym> = t552;
    *(bytes<0>*)<sym> = t553;

    // 0x141dee968: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t554;
    *(uint8_t*)0x7fff001fed76 = t555;
    *(uint8_t*)0x7fff001fed75 = t556;
    *(uint8_t*)0x7fff001fed74 = t557;
    *(uint8_t*)0x7fff001fed73 = t558;
    *(uint8_t*)0x7fff001fed72 = t559;
    *(uint8_t*)0x7fff001fed71 = t560;
    *(uint64_t*)0x7fff001fed70 = v11754;

    // 0x141dee987: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11666;

    // 0x141deeab7: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0xcc;
    *(uint8_t*)0x7fff001fee46 = 0x6c;
    *(uint8_t*)0x7fff001fee45 = 0x6;
    *(uint8_t*)0x7fff001fee44 = 0x52;
    *(uint8_t*)0x7fff001fee43 = 0x7e;
    *(uint8_t*)0x7fff001fee42 = 0xc9;
    *(uint8_t*)0x7fff001fee41 = 0x78;
    *(uint64_t*)0x7fff001fee40 = v12093;

    // 0x141deeac2: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t561;
    *(uint8_t*)0x7fff001fee4e = t562;
    *(uint8_t*)0x7fff001fee4d = t563;
    *(uint8_t*)0x7fff001fee4c = t564;
    *(uint8_t*)0x7fff001fee4b = t565;
    *(uint8_t*)0x7fff001fee4a = t566;
    *(uint8_t*)0x7fff001fee49 = t567;
    *(uint64_t*)0x7fff001fee48 = v12106;

    // 0x141deeace: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t568;
    *(uint8_t*)0x7fff001fee76 = t569;
    *(uint8_t*)0x7fff001fee75 = t570;
    *(uint8_t*)0x7fff001fee74 = t571;
    *(uint8_t*)0x7fff001fee73 = t572;
    *(uint8_t*)0x7fff001fee72 = t573;
    *(uint8_t*)0x7fff001fee71 = t574;
    *(uint64_t*)0x7fff001fee70 = v12119;

    // 0x141deead3: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11841;

    // 0x141deead8: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t575;
    *(uint8_t*)0x7fff001fef2e = t576;
    *(uint8_t*)0x7fff001fef2d = t577;
    *(uint8_t*)0x7fff001fef2c = t578;
    *(uint8_t*)0x7fff001fef2b = t579;
    *(uint8_t*)0x7fff001fef2a = t580;
    *(uint8_t*)0x7fff001fef29 = t581;
    *(uint64_t*)0x7fff001fef28 = v11943;

    // 0x141deeae0: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12047;

    // 0x141deeae8: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t582;
    *(uint8_t*)0x7fff001fef3e = t583;
    *(uint8_t*)0x7fff001fef3d = t584;
    *(uint8_t*)0x7fff001fef3c = t585;
    *(uint8_t*)0x7fff001fef3b = t586;
    *(uint8_t*)0x7fff001fef3a = t587;
    *(uint8_t*)0x7fff001fef39 = t588;
    *(uint64_t*)0x7fff001fef38 = v12071;

    // 0x141deeb6e: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12273;

    // 0x141deeb9b: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v12286;

    // 0x141deece2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t589;
    *(uint8_t*)0x7fff001fefb6 = t590;
    *(uint8_t*)0x7fff001fefb5 = t591;
    *(uint8_t*)0x7fff001fefb4 = t592;
    *(uint8_t*)0x7fff001fefb3 = t593;
    *(uint8_t*)0x7fff001fefb2 = t594;
    *(uint8_t*)0x7fff001fefb1 = t595;
    *(uint64_t*)0x7fff001fefb0 = v12680;

    // 0x141deed29: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xe1;
    *(uint8_t*)0x7fff001fefde = 0x8c;
    *(uint8_t*)0x7fff001fefdd = 0xd7;
    *(uint8_t*)0x7fff001fefdc = 0x32;
    *(uint8_t*)0x7fff001fefdb = 0xbb;
    *(uint8_t*)0x7fff001fefda = 0x18;
    *(uint8_t*)0x7fff001fefd9 = 0x72;
    *(uint64_t*)0x7fff001fefd8 = v12761;

    // 0x142736ef8: push rbp
    *(uint8_t*)0x7fff001fee37 = t596;
    *(uint8_t*)0x7fff001fee36 = t597;
    *(uint8_t*)0x7fff001fee35 = t598;
    *(uint8_t*)0x7fff001fee34 = t599;
    *(uint8_t*)0x7fff001fee33 = t600;
    *(uint8_t*)0x7fff001fee32 = t601;
    *(uint8_t*)0x7fff001fee31 = t602;
    *(uint64_t*)0x7fff001fee30 = v12924;

    // 0x142736f0e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t603;
    *(uint8_t*)0x7fff001fed96 = t604;
    *(uint8_t*)0x7fff001fed95 = t605;
    *(uint8_t*)0x7fff001fed94 = t606;
    *(uint8_t*)0x7fff001fed93 = t607;
    *(uint8_t*)0x7fff001fed92 = t608;
    *(uint8_t*)0x7fff001fed91 = t609;
    *(uint64_t*)0x7fff001fed90 = v12953;

    // 0x142736f33: cmp r14, rax
    *(bytes<0>*)<sym> = 0x25bbaac1395eddcd;

    // 0x142736f39: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v12995;

    // 0x142736f4c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x25bbaac1395eddce;

    // 0x142736f55: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13025;

    // 0x142736f68: cmp r14, rax
    *(bytes<0>*)<sym> = 0x99973f908ee0ead4;

    // 0x142736f6e: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13057;

    // 0x142736f87: cmp r14, rax
    *(bytes<0>*)<sym> = 0x99973f908ee0ead3;

    // 0x142737024: mov qword ptr [rbp - 0x300], r12
    *(uint8_t*)0x7fff001feb37 = 0x83;
    *(uint8_t*)0x7fff001feb36 = 0x1d;
    *(uint8_t*)0x7fff001feb35 = 0x6;
    *(uint8_t*)0x7fff001feb34 = 0x4b;
    *(uint8_t*)0x7fff001feb33 = 0x40;
    *(uint8_t*)0x7fff001feb32 = 0x5e;
    *(uint8_t*)0x7fff001feb31 = 0x24;
    *(uint64_t*)0x7fff001feb30 = v13131;

    // 0x14273703d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v13287;

    // 0x1427370ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427370b5: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0xcc;
    *(uint8_t*)0x7fff001febe6 = 0x6c;
    *(uint8_t*)0x7fff001febe5 = 0x6;
    *(uint8_t*)0x7fff001febe4 = 0x52;
    *(uint8_t*)0x7fff001febe3 = 0x7e;
    *(uint8_t*)0x7fff001febe2 = 0xc9;
    *(uint8_t*)0x7fff001febe1 = 0x78;
    *(uint64_t*)0x7fff001febe0 = v13419;

    // 0x1427370c0: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t610;
    *(uint8_t*)0x7fff001fec6e = t611;
    *(uint8_t*)0x7fff001fec6d = t612;
    *(uint8_t*)0x7fff001fec6c = t613;
    *(uint8_t*)0x7fff001fec6b = t614;
    *(uint8_t*)0x7fff001fec6a = t615;
    *(uint8_t*)0x7fff001fec69 = t616;
    *(uint64_t*)0x7fff001fec68 = v13432;

    // 0x1427370cb: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t617;
    *(uint8_t*)0x7fff001feb0e = t618;
    *(uint8_t*)0x7fff001feb0d = t619;
    *(uint8_t*)0x7fff001feb0c = t620;
    *(uint8_t*)0x7fff001feb0b = t621;
    *(uint8_t*)0x7fff001feb0a = t622;
    *(uint8_t*)0x7fff001feb09 = t623;
    *(uint64_t*)0x7fff001feb08 = v13445;

    // 0x1427370e0: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint8_t*)0x7fff001febfb = 0x40;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x3d;
    *(uint64_t*)0x7fff001febf8 = v13460;

    // 0x1427370ee: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = t624;
    *(uint8_t*)0x7fff001feb06 = t625;
    *(uint8_t*)0x7fff001feb05 = t626;
    *(uint8_t*)0x7fff001feb04 = t627;
    *(uint8_t*)0x7fff001feb03 = t628;
    *(uint8_t*)0x7fff001feb02 = t629;
    *(uint8_t*)0x7fff001feb01 = t630;
    *(uint64_t*)0x7fff001feb00 = v13473;

    // 0x1427370fc: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = t631;
    *(uint8_t*)0x7fff001feafe = t632;
    *(uint8_t*)0x7fff001feafd = t633;
    *(uint8_t*)0x7fff001feafc = t634;
    *(uint8_t*)0x7fff001feafb = t635;
    *(uint8_t*)0x7fff001feafa = t636;
    *(uint8_t*)0x7fff001feaf9 = t637;
    *(uint64_t*)0x7fff001feaf8 = v13486;

    // 0x14273710a: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v13499;

    // 0x142737118: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = t638;
    *(uint8_t*)0x7fff001feb16 = t639;
    *(uint8_t*)0x7fff001feb15 = t640;
    *(uint8_t*)0x7fff001feb14 = t641;
    *(uint8_t*)0x7fff001feb13 = t642;
    *(uint8_t*)0x7fff001feb12 = t643;
    *(uint8_t*)0x7fff001feb11 = t644;
    *(uint64_t*)0x7fff001feb10 = v13512;

    // 0x142737126: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = t645;
    *(uint8_t*)0x7fff001feb1e = t646;
    *(uint8_t*)0x7fff001feb1d = t647;
    *(uint8_t*)0x7fff001feb1c = t648;
    *(uint8_t*)0x7fff001feb1b = t649;
    *(uint8_t*)0x7fff001feb1a = t650;
    *(uint8_t*)0x7fff001feb19 = t651;
    *(uint64_t*)0x7fff001feb18 = v13525;

    // 0x142737137: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t652;
    *(uint8_t*)0x7fff001febee = t653;
    *(uint8_t*)0x7fff001febed = t654;
    *(uint8_t*)0x7fff001febec = t655;
    *(uint8_t*)0x7fff001febeb = t656;
    *(uint8_t*)0x7fff001febea = t657;
    *(uint8_t*)0x7fff001febe9 = t658;
    *(uint64_t*)0x7fff001febe8 = v13538;

    // 0x142737145: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13070;

    // 0x14273718f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v13645;

    // 0x1427371d5: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v13729;

    // 0x14273721e: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v13813;

    // 0x142737267: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v13897;

    // 0x142737282: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v13936;

    // 0x1427372e8: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0xff;
    *(uint8_t*)0x7fff001fec0e = 0xff;
    *(uint8_t*)0x7fff001fec0d = 0xff;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0xff;
    *(uint8_t*)0x7fff001fec0a = 0xff;
    *(uint8_t*)0x7fff001fec09 = 0xfd;
    *(uint64_t*)0x7fff001fec08 = v14041;

    // 0x142737305: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf0;
    *(uint64_t*)0x7fff001fec70 = v13458;

    // 0x142737374: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf9757c966f3214ce;

    // 0x14273737e: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v14239;

    // 0x142737392: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v14256;

    // 0x1427373b6: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0xe1;
    *(uint8_t*)0x7fff001fed26 = 0x8c;
    *(uint8_t*)0x7fff001fed25 = 0xd7;
    *(uint8_t*)0x7fff001fed24 = 0x32;
    *(uint8_t*)0x7fff001fed23 = 0xbb;
    *(uint8_t*)0x7fff001fed22 = 0x18;
    *(uint8_t*)0x7fff001fed21 = 0x72;
    *(uint64_t*)0x7fff001fed20 = v12966;

    // 0x1427373f3: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v14332;

    // 0x14273740a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v14377;

    // 0x142737419: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v14127;

    // 0x142737423: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273742c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v14399;

    // 0x142737443: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v13585;

    // 0x14273745e: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v14510;

    // 0x14273746c: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v14537;

    // 0x14273748a: cmp rax, r15
    *(bytes<0>*)<sym> = v14578;

    // 0x1427374ac: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v14621;

    // 0x1427374c0: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14608;

    // 0x1427374cb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v14685;

    // 0x1427374d9: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v14716;

    // 0x142737518: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v14815;

    // 0x14273752f: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v14853;

    // 0x142737548: mov dword ptr [rbp - 0x168], r8d
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x142737555: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273755e: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737567: mov qword ptr [rbp - 0x308], r12
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x7f;
    *(uint8_t*)0x7fff001feb2c = 0xff;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x1f;
    *(uint8_t*)0x7fff001feb29 = 0xee;
    *(uint64_t*)0x7fff001feb28 = v13540;

    // 0x14273758a: cmp di, si
    *(bytes<0>*)<sym> = 0x406;

    // 0x1427375a6: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427375d3: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v15112;

    // 0x1427375e6: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v15134;

    // 0x1427375f0: mov dword ptr [rbp - 0x214], ecx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x1427375fb: mov dword ptr [rbp - 0x210], edx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x142737612: cmp word ptr [rbp - 0x20], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737638: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273764e: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737660: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737677: cmp r13w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737686: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737696: cmp bx, si
    *(bytes<0>*)<sym> = 0x136;

    // 0x1427376a5: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v15446;

    // 0x1427376d5: cmp rcx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737731: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v15615;

    // 0x142737752: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v15554;

    // 0x142737761: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v15678;

    // 0x142737777: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v15711;

    // 0x1427377ce: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v15826;

    // 0x1427377d5: mov dword ptr [rbp - 0x20c], edx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x1427377de: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v15635;

    // 0x1427377f0: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v15877;

    // 0x14273780b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v15917;

    // 0x142737816: mov dword ptr [rbp - 0x1b0], r10d
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x142737823: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273782d: cmp r8w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737850: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737856: mov dword ptr [rbp - 0x188], ecx
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x142737874: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737899: mov dword ptr [rbp - 0x170], ecx
    *(uint32_t*)0x7fff001fecc0 = 0x554;

    // 0x1427378a1: mov dword ptr [rbp - 0x178], esi
    *(uint32_t*)0x7fff001fecb8 = 0x554;

    // 0x1427378b3: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v16173;

    // 0x1427378c8: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v16195;

    // 0x1427378de: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v16231;

    // 0x1427378e9: cmp word ptr [rbp - 0x90], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273790b: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273791c: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273792a: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273795b: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737962: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737984: cmp word ptr [rbp - 0x178], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427379a3: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427379ea: cmp rax, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v16638;

    // 0x1427379fc: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v16670;

    // 0x142737a15: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v16698;

    // 0x142737a2e: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v16731;

    // 0x142737a60: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v16774;

    // 0x142737a7f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16803;

    // 0x142737ab8: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737ac5: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v16954;

    // 0x142737ace: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737adf: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v16924;

    // 0x142737ae8: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v17012;

    // 0x142737afa: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x759;

    // 0x142737b1c: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737b3a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v17135;

    // 0x142737b4d: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v17169;

    // 0x142737b55: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v17187;

    // 0x142737b63: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17207;

    // 0x142737b6a: mov dword ptr [rbp - 0x204], r11d
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x142737b83: cmp word ptr [rbp - 0x48], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737b90: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737b9e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17307;

    // 0x142737ba5: mov qword ptr [rbp - 0x2c8], r11
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v17325;

    // 0x142737bae: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737bbe: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737bcb: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x142737bde: mov dword ptr [rbp - 0x200], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x142737be9: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737bf8: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737c08: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x6cb;

    // 0x142737c18: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v17544;

    // 0x142737c2a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v17566;

    // 0x142737c46: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737c84: mov edx, eax
    *(bytes<0>*)<sym> = t659;

    // 0x142737c98: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v17678;

    // 0x142737c9f: add edx, eax
    *(bytes<0>*)<sym> = t660;

    // 0x142737cb4: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v17635;

    // 0x142737cc6: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x7f;
    *(uint8_t*)0x7fff001feb84 = 0xff;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x1f;
    *(uint8_t*)0x7fff001feb81 = 0xec;
    *(uint64_t*)0x7fff001feb80 = v17748;

    // 0x142737cdf: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v17781;

    // 0x142737cf3: mov dword ptr [rbp - 0x160], esi
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x142737cf9: mov esi, r10d
    *(bytes<0>*)<sym> = t661;

    // 0x142737cfc: and esi, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x142737cfe: and eax, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x142737d02: and ecx, 0x339
    *(bytes<0>*)<sym> = t664;

    // 0x142737d08: add ecx, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x142737d0a: neg ecx
    *(bytes<0>*)<sym> = t666;

    // 0x142737d0c: lea r8d, [rdx + rcx]
    *(bytes<0>*)<sym> = t667;

    // 0x142737d10: add r8d, 0x739
    *(bytes<0>*)<sym> = t668;

    // 0x142737d1c: lea r15d, [rdx + rcx]
    *(bytes<0>*)<sym> = t669;

    // 0x142737d25: and edx, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x142737d27: and r15d, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x142737d2a: and r8d, ecx
    *(bytes<0>*)<sym> = t671;

    // 0x142737d3f: mov dword ptr [rbp - 0x1fc], edi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x142737d48: mov edi, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x142737d4a: shr edi, 0xb
    *(bytes<0>*)<sym> = t673;

    // 0x142737d52: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t674;
    *(uint8_t*)0x7fff001fecbe = t675;
    *(uint8_t*)0x7fff001fecbd = t676;
    *(uint8_t*)0x7fff001fecbc = t677;
    *(uint8_t*)0x7fff001fecbb = t678;
    *(uint8_t*)0x7fff001fecba = t679;
    *(uint8_t*)0x7fff001fecb9 = t680;
    *(uint64_t*)0x7fff001fecb8 = v17939;

    // 0x142737d59: and ebx, r13d
    *(bytes<0>*)<sym> = t681;

    // 0x142737d5c: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = t682;
    *(uint8_t*)0x7fff001fed3a = t683;
    *(uint8_t*)0x7fff001fed39 = t684;
    *(uint32_t*)0x7fff001fed38 = v17961;

    // 0x142737d6e: mov edi, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x142737d70: shr edi, 0xa
    *(bytes<0>*)<sym> = t685;

    // 0x142737d73: mov dword ptr [rbp - 0x1a8], edi
    *(uint8_t*)0x7fff001fec8b = t686;
    *(uint8_t*)0x7fff001fec8a = t687;
    *(uint8_t*)0x7fff001fec89 = t688;
    *(uint32_t*)0x7fff001fec88 = v17995;

    // 0x142737d7e: cmp si, ax
    *(bytes<0>*)<sym> = t689;

    // 0x142737d87: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737d9b: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v17908;

    // 0x142737da2: add r12d, r11d
    *(bytes<0>*)<sym> = t690;

    // 0x142737da8: and eax, r13d
    *(bytes<0>*)<sym> = t691;

    // 0x142737dab: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = t692;
    *(uint8_t*)0x7fff001fec7a = t693;
    *(uint8_t*)0x7fff001fec79 = t694;
    *(uint32_t*)0x7fff001fec78 = v18084;

    // 0x142737dba: and eax, r13d
    *(bytes<0>*)<sym> = t691;

    // 0x142737dbd: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = t695;
    *(uint8_t*)0x7fff001fecda = t696;
    *(uint8_t*)0x7fff001fecd9 = t697;
    *(uint32_t*)0x7fff001fecd8 = v18117;

    // 0x142737dcb: cmp r15d, eax
    *(bytes<0>*)<sym> = t698;

    // 0x142737dd2: shr edx, 0xa
    *(bytes<0>*)<sym> = t699;

    // 0x142737dd5: lea eax, [rdx + r12*2]
    *(bytes<0>*)<sym> = t700;

    // 0x142737ddc: add r13d, r9d
    *(bytes<0>*)<sym> = t701;

    // 0x142737ddf: and eax, 0x4f
    *(bytes<0>*)<sym> = t702;

    // 0x142737de4: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = t703;
    *(uint8_t*)0x7fff001fee26 = t704;
    *(uint8_t*)0x7fff001fee25 = t705;
    *(uint8_t*)0x7fff001fee24 = t706;
    *(uint32_t*)0x7fff001fee24 = v18173;

    // 0x142737dea: cmp r8w, r15w
    *(bytes<0>*)<sym> = t707;

    // 0x142737dee: lea eax, [r12 + r9 + 0x27]
    *(bytes<0>*)<sym> = t708;

    // 0x142737dfa: sub eax, r10d
    *(bytes<0>*)<sym> = t709;

    // 0x142737dfd: sub eax, edx
    *(bytes<0>*)<sym> = t710;

    // 0x142737e02: shl eax, 0xb
    *(bytes<0>*)<sym> = t711;

    // 0x142737e05: or eax, r8d
    *(bytes<0>*)<sym> = t712;

    // 0x142737e08: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t713;
    *(uint8_t*)0x7fff001fedbe = t714;
    *(uint8_t*)0x7fff001fedbd = t715;
    *(uint8_t*)0x7fff001fedbc = t716;
    *(uint8_t*)0x7fff001fedbb = t717;
    *(uint8_t*)0x7fff001fedba = t718;
    *(uint8_t*)0x7fff001fedb9 = t719;
    *(uint64_t*)0x7fff001fedb8 = v18241;

    // 0x142737e19: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v18263;

    // 0x142737e20: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t720;
    *(uint8_t*)0x7fff001fecae = t721;
    *(uint8_t*)0x7fff001fecad = t722;
    *(uint8_t*)0x7fff001fecac = t723;
    *(uint8_t*)0x7fff001fecab = t724;
    *(uint8_t*)0x7fff001fecaa = t725;
    *(uint8_t*)0x7fff001feca9 = t726;
    *(uint64_t*)0x7fff001feca8 = v17933;

    // 0x142737e27: mov esi, ecx
    *(bytes<0>*)<sym> = t672;

    // 0x142737e29: shr esi, 0x16
    *(bytes<0>*)<sym> = t727;

    // 0x142737e2c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t728;
    *(uint8_t*)0x7fff001fed96 = t729;
    *(uint8_t*)0x7fff001fed95 = t730;
    *(uint8_t*)0x7fff001fed94 = t731;
    *(uint8_t*)0x7fff001fed93 = t732;
    *(uint8_t*)0x7fff001fed92 = t733;
    *(uint8_t*)0x7fff001fed91 = t734;
    *(uint64_t*)0x7fff001fed90 = v18296;

    // 0x142737e37: mov dword ptr [rbp - 0x1f8], r8d
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x142737e3e: shr ecx, 0x15
    *(bytes<0>*)<sym> = t735;

    // 0x142737e41: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = t736;
    *(uint8_t*)0x7fff001fec2a = t737;
    *(uint8_t*)0x7fff001fec29 = t738;
    *(uint8_t*)0x7fff001fec28 = t739;
    *(uint32_t*)0x7fff001fec28 = v18328;

    // 0x142737e55: and r12d, ecx
    *(bytes<0>*)<sym> = t740;

    // 0x142737e58: and r15d, ecx
    *(bytes<0>*)<sym> = t741;

    // 0x142737e64: cmp word ptr [rbp - 0xf8], si
    *(bytes<0>*)<sym> = t742;

    // 0x142737e6f: lea ecx, [r11 + rdi]
    *(bytes<0>*)<sym> = t743;

    // 0x142737e75: test ecx, 0x7ff
    *(bytes<0>*)<sym> = t744;

    // 0x142737e7e: and edx, r11d
    *(bytes<0>*)<sym> = t745;

    // 0x142737e81: or edx, r8d
    *(bytes<0>*)<sym> = t746;

    // 0x142737e84: add edx, eax
    *(bytes<0>*)<sym> = t747;

    // 0x142737e8b: cmp r12w, 0x27
    *(bytes<0>*)<sym> = t748;

    // 0x142737e95: test r13d, 0x7ff
    *(bytes<0>*)<sym> = t749;

    // 0x142737e9f: and ecx, r9d
    *(bytes<0>*)<sym> = t750;

    // 0x142737ea2: or ecx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x142737ea6: cmp word ptr [rbp - 0x158], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737ebc: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737ed0: and eax, 0xa
    *(bytes<0>*)<sym> = t752;

    // 0x142737ed5: mov edi, r10d
    *(bytes<0>*)<sym> = t753;

    // 0x142737ee0: and esi, r10d
    *(bytes<0>*)<sym> = t754;

    // 0x142737ee5: cmp r15w, r12w
    *(bytes<0>*)<sym> = t755;

    // 0x142737efb: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x7f;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x1f;
    *(uint8_t*)0x7fff001feba9 = 0xec;
    *(uint64_t*)0x7fff001feba8 = v18622;

    // 0x142737f05: or edx, esi
    *(bytes<0>*)<sym> = t756;

    // 0x142737f07: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t757;

    // 0x142737f0a: add r8d, ecx
    *(bytes<0>*)<sym> = t758;

    // 0x142737f0d: sub r8d, eax
    *(bytes<0>*)<sym> = t759;

    // 0x142737f10: shl r8d, 0x16
    *(bytes<0>*)<sym> = t760;

    // 0x142737f14: mov qword ptr [rbp - 0x290], r8
    *(uint8_t*)0x7fff001feba7 = t761;
    *(uint8_t*)0x7fff001feba6 = t762;
    *(uint8_t*)0x7fff001feba5 = t763;
    *(uint8_t*)0x7fff001feba4 = t764;
    *(uint8_t*)0x7fff001feba3 = t765;
    *(uint8_t*)0x7fff001feba2 = t766;
    *(uint8_t*)0x7fff001feba1 = t767;
    *(uint64_t*)0x7fff001feba0 = v18667;

    // 0x142737f24: and ecx, eax
    *(bytes<0>*)<sym> = t768;

    // 0x142737f26: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t769;
    *(uint8_t*)0x7fff001fedbe = t770;
    *(uint8_t*)0x7fff001fedbd = t771;
    *(uint8_t*)0x7fff001fedbc = t772;
    *(uint8_t*)0x7fff001fedbb = t773;
    *(uint8_t*)0x7fff001fedba = t774;
    *(uint8_t*)0x7fff001fedb9 = t775;
    *(uint64_t*)0x7fff001fedb8 = v18690;

    // 0x142737f56: cmp rax, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v18731;

    // 0x142737ffd: mov qword ptr [rbp - 0x2a8], r12
    *(uint8_t*)0x7fff001feb8f = 0x99;
    *(uint8_t*)0x7fff001feb8e = 0x52;
    *(uint8_t*)0x7fff001feb8d = 0x16;
    *(uint8_t*)0x7fff001feb8c = 0x9e;
    *(uint8_t*)0x7fff001feb8b = 0xaa;
    *(uint8_t*)0x7fff001feb8a = 0xaf;
    *(uint8_t*)0x7fff001feb89 = 0xa2;
    *(uint64_t*)0x7fff001feb88 = v18929;

    // 0x14273807c: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x40;
    *(uint8_t*)0x7fff001feb9a = 0x1b;
    *(uint8_t*)0x7fff001feb99 = 0x8;
    *(uint64_t*)0x7fff001feb98 = v19067;

    // 0x142738096: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0xff;
    *(uint8_t*)0x7fff001feb76 = 0xff;
    *(uint8_t*)0x7fff001feb75 = 0xff;
    *(uint8_t*)0x7fff001feb74 = 0xff;
    *(uint8_t*)0x7fff001feb73 = 0xff;
    *(uint8_t*)0x7fff001feb72 = 0xff;
    *(uint8_t*)0x7fff001feb71 = 0xfc;
    *(uint64_t*)0x7fff001feb70 = v19097;

    // 0x1427380c5: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0xe9;
    *(uint8_t*)0x7fff001fec7e = 0xa1;
    *(uint8_t*)0x7fff001fec7d = 0x2a;
    *(uint8_t*)0x7fff001fec7c = 0xf5;
    *(uint8_t*)0x7fff001fec7b = 0x82;
    *(uint8_t*)0x7fff001fec7a = 0xfb;
    *(uint8_t*)0x7fff001fec79 = 0x78;
    *(uint64_t*)0x7fff001fec78 = v19174;

    // 0x142738107: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19264;

    // 0x142738144: add r10d, r12d
    *(bytes<0>*)<sym> = t776;

    // 0x142738157: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v19404;

    // 0x1427381b5: and eax, 1
    *(bytes<0>*)<sym> = t777;

    // 0x1427381b8: add eax, eax
    *(bytes<0>*)<sym> = t778;

    // 0x1427381c2: add r14d, ebx
    *(bytes<0>*)<sym> = t779;

    // 0x1427381c8: sub r14d, eax
    *(bytes<0>*)<sym> = t780;

    // 0x1427381f3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v19669;

    // 0x142738201: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v19696;

    // 0x142738210: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v19726;

    // 0x142738217: and r9d, eax
    *(bytes<0>*)<sym> = t781;

    // 0x14273821a: mov dword ptr [rbp - 0xb0], r9d
    *(uint8_t*)0x7fff001fed83 = t782;
    *(uint8_t*)0x7fff001fed82 = t783;
    *(uint8_t*)0x7fff001fed81 = t784;
    *(uint32_t*)0x7fff001fed80 = v19744;

    // 0x14273822b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v19773;

    // 0x142738232: and edx, eax
    *(bytes<0>*)<sym> = t781;

    // 0x142738234: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t785;
    *(uint8_t*)0x7fff001fed7e = t786;
    *(uint8_t*)0x7fff001fed7d = t787;
    *(uint8_t*)0x7fff001fed7c = t788;
    *(uint8_t*)0x7fff001fed7b = t789;
    *(uint8_t*)0x7fff001fed7a = t790;
    *(uint8_t*)0x7fff001fed79 = t791;
    *(uint64_t*)0x7fff001fed78 = v19792;

    // 0x14273823b: and ebx, eax
    *(bytes<0>*)<sym> = t792;

    // 0x14273823d: mov dword ptr [rbp - 0x1d8], ebx
    *(uint8_t*)0x7fff001fec5b = t793;
    *(uint8_t*)0x7fff001fec5a = t794;
    *(uint8_t*)0x7fff001fec59 = t795;
    *(uint8_t*)0x7fff001fec58 = t796;
    *(uint32_t*)0x7fff001fec58 = v19810;

    // 0x142738243: and r14d, eax
    *(bytes<0>*)<sym> = t797;

    // 0x142738246: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fedf3 = t798;
    *(uint8_t*)0x7fff001fedf2 = t799;
    *(uint8_t*)0x7fff001fedf1 = t800;
    *(uint32_t*)0x7fff001fedf0 = v19825;

    // 0x142738266: cmp word ptr [rbp - 0x98], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738273: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v19883;

    // 0x14273827c: cmp word ptr [rbp - 0x160], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273828c: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427382a2: cmp r13w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427382b2: cmp r13w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427382d7: mov qword ptr [rbp - 0x278], rdx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v20032;

    // 0x1427382e7: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v20053;

    // 0x1427382f8: mov dword ptr [rbp - 0x1e4], esi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint32_t*)0x7fff001fec4c = 0x0;

    // 0x142738301: mov dword ptr [rbp - 0x1e8], r15d
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint8_t*)0x7fff001fec48 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x14273830a: mov qword ptr [rbp - 0x270], rdx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v20104;

    // 0x142738321: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738328: mov dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x142738330: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738337: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v20165;

    // 0x142738358: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v20028;

    // 0x142738379: mov dword ptr [rbp - 0x1e0], edx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint8_t*)0x7fff001fec50 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x142738381: mov dword ptr [rbp - 0x1f4], ebx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint32_t*)0x7fff001fec3c = 0x0;

    // 0x14273838a: mov qword ptr [rbp - 0x260], r11
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v20286;

    // 0x14273839a: cmp dx, word ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427383a1: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1427383a9: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427383b0: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v20345;

    // 0x1427383c7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20369;

    // 0x1427383ee: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v19991;

    // 0x142738408: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v20248;

    // 0x142738420: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v20502;

    // 0x14273842e: mov dword ptr [rbp - 0x1d4], esi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint32_t*)0x7fff001fec5c = 0x0;

    // 0x142738436: mov dword ptr [rbp - 0x1f0], ebx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x0;
    *(uint32_t*)0x7fff001fec40 = 0x0;

    // 0x14273843e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20551;

    // 0x14273844e: cmp si, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t801;

    // 0x142738458: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = t802;

    // 0x142738460: cmp si, word ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738467: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142738491: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v20422;

    // 0x1427384f3: mov dword ptr [rbp - 0x1d0], edx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x1427384fb: mov dword ptr [rbp - 0x1ec], ecx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint32_t*)0x7fff001fec44 = 0x0;

    // 0x142738504: mov qword ptr [rbp - 0x268], r11
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v20828;

    // 0x142738553: add eax, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t803;

    // 0x142738568: and edi, esi
    *(bytes<0>*)<sym> = t804;

    // 0x14273856a: mov dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = t805;
    *(uint8_t*)0x7fff001fee1a = t806;
    *(uint8_t*)0x7fff001fee19 = t807;
    *(uint32_t*)0x7fff001fee18 = v20991;

    // 0x142738576: cmp word ptr [rbp - 0xb8], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738581: mov dword ptr [rbp - 0xf8], r9d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142738599: cmp esi, edi
    *(bytes<0>*)<sym> = t808;

    // 0x1427385a2: mov qword ptr [rbp - 0x280], r9
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v21059;

    // 0x142738609: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x142738617: mov dword ptr [rbp - 0x1cc], r8d
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint32_t*)0x7fff001fec64 = 0x0;

    // 0x142738621: mov dword ptr [rbp - 0x1dc], r14d
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint32_t*)0x7fff001fec54 = 0x0;

    // 0x14273862b: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21264;

    // 0x142738636: and edx, ecx
    *(bytes<0>*)<sym> = t804;

    // 0x142738638: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t809;
    *(uint8_t*)0x7fff001fec86 = t810;
    *(uint8_t*)0x7fff001fec85 = t811;
    *(uint8_t*)0x7fff001fec84 = t812;
    *(uint8_t*)0x7fff001fec83 = t813;
    *(uint8_t*)0x7fff001fec82 = t814;
    *(uint8_t*)0x7fff001fec81 = t815;
    *(uint64_t*)0x7fff001fec80 = v21293;

    // 0x142738644: cmp bx, si
    *(bytes<0>*)<sym> = t816;

    // 0x14273864a: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t817;
    *(uint32_t*)0x7fff001fee24 = t818;

    // 0x142738654: shr esi, 0xa
    *(bytes<0>*)<sym> = t819;

    // 0x142738657: lea esi, [rsi + rax*2]
    *(bytes<0>*)<sym> = t820;

    // 0x14273865a: add eax, edi
    *(bytes<0>*)<sym> = t821;

    // 0x14273865c: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t822;
    *(uint8_t*)0x7fff001fec8e = t823;
    *(uint8_t*)0x7fff001fec8d = t824;
    *(uint8_t*)0x7fff001fec8c = t825;
    *(uint8_t*)0x7fff001fec8b = t826;
    *(uint8_t*)0x7fff001fec8a = t827;
    *(uint8_t*)0x7fff001fec89 = t828;
    *(uint64_t*)0x7fff001fec88 = v21351;

    // 0x142738663: and esi, 0x107
    *(bytes<0>*)<sym> = t829;

    // 0x14273866b: mov dword ptr [rbp - 0xf0], esi
    *(uint8_t*)0x7fff001fed43 = t830;
    *(uint8_t*)0x7fff001fed42 = t831;
    *(uint8_t*)0x7fff001fed41 = t832;
    *(uint32_t*)0x7fff001fed40 = v21370;

    // 0x142738676: add eax, esi
    *(bytes<0>*)<sym> = t833;

    // 0x14273867a: and esi, ecx
    *(bytes<0>*)<sym> = t834;

    // 0x14273867c: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = t835;
    *(uint8_t*)0x7fff001fed9a = t836;
    *(uint8_t*)0x7fff001fed99 = t837;
    *(uint32_t*)0x7fff001fed98 = v21400;

    // 0x142738682: sub eax, edx
    *(bytes<0>*)<sym> = t838;

    // 0x142738684: sub eax, edi
    *(bytes<0>*)<sym> = t839;

    // 0x142738686: and ecx, eax
    *(bytes<0>*)<sym> = t840;

    // 0x142738688: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = t841;
    *(uint8_t*)0x7fff001fed32 = t842;
    *(uint8_t*)0x7fff001fed31 = t843;
    *(uint32_t*)0x7fff001fed30 = v21433;

    // 0x14273868e: shl eax, 0xb
    *(bytes<0>*)<sym> = t844;

    // 0x142738691: or eax, ebx
    *(bytes<0>*)<sym> = t845;

    // 0x142738693: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t846;
    *(uint8_t*)0x7fff001fee0e = t847;
    *(uint8_t*)0x7fff001fee0d = t848;
    *(uint8_t*)0x7fff001fee0c = t849;
    *(uint8_t*)0x7fff001fee0b = t850;
    *(uint8_t*)0x7fff001fee0a = t851;
    *(uint8_t*)0x7fff001fee09 = t852;
    *(uint64_t*)0x7fff001fee08 = v21457;

    // 0x1427386ba: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v21497;

    // 0x1427386c6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21524;

    // 0x1427386d6: cmp word ptr [rbp - 0x20c], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738704: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738723: test dword ptr [rbp - 0x1e8], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273873c: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273875a: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142738765: cmp word ptr [rbp - 0x1fc], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273877b: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427387a1: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427387b4: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427387c6: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1427387cb: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427387d4: test dword ptr [rbp - 0x1f4], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427387e9: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1427387fd: mov dword ptr [rbp - 0x20], edx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14273881e: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14273882f: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273884b: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738864: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xec;
    *(uint64_t*)0x7fff001fed28 = v22012;

    // 0x14273886e: mov dword ptr [rbp - 0x180], r8d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x142738877: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738880: test dword ptr [rbp - 0x1f0], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738892: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1427388a1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22109;

    // 0x1427388c5: mov dword ptr [rbp - 0xb8], r15d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1427388d2: mov dword ptr [rbp - 0x58], r13d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1427388f0: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x142738907: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738922: cmp r13w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273892b: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x142738930: cmp r13w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738942: add edi, edx
    *(bytes<0>*)<sym> = t853;

    // 0x142738944: add edi, 0x2800000
    *(bytes<0>*)<sym> = t854;

    // 0x14273894c: test dword ptr [rbp - 0x1ec], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738961: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1427389b6: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1427389c3: cmp r15w, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t855;

    // 0x1427389d3: mov ebx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t802;

    // 0x1427389d9: add ecx, ebx
    *(bytes<0>*)<sym> = t856;

    // 0x1427389dd: test ecx, 0x7ff
    *(bytes<0>*)<sym> = t857;

    // 0x1427389e6: and eax, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x1427389e8: or eax, r8d
    *(bytes<0>*)<sym> = t859;

    // 0x1427389ee: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738a04: mov dword ptr [rcx + r9], edi
    *(uint8_t*)0x7fff001fed53 = t860;
    *(uint8_t*)0x7fff001fed52 = t861;
    *(uint8_t*)0x7fff001fed51 = t862;
    *(uint32_t*)0x7fff001fed50 = v22357;

    // 0x142738a0a: test dword ptr [rbp - 0x1dc], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738a20: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142738ad8: add r8d, eax
    *(bytes<0>*)<sym> = t863;

    // 0x142738af3: cmp dword ptr [rbp - 0x98], eax
    *(bytes<0>*)<sym> = t864;

    // 0x142738aff: test dword ptr [rbp - 0x1a8], 0x7ff
    *(bytes<0>*)<sym> = t865;

    // 0x142738b0c: and eax, dword ptr [rbp - 0x280]
    *(bytes<0>*)<sym> = t866;

    // 0x142738b12: or eax, r8d
    *(bytes<0>*)<sym> = t867;

    // 0x142738b1f: cmp r15w, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738b40: mov qword ptr [r11 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v23071;

    // 0x142738b5b: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738bd7: shr r15d, 0xa
    *(bytes<0>*)<sym> = t868;

    // 0x142738bdb: lea ecx, [r15 + rdi*2]
    *(bytes<0>*)<sym> = t869;

    // 0x142738bdf: and ecx, 0x16d
    *(bytes<0>*)<sym> = t870;

    // 0x142738be7: mov esi, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t818;

    // 0x142738bf6: and edx, esi
    *(bytes<0>*)<sym> = t871;

    // 0x142738c00: cmp bx, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t872;

    // 0x142738c0b: or esi, edx
    *(bytes<0>*)<sym> = t873;

    // 0x142738c0d: add esi, ecx
    *(bytes<0>*)<sym> = t874;

    // 0x142738c0f: add edi, eax
    *(bytes<0>*)<sym> = t875;

    // 0x142738c11: sub edi, esi
    *(bytes<0>*)<sym> = t876;

    // 0x142738c1f: and ecx, eax
    *(bytes<0>*)<sym> = t877;

    // 0x142738c21: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t878;
    *(uint8_t*)0x7fff001fee0e = t879;
    *(uint8_t*)0x7fff001fee0d = t880;
    *(uint8_t*)0x7fff001fee0c = t881;
    *(uint8_t*)0x7fff001fee0b = t882;
    *(uint8_t*)0x7fff001fee0a = t883;
    *(uint8_t*)0x7fff001fee09 = t884;
    *(uint64_t*)0x7fff001fee08 = v23424;

    // 0x142738c77: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xf5;
    *(uint8_t*)0x7fff001fed8e = 0xd3;
    *(uint8_t*)0x7fff001fed8d = 0xb3;
    *(uint8_t*)0x7fff001fed8c = 0xf0;
    *(uint8_t*)0x7fff001fed8b = 0xf7;
    *(uint8_t*)0x7fff001fed8a = 0x52;
    *(uint8_t*)0x7fff001fed89 = 0x63;
    *(uint64_t*)0x7fff001fed88 = v23515;

    // 0x142738d5b: shl r14d, 0x16
    *(bytes<0>*)<sym> = t885;

    // 0x142738d5f: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t886;
    *(uint8_t*)0x7fff001fed96 = t887;
    *(uint8_t*)0x7fff001fed95 = t888;
    *(uint8_t*)0x7fff001fed94 = t889;
    *(uint8_t*)0x7fff001fed93 = t890;
    *(uint8_t*)0x7fff001fed92 = t891;
    *(uint8_t*)0x7fff001fed91 = t892;
    *(uint64_t*)0x7fff001fed90 = v23777;

    // 0x142738d78: mov dword ptr [rbp - 0x48], esi
    *(uint8_t*)0x7fff001fedeb = 0xc6;
    *(uint8_t*)0x7fff001fedea = 0x59;
    *(uint8_t*)0x7fff001fede9 = 0xdb;
    *(uint32_t*)0x7fff001fede8 = 0xc659dba4;

    // 0x142738d7e: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x3b;
    *(uint8_t*)0x7fff001fed66 = 0x96;
    *(uint8_t*)0x7fff001fed65 = 0x20;
    *(uint8_t*)0x7fff001fed64 = 0xc6;
    *(uint8_t*)0x7fff001fed63 = 0x79;
    *(uint8_t*)0x7fff001fed62 = 0x4b;
    *(uint8_t*)0x7fff001fed61 = 0xc7;
    *(uint64_t*)0x7fff001fed60 = v23821;

    // 0x142738dd4: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb8848e0fd4023885;

    // 0x142738de4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23937;

    // 0x142738eed: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v24235;

    // 0x142738ef7: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v24257;
```
