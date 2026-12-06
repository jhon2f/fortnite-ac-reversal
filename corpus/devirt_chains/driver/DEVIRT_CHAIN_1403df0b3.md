# Devirtualized pseudocode — chain driver_1403df0b3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403df0b3` |
| seed | `0x64a7794628e8c5b3` |
| insns_emulated | `4000` |
| expected_insns | `772` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 722 |
| raw mem_writes | 7484 |
| stmts after lifting | 8206 |
| constant-only writes before fold | 7445 |
| constant-only writes after fold  | 7445 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 6866 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.27 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff080
   rdx = 0xf001f
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x18be
```

## CSE common sub-expressions

```
    t1 = (v3588 ^ v3586)
    t2 = (v3590 * v3586)
    t3 = (v3601 >> 0x3c)
    t4 = (v3610 >> 0x20)
    t5 = (v3612 >> (zext<64>(extract<7:0>(v3603)) & 0x3f))
    t6 = (v3619 ^ v3597)
    t7 = (v3626 * v3586)
    t8 = (v3639 ^ v3637)
    t9 = (v3641 * v3637)
   t10 = (v3652 >> 0x3c)
   t11 = (v3661 >> 0x20)
   t12 = (v3663 >> (zext<64>(extract<7:0>(v3654)) & 0x3f))
   t13 = (v3670 ^ v3648)
   t14 = (v3677 * v3637)
   t15 = (v3684 ^ v3633)
   t16 = (v3695 ^ v3688)
   t17 = (v3706 ^ v3704)
   t18 = (v3708 * v3704)
   t19 = (v3719 >> 0x3c)
   t20 = (v3728 >> 0x20)
   t21 = (v3730 >> (zext<64>(extract<7:0>(v3721)) & 0x3f))
   t22 = (v3737 ^ v3715)
   t23 = (v3744 * v3704)
   t24 = (v3751 ^ v3633)
   t25 = (v3764 ^ v3762)
   t26 = (v3766 * v3762)
   t27 = (v3777 >> 0x3c)
   t28 = (v3786 >> 0x20)
   t29 = (v3788 >> (zext<64>(extract<7:0>(v3779)) & 0x3f))
   t30 = (v3802 ^ v3755)
   t31 = (v3804 | v3697)
   t32 = (v3795 ^ v3773)
   t33 = (v3818 * v3762)
   t34 = (v3825 ^ v3633)
   t35 = (v3836 ^ v3829)
   t36 = (v3838 | v3811)
   t37 = concat(0x0, ((v3868 == 1) ? 0x1 : 0x0))
   t38 = concat(extract<63:8>(v3863), 0x1)
   t39 = concat(extract<63:8>(v3811), 0x1)
   t40 = concat(extract<63:8>(v3829), 0x0)
   t41 = zext<?>(v3906)
   t42 = zext<?>(v3909)
   t43 = (v3910 | v3928)
   t44 = concat(extract<63:8>(v3811), 0x0)
   t45 = (v3999 * v3981)
   t46 = (v4005 + v4001)
   t47 = zext<?>(v4241)
   t48 = concat(extract<63:8>(v4242), 0x1)
   t49 = (v4125 - v4211)
   t50 = (v4538 - v4534)
   t51 = -(v4840)
   t52 = (v3584 ^ v5084)
   t53 = (v5086 * v5084)
   t54 = (v5097 >> 0x3c)
   t55 = (v5106 >> 0x20)
   t56 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
   t57 = (v5115 ^ v5093)
   t58 = (v5122 * v5084)
   t59 = (v5129 ^ v3633)
   t60 = (v5133 - v5034)
   t61 = (v5152 - v5140)
   t62 = (v5168 + v5160)
   t63 = (v5170 * v3910)
   t64 = (v5204 + v5212)
   t65 = (v5371 * v3941)
   t66 = (v5411 * v4099)
   t67 = zext<?>(v5419)
   t68 = zext<?>(v5422)
   t69 = zext<?>(v5430)
   t70 = zext<?>(v5439)
   t71 = zext<?>(v5444)
   t72 = zext<?>(v5452)
   t73 = zext<?>(v5461)
   t74 = zext<?>(v5464)
   t75 = zext<?>(v5473)
   t76 = (v5481 >> 0x17)
   t77 = (v5490 >> 0x16)
   t78 = zext<?>(v5499)
   t79 = concat(0x0, ((v5516 == 1) ? 0x1 : 0x0))
   t80 = concat(0x0, (((~(v5533) & ~(v5537)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v5541)
   t82 = zext<?>(v5552)
   t83 = zext<?>(v5557)
   t84 = zext<?>(v5565)
   t85 = zext<?>(v5574)
   t86 = zext<?>(v5583)
   t87 = (v5575 << 0x17)
   t88 = (v5474 | v5591)
   t89 = (v5605 >> 0x2e)
   t90 = (v5413 >> 0x2d)
   t91 = zext<?>(v5621)
   t92 = concat(0x0, ((v5638 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((v5658 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v5662)
   t95 = zext<?>(v5670)
   t96 = concat(0x0, (((~(v5687) & ~(v5691)) == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v5719)
   t98 = zext<?>(v5727)
   t99 = concat(0x0, ((v5748 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5752)
  t101 = zext<?>(v5760)
  t102 = zext<?>(v5768)
  t103 = zext<?>(v5777)
  t104 = zext<?>(v5786)
  t105 = zext<?>(v5795)
  t106 = (v5796 << 0x2e)
  t107 = (v5598 & v5811)
  t108 = (v5813 | v5804)
  t109 = (v5827 - v5820)
  t110 = (v5829 * v5837)
  t111 = (v5839 + v5820)
  t112 = (v5820 - v5851)
  t113 = -(v5851)
  t114 = (v5851 + v5863)
  t115 = (v5869 - v5863)
  t116 = (v5885 * v5893)
  t117 = (v5895 + v5877)
  t118 = (v5929 - v5922)
  t119 = (v5939 + v5931)
  t120 = (v5941 * v5837)
  t121 = (v5951 + v5959)
  t122 = (v5984 * v5837)
  t123 = (v5988 + v4602)
  t124 = (v6017 + v6101)
  t125 = (v4166 + v4863)
  t126 = (v6113 - v6101)
  t127 = (v6115 * v5893)
  t128 = (v6123 + v6105)
  t129 = (v6163 * v6183)
  t130 = (v6175 + v6203)
  t131 = -(v6203)
  t132 = (v6215 * v5893)
  t133 = (v6223 + v6207)
  t134 = zext<?>(v6306)
  t135 = zext<?>(v6309)
  t136 = zext<?>(v6317)
  t137 = concat(extract<63:8>(v6318), 0x1)
  t138 = (v6290 * v6363)
  t139 = (v6374 + v6259)
  t140 = (v6276 + zext<?>(v6380))
  t141 = (v6394 + v6378)
  t142 = ((v6404 + v6386) + zext<?>(v6398))
  t143 = -(v6436)
  t144 = (v6454 - v6436)
  t145 = (v6436 + v6448)
  t146 = (v6461 - v6448)
  t147 = (v6485 + v6477)
  t148 = (v6487 * v5893)
  t149 = (v6495 + v6469)
  t150 = (v6665 * v3910)
  t151 = (v6701 + v6673)
  t152 = (v6717 + v6709)
  t153 = (v6719 + v5216)
  t154 = zext<?>(v6817)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = ((v3868 == 1) ? 0x1 : 0x0)
  t240 = extract<31:0>(v3870)
  t241 = (v3906 & 0x1)
  t242 = extract<63:56>(v3910)
  t243 = extract<55:48>(v3910)
  t244 = extract<47:40>(v3910)
  t245 = extract<39:32>(v3910)
  t246 = extract<31:24>(v3909)
  t247 = extract<23:16>(v3909)
  t248 = extract<15:8>(v3909)
  t249 = extract<63:56>(v3941)
  t250 = extract<55:48>(v3941)
  t251 = extract<47:40>(v3941)
  t252 = extract<39:32>(v3941)
  t253 = extract<31:24>(v3941)
  t254 = extract<23:16>(v3941)
  t255 = extract<15:8>(v3941)
  t256 = extract<63:56>(v3981)
  t257 = extract<55:48>(v3981)
  t258 = extract<47:40>(v3981)
  t259 = extract<39:32>(v3981)
  t260 = extract<31:24>(v3981)
  t261 = extract<23:16>(v3981)
  t262 = extract<15:8>(v3981)
  t263 = extract<63:56>(v4045)
  t264 = extract<55:48>(v4045)
  t265 = extract<47:40>(v4045)
  t266 = extract<39:32>(v4045)
  t267 = extract<31:24>(v4045)
  t268 = extract<23:16>(v4045)
  t269 = extract<15:8>(v4045)
  t270 = extract<63:56>(v4058)
  t271 = extract<55:48>(v4058)
  t272 = extract<47:40>(v4058)
  t273 = extract<39:32>(v4058)
  t274 = extract<31:24>(v4058)
  t275 = extract<23:16>(v4058)
  t276 = extract<15:8>(v4058)
  t277 = extract<63:56>(v4071)
  t278 = extract<55:48>(v4071)
  t279 = extract<47:40>(v4071)
  t280 = extract<39:32>(v4071)
  t281 = extract<31:24>(v4071)
  t282 = extract<23:16>(v4071)
  t283 = extract<15:8>(v4071)
  t284 = extract<63:56>(v4086)
  t285 = extract<55:48>(v4086)
  t286 = extract<47:40>(v4086)
  t287 = extract<39:32>(v4086)
  t288 = extract<31:24>(v4086)
  t289 = extract<23:16>(v4086)
  t290 = extract<15:8>(v4086)
  t291 = extract<63:56>(v4099)
  t292 = extract<55:48>(v4099)
  t293 = extract<47:40>(v4099)
  t294 = extract<39:32>(v4099)
  t295 = extract<31:24>(v4099)
  t296 = extract<23:16>(v4099)
  t297 = extract<15:8>(v4099)
  t298 = extract<63:56>(v4112)
  t299 = extract<55:48>(v4112)
  t300 = extract<47:40>(v4112)
  t301 = extract<39:32>(v4112)
  t302 = extract<31:24>(v4112)
  t303 = extract<23:16>(v4112)
  t304 = extract<15:8>(v4112)
  t305 = extract<63:56>(v4153)
  t306 = extract<55:48>(v4153)
  t307 = extract<47:40>(v4153)
  t308 = extract<39:32>(v4153)
  t309 = extract<31:24>(v4153)
  t310 = extract<23:16>(v4153)
  t311 = extract<15:8>(v4153)
  t312 = extract<63:56>(v4166)
  t313 = extract<55:48>(v4166)
  t314 = extract<47:40>(v4166)
  t315 = extract<39:32>(v4166)
  t316 = extract<31:24>(v4166)
  t317 = extract<23:16>(v4166)
  t318 = extract<15:8>(v4166)
  t319 = extract<31:0>(v3890)
  t320 = extract<63:56>(v4863)
  t321 = extract<55:48>(v4863)
  t322 = extract<47:40>(v4863)
  t323 = extract<39:32>(v4863)
  t324 = extract<31:24>(v4863)
  t325 = extract<23:16>(v4863)
  t326 = extract<15:8>(v4863)
  t327 = extract<63:56>((v4166 + v4863))
  t328 = extract<55:48>((v4166 + v4863))
  t329 = extract<47:40>((v4166 + v4863))
  t330 = extract<39:32>((v4166 + v4863))
  t331 = extract<31:24>((v4166 + v4863))
  t332 = extract<23:16>((v4166 + v4863))
  t333 = extract<15:8>((v4166 + v4863))
  t334 = extract<63:56>(v5216)
  t335 = extract<55:48>(v5216)
  t336 = extract<47:40>(v5216)
  t337 = extract<39:32>(v5216)
  t338 = extract<31:24>(v5216)
  t339 = extract<23:16>(v5216)
  t340 = extract<15:8>(v5216)
  t341 = extract<31:0>(v5413)
  t342 = (v5419 & 0x26720)
  t343 = (v5422 + v5422)
  t344 = extract<31:0>((v5413 + v5417))
  t345 = (v5439 & 0x7fffff)
  t346 = -(v5430)
  t347 = extract<31:0>((v5413 + v5453))
  t348 = (v5461 + 0x26720)
  t349 = (v5464 & 0x7fffff)
  t350 = (extract<31:0>(v5492) & 0x24ed6a)
  t351 = (v5444 - 0x26720)
  t352 = (v5473 - v5444)
  t353 = (extract<31:0>(v5483) + extract<31:0>(v5522))
  t354 = extract<31:0>((v5542 + v5550))
  t355 = (v5552 & 0x7fffff)
  t356 = (v5552 - v5499)
  t357 = (v5565 - extract<31:0>(v5539))
  t358 = (0x7fffff & v5574)
  t359 = (extract<31:0>(v5614) & 0xd6ff)
  t360 = (v5557 - 0x5276b5)
  t361 = (v5541 & 0x7fffff)
  t362 = (extract<31:0>(v5660) & extract<31:0>(v5522))
  t363 = (v5662 | extract<31:0>(v5644))
  t364 = (v5583 - v5557)
  t365 = extract<63:56>(v5693)
  t366 = extract<55:48>(v5693)
  t367 = extract<47:40>(v5693)
  t368 = extract<39:32>(v5693)
  t369 = extract<31:24>(v5693)
  t370 = extract<23:16>(v5693)
  t371 = extract<15:8>(v5693)
  t372 = extract<63:56>(v5383)
  t373 = extract<55:48>(v5383)
  t374 = extract<47:40>(v5383)
  t375 = extract<39:32>(v5383)
  t376 = extract<31:24>(v5383)
  t377 = extract<23:16>(v5383)
  t378 = extract<15:8>(v5383)
  t379 = (v5499 | extract<31:0>(v5539))
  t380 = -(v5719)
  t381 = (v5727 & 0x7fffff)
  t382 = (extract<31:0>(v5750) & extract<31:0>(v5539))
  t383 = (v5752 | extract<31:0>(v5717))
  t384 = (v5760 + v5621)
  t385 = (v5670 + extract<31:0>(v5607))
  t386 = (v5777 - v5768)
  t387 = (v5786 + 0x6b7f)
  t388 = extract<63:56>(v5899)
  t389 = extract<55:48>(v5899)
  t390 = extract<47:40>(v5899)
  t391 = extract<39:32>(v5899)
  t392 = extract<31:24>(v5899)
  t393 = extract<23:16>(v5899)
  t394 = extract<15:8>(v5899)
  t395 = extract<63:56>(v5963)
  t396 = extract<55:48>(v5963)
  t397 = extract<47:40>(v5963)
  t398 = extract<39:32>(v5963)
  t399 = extract<31:24>(v5963)
  t400 = extract<23:16>(v5963)
  t401 = extract<15:8>(v5963)
  t402 = extract<63:56>(v5992)
  t403 = extract<55:48>(v5992)
  t404 = extract<47:40>(v5992)
  t405 = extract<39:32>(v5992)
  t406 = extract<31:24>(v5992)
  t407 = extract<23:16>(v5992)
  t408 = extract<15:8>(v5992)
  t409 = extract<63:56>(v6127)
  t410 = extract<55:48>(v6127)
  t411 = extract<47:40>(v6127)
  t412 = extract<39:32>(v6127)
  t413 = extract<31:24>(v6127)
  t414 = extract<23:16>(v6127)
  t415 = extract<15:8>(v6127)
  t416 = extract<63:56>(v6227)
  t417 = extract<55:48>(v6227)
  t418 = extract<47:40>(v6227)
  t419 = extract<39:32>(v6227)
  t420 = extract<31:24>(v6227)
  t421 = extract<23:16>(v6227)
  t422 = extract<15:8>(v6227)
  t423 = extract<63:56>(v5843)
  t424 = extract<55:48>(v5843)
  t425 = extract<47:40>(v5843)
  t426 = extract<39:32>(v5843)
  t427 = extract<31:24>(v5843)
  t428 = extract<23:16>(v5843)
  t429 = extract<15:8>(v5843)
  t430 = (v6306 | 0x81fefd0b)
  t431 = (v6309 & 0x1)
  t432 = extract<63:56>(v6406)
  t433 = extract<55:48>(v6406)
  t434 = extract<47:40>(v6406)
  t435 = extract<39:32>(v6406)
  t436 = extract<31:24>(v6406)
  t437 = extract<23:16>(v6406)
  t438 = extract<15:8>(v6406)
  t439 = extract<63:56>(v6396)
  t440 = extract<55:48>(v6396)
  t441 = extract<47:40>(v6396)
  t442 = extract<39:32>(v6396)
  t443 = extract<31:24>(v6396)
  t444 = extract<23:16>(v6396)
  t445 = extract<15:8>(v6396)
  t446 = extract<63:56>(v6499)
  t447 = extract<55:48>(v6499)
  t448 = extract<47:40>(v6499)
  t449 = extract<39:32>(v6499)
  t450 = extract<31:24>(v6499)
  t451 = extract<23:16>(v6499)
  t452 = extract<15:8>(v6499)
  t453 = concat(v6415, v6416, v6417, v6418, v6419, v6420, v6421, v6422, v6426, v6427, v6428, v6429, v6430, v6431, v6432, v6433)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14016d639: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14159dfd5: mov rbp, rsp
    rbp = v2770;

    // 0x14159dfe4: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14159dff0: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14159e048: imul rdx, r8
    rdx = v2882;

    // 0x14159e073: mov rdx, r10
    rdx = v2792;

    // 0x14159e07d: mov rcx, rdx
    rcx = v2954;

    // 0x14159e084: mov rsi, rdx
    rsi = v2954;

    // 0x14159e095: mov r8, rsi
    r8 = v2990;

    // 0x14159e0a2: mov rdx, r10
    rdx = v2792;

    // 0x14159e0ac: mov rcx, rdx
    rcx = v3007;

    // 0x14159e0b3: mov rsi, rdx
    rsi = v3007;

    // 0x14159e0c7: mov rdi, r8
    rdi = v2994;

    // 0x14159e0e1: mov rsi, r10
    rsi = v2792;

    // 0x14159e0eb: mov rcx, rsi
    rcx = v3076;

    // 0x14159e0f2: mov r8, rsi
    r8 = v3076;

    // 0x14159e129: mov rsi, r10
    rsi = v2792;

    // 0x14159e133: mov rcx, rsi
    rcx = v3170;

    // 0x14159e13a: mov r8, rsi
    r8 = v3170;

    // 0x14159e160: mov r8, rdx
    r8 = v3234;

    // 0x14159e16d: mov rsi, r10
    rsi = v2792;

    // 0x14159e177: mov rcx, rsi
    rcx = v3249;

    // 0x14159e17e: mov rdi, rsi
    rdi = v3249;

    // 0x14159e1a0: mov rdx, r10
    rdx = v2792;

    // 0x14159e1aa: mov rcx, rdx
    rcx = v3318;

    // 0x14159e1b1: mov rsi, rdx
    rsi = v3318;

    // 0x14159e1eb: mov rdx, r10
    rdx = v2792;

    // 0x14159e1fc: mov rcx, rdx
    rcx = v3420;

    // 0x14159e203: mov rsi, rdx
    rsi = v3420;

    // 0x14159e23a: mov rdx, r10
    rdx = v2792;

    // 0x14159e244: mov rcx, rdx
    rcx = v3513;

    // 0x14159e24b: mov rsi, rdx
    rsi = v3513;

    // 0x14159e274: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x14159e286: mov r11, r15
    r11 = v3584;

    // 0x14159e289: xor r11, rax
    r11 = t1;

    // 0x14159e28c: imul r11, rax
    r11 = t2;

    // 0x14159e290: mov rcx, r11
    rcx = v3597;

    // 0x14159e293: shr rcx, 0x3c
    rcx = t3;

    // 0x14159e297: mov rbx, r11
    rbx = v3597;

    // 0x14159e29a: shr rbx, 0x20
    rbx = t4;

    // 0x14159e29e: shr rbx, cl
    rbx = t5;

    // 0x14159e2a1: xor rbx, r11
    rbx = t6;

    // 0x14159e2a4: imul rbx, rax
    rbx = t7;

    // 0x14159e2b2: mov r11, r15
    r11 = v3584;

    // 0x14159e2b5: xor r11, rax
    r11 = t8;

    // 0x14159e2b8: imul r11, rax
    r11 = t9;

    // 0x14159e2bc: mov rcx, r11
    rcx = v3648;

    // 0x14159e2bf: shr rcx, 0x3c
    rcx = t10;

    // 0x14159e2c3: mov r14, r11
    r14 = v3648;

    // 0x14159e2c6: shr r14, 0x20
    r14 = t11;

    // 0x14159e2ca: shr r14, cl
    r14 = t12;

    // 0x14159e2cd: xor r14, r11
    r14 = t13;

    // 0x14159e2d0: imul r14, rax
    r14 = t14;

    // 0x14159e2d4: xor r14, rbx
    r14 = t15;

    // 0x14159e2e1: xor rax, r14
    rax = t16;

    // 0x14159e2ee: mov r13, r15
    r13 = v3584;

    // 0x14159e2f1: xor r13, r14
    r13 = t17;

    // 0x14159e2f4: imul r13, r14
    r13 = t18;

    // 0x14159e2f8: mov rcx, r13
    rcx = v3715;

    // 0x14159e2fb: shr rcx, 0x3c
    rcx = t19;

    // 0x14159e2ff: mov r11, r13
    r11 = v3715;

    // 0x14159e302: shr r11, 0x20
    r11 = t20;

    // 0x14159e306: shr r11, cl
    r11 = t21;

    // 0x14159e309: xor r11, r13
    r11 = t22;

    // 0x14159e30c: imul r11, r14
    r11 = t23;

    // 0x14159e310: xor r11, rbx
    r11 = t24;

    // 0x14159e31d: mov rsi, r15
    rsi = v3584;

    // 0x14159e320: xor rsi, r14
    rsi = t25;

    // 0x14159e323: imul rsi, r14
    rsi = t26;

    // 0x14159e327: mov rcx, rsi
    rcx = v3773;

    // 0x14159e32a: shr rcx, 0x3c
    rcx = t27;

    // 0x14159e32e: mov r13, rsi
    r13 = v3773;

    // 0x14159e331: shr r13, 0x20
    r13 = t28;

    // 0x14159e335: shr r13, cl
    r13 = t29;

    // 0x14159e342: xor rcx, r11
    rcx = t30;

    // 0x14159e345: or rcx, rax
    rcx = t31;

    // 0x14159e348: xor r13, rsi
    r13 = t32;

    // 0x14159e34b: imul r13, r14
    r13 = t33;

    // 0x14159e34f: xor r13, rbx
    r13 = t34;

    // 0x14159e35c: xor rax, r13
    rax = t35;

    // 0x14159e35f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2930;

    // 0x14159e36b: or rax, rcx
    rax = t36;

    // 0x14159e36e: sete r11b
    r11 = t37;

    // 0x14159e376: mov al, byte ptr [rbp - 2]
    rax = t38;

    // 0x14159e379: or al, byte ptr [rbp - 3]
    rax = t38;

    // 0x14159e37c: mov cl, byte ptr [rbp - 4]
    rcx = t39;

    // 0x14159e37f: mov r13b, byte ptr [rbp - 1]
    r13 = t40;

    // 0x14159e383: or cl, r13b
    rcx = t39;

    // 0x14159e386: or cl, al
    rcx = t39;

    // 0x14159e388: mov eax, r11d
    rax = t41;

    // 0x14159e38b: and eax, edi
    rax = t42;

    // 0x14159e39f: or rax, rsi
    rax = t43;

    // 0x14159e3af: and cl, dl
    rcx = t44;

    // 0x14159e3b4: or rcx, rax
    rcx = v3941;

    // 0x14159e3c8: imul rax, rcx
    rax = t45;

    // 0x14159e3d6: add rcx, rax
    rcx = t46;

    // 0x14159e3f2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14159e3fd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14159e409: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14159e415: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14159e421: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x14159e429: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14159e435: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14159e444: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14159e453: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14159e479: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14159e488: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14159e49e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2894;

    // 0x14159e4ba: mov rsi, rdx
    rsi = v4211;

    // 0x14159e4d0: mov esi, r13d
    rsi = t47;

    // 0x14159e4d3: or sil, dil
    rsi = t48;

    // 0x14159e4da: imul rsi, r11
    rsi = v4233;

    // 0x14159e4e1: mov r13, r14
    r13 = v4084;

    // 0x14159e506: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x14159e50a: mov r8, rax
    r8 = v4299;

    // 0x14159e541: imul r11, rdi
    r11 = v4321;

    // 0x14159e566: imul r11, rdi
    r11 = v4393;

    // 0x14159e59a: imul r11, rdi
    r11 = v4448;

    // 0x14159e5be: mov r11, r13
    r11 = v4265;

    // 0x14159e5db: mov r14, qword ptr [rbp - 0x10]
    r14 = v2849;

    // 0x14159e5df: imul rsi, r14
    rsi = v4524;

    // 0x14159e5e3: sub rcx, rdx
    rcx = t49;

    // 0x14159e5e6: sub rcx, rsi
    rcx = t50;

    // 0x14159e5ec: imul rcx, rdi
    rcx = v4546;

    // 0x14159e605: mov r10, r9
    r10 = v2807;

    // 0x14159e643: imul rsi, r14
    rsi = v4625;

    // 0x14159e66a: mov rsi, r11
    rsi = v4566;

    // 0x14159e68a: imul r11, rdi
    r11 = v4709;

    // 0x14159e691: imul rax, rdi
    rax = v4672;

    // 0x14159e6a3: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2792;

    // 0x14159e6aa: mov rsi, r8
    rsi = v4756;

    // 0x14159e6b4: mov rcx, rsi
    rcx = v4767;

    // 0x14159e6bb: mov r9, rsi
    r9 = v4767;

    // 0x14159e6d0: mov rdx, r9
    rdx = v4807;

    // 0x14159e6d7: mov r13, qword ptr [rbp - 0x30]
    r13 = v3480;

    // 0x14159e6df: mov rax, qword ptr [rbp - 0x68]
    rax = v3278;

    // 0x14159e6e3: mov rdi, rax
    rdi = v4836;

    // 0x14159e6e6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4086;

    // 0x14159e700: sub rsi, rcx
    rsi = t51;

    // 0x14159e72c: sub rax, r9
    rax = v4922;

    // 0x14159e72f: imul rax, rsi
    rax = v4924;

    // 0x14159e733: mov r11, rsi
    r11 = v4915;

    // 0x14159e74a: mov rdx, rsi
    rdx = v4965;

    // 0x14159e757: mov rdi, r8
    rdi = v4756;

    // 0x14159e761: mov rcx, rdi
    rcx = v4985;

    // 0x14159e768: mov r13, r12
    r13 = v2673;

    // 0x14159e76b: mov r12, rdi
    r12 = v4985;

    // 0x14159e772: shr r12, cl
    r12 = v5002;

    // 0x14159e780: add rax, r9
    rax = v4932;

    // 0x14159e783: mov rcx, r12
    rcx = v5027;

    // 0x14159e7a7: sub r8, rdi
    r8 = v5068;

    // 0x14159e7b4: xor r15, rsi
    r15 = t52;

    // 0x14159e7b7: imul r15, rsi
    r15 = t53;

    // 0x14159e7bb: mov rcx, r15
    rcx = v5093;

    // 0x14159e7be: shr rcx, 0x3c
    rcx = t54;

    // 0x14159e7c2: mov r9, r15
    r9 = v5093;

    // 0x14159e7c5: shr r9, 0x20
    r9 = t55;

    // 0x14159e7c9: shr r9, cl
    r9 = t56;

    // 0x14159e7cc: xor r9, r15
    r9 = t57;

    // 0x14159e7cf: imul r9, rsi
    r9 = t58;

    // 0x14159e7d3: xor r9, rbx
    r9 = t59;

    // 0x14159e7d6: imul r8, qword ptr [rbp - 0x98]
    r8 = v5076;

    // 0x14159e7de: sub r9, rax
    r9 = t60;

    // 0x14159e7e1: sub r9, rdi
    r9 = v5144;

    // 0x14159e7e4: sub r9, r8
    r9 = t61;

    // 0x14159e7f1: add rcx, r9
    rcx = t62;

    // 0x14159e7fb: add rax, rdi
    rax = v5178;

    // 0x14159e80e: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t63;

    // 0x14159e816: add rsi, rcx
    rsi = t64;

    // 0x14159e82d: mov rax, qword ptr [rbp - 0x18]
    rax = v4277;

    // 0x14159e834: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4045;

    // 0x14159e83b: sub r9, rax
    r9 = v5272;

    // 0x14159e84b: mov rdi, rdx
    rdi = v4972;

    // 0x14159e852: mov rcx, rdx
    rcx = v4972;

    // 0x14159e855: or rcx, r8
    rcx = v5284;

    // 0x14159e86d: sub rdx, rax
    rdx = v5337;

    // 0x14159e870: add rax, rcx
    rax = v5324;

    // 0x14159e873: sub rdx, rcx
    rdx = v5345;

    // 0x14159e883: imul r10, qword ptr [rbp - 0x78]
    r10 = t65;

    // 0x14159e888: add r10, rax
    r10 = v5379;

    // 0x14159e88b: or rdi, r11
    rdi = v4936;

    // 0x14159e8a0: imul r9, qword ptr [rbp - 0x88]
    r9 = t66;

    // 0x14159e8ad: mov ecx, r9d
    rcx = t67;

    // 0x14159e8b0: and ecx, eax
    rcx = t68;

    // 0x14159e8b2: add ecx, ecx
    rcx = t69;

    // 0x14159e8b4: lea edx, [r9 + rax]
    rdx = t70;

    // 0x14159e8be: and edx, r8d
    rdx = t71;

    // 0x14159e8c1: neg ecx
    rcx = t72;

    // 0x14159e8c3: lea r15d, [r9 + rcx]
    r15 = t73;

    // 0x14159e8c7: add r15d, 0x26720
    r15 = t74;

    // 0x14159e8ce: and r15d, r8d
    r15 = t75;

    // 0x14159e8d1: mov rdi, r9
    rdi = v5413;

    // 0x14159e8d4: shr rdi, 0x17
    rdi = t76;

    // 0x14159e8d8: mov rsi, r9
    rsi = v5413;

    // 0x14159e8db: shr rsi, 0x16
    rsi = t77;

    // 0x14159e8df: and esi, 0x24ed6a
    rsi = t78;

    // 0x14159e8e9: setb bl
    rbx = t79;

    // 0x14159e8f2: seta r14b
    r14 = t80;

    // 0x14159e8f6: add edi, ebx
    rdi = t81;

    // 0x14159e8fd: lea r11d, [rdi + rax]
    r11 = t82;

    // 0x14159e901: mov edx, r11d
    rdx = t82;

    // 0x14159e904: and edx, r8d
    rdx = t83;

    // 0x14159e907: sub r11d, esi
    r11 = t84;

    // 0x14159e90a: sub r11d, r14d
    r11 = t85;

    // 0x14159e90d: and r8d, r11d
    r8 = t86;

    // 0x14159e910: shl r11, 0x17
    r11 = t87;

    // 0x14159e914: or r15, r11
    r15 = t88;

    // 0x14159e917: mov r11, r9
    r11 = v5413;

    // 0x14159e91a: shr r11, 0x2e
    r11 = t89;

    // 0x14159e91e: shr r9, 0x2d
    r9 = t90;

    // 0x14159e922: and r9d, 0xd6ff
    r9 = t91;

    // 0x14159e92d: setb cl
    rcx = t92;

    // 0x14159e938: sete al
    rax = t93;

    // 0x14159e93b: and eax, ebx
    rax = t94;

    // 0x14159e93d: or eax, ecx
    rax = t95;

    // 0x14159e944: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5216;

    // 0x14159e950: seta cl
    rcx = t96;

    // 0x14159e953: or esi, r14d
    rsi = t97;

    // 0x14159e956: neg esi
    rsi = t98;

    // 0x14159e960: sete dl
    rdx = t99;

    // 0x14159e963: and edx, r14d
    rdx = t100;

    // 0x14159e966: or edx, ecx
    rdx = t101;

    // 0x14159e968: add edx, r9d
    rdx = t102;

    // 0x14159e96b: add eax, r11d
    rax = t103;

    // 0x14159e96e: sub eax, edx
    rax = t104;

    // 0x14159e970: add eax, 0x6b7f
    rax = t105;

    // 0x14159e975: shl rax, 0x2e
    rax = t106;

    // 0x14159e983: and r15, rsi
    r15 = t107;

    // 0x14159e986: or r15, rax
    r15 = t108;

    // 0x14159e989: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4112;

    // 0x14159e990: sub r8, r15
    r8 = t109;

    // 0x14159e993: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3981;

    // 0x14159e99a: imul r8, r9
    r8 = t110;

    // 0x14159e99e: add r8, r15
    r8 = t111;

    // 0x14159e9a1: mov rax, qword ptr [rbp - 0xe8]
    rax = v4058;

    // 0x14159e9a8: sub r15, rax
    r15 = t112;

    // 0x14159e9ab: mov r14, qword ptr [rbp - 0x20]
    r14 = v5391;

    // 0x14159e9af: imul r15, r14
    r15 = v5853;

    // 0x14159e9b3: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4340;

    // 0x14159e9ba: sub rcx, rax
    rcx = t113;

    // 0x14159e9bd: add rax, r15
    rax = t114;

    // 0x14159e9c0: sub rcx, r15
    rcx = t115;

    // 0x14159e9c3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3941;

    // 0x14159e9c7: imul rcx, rdi
    rcx = t116;

    // 0x14159e9cb: add rcx, rax
    rcx = t117;

    // 0x14159e9dc: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4581;

    // 0x14159e9e6: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4071;

    // 0x14159e9ed: sub rdx, rax
    rdx = t118;

    // 0x14159e9fa: add rcx, rdx
    rcx = t119;

    // 0x14159ea0a: imul rcx, r9
    rcx = t120;

    // 0x14159ea0e: add rdx, rcx
    rdx = t121;

    // 0x14159ea24: imul rax, r9
    rax = t122;

    // 0x14159ea28: add rax, qword ptr [rbp - 0xc8]
    rax = t123;

    // 0x14159ea45: add rax, qword ptr [rbp - 0x60]
    rax = v4086;

    // 0x14159ea49: mov r9, qword ptr [rbp - 0x18]
    r9 = v4277;

    // 0x14159ea4d: mov rcx, r9
    rcx = v6025;

    // 0x14159ea60: mov rdx, r9
    rdx = v6025;

    // 0x14159ea6a: add rdx, rcx
    rdx = v6078;

    // 0x14159ea6d: add rdx, qword ptr [rbp - 0x40]
    rdx = v4863;

    // 0x14159ea71: imul rdx, r14
    rdx = v6093;

    // 0x14159ea75: add rax, rdx
    rax = t124;

    // 0x14159ea78: mov rcx, qword ptr [rbp - 0x80]
    rcx = t125;

    // 0x14159ea7c: sub rcx, rdx
    rcx = t126;

    // 0x14159ea7f: imul rcx, rdi
    rcx = t127;

    // 0x14159ea83: add rcx, rax
    rcx = t128;

    // 0x14159ea8d: mov rax, qword ptr [rbp - 0x108]
    rax = v4015;

    // 0x14159ea9b: mov r10, qword ptr [rbp - 0x68]
    r10 = v3278;

    // 0x14159ea9f: mov rax, r10
    rax = v6159;

    // 0x14159eaa2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4099;

    // 0x14159eabb: add rcx, rsi
    rcx = v6163;

    // 0x14159eac8: imul rsi, rdx
    rsi = t129;

    // 0x14159eada: add rsi, rdx
    rsi = v6185;

    // 0x14159eadd: imul rsi, r14
    rsi = v6195;

    // 0x14159eae1: add rcx, rsi
    rcx = t130;

    // 0x14159eae4: sub rdx, rsi
    rdx = t131;

    // 0x14159eae7: imul rdx, rdi
    rdx = t132;

    // 0x14159eaeb: add rdx, rcx
    rdx = t133;

    // 0x14159eb09: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4140;

    // 0x14159eb1d: mov r9, qword ptr [rbp - 0x118]
    r9 = v4127;

    // 0x14159eb37: mov esi, dword ptr [rbp - 0x54]
    rsi = t134;

    // 0x14159eb3a: or esi, r11d
    rsi = t135;

    // 0x14159eb3d: and esi, dword ptr [rbp - 0x70]
    rsi = t136;

    // 0x14159eb40: mov r8d, esi
    r8 = t136;

    // 0x14159eb43: mov sil, byte ptr [rbp - 2]
    rsi = t137;

    // 0x14159eb47: or sil, byte ptr [rbp - 4]
    rsi = t137;

    // 0x14159eb57: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5284;

    // 0x14159eb5d: or ebx, r8d
    rbx = t136;

    // 0x14159eb64: imul rdx, rbx
    rdx = t138;

    // 0x14159eb68: add rdx, rax
    rdx = t139;

    // 0x14159eb6b: adc r9, rcx
    r9 = t140;

    // 0x14159eb78: add rax, rdx
    rax = t141;

    // 0x14159eb85: adc rcx, r9
    rcx = t142;

    // 0x14159eb96: mov rcx, qword ptr [rbp - 0x120]
    rcx = v4153;

    // 0x14159eb9d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4566;

    // 0x14159eba4: sub rdx, rcx
    rdx = t143;

    // 0x14159eba7: imul rdx, r14
    rdx = v6440;

    // 0x14159ebb8: sub rax, rcx
    rax = t144;

    // 0x14159ebbb: add rcx, rdx
    rcx = t145;

    // 0x14159ebbe: sub rax, rdx
    rax = t146;

    // 0x14159ebcb: add rdx, rax
    rdx = t147;

    // 0x14159ebce: imul rdx, rdi
    rdx = t148;

    // 0x14159ebd2: add rdx, rcx
    rdx = t149;

    // 0x14159ebee: sub r12, rax
    r12 = v5027;

    // 0x14159ebfe: add rax, qword ptr [rbp - 0x90]
    rax = v4032;

    // 0x14159ec12: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4972;

    // 0x14159ec1a: add rdx, rcx
    rdx = v6560;

    // 0x14159ec4a: add rdx, rcx
    rdx = v6605;

    // 0x14159ec4d: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v6607;

    // 0x14159ec5c: sub rcx, rsi
    rcx = v6619;

    // 0x14159ec5f: mov r8, rsi
    r8 = v6627;

    // 0x14159ec6f: imul rsi, qword ptr [rbp - 0x98]
    rsi = v6643;

    // 0x14159ec87: imul rdi, qword ptr [rbp - 0xa0]
    rdi = t150;

    // 0x14159ec8f: add rax, qword ptr [rbp - 0x100]
    rax = v4265;

    // 0x14159ec99: add rax, r8
    rax = v6685;

    // 0x14159ec9f: add rax, rdi
    rax = t151;

    // 0x14159ecac: add rcx, rax
    rcx = t152;

    // 0x14159ecaf: add rcx, qword ptr [rbp - 0x10]
    rcx = t153;

    // 0x14159ecb3: mov r12, r13
    r12 = v4998;

    // 0x14159ecbd: pop rbp
    rbp = v2057;

    // 0x140433b3e: mov rsp, r12
    rsp = v6735;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5383;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5899;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v5963;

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
    r9 = v6127;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6146;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6227;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v5843;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t154;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6499;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140433b4e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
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

    // 0x1403df0ca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14016d64a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14016d65b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14159dfd4: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14159dfec: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x14159e00f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x161486c9d2f3451d;

    // 0x14159e012: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14159e023: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x161486c9d2f3451e;

    // 0x14159e02a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x14159e04f: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2894;

    // 0x14159e05f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x6c0e9e1efc260c6;

    // 0x14159e065: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2930;

    // 0x14159e106: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3054;

    // 0x14159e15a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x329dcd38fb451e5d;

    // 0x14159e18b: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3278;

    // 0x14159e1d9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3376;

    // 0x14159e1dd: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14159e1ee: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x60;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x4;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x14159e217: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3303;

    // 0x14159e228: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3480;

    // 0x14159e22c: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14159e26c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3562;

    // 0x14159e270: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14159e372: mov dword ptr [rbp - 0x54], r11d
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t239;
    *(uint32_t*)0x7fff001feddc = t240;

    // 0x14159e388: mov eax, r11d
    *(bytes<0>*)<sym> = t240;

    // 0x14159e38b: and eax, edi
    *(bytes<0>*)<sym> = t241;

    // 0x14159e38d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t242;
    *(uint8_t*)0x7fff001fed96 = t243;
    *(uint8_t*)0x7fff001fed95 = t244;
    *(uint8_t*)0x7fff001fed94 = t245;
    *(uint8_t*)0x7fff001fed93 = t246;
    *(uint8_t*)0x7fff001fed92 = t247;
    *(uint8_t*)0x7fff001fed91 = t248;
    *(uint64_t*)0x7fff001fed90 = v3910;

    // 0x14159e398: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3928;

    // 0x14159e3a2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t249;
    *(uint8_t*)0x7fff001fedbe = t250;
    *(uint8_t*)0x7fff001fedbd = t251;
    *(uint8_t*)0x7fff001fedbc = t252;
    *(uint8_t*)0x7fff001fedbb = t253;
    *(uint8_t*)0x7fff001fedba = t254;
    *(uint8_t*)0x7fff001fedb9 = t255;
    *(uint64_t*)0x7fff001fedb8 = v3941;

    // 0x14159e3b7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t256;
    *(uint8_t*)0x7fff001fed46 = t257;
    *(uint8_t*)0x7fff001fed45 = t258;
    *(uint8_t*)0x7fff001fed44 = t259;
    *(uint8_t*)0x7fff001fed43 = t260;
    *(uint8_t*)0x7fff001fed42 = t261;
    *(uint8_t*)0x7fff001fed41 = t262;
    *(uint64_t*)0x7fff001fed40 = v3981;

    // 0x14159e3e2: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4015;

    // 0x14159e3f6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xf9;
    *(uint8_t*)0x7fff001feda6 = 0xc0;
    *(uint8_t*)0x7fff001feda5 = 0xbe;
    *(uint8_t*)0x7fff001feda4 = 0x78;
    *(uint8_t*)0x7fff001feda3 = 0x3;
    *(uint8_t*)0x7fff001feda2 = 0x14;
    *(uint8_t*)0x7fff001feda1 = 0x36;
    *(uint64_t*)0x7fff001feda0 = v4032;

    // 0x14159e402: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t263;
    *(uint8_t*)0x7fff001fed86 = t264;
    *(uint8_t*)0x7fff001fed85 = t265;
    *(uint8_t*)0x7fff001fed84 = t266;
    *(uint8_t*)0x7fff001fed83 = t267;
    *(uint8_t*)0x7fff001fed82 = t268;
    *(uint8_t*)0x7fff001fed81 = t269;
    *(uint64_t*)0x7fff001fed80 = v4045;

    // 0x14159e40e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t270;
    *(uint8_t*)0x7fff001fed4e = t271;
    *(uint8_t*)0x7fff001fed4d = t272;
    *(uint8_t*)0x7fff001fed4c = t273;
    *(uint8_t*)0x7fff001fed4b = t274;
    *(uint8_t*)0x7fff001fed4a = t275;
    *(uint8_t*)0x7fff001fed49 = t276;
    *(uint64_t*)0x7fff001fed48 = v4058;

    // 0x14159e41a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t277;
    *(uint8_t*)0x7fff001fed3e = t278;
    *(uint8_t*)0x7fff001fed3d = t279;
    *(uint8_t*)0x7fff001fed3c = t280;
    *(uint8_t*)0x7fff001fed3b = t281;
    *(uint8_t*)0x7fff001fed3a = t282;
    *(uint8_t*)0x7fff001fed39 = t283;
    *(uint64_t*)0x7fff001fed38 = v4071;

    // 0x14159e431: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t284;
    *(uint8_t*)0x7fff001fedd6 = t285;
    *(uint8_t*)0x7fff001fedd5 = t286;
    *(uint8_t*)0x7fff001fedd4 = t287;
    *(uint8_t*)0x7fff001fedd3 = t288;
    *(uint8_t*)0x7fff001fedd2 = t289;
    *(uint8_t*)0x7fff001fedd1 = t290;
    *(uint64_t*)0x7fff001fedd0 = v4086;

    // 0x14159e43d: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t291;
    *(uint8_t*)0x7fff001fedae = t292;
    *(uint8_t*)0x7fff001fedad = t293;
    *(uint8_t*)0x7fff001fedac = t294;
    *(uint8_t*)0x7fff001fedab = t295;
    *(uint8_t*)0x7fff001fedaa = t296;
    *(uint8_t*)0x7fff001feda9 = t297;
    *(uint64_t*)0x7fff001feda8 = v4099;

    // 0x14159e44c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t298;
    *(uint8_t*)0x7fff001fed56 = t299;
    *(uint8_t*)0x7fff001fed55 = t300;
    *(uint8_t*)0x7fff001fed54 = t301;
    *(uint8_t*)0x7fff001fed53 = t302;
    *(uint8_t*)0x7fff001fed52 = t303;
    *(uint8_t*)0x7fff001fed51 = t304;
    *(uint64_t*)0x7fff001fed50 = v4112;

    // 0x14159e463: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4127;

    // 0x14159e472: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4140;

    // 0x14159e481: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t305;
    *(uint8_t*)0x7fff001fed16 = t306;
    *(uint8_t*)0x7fff001fed15 = t307;
    *(uint8_t*)0x7fff001fed14 = t308;
    *(uint8_t*)0x7fff001fed13 = t309;
    *(uint8_t*)0x7fff001fed12 = t310;
    *(uint8_t*)0x7fff001fed11 = t311;
    *(uint64_t*)0x7fff001fed10 = v4153;

    // 0x14159e490: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t312;
    *(uint8_t*)0x7fff001fedb6 = t313;
    *(uint8_t*)0x7fff001fedb5 = t314;
    *(uint8_t*)0x7fff001fedb4 = t315;
    *(uint8_t*)0x7fff001fedb3 = t316;
    *(uint8_t*)0x7fff001fedb2 = t317;
    *(uint8_t*)0x7fff001fedb1 = t318;
    *(uint64_t*)0x7fff001fedb0 = v4166;

    // 0x14159e4a2: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x14159e4d0: mov esi, r13d
    *(bytes<0>*)<sym> = t319;

    // 0x14159e4f5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4277;

    // 0x14159e53a: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4340;

    // 0x14159e545: mov qword ptr [r11 + rdx], r14
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4340;

    // 0x14159e579: mov dword ptr [r11 + rdx], esi
    *(uint8_t*)0x7fff001ff02b = 0x4;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x4000000;

    // 0x14159e5ad: mov dword ptr [r11 + rdx], esi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x2;
    *(uint32_t*)0x7fff001ff020 = 0x2;

    // 0x14159e5c1: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v4265;

    // 0x14159e5f4: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4566;

    // 0x14159e626: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x23;
    *(uint8_t*)0x7fff001fed6e = 0x55;
    *(uint8_t*)0x7fff001fed6d = 0x56;
    *(uint8_t*)0x7fff001fed6c = 0x54;
    *(uint8_t*)0x7fff001fed6b = 0x61;
    *(uint8_t*)0x7fff001fed6a = 0x7d;
    *(uint8_t*)0x7fff001fed69 = 0x30;
    *(uint64_t*)0x7fff001fed68 = v4602;

    // 0x14159e695: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4731;

    // 0x14159e6d3: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xb6;
    *(uint8_t*)0x7fff001fedee = 0x56;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0x68;
    *(uint8_t*)0x7fff001fedeb = 0xe4;
    *(uint8_t*)0x7fff001fedea = 0xc6;
    *(uint8_t*)0x7fff001fede9 = 0xf6;
    *(uint64_t*)0x7fff001fede8 = v4807;

    // 0x14159e6ee: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4842;

    // 0x14159e703: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t320;
    *(uint8_t*)0x7fff001fedf6 = t321;
    *(uint8_t*)0x7fff001fedf5 = t322;
    *(uint8_t*)0x7fff001fedf4 = t323;
    *(uint8_t*)0x7fff001fedf3 = t324;
    *(uint8_t*)0x7fff001fedf2 = t325;
    *(uint8_t*)0x7fff001fedf1 = t326;
    *(uint64_t*)0x7fff001fedf0 = v4863;

    // 0x14159e707: add qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t327;
    *(uint8_t*)0x7fff001fedb6 = t328;
    *(uint8_t*)0x7fff001fedb5 = t329;
    *(uint8_t*)0x7fff001fedb4 = t330;
    *(uint8_t*)0x7fff001fedb3 = t331;
    *(uint8_t*)0x7fff001fedb2 = t332;
    *(uint8_t*)0x7fff001fedb1 = t333;
    *(uint64_t*)0x7fff001fedb0 = t125;

    // 0x14159e736: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4915;

    // 0x14159e819: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
    *(uint64_t*)0x7fff001fee20 = v5216;

    // 0x14159e81d: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0xf9;
    *(uint8_t*)0x7fff001fed8e = 0xa5;
    *(uint8_t*)0x7fff001fed8d = 0x94;
    *(uint8_t*)0x7fff001fed8c = 0xca;
    *(uint8_t*)0x7fff001fed8b = 0x81;
    *(uint8_t*)0x7fff001fed8a = 0xfe;
    *(uint8_t*)0x7fff001fed89 = 0xfd;
    *(uint64_t*)0x7fff001fed88 = v4581;

    // 0x14159e847: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5284;

    // 0x14159e84e: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4972;

    // 0x14159e88e: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5391;

    // 0x14159e8ad: mov ecx, r9d
    *(bytes<0>*)<sym> = t341;

    // 0x14159e8b0: and ecx, eax
    *(bytes<0>*)<sym> = t342;

    // 0x14159e8b2: add ecx, ecx
    *(bytes<0>*)<sym> = t343;

    // 0x14159e8b4: lea edx, [r9 + rax]
    *(bytes<0>*)<sym> = t344;

    // 0x14159e8be: and edx, r8d
    *(bytes<0>*)<sym> = t345;

    // 0x14159e8c1: neg ecx
    *(bytes<0>*)<sym> = t346;

    // 0x14159e8c3: lea r15d, [r9 + rcx]
    *(bytes<0>*)<sym> = t347;

    // 0x14159e8c7: add r15d, 0x26720
    *(bytes<0>*)<sym> = t348;

    // 0x14159e8ce: and r15d, r8d
    *(bytes<0>*)<sym> = t349;

    // 0x14159e8df: and esi, 0x24ed6a
    *(bytes<0>*)<sym> = t350;

    // 0x14159e8e7: cmp edx, eax
    *(bytes<0>*)<sym> = t351;

    // 0x14159e8ef: cmp r15d, edx
    *(bytes<0>*)<sym> = t352;

    // 0x14159e8f6: add edi, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x14159e8fd: lea r11d, [rdi + rax]
    *(bytes<0>*)<sym> = t354;

    // 0x14159e904: and edx, r8d
    *(bytes<0>*)<sym> = t355;

    // 0x14159e907: sub r11d, esi
    *(bytes<0>*)<sym> = t356;

    // 0x14159e90a: sub r11d, r14d
    *(bytes<0>*)<sym> = t357;

    // 0x14159e90d: and r8d, r11d
    *(bytes<0>*)<sym> = t358;

    // 0x14159e922: and r9d, 0xd6ff
    *(bytes<0>*)<sym> = t359;

    // 0x14159e92b: cmp edx, eax
    *(bytes<0>*)<sym> = t360;

    // 0x14159e932: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t361;

    // 0x14159e93b: and eax, ebx
    *(bytes<0>*)<sym> = t362;

    // 0x14159e93d: or eax, ecx
    *(bytes<0>*)<sym> = t363;

    // 0x14159e941: cmp r8d, edx
    *(bytes<0>*)<sym> = t364;

    // 0x14159e948: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t365;
    *(uint8_t*)0x7fff001fee46 = t366;
    *(uint8_t*)0x7fff001fee45 = t367;
    *(uint8_t*)0x7fff001fee44 = t368;
    *(uint8_t*)0x7fff001fee43 = t369;
    *(uint8_t*)0x7fff001fee42 = t370;
    *(uint8_t*)0x7fff001fee41 = t371;
    *(uint64_t*)0x7fff001fee40 = v5693;

    // 0x14159e94c: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t372;
    *(uint8_t*)0x7fff001fee4e = t373;
    *(uint8_t*)0x7fff001fee4d = t374;
    *(uint8_t*)0x7fff001fee4c = t375;
    *(uint8_t*)0x7fff001fee4b = t376;
    *(uint8_t*)0x7fff001fee4a = t377;
    *(uint8_t*)0x7fff001fee49 = t378;
    *(uint64_t*)0x7fff001fee48 = v5383;

    // 0x14159e953: or esi, r14d
    *(bytes<0>*)<sym> = t379;

    // 0x14159e956: neg esi
    *(bytes<0>*)<sym> = t380;

    // 0x14159e95a: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t381;

    // 0x14159e963: and edx, r14d
    *(bytes<0>*)<sym> = t382;

    // 0x14159e966: or edx, ecx
    *(bytes<0>*)<sym> = t383;

    // 0x14159e968: add edx, r9d
    *(bytes<0>*)<sym> = t384;

    // 0x14159e96b: add eax, r11d
    *(bytes<0>*)<sym> = t385;

    // 0x14159e96e: sub eax, edx
    *(bytes<0>*)<sym> = t386;

    // 0x14159e970: add eax, 0x6b7f
    *(bytes<0>*)<sym> = t387;

    // 0x14159e9ce: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
    *(uint64_t*)0x7fff001fee70 = v5899;

    // 0x14159ea11: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t395;
    *(uint8_t*)0x7fff001fee96 = t396;
    *(uint8_t*)0x7fff001fee95 = t397;
    *(uint8_t*)0x7fff001fee94 = t398;
    *(uint8_t*)0x7fff001fee93 = t399;
    *(uint8_t*)0x7fff001fee92 = t400;
    *(uint8_t*)0x7fff001fee91 = t401;
    *(uint64_t*)0x7fff001fee90 = v5963;

    // 0x14159ea2f: mov qword ptr [r13 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t402;
    *(uint8_t*)0x7fff001feeee = t403;
    *(uint8_t*)0x7fff001feeed = t404;
    *(uint8_t*)0x7fff001feeec = t405;
    *(uint8_t*)0x7fff001feeeb = t406;
    *(uint8_t*)0x7fff001feeea = t407;
    *(uint8_t*)0x7fff001feee9 = t408;
    *(uint64_t*)0x7fff001feee8 = v5992;

    // 0x14159ea86: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t409;
    *(uint8_t*)0x7fff001fef2e = t410;
    *(uint8_t*)0x7fff001fef2d = t411;
    *(uint8_t*)0x7fff001fef2c = t412;
    *(uint8_t*)0x7fff001fef2b = t413;
    *(uint8_t*)0x7fff001fef2a = t414;
    *(uint8_t*)0x7fff001fef29 = t415;
    *(uint64_t*)0x7fff001fef28 = v6127;

    // 0x14159ea94: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6146;

    // 0x14159eaee: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t416;
    *(uint8_t*)0x7fff001fef46 = t417;
    *(uint8_t*)0x7fff001fef45 = t418;
    *(uint8_t*)0x7fff001fef44 = t419;
    *(uint8_t*)0x7fff001fef43 = t420;
    *(uint8_t*)0x7fff001fef42 = t421;
    *(uint8_t*)0x7fff001fef41 = t422;
    *(uint64_t*)0x7fff001fef40 = v6227;

    // 0x14159eaf5: mov qword ptr [r13 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t423;
    *(uint8_t*)0x7fff001fef96 = t424;
    *(uint8_t*)0x7fff001fef95 = t425;
    *(uint8_t*)0x7fff001fef94 = t426;
    *(uint8_t*)0x7fff001fef93 = t427;
    *(uint8_t*)0x7fff001fef92 = t428;
    *(uint8_t*)0x7fff001fef91 = t429;
    *(uint64_t*)0x7fff001fef90 = v5843;

    // 0x14159eb37: mov esi, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t240;

    // 0x14159eb3a: or esi, r11d
    *(bytes<0>*)<sym> = t430;

    // 0x14159eb3d: and esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t431;

    // 0x14159eb88: mov qword ptr [r13 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t432;
    *(uint8_t*)0x7fff001fefae = t433;
    *(uint8_t*)0x7fff001fefad = t434;
    *(uint8_t*)0x7fff001fefac = t435;
    *(uint8_t*)0x7fff001fefab = t436;
    *(uint8_t*)0x7fff001fefaa = t437;
    *(uint8_t*)0x7fff001fefa9 = t438;
    *(uint64_t*)0x7fff001fefa8 = v6406;

    // 0x14159eb8f: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t439;
    *(uint8_t*)0x7fff001fefa6 = t440;
    *(uint8_t*)0x7fff001fefa5 = t441;
    *(uint8_t*)0x7fff001fefa4 = t442;
    *(uint8_t*)0x7fff001fefa3 = t443;
    *(uint8_t*)0x7fff001fefa2 = t444;
    *(uint8_t*)0x7fff001fefa1 = t445;
    *(uint64_t*)0x7fff001fefa0 = v6396;

    // 0x14159ebd5: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
    *(uint64_t*)0x7fff001fefb0 = v6499;

    // 0x14159ec1d: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x17;
    *(uint8_t*)0x7fff001fefde = 0xe2;
    *(uint8_t*)0x7fff001fefdd = 0x38;
    *(uint8_t*)0x7fff001fefdc = 0xcf;
    *(uint8_t*)0x7fff001fefdb = 0x5f;
    *(uint8_t*)0x7fff001fefda = 0x72;
    *(uint8_t*)0x7fff001fefd9 = 0x64;
    *(uint64_t*)0x7fff001fefd8 = v6574;

    // 0x140433b41: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x140433b46;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t453;

    // 0x140433b4e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x140433b52;

    // 0x18bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
