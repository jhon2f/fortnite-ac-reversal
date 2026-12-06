# Devirtualized pseudocode — chain driver_1403d3aba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d3aba` |
| seed | `0xeb4cf675eb3f17ac` |
| insns_emulated | `4000` |
| expected_insns | `3278` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ce01a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2916 |
| raw mem_writes | 4410 |
| stmts after lifting | 6150 |
| constant-only writes before fold | 4032 |
| constant-only writes after fold  | 4032 |
| byte-stores coalesced | 327 |
| stmts killed by DCE | 2796 |
| CSE duplicate RHS avoided | 146 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ce01c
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
   t48 = (v4843 + v4835)
   t49 = (v5390 - v5397)
   t50 = (v5407 + v5399)
   t51 = (v5480 - v5484)
   t52 = (v5517 * v5519)
   t53 = (v5548 | v2811)
   t54 = (v5557 | v5550)
   t55 = (v5566 | v5559)
   t56 = (v5582 * v5575)
   t57 = (v5588 + v5584)
   t58 = (v5613 * v5615)
   t59 = (v5482 - v5673)
   t60 = zext<?>(v5695)
   t61 = concat(extract<63:8>(v5696), (((v4692 == 1) ? 0x1 : 0x0) & ((v4467 == 1) ? 0x1 : 0x0)))
   t62 = concat(extract<63:8>(v5696), 0x0)
   t63 = (v5920 - v5927)
   t64 = (v5937 + v5929)
   t65 = (v6010 + v6002)
   t66 = (v6341 - v6326)
   t67 = (v6688 - v6686)
   t68 = (v6700 + v6690)
   t69 = (v6960 - v6686)
   t70 = (v6700 + v6962)
   t71 = (v6970 - v6954)
   t72 = (v6679 + v6686)
   t73 = (v6986 + v6954)
   t74 = (v6994 + v7004)
   t75 = (v7042 + v6690)
   t76 = (v7042 + v6962)
   t77 = (v7056 - v7052)
   t78 = (v7033 + v6686)
   t79 = (v7072 + v7052)
   t80 = (v7080 + v7088)
   t81 = (v7126 + v6690)
   t82 = (v7126 + v6962)
   t83 = (v7140 - v7136)
   t84 = (v7117 + v6686)
   t85 = (v7156 + v7136)
   t86 = (v7164 + v7172)
   t87 = (v7210 + v6690)
   t88 = (v7210 + v6962)
   t89 = (v7224 - v7220)
   t90 = (v7201 + v6686)
   t91 = (v7240 + v7220)
   t92 = (v7248 + v7256)
   t93 = (v6962 - v7285)
   t94 = (v7285 + v6686)
   t95 = (v6690 - v7324)
   t96 = (v7339 + v7331)
   t97 = (v6686 - v6831)
   t98 = (v7349 + v7324)
   t99 = (v7357 - v7367)
  t100 = (v7382 + v7374)
  t101 = (v7384 + v7392)
  t102 = (v7433 - v7406)
  t103 = (v7449 + v7441)
  t104 = (v7459 + v7406)
  t105 = (v7478 + v7488)
  t106 = (v11029 >> 0x2)
  t107 = zext<?>(v11038)
  t108 = (v11039 * v11021)
  t109 = zext<?>(v11069)
  t110 = zext<?>(v11189)
  t111 = zext<?>(v11192)
  t112 = zext<?>(v11200)
  t113 = zext<?>(v11210)
  t114 = zext<?>(v11218)
  t115 = zext<?>(v11227)
  t116 = zext<?>(v11236)
  t117 = zext<?>(v11239)
  t118 = zext<?>(v11250)
  t119 = zext<?>(v11255)
  t120 = zext<?>(v11263)
  t121 = zext<?>(v11271)
  t122 = zext<?>(v11308)
  t123 = zext<?>(v11311)
  t124 = zext<?>(v11334)
  t125 = zext<?>(v11365)
  t126 = zext<?>(v11368)
  t127 = concat(0x0, (((~(v11399) & ~(v11403)) == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v11446)
  t129 = zext<?>(v11457)
  t130 = zext<?>(v11490)
  t131 = concat(0x0, ((v11516 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v11524)
  t133 = zext<?>(v11532)
  t134 = zext<?>(v11537)
  t135 = zext<?>(v11546)
  t136 = zext<?>(v11578)
  t137 = concat(0x0, (((~(v11572) & ~(v11576)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v11585)
  t139 = zext<?>(v11594)
  t140 = zext<?>(v11605)
  t141 = zext<?>(v11613)
  t142 = zext<?>(v11665)
  t143 = zext<?>(v11668)
  t144 = zext<?>(v11701)
  t145 = zext<?>(v11735)
  t146 = zext<?>(v11743)
  t147 = concat(0x0, (((~(v11762) & ~(v11766)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v11770)
  t149 = concat(0x0, ((v11785 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v11789)
  t151 = zext<?>(v11797)
  t152 = zext<?>(v11805)
  t153 = concat(0x0, ((v11825 == 1) ? 0x1 : 0x0))
  t154 = concat(0x0, ((v11845 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v11849)
  t156 = zext<?>(v11857)
  t157 = zext<?>(v11940)
  t158 = zext<?>(v11955)
  t159 = concat(extract<63:16>(v11956), (extract<15:0>(v11581) + extract<15:0>(v11546)))
  t160 = concat(0x0, ((v11964 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v11968)
  t162 = concat(0x0, (((~(v11985) & ~(v11989)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v12010)
  t164 = zext<?>(v12018)
  t165 = zext<?>(v12021)
  t166 = zext<?>(v12030)
  t167 = zext<?>(v12039)
  t168 = zext<?>(v12062)
  t169 = zext<?>(v12734)
  t170 = zext<?>(v12960)
  t171 = zext<?>(v12968)
  t172 = zext<?>(v12981)
  t173 = zext<?>(v12992)
  t174 = zext<?>(v13117)
  t175 = zext<?>(v13164)
  t176 = zext<?>(v13183)
  t177 = zext<?>(v13198)
  t178 = concat(0x0, (((~(v13953) & ~(v13957)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v14335)
  t180 = zext<?>(v14364)
  t181 = concat(0x0, ((v14426 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v14665)
  t183 = concat(0x0, (((~(v14695) & ~(v14699)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v14712)
  t185 = zext<?>(v14720)
  t186 = zext<?>(v14723)
  t187 = zext<?>(v14743)
  t188 = zext<?>(v14762)
  t189 = zext<?>(v14773)
  t190 = zext<?>(v14788)
  t191 = zext<?>(v14797)
  t192 = zext<?>(v14806)
  t193 = zext<?>(v14821)
  t194 = zext<?>(v14829)
  t195 = zext<?>(v15721)
  t196 = zext<?>(v15730)
  t197 = concat(0x0, (((~(v15928) & ~(v15932)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v15938)
  t199 = zext<?>(v15941)
  t200 = concat(0x0, ((v15962 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v15966)
  t202 = zext<?>(v15974)
  t203 = zext<?>(v16339)
  t204 = concat(0x0, ((v16381 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, ((v16401 == 1) ? 0x1 : 0x0))
  t206 = zext<?>(v16405)
  t207 = zext<?>(v16413)
  t208 = zext<?>(v16687)
  t209 = zext<?>(v16695)
  t210 = zext<?>(v16698)
  t211 = zext<?>(v16713)
  t212 = concat(extract<63:16>(v16716), (extract<15:0>(v14743) + extract<15:0>(v14701)))
  t213 = concat(0x0, ((v16724 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v16728)
  t215 = concat(0x0, (((~(v16747) & ~(v16751)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v16755)
  t217 = zext<?>(v16763)
  t218 = zext<?>(v16772)
  t219 = zext<?>(v16781)
  t220 = zext<?>(v16796)
  t221 = zext<?>(v17149)
  t222 = (v18205 ^ v18201)
  t223 = (v18207 * v18201)
  t224 = (v18218 >> 0x3c)
  t225 = (v18227 >> 0x20)
  t226 = (v18229 >> (zext<64>(extract<7:0>(v18220)) & 0x3f))
  t227 = (v18236 ^ v18214)
  t228 = (v18288 * v18201)
  t229 = (v18301 ^ v18299)
  t230 = (v18305 * v18299)
  t231 = (v18316 >> 0x3c)
  t232 = (v18325 >> 0x20)
  t233 = (v18327 >> (zext<64>(extract<7:0>(v18318)) & 0x3f))
  t234 = (v18334 ^ v18312)
  t235 = (v18341 * v18299)
  t236 = (v18348 ^ v18295)
  t237 = (v18361 ^ v18359)
  t238 = (v18363 * v18359)
  t239 = (v18374 >> 0x3c)
  t240 = (v18383 >> 0x20)
  t241 = (v18385 >> (zext<64>(extract<7:0>(v18376)) & 0x3f))
  t242 = (v18399 ^ v18352)
  t243 = (v18392 ^ v18370)
  t244 = (v18408 * v18359)
  t245 = (v18415 ^ v18295)
  t246 = (v18426 ^ v18419)
  t247 = (v18428 | v18401)
  t248 = concat(extract<63:8>(v18463), ((v18468 == 1) ? 0x1 : 0x0))
  t249 = (v18474 ^ v18472)
  t250 = (v18476 * v18472)
  t251 = (v18487 >> 0x3c)
  t252 = (v18496 >> 0x20)
  t253 = (v18498 >> (zext<64>(extract<7:0>(v18489)) & 0x3f))
  t254 = concat(extract<63:8>(v18463), 0x0)
  t255 = (v18505 ^ v18483)
  t256 = (v18519 * v18472)
  t257 = (v18526 ^ v18295)
  t258 = zext<?>(v18551)
  t259 = concat(0x0, ((v18545 == 1) ? 0x1 : 0x0))
  t260 = (v18303 ^ v18576)
  t261 = (v18578 * v18576)
  t262 = (v18589 >> 0x3c)
  t263 = (v18598 >> 0x20)
  t264 = (v18600 >> (zext<64>(extract<7:0>(v18591)) & 0x3f))
  t265 = (v18607 ^ v18585)
  t266 = (v18614 * v18576)
  t267 = (v18621 ^ v18295)
  t268 = (v18643 - v17975)
  t269 = (v18645 - v17993)
  t270 = (v18677 + v18669)
  t271 = (v18813 - v18807)
  t272 = (v18775 - v18807)
  t273 = (v18837 + v18847)
  t274 = (v18829 - v18847)
  t275 = (v19108 - v19112)
  t276 = (v19122 + v19112)
  t277 = (v19106 * v19134)
  t278 = (v19136 - v19126)
  t279 = (v19134 - v19126)
  t280 = (v19154 - v19148)
  t281 = (v19148 + v19126)
  t282 = (v19170 + v19187)
  t283 = zext<?>(v19199)
  t284 = zext<?>(v19232)
  t285 = zext<?>(v19240)
  t286 = (v19222 + v19249)
  t287 = (v19253 - v19241)
  t288 = concat(0x0, ((v19283 == 1) ? 0x1 : 0x0))
  t289 = concat(0x0, (((~(v19300) & ~(v19304)) == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v19316)
  t291 = zext<?>(v19333)
  t292 = (v19334 << 0x29)
  t293 = (v19255 & v19349)
  t294 = (v19351 | v19342)
  t295 = (v19358 * v19365)
  t296 = (v19367 + v19373)
  t297 = (v19365 * v19389)
  t298 = (v19391 + v19373)
  t299 = (v19373 + v19389)
  t300 = (v19395 - v19413)
  t301 = (v19403 - v19413)
  t302 = (v19413 + v19267)
  t303 = (v19425 - v19441)
  t304 = (v19433 + v19441)
  t305 = (v19461 + v19453)
  t306 = (v19505 - v19495)
  t307 = (v19507 - v19517)
  t308 = (v19540 + v19532)
  t309 = (v19463 + v19600)
  t310 = (v19947 * v19949)
  t311 = (v19985 * v19983)
  t312 = (v19987 + v19951)
  t313 = (v20081 * v19949)
  t314 = (v20074 + v20085)
  t315 = (v19979 * v19945)
  t316 = (v20083 * v19983)
  t317 = (v20089 + v20097)
  t318 = (v20101 + v20097)
  t319 = (v19991 + v20123)
  t320 = (v20113 - v20123)
  t321 = (v20365 + v18625)
  t322 = (v20403 + v20395)
  t323 = (v20738 * v20736)
  t324 = (v20744 >> 0x20)
  t325 = (v20753 >> 0x3c)
  t326 = (v20746 >> (zext<64>(extract<7:0>(v20755)) & 0x3f))
  t327 = (v20762 ^ v20740)
  t328 = (v20769 * v20736)
  t329 = (v20776 ^ v20734)
  t330 = (v20787 * v20780)
  t331 = (v20793 ^ v20734)
  t332 = (v20795 ^ v20789)
  t333 = (v20809 * v20780)
  t334 = (v20815 ^ v20811)
  t335 = (v20824 * v20780)
  t336 = (v20830 - v20826)
  t337 = extract<63:56>(v2048)
  t338 = extract<55:48>(v2048)
  t339 = extract<47:40>(v2048)
  t340 = extract<39:32>(v2048)
  t341 = extract<31:24>(v2048)
  t342 = extract<23:16>(v2048)
  t343 = extract<15:8>(v2048)
  t344 = extract<63:56>(v2050)
  t345 = extract<55:48>(v2050)
  t346 = extract<47:40>(v2050)
  t347 = extract<39:32>(v2050)
  t348 = extract<31:24>(v2050)
  t349 = extract<23:16>(v2050)
  t350 = extract<15:8>(v2050)
  t351 = extract<63:56>(v2054)
  t352 = extract<55:48>(v2054)
  t353 = extract<47:40>(v2054)
  t354 = extract<39:32>(v2054)
  t355 = extract<31:24>(v2054)
  t356 = extract<23:16>(v2054)
  t357 = extract<15:8>(v2054)
  t358 = extract<63:56>(v2058)
  t359 = extract<55:48>(v2058)
  t360 = extract<47:40>(v2058)
  t361 = extract<39:32>(v2058)
  t362 = extract<31:24>(v2058)
  t363 = extract<23:16>(v2058)
  t364 = extract<15:8>(v2058)
  t365 = extract<63:56>(v2056)
  t366 = extract<55:48>(v2056)
  t367 = extract<47:40>(v2056)
  t368 = extract<39:32>(v2056)
  t369 = extract<31:24>(v2056)
  t370 = extract<23:16>(v2056)
  t371 = extract<15:8>(v2056)
  t372 = extract<63:56>(v2051)
  t373 = extract<55:48>(v2051)
  t374 = extract<47:40>(v2051)
  t375 = extract<39:32>(v2051)
  t376 = extract<31:24>(v2051)
  t377 = extract<23:16>(v2051)
  t378 = extract<15:8>(v2051)
  t379 = extract<63:56>(v2053)
  t380 = extract<55:48>(v2053)
  t381 = extract<47:40>(v2053)
  t382 = extract<39:32>(v2053)
  t383 = extract<31:24>(v2053)
  t384 = extract<23:16>(v2053)
  t385 = extract<15:8>(v2053)
  t386 = extract<63:56>(v2055)
  t387 = extract<55:48>(v2055)
  t388 = extract<47:40>(v2055)
  t389 = extract<39:32>(v2055)
  t390 = extract<31:24>(v2055)
  t391 = extract<23:16>(v2055)
  t392 = extract<15:8>(v2055)
  t393 = extract<63:56>(v2057)
  t394 = extract<55:48>(v2057)
  t395 = extract<47:40>(v2057)
  t396 = extract<39:32>(v2057)
  t397 = extract<31:24>(v2057)
  t398 = extract<23:16>(v2057)
  t399 = extract<15:8>(v2057)
  t400 = extract<63:56>(v2403)
  t401 = extract<55:48>(v2403)
  t402 = extract<47:40>(v2403)
  t403 = extract<39:32>(v2403)
  t404 = extract<31:24>(v2403)
  t405 = extract<23:16>(v2403)
  t406 = extract<15:8>(v2403)
  t407 = extract<63:56>(v2059)
  t408 = extract<55:48>(v2059)
  t409 = extract<47:40>(v2059)
  t410 = extract<39:32>(v2059)
  t411 = extract<31:24>(v2059)
  t412 = extract<23:16>(v2059)
  t413 = extract<15:8>(v2059)
  t414 = extract<63:56>(v2049)
  t415 = extract<55:48>(v2049)
  t416 = extract<47:40>(v2049)
  t417 = extract<39:32>(v2049)
  t418 = extract<31:24>(v2049)
  t419 = extract<23:16>(v2049)
  t420 = extract<15:8>(v2049)
  t421 = extract<63:56>(v3009)
  t422 = extract<55:48>(v3009)
  t423 = extract<47:40>(v3009)
  t424 = extract<39:32>(v3009)
  t425 = extract<31:24>(v3009)
  t426 = extract<23:16>(v3009)
  t427 = extract<15:8>(v3009)
  t428 = extract<63:56>(v3022)
  t429 = extract<55:48>(v3022)
  t430 = extract<47:40>(v3022)
  t431 = extract<39:32>(v3022)
  t432 = extract<31:24>(v3022)
  t433 = extract<23:16>(v3022)
  t434 = extract<15:8>(v3022)
  t435 = extract<63:56>(v3048)
  t436 = extract<55:48>(v3048)
  t437 = extract<47:40>(v3048)
  t438 = extract<39:32>(v3048)
  t439 = extract<31:24>(v3048)
  t440 = extract<23:16>(v3048)
  t441 = extract<15:8>(v3048)
  t442 = extract<63:56>(v3063)
  t443 = extract<55:48>(v3063)
  t444 = extract<47:40>(v3063)
  t445 = extract<39:32>(v3063)
  t446 = extract<31:24>(v3063)
  t447 = extract<23:16>(v3063)
  t448 = extract<15:8>(v3063)
  t449 = extract<63:56>(v3089)
  t450 = extract<55:48>(v3089)
  t451 = extract<47:40>(v3089)
  t452 = extract<39:32>(v3089)
  t453 = extract<31:24>(v3089)
  t454 = extract<23:16>(v3089)
  t455 = extract<15:8>(v3089)
  t456 = extract<63:56>(v3128)
  t457 = extract<55:48>(v3128)
  t458 = extract<47:40>(v3128)
  t459 = extract<39:32>(v3128)
  t460 = extract<31:24>(v3128)
  t461 = extract<23:16>(v3128)
  t462 = extract<15:8>(v3128)
  t463 = (v4445 - v4452)
  t464 = ((v4467 == 1) ? 0x1 : 0x0)
  t465 = (v4539 - v4546)
  t466 = (v4663 - v4670)
  t467 = extract<31:0>(v4707)
  t468 = ((v4692 == 1) ? 0x1 : 0x0)
  t469 = extract<63:56>(v4781)
  t470 = extract<55:48>(v4781)
  t471 = extract<47:40>(v4781)
  t472 = extract<39:32>(v4781)
  t473 = extract<31:24>(v4781)
  t474 = extract<23:16>(v4781)
  t475 = extract<15:8>(v4781)
  t476 = extract<63:56>(v5428)
  t477 = extract<55:48>(v5428)
  t478 = extract<47:40>(v5428)
  t479 = extract<39:32>(v5428)
  t480 = extract<31:24>(v5428)
  t481 = extract<23:16>(v5428)
  t482 = extract<15:8>(v5428)
  t483 = extract<63:56>(v5498)
  t484 = extract<55:48>(v5498)
  t485 = extract<47:40>(v5498)
  t486 = extract<39:32>(v5498)
  t487 = extract<31:24>(v5498)
  t488 = extract<23:16>(v5498)
  t489 = extract<15:8>(v5498)
  t490 = extract<63:56>(v5529)
  t491 = extract<55:48>(v5529)
  t492 = extract<47:40>(v5529)
  t493 = extract<39:32>(v5529)
  t494 = extract<31:24>(v5529)
  t495 = extract<23:16>(v5529)
  t496 = extract<15:8>(v5529)
  t497 = extract<63:56>(v5625)
  t498 = extract<55:48>(v5625)
  t499 = extract<47:40>(v5625)
  t500 = extract<39:32>(v5625)
  t501 = extract<31:24>(v5625)
  t502 = extract<23:16>(v5625)
  t503 = extract<15:8>(v5625)
  t504 = extract<63:56>(v5687)
  t505 = extract<55:48>(v5687)
  t506 = extract<47:40>(v5687)
  t507 = extract<39:32>(v5687)
  t508 = extract<31:24>(v5687)
  t509 = extract<23:16>(v5687)
  t510 = extract<15:8>(v5687)
  t511 = extract<63:56>(v5951)
  t512 = extract<55:48>(v5951)
  t513 = extract<47:40>(v5951)
  t514 = extract<39:32>(v5951)
  t515 = extract<31:24>(v5951)
  t516 = extract<23:16>(v5951)
  t517 = extract<15:8>(v5951)
  t518 = extract<63:56>(v6297)
  t519 = extract<55:48>(v6297)
  t520 = extract<47:40>(v6297)
  t521 = extract<39:32>(v6297)
  t522 = extract<31:24>(v6297)
  t523 = extract<23:16>(v6297)
  t524 = extract<15:8>(v6297)
  t525 = extract<63:56>(v6326)
  t526 = extract<55:48>(v6326)
  t527 = extract<47:40>(v6326)
  t528 = extract<39:32>(v6326)
  t529 = extract<31:24>(v6326)
  t530 = extract<23:16>(v6326)
  t531 = extract<15:8>(v6326)
  t532 = extract<63:56>(v6805)
  t533 = extract<55:48>(v6805)
  t534 = extract<47:40>(v6805)
  t535 = extract<39:32>(v6805)
  t536 = extract<31:24>(v6805)
  t537 = extract<23:16>(v6805)
  t538 = extract<15:8>(v6805)
  t539 = extract<63:56>(v6818)
  t540 = extract<55:48>(v6818)
  t541 = extract<47:40>(v6818)
  t542 = extract<39:32>(v6818)
  t543 = extract<31:24>(v6818)
  t544 = extract<23:16>(v6818)
  t545 = extract<15:8>(v6818)
  t546 = extract<63:56>(v6846)
  t547 = extract<55:48>(v6846)
  t548 = extract<47:40>(v6846)
  t549 = extract<39:32>(v6846)
  t550 = extract<31:24>(v6846)
  t551 = extract<23:16>(v6846)
  t552 = extract<15:8>(v6846)
  t553 = extract<63:56>(v6859)
  t554 = extract<55:48>(v6859)
  t555 = extract<47:40>(v6859)
  t556 = extract<39:32>(v6859)
  t557 = extract<31:24>(v6859)
  t558 = extract<23:16>(v6859)
  t559 = extract<15:8>(v6859)
  t560 = extract<63:56>(v6885)
  t561 = extract<55:48>(v6885)
  t562 = extract<47:40>(v6885)
  t563 = extract<39:32>(v6885)
  t564 = extract<31:24>(v6885)
  t565 = extract<23:16>(v6885)
  t566 = extract<15:8>(v6885)
  t567 = extract<63:56>(v6898)
  t568 = extract<55:48>(v6898)
  t569 = extract<47:40>(v6898)
  t570 = extract<39:32>(v6898)
  t571 = extract<31:24>(v6898)
  t572 = extract<23:16>(v6898)
  t573 = extract<15:8>(v6898)
  t574 = extract<63:56>(v6911)
  t575 = extract<55:48>(v6911)
  t576 = extract<47:40>(v6911)
  t577 = extract<39:32>(v6911)
  t578 = extract<31:24>(v6911)
  t579 = extract<23:16>(v6911)
  t580 = extract<15:8>(v6911)
  t581 = extract<31:0>(v11031)
  t582 = extract<31:0>(v11041)
  t583 = extract<31:0>(v11078)
  t584 = (v11189 & 0x7ff)
  t585 = (v11069 & 0x7ff)
  t586 = (v11069 & 0x339)
  t587 = (v11210 + v11210)
  t588 = -(v11218)
  t589 = extract<31:0>((v11092 + v11228))
  t590 = (v11236 + 0x739)
  t591 = extract<31:0>((v11092 + v11248))
  t592 = (v11250 & 0x7ff)
  t593 = (v11239 & 0x7ff)
  t594 = extract<31:0>(v11306)
  t595 = (v11308 >> 0xb)
  t596 = extract<63:56>(v11312)
  t597 = extract<55:48>(v11312)
  t598 = extract<47:40>(v11312)
  t599 = extract<39:32>(v11312)
  t600 = extract<31:24>(v11311)
  t601 = extract<23:16>(v11311)
  t602 = extract<15:8>(v11311)
  t603 = (v11311 & 0x7ff)
  t604 = extract<31:24>(v11334)
  t605 = extract<23:16>(v11334)
  t606 = extract<15:8>(v11334)
  t607 = (v11365 >> 0xa)
  t608 = extract<31:24>(v11368)
  t609 = extract<23:16>(v11368)
  t610 = extract<15:8>(v11368)
  t611 = (extract<15:0>(v11192) - extract<15:0>(v11200))
  t612 = (v11311 + extract<31:0>(v11405))
  t613 = (v11446 & 0x7ff)
  t614 = extract<31:24>(v11457)
  t615 = extract<23:16>(v11457)
  t616 = extract<15:8>(v11457)
  t617 = extract<31:24>(v11490)
  t618 = extract<23:16>(v11490)
  t619 = extract<15:8>(v11490)
  t620 = (v11263 - 0x739)
  t621 = (v11255 >> 0xa)
  t622 = extract<31:0>((v11525 + (v11480 * 0x2)))
  t623 = (v11446 + extract<31:0>(v11522))
  t624 = (v11532 & 0x4f)
  t625 = extract<31:24>(v11546)
  t626 = extract<23:16>(v11546)
  t627 = extract<15:8>(v11546)
  t628 = extract<7:0>(v11546)
  t629 = (extract<15:0>(v11271) - extract<15:0>(v11263))
  t630 = extract<31:0>((0x27 + (v11480 + v11522)))
  t631 = (v11578 - extract<31:0>(v11581))
  t632 = (v11585 - v11546)
  t633 = (v11594 << 0xb)
  t634 = (v11605 | v11271)
  t635 = extract<63:56>(v11614)
  t636 = extract<55:48>(v11614)
  t637 = extract<47:40>(v11614)
  t638 = extract<39:32>(v11614)
  t639 = extract<31:24>(v11613)
  t640 = extract<23:16>(v11613)
  t641 = extract<15:8>(v11613)
  t642 = extract<63:56>(v11306)
  t643 = extract<55:48>(v11306)
  t644 = extract<47:40>(v11306)
  t645 = extract<39:32>(v11306)
  t646 = extract<31:24>(v11306)
  t647 = extract<23:16>(v11306)
  t648 = extract<15:8>(v11306)
  t649 = (v11665 >> 0x16)
  t650 = extract<63:56>(v11669)
  t651 = extract<55:48>(v11669)
  t652 = extract<47:40>(v11669)
  t653 = extract<39:32>(v11669)
  t654 = extract<31:24>(v11668)
  t655 = extract<23:16>(v11668)
  t656 = extract<15:8>(v11668)
  t657 = (extract<31:0>(v11306) >> 0x15)
  t658 = extract<31:24>(v11701)
  t659 = extract<23:16>(v11701)
  t660 = extract<15:8>(v11701)
  t661 = extract<7:0>(v11701)
  t662 = (v11578 & 0x7ff)
  t663 = (v11594 & 0x7ff)
  t664 = (extract<15:0>(v11334) - extract<15:0>(v11457))
  t665 = extract<31:0>(v11405)
  t666 = (v11770 & 0x7ff)
  t667 = (extract<31:0>(v11787) & extract<31:0>(v11405))
  t668 = (v11789 | extract<31:0>(v11768))
  t669 = (v11797 + v11668)
  t670 = (extract<15:0>(v11735) - 0x27)
  t671 = (v11537 & 0x7ff)
  t672 = (extract<31:0>(v11847) & extract<31:0>(v11522))
  t673 = (v11849 | extract<31:0>(v11831))
  t674 = (v11805 & 0xa)
  t675 = extract<31:0>(v11581)
  t676 = (extract<31:0>(v11966) & extract<31:0>(v11581))
  t677 = (extract<15:0>(v11743) - extract<15:0>(v11735))
  t678 = (extract<31:0>(v12008) | v11968)
  t679 = extract<31:0>((v12011 + (v11941 * 0x2)))
  t680 = (v11805 + v11857)
  t681 = (v12021 - v12018)
  t682 = (v12030 << 0x16)
  t683 = extract<63:56>(v12040)
  t684 = extract<55:48>(v12040)
  t685 = extract<47:40>(v12040)
  t686 = extract<39:32>(v12040)
  t687 = extract<31:24>(v12039)
  t688 = extract<23:16>(v12039)
  t689 = extract<15:8>(v12039)
  t690 = (v11613 & 0x3fffff)
  t691 = extract<63:56>(v12063)
  t692 = extract<55:48>(v12063)
  t693 = extract<47:40>(v12063)
  t694 = extract<39:32>(v12063)
  t695 = extract<31:24>(v12062)
  t696 = extract<23:16>(v12062)
  t697 = extract<15:8>(v12062)
  t698 = extract<31:0>(v12732)
  t699 = (v12734 & 0x1)
  t700 = (v12960 + v12960)
  t701 = (v12734 + 0x401)
  t702 = (v12981 - v12968)
  t703 = (v12734 & 0x7ff)
  t704 = extract<31:24>(v13117)
  t705 = extract<23:16>(v13117)
  t706 = extract<15:8>(v13117)
  t707 = extract<63:56>(v13165)
  t708 = extract<55:48>(v13165)
  t709 = extract<47:40>(v13165)
  t710 = extract<39:32>(v13165)
  t711 = extract<31:24>(v13164)
  t712 = extract<23:16>(v13164)
  t713 = extract<15:8>(v13164)
  t714 = (v12981 & 0x7ff)
  t715 = extract<31:24>(v13183)
  t716 = extract<23:16>(v13183)
  t717 = extract<15:8>(v13183)
  t718 = extract<7:0>(v13183)
  t719 = (v12992 & 0x7ff)
  t720 = extract<31:24>(v13198)
  t721 = extract<23:16>(v13198)
  t722 = extract<15:8>(v13198)
  t723 = -(extract<15:0>(v13117))
  t724 = extract<31:0>(v13959)
  t725 = (v11311 + extract<31:0>(v13959))
  t726 = (v14335 & 0x7ff)
  t727 = extract<31:24>(v14364)
  t728 = extract<23:16>(v14364)
  t729 = extract<15:8>(v14364)
  t730 = (v13183 - 0x401)
  t731 = extract<63:56>(v14666)
  t732 = extract<55:48>(v14666)
  t733 = extract<47:40>(v14666)
  t734 = extract<39:32>(v14666)
  t735 = extract<31:24>(v14665)
  t736 = extract<23:16>(v14665)
  t737 = extract<15:8>(v14665)
  t738 = (extract<15:0>(v13198) - extract<15:0>(v13183))
  t739 = (((~(v14695) & ~(v14699)) == 1) ? 0x1 : 0x0)
  t740 = extract<31:0>(v14701)
  t741 = (v13164 >> 0xa)
  t742 = extract<31:0>((v14713 + (v14655 * 0x2)))
  t743 = (v14335 + extract<31:0>(v14434))
  t744 = extract<63:56>(v14724)
  t745 = extract<55:48>(v14724)
  t746 = extract<47:40>(v14724)
  t747 = extract<39:32>(v14724)
  t748 = extract<31:24>(v14723)
  t749 = extract<23:16>(v14723)
  t750 = extract<15:8>(v14723)
  t751 = (v14720 & 0x107)
  t752 = extract<31:24>(v14743)
  t753 = extract<23:16>(v14743)
  t754 = extract<15:8>(v14743)
  t755 = (v14723 + 0x483)
  t756 = (v14762 & 0x7ff)
  t757 = extract<31:24>(v14773)
  t758 = extract<23:16>(v14773)
  t759 = extract<15:8>(v14773)
  t760 = (v14762 - extract<31:0>(v14701))
  t761 = (v14788 - v14743)
  t762 = (0x7ff & v14797)
  t763 = extract<31:24>(v14806)
  t764 = extract<23:16>(v14806)
  t765 = extract<15:8>(v14806)
  t766 = (v14797 << 0xb)
  t767 = (v14821 | v13198)
  t768 = extract<63:56>(v14830)
  t769 = extract<55:48>(v14830)
  t770 = extract<47:40>(v14830)
  t771 = extract<39:32>(v14830)
  t772 = extract<31:24>(v14829)
  t773 = extract<23:16>(v14829)
  t774 = extract<15:8>(v14829)
  t775 = (v12039 + v12062)
  t776 = (v15721 + 0x2800000)
  t777 = -(extract<15:0>(v14364))
  t778 = (v11311 + v15938)
  t779 = (v15941 & 0x7ff)
  t780 = (extract<31:0>(v15964) & v15938)
  t781 = (v15966 | extract<31:0>(v15934))
  t782 = extract<31:24>(v15730)
  t783 = extract<23:16>(v15730)
  t784 = extract<15:8>(v15730)
  t785 = (v11668 + v15974)
  t786 = (v14773 - 0x483)
  t787 = (v14723 & 0x7ff)
  t788 = (extract<31:0>(v16403) & concat(v14441, v14442, v14443, v14444))
  t789 = (v16405 | extract<31:0>(v16387))
  t790 = (v14665 >> 0xa)
  t791 = extract<31:0>((v16688 + (v16679 * 0x2)))
  t792 = (v16695 & 0x16d)
  t793 = (extract<31:0>(v16726) & v16713)
  t794 = (extract<15:0>(v14806) - extract<15:0>(v14773))
  t795 = (extract<31:0>(v16753) | v16728)
  t796 = (v16755 + v16698)
  t797 = (v16339 + v16413)
  t798 = (v16772 - v16763)
  t799 = (v14829 & 0x3fffff)
  t800 = extract<63:56>(v16797)
  t801 = extract<55:48>(v16797)
  t802 = extract<47:40>(v16797)
  t803 = extract<39:32>(v16797)
  t804 = extract<31:24>(v16796)
  t805 = extract<23:16>(v16796)
  t806 = extract<15:8>(v16796)
  t807 = (v16781 << 0x16)
  t808 = extract<63:56>(v17150)
  t809 = extract<55:48>(v17150)
  t810 = extract<47:40>(v17150)
  t811 = extract<39:32>(v17150)
  t812 = extract<31:24>(v17149)
  t813 = extract<23:16>(v17149)
  t814 = extract<15:8>(v17149)
  t815 = (v18530 - v18537)
  t816 = extract<31:0>((0xffffffffad800000 + (v18549 + v18547)))
  t817 = extract<31:24>((0xffffffffad800000 + (v18549 + v18547)))
  t818 = extract<23:16>((0xffffffffad800000 + (v18549 + v18547)))
  t819 = extract<15:8>((0xffffffffad800000 + (v18549 + v18547)))
  t820 = extract<63:56>(v18625)
  t821 = extract<55:48>(v18625)
  t822 = extract<47:40>(v18625)
  t823 = extract<39:32>(v18625)
  t824 = extract<31:24>(v18625)
  t825 = extract<23:16>(v18625)
  t826 = extract<15:8>(v18625)
  t827 = extract<63:56>(v18909)
  t828 = extract<55:48>(v18909)
  t829 = extract<47:40>(v18909)
  t830 = extract<39:32>(v18909)
  t831 = extract<31:24>(v18909)
  t832 = extract<23:16>(v18909)
  t833 = extract<15:8>(v18909)
  t834 = (v19199 & 0x2813f39)
  t835 = (v19232 + v19232)
  t836 = (v19251 - v19249)
  t837 = (v19255 - v19251)
  t838 = (extract<31:0>(v19289) + zext<?>(v19310))
  t839 = (v19202 - v19222)
  t840 = (v19316 - (extract<31:0>(v19306) + zext<?>(v19327)))
  t841 = extract<63:56>(v19772)
  t842 = extract<55:48>(v19772)
  t843 = extract<47:40>(v19772)
  t844 = extract<39:32>(v19772)
  t845 = extract<31:24>(v19772)
  t846 = extract<23:16>(v19772)
  t847 = extract<15:8>(v19772)
  t848 = extract<63:56>(v19191)
  t849 = extract<55:48>(v19191)
  t850 = extract<47:40>(v19191)
  t851 = extract<39:32>(v19191)
  t852 = extract<31:24>(v19191)
  t853 = extract<23:16>(v19191)
  t854 = extract<15:8>(v19191)
  t855 = extract<63:56>(v19604)
  t856 = extract<55:48>(v19604)
  t857 = extract<47:40>(v19604)
  t858 = extract<39:32>(v19604)
  t859 = extract<31:24>(v19604)
  t860 = extract<23:16>(v19604)
  t861 = extract<15:8>(v19604)
  t862 = extract<63:56>(v20147)
  t863 = extract<55:48>(v20147)
  t864 = extract<47:40>(v20147)
  t865 = extract<39:32>(v20147)
  t866 = extract<31:24>(v20147)
  t867 = extract<23:16>(v20147)
  t868 = extract<15:8>(v20147)
  t869 = extract<63:56>(v20630)
  t870 = extract<55:48>(v20630)
  t871 = extract<47:40>(v20630)
  t872 = extract<39:32>(v20630)
  t873 = extract<31:24>(v20630)
  t874 = extract<23:16>(v20630)
  t875 = extract<15:8>(v20630)
  t876 = extract<63:56>(v20662)
  t877 = extract<55:48>(v20662)
  t878 = extract<47:40>(v20662)
  t879 = extract<39:32>(v20662)
  t880 = extract<31:24>(v20662)
  t881 = extract<23:16>(v20662)
  t882 = extract<15:8>(v20662)
  t883 = extract<63:56>(v20660)
  t884 = extract<55:48>(v20660)
  t885 = extract<47:40>(v20660)
  t886 = extract<39:32>(v20660)
  t887 = extract<31:24>(v20660)
  t888 = extract<23:16>(v20660)
  t889 = extract<15:8>(v20660)
  t890 = extract<7:0>(v20826)
  t891 = (0x2 * extract<7:0>(v20826))
  t892 = (0x3 * extract<7:0>(v20826))
  t893 = (0x4 * extract<7:0>(v20826))
  t894 = (0x5 * extract<7:0>(v20826))
  t895 = (0x6 * extract<7:0>(v20826))
  t896 = (0x7 * extract<7:0>(v20826))
  t897 = (0x8 * extract<7:0>(v20826))
  t898 = (0x9 * extract<7:0>(v20826))
  t899 = (0xa * extract<7:0>(v20826))
  t900 = (0xb * extract<7:0>(v20826))
  t901 = (0xc * extract<7:0>(v20826))
  t902 = (0xd * extract<7:0>(v20826))
  t903 = (0xe * extract<7:0>(v20826))
  t904 = (0xf * extract<7:0>(v20826))
  t905 = (0x10 * extract<7:0>(v20826))
  t906 = (0x11 * extract<7:0>(v20826))
  t907 = (0x12 * extract<7:0>(v20826))
  t908 = (0x13 * extract<7:0>(v20826))
  t909 = (0x14 * extract<7:0>(v20826))
  t910 = (0x15 * extract<7:0>(v20826))
  t911 = (0x16 * extract<7:0>(v20826))
  t912 = (0x17 * extract<7:0>(v20826))
  t913 = (0x18 * extract<7:0>(v20826))
  t914 = (0x19 * extract<7:0>(v20826))
  t915 = (0x1a * extract<7:0>(v20826))
  t916 = (0x1b * extract<7:0>(v20826))
  t917 = (0x1c * extract<7:0>(v20826))
  t918 = (0x1d * extract<7:0>(v20826))
  t919 = (0x1e * extract<7:0>(v20826))
  t920 = (0x1f * extract<7:0>(v20826))
  t921 = (0x20 * extract<7:0>(v20826))
  t922 = (0x21 * extract<7:0>(v20826))
  t923 = (0x22 * extract<7:0>(v20826))
  t924 = (0x23 * extract<7:0>(v20826))
  t925 = (0x24 * extract<7:0>(v20826))
  t926 = (0x25 * extract<7:0>(v20826))
  t927 = (0x26 * extract<7:0>(v20826))
  t928 = (0x27 * extract<7:0>(v20826))
  t929 = (0x28 * extract<7:0>(v20826))
  t930 = (0x29 * extract<7:0>(v20826))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141868476: mov rax, qword ptr [r12]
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
    rdi = v4013;

    // 0x14104b092: sub r10, rdi
    r10 = v4230;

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

    // 0x14104b123: sub rsi, r10
    rsi = v4414;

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
    rax = v4799;

    // 0x14104b24d: mov rdx, r9
    rdx = v4443;

    // 0x14104b254: sub rax, r9
    rax = v4814;

    // 0x14104b261: add r14, rax
    r14 = t48;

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

    // 0x14104b347: sub r13, rax
    r13 = v5091;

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

    // 0x14104b3e4: sub rdi, qword ptr [rbp - 0x48]
    rdi = v5279;

    // 0x14104b3e8: sub rdi, qword ptr [rbp - 0x50]
    rdi = v5286;

    // 0x14104b3ec: sub rdi, r14
    rdi = v5294;

    // 0x14104b3ef: sub rdi, r13
    rdi = v5302;

    // 0x14104b402: mov r14, r8
    r14 = v5228;

    // 0x14104b408: add rax, qword ptr [rbp - 0x40]
    rax = v2969;

    // 0x14104b40c: add rax, r13
    rax = v5339;

    // 0x14104b424: add r15, rcx
    r15 = v5357;

    // 0x14104b435: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3009;

    // 0x14104b43c: sub rax, rdx
    rax = t49;

    // 0x14104b449: add rcx, rax
    rcx = t50;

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
    rax = t51;

    // 0x14104b493: add rax, rcx
    rax = v5484;

    // 0x14104b4a5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3048;

    // 0x14104b4ac: imul rax, rcx
    rax = t52;

    // 0x14104b4b4: add rax, rcx
    rax = v5519;

    // 0x14104b4bf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4570;

    // 0x14104b4c3: or rcx, qword ptr [rbp - 0x108]
    rcx = t53;

    // 0x14104b4ca: mov rax, qword ptr [rbp - 0x88]
    rax = v4469;

    // 0x14104b4d1: or rax, rcx
    rax = t54;

    // 0x14104b4d4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4694;

    // 0x14104b4d8: or rcx, rax
    rcx = t55;

    // 0x14104b4db: or rcx, r14
    rcx = v5568;

    // 0x14104b4e8: imul rax, rcx
    rax = t56;

    // 0x14104b4f6: add rcx, rax
    rcx = t57;

    // 0x14104b513: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3063;

    // 0x14104b51a: imul rax, rcx
    rax = t58;

    // 0x14104b522: add rax, rcx
    rax = v5615;

    // 0x14104b52d: mov rax, qword ptr [rbp - 0x38]
    rax = v3076;

    // 0x14104b539: add r11, rax
    r11 = v5644;

    // 0x14104b544: mov rax, qword ptr [rbp - 0x30]
    rax = v3089;

    // 0x14104b548: sub r13, rax
    r13 = t59;

    // 0x14104b54f: add r13, rax
    r13 = v5673;

    // 0x14104b552: mov eax, dword ptr [rbp - 0x14]
    rax = t60;

    // 0x14104b555: and al, byte ptr [rbp - 1]
    rax = t61;

    // 0x14104b558: and al, byte ptr [rbp - 0x78]
    rax = t62;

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

    // 0x14104b5ed: adc rdx, rdi
    rdx = v5837;

    // 0x14104b600: add r8, r10
    r8 = v5774;

    // 0x14104b624: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3128;

    // 0x14104b62b: sub rax, rdx
    rax = t63;

    // 0x14104b638: add rcx, rax
    rcx = t64;

    // 0x14104b63f: add rcx, rdx
    rcx = v5927;

    // 0x14104b654: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4028;

    // 0x14104b669: add rcx, rax
    rcx = v5978;

    // 0x14104b66c: add rax, qword ptr [rbp - 0x90]
    rax = v4781;

    // 0x14104b673: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4426;

    // 0x14104b67e: sub rax, rcx
    rax = v5988;

    // 0x14104b68b: add rdx, rax
    rdx = t65;

    // 0x14104b69c: add rax, qword ptr [rbp - 0x40]
    rax = v2969;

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

    // 0x14104b6f7: sub rdx, rcx
    rdx = v6087;

    // 0x14104b704: add rsi, rdx
    rsi = v6113;

    // 0x14104b70f: sub rdx, rsi
    rdx = v6105;

    // 0x14104b71c: add rdi, rdx
    rdi = v6135;

    // 0x14104b723: sub rdx, rdi
    rdx = v6127;

    // 0x14104b730: add r8, rdx
    r8 = v6157;

    // 0x14104b737: sub rdx, r8
    rdx = v6149;

    // 0x14104b744: add r9, rdx
    r9 = v6179;

    // 0x14104b74c: sub rdx, r9
    rdx = v6171;

    // 0x14104b759: add r10, rdx
    r10 = v6201;

    // 0x14104b761: add rax, qword ptr [rbp - 0x138]
    rax = v3035;

    // 0x14104b768: add rax, rcx
    rax = v6215;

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

    // 0x142736ef9: mov rbp, rsp
    rbp = v6302;

    // 0x142736f03: mov r13, r12
    r13 = v5436;

    // 0x142736f06: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142736f15: mov r14, qword ptr [r12 + 0x198]
    r14 = v6058;

    // 0x142736f24: sub r15, rcx
    r15 = t66;

    // 0x142736f52: mov rbx, rcx
    rbx = v6398;

    // 0x142736f75: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v5598;

    // 0x142736f97: mov rdi, rsi
    rdi = v6443;

    // 0x142736f9a: xor rdi, rdx
    rdi = v6457;

    // 0x142736fa1: mov rcx, rdi
    rcx = v6468;

    // 0x142736fa8: mov r12, rdi
    r12 = v6468;

    // 0x142736fc3: mov rdi, rsi
    rdi = v6443;

    // 0x142736fc6: xor rdi, rdx
    rdi = v6508;

    // 0x142736fcd: mov rcx, rdi
    rcx = v6519;

    // 0x142736fd4: mov r8, rdi
    r8 = v6519;

    // 0x142736fdb: shr r8, cl
    r8 = v6534;

    // 0x142736fff: mov rdi, rsi
    rdi = v6443;

    // 0x142737002: xor rdi, rdx
    rdi = v6575;

    // 0x142737009: mov rcx, rdi
    rcx = v6586;

    // 0x142737010: mov r8, rdi
    r8 = v6586;

    // 0x142737041: imul r15, rax
    r15 = v6343;

    // 0x142737052: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x14273705d: sub rdx, rax
    rdx = t67;

    // 0x14273706f: or rcx, r9
    rcx = v6568;

    // 0x14273707f: mov r10, rsi
    r10 = v6443;

    // 0x142737082: xor r10, r9
    r10 = v6724;

    // 0x142737089: mov rcx, r10
    rcx = v6735;

    // 0x142737090: mov r11, r10
    r11 = v6735;

    // 0x1427370b1: mov rcx, qword ptr [r13]
    rcx = v5380;

    // 0x1427370bc: mov rcx, qword ptr [r13 + 8]
    rcx = v5428;

    // 0x1427370c7: mov rcx, qword ptr [r13 + 0x30]
    rcx = v5498;

    // 0x1427370d2: mov r10, qword ptr [r13 + 0xa8]
    r10 = v2315;

    // 0x1427370d9: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x1427370e7: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v5529;

    // 0x1427370f5: mov rcx, qword ptr [r13 + 0x100]
    rcx = v5625;

    // 0x142737103: mov rcx, qword ptr [r13 + 0x128]
    rcx = v5654;

    // 0x142737111: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x14273711f: mov rcx, qword ptr [r13 + 0x158]
    rcx = v5687;

    // 0x14273712d: mov rcx, qword ptr [r13 + 0x170]
    rcx = v5951;

    // 0x142737134: mov r12, r13
    r12 = v6324;

    // 0x14273713e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6326;

    // 0x142737149: mov r11, rsi
    r11 = v6443;

    // 0x142737156: lea rsi, [r8 + rdx]
    rsi = t68;

    // 0x14273715a: imul rsi, rcx
    rsi = v6952;

    // 0x14273715e: mov r9, rcx
    r9 = v6945;

    // 0x142737168: sub rcx, rax
    rcx = t69;

    // 0x14273716b: add r8, rcx
    r8 = t70;

    // 0x14273716e: sub r8, rsi
    r8 = t71;

    // 0x142737171: add rdi, rax
    rdi = t72;

    // 0x142737174: add rdi, rsi
    rdi = t73;

    // 0x142737177: mov rbx, qword ptr [rbp - 0x68]
    rbx = v6660;

    // 0x14273717b: imul r8, rbx
    r8 = v6978;

    // 0x14273717f: add rdi, r8
    rdi = t74;

    // 0x1427371ad: lea r8, [rdi + rdx]
    r8 = t75;

    // 0x1427371b1: imul r8, r9
    r8 = v7050;

    // 0x1427371b5: add rdi, rcx
    rdi = t76;

    // 0x1427371b8: sub rdi, r8
    rdi = t77;

    // 0x1427371bb: add rsi, rax
    rsi = t78;

    // 0x1427371be: add rsi, r8
    rsi = t79;

    // 0x1427371c1: imul rdi, rbx
    rdi = v7064;

    // 0x1427371c5: add rsi, rdi
    rsi = t80;

    // 0x1427371f6: lea r8, [rdi + rdx]
    r8 = t81;

    // 0x1427371fa: imul r8, r9
    r8 = v7134;

    // 0x1427371fe: add rdi, rcx
    rdi = t82;

    // 0x142737201: sub rdi, r8
    rdi = t83;

    // 0x142737204: add rsi, rax
    rsi = t84;

    // 0x142737207: add rsi, r8
    rsi = t85;

    // 0x14273720a: imul rdi, rbx
    rdi = v7148;

    // 0x14273720e: add rsi, rdi
    rsi = t86;

    // 0x14273723f: lea r8, [rdi + rdx]
    r8 = t87;

    // 0x142737243: imul r8, r9
    r8 = v7218;

    // 0x142737247: add rdi, rcx
    rdi = t88;

    // 0x14273724a: sub rdi, r8
    rdi = t89;

    // 0x14273724d: add rsi, rax
    rsi = t90;

    // 0x142737250: add rsi, r8
    rsi = t91;

    // 0x142737253: imul rdi, rbx
    rdi = v7232;

    // 0x142737257: add rsi, rdi
    rsi = t92;

    // 0x14273726e: mov rsi, r9
    rsi = v6958;

    // 0x142737271: imul rsi, rdx
    rsi = v6690;

    // 0x142737275: sub rcx, rsi
    rcx = t93;

    // 0x142737278: add rsi, rax
    rsi = t94;

    // 0x14273727b: imul rcx, rbx
    rcx = v7289;

    // 0x142737296: sub rdx, rcx
    rdx = t95;

    // 0x1427372a3: add rsi, rdx
    rsi = t96;

    // 0x1427372a6: sub rax, r10
    rax = t97;

    // 0x1427372a9: add rax, rcx
    rax = t98;

    // 0x1427372b9: sub rax, rcx
    rax = t99;

    // 0x1427372c6: add rdx, rax
    rdx = t100;

    // 0x1427372c9: imul rsi, r9
    rsi = v7341;

    // 0x1427372cd: add rdx, rsi
    rdx = t101;

    // 0x1427372d0: mov r13, qword ptr [rbp - 0x128]
    r13 = v6430;

    // 0x1427372d7: imul rdx, r13
    rdx = v7396;

    // 0x1427372e2: mov rax, rdi
    rax = v7410;

    // 0x1427372f2: sub rax, rdx
    rax = t102;

    // 0x1427372ff: add rsi, rax
    rsi = t103;

    // 0x14273730c: add rcx, rdx
    rcx = t104;

    // 0x14273730f: mov r15, qword ptr [rbp - 0x130]
    r15 = v6398;

    // 0x142737316: imul rsi, r15
    rsi = v7451;

    // 0x14273731a: add rcx, rsi
    rcx = t105;

    // 0x14273731d: mov r8, r11
    r8 = v6939;

    // 0x142737320: mov rax, r11
    rax = v6939;

    // 0x14273732d: mov rdx, r11
    rdx = v7512;

    // 0x142737330: sub rdx, r8
    rdx = v7514;

    // 0x142737333: imul rdx, r9
    rdx = v7516;

    // 0x14273734d: imul rdx, r13
    rdx = v7528;

    // 0x142737361: imul rax, r15
    rax = v7575;

    // 0x14273737b: mov rdi, rsi
    rdi = v7612;

    // 0x1427373b3: mov r10, r14
    r10 = v6339;

    // 0x1427373da: imul rsi, r15
    rsi = v7683;

    // 0x142737401: mov rax, r8
    rax = v7500;

    // 0x142737407: mov r15, rax
    r15 = v7750;

    // 0x14273740e: mov rdx, r8
    rdx = v7500;

    // 0x142737429: mov r13, rdx
    r13 = v7772;

    // 0x142737437: or rcx, rax
    rcx = v7792;

    // 0x14273743a: mov rdx, r11
    rdx = v7512;

    // 0x14273743d: mov rax, r11
    rax = v7512;

    // 0x14273744a: imul rax, r9
    rax = v7848;

    // 0x142737455: mov r11, rdi
    r11 = v7871;

    // 0x142737468: imul r11, rbx
    r11 = v7902;

    // 0x142737495: or r13, rax
    r13 = v7951;

    // 0x142737498: mov r11, qword ptr [rbp - 0x148]
    r11 = v7186;

    // 0x1427374a2: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v7102;

    // 0x1427374c7: imul rdx, r9
    rdx = v8050;

    // 0x1427374d5: imul rdi, rbx
    rdi = v8081;

    // 0x142737515: mov r13, r8
    r13 = v8188;

    // 0x14273752c: mov rbx, r8
    rbx = v8226;

    // 0x1427375c7: mov rax, qword ptr [rbp - 0x1a0]
    rax = v7102;

    // 0x1427375da: mov rcx, qword ptr [rbp - 0x148]
    rcx = v7186;

    // 0x14273761a: mov rax, qword ptr [rbp - 0xd0]
    rax = v7883;

    // 0x142737621: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7910;

    // 0x14273762e: mov rax, qword ptr [rbp - 0x80]
    rax = v8226;

    // 0x142737699: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7981;

    // 0x14273769d: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8058;

    // 0x1427376bd: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7500;

    // 0x1427376d9: mov rsi, qword ptr [rbp - 8]
    rsi = v7772;

    // 0x1427376ef: or rsi, rcx
    rsi = v8872;

    // 0x142737723: add rcx, rdx
    rcx = v8961;

    // 0x142737726: mov rax, qword ptr [rbp - 0x198]
    rax = v7270;

    // 0x14273773c: mov r11, rcx
    r11 = v8976;

    // 0x14273773f: mov rdi, rax
    rdi = v8984;

    // 0x142737759: imul rdx, qword ptr [rbp - 0x88]
    rdx = v9043;

    // 0x142737772: imul rax, qword ptr [rbp - 0x68]
    rax = v9076;

    // 0x14273777d: mov r9, rdi
    r9 = v9010;

    // 0x1427377c1: mov r15, r9
    r15 = v9101;

    // 0x1427377cb: mov r14, r9
    r14 = v9199;

    // 0x1427377db: mov r9, r11
    r9 = v9008;

    // 0x1427377ed: mov r11, rdx
    r11 = v9250;

    // 0x1427378a7: mov rax, qword ptr [rbp - 0x198]
    rax = v7270;

    // 0x1427378ba: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9008;

    // 0x1427378c1: mov rsi, rcx
    rsi = v9564;

    // 0x1427378d7: mov rax, rcx
    rax = v9564;

    // 0x1427378f4: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8089;

    // 0x1427378f8: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8819;

    // 0x142737902: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9199;

    // 0x14273793a: mov rax, qword ptr [rbp - 0xd0]
    rax = v9568;

    // 0x142737941: mov rdx, qword ptr [rbp - 0x230]
    rdx = v9546;

    // 0x14273798b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8927;

    // 0x14273798f: mov r8, qword ptr [rbp - 0x38]
    r8 = v9051;

    // 0x1427379cb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9084;

    // 0x1427379d2: mov rax, qword ptr [rbp - 0x118]
    rax = v7500;

    // 0x1427379ee: mov rcx, qword ptr [rbp - 8]
    rcx = v7772;

    // 0x1427379f9: or rcx, rax
    rcx = v10011;

    // 0x142737a0d: imul rdx, qword ptr [rbp - 0x88]
    rdx = v10063;

    // 0x142737a29: imul rax, qword ptr [rbp - 0x68]
    rax = v10096;

    // 0x142737a35: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7309;

    // 0x142737a47: mov r11, qword ptr [rbp - 0x30]
    r11 = v7018;

    // 0x142737aae: mov r13, rax
    r13 = v10289;

    // 0x142737adc: mov rdx, r13
    rdx = v10297;

    // 0x142737b5c: mov rax, qword ptr [rbp - 0x50]
    rax = v10147;

    // 0x142737c1f: mov rax, qword ptr [rbp - 0x20]
    rax = v10508;

    // 0x142737c2e: mov rax, qword ptr [rbp - 0x118]
    rax = v7500;

    // 0x142737c4a: mov rcx, qword ptr [rbp - 8]
    rcx = v7772;

    // 0x142737c55: or rcx, rax
    rcx = v10969;

    // 0x142737c58: mov rdi, rcx
    rdi = v11001;

    // 0x142737c79: mov rax, qword ptr [rbp - 0xa0]
    rax = v6326;

    // 0x142737c80: shr rax, 2
    rax = t106;

    // 0x142737c84: mov edx, eax
    rdx = t107;

    // 0x142737c86: imul rdx, rcx
    rdx = t108;

    // 0x142737c8a: mov rax, qword ptr [rbp - 0x190]
    rax = v7629;

    // 0x142737c93: mov rcx, rdx
    rcx = v11041;

    // 0x142737c9f: add edx, eax
    rdx = t109;

    // 0x142737ca1: mov r10, rcx
    r10 = v11049;

    // 0x142737ca4: mov r8, rax
    r8 = v11045;

    // 0x142737ca7: mov eax, edx
    rax = t109;

    // 0x142737ca9: sub edx, esi
    rdx = t109;

    // 0x142737cab: sub edx, esi
    rdx = t109;

    // 0x142737cbe: imul rsi, qword ptr [rbp - 0x88]
    rsi = v11113;

    // 0x142737cda: imul rcx, qword ptr [rbp - 0x68]
    rcx = v11146;

    // 0x142737ce9: mov r11, r8
    r11 = v11080;

    // 0x142737cf9: mov esi, r10d
    rsi = t110;

    // 0x142737cfc: and esi, ecx
    rsi = t111;

    // 0x142737cfe: and eax, ecx
    rax = t112;

    // 0x142737d00: mov ecx, edx
    rcx = t109;

    // 0x142737d02: and ecx, 0x339
    rcx = t113;

    // 0x142737d08: add ecx, ecx
    rcx = t114;

    // 0x142737d0a: neg ecx
    rcx = t115;

    // 0x142737d0c: lea r8d, [rdx + rcx]
    r8 = t116;

    // 0x142737d10: add r8d, 0x739
    r8 = t117;

    // 0x142737d1c: lea r15d, [rdx + rcx]
    r15 = t118;

    // 0x142737d25: and edx, ecx
    rdx = t119;

    // 0x142737d27: and r15d, ecx
    r15 = t120;

    // 0x142737d2a: and r8d, ecx
    r8 = t121;

    // 0x142737d45: mov rcx, r10
    rcx = v11078;

    // 0x142737d48: mov edi, ecx
    rdi = t122;

    // 0x142737d4a: shr edi, 0xb
    rdi = t123;

    // 0x142737d4d: mov ebx, edi
    rbx = t123;

    // 0x142737d4f: mov r10, rdi
    r10 = v11312;

    // 0x142737d59: and ebx, r13d
    rbx = t124;

    // 0x142737d6e: mov edi, ecx
    rdi = t125;

    // 0x142737d70: shr edi, 0xa
    rdi = t126;

    // 0x142737d81: seta r11b
    r11 = t127;

    // 0x142737d94: lea r12d, [r9 + r10]
    r12 = t123;

    // 0x142737d98: mov rdi, r9
    rdi = v11281;

    // 0x142737da2: add r12d, r11d
    r12 = t128;

    // 0x142737da5: mov eax, r12d
    rax = t128;

    // 0x142737da8: and eax, r13d
    rax = t129;

    // 0x142737db1: sub r12d, ebx
    r12 = t128;

    // 0x142737db4: sub r12d, esi
    r12 = t128;

    // 0x142737db7: mov eax, r12d
    rax = t128;

    // 0x142737dba: and eax, r13d
    rax = t130;

    // 0x142737dce: setb r9b
    r9 = t131;

    // 0x142737dd2: shr edx, 0xa
    rdx = t132;

    // 0x142737dd5: lea eax, [rdx + r12*2]
    rax = t133;

    // 0x142737dd9: mov r13d, r12d
    r13 = t128;

    // 0x142737ddc: add r13d, r9d
    r13 = t134;

    // 0x142737ddf: and eax, 0x4f
    rax = t135;

    // 0x142737de2: mov edx, eax
    rdx = t135;

    // 0x142737dee: lea eax, [r12 + r9 + 0x27]
    rax = t136;

    // 0x142737df3: seta r10b
    r10 = t137;

    // 0x142737df7: mov r12d, eax
    r12 = t136;

    // 0x142737dfa: sub eax, r10d
    rax = t138;

    // 0x142737dfd: sub eax, edx
    rax = t139;

    // 0x142737dff: mov r15d, eax
    r15 = t139;

    // 0x142737e02: shl eax, 0xb
    rax = t140;

    // 0x142737e05: or eax, r8d
    rax = t141;

    // 0x142737e0c: mov r8, qword ptr [rbp - 0x190]
    r8 = v7629;

    // 0x142737e27: mov esi, ecx
    rsi = t142;

    // 0x142737e29: shr esi, 0x16
    rsi = t143;

    // 0x142737e3e: shr ecx, 0x15
    rcx = t144;

    // 0x142737e4a: lea eax, [rdx + rsi]
    rax = t143;

    // 0x142737e4d: sub eax, r8d
    rax = t143;

    // 0x142737e55: and r12d, ecx
    r12 = t145;

    // 0x142737e58: and r15d, ecx
    r15 = t146;

    // 0x142737e5e: mov esi, dword ptr [rbp - 0x1b8]
    rsi = t129;

    // 0x142737e6b: seta r8b
    r8 = t147;

    // 0x142737e6f: lea ecx, [r11 + rdi]
    rcx = t148;

    // 0x142737e7b: sete dl
    rdx = t149;

    // 0x142737e7e: and edx, r11d
    rdx = t150;

    // 0x142737e81: or edx, r8d
    rdx = t151;

    // 0x142737e84: add edx, eax
    rdx = t152;

    // 0x142737e86: mov r8, rdx
    r8 = v11806;

    // 0x142737e90: setb al
    rax = t153;

    // 0x142737e9c: sete cl
    rcx = t154;

    // 0x142737e9f: and ecx, r9d
    rcx = t155;

    // 0x142737ea2: or ecx, eax
    rcx = t156;

    // 0x142737eca: sub r8d, esi
    r8 = t152;

    // 0x142737ecd: mov eax, r8d
    rax = t152;

    // 0x142737ed0: and eax, 0xa
    rax = t157;

    // 0x142737ed5: mov edi, r10d
    rdi = t158;

    // 0x142737ed8: add di, word ptr [rbp - 0xc]
    rdi = t159;

    // 0x142737edc: sete sil
    rsi = t160;

    // 0x142737ee0: and esi, r10d
    rsi = t161;

    // 0x142737ee9: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10043;

    // 0x142737ef0: mov r9, qword ptr [rbp - 0xb0]
    r9 = v10071;

    // 0x142737f02: seta dl
    rdx = t162;

    // 0x142737f05: or edx, esi
    rdx = t163;

    // 0x142737f07: lea eax, [rdx + rax*2]
    rax = t164;

    // 0x142737f0a: add r8d, ecx
    r8 = t165;

    // 0x142737f0d: sub r8d, eax
    r8 = t166;

    // 0x142737f10: shl r8d, 0x16
    r8 = t167;

    // 0x142737f20: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11614;

    // 0x142737f24: and ecx, eax
    rcx = t168;

    // 0x142737f34: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6339;

    // 0x142737f3e: mov rax, qword ptr [rbp - 0x118]
    rax = v7500;

    // 0x142737f5a: mov rcx, qword ptr [rbp - 8]
    rcx = v7772;

    // 0x142737f65: or rcx, rax
    rcx = v12104;

    // 0x142737f6f: mov rdx, r15
    rdx = v12143;

    // 0x142737f75: mov rsi, rcx
    rsi = v12136;

    // 0x142737f85: mov rcx, rax
    rcx = v12159;

    // 0x142737f88: mov rbx, qword ptr [rbp - 0x1c0]
    rbx = v6831;

    // 0x142737f95: mov r8, qword ptr [rbp - 0x88]
    r8 = v6958;

    // 0x142737f9c: imul rdx, r8
    rdx = v12147;

    // 0x142737fa3: mov r10, qword ptr [rbp - 0x128]
    r10 = v6430;

    // 0x142737faa: imul rcx, r10
    rcx = v12193;

    // 0x142737fce: mov r9, qword ptr [rbp - 0x130]
    r9 = v6398;

    // 0x142737fd5: imul rsi, r9
    rsi = v12234;

    // 0x142737fd9: mov r11, qword ptr [rbp - 0x228]
    r11 = v7414;

    // 0x142737ffa: add r12, rax
    r12 = v12290;

    // 0x14273801e: mov rsi, rdi
    rsi = v12083;

    // 0x142738021: mov rdi, qword ptr [rbp - 0x238]
    rdi = v6833;

    // 0x14273803b: imul rdx, r10
    rdx = v12361;

    // 0x14273804c: mov r10, rsi
    r10 = v12339;

    // 0x142738075: imul rsi, r9
    rsi = v12402;

    // 0x142738090: mov rcx, r15
    rcx = v12143;

    // 0x1427380ad: imul rcx, r8
    rcx = v12499;

    // 0x1427380bd: imul rax, qword ptr [rbp - 0x68]
    rax = v12519;

    // 0x1427380cc: mov rax, qword ptr [rbp - 0x198]
    rax = v7270;

    // 0x1427380dd: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10176;

    // 0x1427380f8: mov rdx, qword ptr [rbp - 0x190]
    rdx = v7629;

    // 0x142738118: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v7102;

    // 0x142738131: mov r15, qword ptr [rbp - 0x138]
    r15 = v9008;

    // 0x14273813d: mov r12, qword ptr [rbp - 0x188]
    r12 = v11306;

    // 0x142738144: add r10d, r12d
    r10 = t169;

    // 0x142738147: add r10d, edx
    r10 = t169;

    // 0x142738152: sub r10d, r9d
    r10 = t169;

    // 0x14273816a: sub r10d, eax
    r10 = t169;

    // 0x142738186: mov eax, r10d
    rax = t169;

    // 0x142738189: sub eax, r14d
    rax = t169;

    // 0x142738198: sub eax, r11d
    rax = t169;

    // 0x14273819b: mov r14d, eax
    r14 = t169;

    // 0x1427381ac: mov r9d, eax
    r9 = t169;

    // 0x1427381af: sub r14d, edx
    r14 = t169;

    // 0x1427381b2: mov eax, r14d
    rax = t169;

    // 0x1427381b5: and eax, 1
    rax = t170;

    // 0x1427381b8: add eax, eax
    rax = t171;

    // 0x1427381ba: mov edx, r14d
    rdx = t169;

    // 0x1427381c2: add r14d, ebx
    r14 = t172;

    // 0x1427381c5: mov ebx, r14d
    rbx = t172;

    // 0x1427381c8: sub r14d, eax
    r14 = t173;

    // 0x1427381cb: mov r11, qword ptr [rbp - 0xc0]
    r11 = v10297;

    // 0x1427381df: mov rsi, qword ptr [rbp - 8]
    rsi = v12637;

    // 0x1427381ec: mov r8, qword ptr [rbp - 0x18]
    r8 = v12777;

    // 0x142738217: and r9d, eax
    r9 = t174;

    // 0x142738232: and edx, eax
    rdx = t175;

    // 0x14273823b: and ebx, eax
    rbx = t176;

    // 0x142738243: and r14d, eax
    r14 = t177;

    // 0x14273824a: mov rax, qword ptr [rbp - 0x180]
    rax = v8188;

    // 0x14273825a: mov r15, qword ptr [rbp - 0x108]
    r15 = v10327;

    // 0x142738270: mov rdi, rdx
    rdi = v13256;

    // 0x142738292: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9290;

    // 0x14273829e: mov r13, qword ptr [rbp - 0x18]
    r13 = v13042;

    // 0x1427382ce: mov r8, rdx
    r8 = v13314;

    // 0x142738313: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v13069;

    // 0x14273834f: mov r9, rbx
    r9 = v13310;

    // 0x142738355: mov r15, r8
    r15 = v13401;

    // 0x142738393: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v13099;

    // 0x1427383b7: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v13069;

    // 0x1427383c1: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8226;

    // 0x1427383cb: mov r11, qword ptr [rbp - 0x158]
    r11 = v13256;

    // 0x1427383dd: mov r8, r9
    r8 = v13584;

    // 0x1427383eb: mov r15, r14
    r15 = v13364;

    // 0x1427383f5: mov r10, qword ptr [rbp - 0x98]
    r10 = v13426;

    // 0x142738401: mov rcx, qword ptr [rbp - 0x60]
    rcx = v13538;

    // 0x142738405: mov r14, r13
    r14 = v13621;

    // 0x142738447: mov rsi, qword ptr [rbp - 0x100]
    rsi = v13146;

    // 0x142738455: seta al
    rax = t178;

    // 0x14273846d: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v13099;

    // 0x142738477: mov rax, qword ptr [rbp - 0x18]
    rax = v13742;

    // 0x142738481: mov rbx, r11
    rbx = v13761;

    // 0x14273849b: mov r12, qword ptr [rbp - 0x28]
    r12 = v13401;

    // 0x1427384bd: mov r15, qword ptr [rbp - 0x168]
    r15 = v13718;

    // 0x1427384d6: mov r10, qword ptr [rbp - 0x220]
    r10 = v9250;

    // 0x1427384dd: mov rax, qword ptr [rbp - 0x178]
    rax = v11312;

    // 0x1427384e4: add eax, r10d
    rax = t123;

    // 0x1427384e7: add eax, ebx
    rax = t123;

    // 0x1427384e9: add eax, dword ptr [rbp - 0x18]
    rax = t123;

    // 0x14273850f: sub eax, r11d
    rax = t123;

    // 0x142738512: add eax, r9d
    rax = t123;

    // 0x142738515: sub eax, r8d
    rax = t123;

    // 0x142738518: sub eax, r12d
    rax = t123;

    // 0x14273851e: add eax, ebx
    rax = t123;

    // 0x142738520: mov rdx, qword ptr [rbp - 0x160]
    rdx = v13364;

    // 0x142738527: sub eax, edx
    rax = t123;

    // 0x142738529: sub eax, dword ptr [rbp - 0x98]
    rax = t123;

    // 0x14273852f: add eax, edi
    rax = t123;

    // 0x142738534: mov rcx, qword ptr [rbp - 0x60]
    rcx = v13538;

    // 0x142738538: sub eax, ecx
    rax = t123;

    // 0x14273853a: sub eax, dword ptr [rbp - 0xf0]
    rax = t123;

    // 0x142738547: add eax, r13d
    rax = t123;

    // 0x14273854a: sub eax, r15d
    rax = t123;

    // 0x14273854d: sub eax, dword ptr [rbp - 0xe8]
    rax = t123;

    // 0x142738553: add eax, dword ptr [rbp - 0x120]
    rax = t179;

    // 0x142738560: sub eax, r8d
    rax = t179;

    // 0x142738563: sub eax, r14d
    rax = t179;

    // 0x142738566: mov edi, eax
    rdi = t179;

    // 0x142738568: and edi, esi
    rdi = t180;

    // 0x142738570: mov esi, dword ptr [rbp - 0xb0]
    rsi = t174;

    // 0x142738588: sub eax, r9d
    rax = t179;

    // 0x14273858e: mov esi, dword ptr [rbp - 0x1d8]
    rsi = t176;

    // 0x14273859b: setb r9b
    r9 = t181;

    // 0x14273859f: mov rdi, r9
    rdi = v14432;

    // 0x1427385b7: mov r11, qword ptr [rbp - 0x258]
    r11 = v13795;

    // 0x1427385ec: mov rcx, qword ptr [rbp - 0x100]
    rcx = v13146;

    // 0x142738632: sub eax, edx
    rax = t179;

    // 0x142738634: mov edx, eax
    rdx = t179;

    // 0x142738636: and edx, ecx
    rdx = t182;

    // 0x142738641: mov ebx, dword ptr [rbp - 0x40]
    rbx = t177;

    // 0x142738647: seta dl
    rdx = t183;

    // 0x14273864d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v13165;

    // 0x142738654: shr esi, 0xa
    rsi = t184;

    // 0x142738657: lea esi, [rsi + rax*2]
    rsi = t185;

    // 0x14273865a: add eax, edi
    rax = t186;

    // 0x142738663: and esi, 0x107
    rsi = t187;

    // 0x142738669: mov edi, esi
    rdi = t187;

    // 0x142738676: add eax, esi
    rax = t188;

    // 0x142738678: mov esi, eax
    rsi = t188;

    // 0x14273867a: and esi, ecx
    rsi = t189;

    // 0x142738682: sub eax, edx
    rax = t190;

    // 0x142738684: sub eax, edi
    rax = t191;

    // 0x142738686: and ecx, eax
    rcx = t192;

    // 0x14273868e: shl eax, 0xb
    rax = t193;

    // 0x142738691: or eax, ebx
    rax = t194;

    // 0x142738697: mov rax, qword ptr [rbp - 0xd8]
    rax = v8507;

    // 0x14273869e: mov rdi, qword ptr [rbp - 0x230]
    rdi = v9546;

    // 0x1427386ad: mov rcx, qword ptr [rbp - 0x140]
    rcx = v8485;

    // 0x1427386e1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10939;

    // 0x1427386e5: mov rdx, qword ptr [rbp - 0x2a0]
    rdx = v10917;

    // 0x1427386f4: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v10385;

    // 0x1427386fb: mov rsi, qword ptr [rbp - 0x158]
    rsi = v13256;

    // 0x142738735: mov r8, qword ptr [rbp - 0x270]
    r8 = v13477;

    // 0x142738743: mov rsi, qword ptr [rbp - 0x2e0]
    rsi = v10104;

    // 0x14273874a: mov r9, qword ptr [rbp - 0x288]
    r9 = v11995;

    // 0x142738772: mov rsi, qword ptr [rbp - 0x278]
    rsi = v13405;

    // 0x142738793: mov r9, qword ptr [rbp - 0x260]
    r9 = v13659;

    // 0x1427387a8: mov rcx, qword ptr [rbp - 0x180]
    rcx = v8188;

    // 0x1427387ec: mov rcx, r8
    rcx = v15031;

    // 0x1427387f2: mov rax, qword ptr [rbp - 0x2c8]
    rax = v10698;

    // 0x142738821: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8226;

    // 0x14273883d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v13924;

    // 0x142738853: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v11008;

    // 0x14273885a: mov rdx, qword ptr [rbp - 0x2b0]
    rdx = v11121;

    // 0x142738895: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10542;

    // 0x1427388a9: mov rax, qword ptr [rbp - 0x170]
    rax = v11636;

    // 0x1427388b2: mov r8, qword ptr [rbp - 0x50]
    r8 = v10580;

    // 0x1427388b9: mov r12, qword ptr [rbp - 0x48]
    r12 = v10680;

    // 0x1427388f6: mov rdx, qword ptr [rbp - 0x220]
    rdx = v9250;

    // 0x142738914: mov r13, qword ptr [rbp - 0x268]
    r13 = v14201;

    // 0x142738937: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12063;

    // 0x14273893b: mov rdi, qword ptr [rbp - 0x290]
    rdi = v12040;

    // 0x142738942: add edi, edx
    rdi = t195;

    // 0x142738944: add edi, 0x2800000
    rdi = t196;

    // 0x142738964: mov rax, qword ptr [rbp - 0x30]
    rax = v15482;

    // 0x142738971: mov r8, qword ptr [rbp - 0xc0]
    r8 = v13924;

    // 0x14273897f: mov r14, r12
    r14 = v15528;

    // 0x1427389bc: mov r15, qword ptr [rbp - 0xb0]
    r15 = v14637;

    // 0x1427389c8: seta r8b
    r8 = t197;

    // 0x1427389cc: mov rcx, qword ptr [rbp - 0x178]
    rcx = v11312;

    // 0x1427389d3: mov ebx, dword ptr [rbp - 0x120]
    rbx = t198;

    // 0x1427389d9: add ecx, ebx
    rcx = t199;

    // 0x1427389e3: sete al
    rax = t200;

    // 0x1427389e6: and eax, ebx
    rax = t201;

    // 0x1427389e8: or eax, r8d
    rax = t202;

    // 0x1427389f6: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v11154;

    // 0x1427389fd: mov r9, qword ptr [rbp - 0x108]
    r9 = v15385;

    // 0x142738a23: mov r8, r13
    r8 = v15672;

    // 0x142738a2a: mov r9, qword ptr [rbp - 0xd8]
    r9 = v14897;

    // 0x142738a85: mov r8, qword ptr [rbp - 0xa0]
    r8 = v11669;

    // 0x142738a8c: mov r12, qword ptr [rbp - 0xd0]
    r12 = v9568;

    // 0x142738a93: add r8d, r12d
    r8 = t143;

    // 0x142738a96: add r8d, r9d
    r8 = t143;

    // 0x142738a99: add r8d, dword ptr [rbp - 0x48]
    r8 = t143;

    // 0x142738a9d: add r8d, dword ptr [rbp - 0x20]
    r8 = t143;

    // 0x142738aa1: sub r8d, r13d
    r8 = t143;

    // 0x142738aa4: add r8d, r15d
    r8 = t143;

    // 0x142738aa7: sub r8d, edx
    r8 = t143;

    // 0x142738aaa: sub r8d, r11d
    r8 = t143;

    // 0x142738aad: add r8d, dword ptr [rbp - 0x40]
    r8 = t143;

    // 0x142738ab1: sub r8d, dword ptr [rbp - 8]
    r8 = t143;

    // 0x142738ab5: sub r8d, ecx
    r8 = t143;

    // 0x142738ab8: add r8d, esi
    r8 = t143;

    // 0x142738abd: sub r8d, ebx
    r8 = t143;

    // 0x142738ac6: sub r8d, edx
    r8 = t143;

    // 0x142738acc: add r8d, esi
    r8 = t143;

    // 0x142738acf: sub r8d, r14d
    r8 = t143;

    // 0x142738ad5: sub r8d, r10d
    r8 = t143;

    // 0x142738ad8: add r8d, eax
    r8 = t203;

    // 0x142738adf: sub r8d, r10d
    r8 = t203;

    // 0x142738ae2: sub r8d, edi
    r8 = t203;

    // 0x142738ae8: mov rdi, r8
    rdi = v16358;

    // 0x142738af9: setb r8b
    r8 = t204;

    // 0x142738b09: sete al
    rax = t205;

    // 0x142738b0c: and eax, dword ptr [rbp - 0x280]
    rax = t206;

    // 0x142738b12: or eax, r8d
    rax = t207;

    // 0x142738b18: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v14666;

    // 0x142738b32: mov r13, qword ptr [rbp - 0x2a8]
    r13 = v12302;

    // 0x142738b39: mov r12, qword ptr [rbp - 0x298]
    r12 = v12440;

    // 0x142738b6c: sub edi, r11d
    rdi = t203;

    // 0x142738b6f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v14897;

    // 0x142738bc1: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v14637;

    // 0x142738bd5: sub edi, ecx
    rdi = t203;

    // 0x142738bd7: shr r15d, 0xa
    r15 = t208;

    // 0x142738bdb: lea ecx, [r15 + rdi*2]
    rcx = t209;

    // 0x142738bdf: and ecx, 0x16d
    rcx = t210;

    // 0x142738be7: mov esi, dword ptr [rbp - 0xc]
    rsi = t211;

    // 0x142738bea: mov ebx, dword ptr [rbp - 0xf0]
    rbx = t187;

    // 0x142738bf0: add bx, si
    rbx = t212;

    // 0x142738bf3: sete dl
    rdx = t213;

    // 0x142738bf6: and edx, esi
    rdx = t214;

    // 0x142738bfa: mov ebx, dword ptr [rbp - 0x100]
    rbx = t192;

    // 0x142738c07: seta sil
    rsi = t215;

    // 0x142738c0b: or esi, edx
    rsi = t216;

    // 0x142738c0d: add esi, ecx
    rsi = t217;

    // 0x142738c0f: add edi, eax
    rdi = t218;

    // 0x142738c11: sub edi, esi
    rdi = t219;

    // 0x142738c13: mov r14, rdi
    r14 = v16782;

    // 0x142738c1b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14830;

    // 0x142738c1f: and ecx, eax
    rcx = t220;

    // 0x142738c2f: mov r9, qword ptr [rbp - 0x110]
    r9 = v6339;

    // 0x142738c46: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v12470;

    // 0x142738c57: mov r10, qword ptr [rbp - 0x88]
    r10 = v6958;

    // 0x142738c5e: imul rcx, r10
    rcx = v16838;

    // 0x142738c65: imul rax, qword ptr [rbp - 0x68]
    rax = v16860;

    // 0x142738c88: mov r8, qword ptr [rbp - 0x118]
    r8 = v7500;

    // 0x142738c8f: mov rsi, r8
    rsi = v16909;

    // 0x142738c92: xor rsi, rdx
    rsi = v16907;

    // 0x142738c99: mov rcx, rsi
    rcx = v16920;

    // 0x142738ca0: mov rax, rsi
    rax = v16920;

    // 0x142738cb7: mov rdi, r8
    rdi = v16909;

    // 0x142738cba: mov rbx, r8
    rbx = v16909;

    // 0x142738cbd: xor rdi, rsi
    rdi = v16956;

    // 0x142738cc4: mov rcx, rdi
    rcx = v16969;

    // 0x142738ccb: mov r8, rdi
    r8 = v16969;

    // 0x142738cd2: shr r8, cl
    r8 = v16984;

    // 0x142738ce0: mov r11, r8
    r11 = v17009;

    // 0x142738ced: mov rsi, rbx
    rsi = v16960;

    // 0x142738cf0: xor rsi, rdx
    rsi = v17015;

    // 0x142738cf7: mov rcx, rsi
    rcx = v17026;

    // 0x142738cfe: mov rdi, rsi
    rdi = v17026;

    // 0x142738d29: mov rdi, rbx
    rdi = v16960;

    // 0x142738d2c: xor rdi, rsi
    rdi = v17082;

    // 0x142738d33: mov rcx, rdi
    rcx = v17093;

    // 0x142738d3a: mov r8, rdi
    r8 = v17093;

    // 0x142738d5b: shl r14d, 0x16
    r14 = t221;

    // 0x142738d69: mov r12, r9
    r12 = v16817;

    // 0x142738da5: mov rdi, rbx
    rdi = v16960;

    // 0x142738da8: xor rdi, rdx
    rdi = v17238;

    // 0x142738daf: mov rcx, rdi
    rcx = v17249;

    // 0x142738db6: mov r8, rdi
    r8 = v17249;

    // 0x142738de1: mov r11, rax
    r11 = v17310;

    // 0x142738df2: mov r9, qword ptr [rbp - 0x148]
    r9 = v7186;

    // 0x142738df9: mov rax, r9
    rax = v17332;

    // 0x142738dfc: xor rax, rsi
    rax = v17330;

    // 0x142738e03: mov rcx, rax
    rcx = v17343;

    // 0x142738e0a: mov rdx, rax
    rdx = v17343;

    // 0x142738e21: mov r8, r9
    r8 = v17332;

    // 0x142738e24: xor r8, rdi
    r8 = v17379;

    // 0x142738e2b: mov rcx, r8
    rcx = v17390;

    // 0x142738e32: mov rax, r8
    rax = v17390;

    // 0x142738e54: mov rdi, r9
    rdi = v17332;

    // 0x142738e57: xor rdi, rsi
    rdi = v17441;

    // 0x142738e5e: mov rcx, rdi
    rcx = v17452;

    // 0x142738e65: mov r8, rdi
    r8 = v17452;

    // 0x142738ea0: mov rdi, r9
    rdi = v17332;

    // 0x142738ea3: xor rdi, rsi
    rdi = v17524;

    // 0x142738eaa: mov rcx, rdi
    rcx = v17535;

    // 0x142738eb1: mov r8, rdi
    r8 = v17535;

    // 0x142738ee1: mov rax, qword ptr [rbp - 0x128]
    rax = v6430;

    // 0x142738eea: mov rsi, rcx
    rsi = v17608;

    // 0x142738ef1: mov r9, r10
    r9 = v16854;

    // 0x142738f08: mov rdx, rbx
    rdx = v16960;

    // 0x142738f0b: xor rdx, rax
    rdx = v17648;

    // 0x142738f12: mov rcx, rdx
    rcx = v17659;

    // 0x142738f19: mov rdi, rdx
    rdi = v17659;

    // 0x142738f42: sub rax, r13
    rax = v17717;

    // 0x142738f45: imul rax, rsi
    rax = v17719;

    // 0x142738f4d: lea r14, [rax + r13]
    r14 = v17727;

    // 0x142738f51: mov rax, rdi
    rax = v17699;

    // 0x142738f61: mov rdi, rbx
    rdi = v16960;

    // 0x142738f64: xor rdi, rsi
    rdi = v17754;

    // 0x142738f6b: mov rcx, rdi
    rcx = v17765;

    // 0x142738f72: mov rdx, rdi
    rdx = v17765;

    // 0x142738f9a: mov rdi, rbx
    rdi = v16960;

    // 0x142738f9d: xor rdi, rsi
    rdi = v17815;

    // 0x142738fa4: mov rcx, rdi
    rcx = v17826;

    // 0x142738fab: mov rax, rdi
    rax = v17826;

    // 0x142738fc9: mov rdi, rbx
    rdi = v16960;

    // 0x142738fcc: xor rdi, rsi
    rdi = v17873;

    // 0x142738fd3: mov rcx, rdi
    rcx = v17884;

    // 0x142738fda: mov r8, rdi
    r8 = v17884;

    // 0x14273900c: mov rsi, qword ptr [rbp - 0x130]
    rsi = v6398;

    // 0x14273901c: add r14, r15
    r14 = v17742;

    // 0x14273902c: imul r11, rdi
    r11 = v17985;

    // 0x142739043: mov rdi, rbx
    rdi = v16960;

    // 0x142739046: mov r9, rbx
    r9 = v16960;

    // 0x142739049: xor rdi, rsi
    rdi = v18013;

    // 0x142739050: mov rcx, rdi
    rcx = v18026;

    // 0x142739057: mov rbx, rdi
    rbx = v18026;

    // 0x14273907e: mov r8, rsi
    r8 = v18090;

    // 0x14273908b: mov rdi, r9
    rdi = v18017;

    // 0x14273908e: xor rdi, rsi
    rdi = v18094;

    // 0x142739095: mov rcx, rdi
    rcx = v18105;

    // 0x14273909c: mov rbx, rdi
    rbx = v18105;

    // 0x1427390c1: mov rsi, rbx
    rsi = v18165;

    // 0x1427390d4: mov rax, qword ptr [rbp - 0x248]
    rax = v6911;

    // 0x1427390db: mov r12, rax
    r12 = v18203;

    // 0x1427390de: xor r12, rdx
    r12 = t222;

    // 0x1427390e1: imul r12, rdx
    r12 = t223;

    // 0x1427390e5: mov rcx, r12
    rcx = v18214;

    // 0x1427390e8: shr rcx, 0x3c
    rcx = t224;

    // 0x1427390ec: mov rdi, r12
    rdi = v18214;

    // 0x1427390ef: shr rdi, 0x20
    rdi = t225;

    // 0x1427390f3: shr rdi, cl
    rdi = t226;

    // 0x142739107: lea rcx, [r11 + r9]
    rcx = v17993;

    // 0x14273911f: xor rdi, r12
    rdi = t227;

    // 0x142739122: imul rdi, rdx
    rdi = t228;

    // 0x142739130: mov rdx, rax
    rdx = v18203;

    // 0x142739133: mov r8, rax
    r8 = v18203;

    // 0x142739136: xor rdx, r12
    rdx = t229;

    // 0x142739139: imul rdx, r12
    rdx = t230;

    // 0x14273913d: mov rcx, rdx
    rcx = v18312;

    // 0x142739140: shr rcx, 0x3c
    rcx = t231;

    // 0x142739144: mov rax, rdx
    rax = v18312;

    // 0x142739147: shr rax, 0x20
    rax = t232;

    // 0x14273914b: shr rax, cl
    rax = t233;

    // 0x14273914e: xor rax, rdx
    rax = t234;

    // 0x142739151: imul rax, r12
    rax = t235;

    // 0x142739155: xor rax, rdi
    rax = t236;

    // 0x142739162: mov rdx, r8
    rdx = v18303;

    // 0x142739165: xor rdx, rsi
    rdx = t237;

    // 0x142739168: imul rdx, rsi
    rdx = t238;

    // 0x14273916c: mov rcx, rdx
    rcx = v18370;

    // 0x14273916f: shr rcx, 0x3c
    rcx = t239;

    // 0x142739173: mov r12, rdx
    r12 = v18370;

    // 0x142739176: shr r12, 0x20
    r12 = t240;

    // 0x14273917a: shr r12, cl
    r12 = t241;

    // 0x142739187: xor rcx, rax
    rcx = t242;

    // 0x14273918a: xor r12, rdx
    r12 = t243;

    // 0x14273918d: imul r12, rsi
    r12 = t244;

    // 0x142739191: xor r12, rdi
    r12 = t245;

    // 0x14273919e: xor rax, r12
    rax = t246;

    // 0x1427391a1: mov rdx, qword ptr [rbp - 0x110]
    rdx = v6339;

    // 0x1427391a8: mov rbx, qword ptr [rbp - 0x240]
    rbx = v7612;

    // 0x1427391bf: or rax, rcx
    rax = t247;

    // 0x1427391c2: sete al
    rax = t248;

    // 0x1427391cf: mov rsi, r8
    rsi = v18303;

    // 0x1427391d2: xor rsi, rdx
    rsi = t249;

    // 0x1427391d5: imul rsi, rdx
    rsi = t250;

    // 0x1427391d9: mov rcx, rsi
    rcx = v18483;

    // 0x1427391dc: shr rcx, 0x3c
    rcx = t251;

    // 0x1427391e0: mov r12, rsi
    r12 = v18483;

    // 0x1427391e3: shr r12, 0x20
    r12 = t252;

    // 0x1427391e7: shr r12, cl
    r12 = t253;

    // 0x1427391ea: and al, bl
    rax = t254;

    // 0x1427391ec: xor r12, rsi
    r12 = t255;

    // 0x1427391ef: imul r12, rdx
    r12 = t256;

    // 0x1427391f3: xor r12, rdi
    r12 = t257;

    // 0x142739203: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16797;

    // 0x142739207: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v17150;

    // 0x14273920e: lea ecx, [rdx + rcx - 0x52800000]
    rcx = t258;

    // 0x142739220: sete cl
    rcx = t259;

    // 0x142739228: mov rsi, rcx
    rsi = v18567;

    // 0x142739235: xor r8, rax
    r8 = t260;

    // 0x142739238: imul r8, rax
    r8 = t261;

    // 0x14273923c: mov rcx, r8
    rcx = v18585;

    // 0x14273923f: shr rcx, 0x3c
    rcx = t262;

    // 0x142739243: mov rbx, r8
    rbx = v18585;

    // 0x142739246: shr rbx, 0x20
    rbx = t263;

    // 0x14273924a: shr rbx, cl
    rbx = t264;

    // 0x14273924d: xor rbx, r8
    rbx = t265;

    // 0x142739250: imul rbx, rax
    rbx = t266;

    // 0x142739254: xor rbx, rdi
    rbx = t267;

    // 0x14273925b: mov rax, rbx
    rax = v18625;

    // 0x14273925e: sub rax, r14
    rax = t268;

    // 0x142739261: sub rax, r11
    rax = t269;

    // 0x142739264: sub rax, r9
    rax = v18653;

    // 0x142739267: sub rax, r10
    rax = v18661;

    // 0x142739274: add rcx, rax
    rcx = t270;

    // 0x142739277: add r13, qword ptr [rbp - 0x250]
    r13 = v6792;

    // 0x142739282: add r13, r15
    r13 = v18695;

    // 0x142739289: add r13, r10
    r13 = v18711;

    // 0x1427392a4: add rax, rcx
    rax = v18729;

    // 0x1427392ab: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v6805;

    // 0x1427392b2: mov r13, qword ptr [rbp - 0x190]
    r13 = v7629;

    // 0x1427392b9: sub rcx, r13
    rcx = v18771;

    // 0x1427392bc: mov r15, qword ptr [rbp - 0x68]
    r15 = v17608;

    // 0x1427392c0: mov rax, r15
    rax = v18783;

    // 0x1427392c3: mov r9, qword ptr [rbp - 0x88]
    r9 = v17630;

    // 0x1427392d1: imul rax, rcx
    rax = v18775;

    // 0x1427392d5: mov rdx, qword ptr [rbp - 0x318]
    rdx = v6898;

    // 0x1427392dc: sub rdx, r13
    rdx = v18811;

    // 0x1427392df: sub rdx, rax
    rdx = t271;

    // 0x1427392e2: sub rcx, rax
    rcx = t272;

    // 0x1427392e5: add rax, r13
    rax = v18807;

    // 0x1427392e8: mov r12, qword ptr [rbp - 0x50]
    r12 = v17957;

    // 0x1427392ec: imul rdx, r12
    rdx = v18821;

    // 0x1427392f0: add rax, rdx
    rax = t273;

    // 0x1427392f3: sub rcx, rdx
    rcx = t274;

    // 0x1427392f6: mov r14, rsi
    r14 = v18574;

    // 0x1427392f9: or r14, qword ptr [rbp - 0xd8]
    r14 = v18446;

    // 0x142739304: or r14, qword ptr [rbp - 0x30]
    r14 = v18136;

    // 0x142739310: add rcx, rax
    rcx = v18851;

    // 0x142739320: mov r11, qword ptr [rbp - 0x198]
    r11 = v7270;

    // 0x142739327: add rax, r11
    rax = v18930;

    // 0x14273932a: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v8988;

    // 0x142739331: add rcx, rcx
    rcx = v18940;

    // 0x142739334: mov rdx, rax
    rdx = v18932;

    // 0x142739337: sub rdx, rcx
    rdx = v18950;

    // 0x142739349: lea r8, [rdx + rdi]
    r8 = v18977;

    // 0x14273934d: mov rcx, r8
    rcx = v18979;

    // 0x142739350: sub rcx, rsi
    rcx = v18981;

    // 0x14273936f: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v12547;

    // 0x142739376: mov ebx, dword ptr [rbp - 0xa0]
    rbx = t258;

    // 0x142739395: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v16888;

    // 0x1427393b3: or rcx, rsi
    rcx = v19092;

    // 0x1427393c4: mov rax, qword ptr [rbp - 0x320]
    rax = v6885;

    // 0x1427393cb: sub rcx, rax
    rcx = t275;

    // 0x1427393ce: imul rcx, r15
    rcx = v19114;

    // 0x1427393d2: add rcx, rax
    rcx = t276;

    // 0x1427393d5: mov rax, qword ptr [rbp - 0x328]
    rax = v6818;

    // 0x1427393dc: imul rbx, rax
    rbx = t277;

    // 0x1427393e0: sub rbx, rcx
    rbx = t278;

    // 0x1427393e3: imul rbx, r9
    rbx = v19140;

    // 0x1427393e7: mov r11, r9
    r11 = v18787;

    // 0x1427393ea: sub rax, rcx
    rax = t279;

    // 0x1427393ed: sub rax, rbx
    rax = t280;

    // 0x1427393f0: add rbx, rcx
    rbx = t281;

    // 0x1427393f3: mov r15, r14
    r15 = v18887;

    // 0x1427393f6: or r15, r12
    r15 = v18845;

    // 0x1427393f9: imul rax, r15
    rax = v19162;

    // 0x1427393fd: add rbx, rax
    rbx = t282;

    // 0x142739400: mov eax, dword ptr [rbp - 0x188]
    rax = t283;

    // 0x142739406: add rax, r13
    rax = v19200;

    // 0x142739409: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v11051;

    // 0x142739410: add rcx, rcx
    rcx = v19210;

    // 0x142739413: mov rsi, rax
    rsi = v19202;

    // 0x142739416: sub rsi, rcx
    rsi = v19220;

    // 0x142739419: mov edx, esi
    rdx = t283;

    // 0x14273941b: and edx, 0x2813f39
    rdx = t284;

    // 0x142739421: add edx, edx
    rdx = t285;

    // 0x142739429: lea r9, [rsi + r8]
    r9 = t286;

    // 0x14273942d: mov rcx, r9
    rcx = v19251;

    // 0x142739430: sub rcx, rdx
    rcx = t287;

    // 0x14273943d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v6339;

    // 0x14273944d: setb r10b
    r10 = t288;

    // 0x142739457: seta r8b
    r8 = t289;

    // 0x14273945e: adc r10d, 0
    r10 = t290;

    // 0x142739465: sbb r10d, r8d
    r10 = t291;

    // 0x142739468: shl r10, 0x29
    r10 = t292;

    // 0x142739476: and rcx, rax
    rcx = t293;

    // 0x142739479: or rcx, r10
    rcx = t294;

    // 0x142739486: imul rcx, rax
    rcx = t295;

    // 0x142739497: add rcx, rsi
    rcx = t296;

    // 0x14273949a: mov r8, qword ptr [rbp - 0x330]
    r8 = v6846;

    // 0x1427394a1: imul rax, r8
    rax = t297;

    // 0x1427394a5: add rax, rsi
    rax = t298;

    // 0x1427394a8: add rsi, r8
    rsi = t299;

    // 0x1427394ab: mov r12, qword ptr [rbp - 0x68]
    r12 = v17608;

    // 0x1427394af: imul rcx, r12
    rcx = v19381;

    // 0x1427394b3: sub rax, rcx
    rax = t300;

    // 0x1427394b6: sub rsi, rcx
    rsi = t301;

    // 0x1427394b9: add rcx, rdx
    rcx = t302;

    // 0x1427394bc: imul rax, r11
    rax = v19417;

    // 0x1427394c0: sub rsi, rax
    rsi = t303;

    // 0x1427394c3: add rcx, rax
    rcx = t304;

    // 0x1427394d0: add r14, rcx
    r14 = t305;

    // 0x1427394d5: mov rdx, rdi
    rdx = v19265;

    // 0x1427394e0: or rax, qword ptr [rbp - 0x348]
    rax = v6368;

    // 0x1427394f1: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v6831;

    // 0x1427394fb: mov r8, qword ptr [rbp - 0x338]
    r8 = v6859;

    // 0x142739502: sub r8, rcx
    r8 = t306;

    // 0x142739515: sub r8, rcx
    r8 = t307;

    // 0x142739522: add r11, r8
    r11 = t308;

    // 0x14273952d: or rax, qword ptr [rbp - 0x30]
    rax = v18136;

    // 0x142739531: or rax, qword ptr [rbp - 8]
    rax = v18869;

    // 0x142739539: add r11, r9
    r11 = v19524;

    // 0x14273953f: imul rsi, r15
    rsi = v19445;

    // 0x142739543: add r14, rsi
    r14 = t309;

    // 0x142739546: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7500;

    // 0x142739554: mov rax, qword ptr [rbp - 0x148]
    rax = v7186;

    // 0x14273955b: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v7102;

    // 0x142739562: add rax, rdi
    rax = v19628;

    // 0x142739565: mov rcx, qword ptr [rbp - 0x310]
    rcx = v7994;

    // 0x14273956c: add rcx, rcx
    rcx = v19638;

    // 0x14273956f: mov rsi, rax
    rsi = v19630;

    // 0x142739572: mov r13, rax
    r13 = v19630;

    // 0x142739575: sub rsi, rcx
    rsi = v19648;

    // 0x142739588: lea r10, [rsi + r8]
    r10 = v19677;

    // 0x14273958c: mov rax, r10
    rax = v19679;

    // 0x14273958f: sub rax, rcx
    rax = v19681;

    // 0x142739592: add rdx, r9
    rdx = v19593;

    // 0x1427395b0: mov r13, qword ptr [rbp - 0x308]
    r13 = v6913;

    // 0x1427395b7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v18752;

    // 0x1427395bf: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v18909;

    // 0x1427395f7: or rax, rcx
    rax = v19839;

    // 0x14273960c: mov rax, qword ptr [rbp - 0x340]
    rax = v6872;

    // 0x142739613: sub rdx, rax
    rdx = v19864;

    // 0x142739616: imul rdx, r12
    rdx = v19870;

    // 0x142739621: imul rcx, qword ptr [rbp - 0x88]
    rcx = v19886;

    // 0x14273962c: add rax, rcx
    rax = v19898;

    // 0x142739636: add rcx, rax
    rcx = v19906;

    // 0x14273964e: mov rbx, qword ptr [rbp - 0x248]
    rbx = v6911;

    // 0x142739655: imul rcx, rbx
    rcx = t310;

    // 0x142739663: mov r12, qword ptr [rbp - 0x80]
    r12 = v17310;

    // 0x142739675: add rdx, rsi
    rdx = v19963;

    // 0x142739678: mov r14, qword ptr [rbp - 0x40]
    r14 = v18789;

    // 0x14273967c: imul rdx, r14
    rdx = v19965;

    // 0x142739680: imul r14, rbx
    r14 = v19949;

    // 0x14273968e: mov rdi, r14
    rdi = v19979;

    // 0x142739691: imul rdi, r8
    rdi = t311;

    // 0x142739695: add rdi, rcx
    rdi = t312;

    // 0x1427396a2: mov r15, qword ptr [rbp - 0x110]
    r15 = v6339;

    // 0x1427396f6: mov r10, rbx
    r10 = v19949;

    // 0x1427396f9: imul r9, rbx
    r9 = t313;

    // 0x1427396fd: add r11, r9
    r11 = t314;

    // 0x142739700: imul r14, rax
    r14 = t315;

    // 0x142739704: imul r10, r8
    r10 = t316;

    // 0x142739708: add r11, r14
    r11 = t317;

    // 0x14273970b: add r10, r14
    r10 = t318;

    // 0x14273970e: mov r15, qword ptr [rbp - 0x50]
    r15 = v17957;

    // 0x142739712: imul r11, r15
    r11 = v20105;

    // 0x142739716: add rdi, r11
    rdi = t319;

    // 0x142739719: sub r10, r11
    r10 = t320;

    // 0x142739721: add r10, rdi
    r10 = v20127;

    // 0x142739735: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v17194;

    // 0x14273973f: imul rax, qword ptr [rbp - 0x68]
    rax = v20170;

    // 0x142739748: mov r9, qword ptr [rbp - 0x140]
    r9 = v17699;

    // 0x142739767: mov r11, qword ptr [rbp - 0x250]
    r11 = v6792;

    // 0x14273977e: sub r10, r8
    r10 = v20220;

    // 0x142739784: mov r14, qword ptr [rbp - 0x30]
    r14 = v18136;

    // 0x14273978c: sub rcx, r8
    rcx = v20236;

    // 0x14273978f: sub rcx, r10
    rcx = v20250;

    // 0x14273979f: mov rcx, rbx
    rcx = v20168;

    // 0x1427397a5: mov r9, r11
    r9 = v20208;

    // 0x1427397ab: add rcx, r8
    rcx = v20288;

    // 0x1427397ae: add rcx, r10
    rcx = v20296;

    // 0x1427397be: mov r11, qword ptr [rbp - 8]
    r11 = v18869;

    // 0x1427397c6: add rax, rdi
    rax = v20314;

    // 0x1427397de: mov rcx, qword ptr [rbp - 0x238]
    rcx = v6833;

    // 0x1427397e5: add rax, rcx
    rax = v20353;

    // 0x1427397e8: mov r10, qword ptr [rbp - 0x130]
    r10 = v18165;

    // 0x142739807: add rcx, qword ptr [rbp - 0x28]
    rcx = t321;

    // 0x14273980b: sub rcx, rdi
    rcx = v20387;

    // 0x142739818: add r8, rcx
    r8 = t322;

    // 0x142739823: mov rcx, r10
    rcx = v20363;

    // 0x142739829: add rcx, rdi
    rcx = v20419;

    // 0x14273982c: mov rdi, rcx
    rdi = v20427;

    // 0x14273983c: add rcx, r8
    rcx = v20439;

    // 0x142739856: imul rcx, r15
    rcx = v20476;

    // 0x14273986e: sub rsi, rdi
    rsi = v20488;

    // 0x142739888: add rax, rdi
    rax = v20540;

    // 0x14273988b: add rax, r8
    rax = v20548;

    // 0x14273989f: mov r12, r13
    r12 = v19757;

    // 0x1427398a9: pop rbp
    rbp = v6297;

    // 0x1403d7c29: mov rsp, r12
    rsp = v20582;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19772;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19191;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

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
    r9 = v19604;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19691;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v19585;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v19926;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v5687;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20147;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v20666;

    // 0x1401b0888: mov rdi, rcx
    rdi = v20610;

    // 0x1401b0895: mov rdx, rcx
    rdx = v20610;

    // 0x1401b0898: imul rdx, rax
    rdx = t323;

    // 0x1401b089c: mov rbx, rdx
    rbx = v20740;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t324;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v20740;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t325;

    // 0x1401b08aa: shr rbx, cl
    rbx = t326;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t327;

    // 0x1401b08b0: imul rbx, rax
    rbx = t328;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t329;

    // 0x1401b08c1: imul rax, rbx
    rax = t330;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t331;

    // 0x1401b08d2: xor rcx, rax
    rcx = t332;

    // 0x1401b08df: imul rax, rbx
    rax = t333;

    // 0x1401b08ed: xor r8, rax
    r8 = t334;

    // 0x1401b08fa: imul rax, rbx
    rax = t335;

    // 0x1401b0905: sub r9, rax
    r9 = t336;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t337;
    *(uint8_t*)0x7fff001fee4e = t338;
    *(uint8_t*)0x7fff001fee4d = t339;
    *(uint8_t*)0x7fff001fee4c = t340;
    *(uint8_t*)0x7fff001fee4b = t341;
    *(uint8_t*)0x7fff001fee4a = t342;
    *(uint8_t*)0x7fff001fee49 = t343;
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
    *(uint8_t*)0x7fff001fee77 = t344;
    *(uint8_t*)0x7fff001fee76 = t345;
    *(uint8_t*)0x7fff001fee75 = t346;
    *(uint8_t*)0x7fff001fee74 = t347;
    *(uint8_t*)0x7fff001fee73 = t348;
    *(uint8_t*)0x7fff001fee72 = t349;
    *(uint8_t*)0x7fff001fee71 = t350;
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
    *(uint8_t*)0x7fff001fee97 = t351;
    *(uint8_t*)0x7fff001fee96 = t352;
    *(uint8_t*)0x7fff001fee95 = t353;
    *(uint8_t*)0x7fff001fee94 = t354;
    *(uint8_t*)0x7fff001fee93 = t355;
    *(uint8_t*)0x7fff001fee92 = t356;
    *(uint8_t*)0x7fff001fee91 = t357;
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
    *(uint8_t*)0x7fff001feecf = t358;
    *(uint8_t*)0x7fff001feece = t359;
    *(uint8_t*)0x7fff001feecd = t360;
    *(uint8_t*)0x7fff001feecc = t361;
    *(uint8_t*)0x7fff001feecb = t362;
    *(uint8_t*)0x7fff001feeca = t363;
    *(uint8_t*)0x7fff001feec9 = t364;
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
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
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
    *(uint8_t*)0x7fff001fef2f = t372;
    *(uint8_t*)0x7fff001fef2e = t373;
    *(uint8_t*)0x7fff001fef2d = t374;
    *(uint8_t*)0x7fff001fef2c = t375;
    *(uint8_t*)0x7fff001fef2b = t376;
    *(uint8_t*)0x7fff001fef2a = t377;
    *(uint8_t*)0x7fff001fef29 = t378;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t379;
    *(uint8_t*)0x7fff001fef3e = t380;
    *(uint8_t*)0x7fff001fef3d = t381;
    *(uint8_t*)0x7fff001fef3c = t382;
    *(uint8_t*)0x7fff001fef3b = t383;
    *(uint8_t*)0x7fff001fef3a = t384;
    *(uint8_t*)0x7fff001fef39 = t385;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t386;
    *(uint8_t*)0x7fff001fef46 = t387;
    *(uint8_t*)0x7fff001fef45 = t388;
    *(uint8_t*)0x7fff001fef44 = t389;
    *(uint8_t*)0x7fff001fef43 = t390;
    *(uint8_t*)0x7fff001fef42 = t391;
    *(uint8_t*)0x7fff001fef41 = t392;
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
    *(uint8_t*)0x7fff001fef67 = t393;
    *(uint8_t*)0x7fff001fef66 = t394;
    *(uint8_t*)0x7fff001fef65 = t395;
    *(uint8_t*)0x7fff001fef64 = t396;
    *(uint8_t*)0x7fff001fef63 = t397;
    *(uint8_t*)0x7fff001fef62 = t398;
    *(uint8_t*)0x7fff001fef61 = t399;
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
    *(uint8_t*)0x7fff001fef97 = t400;
    *(uint8_t*)0x7fff001fef96 = t401;
    *(uint8_t*)0x7fff001fef95 = t402;
    *(uint8_t*)0x7fff001fef94 = t403;
    *(uint8_t*)0x7fff001fef93 = t404;
    *(uint8_t*)0x7fff001fef92 = t405;
    *(uint8_t*)0x7fff001fef91 = t406;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t407;
    *(uint8_t*)0x7fff001fef9e = t408;
    *(uint8_t*)0x7fff001fef9d = t409;
    *(uint8_t*)0x7fff001fef9c = t410;
    *(uint8_t*)0x7fff001fef9b = t411;
    *(uint8_t*)0x7fff001fef9a = t412;
    *(uint8_t*)0x7fff001fef99 = t413;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t414;
    *(uint8_t*)0x7fff001fefb6 = t415;
    *(uint8_t*)0x7fff001fefb5 = t416;
    *(uint8_t*)0x7fff001fefb4 = t417;
    *(uint8_t*)0x7fff001fefb3 = t418;
    *(uint8_t*)0x7fff001fefb2 = t419;
    *(uint8_t*)0x7fff001fefb1 = t420;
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

    // 0x1403d3ad1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141868487: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141868498: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14104ab70: push rbp
    *(uint8_t*)0x7fff001fee37 = t393;
    *(uint8_t*)0x7fff001fee36 = t394;
    *(uint8_t*)0x7fff001fee35 = t395;
    *(uint8_t*)0x7fff001fee34 = t396;
    *(uint8_t*)0x7fff001fee33 = t397;
    *(uint8_t*)0x7fff001fee32 = t398;
    *(uint8_t*)0x7fff001fee31 = t399;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14104ab8f: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9c0197a294b633bd;

    // 0x14104ab95: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v2811;

    // 0x14104aba9: cmp r8, rax
    *(bytes<0>*)<sym> = 0xcf48822be66915ca;

    // 0x14104abb8: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v2843;

    // 0x14104abcc: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9c0197a294b633be;

    // 0x14104abdf: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6d50a0625874423c;

    // 0x14104ac30: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v2950;

    // 0x14104ac3b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2969;

    // 0x14104ac48: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v2984;

    // 0x14104ac62: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t421;
    *(uint8_t*)0x7fff001fed56 = t422;
    *(uint8_t*)0x7fff001fed55 = t423;
    *(uint8_t*)0x7fff001fed54 = t424;
    *(uint8_t*)0x7fff001fed53 = t425;
    *(uint8_t*)0x7fff001fed52 = t426;
    *(uint8_t*)0x7fff001fed51 = t427;
    *(uint64_t*)0x7fff001fed50 = v3009;

    // 0x14104ac6e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t428;
    *(uint8_t*)0x7fff001fed4e = t429;
    *(uint8_t*)0x7fff001fed4d = t430;
    *(uint8_t*)0x7fff001fed4c = t431;
    *(uint8_t*)0x7fff001fed4b = t432;
    *(uint8_t*)0x7fff001fed4a = t433;
    *(uint8_t*)0x7fff001fed49 = t434;
    *(uint64_t*)0x7fff001fed48 = v3022;

    // 0x14104ac7d: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3035;

    // 0x14104ac8c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t435;
    *(uint8_t*)0x7fff001fed46 = t436;
    *(uint8_t*)0x7fff001fed45 = t437;
    *(uint8_t*)0x7fff001fed44 = t438;
    *(uint8_t*)0x7fff001fed43 = t439;
    *(uint8_t*)0x7fff001fed42 = t440;
    *(uint8_t*)0x7fff001fed41 = t441;
    *(uint64_t*)0x7fff001fed40 = v3048;

    // 0x14104aca3: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t442;
    *(uint8_t*)0x7fff001fed36 = t443;
    *(uint8_t*)0x7fff001fed35 = t444;
    *(uint8_t*)0x7fff001fed34 = t445;
    *(uint8_t*)0x7fff001fed33 = t446;
    *(uint8_t*)0x7fff001fed32 = t447;
    *(uint8_t*)0x7fff001fed31 = t448;
    *(uint64_t*)0x7fff001fed30 = v3063;

    // 0x14104acb2: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3076;

    // 0x14104acbe: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t449;
    *(uint8_t*)0x7fff001fee06 = t450;
    *(uint8_t*)0x7fff001fee05 = t451;
    *(uint8_t*)0x7fff001fee04 = t452;
    *(uint8_t*)0x7fff001fee03 = t453;
    *(uint8_t*)0x7fff001fee02 = t454;
    *(uint8_t*)0x7fff001fee01 = t455;
    *(uint64_t*)0x7fff001fee00 = v3089;

    // 0x14104acca: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v3102;

    // 0x14104acd9: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3115;

    // 0x14104ace8: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t456;
    *(uint8_t*)0x7fff001fed06 = t457;
    *(uint8_t*)0x7fff001fed05 = t458;
    *(uint8_t*)0x7fff001fed04 = t459;
    *(uint8_t*)0x7fff001fed03 = t460;
    *(uint8_t*)0x7fff001fed02 = t461;
    *(uint8_t*)0x7fff001fed01 = t462;
    *(uint64_t*)0x7fff001fed00 = v3128;

    // 0x14104ad29: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3212;

    // 0x14104ad44: movdqu xmmword ptr [rcx + r11], xmm0
    *(uint128_t*)0x7fff001fece0 = 0xffffffffffffffffe30a341bcac21788;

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
    *(bytes<0>*)<sym> = t463;

    // 0x14104b150: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4469;

    // 0x14104b15a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t464;
    *(uint8_t*)0x7fff001fee2f = t464;

    // 0x14104b19a: cmp rdi, rcx
    *(bytes<0>*)<sym> = t465;

    // 0x14104b1a1: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4570;

    // 0x14104b1ab: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4583;

    // 0x14104b1f2: cmp rdi, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x14104b1f9: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v4694;

    // 0x14104b200: mov r10d, edx
    *(bytes<0>*)<sym> = t467;

    // 0x14104b203: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1c = t468;
    *(uint32_t*)0x7fff001fee1c = t467;

    // 0x14104b221: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x14104b239: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t469;
    *(uint8_t*)0x7fff001feda6 = t470;
    *(uint8_t*)0x7fff001feda5 = t471;
    *(uint8_t*)0x7fff001feda4 = t472;
    *(uint8_t*)0x7fff001feda3 = t473;
    *(uint8_t*)0x7fff001feda2 = t474;
    *(uint8_t*)0x7fff001feda1 = t475;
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
    *(uint8_t*)0x7fff001fece7 = 0x88;
    *(uint8_t*)0x7fff001fece6 = 0x30;
    *(uint8_t*)0x7fff001fece5 = 0x20;
    *(uint8_t*)0x7fff001fece4 = 0x1f;
    *(uint8_t*)0x7fff001fece3 = 0xa6;
    *(uint8_t*)0x7fff001fece2 = 0xd4;
    *(uint8_t*)0x7fff001fece1 = 0x8;
    *(uint64_t*)0x7fff001fece0 = v5169;

    // 0x14104b3af: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe510b1a45e2a72ed;

    // 0x14104b420: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5332;

    // 0x14104b45b: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v5380;

    // 0x14104b45f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t476;
    *(uint8_t*)0x7fff001fee4e = t477;
    *(uint8_t*)0x7fff001fee4d = t478;
    *(uint8_t*)0x7fff001fee4c = t479;
    *(uint8_t*)0x7fff001fee4b = t480;
    *(uint8_t*)0x7fff001fee4a = t481;
    *(uint8_t*)0x7fff001fee49 = t482;
    *(uint64_t*)0x7fff001fee48 = v5428;

    // 0x14104b496: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t483;
    *(uint8_t*)0x7fff001fee76 = t484;
    *(uint8_t*)0x7fff001fee75 = t485;
    *(uint8_t*)0x7fff001fee74 = t486;
    *(uint8_t*)0x7fff001fee73 = t487;
    *(uint8_t*)0x7fff001fee72 = t488;
    *(uint8_t*)0x7fff001fee71 = t489;
    *(uint64_t*)0x7fff001fee70 = v5498;

    // 0x14104b4b7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t490;
    *(uint8_t*)0x7fff001fef2e = t491;
    *(uint8_t*)0x7fff001fef2d = t492;
    *(uint8_t*)0x7fff001fef2c = t493;
    *(uint8_t*)0x7fff001fef2b = t494;
    *(uint8_t*)0x7fff001fef2a = t495;
    *(uint8_t*)0x7fff001fef29 = t496;
    *(uint64_t*)0x7fff001fef28 = v5529;

    // 0x14104b501: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v5598;

    // 0x14104b525: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t497;
    *(uint8_t*)0x7fff001fef46 = t498;
    *(uint8_t*)0x7fff001fef45 = t499;
    *(uint8_t*)0x7fff001fef44 = t500;
    *(uint8_t*)0x7fff001fef43 = t501;
    *(uint8_t*)0x7fff001fef42 = t502;
    *(uint8_t*)0x7fff001fef41 = t503;
    *(uint64_t*)0x7fff001fef40 = v5625;

    // 0x14104b53c: mov qword ptr [r12 + 0x128], r11
    *(uint64_t*)0x7fff001fef68 = v5654;

    // 0x14104b552: mov eax, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t467;

    // 0x14104b5f0: mov qword ptr [r12 + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t504;
    *(uint8_t*)0x7fff001fef9e = t505;
    *(uint8_t*)0x7fff001fef9d = t506;
    *(uint8_t*)0x7fff001fef9c = t507;
    *(uint8_t*)0x7fff001fef9b = t508;
    *(uint8_t*)0x7fff001fef9a = t509;
    *(uint8_t*)0x7fff001fef99 = t510;
    *(uint64_t*)0x7fff001fef98 = v5687;

    // 0x14104b606: mov qword ptr [r12 + 0x160], r8
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v5880;

    // 0x14104b60e: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v5888;

    // 0x14104b642: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t511;
    *(uint8_t*)0x7fff001fefb6 = t512;
    *(uint8_t*)0x7fff001fefb5 = t513;
    *(uint8_t*)0x7fff001fefb4 = t514;
    *(uint8_t*)0x7fff001fefb3 = t515;
    *(uint8_t*)0x7fff001fefb2 = t516;
    *(uint8_t*)0x7fff001fefb1 = t517;
    *(uint64_t*)0x7fff001fefb0 = v5951;

    // 0x14104b6bb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6058;

    // 0x142736ef8: push rbp
    *(uint8_t*)0x7fff001fee37 = t518;
    *(uint8_t*)0x7fff001fee36 = t519;
    *(uint8_t*)0x7fff001fee35 = t520;
    *(uint8_t*)0x7fff001fee34 = t521;
    *(uint8_t*)0x7fff001fee33 = t522;
    *(uint8_t*)0x7fff001fee32 = t523;
    *(uint8_t*)0x7fff001fee31 = t524;
    *(uint64_t*)0x7fff001fee30 = v6297;

    // 0x142736f0e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t525;
    *(uint8_t*)0x7fff001fed96 = t526;
    *(uint8_t*)0x7fff001fed95 = t527;
    *(uint8_t*)0x7fff001fed94 = t528;
    *(uint8_t*)0x7fff001fed93 = t529;
    *(uint8_t*)0x7fff001fed92 = t530;
    *(uint8_t*)0x7fff001fed91 = t531;
    *(uint64_t*)0x7fff001fed90 = v6326;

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
    *(uint64_t*)0x7fff001feae8 = v6368;

    // 0x142736f4c: cmp r14, rax
    *(bytes<0>*)<sym> = 0x25bbaac1395eddce;

    // 0x142736f55: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v6398;

    // 0x142736f68: cmp r14, rax
    *(bytes<0>*)<sym> = 0x99973f908ee0ead4;

    // 0x142736f6e: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v6430;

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
    *(uint64_t*)0x7fff001feb30 = v6504;

    // 0x14273703d: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6660;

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
    *(uint64_t*)0x7fff001febe0 = v6792;

    // 0x1427370c0: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t532;
    *(uint8_t*)0x7fff001fec6e = t533;
    *(uint8_t*)0x7fff001fec6d = t534;
    *(uint8_t*)0x7fff001fec6c = t535;
    *(uint8_t*)0x7fff001fec6b = t536;
    *(uint8_t*)0x7fff001fec6a = t537;
    *(uint8_t*)0x7fff001fec69 = t538;
    *(uint64_t*)0x7fff001fec68 = v6805;

    // 0x1427370cb: mov qword ptr [rbp - 0x328], rcx
    *(uint8_t*)0x7fff001feb0f = t539;
    *(uint8_t*)0x7fff001feb0e = t540;
    *(uint8_t*)0x7fff001feb0d = t541;
    *(uint8_t*)0x7fff001feb0c = t542;
    *(uint8_t*)0x7fff001feb0b = t543;
    *(uint8_t*)0x7fff001feb0a = t544;
    *(uint8_t*)0x7fff001feb09 = t545;
    *(uint64_t*)0x7fff001feb08 = v6818;

    // 0x1427370e0: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint8_t*)0x7fff001febfb = 0x40;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x3d;
    *(uint64_t*)0x7fff001febf8 = v6833;

    // 0x1427370ee: mov qword ptr [rbp - 0x330], rcx
    *(uint8_t*)0x7fff001feb07 = t546;
    *(uint8_t*)0x7fff001feb06 = t547;
    *(uint8_t*)0x7fff001feb05 = t548;
    *(uint8_t*)0x7fff001feb04 = t549;
    *(uint8_t*)0x7fff001feb03 = t550;
    *(uint8_t*)0x7fff001feb02 = t551;
    *(uint8_t*)0x7fff001feb01 = t552;
    *(uint64_t*)0x7fff001feb00 = v6846;

    // 0x1427370fc: mov qword ptr [rbp - 0x338], rcx
    *(uint8_t*)0x7fff001feaff = t553;
    *(uint8_t*)0x7fff001feafe = t554;
    *(uint8_t*)0x7fff001feafd = t555;
    *(uint8_t*)0x7fff001feafc = t556;
    *(uint8_t*)0x7fff001feafb = t557;
    *(uint8_t*)0x7fff001feafa = t558;
    *(uint8_t*)0x7fff001feaf9 = t559;
    *(uint64_t*)0x7fff001feaf8 = v6859;

    // 0x14273710a: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v6872;

    // 0x142737118: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = t560;
    *(uint8_t*)0x7fff001feb16 = t561;
    *(uint8_t*)0x7fff001feb15 = t562;
    *(uint8_t*)0x7fff001feb14 = t563;
    *(uint8_t*)0x7fff001feb13 = t564;
    *(uint8_t*)0x7fff001feb12 = t565;
    *(uint8_t*)0x7fff001feb11 = t566;
    *(uint64_t*)0x7fff001feb10 = v6885;

    // 0x142737126: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = t567;
    *(uint8_t*)0x7fff001feb1e = t568;
    *(uint8_t*)0x7fff001feb1d = t569;
    *(uint8_t*)0x7fff001feb1c = t570;
    *(uint8_t*)0x7fff001feb1b = t571;
    *(uint8_t*)0x7fff001feb1a = t572;
    *(uint8_t*)0x7fff001feb19 = t573;
    *(uint64_t*)0x7fff001feb18 = v6898;

    // 0x142737137: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t574;
    *(uint8_t*)0x7fff001febee = t575;
    *(uint8_t*)0x7fff001febed = t576;
    *(uint8_t*)0x7fff001febec = t577;
    *(uint8_t*)0x7fff001febeb = t578;
    *(uint8_t*)0x7fff001febea = t579;
    *(uint8_t*)0x7fff001febe9 = t580;
    *(uint64_t*)0x7fff001febe8 = v6911;

    // 0x142737145: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6443;

    // 0x14273718f: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7018;

    // 0x1427371d5: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7102;

    // 0x14273721e: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v7186;

    // 0x142737267: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v7270;

    // 0x142737282: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v7309;

    // 0x1427372e8: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0xff;
    *(uint8_t*)0x7fff001fec0e = 0xff;
    *(uint8_t*)0x7fff001fec0d = 0xff;
    *(uint8_t*)0x7fff001fec0c = 0xff;
    *(uint8_t*)0x7fff001fec0b = 0xff;
    *(uint8_t*)0x7fff001fec0a = 0xff;
    *(uint8_t*)0x7fff001fec09 = 0xfd;
    *(uint64_t*)0x7fff001fec08 = v7414;

    // 0x142737305: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xf0;
    *(uint64_t*)0x7fff001fec70 = v6831;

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
    *(uint64_t*)0x7fff001febf0 = v7612;

    // 0x142737392: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v7629;

    // 0x1427373b6: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0xe1;
    *(uint8_t*)0x7fff001fed26 = 0x8c;
    *(uint8_t*)0x7fff001fed25 = 0xd7;
    *(uint8_t*)0x7fff001fed24 = 0x32;
    *(uint8_t*)0x7fff001fed23 = 0xbb;
    *(uint8_t*)0x7fff001fed22 = 0x18;
    *(uint8_t*)0x7fff001fed21 = 0x72;
    *(uint64_t*)0x7fff001fed20 = v6339;

    // 0x1427373f3: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v7705;

    // 0x14273740a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7750;

    // 0x142737419: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7500;

    // 0x142737423: cmp rax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273742c: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7772;

    // 0x142737443: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v6958;

    // 0x14273745e: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v7883;

    // 0x14273746c: mov qword ptr [rbp - 0x138], r11
    *(uint64_t*)0x7fff001fecf8 = v7910;

    // 0x14273748a: cmp rax, r15
    *(bytes<0>*)<sym> = v7951;

    // 0x1427374ac: mov qword ptr [rbp - 0x310], rax
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v7994;

    // 0x1427374c0: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v7981;

    // 0x1427374cb: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8058;

    // 0x1427374d9: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8089;

    // 0x142737518: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8188;

    // 0x14273752f: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v8226;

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
    *(uint64_t*)0x7fff001feb28 = v6913;

    // 0x14273758a: cmp di, si
    *(bytes<0>*)<sym> = 0x406;

    // 0x1427375a6: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427375d3: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v8485;

    // 0x1427375e6: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v8507;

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
    *(uint64_t*)0x7fff001fee10 = v8819;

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
    *(uint64_t*)0x7fff001feb38 = v8988;

    // 0x142737752: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v8927;

    // 0x142737761: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint64_t*)0x7fff001fedf8 = v9051;

    // 0x142737777: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9084;

    // 0x1427377ce: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9199;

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
    *(uint64_t*)0x7fff001fecf8 = v9008;

    // 0x1427377f0: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v9250;

    // 0x14273780b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v9290;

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
    *(uint64_t*)0x7fff001fec00 = v9546;

    // 0x1427378c8: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v9568;

    // 0x1427378de: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v9604;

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
    *(bytes<0>*)<sym> = v10011;

    // 0x1427379fc: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v10043;

    // 0x142737a15: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v10071;

    // 0x142737a2e: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v10104;

    // 0x142737a60: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v10147;

    // 0x142737a7f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10176;

    // 0x142737ab8: cmp r10w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737ac5: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v10327;

    // 0x142737ace: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737adf: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v10297;

    // 0x142737ae8: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v10385;

    // 0x142737afa: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x759;

    // 0x142737b1c: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737b3a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10508;

    // 0x142737b4d: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v10542;

    // 0x142737b55: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v10560;

    // 0x142737b63: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10580;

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
    *(uint64_t*)0x7fff001fede8 = v10680;

    // 0x142737ba5: mov qword ptr [rbp - 0x2c8], r11
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v10698;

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
    *(uint64_t*)0x7fff001feb90 = v10917;

    // 0x142737c2a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10939;

    // 0x142737c46: cmp rax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737c84: mov edx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x142737c98: mov qword ptr [rbp - 0x2f0], rsi
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v11051;

    // 0x142737c9f: add edx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x142737cb4: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v11008;

    // 0x142737cc6: mov qword ptr [rbp - 0x2b0], rsi
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x7f;
    *(uint8_t*)0x7fff001feb84 = 0xff;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x1f;
    *(uint8_t*)0x7fff001feb81 = 0xec;
    *(uint64_t*)0x7fff001feb80 = v11121;

    // 0x142737cdf: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v11154;

    // 0x142737cf3: mov dword ptr [rbp - 0x160], esi
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x142737cf9: mov esi, r10d
    *(bytes<0>*)<sym> = t583;

    // 0x142737cfc: and esi, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x142737cfe: and eax, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x142737d02: and ecx, 0x339
    *(bytes<0>*)<sym> = t586;

    // 0x142737d08: add ecx, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x142737d0a: neg ecx
    *(bytes<0>*)<sym> = t588;

    // 0x142737d0c: lea r8d, [rdx + rcx]
    *(bytes<0>*)<sym> = t589;

    // 0x142737d10: add r8d, 0x739
    *(bytes<0>*)<sym> = t590;

    // 0x142737d1c: lea r15d, [rdx + rcx]
    *(bytes<0>*)<sym> = t591;

    // 0x142737d25: and edx, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x142737d27: and r15d, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x142737d2a: and r8d, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x142737d3f: mov dword ptr [rbp - 0x1fc], edi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x142737d48: mov edi, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x142737d4a: shr edi, 0xb
    *(bytes<0>*)<sym> = t595;

    // 0x142737d52: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t596;
    *(uint8_t*)0x7fff001fecbe = t597;
    *(uint8_t*)0x7fff001fecbd = t598;
    *(uint8_t*)0x7fff001fecbc = t599;
    *(uint8_t*)0x7fff001fecbb = t600;
    *(uint8_t*)0x7fff001fecba = t601;
    *(uint8_t*)0x7fff001fecb9 = t602;
    *(uint64_t*)0x7fff001fecb8 = v11312;

    // 0x142737d59: and ebx, r13d
    *(bytes<0>*)<sym> = t603;

    // 0x142737d5c: mov dword ptr [rbp - 0xf8], ebx
    *(uint8_t*)0x7fff001fed3b = t604;
    *(uint8_t*)0x7fff001fed3a = t605;
    *(uint8_t*)0x7fff001fed39 = t606;
    *(uint32_t*)0x7fff001fed38 = v11334;

    // 0x142737d6e: mov edi, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x142737d70: shr edi, 0xa
    *(bytes<0>*)<sym> = t607;

    // 0x142737d73: mov dword ptr [rbp - 0x1a8], edi
    *(uint8_t*)0x7fff001fec8b = t608;
    *(uint8_t*)0x7fff001fec8a = t609;
    *(uint8_t*)0x7fff001fec89 = t610;
    *(uint32_t*)0x7fff001fec88 = v11368;

    // 0x142737d7e: cmp si, ax
    *(bytes<0>*)<sym> = t611;

    // 0x142737d87: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737d9b: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v11281;

    // 0x142737da2: add r12d, r11d
    *(bytes<0>*)<sym> = t612;

    // 0x142737da8: and eax, r13d
    *(bytes<0>*)<sym> = t613;

    // 0x142737dab: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = t614;
    *(uint8_t*)0x7fff001fec7a = t615;
    *(uint8_t*)0x7fff001fec79 = t616;
    *(uint32_t*)0x7fff001fec78 = v11457;

    // 0x142737dba: and eax, r13d
    *(bytes<0>*)<sym> = t613;

    // 0x142737dbd: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001fecdb = t617;
    *(uint8_t*)0x7fff001fecda = t618;
    *(uint8_t*)0x7fff001fecd9 = t619;
    *(uint32_t*)0x7fff001fecd8 = v11490;

    // 0x142737dcb: cmp r15d, eax
    *(bytes<0>*)<sym> = t620;

    // 0x142737dd2: shr edx, 0xa
    *(bytes<0>*)<sym> = t621;

    // 0x142737dd5: lea eax, [rdx + r12*2]
    *(bytes<0>*)<sym> = t622;

    // 0x142737ddc: add r13d, r9d
    *(bytes<0>*)<sym> = t623;

    // 0x142737ddf: and eax, 0x4f
    *(bytes<0>*)<sym> = t624;

    // 0x142737de4: mov dword ptr [rbp - 0xc], eax
    *(uint8_t*)0x7fff001fee27 = t625;
    *(uint8_t*)0x7fff001fee26 = t626;
    *(uint8_t*)0x7fff001fee25 = t627;
    *(uint8_t*)0x7fff001fee24 = t628;
    *(uint32_t*)0x7fff001fee24 = v11546;

    // 0x142737dea: cmp r8w, r15w
    *(bytes<0>*)<sym> = t629;

    // 0x142737dee: lea eax, [r12 + r9 + 0x27]
    *(bytes<0>*)<sym> = t630;

    // 0x142737dfa: sub eax, r10d
    *(bytes<0>*)<sym> = t631;

    // 0x142737dfd: sub eax, edx
    *(bytes<0>*)<sym> = t632;

    // 0x142737e02: shl eax, 0xb
    *(bytes<0>*)<sym> = t633;

    // 0x142737e05: or eax, r8d
    *(bytes<0>*)<sym> = t634;

    // 0x142737e08: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t635;
    *(uint8_t*)0x7fff001fedbe = t636;
    *(uint8_t*)0x7fff001fedbd = t637;
    *(uint8_t*)0x7fff001fedbc = t638;
    *(uint8_t*)0x7fff001fedbb = t639;
    *(uint8_t*)0x7fff001fedba = t640;
    *(uint8_t*)0x7fff001fedb9 = t641;
    *(uint64_t*)0x7fff001fedb8 = v11614;

    // 0x142737e19: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v11636;

    // 0x142737e20: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t642;
    *(uint8_t*)0x7fff001fecae = t643;
    *(uint8_t*)0x7fff001fecad = t644;
    *(uint8_t*)0x7fff001fecac = t645;
    *(uint8_t*)0x7fff001fecab = t646;
    *(uint8_t*)0x7fff001fecaa = t647;
    *(uint8_t*)0x7fff001feca9 = t648;
    *(uint64_t*)0x7fff001feca8 = v11306;

    // 0x142737e27: mov esi, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x142737e29: shr esi, 0x16
    *(bytes<0>*)<sym> = t649;

    // 0x142737e2c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t650;
    *(uint8_t*)0x7fff001fed96 = t651;
    *(uint8_t*)0x7fff001fed95 = t652;
    *(uint8_t*)0x7fff001fed94 = t653;
    *(uint8_t*)0x7fff001fed93 = t654;
    *(uint8_t*)0x7fff001fed92 = t655;
    *(uint8_t*)0x7fff001fed91 = t656;
    *(uint64_t*)0x7fff001fed90 = v11669;

    // 0x142737e37: mov dword ptr [rbp - 0x1f8], r8d
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x142737e3e: shr ecx, 0x15
    *(bytes<0>*)<sym> = t657;

    // 0x142737e41: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = t658;
    *(uint8_t*)0x7fff001fec2a = t659;
    *(uint8_t*)0x7fff001fec29 = t660;
    *(uint8_t*)0x7fff001fec28 = t661;
    *(uint32_t*)0x7fff001fec28 = v11701;

    // 0x142737e55: and r12d, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x142737e58: and r15d, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x142737e64: cmp word ptr [rbp - 0xf8], si
    *(bytes<0>*)<sym> = t664;

    // 0x142737e6f: lea ecx, [r11 + rdi]
    *(bytes<0>*)<sym> = t665;

    // 0x142737e75: test ecx, 0x7ff
    *(bytes<0>*)<sym> = t666;

    // 0x142737e7e: and edx, r11d
    *(bytes<0>*)<sym> = t667;

    // 0x142737e81: or edx, r8d
    *(bytes<0>*)<sym> = t668;

    // 0x142737e84: add edx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x142737e8b: cmp r12w, 0x27
    *(bytes<0>*)<sym> = t670;

    // 0x142737e95: test r13d, 0x7ff
    *(bytes<0>*)<sym> = t671;

    // 0x142737e9f: and ecx, r9d
    *(bytes<0>*)<sym> = t672;

    // 0x142737ea2: or ecx, eax
    *(bytes<0>*)<sym> = t673;

    // 0x142737ea6: cmp word ptr [rbp - 0x158], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737ebc: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142737ed0: and eax, 0xa
    *(bytes<0>*)<sym> = t674;

    // 0x142737ed5: mov edi, r10d
    *(bytes<0>*)<sym> = t675;

    // 0x142737ee0: and esi, r10d
    *(bytes<0>*)<sym> = t676;

    // 0x142737ee5: cmp r15w, r12w
    *(bytes<0>*)<sym> = t677;

    // 0x142737efb: mov qword ptr [rbp - 0x288], rdi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x7f;
    *(uint8_t*)0x7fff001febac = 0xff;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x1f;
    *(uint8_t*)0x7fff001feba9 = 0xec;
    *(uint64_t*)0x7fff001feba8 = v11995;

    // 0x142737f05: or edx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x142737f07: lea eax, [rdx + rax*2]
    *(bytes<0>*)<sym> = t679;

    // 0x142737f0a: add r8d, ecx
    *(bytes<0>*)<sym> = t680;

    // 0x142737f0d: sub r8d, eax
    *(bytes<0>*)<sym> = t681;

    // 0x142737f10: shl r8d, 0x16
    *(bytes<0>*)<sym> = t682;

    // 0x142737f14: mov qword ptr [rbp - 0x290], r8
    *(uint8_t*)0x7fff001feba7 = t683;
    *(uint8_t*)0x7fff001feba6 = t684;
    *(uint8_t*)0x7fff001feba5 = t685;
    *(uint8_t*)0x7fff001feba4 = t686;
    *(uint8_t*)0x7fff001feba3 = t687;
    *(uint8_t*)0x7fff001feba2 = t688;
    *(uint8_t*)0x7fff001feba1 = t689;
    *(uint64_t*)0x7fff001feba0 = v12040;

    // 0x142737f24: and ecx, eax
    *(bytes<0>*)<sym> = t690;

    // 0x142737f26: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t691;
    *(uint8_t*)0x7fff001fedbe = t692;
    *(uint8_t*)0x7fff001fedbd = t693;
    *(uint8_t*)0x7fff001fedbc = t694;
    *(uint8_t*)0x7fff001fedbb = t695;
    *(uint8_t*)0x7fff001fedba = t696;
    *(uint8_t*)0x7fff001fedb9 = t697;
    *(uint64_t*)0x7fff001fedb8 = v12063;

    // 0x142737f56: cmp rax, qword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = v12104;

    // 0x142737ffd: mov qword ptr [rbp - 0x2a8], r12
    *(uint8_t*)0x7fff001feb8f = 0x99;
    *(uint8_t*)0x7fff001feb8e = 0x52;
    *(uint8_t*)0x7fff001feb8d = 0x16;
    *(uint8_t*)0x7fff001feb8c = 0x9e;
    *(uint8_t*)0x7fff001feb8b = 0xaa;
    *(uint8_t*)0x7fff001feb8a = 0xaf;
    *(uint8_t*)0x7fff001feb89 = 0xa2;
    *(uint64_t*)0x7fff001feb88 = v12302;

    // 0x14273807c: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint8_t*)0x7fff001feb9b = 0x40;
    *(uint8_t*)0x7fff001feb9a = 0x1b;
    *(uint8_t*)0x7fff001feb99 = 0x8;
    *(uint64_t*)0x7fff001feb98 = v12440;

    // 0x142738096: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0xff;
    *(uint8_t*)0x7fff001feb76 = 0xff;
    *(uint8_t*)0x7fff001feb75 = 0xff;
    *(uint8_t*)0x7fff001feb74 = 0xff;
    *(uint8_t*)0x7fff001feb73 = 0xff;
    *(uint8_t*)0x7fff001feb72 = 0xff;
    *(uint8_t*)0x7fff001feb71 = 0xfc;
    *(uint64_t*)0x7fff001feb70 = v12470;

    // 0x1427380c5: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0xe9;
    *(uint8_t*)0x7fff001fec7e = 0xa1;
    *(uint8_t*)0x7fff001fec7d = 0x2a;
    *(uint8_t*)0x7fff001fec7c = 0xf5;
    *(uint8_t*)0x7fff001fec7b = 0x82;
    *(uint8_t*)0x7fff001fec7a = 0xfb;
    *(uint8_t*)0x7fff001fec79 = 0x78;
    *(uint64_t*)0x7fff001fec78 = v12547;

    // 0x142738107: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12637;

    // 0x142738144: add r10d, r12d
    *(bytes<0>*)<sym> = t698;

    // 0x142738157: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12777;

    // 0x1427381b5: and eax, 1
    *(bytes<0>*)<sym> = t699;

    // 0x1427381b8: add eax, eax
    *(bytes<0>*)<sym> = t700;

    // 0x1427381c2: add r14d, ebx
    *(bytes<0>*)<sym> = t701;

    // 0x1427381c8: sub r14d, eax
    *(bytes<0>*)<sym> = t702;

    // 0x1427381f3: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v13042;

    // 0x142738201: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v13069;

    // 0x142738210: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13099;

    // 0x142738217: and r9d, eax
    *(bytes<0>*)<sym> = t703;

    // 0x14273821a: mov dword ptr [rbp - 0xb0], r9d
    *(uint8_t*)0x7fff001fed83 = t704;
    *(uint8_t*)0x7fff001fed82 = t705;
    *(uint8_t*)0x7fff001fed81 = t706;
    *(uint32_t*)0x7fff001fed80 = v13117;

    // 0x14273822b: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v13146;

    // 0x142738232: and edx, eax
    *(bytes<0>*)<sym> = t703;

    // 0x142738234: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t707;
    *(uint8_t*)0x7fff001fed7e = t708;
    *(uint8_t*)0x7fff001fed7d = t709;
    *(uint8_t*)0x7fff001fed7c = t710;
    *(uint8_t*)0x7fff001fed7b = t711;
    *(uint8_t*)0x7fff001fed7a = t712;
    *(uint8_t*)0x7fff001fed79 = t713;
    *(uint64_t*)0x7fff001fed78 = v13165;

    // 0x14273823b: and ebx, eax
    *(bytes<0>*)<sym> = t714;

    // 0x14273823d: mov dword ptr [rbp - 0x1d8], ebx
    *(uint8_t*)0x7fff001fec5b = t715;
    *(uint8_t*)0x7fff001fec5a = t716;
    *(uint8_t*)0x7fff001fec59 = t717;
    *(uint8_t*)0x7fff001fec58 = t718;
    *(uint32_t*)0x7fff001fec58 = v13183;

    // 0x142738243: and r14d, eax
    *(bytes<0>*)<sym> = t719;

    // 0x142738246: mov dword ptr [rbp - 0x40], r14d
    *(uint8_t*)0x7fff001fedf3 = t720;
    *(uint8_t*)0x7fff001fedf2 = t721;
    *(uint8_t*)0x7fff001fedf1 = t722;
    *(uint32_t*)0x7fff001fedf0 = v13198;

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
    *(uint64_t*)0x7fff001fecd8 = v13256;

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
    *(uint64_t*)0x7fff001febb8 = v13405;

    // 0x1427382e7: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13426;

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
    *(uint64_t*)0x7fff001febc0 = v13477;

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
    *(uint64_t*)0x7fff001fedd0 = v13538;

    // 0x142738358: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v13401;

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
    *(uint64_t*)0x7fff001febd0 = v13659;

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
    *(uint64_t*)0x7fff001fecc8 = v13718;

    // 0x1427383c7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13742;

    // 0x1427383ee: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v13364;

    // 0x142738408: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v13621;

    // 0x142738420: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v13875;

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
    *(uint64_t*)0x7fff001fed70 = v13924;

    // 0x14273844e: cmp si, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t723;

    // 0x142738458: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = t724;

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
    *(uint64_t*)0x7fff001febd8 = v13795;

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
    *(uint64_t*)0x7fff001febc8 = v14201;

    // 0x142738553: add eax, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t725;

    // 0x142738568: and edi, esi
    *(bytes<0>*)<sym> = t726;

    // 0x14273856a: mov dword ptr [rbp - 0x18], edi
    *(uint8_t*)0x7fff001fee1b = t727;
    *(uint8_t*)0x7fff001fee1a = t728;
    *(uint8_t*)0x7fff001fee19 = t729;
    *(uint32_t*)0x7fff001fee18 = v14364;

    // 0x142738576: cmp word ptr [rbp - 0xb8], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738581: mov dword ptr [rbp - 0xf8], r9d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142738599: cmp esi, edi
    *(bytes<0>*)<sym> = t730;

    // 0x1427385a2: mov qword ptr [rbp - 0x280], r9
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v14432;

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
    *(uint64_t*)0x7fff001fed80 = v14637;

    // 0x142738636: and edx, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x142738638: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t731;
    *(uint8_t*)0x7fff001fec86 = t732;
    *(uint8_t*)0x7fff001fec85 = t733;
    *(uint8_t*)0x7fff001fec84 = t734;
    *(uint8_t*)0x7fff001fec83 = t735;
    *(uint8_t*)0x7fff001fec82 = t736;
    *(uint8_t*)0x7fff001fec81 = t737;
    *(uint64_t*)0x7fff001fec80 = v14666;

    // 0x142738644: cmp bx, si
    *(bytes<0>*)<sym> = t738;

    // 0x14273864a: mov dword ptr [rbp - 0xc], edx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = t739;
    *(uint32_t*)0x7fff001fee24 = t740;

    // 0x142738654: shr esi, 0xa
    *(bytes<0>*)<sym> = t741;

    // 0x142738657: lea esi, [rsi + rax*2]
    *(bytes<0>*)<sym> = t742;

    // 0x14273865a: add eax, edi
    *(bytes<0>*)<sym> = t743;

    // 0x14273865c: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t744;
    *(uint8_t*)0x7fff001fec8e = t745;
    *(uint8_t*)0x7fff001fec8d = t746;
    *(uint8_t*)0x7fff001fec8c = t747;
    *(uint8_t*)0x7fff001fec8b = t748;
    *(uint8_t*)0x7fff001fec8a = t749;
    *(uint8_t*)0x7fff001fec89 = t750;
    *(uint64_t*)0x7fff001fec88 = v14724;

    // 0x142738663: and esi, 0x107
    *(bytes<0>*)<sym> = t751;

    // 0x14273866b: mov dword ptr [rbp - 0xf0], esi
    *(uint8_t*)0x7fff001fed43 = t752;
    *(uint8_t*)0x7fff001fed42 = t753;
    *(uint8_t*)0x7fff001fed41 = t754;
    *(uint32_t*)0x7fff001fed40 = v14743;

    // 0x142738676: add eax, esi
    *(bytes<0>*)<sym> = t755;

    // 0x14273867a: and esi, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x14273867c: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = t757;
    *(uint8_t*)0x7fff001fed9a = t758;
    *(uint8_t*)0x7fff001fed99 = t759;
    *(uint32_t*)0x7fff001fed98 = v14773;

    // 0x142738682: sub eax, edx
    *(bytes<0>*)<sym> = t760;

    // 0x142738684: sub eax, edi
    *(bytes<0>*)<sym> = t761;

    // 0x142738686: and ecx, eax
    *(bytes<0>*)<sym> = t762;

    // 0x142738688: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = t763;
    *(uint8_t*)0x7fff001fed32 = t764;
    *(uint8_t*)0x7fff001fed31 = t765;
    *(uint32_t*)0x7fff001fed30 = v14806;

    // 0x14273868e: shl eax, 0xb
    *(bytes<0>*)<sym> = t766;

    // 0x142738691: or eax, ebx
    *(bytes<0>*)<sym> = t767;

    // 0x142738693: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t768;
    *(uint8_t*)0x7fff001fee0e = t769;
    *(uint8_t*)0x7fff001fee0d = t770;
    *(uint8_t*)0x7fff001fee0c = t771;
    *(uint8_t*)0x7fff001fee0b = t772;
    *(uint8_t*)0x7fff001fee0a = t773;
    *(uint8_t*)0x7fff001fee09 = t774;
    *(uint64_t*)0x7fff001fee08 = v14830;

    // 0x1427386ba: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v14870;

    // 0x1427386c6: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v14897;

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
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1427387cb: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427387d4: test dword ptr [rbp - 0x1f4], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427387e9: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1427387fd: mov dword ptr [rbp - 0x20], edx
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
    *(uint64_t*)0x7fff001fed28 = v15385;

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
    *(uint64_t*)0x7fff001fee00 = v15482;

    // 0x1427388c5: mov dword ptr [rbp - 0xb8], r15d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1427388d2: mov dword ptr [rbp - 0x58], r13d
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
    *(bytes<0>*)<sym> = t775;

    // 0x142738944: add edi, 0x2800000
    *(bytes<0>*)<sym> = t776;

    // 0x14273894c: test dword ptr [rbp - 0x1ec], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738961: mov dword ptr [rbp - 0x78], edx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1427389b6: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1427389c3: cmp r15w, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t777;

    // 0x1427389d3: mov ebx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t724;

    // 0x1427389d9: add ecx, ebx
    *(bytes<0>*)<sym> = t778;

    // 0x1427389dd: test ecx, 0x7ff
    *(bytes<0>*)<sym> = t779;

    // 0x1427389e6: and eax, ebx
    *(bytes<0>*)<sym> = t780;

    // 0x1427389e8: or eax, r8d
    *(bytes<0>*)<sym> = t781;

    // 0x1427389ee: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738a04: mov dword ptr [rcx + r9], edi
    *(uint8_t*)0x7fff001fed53 = t782;
    *(uint8_t*)0x7fff001fed52 = t783;
    *(uint8_t*)0x7fff001fed51 = t784;
    *(uint32_t*)0x7fff001fed50 = v15730;

    // 0x142738a0a: test dword ptr [rbp - 0x1dc], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738a20: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142738ad8: add r8d, eax
    *(bytes<0>*)<sym> = t785;

    // 0x142738af3: cmp dword ptr [rbp - 0x98], eax
    *(bytes<0>*)<sym> = t786;

    // 0x142738aff: test dword ptr [rbp - 0x1a8], 0x7ff
    *(bytes<0>*)<sym> = t787;

    // 0x142738b0c: and eax, dword ptr [rbp - 0x280]
    *(bytes<0>*)<sym> = t788;

    // 0x142738b12: or eax, r8d
    *(bytes<0>*)<sym> = t789;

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
    *(uint64_t*)0x7fff001ff008 = v16444;

    // 0x142738b5b: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142738bd7: shr r15d, 0xa
    *(bytes<0>*)<sym> = t790;

    // 0x142738bdb: lea ecx, [r15 + rdi*2]
    *(bytes<0>*)<sym> = t791;

    // 0x142738bdf: and ecx, 0x16d
    *(bytes<0>*)<sym> = t792;

    // 0x142738be7: mov esi, dword ptr [rbp - 0xc]
    *(bytes<0>*)<sym> = t740;

    // 0x142738bf6: and edx, esi
    *(bytes<0>*)<sym> = t793;

    // 0x142738c00: cmp bx, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t794;

    // 0x142738c0b: or esi, edx
    *(bytes<0>*)<sym> = t795;

    // 0x142738c0d: add esi, ecx
    *(bytes<0>*)<sym> = t796;

    // 0x142738c0f: add edi, eax
    *(bytes<0>*)<sym> = t797;

    // 0x142738c11: sub edi, esi
    *(bytes<0>*)<sym> = t798;

    // 0x142738c1f: and ecx, eax
    *(bytes<0>*)<sym> = t799;

    // 0x142738c21: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t800;
    *(uint8_t*)0x7fff001fee0e = t801;
    *(uint8_t*)0x7fff001fee0d = t802;
    *(uint8_t*)0x7fff001fee0c = t803;
    *(uint8_t*)0x7fff001fee0b = t804;
    *(uint8_t*)0x7fff001fee0a = t805;
    *(uint8_t*)0x7fff001fee09 = t806;
    *(uint64_t*)0x7fff001fee08 = v16797;

    // 0x142738c77: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xf5;
    *(uint8_t*)0x7fff001fed8e = 0xd3;
    *(uint8_t*)0x7fff001fed8d = 0xb3;
    *(uint8_t*)0x7fff001fed8c = 0xf0;
    *(uint8_t*)0x7fff001fed8b = 0xf7;
    *(uint8_t*)0x7fff001fed8a = 0x52;
    *(uint8_t*)0x7fff001fed89 = 0x63;
    *(uint64_t*)0x7fff001fed88 = v16888;

    // 0x142738d5b: shl r14d, 0x16
    *(bytes<0>*)<sym> = t807;

    // 0x142738d5f: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t808;
    *(uint8_t*)0x7fff001fed96 = t809;
    *(uint8_t*)0x7fff001fed95 = t810;
    *(uint8_t*)0x7fff001fed94 = t811;
    *(uint8_t*)0x7fff001fed93 = t812;
    *(uint8_t*)0x7fff001fed92 = t813;
    *(uint8_t*)0x7fff001fed91 = t814;
    *(uint64_t*)0x7fff001fed90 = v17150;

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
    *(uint64_t*)0x7fff001fed60 = v17194;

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
    *(uint64_t*)0x7fff001fedb0 = v17310;

    // 0x142738eed: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17608;

    // 0x142738ef7: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17630;

    // 0x142738f31: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x71;
    *(uint8_t*)0x7fff001fecf6 = 0xf;
    *(uint8_t*)0x7fff001fecf5 = 0xa;
    *(uint8_t*)0x7fff001fecf4 = 0x44;
    *(uint8_t*)0x7fff001fecf3 = 0x16;
    *(uint8_t*)0x7fff001fecf2 = 0xe0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v17699;

    // 0x142738f49: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v17727;

    // 0x142739018: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17957;

    // 0x142739077: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1ca7cf05b6e63b51;

    // 0x1427390ac: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18136;

    // 0x1427390ba: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x2a;
    *(uint8_t*)0x7fff001fed06 = 0xb8;
    *(uint8_t*)0x7fff001fed05 = 0x2d;
    *(uint8_t*)0x7fff001fed04 = 0x5c;
    *(uint8_t*)0x7fff001fed03 = 0x4e;
    *(uint8_t*)0x7fff001fed02 = 0xe9;
    *(uint8_t*)0x7fff001fed01 = 0xd3;
    *(uint64_t*)0x7fff001fed00 = v18165;

    // 0x14273910b: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v18257;

    // 0x1427391b4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18446;

    // 0x142739200: cmp r12, rcx
    *(bytes<0>*)<sym> = t815;

    // 0x14273920e: lea ecx, [rdx + rcx - 0x52800000]
    *(bytes<0>*)<sym> = t816;

    // 0x142739215: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = t817;
    *(uint8_t*)0x7fff001fed92 = t818;
    *(uint8_t*)0x7fff001fed91 = t819;
    *(uint32_t*)0x7fff001fed90 = v18551;

    // 0x142739257: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t820;
    *(uint8_t*)0x7fff001fee0e = t821;
    *(uint8_t*)0x7fff001fee0d = t822;
    *(uint8_t*)0x7fff001fee0c = t823;
    *(uint8_t*)0x7fff001fee0b = t824;
    *(uint8_t*)0x7fff001fee0a = t825;
    *(uint8_t*)0x7fff001fee09 = t826;
    *(uint64_t*)0x7fff001fee08 = v18625;

    // 0x142739299: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v18574;

    // 0x1427392a7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x5b;
    *(uint8_t*)0x7fff001fedde = 0x37;
    *(uint8_t*)0x7fff001feddd = 0x98;
    *(uint8_t*)0x7fff001feddc = 0xb7;
    *(uint8_t*)0x7fff001feddb = 0x9c;
    *(uint8_t*)0x7fff001fedda = 0x20;
    *(uint8_t*)0x7fff001fedd9 = 0xc8;
    *(uint64_t*)0x7fff001fedd8 = v18752;

    // 0x1427392cd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18789;

    // 0x142739300: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v18869;

    // 0x14273930c: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v18887;

    // 0x142739313: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t827;
    *(uint8_t*)0x7fff001fec6e = t828;
    *(uint8_t*)0x7fff001fec6d = t829;
    *(uint8_t*)0x7fff001fec6c = t830;
    *(uint8_t*)0x7fff001fec6b = t831;
    *(uint8_t*)0x7fff001fec6a = t832;
    *(uint8_t*)0x7fff001fec69 = t833;
    *(uint64_t*)0x7fff001fec68 = v18909;

    // 0x142739355: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273935e: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14273937c: mov dword ptr [r8 + r10], ebx
    *(uint8_t*)0x7fff001fed53 = t817;
    *(uint8_t*)0x7fff001fed52 = t818;
    *(uint8_t*)0x7fff001fed51 = t819;
    *(uint32_t*)0x7fff001fed50 = v18551;

    // 0x142739380: cmp rax, r11
    *(bytes<0>*)<sym> = v18932;

    // 0x142739386: cmp rax, rdx
    *(bytes<0>*)<sym> = v18932;

    // 0x14273939f: mov dword ptr [rax + rdx], edi
    *(uint8_t*)0x7fff001fed53 = 0xc6;
    *(uint8_t*)0x7fff001fed52 = 0x59;
    *(uint8_t*)0x7fff001fed51 = 0xdb;
    *(uint32_t*)0x7fff001fed50 = 0xc659dba4;

    // 0x142739400: mov eax, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t594;

    // 0x14273941b: and edx, 0x2813f39
    *(bytes<0>*)<sym> = t834;

    // 0x142739421: add edx, edx
    *(bytes<0>*)<sym> = t835;

    // 0x14273944a: cmp r9, r8
    *(bytes<0>*)<sym> = t836;

    // 0x142739454: cmp rcx, r9
    *(bytes<0>*)<sym> = t837;

    // 0x14273945b: cmp rax, r13
    *(bytes<0>*)<sym> = v19202;

    // 0x14273945e: adc r10d, 0
    *(bytes<0>*)<sym> = t838;

    // 0x142739462: cmp rax, rsi
    *(bytes<0>*)<sym> = t839;

    // 0x142739465: sbb r10d, r8d
    *(bytes<0>*)<sym> = t840;

    // 0x142739597: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427395a0: cmp rax, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427395a7: cmp r13, rdi
    *(bytes<0>*)<sym> = v19650;

    // 0x1427395ad: cmp r13, rsi
    *(bytes<0>*)<sym> = v19650;

    // 0x1427395bb: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = 0x5b;
    *(uint8_t*)0x7fff001fee46 = 0x37;
    *(uint8_t*)0x7fff001fee45 = 0x98;
    *(uint8_t*)0x7fff001fee44 = 0xb7;
    *(uint8_t*)0x7fff001fee43 = 0x9c;
    *(uint8_t*)0x7fff001fee42 = 0x20;
    *(uint8_t*)0x7fff001fee41 = 0xc8;
    *(uint64_t*)0x7fff001fee40 = v19759;

    // 0x1427395c6: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t841;
    *(uint8_t*)0x7fff001fee4e = t842;
    *(uint8_t*)0x7fff001fee4d = t843;
    *(uint8_t*)0x7fff001fee4c = t844;
    *(uint8_t*)0x7fff001fee4b = t845;
    *(uint8_t*)0x7fff001fee4a = t846;
    *(uint8_t*)0x7fff001fee49 = t847;
    *(uint64_t*)0x7fff001fee48 = v19772;

    // 0x1427395ca: mov qword ptr [r13 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t848;
    *(uint8_t*)0x7fff001fee76 = t849;
    *(uint8_t*)0x7fff001fee75 = t850;
    *(uint8_t*)0x7fff001fee74 = t851;
    *(uint8_t*)0x7fff001fee73 = t852;
    *(uint8_t*)0x7fff001fee72 = t853;
    *(uint8_t*)0x7fff001fee71 = t854;
    *(uint64_t*)0x7fff001fee70 = v19191;

    // 0x1427395ce: mov qword ptr [r13 + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t855;
    *(uint8_t*)0x7fff001fef2e = t856;
    *(uint8_t*)0x7fff001fef2d = t857;
    *(uint8_t*)0x7fff001fef2c = t858;
    *(uint8_t*)0x7fff001fef2b = t859;
    *(uint8_t*)0x7fff001fef2a = t860;
    *(uint8_t*)0x7fff001fef29 = t861;
    *(uint64_t*)0x7fff001fef28 = v19604;

    // 0x1427395d5: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x1;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v19691;

    // 0x1427395dc: mov qword ptr [r13 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x7f;
    *(uint8_t*)0x7fff001fef44 = 0xff;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x1f;
    *(uint8_t*)0x7fff001fef41 = 0xf0;
    *(uint64_t*)0x7fff001fef40 = v19585;

    // 0x142739639: mov qword ptr [r13 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v19926;

    // 0x142739724: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t862;
    *(uint8_t*)0x7fff001fefb6 = t863;
    *(uint8_t*)0x7fff001fefb5 = t864;
    *(uint8_t*)0x7fff001fefb4 = t865;
    *(uint8_t*)0x7fff001fefb3 = t866;
    *(uint8_t*)0x7fff001fefb2 = t867;
    *(uint8_t*)0x7fff001fefb1 = t868;
    *(uint64_t*)0x7fff001fefb0 = v20147;

    // 0x1427397c9: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x2f;
    *(uint8_t*)0x7fff001fefde = 0xbc;
    *(uint8_t*)0x7fff001fefdd = 0xaf;
    *(uint8_t*)0x7fff001fefdc = 0xab;
    *(uint8_t*)0x7fff001fefdb = 0x7e;
    *(uint8_t*)0x7fff001fefda = 0xb2;
    *(uint8_t*)0x7fff001fefd9 = 0x8e;
    *(uint64_t*)0x7fff001fefd8 = v20328;

    // 0x14273983f: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v20447;

    // 0x1403d7c2c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x7c;
    *(uint64_t*)0x7fff001fee38 = 0x1403d7c31;

    // 0x1403d7c39: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x7c;
    *(uint64_t*)0x7fff001feff8 = 0x1403d7c3d;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t869;
    *(uint8_t*)0x7fff001feff6 = t870;
    *(uint8_t*)0x7fff001feff5 = t871;
    *(uint8_t*)0x7fff001feff4 = t872;
    *(uint8_t*)0x7fff001feff3 = t873;
    *(uint8_t*)0x7fff001feff2 = t874;
    *(uint8_t*)0x7fff001feff1 = t875;
    *(uint64_t*)0x7fff001feff0 = v20630;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t876;
    *(uint8_t*)0x7fff001fefee = t877;
    *(uint8_t*)0x7fff001fefed = t878;
    *(uint8_t*)0x7fff001fefec = t879;
    *(uint8_t*)0x7fff001fefeb = t880;
    *(uint8_t*)0x7fff001fefea = t881;
    *(uint8_t*)0x7fff001fefe9 = t882;
    *(uint64_t*)0x7fff001fefe8 = v20662;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t883;
    *(uint8_t*)0x7fff001fefe6 = t884;
    *(uint8_t*)0x7fff001fefe5 = t885;
    *(uint8_t*)0x7fff001fefe4 = t886;
    *(uint8_t*)0x7fff001fefe3 = t887;
    *(uint8_t*)0x7fff001fefe2 = t888;
    *(uint8_t*)0x7fff001fefe1 = t889;
    *(uint64_t*)0x7fff001fefe0 = v20660;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;
```
