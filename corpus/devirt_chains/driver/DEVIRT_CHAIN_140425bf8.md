# Devirtualized pseudocode — chain driver_140425bf8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140425bf8` |
| seed | `0x11935ae32a59fb17` |
| insns_emulated | `3612` |
| expected_insns | `959` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8ced1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 911 |
| raw mem_writes | 6214 |
| stmts after lifting | 2027 |
| constant-only writes before fold | 1045 |
| constant-only writes after fold  | 1045 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 522 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8ced3
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3699)
    t2 = zext<?>(v3704)
    t3 = zext<?>(v3712)
    t4 = zext<?>(v3715)
    t5 = (v3723 >> 0x15)
    t6 = zext<?>(v3732)
    t7 = zext<?>(v3735)
    t8 = zext<?>(v3751)
    t9 = (v3752 << 0x15)
   t10 = (v3716 | v3831)
   t11 = zext<?>(v3847)
   t12 = (v3855 >> 0x2a)
   t13 = zext<?>(v3864)
   t14 = zext<?>(v3867)
   t15 = zext<?>(v3885)
   t16 = (v3886 << 0x2a)
   t17 = (v3838 & v3903)
   t18 = (v3905 | v3896)
   t19 = zext<?>(v3919)
   t20 = (v3927 >> 0x3f)
   t21 = concat(extract<63:8>(v3920), (((~(v3938) & ~(v3942)) == 1) ? 0x1 : 0x0))
   t22 = concat(extract<63:8>(v3920), ((((~(v3938) & ~(v3942)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3929)))
   t23 = zext<?>(v3954)
   t24 = (v3955 << 0x3f)
   t25 = ((extract<0:0>((v3912 >> 0x3f)) == 0) ? v3912 : (v3912 & (v3912 - 0x8000000000000000)))
   t26 = (v3965 | v3957)
   t27 = (v4161 - v4163)
   t28 = (v4271 - v3967)
   t29 = (v4281 + v4165)
   t30 = (v4423 ^ v4421)
   t31 = (v4425 * v4421)
   t32 = (v4436 >> 0x3c)
   t33 = (v4445 >> 0x20)
   t34 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
   t35 = (v4454 ^ v4432)
   t36 = (v4475 * v4421)
   t37 = (v4490 ^ v4488)
   t38 = (v4492 * v4488)
   t39 = (v4503 >> 0x3c)
   t40 = (v4512 >> 0x20)
   t41 = (v4514 >> (zext<64>(extract<7:0>(v4505)) & 0x3f))
   t42 = (v4530 ^ v4528)
   t43 = (v4532 * v4528)
   t44 = (v4543 >> 0x3c)
   t45 = (v4552 >> 0x20)
   t46 = (v4554 >> (zext<64>(extract<7:0>(v4545)) & 0x3f))
   t47 = (v4521 ^ v4499)
   t48 = (v4568 * v4488)
   t49 = (v4561 ^ v4539)
   t50 = (v4579 * v4528)
   t51 = (v4486 ^ v4575)
   t52 = (v4608 + v4590)
   t53 = (v4586 ^ v4575)
   t54 = (v4625 ^ v4618)
   t55 = concat(0x0, ((v4639 == 0) ? 0x1 : 0x0))
   t56 = (v4667 ^ v4654)
   t57 = (v4669 * v4654)
   t58 = (v4680 >> 0x3c)
   t59 = (v4689 >> 0x20)
   t60 = (v4691 >> (zext<64>(extract<7:0>(v4682)) & 0x3f))
   t61 = (v4698 ^ v4676)
   t62 = (v4705 * v4654)
   t63 = (v4712 ^ v4575)
   t64 = (v4723 ^ v4716)
   t65 = concat(0x0, ((v4737 == 0) ? 0x1 : 0x0))
   t66 = (v4732 | v4634)
   t67 = concat(0x0, ((v4764 == 1) ? 0x1 : 0x0))
   t68 = (v4770 ^ v4768)
   t69 = (v4772 * v4768)
   t70 = (v4783 >> 0x3c)
   t71 = (v4792 >> 0x20)
   t72 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t73 = (v4801 ^ v4779)
   t74 = (v4808 * v4768)
   t75 = (v4815 ^ v4575)
   t76 = concat(0x0, ((v4848 == 0) ? 0x1 : 0x0))
   t77 = concat(0x0, ((v4848 == 1) ? 0x1 : 0x0))
   t78 = (v4869 ^ v4867)
   t79 = (v4871 * v4867)
   t80 = (v4882 >> 0x3c)
   t81 = (v4891 >> 0x20)
   t82 = (v4893 >> (zext<64>(extract<7:0>(v4884)) & 0x3f))
   t83 = zext<?>(v4907)
   t84 = (v4900 ^ v4878)
   t85 = (v4937 ^ v4935)
   t86 = (v4939 * v4935)
   t87 = (v4950 >> 0x3c)
   t88 = (v4959 >> 0x20)
   t89 = (v4961 >> (zext<64>(extract<7:0>(v4952)) & 0x3f))
   t90 = (v4968 ^ v4946)
   t91 = (v4975 * v4935)
   t92 = (v4928 * v4867)
   t93 = (v4982 ^ v4986)
   t94 = (v4999 ^ v4997)
   t95 = (v5001 * v4997)
   t96 = (v5012 >> 0x3c)
   t97 = (v5021 >> 0x20)
   t98 = (v5023 >> (zext<64>(extract<7:0>(v5014)) & 0x3f))
   t99 = (v5037 ^ v4990)
  t100 = (v5030 ^ v5008)
  t101 = (v5046 * v4997)
  t102 = (v5053 ^ v4986)
  t103 = (v5064 ^ v5057)
  t104 = (v5066 | v5039)
  t105 = (v5082 ^ v5080)
  t106 = (v5097 * v5080)
  t107 = (v5108 >> 0x3c)
  t108 = (v5117 >> 0x20)
  t109 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
  t110 = (v5126 ^ v5104)
  t111 = (v5133 * v5080)
  t112 = (v5140 ^ v4986)
  t113 = (v5151 ^ v5144)
  t114 = (v4610 * v4915)
  t115 = (v5177 - v5160)
  t116 = (v5153 | v5073)
  t117 = concat(0x0, ((v5209 == 1) ? 0x1 : 0x0))
  t118 = (v5237 ^ v5235)
  t119 = (v5239 * v5235)
  t120 = (v5250 >> 0x3c)
  t121 = (v5259 >> 0x20)
  t122 = (v5261 >> (zext<64>(extract<7:0>(v5252)) & 0x3f))
  t123 = (v5268 ^ v5246)
  t124 = (v5275 * v5235)
  t125 = (v5282 ^ v4986)
  t126 = (v5286 - v5293)
  t127 = (v5309 + v5301)
  t128 = (v5331 ^ v4867)
  t129 = (v5333 * v4867)
  t130 = (v5344 >> 0x3c)
  t131 = (v5353 >> 0x20)
  t132 = (v5355 >> (zext<64>(extract<7:0>(v5346)) & 0x3f))
  t133 = (v5362 ^ v5340)
  t134 = (v5378 ^ v5376)
  t135 = (v5380 * v5376)
  t136 = (v5391 >> 0x3c)
  t137 = (v5400 >> 0x20)
  t138 = (v5402 >> (zext<64>(extract<7:0>(v5393)) & 0x3f))
  t139 = (v5369 * v4867)
  t140 = (v5409 ^ v5387)
  t141 = (v5420 * v5376)
  t142 = (v5416 ^ v5427)
  t143 = (v5440 ^ v5438)
  t144 = (v5442 * v5438)
  t145 = (v5453 >> 0x3c)
  t146 = (v5462 >> 0x20)
  t147 = (v5464 >> (zext<64>(extract<7:0>(v5455)) & 0x3f))
  t148 = (v5478 ^ v5431)
  t149 = (v5471 ^ v5449)
  t150 = (v5487 * v5438)
  t151 = (v5494 ^ v5427)
  t152 = (v5505 ^ v5498)
  t153 = (v5525 - v5323)
  t154 = (v5507 | v5480)
  t155 = concat(extract<63:8>(v5552), ((v5557 == 1) ? 0x1 : 0x0))
  t156 = concat(extract<63:8>(v5552), 0x0)
  t157 = (v5570 ^ v5568)
  t158 = (v5572 * v5568)
  t159 = (v5583 >> 0x3c)
  t160 = (v5592 >> 0x20)
  t161 = (v5594 >> (zext<64>(extract<7:0>(v5585)) & 0x3f))
  t162 = (v5601 ^ v5579)
  t163 = (v5608 * v5568)
  t164 = (v5615 ^ v5427)
  t165 = concat(0x0, ((v5634 == 1) ? 0x1 : 0x0))
  t166 = (v3697 ^ v5660)
  t167 = (v5662 * v5660)
  t168 = (v5673 >> 0x3c)
  t169 = (v5682 >> 0x20)
  t170 = (v5684 >> (zext<64>(extract<7:0>(v5675)) & 0x3f))
  t171 = (v5691 ^ v5669)
  t172 = (v5698 * v5660)
  t173 = (v5705 ^ v5427)
  t174 = (v5727 - v5323)
  t175 = (v5756 + v5737)
  t176 = (v5991 - v5983)
  t177 = (v5993 + 0x447e1)
  t178 = (v6195 - v5323)
  t179 = (v6229 + v6221)
  t180 = (v5983 + v3760)
  t181 = (v6255 + v6247)
  t182 = (v6290 - v6288)
  t183 = (v6333 * v6292)
  t184 = (v6288 + v6340)
  t185 = zext<?>(v6398)
  t186 = zext<?>(v6401)
  t187 = zext<?>(v6409)
  t188 = zext<?>(v6418)
  t189 = zext<?>(v6423)
  t190 = zext<?>(v6431)
  t191 = zext<?>(v6440)
  t192 = zext<?>(v6443)
  t193 = zext<?>(v6452)
  t194 = (v6460 >> 0x15)
  t195 = (v6469 >> 0x14)
  t196 = zext<?>(v6478)
  t197 = concat(0x0, ((v6495 == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, (((~(v6512) & ~(v6516)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6520)
  t200 = zext<?>(v6529)
  t201 = zext<?>(v6541)
  t202 = zext<?>(v6546)
  t203 = zext<?>(v6555)
  t204 = (v6556 << 0x15)
  t205 = (v6453 | v6566)
  t206 = zext<?>(v6582)
  t207 = zext<?>(v6590)
  t208 = (v6598 >> 0x2a)
  t209 = (v6607 >> 0x29)
  t210 = zext<?>(v6616)
  t211 = concat(0x0, ((v6633 == 1) ? 0x1 : 0x0))
  t212 = concat(0x0, ((v6653 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v6657)
  t214 = zext<?>(v6660)
  t215 = zext<?>(v6668)
  t216 = zext<?>(v6683)
  t217 = concat(0x0, ((v6689 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v6693)
  t219 = zext<?>(v6696)
  t220 = concat(0x0, (((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v6721)
  t222 = (v6573 & v6730)
  t223 = zext<?>(v6739)
  t224 = zext<?>(v6749)
  t225 = zext<?>(v6756)
  t226 = zext<?>(v6764)
  t227 = zext<?>(v6773)
  t228 = zext<?>(v6782)
  t229 = (v6774 << 0x2a)
  t230 = (v6732 | v6790)
  t231 = (v6804 >> 0x3f)
  t232 = (v6396 >> 0x3e)
  t233 = zext<?>(v6820)
  t234 = concat(0x0, (((v6653 == 1) ? 0x1 : 0x0) & v6536))
  t235 = concat(0x0, (((v6633 == 1) ? 0x1 : 0x0) | (((v6653 == 1) ? 0x1 : 0x0) & v6536)))
  t236 = concat(extract<63:8>(v6722), ((v6847 == 1) ? 0x1 : 0x0))
  t237 = concat(extract<63:8>(v6722), (((v6847 == 1) ? 0x1 : 0x0) & (((v6633 == 1) ? 0x1 : 0x0) | (((v6653 == 1) ? 0x1 : 0x0) & v6536))))
  t238 = concat(0x1055, ((v6862 == 1) ? 0x1 : 0x0))
  t239 = concat(0x1055, (((v6862 == 1) ? 0x1 : 0x0) | (((v6847 == 1) ? 0x1 : 0x0) & (((v6633 == 1) ? 0x1 : 0x0) | (((v6653 == 1) ? 0x1 : 0x0) & v6536)))))
  t240 = concat(0x1055, ((((v6862 == 1) ? 0x1 : 0x0) | (((v6847 == 1) ? 0x1 : 0x0) & (((v6633 == 1) ? 0x1 : 0x0) | (((v6653 == 1) ? 0x1 : 0x0) & v6536)))) ^ extract<7:0>(v6820)))
  t241 = concat(extract<63:8>(v6722), (((~(v6886) & ~(v6890)) == 1) ? 0x1 : 0x0))
  t242 = concat(0x0, (((v6689 == 1) ? 0x1 : 0x0) & (((~(v6512) & ~(v6516)) == 1) ? 0x1 : 0x0)))
  t243 = concat(0x0, ((((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0) | (((v6689 == 1) ? 0x1 : 0x0) & (((~(v6512) & ~(v6516)) == 1) ? 0x1 : 0x0))))
  t244 = zext<?>(v6908)
  t245 = concat(extract<63:8>(v6909), ((v6915 == 1) ? 0x1 : 0x0))
  t246 = concat(extract<63:8>(v6909), (((v6915 == 1) ? 0x1 : 0x0) & ((((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0) | (((v6689 == 1) ? 0x1 : 0x0) & (((~(v6512) & ~(v6516)) == 1) ? 0x1 : 0x0)))))
  t247 = concat(extract<63:8>(v6909), ((((v6915 == 1) ? 0x1 : 0x0) & ((((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0) | (((v6689 == 1) ? 0x1 : 0x0) & (((~(v6512) & ~(v6516)) == 1) ? 0x1 : 0x0)))) | (((~(v6886) & ~(v6890)) == 1) ? 0x1 : 0x0)))
  t248 = concat(extract<63:8>(v6909), (((((v6915 == 1) ? 0x1 : 0x0) & ((((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0) | (((v6689 == 1) ? 0x1 : 0x0) & (((~(v6512) & ~(v6516)) == 1) ? 0x1 : 0x0)))) | (((~(v6886) & ~(v6890)) == 1) ? 0x1 : 0x0)) ^ ((((v6862 == 1) ? 0x1 : 0x0) | (((v6847 == 1) ? 0x1 : 0x0) & (((v6633 == 1) ? 0x1 : 0x0) | (((v6653 == 1) ? 0x1 : 0x0) & v6536)))) ^ extract<7:0>(v6820))))
  t249 = zext<?>(v6941)
  t250 = (v6942 << 0x3f)
  t251 = ((extract<0:0>((v6797 >> 0x3f)) == 0) ? v6797 : (v6797 & (v6797 - 0x8000000000000000)))
  t252 = (v6952 - v6954)
  t253 = (v6956 + v6944)
  t254 = (v6974 + v6972)
  t255 = (v6989 - v6976)
  t256 = (v7011 - v7003)
  t257 = (v7021 + v7013)
  t258 = (v7041 - v7037)
  t259 = (v6188 - v7039)
  t260 = (v7081 + v7073)
  t261 = (v7143 - v6340)
  t262 = (v7217 * v7125)
  t263 = (v7225 + v7215)
  t264 = (v7248 | v4739)
  t265 = (v7257 | v7250)
  t266 = (v7275 * v7277)
  t267 = (v7266 * v7277)
  t268 = (v7289 * v7283)
  t269 = (v7291 + v7279)
  t270 = (v7277 * v7287)
  t271 = (v7303 + v3786)
  t272 = (v7283 * v7273)
  t273 = (v7307 + v7315)
  t274 = (v7394 + v7386)
  t275 = (v7444 * v7448)
  t276 = (v7454 + v7450)
  t277 = (v7476 + v7468)
  t278 = (v7498 + v7490)
  t279 = (v7520 + v7512)
  t280 = (v7446 * v7534)
  t281 = (v7540 + v7534)
  t282 = (v7536 + v3602)
  t283 = (v7592 + v7189)
  t284 = (v7610 + v7600)
  t285 = extract<63:56>(v2048)
  t286 = extract<55:48>(v2048)
  t287 = extract<47:40>(v2048)
  t288 = extract<39:32>(v2048)
  t289 = extract<31:24>(v2048)
  t290 = extract<23:16>(v2048)
  t291 = extract<15:8>(v2048)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2054)
  t300 = extract<55:48>(v2054)
  t301 = extract<47:40>(v2054)
  t302 = extract<39:32>(v2054)
  t303 = extract<31:24>(v2054)
  t304 = extract<23:16>(v2054)
  t305 = extract<15:8>(v2054)
  t306 = extract<63:56>(v2058)
  t307 = extract<55:48>(v2058)
  t308 = extract<47:40>(v2058)
  t309 = extract<39:32>(v2058)
  t310 = extract<31:24>(v2058)
  t311 = extract<23:16>(v2058)
  t312 = extract<15:8>(v2058)
  t313 = extract<63:56>(v2056)
  t314 = extract<55:48>(v2056)
  t315 = extract<47:40>(v2056)
  t316 = extract<39:32>(v2056)
  t317 = extract<31:24>(v2056)
  t318 = extract<23:16>(v2056)
  t319 = extract<15:8>(v2056)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2053)
  t328 = extract<55:48>(v2053)
  t329 = extract<47:40>(v2053)
  t330 = extract<39:32>(v2053)
  t331 = extract<31:24>(v2053)
  t332 = extract<23:16>(v2053)
  t333 = extract<15:8>(v2053)
  t334 = extract<63:56>(v2055)
  t335 = extract<55:48>(v2055)
  t336 = extract<47:40>(v2055)
  t337 = extract<39:32>(v2055)
  t338 = extract<31:24>(v2055)
  t339 = extract<23:16>(v2055)
  t340 = extract<15:8>(v2055)
  t341 = extract<63:56>(v2057)
  t342 = extract<55:48>(v2057)
  t343 = extract<47:40>(v2057)
  t344 = extract<39:32>(v2057)
  t345 = extract<31:24>(v2057)
  t346 = extract<23:16>(v2057)
  t347 = extract<15:8>(v2057)
  t348 = extract<63:56>(v2403)
  t349 = extract<55:48>(v2403)
  t350 = extract<47:40>(v2403)
  t351 = extract<39:32>(v2403)
  t352 = extract<31:24>(v2403)
  t353 = extract<23:16>(v2403)
  t354 = extract<15:8>(v2403)
  t355 = extract<63:56>(v2059)
  t356 = extract<55:48>(v2059)
  t357 = extract<47:40>(v2059)
  t358 = extract<39:32>(v2059)
  t359 = extract<31:24>(v2059)
  t360 = extract<23:16>(v2059)
  t361 = extract<15:8>(v2059)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<31:0>(v3697)
  t370 = (v3699 & 0x1fffff)
  t371 = extract<31:0>((0x4 + v3697))
  t372 = (v3712 & 0x1fffff)
  t373 = extract<31:0>(v3725)
  t374 = (v3732 & 0x1fffff)
  t375 = (v3715 - v3704)
  t376 = (extract<31:0>(v3725) + zext<?>(v3745))
  t377 = extract<63:56>(v3773)
  t378 = extract<55:48>(v3773)
  t379 = extract<47:40>(v3773)
  t380 = extract<39:32>(v3773)
  t381 = extract<31:24>(v3773)
  t382 = extract<23:16>(v3773)
  t383 = extract<15:8>(v3773)
  t384 = extract<63:56>(v3788)
  t385 = extract<55:48>(v3788)
  t386 = extract<47:40>(v3788)
  t387 = extract<39:32>(v3788)
  t388 = extract<31:24>(v3788)
  t389 = extract<23:16>(v3788)
  t390 = extract<15:8>(v3788)
  t391 = extract<63:56>(v3803)
  t392 = extract<55:48>(v3803)
  t393 = extract<47:40>(v3803)
  t394 = extract<39:32>(v3803)
  t395 = extract<31:24>(v3803)
  t396 = extract<23:16>(v3803)
  t397 = extract<15:8>(v3803)
  t398 = (v3751 & 0x1fffff)
  t399 = extract<31:0>(v3857)
  t400 = (v3864 & 0x1fffff)
  t401 = (v3847 - v3735)
  t402 = (extract<31:0>(v3857) + zext<?>(v3879))
  t403 = (v3885 & 0x1fffff)
  t404 = (v3867 - v3919)
  t405 = ((((~(v3938) & ~(v3942)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v3929))
  t406 = zext<?>(v3953)
  t407 = extract<63:56>(v4590)
  t408 = extract<55:48>(v4590)
  t409 = extract<47:40>(v4590)
  t410 = extract<39:32>(v4590)
  t411 = extract<31:24>(v4590)
  t412 = extract<23:16>(v4590)
  t413 = extract<15:8>(v4590)
  t414 = extract<63:56>(v3801)
  t415 = extract<55:48>(v3801)
  t416 = extract<47:40>(v3801)
  t417 = extract<39:32>(v3801)
  t418 = extract<31:24>(v3801)
  t419 = extract<23:16>(v3801)
  t420 = extract<15:8>(v3801)
  t421 = (v4819 - v4826)
  t422 = (extract<31:0>(v4865) & extract<31:0>(v4766))
  t423 = extract<63:56>(v4908)
  t424 = extract<55:48>(v4908)
  t425 = extract<47:40>(v4908)
  t426 = extract<39:32>(v4908)
  t427 = extract<31:24>(v4907)
  t428 = extract<23:16>(v4907)
  t429 = extract<15:8>(v4907)
  t430 = extract<63:56>(v3786)
  t431 = extract<55:48>(v3786)
  t432 = extract<47:40>(v3786)
  t433 = extract<39:32>(v3786)
  t434 = extract<31:24>(v3786)
  t435 = extract<23:16>(v3786)
  t436 = extract<15:8>(v3786)
  t437 = (v5619 - v5626)
  t438 = extract<63:56>(v5709)
  t439 = extract<55:48>(v5709)
  t440 = extract<47:40>(v5709)
  t441 = extract<39:32>(v5709)
  t442 = extract<31:24>(v5709)
  t443 = extract<23:16>(v5709)
  t444 = extract<15:8>(v5709)
  t445 = extract<63:56>(v6269)
  t446 = extract<55:48>(v6269)
  t447 = extract<47:40>(v6269)
  t448 = extract<39:32>(v6269)
  t449 = extract<31:24>(v6269)
  t450 = extract<23:16>(v6269)
  t451 = extract<15:8>(v6269)
  t452 = extract<63:56>(v6292)
  t453 = extract<55:48>(v6292)
  t454 = extract<47:40>(v6292)
  t455 = extract<39:32>(v6292)
  t456 = extract<31:24>(v6292)
  t457 = extract<23:16>(v6292)
  t458 = extract<15:8>(v6292)
  t459 = extract<63:56>(v6340)
  t460 = extract<55:48>(v6340)
  t461 = extract<47:40>(v6340)
  t462 = extract<39:32>(v6340)
  t463 = extract<31:24>(v6340)
  t464 = extract<23:16>(v6340)
  t465 = extract<15:8>(v6340)
  t466 = extract<63:56>(v6355)
  t467 = extract<55:48>(v6355)
  t468 = extract<47:40>(v6355)
  t469 = extract<39:32>(v6355)
  t470 = extract<31:24>(v6355)
  t471 = extract<23:16>(v6355)
  t472 = extract<15:8>(v6355)
  t473 = extract<31:0>(v6396)
  t474 = (v6398 & 0x9aa02)
  t475 = (v6401 + v6401)
  t476 = extract<31:0>((v6396 + v6394))
  t477 = (v6418 & 0x1fffff)
  t478 = -(v6409)
  t479 = extract<31:0>((v6396 + v6432))
  t480 = (v6440 + 0x9aa02)
  t481 = (v6443 & 0x1fffff)
  t482 = (extract<31:0>(v6471) & 0x51da2)
  t483 = (v6423 - 0x9aa02)
  t484 = (v6452 - v6423)
  t485 = (extract<31:0>(v6462) + extract<31:0>(v6501))
  t486 = extract<31:0>(v6501)
  t487 = ((v6495 == 1) ? 0x1 : 0x0)
  t488 = extract<31:0>((v6521 + v6539))
  t489 = (v6541 - v6478)
  t490 = (v6546 - extract<31:0>(v6518))
  t491 = (v6541 & 0x1fffff)
  t492 = (v6555 & 0x1fffff)
  t493 = (extract<31:0>(v6609) & 0xabcb)
  t494 = (v6582 - 0x128ed1)
  t495 = (v6520 & 0x1fffff)
  t496 = extract<31:0>(v6655)
  t497 = (v6657 & v6529)
  t498 = (v6660 | extract<31:0>(v6639))
  t499 = (v6478 | extract<31:0>(v6518))
  t500 = extract<31:0>(v6691)
  t501 = (v6693 & extract<31:0>(v6518))
  t502 = (v6590 - v6582)
  t503 = (v6668 + extract<31:0>(v6600))
  t504 = (v6696 | extract<31:0>(v6719))
  t505 = extract<31:0>((v6722 + v6747))
  t506 = (v6749 & 0x1fffff)
  t507 = (v6749 - v6616)
  t508 = (v6764 - v6739)
  t509 = (0x1fffff & v6773)
  t510 = (extract<31:0>(v6813) ^ extract<31:0>(v6806))
  t511 = (v6721 & 0x1fffff)
  t512 = (v6756 - 0x1055e5)
  t513 = (v6782 - v6756)
  t514 = (v6739 + v6616)
  t515 = (((((v6915 == 1) ? 0x1 : 0x0) & ((((~(v6713) & ~(v6717)) == 1) ? 0x1 : 0x0) | (((v6689 == 1) ? 0x1 : 0x0) & (((~(v6512) & ~(v6516)) == 1) ? 0x1 : 0x0)))) | (((~(v6886) & ~(v6890)) == 1) ? 0x1 : 0x0)) ^ ((((v6862 == 1) ? 0x1 : 0x0) | (((v6847 == 1) ? 0x1 : 0x0) & (((v6633 == 1) ? 0x1 : 0x0) | (((v6653 == 1) ? 0x1 : 0x0) & v6536)))) ^ extract<7:0>(v6820)))
  t516 = zext<?>(v6940)
  t517 = extract<63:56>(v6976)
  t518 = extract<55:48>(v6976)
  t519 = extract<47:40>(v6976)
  t520 = extract<39:32>(v6976)
  t521 = extract<31:24>(v6976)
  t522 = extract<23:16>(v6976)
  t523 = extract<15:8>(v6976)
  t524 = extract<63:56>(v7189)
  t525 = extract<55:48>(v7189)
  t526 = extract<47:40>(v7189)
  t527 = extract<39:32>(v7189)
  t528 = extract<31:24>(v7189)
  t529 = extract<23:16>(v7189)
  t530 = extract<15:8>(v7189)
  t531 = extract<63:56>(v7179)
  t532 = extract<55:48>(v7179)
  t533 = extract<47:40>(v7179)
  t534 = extract<39:32>(v7179)
  t535 = extract<31:24>(v7179)
  t536 = extract<23:16>(v7179)
  t537 = extract<15:8>(v7179)
  t538 = extract<63:56>(v7229)
  t539 = extract<55:48>(v7229)
  t540 = extract<47:40>(v7229)
  t541 = extract<39:32>(v7229)
  t542 = extract<31:24>(v7229)
  t543 = extract<23:16>(v7229)
  t544 = extract<15:8>(v7229)
  t545 = extract<63:56>(v7351)
  t546 = extract<55:48>(v7351)
  t547 = extract<47:40>(v7351)
  t548 = extract<39:32>(v7351)
  t549 = extract<31:24>(v7351)
  t550 = extract<23:16>(v7351)
  t551 = extract<15:8>(v7351)
  t552 = extract<63:56>(v7404)
  t553 = extract<55:48>(v7404)
  t554 = extract<47:40>(v7404)
  t555 = extract<39:32>(v7404)
  t556 = extract<31:24>(v7404)
  t557 = extract<23:16>(v7404)
  t558 = extract<15:8>(v7404)
  t559 = extract<7:0>(v7684)
  t560 = (0x2 * extract<7:0>(v7684))
  t561 = (0x3 * extract<7:0>(v7684))
  t562 = (0x4 * extract<7:0>(v7684))
  t563 = (0x5 * extract<7:0>(v7684))
  t564 = (0x6 * extract<7:0>(v7684))
  t565 = (0x7 * extract<7:0>(v7684))
  t566 = (0x8 * extract<7:0>(v7684))
  t567 = (0x9 * extract<7:0>(v7684))
  t568 = (0xa * extract<7:0>(v7684))
  t569 = (0xb * extract<7:0>(v7684))
  t570 = (0xc * extract<7:0>(v7684))
  t571 = (0xd * extract<7:0>(v7684))
  t572 = (0xe * extract<7:0>(v7684))
  t573 = (0xf * extract<7:0>(v7684))
  t574 = (0x10 * extract<7:0>(v7684))
  t575 = (0x11 * extract<7:0>(v7684))
  t576 = (0x12 * extract<7:0>(v7684))
  t577 = (0x13 * extract<7:0>(v7684))
  t578 = (0x14 * extract<7:0>(v7684))
  t579 = (0x15 * extract<7:0>(v7684))
  t580 = (0x16 * extract<7:0>(v7684))
  t581 = (0x17 * extract<7:0>(v7684))
  t582 = (0x18 * extract<7:0>(v7684))
  t583 = (0x19 * extract<7:0>(v7684))
  t584 = (0x1a * extract<7:0>(v7684))
  t585 = (0x1b * extract<7:0>(v7684))
  t586 = (0x1c * extract<7:0>(v7684))
  t587 = (0x1d * extract<7:0>(v7684))
  t588 = (0x1e * extract<7:0>(v7684))
  t589 = (0x1f * extract<7:0>(v7684))
  t590 = (0x20 * extract<7:0>(v7684))
  t591 = (0x21 * extract<7:0>(v7684))
  t592 = (0x22 * extract<7:0>(v7684))
  t593 = (0x23 * extract<7:0>(v7684))
  t594 = (0x24 * extract<7:0>(v7684))
  t595 = (0x25 * extract<7:0>(v7684))
  t596 = (0x26 * extract<7:0>(v7684))
  t597 = (0x27 * extract<7:0>(v7684))
  t598 = (0x28 * extract<7:0>(v7684))
  t599 = (0x29 * extract<7:0>(v7684))
  t600 = (0x2a * extract<7:0>(v7684))
  t601 = (0x2b * extract<7:0>(v7684))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14278df4d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142127774: mov rbp, rsp
    rbp = v2770;

    // 0x14212777e: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142127786: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14212778e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1421277d8: mov rsi, rdx
    rsi = v2868;

    // 0x1421277f3: mov r10, r8
    r10 = v2899;

    // 0x14212780a: sub rdi, rsi
    rdi = v2923;

    // 0x142127836: sub rdx, rsi
    rdx = v2868;

    // 0x142127839: sub rdx, r8
    rdx = v2983;

    // 0x142127843: add r14, rsi
    r14 = v3003;

    // 0x142127846: add r14, r8
    r14 = v3011;

    // 0x142127849: add r14, rdx
    r14 = v3019;

    // 0x142127851: mov r10, rax
    r10 = v2794;

    // 0x14212785e: mov rdx, r9
    rdx = v3046;

    // 0x142127865: mov r15, rax
    r15 = v2794;

    // 0x14212787a: mov rsi, r8
    rsi = v3086;

    // 0x14212788c: add rsi, rcx
    rsi = v3099;

    // 0x14212788f: mov r11, rsi
    r11 = v3114;

    // 0x142127892: add rsi, rdx
    rsi = v3052;

    // 0x1421278e1: mov rdi, rsi
    rdi = v3191;

    // 0x1421278f3: mov r10, rax
    r10 = v2794;

    // 0x1421279bd: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x1421279c1: mov rcx, qword ptr [r9 + 0xc0]
    rcx = v2390;

    // 0x142127a09: add rcx, rdx
    rcx = v3632;

    // 0x142127a0c: mov rdi, qword ptr [r9 + 0x88]
    rdi = v2058;

    // 0x142127a13: mov eax, edi
    rax = t1;

    // 0x142127a1b: and eax, r8d
    rax = t2;

    // 0x142127a1e: lea edx, [rdi + 4]
    rdx = t3;

    // 0x142127a21: and edx, r8d
    rdx = t4;

    // 0x142127a24: mov rsi, rdi
    rsi = v3697;

    // 0x142127a27: shr rsi, 0x15
    rsi = t5;

    // 0x142127a2b: mov ebx, esi
    rbx = t6;

    // 0x142127a2d: and ebx, r8d
    rbx = t7;

    // 0x142127a32: adc esi, 0
    rsi = t8;

    // 0x142127a35: mov r8, qword ptr [r9]
    r8 = v2710;

    // 0x142127a3c: mov r8, qword ptr [r9 + 8]
    r8 = v2048;

    // 0x142127a44: mov r15, qword ptr [r9 + 0x50]
    r15 = v2054;

    // 0x142127a48: mov r8, qword ptr [r9 + 0x150]
    r8 = v2403;

    // 0x142127a53: mov r13, qword ptr [r9 + 0x158]
    r13 = v2059;

    // 0x142127a5a: mov r8, qword ptr [r9 + 0x170]
    r8 = v2049;

    // 0x142127a76: mov eax, esi
    rax = t8;

    // 0x142127a78: shl rsi, 0x15
    rsi = t9;

    // 0x142127a7c: or rdx, rsi
    rdx = t10;

    // 0x142127a85: and eax, r8d
    rax = t11;

    // 0x142127a88: mov rcx, rdi
    rcx = v3697;

    // 0x142127a8b: shr rcx, 0x2a
    rcx = t12;

    // 0x142127a8f: mov esi, ecx
    rsi = t13;

    // 0x142127a91: and esi, r8d
    rsi = t14;

    // 0x142127a9c: adc ecx, 0
    rcx = t15;

    // 0x142127a9f: mov eax, ecx
    rax = t15;

    // 0x142127aa1: shl rcx, 0x2a
    rcx = t16;

    // 0x142127aaf: and rdx, r8
    rdx = t17;

    // 0x142127ab2: or rdx, rcx
    rdx = t18;

    // 0x142127ab5: and eax, r9d
    rax = t19;

    // 0x142127ab8: mov rcx, rdi
    rcx = v3697;

    // 0x142127abb: shr rcx, 0x3f
    rcx = t20;

    // 0x142127ac1: seta al
    rax = t21;

    // 0x142127ac4: xor al, cl
    rax = t22;

    // 0x142127ac6: movzx eax, al
    rax = t23;

    // 0x142127ac9: shl rax, 0x3f
    rax = t24;

    // 0x142127acd: btr rdx, 0x3f
    rdx = t25;

    // 0x142127ad2: or rdx, rax
    rdx = t26;

    // 0x142127ae3: mov r9, rax
    r9 = v3974;

    // 0x142127ae6: xor r9, r8
    r9 = v3976;

    // 0x142127aed: mov rcx, r9
    rcx = v3987;

    // 0x142127af4: mov rsi, r9
    rsi = v3987;

    // 0x142127b08: mov r11, rax
    r11 = v3974;

    // 0x142127b0b: xor r11, r10
    r11 = v4016;

    // 0x142127b12: mov rcx, r11
    rcx = v4027;

    // 0x142127b19: mov rbx, r11
    rbx = v4027;

    // 0x142127b4b: mov r10, rax
    r10 = v3974;

    // 0x142127b4e: xor r10, r8
    r10 = v4094;

    // 0x142127b55: mov rcx, r10
    rcx = v4105;

    // 0x142127b5c: mov r11, r10
    r11 = v4105;

    // 0x142127b7d: mov r8, rdx
    r8 = v3967;

    // 0x142127b87: sub r8, r11
    r8 = t27;

    // 0x142127b8c: or rcx, r9
    rcx = v4087;

    // 0x142127b9c: xor rax, r9
    rax = v4189;

    // 0x142127ba3: mov rcx, rax
    rcx = v4198;

    // 0x142127baa: mov r10, rax
    r10 = v4198;

    // 0x142127bd9: sub rax, rdx
    rax = t28;

    // 0x142127bdc: imul rax, rcx
    rax = v4273;

    // 0x142127be0: add rax, r8
    rax = t29;

    // 0x142127c01: mov r12, rsi
    r12 = v4308;

    // 0x142127c3b: mov rsi, r13
    rsi = v3801;

    // 0x142127c3e: xor rsi, rdx
    rsi = t30;

    // 0x142127c41: imul rsi, rdx
    rsi = t31;

    // 0x142127c45: mov rcx, rsi
    rcx = v4432;

    // 0x142127c48: shr rcx, 0x3c
    rcx = t32;

    // 0x142127c4c: mov r8, rsi
    r8 = v4432;

    // 0x142127c4f: shr r8, 0x20
    r8 = t33;

    // 0x142127c53: shr r8, cl
    r8 = t34;

    // 0x142127c60: xor r8, rsi
    r8 = t35;

    // 0x142127c63: imul r8, rdx
    r8 = t36;

    // 0x142127c67: mov rbx, r8
    rbx = v4482;

    // 0x142127c74: mov rsi, r13
    rsi = v3801;

    // 0x142127c77: xor rsi, rax
    rsi = t37;

    // 0x142127c7a: imul rsi, rax
    rsi = t38;

    // 0x142127c7e: mov rcx, rsi
    rcx = v4499;

    // 0x142127c81: shr rcx, 0x3c
    rcx = t39;

    // 0x142127c85: mov rdx, rsi
    rdx = v4499;

    // 0x142127c88: shr rdx, 0x20
    rdx = t40;

    // 0x142127c8c: shr rdx, cl
    rdx = t41;

    // 0x142127c99: mov r9, r13
    r9 = v3801;

    // 0x142127c9c: xor r9, r8
    r9 = t42;

    // 0x142127c9f: imul r9, r8
    r9 = t43;

    // 0x142127ca3: mov rcx, r9
    rcx = v4539;

    // 0x142127ca6: shr rcx, 0x3c
    rcx = t44;

    // 0x142127caa: mov r11, r9
    r11 = v4539;

    // 0x142127cad: shr r11, 0x20
    r11 = t45;

    // 0x142127cb1: shr r11, cl
    r11 = t46;

    // 0x142127cb4: xor rdx, rsi
    rdx = t47;

    // 0x142127cb7: imul rdx, rax
    rdx = t48;

    // 0x142127cbb: xor r11, r9
    r11 = t49;

    // 0x142127cbe: imul r11, r8
    r11 = t50;

    // 0x142127cc2: xor rbx, rdx
    rbx = t51;

    // 0x142127cd6: add rax, rbx
    rax = t52;

    // 0x142127cd9: xor r11, rdx
    r11 = t53;

    // 0x142127ce8: xor r8, r11
    r8 = t54;

    // 0x142127ceb: setne cl
    rcx = t55;

    // 0x142127d03: mov r9, r13
    r9 = v3801;

    // 0x142127d06: xor r9, rsi
    r9 = t56;

    // 0x142127d09: imul r9, rsi
    r9 = t57;

    // 0x142127d0d: mov rcx, r9
    rcx = v4676;

    // 0x142127d10: shr rcx, 0x3c
    rcx = t58;

    // 0x142127d14: mov r11, r9
    r11 = v4676;

    // 0x142127d17: shr r11, 0x20
    r11 = t59;

    // 0x142127d1b: shr r11, cl
    r11 = t60;

    // 0x142127d1e: xor r11, r9
    r11 = t61;

    // 0x142127d21: imul r11, rsi
    r11 = t62;

    // 0x142127d25: xor r11, rdx
    r11 = t63;

    // 0x142127d34: xor rcx, r11
    rcx = t64;

    // 0x142127d37: setne sil
    rsi = t65;

    // 0x142127d44: or rcx, r8
    rcx = t66;

    // 0x142127d47: sete sil
    rsi = t67;

    // 0x142127d55: mov r9, r13
    r9 = v3801;

    // 0x142127d58: xor r9, r8
    r9 = t68;

    // 0x142127d5b: imul r9, r8
    r9 = t69;

    // 0x142127d5f: mov rcx, r9
    rcx = v4779;

    // 0x142127d62: shr rcx, 0x3c
    rcx = t70;

    // 0x142127d66: mov r11, r9
    r11 = v4779;

    // 0x142127d69: shr r11, 0x20
    r11 = t71;

    // 0x142127d6d: shr r11, cl
    r11 = t72;

    // 0x142127d70: xor r11, r9
    r11 = t73;

    // 0x142127d73: imul r11, r8
    r11 = t74;

    // 0x142127d77: xor r11, rdx
    r11 = t75;

    // 0x142127d8c: setne r8b
    r8 = t76;

    // 0x142127d97: sete dl
    rdx = t77;

    // 0x142127d9a: mov r11, rdx
    r11 = v4863;

    // 0x142127da7: mov r9, r15
    r9 = v3786;

    // 0x142127daa: xor r9, rdx
    r9 = t78;

    // 0x142127dad: imul r9, rdx
    r9 = t79;

    // 0x142127db1: mov rcx, r9
    rcx = v4878;

    // 0x142127db4: shr rcx, 0x3c
    rcx = t80;

    // 0x142127db8: mov r8, r9
    r8 = v4878;

    // 0x142127dbb: shr r8, 0x20
    r8 = t81;

    // 0x142127dbf: shr r8, cl
    r8 = t82;

    // 0x142127dc2: and r11d, esi
    r11 = t83;

    // 0x142127dc5: mov rbx, r11
    rbx = v4908;

    // 0x142127dcc: xor r8, r9
    r8 = t84;

    // 0x142127dd9: mov r11, r15
    r11 = v3786;

    // 0x142127ddc: xor r11, r9
    r11 = t85;

    // 0x142127ddf: imul r11, r9
    r11 = t86;

    // 0x142127de3: mov rcx, r11
    rcx = v4946;

    // 0x142127de6: shr rcx, 0x3c
    rcx = t87;

    // 0x142127dea: mov rsi, r11
    rsi = v4946;

    // 0x142127ded: shr rsi, 0x20
    rsi = t88;

    // 0x142127df1: shr rsi, cl
    rsi = t89;

    // 0x142127df4: xor rsi, r11
    rsi = t90;

    // 0x142127df7: imul rsi, r9
    rsi = t91;

    // 0x142127dfb: imul r8, rdx
    r8 = t92;

    // 0x142127dff: xor rsi, r8
    rsi = t93;

    // 0x142127e0c: mov r11, r15
    r11 = v3786;

    // 0x142127e0f: xor r11, r9
    r11 = t94;

    // 0x142127e12: imul r11, r9
    r11 = t95;

    // 0x142127e16: mov rcx, r11
    rcx = v5008;

    // 0x142127e19: shr rcx, 0x3c
    rcx = t96;

    // 0x142127e1d: mov r14, r11
    r14 = v5008;

    // 0x142127e20: shr r14, 0x20
    r14 = t97;

    // 0x142127e24: shr r14, cl
    r14 = t98;

    // 0x142127e31: xor rcx, rsi
    rcx = t99;

    // 0x142127e34: xor r14, r11
    r14 = t100;

    // 0x142127e37: imul r14, r9
    r14 = t101;

    // 0x142127e3b: xor r14, r8
    r14 = t102;

    // 0x142127e48: xor r9, r14
    r9 = t103;

    // 0x142127e4b: or r9, rcx
    r9 = t104;

    // 0x142127e58: mov r11, r15
    r11 = v3786;

    // 0x142127e5b: mov r13, r15
    r13 = v3786;

    // 0x142127e65: xor r11, rsi
    r11 = t105;

    // 0x142127e68: imul r11, rsi
    r11 = t106;

    // 0x142127e6c: mov rcx, r11
    rcx = v5104;

    // 0x142127e6f: shr rcx, 0x3c
    rcx = t107;

    // 0x142127e73: mov r14, r11
    r14 = v5104;

    // 0x142127e76: shr r14, 0x20
    r14 = t108;

    // 0x142127e7a: shr r14, cl
    r14 = t109;

    // 0x142127e7d: xor r14, r11
    r14 = t110;

    // 0x142127e80: imul r14, rsi
    r14 = t111;

    // 0x142127e84: xor r14, r8
    r14 = t112;

    // 0x142127e91: xor rcx, r14
    rcx = t113;

    // 0x142127e94: imul rax, rbx
    rax = t114;

    // 0x142127e98: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2835;

    // 0x142127e9f: mov r15, qword ptr [rbp - 0x18]
    r15 = v2796;

    // 0x142127eb0: sub rsi, rax
    rsi = t115;

    // 0x142127ebf: or rcx, r9
    rcx = t116;

    // 0x142127ec7: sete cl
    rcx = t117;

    // 0x142127ecc: mov rbx, rcx
    rbx = v5215;

    // 0x142127edd: mov r11, r13
    r11 = v5084;

    // 0x142127ee0: xor r11, r9
    r11 = t118;

    // 0x142127ee3: imul r11, r9
    r11 = t119;

    // 0x142127ee7: mov rcx, r11
    rcx = v5246;

    // 0x142127eea: shr rcx, 0x3c
    rcx = t120;

    // 0x142127eee: mov r14, r11
    r14 = v5246;

    // 0x142127ef1: shr r14, 0x20
    r14 = t121;

    // 0x142127ef5: shr r14, cl
    r14 = t122;

    // 0x142127ef8: xor r14, r11
    r14 = t123;

    // 0x142127efb: imul r14, r9
    r14 = t124;

    // 0x142127eff: xor r14, r8
    r14 = t125;

    // 0x142127f02: add rsi, rax
    rsi = v5160;

    // 0x142127f05: sub r14, rsi
    r14 = t126;

    // 0x142127f12: add r13, r14
    r13 = t127;

    // 0x142127f19: add r13, rsi
    r13 = v5293;

    // 0x142127f1c: mov rax, rdi
    rax = v3697;

    // 0x142127f1f: xor rax, rdx
    rax = t128;

    // 0x142127f22: imul rax, rdx
    rax = t129;

    // 0x142127f26: mov rcx, rax
    rcx = v5340;

    // 0x142127f29: shr rcx, 0x3c
    rcx = t130;

    // 0x142127f2d: mov rsi, rax
    rsi = v5340;

    // 0x142127f30: shr rsi, 0x20
    rsi = t131;

    // 0x142127f34: shr rsi, cl
    rsi = t132;

    // 0x142127f37: xor rsi, rax
    rsi = t133;

    // 0x142127f44: mov r9, rdi
    r9 = v3697;

    // 0x142127f47: xor r9, r8
    r9 = t134;

    // 0x142127f4a: imul r9, r8
    r9 = t135;

    // 0x142127f4e: mov rcx, r9
    rcx = v5387;

    // 0x142127f51: shr rcx, 0x3c
    rcx = t136;

    // 0x142127f55: mov rax, r9
    rax = v5387;

    // 0x142127f58: shr rax, 0x20
    rax = t137;

    // 0x142127f5c: shr rax, cl
    rax = t138;

    // 0x142127f5f: imul rsi, rdx
    rsi = t139;

    // 0x142127f63: xor rax, r9
    rax = t140;

    // 0x142127f66: imul rax, r8
    rax = t141;

    // 0x142127f6a: xor rsi, rax
    rsi = t142;

    // 0x142127f77: mov r8, rdi
    r8 = v3697;

    // 0x142127f7a: xor r8, rdx
    r8 = t143;

    // 0x142127f7d: imul r8, rdx
    r8 = t144;

    // 0x142127f81: mov rcx, r8
    rcx = v5449;

    // 0x142127f84: shr rcx, 0x3c
    rcx = t145;

    // 0x142127f88: mov r9, r8
    r9 = v5449;

    // 0x142127f8b: shr r9, 0x20
    r9 = t146;

    // 0x142127f8f: shr r9, cl
    r9 = t147;

    // 0x142127f9c: xor rcx, rsi
    rcx = t148;

    // 0x142127f9f: xor r9, r8
    r9 = t149;

    // 0x142127fa2: imul r9, rdx
    r9 = t150;

    // 0x142127fa6: xor r9, rax
    r9 = t151;

    // 0x142127fb3: xor rdx, r9
    rdx = t152;

    // 0x142127fb6: mov r8, qword ptr [rbp - 8]
    r8 = v2899;

    // 0x142127fca: sub r15, r13
    r15 = t153;

    // 0x142127fd9: or rdx, rcx
    rdx = t154;

    // 0x142127fdc: sete dl
    rdx = t155;

    // 0x142127fdf: and dl, r8b
    rdx = t156;

    // 0x142127fec: mov r9, rdi
    r9 = v3697;

    // 0x142127fef: xor r9, rsi
    r9 = t157;

    // 0x142127ff2: imul r9, rsi
    r9 = t158;

    // 0x142127ff6: mov rcx, r9
    rcx = v5579;

    // 0x142127ff9: shr rcx, 0x3c
    rcx = t159;

    // 0x142127ffd: mov r11, r9
    r11 = v5579;

    // 0x142128000: shr r11, 0x20
    r11 = t160;

    // 0x142128004: shr r11, cl
    r11 = t161;

    // 0x142128007: xor r11, r9
    r11 = t162;

    // 0x14212800a: imul r11, rsi
    r11 = t163;

    // 0x14212800e: xor r11, rax
    r11 = t164;

    // 0x142128023: sete sil
    rsi = t165;

    // 0x14212803a: xor rdi, rdx
    rdi = t166;

    // 0x14212803d: imul rdi, rdx
    rdi = t167;

    // 0x142128041: mov rcx, rdi
    rcx = v5669;

    // 0x142128044: shr rcx, 0x3c
    rcx = t168;

    // 0x142128048: mov rsi, rdi
    rsi = v5669;

    // 0x14212804b: shr rsi, 0x20
    rsi = t169;

    // 0x14212804f: shr rsi, cl
    rsi = t170;

    // 0x142128052: xor rsi, rdi
    rsi = t171;

    // 0x142128055: imul rsi, rdx
    rsi = t172;

    // 0x142128059: xor rsi, rax
    rsi = t173;

    // 0x142128063: mov rax, rsi
    rax = v5709;

    // 0x142128066: sub rax, r13
    rax = t174;

    // 0x142128069: sub rax, r15
    rax = v5729;

    // 0x14212807a: add r8, rax
    r8 = t175;

    // 0x142128087: mov rbx, r12
    rbx = v4332;

    // 0x14212808a: mov r9, r12
    r9 = v4332;

    // 0x14212808d: xor r9, rsi
    r9 = v5766;

    // 0x142128094: mov rcx, r9
    rcx = v5779;

    // 0x14212809b: mov rdx, r9
    rdx = v5779;

    // 0x1421280af: mov r14, r12
    r14 = v4332;

    // 0x1421280b2: xor r14, r11
    r14 = v5808;

    // 0x1421280b9: mov rcx, r14
    rcx = v5819;

    // 0x1421280c0: mov rax, r14
    rax = v5819;

    // 0x1421280f2: mov rsi, r12
    rsi = v4332;

    // 0x1421280f5: xor rsi, rdx
    rsi = v5886;

    // 0x1421280fc: mov rcx, rsi
    rcx = v5897;

    // 0x142128103: mov r11, rsi
    r11 = v5897;

    // 0x14212810a: shr r11, cl
    r11 = v5912;

    // 0x142128129: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2796;

    // 0x14212812d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2970;

    // 0x142128140: add rsi, r13
    rsi = v5323;

    // 0x14212814d: sub rdx, rsi
    rdx = t176;

    // 0x142128150: add rdx, 0x447e1
    rdx = t177;

    // 0x14212816c: mov r14, r12
    r14 = v4332;

    // 0x14212816f: xor r14, r11
    r14 = v6022;

    // 0x142128176: mov rcx, r14
    rcx = v6033;

    // 0x14212817d: mov r15, r14
    r15 = v6033;

    // 0x142128187: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4293;

    // 0x1421281b6: mov r11, rdi
    r11 = v6115;

    // 0x1421281c3: xor rbx, r10
    rbx = v6119;

    // 0x1421281ca: mov rcx, rbx
    rcx = v6128;

    // 0x1421281d1: mov r14, rbx
    r14 = v6128;

    // 0x1421281f0: mov rax, r14
    rax = v6188;

    // 0x1421281f3: sub rax, r13
    rax = t178;

    // 0x1421281f6: sub rax, qword ptr [rbp - 0x38]
    rax = v6197;

    // 0x1421281fa: sub rax, r8
    rax = v6205;

    // 0x1421281fd: sub rax, rdx
    rax = v6213;

    // 0x14212820a: add rcx, rax
    rcx = t179;

    // 0x14212820d: add rsi, qword ptr [rbp - 0x28]
    rsi = t180;

    // 0x142128211: add rsi, rdx
    rsi = v6239;

    // 0x14212821e: add rax, rsi
    rax = t181;

    // 0x142128225: add rax, rcx
    rax = v6257;

    // 0x14212822c: mov rax, qword ptr [rbp - 0x60]
    rax = v3788;

    // 0x142128230: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3773;

    // 0x142128234: sub rcx, rax
    rcx = t182;

    // 0x14212823b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5215;

    // 0x14212823f: or rdx, qword ptr [rbp - 0x58]
    rdx = v5187;

    // 0x14212824a: mov rsi, rdx
    rsi = v6313;

    // 0x14212824d: or rsi, qword ptr [rbp - 0x50]
    rsi = v4908;

    // 0x142128251: imul rsi, rcx
    rsi = t183;

    // 0x142128259: add rax, rsi
    rax = t184;

    // 0x142128260: mov rax, qword ptr [rbp - 8]
    rax = v5642;

    // 0x142128264: or rax, qword ptr [rbp - 0x10]
    rax = v5535;

    // 0x142128274: mov r12, qword ptr [rbp - 0x40]
    r12 = v3801;

    // 0x142128278: mov eax, r12d
    rax = t185;

    // 0x14212827b: and eax, ecx
    rax = t186;

    // 0x14212827d: add eax, eax
    rax = t187;

    // 0x14212827f: lea esi, [r12 + rcx]
    rsi = t188;

    // 0x142128288: and esi, edx
    rsi = t189;

    // 0x14212828a: neg eax
    rax = t190;

    // 0x14212828c: lea r13d, [r12 + rax]
    r13 = t191;

    // 0x142128290: add r13d, 0x9aa02
    r13 = t192;

    // 0x142128297: and r13d, edx
    r13 = t193;

    // 0x14212829a: mov rax, r12
    rax = v6396;

    // 0x14212829d: shr rax, 0x15
    rax = t194;

    // 0x1421282a1: mov rdx, r12
    rdx = v6396;

    // 0x1421282a4: shr rdx, 0x14
    rdx = t195;

    // 0x1421282a8: and edx, 0x51da2
    rdx = t196;

    // 0x1421282b2: setb dil
    rdi = t197;

    // 0x1421282bc: seta r15b
    r15 = t198;

    // 0x1421282c0: add eax, edi
    rax = t199;

    // 0x1421282c2: mov r8d, edi
    r8 = t200;

    // 0x1421282cd: lea edi, [rax + rcx]
    rdi = t201;

    // 0x1421282d0: mov esi, edi
    rsi = t201;

    // 0x1421282d2: sub edi, edx
    rdi = t202;

    // 0x1421282d4: sub edi, r15d
    rdi = t203;

    // 0x1421282d7: mov r10d, edi
    r10 = t203;

    // 0x1421282da: shl rdi, 0x15
    rdi = t204;

    // 0x1421282de: or r13, rdi
    r13 = t205;

    // 0x1421282e6: and esi, edi
    rsi = t206;

    // 0x1421282e8: and r10d, edi
    r10 = t207;

    // 0x1421282eb: mov r9, r12
    r9 = v6396;

    // 0x1421282ee: shr r9, 0x2a
    r9 = t208;

    // 0x1421282f2: mov r11, r12
    r11 = v6396;

    // 0x1421282f5: shr r11, 0x29
    r11 = t209;

    // 0x1421282f9: and r11d, 0xabcb
    r11 = t210;

    // 0x142128304: setb bl
    rbx = t211;

    // 0x14212830e: sete cl
    rcx = t212;

    // 0x142128311: mov eax, ecx
    rax = t213;

    // 0x142128313: and eax, r8d
    rax = t214;

    // 0x142128316: or eax, ebx
    rax = t215;

    // 0x14212831a: or edx, r15d
    rdx = t216;

    // 0x14212831d: sete dil
    rdi = t217;

    // 0x142128321: mov edx, edi
    rdx = t218;

    // 0x142128323: and edx, r15d
    rdx = t219;

    // 0x14212832c: seta r8b
    r8 = t220;

    // 0x142128330: add eax, r9d
    rax = t221;

    // 0x14212833d: and r13, rsi
    r13 = t222;

    // 0x142128340: or edx, r8d
    rdx = t223;

    // 0x142128348: lea r10d, [rax + rsi]
    r10 = t224;

    // 0x14212834c: mov esi, r10d
    rsi = t224;

    // 0x142128355: and esi, r9d
    rsi = t225;

    // 0x142128358: sub r10d, r11d
    r10 = t226;

    // 0x14212835b: sub r10d, edx
    r10 = t227;

    // 0x14212835e: and r9d, r10d
    r9 = t228;

    // 0x142128361: shl r10, 0x2a
    r10 = t229;

    // 0x142128365: or r13, r10
    r13 = t230;

    // 0x142128368: mov r10, r12
    r10 = v6396;

    // 0x14212836b: shr r10, 0x3f
    r10 = t231;

    // 0x14212836f: shr r12, 0x3e
    r12 = t232;

    // 0x142128373: xor r12d, r10d
    r12 = t233;

    // 0x142128376: and cl, byte ptr [rbp - 0x64]
    rcx = t234;

    // 0x142128379: or bl, cl
    rbx = t235;

    // 0x142128380: sete al
    rax = t236;

    // 0x142128383: and al, bl
    rax = t237;

    // 0x14212838c: setb cl
    rcx = t238;

    // 0x14212838f: or cl, al
    rcx = t239;

    // 0x142128391: xor cl, r12b
    rcx = t240;

    // 0x142128397: seta al
    rax = t241;

    // 0x14212839a: and dil, r15b
    rdi = t242;

    // 0x14212839d: or r8b, dil
    r8 = t243;

    // 0x1421283a0: add edx, r11d
    rdx = t244;

    // 0x1421283a3: sete dl
    rdx = t245;

    // 0x1421283a6: and dl, r8b
    rdx = t246;

    // 0x1421283a9: or dl, al
    rdx = t247;

    // 0x1421283ab: xor dl, cl
    rdx = t248;

    // 0x1421283ad: movzx eax, dl
    rax = t249;

    // 0x1421283b0: shl rax, 0x3f
    rax = t250;

    // 0x1421283b4: btr r13, 0x3f
    r13 = t251;

    // 0x1421283b9: mov r11, qword ptr [rbp - 0x60]
    r11 = v6355;

    // 0x1421283bd: sub r13, r11
    r13 = t252;

    // 0x1421283c0: add r13, rax
    r13 = t253;

    // 0x1421283c3: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4590;

    // 0x1421283ca: mov rax, qword ptr [rbp - 0x28]
    rax = v3760;

    // 0x1421283ce: lea rcx, [rax + rsi]
    rcx = t254;

    // 0x1421283e0: sub rax, rcx
    rax = t255;

    // 0x1421283e8: add rsi, rax
    rsi = v6972;

    // 0x1421283eb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5709;

    // 0x1421283f2: sub rdi, rsi
    rdi = t256;

    // 0x1421283ff: add rdx, rdi
    rdx = t257;

    // 0x142128402: mov rcx, qword ptr [rbp - 8]
    rcx = v5642;

    // 0x14212840a: lea rdi, [rsi + rdx]
    rdi = v7003;

    // 0x14212840e: mov r8, rsi
    r8 = v7003;

    // 0x14212841b: sub rsi, rdi
    rsi = t258;

    // 0x14212841e: sub r14, r8
    r14 = t259;

    // 0x142128421: mov r10, qword ptr [rbp - 0x18]
    r10 = v5968;

    // 0x142128429: sub r14, rdx
    r14 = v7051;

    // 0x14212842c: sub r14, rsi
    r14 = v7065;

    // 0x142128439: add rdi, r14
    rdi = t260;

    // 0x14212843c: mov r8, qword ptr [rbp - 0x10]
    r8 = v5535;

    // 0x142128440: or r8, r10
    r8 = v7059;

    // 0x142128443: or r8, rcx
    r8 = v7031;

    // 0x142128446: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6313;

    // 0x14212844d: or r8, rbx
    r8 = v7107;

    // 0x142128450: or r8, qword ptr [rbp - 0x50]
    r8 = v4908;

    // 0x142128454: mov r9, qword ptr [rbp - 0x48]
    r9 = v6159;

    // 0x142128458: or r8, r9
    r8 = v7116;

    // 0x14212845f: or r9, r10
    r9 = v7059;

    // 0x142128462: mov r10, qword ptr [rbp - 0x20]
    r10 = v6292;

    // 0x142128466: sub r10, qword ptr [rbp - 0x38]
    r10 = t261;

    // 0x14212846a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6376;

    // 0x142128475: add r11, r13
    r11 = v6954;

    // 0x142128478: sub r10, r13
    r10 = v7145;

    // 0x14212847f: add r10, r11
    r10 = v7159;

    // 0x142128482: mov r12, qword ptr [rbp - 0x78]
    r12 = v2673;

    // 0x142128486: mov r13, qword ptr [rbp - 0x30]
    r13 = v6269;

    // 0x142128493: mov r10, qword ptr [rbp - 0x80]
    r10 = v2794;

    // 0x142128497: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3632;

    // 0x1421284a1: imul r10, r8
    r10 = t262;

    // 0x1421284a5: add r10, r11
    r10 = t263;

    // 0x1421284b0: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4850;

    // 0x1421284b7: or r8, qword ptr [rbp - 0xc0]
    r8 = t264;

    // 0x1421284be: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4641;

    // 0x1421284c5: or r14, r8
    r14 = t265;

    // 0x1421284c8: or r14, rbx
    r14 = v7259;

    // 0x1421284d9: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3803;

    // 0x1421284e0: imul r10, r15
    r10 = t266;

    // 0x1421284e4: imul r14, r15
    r14 = t267;

    // 0x1421284f6: imul rbx, r14
    rbx = t268;

    // 0x1421284fa: add rbx, r10
    rbx = t269;

    // 0x1421284fd: imul r15, r11
    r15 = t270;

    // 0x142128501: add r15, qword ptr [rbp - 0xa8]
    r15 = t271;

    // 0x142128508: imul r14, r8
    r14 = t272;

    // 0x14212850c: add r15, r14
    r15 = t273;

    // 0x142128513: add rbx, r15
    rbx = v7295;

    // 0x142128516: sub r14, r15
    r14 = v7315;

    // 0x14212851d: add r14, rbx
    r14 = v7331;

    // 0x142128528: add rax, qword ptr [rbp - 0x40]
    rax = v6976;

    // 0x14212852c: add rax, rdx
    rax = v7370;

    // 0x14212852f: add rax, rsi
    rax = v7378;

    // 0x14212853c: add rcx, rax
    rcx = t274;

    // 0x14212853f: add rcx, rdi
    rcx = v7396;

    // 0x142128560: mov r10, qword ptr [rbp - 0x50]
    r10 = v4908;

    // 0x142128564: mov rax, r10
    rax = v7444;

    // 0x142128571: imul r10, rcx
    r10 = t275;

    // 0x14212857f: add rcx, r10
    rcx = t276;

    // 0x142128587: sub r10, rcx
    r10 = v7450;

    // 0x142128594: add rdx, r10
    rdx = t277;

    // 0x14212859c: sub r10, rdx
    r10 = v7468;

    // 0x1421285a9: add rsi, r10
    rsi = t278;

    // 0x1421285b1: sub r10, rsi
    r10 = v7490;

    // 0x1421285be: add rdi, r10
    rdi = t279;

    // 0x1421285d0: imul rax, r8
    rax = t280;

    // 0x1421285d4: sub r10, rdi
    r10 = v7512;

    // 0x1421285d7: add r10, r8
    r10 = t281;

    // 0x1421285de: add rax, qword ptr [rbp - 0xe0]
    rax = t282;

    // 0x1421285e5: add rax, rcx
    rax = v7560;

    // 0x1421285e8: add rax, rdx
    rax = v7568;

    // 0x1421285eb: add rax, rsi
    rax = v7576;

    // 0x1421285ee: add rax, rdi
    rax = v7584;

    // 0x1421285f1: add rax, r13
    rax = t283;

    // 0x1421285fe: add rcx, r10
    rcx = v7608;

    // 0x142128601: add rcx, rax
    rcx = t284;

    // 0x14212860b: pop rbp
    rbp = v2057;

    // 0x14041adcf: mov rsp, r12
    rsp = v7187;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7179;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7229;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7351;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041addf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee77 = t292;
    *(uint8_t*)0x7fff001fee76 = t293;
    *(uint8_t*)0x7fff001fee75 = t294;
    *(uint8_t*)0x7fff001fee74 = t295;
    *(uint8_t*)0x7fff001fee73 = t296;
    *(uint8_t*)0x7fff001fee72 = t297;
    *(uint8_t*)0x7fff001fee71 = t298;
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
    *(uint8_t*)0x7fff001fee97 = t299;
    *(uint8_t*)0x7fff001fee96 = t300;
    *(uint8_t*)0x7fff001fee95 = t301;
    *(uint8_t*)0x7fff001fee94 = t302;
    *(uint8_t*)0x7fff001fee93 = t303;
    *(uint8_t*)0x7fff001fee92 = t304;
    *(uint8_t*)0x7fff001fee91 = t305;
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
    *(uint8_t*)0x7fff001feecf = t306;
    *(uint8_t*)0x7fff001feece = t307;
    *(uint8_t*)0x7fff001feecd = t308;
    *(uint8_t*)0x7fff001feecc = t309;
    *(uint8_t*)0x7fff001feecb = t310;
    *(uint8_t*)0x7fff001feeca = t311;
    *(uint8_t*)0x7fff001feec9 = t312;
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
    *(uint8_t*)0x7fff001fee27 = t313;
    *(uint8_t*)0x7fff001fee26 = t314;
    *(uint8_t*)0x7fff001fee25 = t315;
    *(uint8_t*)0x7fff001fee24 = t316;
    *(uint8_t*)0x7fff001fee23 = t317;
    *(uint8_t*)0x7fff001fee22 = t318;
    *(uint8_t*)0x7fff001fee21 = t319;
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
    *(uint8_t*)0x7fff001fef2f = t320;
    *(uint8_t*)0x7fff001fef2e = t321;
    *(uint8_t*)0x7fff001fef2d = t322;
    *(uint8_t*)0x7fff001fef2c = t323;
    *(uint8_t*)0x7fff001fef2b = t324;
    *(uint8_t*)0x7fff001fef2a = t325;
    *(uint8_t*)0x7fff001fef29 = t326;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t327;
    *(uint8_t*)0x7fff001fef3e = t328;
    *(uint8_t*)0x7fff001fef3d = t329;
    *(uint8_t*)0x7fff001fef3c = t330;
    *(uint8_t*)0x7fff001fef3b = t331;
    *(uint8_t*)0x7fff001fef3a = t332;
    *(uint8_t*)0x7fff001fef39 = t333;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t334;
    *(uint8_t*)0x7fff001fef46 = t335;
    *(uint8_t*)0x7fff001fef45 = t336;
    *(uint8_t*)0x7fff001fef44 = t337;
    *(uint8_t*)0x7fff001fef43 = t338;
    *(uint8_t*)0x7fff001fef42 = t339;
    *(uint8_t*)0x7fff001fef41 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef97 = t348;
    *(uint8_t*)0x7fff001fef96 = t349;
    *(uint8_t*)0x7fff001fef95 = t350;
    *(uint8_t*)0x7fff001fef94 = t351;
    *(uint8_t*)0x7fff001fef93 = t352;
    *(uint8_t*)0x7fff001fef92 = t353;
    *(uint8_t*)0x7fff001fef91 = t354;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t355;
    *(uint8_t*)0x7fff001fef9e = t356;
    *(uint8_t*)0x7fff001fef9d = t357;
    *(uint8_t*)0x7fff001fef9c = t358;
    *(uint8_t*)0x7fff001fef9b = t359;
    *(uint8_t*)0x7fff001fef9a = t360;
    *(uint8_t*)0x7fff001fef99 = t361;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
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

    // 0x140425c0f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14278df5e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14278df6f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142127773: push rbp
    *(uint8_t*)0x7fff001fee37 = t341;
    *(uint8_t*)0x7fff001fee36 = t342;
    *(uint8_t*)0x7fff001fee35 = t343;
    *(uint8_t*)0x7fff001fee34 = t344;
    *(uint8_t*)0x7fff001fee33 = t345;
    *(uint8_t*)0x7fff001fee32 = t346;
    *(uint8_t*)0x7fff001fee31 = t347;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421277af: cmp r9, rdx
    *(bytes<0>*)<sym> = 0xecfd7f5b42d4c21a;

    // 0x1421277b2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x1421277ba: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x1421277ec: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x91a963c1f2e4b880;

    // 0x1421277f6: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2899;

    // 0x14212782b: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x89bc2148496fbdfe;

    // 0x142127832: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2970;

    // 0x142127868: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x142127888: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3099;

    // 0x1421278bb: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x1421278d0: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1421278db: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142127916: cmp qword ptr [rbp - 0x20], r11
    *(bytes<0>*)<sym> = v3099;

    // 0x14212793a: cmp rsi, r11
    *(bytes<0>*)<sym> = v3191;

    // 0x142127965: cmp r12d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x47c8ba93;

    // 0x142127991: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14212799c: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421279a3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x68e7dcf5;

    // 0x1421279c8: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3602;

    // 0x1421279dc: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xb4;
    *(uint8_t*)0x7fff001fed5e = 0x73;
    *(uint8_t*)0x7fff001fed5d = 0xee;
    *(uint8_t*)0x7fff001fed5c = 0x7a;
    *(uint8_t*)0x7fff001fed5b = 0xc7;
    *(uint8_t*)0x7fff001fed5a = 0xc8;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v3632;

    // 0x142127a13: mov eax, edi
    *(bytes<0>*)<sym> = t369;

    // 0x142127a1b: and eax, r8d
    *(bytes<0>*)<sym> = t370;

    // 0x142127a1e: lea edx, [rdi + 4]
    *(bytes<0>*)<sym> = t371;

    // 0x142127a21: and edx, r8d
    *(bytes<0>*)<sym> = t372;

    // 0x142127a2b: mov ebx, esi
    *(bytes<0>*)<sym> = t373;

    // 0x142127a2d: and ebx, r8d
    *(bytes<0>*)<sym> = t374;

    // 0x142127a30: cmp edx, eax
    *(bytes<0>*)<sym> = t375;

    // 0x142127a32: adc esi, 0
    *(bytes<0>*)<sym> = t376;

    // 0x142127a38: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x5b;
    *(uint8_t*)0x7fff001fee0e = 0xaa;
    *(uint8_t*)0x7fff001fee0d = 0xd8;
    *(uint8_t*)0x7fff001fee0c = 0xc1;
    *(uint8_t*)0x7fff001fee0b = 0xe1;
    *(uint8_t*)0x7fff001fee0a = 0xdb;
    *(uint8_t*)0x7fff001fee09 = 0x9a;
    *(uint64_t*)0x7fff001fee08 = v3760;

    // 0x142127a40: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t377;
    *(uint8_t*)0x7fff001fee16 = t378;
    *(uint8_t*)0x7fff001fee15 = t379;
    *(uint8_t*)0x7fff001fee14 = t380;
    *(uint8_t*)0x7fff001fee13 = t381;
    *(uint8_t*)0x7fff001fee12 = t382;
    *(uint8_t*)0x7fff001fee11 = t383;
    *(uint64_t*)0x7fff001fee10 = v3773;

    // 0x142127a4f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t384;
    *(uint8_t*)0x7fff001fedd6 = t385;
    *(uint8_t*)0x7fff001fedd5 = t386;
    *(uint8_t*)0x7fff001fedd4 = t387;
    *(uint8_t*)0x7fff001fedd3 = t388;
    *(uint8_t*)0x7fff001fedd2 = t389;
    *(uint8_t*)0x7fff001fedd1 = t390;
    *(uint64_t*)0x7fff001fedd0 = v3788;

    // 0x142127a61: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t391;
    *(uint8_t*)0x7fff001fed66 = t392;
    *(uint8_t*)0x7fff001fed65 = t393;
    *(uint8_t*)0x7fff001fed64 = t394;
    *(uint8_t*)0x7fff001fed63 = t395;
    *(uint8_t*)0x7fff001fed62 = t396;
    *(uint8_t*)0x7fff001fed61 = t397;
    *(uint64_t*)0x7fff001fed60 = v3803;

    // 0x142127a72: mov qword ptr [rax + r14], rcx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v3689;

    // 0x142127a85: and eax, r8d
    *(bytes<0>*)<sym> = t398;

    // 0x142127a8f: mov esi, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x142127a91: and esi, r8d
    *(bytes<0>*)<sym> = t400;

    // 0x142127a9a: cmp eax, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x142127a9c: adc ecx, 0
    *(bytes<0>*)<sym> = t402;

    // 0x142127ab5: and eax, r9d
    *(bytes<0>*)<sym> = t403;

    // 0x142127abf: cmp esi, eax
    *(bytes<0>*)<sym> = t404;

    // 0x142127ac6: movzx eax, al
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x142127bca: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142127be8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4293;

    // 0x142127c0d: cmp dx, cx
    *(bytes<0>*)<sym> = 0x1;

    // 0x142127c25: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142127cc5: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t407;
    *(uint8_t*)0x7fff001fed7e = t408;
    *(uint8_t*)0x7fff001fed7d = t409;
    *(uint8_t*)0x7fff001fed7c = t410;
    *(uint8_t*)0x7fff001fed7b = t411;
    *(uint8_t*)0x7fff001fed7a = t412;
    *(uint8_t*)0x7fff001fed79 = t413;
    *(uint64_t*)0x7fff001fed78 = v4590;

    // 0x142127cee: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4641;

    // 0x142127cff: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t414;
    *(uint8_t*)0x7fff001fedf6 = t415;
    *(uint8_t*)0x7fff001fedf5 = t416;
    *(uint8_t*)0x7fff001fedf4 = t417;
    *(uint8_t*)0x7fff001fedf3 = t418;
    *(uint8_t*)0x7fff001fedf2 = t419;
    *(uint8_t*)0x7fff001fedf1 = t420;
    *(uint64_t*)0x7fff001fedf0 = v3801;

    // 0x142127d3b: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4739;

    // 0x142127d89: cmp r11, rcx
    *(bytes<0>*)<sym> = t421;

    // 0x142127d90: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4850;

    // 0x142127dc2: and r11d, esi
    *(bytes<0>*)<sym> = t422;

    // 0x142127dc8: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t423;
    *(uint8_t*)0x7fff001fede6 = t424;
    *(uint8_t*)0x7fff001fede5 = t425;
    *(uint8_t*)0x7fff001fede4 = t426;
    *(uint8_t*)0x7fff001fede3 = t427;
    *(uint8_t*)0x7fff001fede2 = t428;
    *(uint8_t*)0x7fff001fede1 = t429;
    *(uint64_t*)0x7fff001fede0 = v4908;

    // 0x142127e5e: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t430;
    *(uint8_t*)0x7fff001fed8e = t431;
    *(uint8_t*)0x7fff001fed8d = t432;
    *(uint8_t*)0x7fff001fed8c = t433;
    *(uint8_t*)0x7fff001fed8b = t434;
    *(uint8_t*)0x7fff001fed8a = t435;
    *(uint8_t*)0x7fff001fed89 = t436;
    *(uint64_t*)0x7fff001fed88 = v3786;

    // 0x142127eb7: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5187;

    // 0x142127ecf: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5215;

    // 0x142127fd1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5535;

    // 0x14212801b: cmp r11, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x14212802c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5642;

    // 0x14212805c: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t438;
    *(uint8_t*)0x7fff001fed96 = t439;
    *(uint8_t*)0x7fff001fed95 = t440;
    *(uint8_t*)0x7fff001fed94 = t441;
    *(uint8_t*)0x7fff001fed93 = t442;
    *(uint8_t*)0x7fff001fed92 = t443;
    *(uint8_t*)0x7fff001fed91 = t444;
    *(uint64_t*)0x7fff001fed90 = v5709;

    // 0x14212806c: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5548;

    // 0x142128138: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5968;

    // 0x142128192: mov dword ptr [rcx + r12], r10d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x1;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x1421281af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6dda4c55d4f1a67a;

    // 0x1421281e2: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6159;

    // 0x142128228: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t445;
    *(uint8_t*)0x7fff001fee06 = t446;
    *(uint8_t*)0x7fff001fee05 = t447;
    *(uint8_t*)0x7fff001fee04 = t448;
    *(uint8_t*)0x7fff001fee03 = t449;
    *(uint8_t*)0x7fff001fee02 = t450;
    *(uint8_t*)0x7fff001fee01 = t451;
    *(uint64_t*)0x7fff001fee00 = v6269;

    // 0x142128237: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t452;
    *(uint8_t*)0x7fff001fee16 = t453;
    *(uint8_t*)0x7fff001fee15 = t454;
    *(uint8_t*)0x7fff001fee14 = t455;
    *(uint8_t*)0x7fff001fee13 = t456;
    *(uint8_t*)0x7fff001fee12 = t457;
    *(uint8_t*)0x7fff001fee11 = t458;
    *(uint64_t*)0x7fff001fee10 = v6292;

    // 0x142128243: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6313;

    // 0x142128255: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t459;
    *(uint8_t*)0x7fff001fedfe = t460;
    *(uint8_t*)0x7fff001fedfd = t461;
    *(uint8_t*)0x7fff001fedfc = t462;
    *(uint8_t*)0x7fff001fedfb = t463;
    *(uint8_t*)0x7fff001fedfa = t464;
    *(uint8_t*)0x7fff001fedf9 = t465;
    *(uint64_t*)0x7fff001fedf8 = v6340;

    // 0x14212825c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t466;
    *(uint8_t*)0x7fff001fedd6 = t467;
    *(uint8_t*)0x7fff001fedd5 = t468;
    *(uint8_t*)0x7fff001fedd4 = t469;
    *(uint8_t*)0x7fff001fedd3 = t470;
    *(uint8_t*)0x7fff001fedd2 = t471;
    *(uint8_t*)0x7fff001fedd1 = t472;
    *(uint64_t*)0x7fff001fedd0 = v6355;

    // 0x142128268: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6376;

    // 0x142128278: mov eax, r12d
    *(bytes<0>*)<sym> = t473;

    // 0x14212827b: and eax, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x14212827d: add eax, eax
    *(bytes<0>*)<sym> = t475;

    // 0x14212827f: lea esi, [r12 + rcx]
    *(bytes<0>*)<sym> = t476;

    // 0x142128288: and esi, edx
    *(bytes<0>*)<sym> = t477;

    // 0x14212828a: neg eax
    *(bytes<0>*)<sym> = t478;

    // 0x14212828c: lea r13d, [r12 + rax]
    *(bytes<0>*)<sym> = t479;

    // 0x142128290: add r13d, 0x9aa02
    *(bytes<0>*)<sym> = t480;

    // 0x142128297: and r13d, edx
    *(bytes<0>*)<sym> = t481;

    // 0x1421282a8: and edx, 0x51da2
    *(bytes<0>*)<sym> = t482;

    // 0x1421282b0: cmp esi, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1421282b9: cmp r13d, esi
    *(bytes<0>*)<sym> = t484;

    // 0x1421282c0: add eax, edi
    *(bytes<0>*)<sym> = t485;

    // 0x1421282c2: mov r8d, edi
    *(bytes<0>*)<sym> = t486;

    // 0x1421282c5: mov dword ptr [rbp - 0x64], edi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t487;
    *(uint32_t*)0x7fff001fedcc = t486;

    // 0x1421282cd: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t488;

    // 0x1421282d2: sub edi, edx
    *(bytes<0>*)<sym> = t489;

    // 0x1421282d4: sub edi, r15d
    *(bytes<0>*)<sym> = t490;

    // 0x1421282e6: and esi, edi
    *(bytes<0>*)<sym> = t491;

    // 0x1421282e8: and r10d, edi
    *(bytes<0>*)<sym> = t492;

    // 0x1421282f9: and r11d, 0xabcb
    *(bytes<0>*)<sym> = t493;

    // 0x142128302: cmp esi, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x142128309: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t495;

    // 0x142128311: mov eax, ecx
    *(bytes<0>*)<sym> = t496;

    // 0x142128313: and eax, r8d
    *(bytes<0>*)<sym> = t497;

    // 0x142128316: or eax, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x14212831a: or edx, r15d
    *(bytes<0>*)<sym> = t499;

    // 0x142128321: mov edx, edi
    *(bytes<0>*)<sym> = t500;

    // 0x142128323: and edx, r15d
    *(bytes<0>*)<sym> = t501;

    // 0x142128329: cmp r10d, esi
    *(bytes<0>*)<sym> = t502;

    // 0x142128330: add eax, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x142128340: or edx, r8d
    *(bytes<0>*)<sym> = t504;

    // 0x142128348: lea r10d, [rax + rsi]
    *(bytes<0>*)<sym> = t505;

    // 0x142128355: and esi, r9d
    *(bytes<0>*)<sym> = t506;

    // 0x142128358: sub r10d, r11d
    *(bytes<0>*)<sym> = t507;

    // 0x14212835b: sub r10d, edx
    *(bytes<0>*)<sym> = t508;

    // 0x14212835e: and r9d, r10d
    *(bytes<0>*)<sym> = t509;

    // 0x142128373: xor r12d, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x14212837b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t511;

    // 0x14212838a: cmp esi, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x142128394: cmp r9d, esi
    *(bytes<0>*)<sym> = t513;

    // 0x1421283a0: add edx, r11d
    *(bytes<0>*)<sym> = t514;

    // 0x1421283ad: movzx eax, dl
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x1421283d2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t517;
    *(uint8_t*)0x7fff001fedf6 = t518;
    *(uint8_t*)0x7fff001fedf5 = t519;
    *(uint8_t*)0x7fff001fedf4 = t520;
    *(uint8_t*)0x7fff001fedf3 = t521;
    *(uint8_t*)0x7fff001fedf2 = t522;
    *(uint8_t*)0x7fff001fedf1 = t523;
    *(uint64_t*)0x7fff001fedf0 = v6976;

    // 0x14212848a: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t524;
    *(uint8_t*)0x7fff001fee46 = t525;
    *(uint8_t*)0x7fff001fee45 = t526;
    *(uint8_t*)0x7fff001fee44 = t527;
    *(uint8_t*)0x7fff001fee43 = t528;
    *(uint8_t*)0x7fff001fee42 = t529;
    *(uint8_t*)0x7fff001fee41 = t530;
    *(uint64_t*)0x7fff001fee40 = v7189;

    // 0x14212848e: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t531;
    *(uint8_t*)0x7fff001fee4e = t532;
    *(uint8_t*)0x7fff001fee4d = t533;
    *(uint8_t*)0x7fff001fee4c = t534;
    *(uint8_t*)0x7fff001fee4b = t535;
    *(uint8_t*)0x7fff001fee4a = t536;
    *(uint8_t*)0x7fff001fee49 = t537;
    *(uint64_t*)0x7fff001fee48 = v7179;

    // 0x1421284a8: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t538;
    *(uint8_t*)0x7fff001fef36 = t539;
    *(uint8_t*)0x7fff001fef35 = t540;
    *(uint8_t*)0x7fff001fef34 = t541;
    *(uint8_t*)0x7fff001fef33 = t542;
    *(uint8_t*)0x7fff001fef32 = t543;
    *(uint8_t*)0x7fff001fef31 = t544;
    *(uint64_t*)0x7fff001fef30 = v7229;

    // 0x142128520: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v7351;

    // 0x142128542: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t552;
    *(uint8_t*)0x7fff001fefde = t553;
    *(uint8_t*)0x7fff001fefdd = t554;
    *(uint8_t*)0x7fff001fefdc = t555;
    *(uint8_t*)0x7fff001fefdb = t556;
    *(uint8_t*)0x7fff001fefda = t557;
    *(uint8_t*)0x7fff001fefd9 = t558;
    *(uint64_t*)0x7fff001fefd8 = v7404;

    // 0x142128558: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x80;
    *(uint8_t*)0x7fff001fefe6 = 0x9c;
    *(uint8_t*)0x7fff001fefe5 = 0x72;
    *(uint8_t*)0x7fff001fefe4 = 0x3a;
    *(uint8_t*)0x7fff001fefe3 = 0xd1;
    *(uint8_t*)0x7fff001fefe2 = 0x69;
    *(uint8_t*)0x7fff001fefe1 = 0x58;
    *(uint64_t*)0x7fff001fefe0 = v7425;

    // 0x14041add2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xad;
    *(uint64_t*)0x7fff001fee38 = 0x14041add7;

    // 0x14041addf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xad;
    *(uint64_t*)0x7fff001feff8 = 0x14041ade3;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t559;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t560;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t561;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t562;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t563;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t564;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t565;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t566;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t567;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t568;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t569;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t570;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t571;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t572;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t573;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t574;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t575;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t576;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t577;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t578;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t579;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t580;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t581;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t581;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t582;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t582;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t583;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t583;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t584;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t585;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t586;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t587;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t588;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t589;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t590;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t591;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t592;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t593;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t594;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t595;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t596;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t597;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t598;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t599;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t600;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t601;
```
