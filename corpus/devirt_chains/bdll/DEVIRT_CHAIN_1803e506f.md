# Devirtualized pseudocode — chain bdll_1803e506f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e506f` |
| seed | `0xb22d335bd4ebaa0d` |
| insns_emulated | `3724` |
| expected_insns | `1007` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2c40a2f52f890c9f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 985 |
| raw mem_writes | 6586 |
| stmts after lifting | 2459 |
| constant-only writes before fold | 1155 |
| constant-only writes after fold  | 1155 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 628 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x43e57c6272dea98a
   rcx = 0x0
   rdx = 0x60
   r12 = 0x600000000400
   r13 = 0x360eafe3aeb92b01
   rsp = 0x7fff001fef78
   rip = 0x2c40a2f52f890ca1
```

## CSE common sub-expressions

```
    t1 = (v2893 ^ v2889)
    t2 = (v2895 * v2889)
    t3 = (v2906 >> 0x3c)
    t4 = (v2915 >> 0x20)
    t5 = (v2917 >> (zext<64>(extract<7:0>(v2908)) & 0x3f))
    t6 = (v2924 ^ v2902)
    t7 = (v2935 * v2889)
    t8 = (v2950 ^ v2948)
    t9 = (v2952 * v2948)
   t10 = (v2963 >> 0x3c)
   t11 = (v2972 >> 0x20)
   t12 = (v2974 >> (zext<64>(extract<7:0>(v2965)) & 0x3f))
   t13 = (v2981 ^ v2959)
   t14 = (v2988 * v2948)
   t15 = (v2995 ^ v2946)
   t16 = (v3008 ^ v2999)
   t17 = (v3019 ^ v3017)
   t18 = (v3032 * v3017)
   t19 = (v3043 >> 0x3c)
   t20 = (v3052 >> 0x20)
   t21 = (v3054 >> (zext<64>(extract<7:0>(v3045)) & 0x3f))
   t22 = (v3061 ^ v3039)
   t23 = (v3068 * v3017)
   t24 = (v3075 ^ v3006)
   t25 = (v3097 ^ v3079)
   t26 = (v3099 | v3010)
   t27 = concat(0x0, ((v3118 == 1) ? 0x1 : 0x0))
   t28 = (v3131 ^ v3129)
   t29 = (v3133 * v3129)
   t30 = (v3144 >> 0x3c)
   t31 = (v3153 >> 0x20)
   t32 = (v3155 >> (zext<64>(extract<7:0>(v3146)) & 0x3f))
   t33 = (v3162 ^ v3140)
   t34 = (v3169 * v3129)
   t35 = (v3176 ^ v3006)
   t36 = concat(0x0, ((v3202 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3764)
   t38 = (v3388 * v3765)
   t39 = zext<?>(v3842)
   t40 = zext<?>(v3847)
   t41 = (v3855 >> 0x1e)
   t42 = concat(0x0, ((v3873 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3881)
   t44 = (v3890 << 0x1e)
   t45 = (v3848 | v3892)
   t46 = (v3906 >> 0x3c)
   t47 = concat(extract<63:8>(v3816), ((v3920 == 1) ? 0x1 : 0x0))
   t48 = concat(0x0, (((v3873 == 1) ? 0x1 : 0x0) & ((v3920 == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, ((((v3873 == 1) ? 0x1 : 0x0) & ((v3920 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3908)))
   t50 = zext<?>(v3940)
   t51 = (v3941 << 0x3c)
   t52 = (v3899 & v3950)
   t53 = (v3952 - v3390)
   t54 = (v3959 + v3943)
   t55 = zext<?>(v4103)
   t56 = (v4121 >> 0x28)
   t57 = zext<?>(v4239)
   t58 = zext<?>(v4242)
   t59 = zext<?>(v4250)
   t60 = zext<?>(v4253)
   t61 = zext<?>(v4261)
   t62 = zext<?>(v4270)
   t63 = zext<?>(v4273)
   t64 = zext<?>(v4281)
   t65 = zext<?>(v4290)
   t66 = zext<?>(v4293)
   t67 = zext<?>(v4302)
   t68 = (v4310 >> 0x1e)
   t69 = zext<?>(v4319)
   t70 = zext<?>(v4322)
   t71 = (v4330 >> 0x1d)
   t72 = zext<?>(v4341)
   t73 = concat(0x0, (((~(v4358) & ~(v4362)) == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4374)
   t75 = zext<?>(v4385)
   t76 = zext<?>(v4394)
   t77 = (v4395 << 0x1e)
   t78 = (v4303 | v4405)
   t79 = zext<?>(v4419)
   t80 = (v4427 >> 0x3c)
   t81 = (v4332 >> 0x3b)
   t82 = concat(extract<63:8>(v4436), (extract<7:0>(v4436) & 0x5))
   t83 = zext<?>(v4450)
   t84 = concat(extract<63:8>(v4420), (((~(v4460) & ~(v4464)) == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v4468)
   t86 = zext<?>(v4477)
   t87 = concat(extract<63:8>(v4478), ((v4491 == 1) ? 0x1 : 0x0))
   t88 = concat(0x0, ((((~(v4358) & ~(v4362)) == 1) ? 0x1 : 0x0) & ((v4491 == 1) ? 0x1 : 0x0)))
   t89 = concat(0x0, (((((~(v4358) & ~(v4362)) == 1) ? 0x1 : 0x0) & ((v4491 == 1) ? 0x1 : 0x0)) | (((~(v4460) & ~(v4464)) == 1) ? 0x1 : 0x0)))
   t90 = concat(0x0, ((((((~(v4358) & ~(v4362)) == 1) ? 0x1 : 0x0) & ((v4491 == 1) ? 0x1 : 0x0)) | (((~(v4460) & ~(v4464)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4436) & 0x5)))
   t91 = concat(extract<63:8>(v4429), (extract<7:0>(v4429) + zext<?>(v4519)))
   t92 = concat(extract<63:8>(v4429), ((extract<7:0>(v4429) + zext<?>(v4519)) - ((((((~(v4358) & ~(v4362)) == 1) ? 0x1 : 0x0) & ((v4491 == 1) ? 0x1 : 0x0)) | (((~(v4460) & ~(v4464)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4436) & 0x5))))
   t93 = concat(extract<63:8>(v4429), (((extract<7:0>(v4429) + zext<?>(v4519)) - ((((((~(v4358) & ~(v4362)) == 1) ? 0x1 : 0x0) & ((v4491 == 1) ? 0x1 : 0x0)) | (((~(v4460) & ~(v4464)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4436) & 0x5))) + 0xa))
   t94 = zext<?>(v4550)
   t95 = (v4551 << 0x3c)
   t96 = (v4412 & v4560)
   t97 = (v4562 | v4553)
   t98 = (v4616 ^ v4614)
   t99 = (v4618 * v4614)
  t100 = (v4629 >> 0x3c)
  t101 = (v4638 >> 0x20)
  t102 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
  t103 = (v4647 ^ v4625)
  t104 = (v4654 * v4614)
  t105 = (v4661 ^ v3006)
  t106 = (v4698 + v4665)
  t107 = (v4700 * v3765)
  t108 = (v4953 - v4708)
  t109 = (v4963 + v4708)
  t110 = (v5128 - v5135)
  t111 = (v5151 + v5143)
  t112 = (v5321 - v5191)
  t113 = (v5677 - v5191)
  t114 = (v5679 - v5344)
  t115 = (v5699 ^ v5695)
  t116 = (v5701 * v5695)
  t117 = (v5712 >> 0x3c)
  t118 = (v5721 >> 0x20)
  t119 = (v5723 >> (zext<64>(extract<7:0>(v5714)) & 0x3f))
  t120 = (v5737 + v5687)
  t121 = (v5730 ^ v5708)
  t122 = (v5747 * v5695)
  t123 = (v5760 ^ v5758)
  t124 = (v5762 * v5758)
  t125 = (v5773 >> 0x3c)
  t126 = (v5782 >> 0x20)
  t127 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
  t128 = (v5791 ^ v5769)
  t129 = (v5798 * v5758)
  t130 = (v5805 ^ v5754)
  t131 = (v5818 ^ v5816)
  t132 = (v5820 * v5816)
  t133 = (v5831 >> 0x3c)
  t134 = (v5840 >> 0x20)
  t135 = (v5842 >> (zext<64>(extract<7:0>(v5833)) & 0x3f))
  t136 = (v5856 ^ v5809)
  t137 = (v5849 ^ v5827)
  t138 = (v5865 * v5816)
  t139 = (v5872 ^ v5754)
  t140 = (v5883 ^ v5876)
  t141 = (v5885 | v5858)
  t142 = (v5901 ^ v5899)
  t143 = (v5903 * v5899)
  t144 = (v5914 >> 0x3c)
  t145 = (v5923 >> 0x20)
  t146 = (v5925 >> (zext<64>(extract<7:0>(v5916)) & 0x3f))
  t147 = (v5932 ^ v5910)
  t148 = (v5939 * v5899)
  t149 = (v5946 ^ v5754)
  t150 = (v5957 ^ v5950)
  t151 = (v5981 + v5191)
  t152 = (v5991 - v5983)
  t153 = (v5959 | v5892)
  t154 = concat(0x0, ((v6012 == 1) ? 0x1 : 0x0))
  t155 = (v5697 ^ v6067)
  t156 = (v6069 * v6067)
  t157 = (v6080 >> 0x3c)
  t158 = (v6089 >> 0x20)
  t159 = (v6091 >> (zext<64>(extract<7:0>(v6082)) & 0x3f))
  t160 = (v6098 ^ v6076)
  t161 = (v6105 * v6067)
  t162 = (v6112 ^ v5754)
  t163 = (v6134 - v5191)
  t164 = (v6136 - v5344)
  t165 = (v6168 + v6160)
  t166 = (v5983 + v3204)
  t167 = (v6194 + v6186)
  t168 = concat(extract<63:8>(v5191), 0x0)
  t169 = (v6316 - v6318)
  t170 = (v6332 * v6318)
  t171 = (v6334 - v6328)
  t172 = (v6352 + v6318)
  t173 = -(v6352)
  t174 = (v6370 - v6318)
  t175 = (v6372 + v4569)
  t176 = (v6431 - v3310)
  t177 = zext<?>(v6452)
  t178 = concat(extract<63:8>(v6453), 0xe0)
  t179 = zext<?>(v6484)
  t180 = zext<?>(v6489)
  t181 = (v6497 >> 0x1e)
  t182 = zext<?>(v6508)
  t183 = zext<?>(v6511)
  t184 = zext<?>(v6519)
  t185 = zext<?>(v6522)
  t186 = concat(0x0, ((v6543 == 0) ? 0x1 : 0x0))
  t187 = concat(0x0, (((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0))
  t188 = zext<?>(v6575)
  t189 = zext<?>(v6584)
  t190 = zext<?>(v6589)
  t191 = zext<?>(v6597)
  t192 = zext<?>(v6606)
  t193 = zext<?>(v6615)
  t194 = (v6607 << 0x1e)
  t195 = zext<?>(v6630)
  t196 = (v6631 | v6623)
  t197 = concat(extract<63:8>(v6576), ((v6650 == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, (((v6543 == 0) ? 0x1 : 0x0) & ((v6650 == 1) ? 0x1 : 0x0)))
  t199 = concat(extract<63:8>(v6576), ((v6663 == 1) ? 0x1 : 0x0))
  t200 = concat(extract<63:8>(v6576), (((v6663 == 1) ? 0x1 : 0x0) | (((v6543 == 0) ? 0x1 : 0x0) & ((v6650 == 1) ? 0x1 : 0x0))))
  t201 = concat(extract<63:8>(v6688), (((~(v6680) & ~(v6684)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v6725)
  t203 = zext<?>(v6734)
  t204 = concat(extract<63:8>(v6616), ((v6748 == 1) ? 0x1 : 0x0))
  t205 = concat(0x0, ((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6748 == 1) ? 0x1 : 0x0)))
  t206 = concat(0x0, (((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6748 == 1) ? 0x1 : 0x0)) | (((~(v6680) & ~(v6684)) == 1) ? 0x1 : 0x0)))
  t207 = concat(extract<63:8>(v6576), ((((v6663 == 1) ? 0x1 : 0x0) | (((v6543 == 0) ? 0x1 : 0x0) & ((v6650 == 1) ? 0x1 : 0x0))) - (((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6748 == 1) ? 0x1 : 0x0)) | (((~(v6680) & ~(v6684)) == 1) ? 0x1 : 0x0))))
  t208 = (v6638 & v6774)
  t209 = zext<?>(v6784)
  t210 = (v6785 << 0x3c)
  t211 = (v6776 - v6796)
  t212 = (v6804 + v6787)
  t213 = (v6922 - v6900)
  t214 = (v6900 - v6937)
  t215 = (v6953 * v6937)
  t216 = (v6955 - v6949)
  t217 = (v6949 + v6937)
  t218 = -(v6973)
  t219 = (v6989 - v6937)
  t220 = (v6888 + v6991)
  t221 = (v7069 - v6937)
  t222 = (v7095 + v6937)
  t223 = (v7145 - v7151)
  t224 = (v7153 + v7120)
  t225 = (v7169 + v7161)
  t226 = (v7183 * v7151)
  t227 = (v7185 - v7179)
  t228 = (v7201 + v7151)
  t229 = -(v7201)
  t230 = (v7219 - v7151)
  t231 = (v7221 + v4104)
  t232 = (v7282 * v7284)
  t233 = (v7350 + v6929)
  t234 = -(v7415)
  t235 = (v7425 + v7415)
  t236 = (v7463 * v7472)
  t237 = (v7482 - v7474)
  t238 = (v7508 + v7500)
  t239 = (v7524 + v7500)
  t240 = (v7526 - v7520)
  t241 = (v7544 + v7542)
  t242 = (v7500 + v6116)
  t243 = (v7474 | v7470)
  t244 = (v7562 + v7520)
  t245 = (v7554 - v7520)
  t246 = (v7607 + v7599)
  t247 = (v7492 + v4665)
  t248 = (v7653 * v7472)
  t249 = (v7661 + v7470)
  t250 = (v7728 * v7472)
  t251 = (v7734 * v7472)
  t252 = (v7740 + v7736)
  t253 = (v7736 - v7750)
  t254 = (v7762 + v7754)
  t255 = (v7784 + v7776)
  t256 = (v7776 - v7794)
  t257 = (v7806 + v7798)
  t258 = (v7828 + v7820)
  t259 = (v7850 + v7842)
  t260 = (v7730 + v7695)
  t261 = (v7864 + v7750)
  t262 = (v7880 + v7794)
  t263 = (v7920 + v7912)
  t264 = (v7922 + v6208)
  t265 = (v8146 << 0x18)
  t266 = (v8148 | v7978)
  t267 = (v8164 * v8162)
  t268 = (v8170 >> 0x20)
  t269 = (v8179 >> 0x3c)
  t270 = (v8172 >> (zext<64>(extract<7:0>(v8181)) & 0x3f))
  t271 = (v8188 ^ v8166)
  t272 = (v8197 * v8162)
  t273 = (v8204 ^ v8155)
  t274 = (v8217 * v8208)
  t275 = (v8223 ^ v8219)
  t276 = (v8240 * v8208)
  t277 = (v8246 ^ v8242)
  t278 = (v8264 * v8208)
  t279 = (v8270 ^ v8266)
  t280 = (v8290 * v8208)
  t281 = (v8296 ^ v8155)
  t282 = (v8298 ^ v8292)
  t283 = (v8312 * v8208)
  t284 = (v8318 - v8314)
  t285 = extract<63:56>(v2059)
  t286 = extract<55:48>(v2059)
  t287 = extract<47:40>(v2059)
  t288 = extract<39:32>(v2059)
  t289 = extract<31:24>(v2059)
  t290 = extract<23:16>(v2059)
  t291 = extract<15:8>(v2059)
  t292 = extract<63:56>(v2050)
  t293 = extract<55:48>(v2050)
  t294 = extract<47:40>(v2050)
  t295 = extract<39:32>(v2050)
  t296 = extract<31:24>(v2050)
  t297 = extract<23:16>(v2050)
  t298 = extract<15:8>(v2050)
  t299 = extract<63:56>(v2056)
  t300 = extract<55:48>(v2056)
  t301 = extract<47:40>(v2056)
  t302 = extract<39:32>(v2056)
  t303 = extract<31:24>(v2056)
  t304 = extract<23:16>(v2056)
  t305 = extract<15:8>(v2056)
  t306 = extract<63:56>(v2048)
  t307 = extract<55:48>(v2048)
  t308 = extract<47:40>(v2048)
  t309 = extract<39:32>(v2048)
  t310 = extract<31:24>(v2048)
  t311 = extract<23:16>(v2048)
  t312 = extract<15:8>(v2048)
  t313 = extract<63:56>(v2049)
  t314 = extract<55:48>(v2049)
  t315 = extract<47:40>(v2049)
  t316 = extract<39:32>(v2049)
  t317 = extract<31:24>(v2049)
  t318 = extract<23:16>(v2049)
  t319 = extract<15:8>(v2049)
  t320 = extract<63:56>(v2055)
  t321 = extract<55:48>(v2055)
  t322 = extract<47:40>(v2055)
  t323 = extract<39:32>(v2055)
  t324 = extract<31:24>(v2055)
  t325 = extract<23:16>(v2055)
  t326 = extract<15:8>(v2055)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2051)
  t335 = extract<55:48>(v2051)
  t336 = extract<47:40>(v2051)
  t337 = extract<39:32>(v2051)
  t338 = extract<31:24>(v2051)
  t339 = extract<23:16>(v2051)
  t340 = extract<15:8>(v2051)
  t341 = extract<63:56>(v2247)
  t342 = extract<55:48>(v2247)
  t343 = extract<47:40>(v2247)
  t344 = extract<39:32>(v2247)
  t345 = extract<31:24>(v2247)
  t346 = extract<23:16>(v2247)
  t347 = extract<15:8>(v2247)
  t348 = extract<63:56>(v2058)
  t349 = extract<55:48>(v2058)
  t350 = extract<47:40>(v2058)
  t351 = extract<39:32>(v2058)
  t352 = extract<31:24>(v2058)
  t353 = extract<23:16>(v2058)
  t354 = extract<15:8>(v2058)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2057)
  t363 = extract<55:48>(v2057)
  t364 = extract<47:40>(v2057)
  t365 = extract<39:32>(v2057)
  t366 = extract<31:24>(v2057)
  t367 = extract<23:16>(v2057)
  t368 = extract<15:8>(v2057)
  t369 = extract<63:56>(v2891)
  t370 = extract<55:48>(v2891)
  t371 = extract<47:40>(v2891)
  t372 = extract<39:32>(v2891)
  t373 = extract<31:24>(v2891)
  t374 = extract<23:16>(v2891)
  t375 = extract<15:8>(v2891)
  t376 = extract<63:56>(v3006)
  t377 = extract<55:48>(v3006)
  t378 = extract<47:40>(v3006)
  t379 = extract<39:32>(v3006)
  t380 = extract<31:24>(v3006)
  t381 = extract<23:16>(v3006)
  t382 = extract<15:8>(v3006)
  t383 = extract<31:0>(v3120)
  t384 = (v3180 - v3187)
  t385 = extract<63:56>(v3217)
  t386 = extract<55:48>(v3217)
  t387 = extract<47:40>(v3217)
  t388 = extract<39:32>(v3217)
  t389 = extract<31:24>(v3217)
  t390 = extract<23:16>(v3217)
  t391 = extract<15:8>(v3217)
  t392 = extract<63:56>(v3243)
  t393 = extract<55:48>(v3243)
  t394 = extract<47:40>(v3243)
  t395 = extract<39:32>(v3243)
  t396 = extract<31:24>(v3243)
  t397 = extract<23:16>(v3243)
  t398 = extract<15:8>(v3243)
  t399 = extract<63:56>(v3256)
  t400 = extract<55:48>(v3256)
  t401 = extract<47:40>(v3256)
  t402 = extract<39:32>(v3256)
  t403 = extract<31:24>(v3256)
  t404 = extract<23:16>(v3256)
  t405 = extract<15:8>(v3256)
  t406 = extract<63:56>(v3269)
  t407 = extract<55:48>(v3269)
  t408 = extract<47:40>(v3269)
  t409 = extract<39:32>(v3269)
  t410 = extract<31:24>(v3269)
  t411 = extract<23:16>(v3269)
  t412 = extract<15:8>(v3269)
  t413 = extract<63:56>(v3284)
  t414 = extract<55:48>(v3284)
  t415 = extract<47:40>(v3284)
  t416 = extract<39:32>(v3284)
  t417 = extract<31:24>(v3284)
  t418 = extract<23:16>(v3284)
  t419 = extract<15:8>(v3284)
  t420 = extract<63:56>(v3297)
  t421 = extract<55:48>(v3297)
  t422 = extract<47:40>(v3297)
  t423 = extract<39:32>(v3297)
  t424 = extract<31:24>(v3297)
  t425 = extract<23:16>(v3297)
  t426 = extract<15:8>(v3297)
  t427 = extract<63:56>(v3323)
  t428 = extract<55:48>(v3323)
  t429 = extract<47:40>(v3323)
  t430 = extract<39:32>(v3323)
  t431 = extract<31:24>(v3323)
  t432 = extract<23:16>(v3323)
  t433 = extract<15:8>(v3323)
  t434 = extract<63:56>(v3362)
  t435 = extract<55:48>(v3362)
  t436 = extract<47:40>(v3362)
  t437 = extract<39:32>(v3362)
  t438 = extract<31:24>(v3362)
  t439 = extract<23:16>(v3362)
  t440 = extract<15:8>(v3362)
  t441 = extract<63:56>(v3282)
  t442 = extract<55:48>(v3282)
  t443 = extract<47:40>(v3282)
  t444 = extract<39:32>(v3282)
  t445 = extract<31:24>(v3282)
  t446 = extract<23:16>(v3282)
  t447 = extract<15:8>(v3282)
  t448 = extract<63:56>(v3336)
  t449 = extract<55:48>(v3336)
  t450 = extract<47:40>(v3336)
  t451 = extract<39:32>(v3336)
  t452 = extract<31:24>(v3336)
  t453 = extract<23:16>(v3336)
  t454 = extract<15:8>(v3336)
  t455 = extract<63:56>(v3604)
  t456 = extract<55:48>(v3604)
  t457 = extract<47:40>(v3604)
  t458 = extract<39:32>(v3604)
  t459 = extract<31:24>(v3604)
  t460 = extract<23:16>(v3604)
  t461 = extract<15:8>(v3604)
  t462 = extract<63:56>(v3690)
  t463 = extract<55:48>(v3690)
  t464 = extract<47:40>(v3690)
  t465 = extract<39:32>(v3690)
  t466 = extract<31:24>(v3690)
  t467 = extract<23:16>(v3690)
  t468 = extract<15:8>(v3690)
  t469 = (extract<31:0>(v3403) & extract<31:0>(v3120))
  t470 = extract<63:56>(v3803)
  t471 = extract<55:48>(v3803)
  t472 = extract<47:40>(v3803)
  t473 = extract<39:32>(v3803)
  t474 = extract<31:24>(v3803)
  t475 = extract<23:16>(v3803)
  t476 = extract<15:8>(v3803)
  t477 = extract<63:56>(v3816)
  t478 = extract<55:48>(v3816)
  t479 = extract<47:40>(v3816)
  t480 = extract<39:32>(v3816)
  t481 = extract<31:24>(v3816)
  t482 = extract<23:16>(v3816)
  t483 = extract<15:8>(v3816)
  t484 = extract<63:56>(v3765)
  t485 = extract<55:48>(v3765)
  t486 = extract<47:40>(v3765)
  t487 = extract<39:32>(v3765)
  t488 = extract<31:24>(v3764)
  t489 = extract<23:16>(v3764)
  t490 = extract<15:8>(v3764)
  t491 = extract<31:0>((0xc + v3803))
  t492 = (v3842 & 0x3fffffff)
  t493 = (v3847 - 0xc)
  t494 = (extract<31:0>(v3857) + extract<31:0>(v3879))
  t495 = (v3881 & 0x3fffffff)
  t496 = ((((v3873 == 1) ? 0x1 : 0x0) & ((v3920 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3908))
  t497 = zext<?>(v3939)
  t498 = extract<31:0>(v3803)
  t499 = extract<63:56>(v4104)
  t500 = extract<55:48>(v4104)
  t501 = extract<47:40>(v4104)
  t502 = extract<39:32>(v4104)
  t503 = extract<63:56>(v4121)
  t504 = extract<55:48>(v4121)
  t505 = extract<47:40>(v4121)
  t506 = extract<39:32>(v4121)
  t507 = extract<31:24>(v4121)
  t508 = extract<23:16>(v4121)
  t509 = extract<15:8>(v4121)
  t510 = extract<63:56>(v4151)
  t511 = extract<55:48>(v4151)
  t512 = extract<47:40>(v4151)
  t513 = extract<39:32>(v4151)
  t514 = extract<31:24>(v4151)
  t515 = extract<23:16>(v4151)
  t516 = extract<15:8>(v4151)
  t517 = extract<31:0>(v4237)
  t518 = (v4239 & 0x3fffffff)
  t519 = (v4250 & 0x47b429e)
  t520 = (v4253 + v4253)
  t521 = extract<31:0>((0x247b429e + v4237))
  t522 = (v4270 & 0x3fffffff)
  t523 = -(v4261)
  t524 = extract<31:0>((v4237 + v4282))
  t525 = (v4290 + 0x247b429e)
  t526 = (v4293 & 0x3fffffff)
  t527 = extract<31:0>(v4312)
  t528 = (v4319 & 0x3fffffff)
  t529 = (extract<31:0>(v4334) & 0x2e8dba15)
  t530 = (v4302 - v4273)
  t531 = (v4273 - v4242)
  t532 = ((extract<31:0>(v4312) + 0x3746dd0a) + zext<?>(v4368))
  t533 = (v4374 - v4341)
  t534 = (v4385 - extract<31:0>(v4364))
  t535 = (v4394 & 0x3fffffff)
  t536 = (v4374 & 0x3fffffff)
  t537 = (v4419 - v4450)
  t538 = (v4341 + extract<31:0>(v4364))
  t539 = -(v4468)
  t540 = (v4477 & 0x3fffffff)
  t541 = (v4450 - v4322)
  t542 = (((extract<7:0>(v4429) + zext<?>(v4519)) - ((((((~(v4358) & ~(v4362)) == 1) ? 0x1 : 0x0) & ((v4491 == 1) ? 0x1 : 0x0)) | (((~(v4460) & ~(v4464)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4436) & 0x5))) + 0xa)
  t543 = zext<?>(v4549)
  t544 = extract<63:56>(v4569)
  t545 = extract<55:48>(v4569)
  t546 = extract<47:40>(v4569)
  t547 = extract<39:32>(v4569)
  t548 = extract<31:24>(v4569)
  t549 = extract<23:16>(v4569)
  t550 = extract<15:8>(v4569)
  t551 = extract<63:56>(v4665)
  t552 = extract<55:48>(v4665)
  t553 = extract<47:40>(v4665)
  t554 = extract<39:32>(v4665)
  t555 = extract<31:24>(v4665)
  t556 = extract<23:16>(v4665)
  t557 = extract<15:8>(v4665)
  t558 = extract<63:56>(v6016)
  t559 = extract<55:48>(v6016)
  t560 = extract<47:40>(v6016)
  t561 = extract<39:32>(v6016)
  t562 = extract<31:24>(v6016)
  t563 = extract<23:16>(v6016)
  t564 = extract<15:8>(v6016)
  t565 = extract<63:56>(v6039)
  t566 = extract<55:48>(v6039)
  t567 = extract<47:40>(v6039)
  t568 = extract<39:32>(v6039)
  t569 = extract<31:24>(v6039)
  t570 = extract<23:16>(v6039)
  t571 = extract<15:8>(v6039)
  t572 = extract<63:56>(v6116)
  t573 = extract<55:48>(v6116)
  t574 = extract<47:40>(v6116)
  t575 = extract<39:32>(v6116)
  t576 = extract<31:24>(v6116)
  t577 = extract<23:16>(v6116)
  t578 = extract<15:8>(v6116)
  t579 = extract<63:56>(v6208)
  t580 = extract<55:48>(v6208)
  t581 = extract<47:40>(v6208)
  t582 = extract<39:32>(v6208)
  t583 = extract<31:24>(v6208)
  t584 = extract<23:16>(v6208)
  t585 = extract<15:8>(v6208)
  t586 = extract<63:56>(v6433)
  t587 = extract<55:48>(v6433)
  t588 = extract<47:40>(v6433)
  t589 = extract<39:32>(v6433)
  t590 = extract<31:24>(v6433)
  t591 = extract<23:16>(v6433)
  t592 = extract<15:8>(v6433)
  t593 = extract<31:0>(v6240)
  t594 = extract<31:0>(v6482)
  t595 = (v6484 & 0x3fffffff)
  t596 = extract<31:0>(v6499)
  t597 = (v6508 | 0xfffffff)
  t598 = extract<31:0>((0xffffffffffffffff + v6482))
  t599 = (v6519 & 0x3fffffff)
  t600 = (v6522 - 0x3fffffff)
  t601 = (v6489 - v6522)
  t602 = (extract<31:0>(v6499) + extract<31:0>(v6545))
  t603 = extract<31:0>((v6576 + v6506))
  t604 = (v6584 & 0x3fffffff)
  t605 = (v6584 - v6511)
  t606 = (v6597 - extract<31:0>(v6562))
  t607 = (0x3fffffff & v6606)
  t608 = (extract<31:0>(v6482) & 0x3fffffff)
  t609 = (v6575 & 0x3fffffff)
  t610 = (v6589 - 0xfffffff)
  t611 = (v6615 - v6589)
  t612 = extract<63:56>(v6688)
  t613 = extract<55:48>(v6688)
  t614 = extract<47:40>(v6688)
  t615 = extract<39:32>(v6688)
  t616 = extract<31:24>(v6688)
  t617 = extract<23:16>(v6688)
  t618 = extract<15:8>(v6688)
  t619 = extract<63:56>(v6312)
  t620 = extract<55:48>(v6312)
  t621 = extract<47:40>(v6312)
  t622 = extract<39:32>(v6312)
  t623 = extract<31:24>(v6312)
  t624 = extract<23:16>(v6312)
  t625 = extract<15:8>(v6312)
  t626 = extract<63:56>(v6423)
  t627 = extract<55:48>(v6423)
  t628 = extract<47:40>(v6423)
  t629 = extract<39:32>(v6423)
  t630 = extract<31:24>(v6423)
  t631 = extract<23:16>(v6423)
  t632 = extract<15:8>(v6423)
  t633 = (v6511 + extract<31:0>(v6562))
  t634 = -(v6725)
  t635 = (v6734 & 0x30000001)
  t636 = ((((v6663 == 1) ? 0x1 : 0x0) | (((v6543 == 0) ? 0x1 : 0x0) & ((v6650 == 1) ? 0x1 : 0x0))) - (((((~(v6556) & ~(v6560)) == 1) ? 0x1 : 0x0) & ((v6748 == 1) ? 0x1 : 0x0)) | (((~(v6680) & ~(v6684)) == 1) ? 0x1 : 0x0)))
  t637 = zext<?>(v6783)
  t638 = extract<63:56>(v7041)
  t639 = extract<55:48>(v7041)
  t640 = extract<47:40>(v7041)
  t641 = extract<39:32>(v7041)
  t642 = extract<31:24>(v7041)
  t643 = extract<23:16>(v7041)
  t644 = extract<15:8>(v7041)
  t645 = extract<63:56>(v7099)
  t646 = extract<55:48>(v7099)
  t647 = extract<47:40>(v7099)
  t648 = extract<39:32>(v7099)
  t649 = extract<31:24>(v7099)
  t650 = extract<23:16>(v7099)
  t651 = extract<15:8>(v7099)
  t652 = extract<63:56>(v7263)
  t653 = extract<55:48>(v7263)
  t654 = extract<47:40>(v7263)
  t655 = extract<39:32>(v7263)
  t656 = extract<31:24>(v7263)
  t657 = extract<23:16>(v7263)
  t658 = extract<15:8>(v7263)
  t659 = extract<63:56>(v7294)
  t660 = extract<55:48>(v7294)
  t661 = extract<47:40>(v7294)
  t662 = extract<39:32>(v7294)
  t663 = extract<31:24>(v7294)
  t664 = extract<23:16>(v7294)
  t665 = extract<15:8>(v7294)
  t666 = extract<63:56>(v7394)
  t667 = extract<55:48>(v7394)
  t668 = extract<47:40>(v7394)
  t669 = extract<39:32>(v7394)
  t670 = extract<31:24>(v7394)
  t671 = extract<23:16>(v7394)
  t672 = extract<15:8>(v7394)
  t673 = extract<63:56>(v7429)
  t674 = extract<55:48>(v7429)
  t675 = extract<47:40>(v7429)
  t676 = extract<39:32>(v7429)
  t677 = extract<31:24>(v7429)
  t678 = extract<23:16>(v7429)
  t679 = extract<15:8>(v7429)
  t680 = extract<63:56>(v7147)
  t681 = extract<55:48>(v7147)
  t682 = extract<47:40>(v7147)
  t683 = extract<39:32>(v7147)
  t684 = extract<31:24>(v7147)
  t685 = extract<23:16>(v7147)
  t686 = extract<15:8>(v7147)
  t687 = extract<63:56>(v7621)
  t688 = extract<55:48>(v7621)
  t689 = extract<47:40>(v7621)
  t690 = extract<39:32>(v7621)
  t691 = extract<31:24>(v7621)
  t692 = extract<23:16>(v7621)
  t693 = extract<15:8>(v7621)
  t694 = extract<63:56>(v7640)
  t695 = extract<55:48>(v7640)
  t696 = extract<47:40>(v7640)
  t697 = extract<39:32>(v7640)
  t698 = extract<31:24>(v7640)
  t699 = extract<23:16>(v7640)
  t700 = extract<15:8>(v7640)
  t701 = extract<63:56>(v7665)
  t702 = extract<55:48>(v7665)
  t703 = extract<47:40>(v7665)
  t704 = extract<39:32>(v7665)
  t705 = extract<31:24>(v7665)
  t706 = extract<23:16>(v7665)
  t707 = extract<15:8>(v7665)
  t708 = extract<63:56>(v7986)
  t709 = extract<55:48>(v7986)
  t710 = extract<47:40>(v7986)
  t711 = extract<39:32>(v7986)
  t712 = extract<31:24>(v7986)
  t713 = extract<23:16>(v7986)
  t714 = extract<15:8>(v7986)
  t715 = extract<63:56>(v7990)
  t716 = extract<55:48>(v7990)
  t717 = extract<47:40>(v7990)
  t718 = extract<39:32>(v7990)
  t719 = extract<31:24>(v7990)
  t720 = extract<23:16>(v7990)
  t721 = extract<15:8>(v7990)
  t722 = extract<63:56>(v8010)
  t723 = extract<55:48>(v8010)
  t724 = extract<47:40>(v8010)
  t725 = extract<39:32>(v8010)
  t726 = extract<31:24>(v8010)
  t727 = extract<23:16>(v8010)
  t728 = extract<15:8>(v8010)
  t729 = extract<63:56>(v8006)
  t730 = extract<55:48>(v8006)
  t731 = extract<47:40>(v8006)
  t732 = extract<39:32>(v8006)
  t733 = extract<31:24>(v8006)
  t734 = extract<23:16>(v8006)
  t735 = extract<15:8>(v8006)
  t736 = extract<63:56>(v7964)
  t737 = extract<55:48>(v7964)
  t738 = extract<47:40>(v7964)
  t739 = extract<39:32>(v7964)
  t740 = extract<31:24>(v7964)
  t741 = extract<23:16>(v7964)
  t742 = extract<15:8>(v7964)
  t743 = extract<63:56>(v8020)
  t744 = extract<55:48>(v8020)
  t745 = extract<47:40>(v8020)
  t746 = extract<39:32>(v8020)
  t747 = extract<31:24>(v8020)
  t748 = extract<23:16>(v8020)
  t749 = extract<15:8>(v8020)
  t750 = extract<63:56>(v7998)
  t751 = extract<55:48>(v7998)
  t752 = extract<47:40>(v7998)
  t753 = extract<39:32>(v7998)
  t754 = extract<31:24>(v7998)
  t755 = extract<23:16>(v7998)
  t756 = extract<15:8>(v7998)
  t757 = (v8232 - v8248)
  t758 = -(v8272)
  t759 = extract<7:0>(v8305)
  t760 = (0x2 * extract<7:0>(v8305))
  t761 = (0x3 * extract<7:0>(v8305))
  t762 = (0x4 * extract<7:0>(v8305))
  t763 = (0x5 * extract<7:0>(v8305))
  t764 = (0x6 * extract<7:0>(v8305))
  t765 = (0x7 * extract<7:0>(v8305))
  t766 = (0x8 * extract<7:0>(v8305))
  t767 = (0x9 * extract<7:0>(v8305))
  t768 = (0xa * extract<7:0>(v8305))
  t769 = (0xb * extract<7:0>(v8305))
  t770 = (0xc * extract<7:0>(v8305))
  t771 = (0xd * extract<7:0>(v8305))
  t772 = (0xe * extract<7:0>(v8305))
  t773 = (0xf * extract<7:0>(v8305))
  t774 = (0x10 * extract<7:0>(v8305))
  t775 = (0x11 * extract<7:0>(v8305))
  t776 = (0x12 * extract<7:0>(v8305))
  t777 = (0x13 * extract<7:0>(v8305))
  t778 = (0x14 * extract<7:0>(v8305))
  t779 = (0x15 * extract<7:0>(v8305))
  t780 = (0x16 * extract<7:0>(v8305))
  t781 = (0x17 * extract<7:0>(v8305))
  t782 = (0x18 * extract<7:0>(v8305))
  t783 = (0x19 * extract<7:0>(v8305))
  t784 = (0x1a * extract<7:0>(v8305))
  t785 = (0x1b * extract<7:0>(v8305))
  t786 = (0x1c * extract<7:0>(v8305))
  t787 = (0x1d * extract<7:0>(v8305))
  t788 = (0x1e * extract<7:0>(v8305))
  t789 = (0x1f * extract<7:0>(v8305))
  t790 = (0x20 * extract<7:0>(v8305))
  t791 = (0x21 * extract<7:0>(v8305))
  t792 = (0x22 * extract<7:0>(v8305))
  t793 = (0x23 * extract<7:0>(v8305))
  t794 = (0x24 * extract<7:0>(v8305))
  t795 = (0x25 * extract<7:0>(v8305))
  t796 = (0x26 * extract<7:0>(v8305))
  t797 = (0x27 * extract<7:0>(v8305))
  t798 = (0x28 * extract<7:0>(v8305))
  t799 = (0x29 * extract<7:0>(v8305))
  t800 = (0x2a * extract<7:0>(v8305))
  t801 = (0x2b * extract<7:0>(v8305))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e7dcb5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180fabf4a: mov rbp, rsp
    rbp = v2791;

    // 0x180fabf54: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180fabf59: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2752;

    // 0x180fabf84: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2398;

    // 0x180fabfbd: mov rax, rcx
    rax = v2813;

    // 0x180fabfc0: mov r8, rcx
    r8 = v2813;

    // 0x180fabfc3: xor r8, rsi
    r8 = t1;

    // 0x180fabfc6: imul r8, rsi
    r8 = t2;

    // 0x180fabfca: mov rcx, r8
    rcx = v2902;

    // 0x180fabfcd: shr rcx, 0x3c
    rcx = t3;

    // 0x180fabfd1: mov r9, r8
    r9 = v2902;

    // 0x180fabfd4: shr r9, 0x20
    r9 = t4;

    // 0x180fabfd8: shr r9, cl
    r9 = t5;

    // 0x180fabfdf: xor r9, r8
    r9 = t6;

    // 0x180fabfe2: imul r9, rsi
    r9 = t7;

    // 0x180fabfe6: mov r10, r9
    r10 = v2942;

    // 0x180fabff3: mov r8, rax
    r8 = v2891;

    // 0x180fabff6: xor r8, rsi
    r8 = t8;

    // 0x180fabff9: imul r8, rsi
    r8 = t9;

    // 0x180fabffd: mov rcx, r8
    rcx = v2959;

    // 0x180fac000: shr rcx, 0x3c
    rcx = t10;

    // 0x180fac004: mov r9, r8
    r9 = v2959;

    // 0x180fac007: shr r9, 0x20
    r9 = t11;

    // 0x180fac00b: shr r9, cl
    r9 = t12;

    // 0x180fac00e: xor r9, r8
    r9 = t13;

    // 0x180fac011: imul r9, rsi
    r9 = t14;

    // 0x180fac015: xor r9, r10
    r9 = t15;

    // 0x180fac018: mov r11, r10
    r11 = v2946;

    // 0x180fac025: xor r8, r9
    r8 = t16;

    // 0x180fac032: mov r9, rax
    r9 = v2891;

    // 0x180fac039: xor r9, rsi
    r9 = t17;

    // 0x180fac03c: imul r9, rsi
    r9 = t18;

    // 0x180fac040: mov rcx, r9
    rcx = v3039;

    // 0x180fac043: shr rcx, 0x3c
    rcx = t19;

    // 0x180fac047: mov r10, r9
    r10 = v3039;

    // 0x180fac04a: shr r10, 0x20
    r10 = t20;

    // 0x180fac04e: shr r10, cl
    r10 = t21;

    // 0x180fac051: xor r10, r9
    r10 = t22;

    // 0x180fac054: imul r10, rsi
    r10 = t23;

    // 0x180fac058: xor r10, r11
    r10 = t24;

    // 0x180fac069: xor rcx, r10
    rcx = t25;

    // 0x180fac06e: or rcx, r8
    rcx = t26;

    // 0x180fac071: sete sil
    rsi = t27;

    // 0x180fac082: mov r9, rax
    r9 = v2891;

    // 0x180fac085: xor r9, r8
    r9 = t28;

    // 0x180fac088: imul r9, r8
    r9 = t29;

    // 0x180fac08c: mov rcx, r9
    rcx = v3140;

    // 0x180fac08f: shr rcx, 0x3c
    rcx = t30;

    // 0x180fac093: mov r10, r9
    r10 = v3140;

    // 0x180fac096: shr r10, 0x20
    r10 = t31;

    // 0x180fac09a: shr r10, cl
    r10 = t32;

    // 0x180fac09d: xor r10, r9
    r10 = t33;

    // 0x180fac0a0: imul r10, r8
    r10 = t34;

    // 0x180fac0a4: xor r10, r11
    r10 = t35;

    // 0x180fac0b7: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180fac0c2: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180fac0ce: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180fac0da: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180fac0e3: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180fac0ef: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180fac0fe: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x180fac106: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180fac112: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x180fac12d: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180fac13c: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180fac14b: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180fac157: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x180fac188: sete r11b
    r11 = t36;

    // 0x180fac241: mov rax, qword ptr [rbp - 0x48]
    rax = v2891;

    // 0x180fac28f: mov rax, qword ptr [rbp - 0x88]
    rax = v3297;

    // 0x180fac2d9: and r11d, dword ptr [rbp - 0x10]
    r11 = t37;

    // 0x180fac2fe: mov rax, qword ptr [rbp - 0x30]
    rax = v3243;

    // 0x180fac306: imul rbx, r11
    rbx = t38;

    // 0x180fac318: lea ecx, [rax + 0xc]
    rcx = t39;

    // 0x180fac321: and ecx, r13d
    rcx = t40;

    // 0x180fac324: mov rsi, rax
    rsi = v3803;

    // 0x180fac327: shr rsi, 0x1e
    rsi = t41;

    // 0x180fac330: setb dil
    rdi = t42;

    // 0x180fac334: add esi, edi
    rsi = t43;

    // 0x180fac336: mov r8, rsi
    r8 = v3882;

    // 0x180fac339: shl r8, 0x1e
    r8 = t44;

    // 0x180fac33d: or rcx, r8
    rcx = t45;

    // 0x180fac340: mov r8, rax
    r8 = v3803;

    // 0x180fac343: shr r8, 0x3c
    r8 = t46;

    // 0x180fac34d: sete bl
    rbx = t47;

    // 0x180fac350: and dil, bl
    rdi = t48;

    // 0x180fac353: add dil, r8b
    rdi = t49;

    // 0x180fac356: movzx esi, dil
    rsi = t50;

    // 0x180fac35a: shl rsi, 0x3c
    rsi = t51;

    // 0x180fac368: and rcx, rax
    rcx = t52;

    // 0x180fac36b: sub rcx, r12
    rcx = t53;

    // 0x180fac36e: add rcx, rsi
    rcx = t54;

    // 0x180fac37e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3230;

    // 0x180fac3b5: mov r8, rax
    r8 = v4031;

    // 0x180fac3d5: mov r9, rax
    r9 = v4060;

    // 0x180fac3f5: mov r10, rax
    r10 = v4089;

    // 0x180fac3fc: mov eax, dword ptr [rcx + r12]
    rax = t55;

    // 0x180fac408: mov rax, qword ptr [rsi + r12]
    rax = v3803;

    // 0x180fac41c: shr rax, cl
    rax = t56;

    // 0x180fac448: mov r12, rdx
    r12 = v2848;

    // 0x180fac44b: mov rax, qword ptr [rbp - 0x70]
    rax = v3256;

    // 0x180fac44f: mov ebx, eax
    rbx = t57;

    // 0x180fac451: and ebx, r13d
    rbx = t58;

    // 0x180fac454: mov ecx, eax
    rcx = t59;

    // 0x180fac456: and ecx, 0x47b429e
    rcx = t60;

    // 0x180fac45c: add ecx, ecx
    rcx = t61;

    // 0x180fac45e: lea r9d, [rax + 0x247b429e]
    r9 = t62;

    // 0x180fac465: and r9d, r13d
    r9 = t63;

    // 0x180fac468: neg ecx
    rcx = t64;

    // 0x180fac46a: lea edx, [rax + rcx]
    rdx = t65;

    // 0x180fac46d: add edx, 0x247b429e
    rdx = t66;

    // 0x180fac473: and edx, r13d
    rdx = t67;

    // 0x180fac476: mov rcx, rax
    rcx = v4237;

    // 0x180fac479: shr rcx, 0x1e
    rcx = t68;

    // 0x180fac47d: mov esi, ecx
    rsi = t69;

    // 0x180fac47f: and esi, r13d
    rsi = t70;

    // 0x180fac482: mov r8, rax
    r8 = v4237;

    // 0x180fac485: mov r10, rax
    r10 = v4237;

    // 0x180fac488: shr r8, 0x1d
    r8 = t71;

    // 0x180fac48c: and r8d, 0x2e8dba15
    r8 = t72;

    // 0x180fac498: seta dil
    rdi = t73;

    // 0x180fac49f: adc ecx, 0x3746dd0a
    rcx = t74;

    // 0x180fac4a5: mov r9d, ecx
    r9 = t74;

    // 0x180fac4a8: sub r9d, r8d
    r9 = t75;

    // 0x180fac4ab: sub r9d, edi
    r9 = t76;

    // 0x180fac4ae: mov ebx, r9d
    rbx = t76;

    // 0x180fac4b1: shl r9, 0x1e
    r9 = t77;

    // 0x180fac4b5: or rdx, r9
    rdx = t78;

    // 0x180fac4b8: and ebx, r13d
    rbx = t79;

    // 0x180fac4bb: mov r9, rax
    r9 = v4237;

    // 0x180fac4be: shr r9, 0x3c
    r9 = t80;

    // 0x180fac4c2: shr r10, 0x3b
    r10 = t81;

    // 0x180fac4c6: and r10b, 5
    r10 = t82;

    // 0x180fac4ca: and ecx, r13d
    rcx = t83;

    // 0x180fac4cf: seta bl
    rbx = t84;

    // 0x180fac4d2: add r8d, edi
    r8 = t85;

    // 0x180fac4d5: neg r8d
    r8 = t86;

    // 0x180fac4df: sete r8b
    r8 = t87;

    // 0x180fac4e3: and dil, r8b
    rdi = t88;

    // 0x180fac4e6: or dil, bl
    rdi = t89;

    // 0x180fac4e9: add dil, r10b
    rdi = t90;

    // 0x180fac4ee: adc r9b, 0
    r9 = t91;

    // 0x180fac4f2: sub r9b, dil
    r9 = t92;

    // 0x180fac4f5: add r9b, 0xa
    r9 = t93;

    // 0x180fac4f9: movzx ecx, r9b
    rcx = t94;

    // 0x180fac4fd: shl rcx, 0x3c
    rcx = t95;

    // 0x180fac50b: and rdx, rax
    rdx = t96;

    // 0x180fac50e: or rdx, rcx
    rdx = t97;

    // 0x180fac53c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2891;

    // 0x180fac540: xor rsi, rdx
    rsi = t98;

    // 0x180fac543: imul rsi, rdx
    rsi = t99;

    // 0x180fac547: mov rcx, rsi
    rcx = v4625;

    // 0x180fac54a: shr rcx, 0x3c
    rcx = t100;

    // 0x180fac54e: mov rdi, rsi
    rdi = v4625;

    // 0x180fac551: shr rdi, 0x20
    rdi = t101;

    // 0x180fac555: shr rdi, cl
    rdi = t102;

    // 0x180fac558: xor rdi, rsi
    rdi = t103;

    // 0x180fac55b: imul rdi, rdx
    rdi = t104;

    // 0x180fac55f: xor rdi, qword ptr [rbp - 0x18]
    rdi = t105;

    // 0x180fac57f: add rax, rdi
    rax = t106;

    // 0x180fac582: imul rax, r11
    rax = t107;

    // 0x180fac5a3: mov r11, qword ptr [rbp - 0x60]
    r11 = v3349;

    // 0x180fac5a7: mov r8, r11
    r8 = v4733;

    // 0x180fac5aa: xor r8, rdi
    r8 = v4731;

    // 0x180fac5b1: mov rcx, r8
    rcx = v4744;

    // 0x180fac5b8: mov rdx, r8
    rdx = v4744;

    // 0x180fac5cf: mov r10, r11
    r10 = v4733;

    // 0x180fac5d2: mov r15, r11
    r15 = v4733;

    // 0x180fac5d5: xor r10, r9
    r10 = v4780;

    // 0x180fac5dc: mov rcx, r10
    rcx = v4793;

    // 0x180fac5e3: mov r8, r10
    r8 = v4793;

    // 0x180fac605: mov r9, r11
    r9 = v4733;

    // 0x180fac608: xor r9, rdi
    r9 = v4844;

    // 0x180fac60f: mov rcx, r9
    rcx = v4855;

    // 0x180fac616: mov r10, r9
    r10 = v4855;

    // 0x180fac664: sub r8, rax
    r8 = t108;

    // 0x180fac667: imul r8, r9
    r8 = v4955;

    // 0x180fac67b: mov r9, r11
    r9 = v4733;

    // 0x180fac67e: xor r9, rdi
    r9 = v4976;

    // 0x180fac685: mov rcx, r9
    rcx = v4987;

    // 0x180fac68c: mov r10, r9
    r10 = v4987;

    // 0x180fac6bf: mov r11, rdi
    r11 = v5057;

    // 0x180fac6d3: mov rdi, r15
    rdi = v4784;

    // 0x180fac6d6: xor rdi, rsi
    rdi = v5077;

    // 0x180fac6dd: mov rcx, rdi
    rcx = v5088;

    // 0x180fac6e4: mov r10, rdi
    r10 = v5088;

    // 0x180fac6f8: add r8, rax
    r8 = t109;

    // 0x180fac6fb: sub r10, r8
    r10 = t110;

    // 0x180fac708: add rbx, r10
    rbx = t111;

    // 0x180fac730: add rbx, r8
    rbx = v5135;

    // 0x180fac73d: mov rdi, r15
    rdi = v4784;

    // 0x180fac740: xor rdi, rdx
    rdi = v5199;

    // 0x180fac747: mov rcx, rdi
    rcx = v5210;

    // 0x180fac74e: mov rsi, rdi
    rsi = v5210;

    // 0x180fac762: mov r10, r15
    r10 = v4784;

    // 0x180fac765: xor r10, r8
    r10 = v5239;

    // 0x180fac76c: mov rcx, r10
    rcx = v5250;

    // 0x180fac773: mov r11, r10
    r11 = v5250;

    // 0x180fac7a1: sub r10, rbx
    r10 = t112;

    // 0x180fac7ab: imul r10, rcx
    r10 = v5323;

    // 0x180fac7d2: mov r8, r15
    r8 = v4784;

    // 0x180fac7d5: xor r8, rdi
    r8 = v5384;

    // 0x180fac7dc: mov rcx, r8
    rcx = v5395;

    // 0x180fac7e3: mov r11, r8
    r11 = v5395;

    // 0x180fac821: mov r8, r15
    r8 = v4784;

    // 0x180fac824: xor r8, rdi
    r8 = v5480;

    // 0x180fac82b: mov rcx, r8
    rcx = v5491;

    // 0x180fac832: mov r11, r8
    r11 = v5491;

    // 0x180fac867: mov r9, rcx
    r9 = v5582;

    // 0x180fac874: mov rdi, r15
    rdi = v4784;

    // 0x180fac877: xor rdi, rax
    rdi = v5586;

    // 0x180fac87e: mov rcx, rdi
    rcx = v5597;

    // 0x180fac885: mov r8, rdi
    r8 = v5597;

    // 0x180fac895: mov r13, r9
    r13 = v5628;

    // 0x180fac8ad: mov rax, r8
    rax = v5659;

    // 0x180fac8b0: sub rax, rbx
    rax = t113;

    // 0x180fac8b3: sub rax, r10
    rax = t114;

    // 0x180fac8c0: mov r9, qword ptr [rbp - 0x68]
    r9 = v3284;

    // 0x180fac8c4: mov rsi, r9
    rsi = v5697;

    // 0x180fac8c7: xor rsi, rdx
    rsi = t115;

    // 0x180fac8ca: imul rsi, rdx
    rsi = t116;

    // 0x180fac8ce: mov rcx, rsi
    rcx = v5708;

    // 0x180fac8d1: shr rcx, 0x3c
    rcx = t117;

    // 0x180fac8d5: mov rdi, rsi
    rdi = v5708;

    // 0x180fac8d8: shr rdi, 0x20
    rdi = t118;

    // 0x180fac8dc: shr rdi, cl
    rdi = t119;

    // 0x180fac8e9: add r8, rax
    r8 = t120;

    // 0x180fac8ec: xor rdi, rsi
    rdi = t121;

    // 0x180fac8ef: imul rdi, rdx
    rdi = t122;

    // 0x180fac8fd: mov rsi, r9
    rsi = v5697;

    // 0x180fac900: xor rsi, rdx
    rsi = t123;

    // 0x180fac903: imul rsi, rdx
    rsi = t124;

    // 0x180fac907: mov rcx, rsi
    rcx = v5769;

    // 0x180fac90a: shr rcx, 0x3c
    rcx = t125;

    // 0x180fac90e: mov rax, rsi
    rax = v5769;

    // 0x180fac911: shr rax, 0x20
    rax = t126;

    // 0x180fac915: shr rax, cl
    rax = t127;

    // 0x180fac918: xor rax, rsi
    rax = t128;

    // 0x180fac91b: imul rax, rdx
    rax = t129;

    // 0x180fac91f: xor rax, rdi
    rax = t130;

    // 0x180fac92c: mov rsi, r9
    rsi = v5697;

    // 0x180fac92f: xor rsi, rdx
    rsi = t131;

    // 0x180fac932: imul rsi, rdx
    rsi = t132;

    // 0x180fac936: mov rcx, rsi
    rcx = v5827;

    // 0x180fac939: shr rcx, 0x3c
    rcx = t133;

    // 0x180fac93d: mov r11, rsi
    r11 = v5827;

    // 0x180fac940: shr r11, 0x20
    r11 = t134;

    // 0x180fac944: shr r11, cl
    r11 = t135;

    // 0x180fac951: xor rcx, rax
    rcx = t136;

    // 0x180fac954: xor r11, rsi
    r11 = t137;

    // 0x180fac957: imul r11, rdx
    r11 = t138;

    // 0x180fac95b: xor r11, rdi
    r11 = t139;

    // 0x180fac968: xor rdx, r11
    rdx = t140;

    // 0x180fac96b: or rdx, rcx
    rdx = t141;

    // 0x180fac978: mov rsi, r9
    rsi = v5697;

    // 0x180fac97b: xor rsi, rax
    rsi = t142;

    // 0x180fac97e: imul rsi, rax
    rsi = t143;

    // 0x180fac982: mov rcx, rsi
    rcx = v5910;

    // 0x180fac985: shr rcx, 0x3c
    rcx = t144;

    // 0x180fac989: mov r11, rsi
    r11 = v5910;

    // 0x180fac98c: shr r11, 0x20
    r11 = t145;

    // 0x180fac990: shr r11, cl
    r11 = t146;

    // 0x180fac993: xor r11, rsi
    r11 = t147;

    // 0x180fac996: imul r11, rax
    r11 = t148;

    // 0x180fac99a: xor r11, rdi
    r11 = t149;

    // 0x180fac9a7: xor rcx, r11
    rcx = t150;

    // 0x180fac9ae: mov r15, r12
    r15 = v4235;

    // 0x180fac9b7: lea rax, [r10 + r8]
    rax = v5344;

    // 0x180fac9bb: add rax, rbx
    rax = t151;

    // 0x180fac9c8: sub rsi, rax
    rsi = t152;

    // 0x180fac9d3: or rcx, rdx
    rcx = t153;

    // 0x180fac9dd: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4151;

    // 0x180fac9e1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4169;

    // 0x180fac9e9: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4184;

    // 0x180fac9f4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4569;

    // 0x180fac9f8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4220;

    // 0x180faca08: sete cl
    rcx = t154;

    // 0x180faca0e: mov r13, rcx
    r13 = v6058;

    // 0x180faca1b: xor r9, rdx
    r9 = t155;

    // 0x180faca1e: imul r9, rdx
    r9 = t156;

    // 0x180faca22: mov rcx, r9
    rcx = v6076;

    // 0x180faca25: shr rcx, 0x3c
    rcx = t157;

    // 0x180faca29: mov r11, r9
    r11 = v6076;

    // 0x180faca2c: shr r11, 0x20
    r11 = t158;

    // 0x180faca30: shr r11, cl
    r11 = t159;

    // 0x180faca33: xor r11, r9
    r11 = t160;

    // 0x180faca36: imul r11, rdx
    r11 = t161;

    // 0x180faca3a: xor r11, rdi
    r11 = t162;

    // 0x180faca41: mov rcx, r11
    rcx = v6116;

    // 0x180faca44: sub rcx, rbx
    rcx = t163;

    // 0x180faca47: sub rcx, r10
    rcx = t164;

    // 0x180faca4a: sub rcx, r8
    rcx = v6144;

    // 0x180faca4d: sub rcx, rsi
    rcx = v6152;

    // 0x180faca5a: add rdx, rcx
    rdx = t165;

    // 0x180faca5d: add rax, qword ptr [rbp - 0xa0]
    rax = t166;

    // 0x180faca64: add rax, rsi
    rax = v6178;

    // 0x180faca71: add rcx, rax
    rcx = t167;

    // 0x180faca78: add rcx, rdx
    rcx = v6196;

    // 0x180faca89: mov bl, byte ptr [rbp - 2]
    rbx = t168;

    // 0x180faca91: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5458;

    // 0x180faca98: or rcx, rax
    rcx = v6251;

    // 0x180faca9b: mov rax, qword ptr [rbp - 0xb8]
    rax = v5569;

    // 0x180facaa5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5371;

    // 0x180facaac: or rcx, r13
    rcx = v6271;

    // 0x180facabd: imul rax, rcx
    rax = v6296;

    // 0x180facace: imul r11, qword ptr [rbp - 0x48]
    r11 = v2891;

    // 0x180facad3: mov rax, qword ptr [rbp - 0x90]
    rax = v3269;

    // 0x180facada: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3217;

    // 0x180facae1: sub rax, rsi
    rax = t169;

    // 0x180facae4: imul rax, qword ptr [rbp - 0x18]
    rax = v6320;

    // 0x180facaf3: imul rdi, rsi
    rdi = t170;

    // 0x180facaf7: sub rdi, rax
    rdi = t171;

    // 0x180facafa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5628;

    // 0x180facb02: add rdi, rax
    rdi = v6328;

    // 0x180facb05: lea rax, [rdi + rsi]
    rax = t172;

    // 0x180facb09: neg rdi
    rdi = t173;

    // 0x180facb0c: mov rdx, rdi
    rdx = v6362;

    // 0x180facb0f: sub rdx, rsi
    rdx = t174;

    // 0x180facb12: add rdx, qword ptr [rbp - 0x58]
    rdx = t175;

    // 0x180facb1a: add rax, rdx
    rax = v6360;

    // 0x180facb1d: sub rdi, rdx
    rdi = v6362;

    // 0x180facb28: add rdi, rax
    rdi = v6392;

    // 0x180facb2b: mov rax, qword ptr [rbp - 0x30]
    rax = v3243;

    // 0x180facb2f: sub rax, qword ptr [rbp - 0x50]
    rax = t176;

    // 0x180facb37: mov edx, ebx
    rdx = t177;

    // 0x180facb39: or dl, byte ptr [rbp - 1]
    rdx = t178;

    // 0x180facb44: or r9, rcx
    r9 = v6346;

    // 0x180facb4b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4121;

    // 0x180facb52: mov r10d, edx
    r10 = t179;

    // 0x180facb5a: and r10d, ecx
    r10 = t180;

    // 0x180facb5d: mov rbx, rdx
    rbx = v6482;

    // 0x180facb60: shr rbx, 0x1e
    rbx = t181;

    // 0x180facb6a: mov esi, ebx
    rsi = t182;

    // 0x180facb6c: or esi, r14d
    rsi = t183;

    // 0x180facb6f: lea r15d, [rdx - 1]
    r15 = t184;

    // 0x180facb73: and r15d, ecx
    r15 = t185;

    // 0x180facb7b: setne al
    rax = t186;

    // 0x180facb84: seta r8b
    r8 = t187;

    // 0x180facb88: mov r10, qword ptr [rbp - 0x80]
    r10 = v4104;

    // 0x180facb8c: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4683;

    // 0x180facb97: add ebx, eax
    rbx = t188;

    // 0x180facb99: lea r10d, [rbx + r14]
    r10 = t189;

    // 0x180facb9d: mov r15d, r10d
    r15 = t189;

    // 0x180facba0: and r15d, ecx
    r15 = t190;

    // 0x180facba3: sub r10d, esi
    r10 = t191;

    // 0x180facba6: sub r10d, r8d
    r10 = t192;

    // 0x180facba9: and ecx, r10d
    rcx = t193;

    // 0x180facbac: shl r10, 0x1e
    r10 = t194;

    // 0x180facbb0: and edx, 0x3fffffff
    rdx = t195;

    // 0x180facbb6: or rdx, r10
    rdx = t196;

    // 0x180facbbf: sete bl
    rbx = t197;

    // 0x180facbc2: and al, bl
    rax = t198;

    // 0x180facbc7: setb bl
    rbx = t199;

    // 0x180facbca: or bl, al
    rbx = t200;

    // 0x180facbcf: mov r12, qword ptr [rbp - 0x110]
    r12 = v2673;

    // 0x180facbd6: mov rax, qword ptr [rbp - 0x28]
    rax = v6208;

    // 0x180facbe8: seta al
    rax = t201;

    // 0x180facbeb: add esi, r8d
    rsi = t202;

    // 0x180facbee: neg esi
    rsi = t203;

    // 0x180facbf6: sete cl
    rcx = t204;

    // 0x180facbf9: and r8b, cl
    r8 = t205;

    // 0x180facbfc: or r8b, al
    r8 = t206;

    // 0x180facbff: sub bl, r8b
    rbx = t207;

    // 0x180facc0c: and rdx, rax
    rdx = t208;

    // 0x180facc0f: movzx eax, bl
    rax = t209;

    // 0x180facc12: shl rax, 0x3c
    rax = t210;

    // 0x180facc16: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3310;

    // 0x180facc1a: add rcx, r9
    rcx = v6794;

    // 0x180facc1d: sub rdx, rcx
    rdx = t211;

    // 0x180facc20: add rdx, rax
    rdx = t212;

    // 0x180facc23: mov rax, qword ptr [rbp - 0x30]
    rax = v6433;

    // 0x180facc27: sub rax, r9
    rax = v6820;

    // 0x180facc2a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6001;

    // 0x180facc35: add rcx, rdx
    rcx = v6796;

    // 0x180facc38: sub rax, rdx
    rax = v6822;

    // 0x180facc3f: add rax, rcx
    rax = v6836;

    // 0x180facc51: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2815;

    // 0x180facc68: mov r13, qword ptr [rbp - 0x40]
    r13 = v5628;

    // 0x180facc6c: mov rdi, r13
    rdi = v6896;

    // 0x180facc6f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3323;

    // 0x180facc88: add rdx, rcx
    rdx = v6900;

    // 0x180facc98: sub r8, rcx
    r8 = t213;

    // 0x180facc9b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3256;

    // 0x180facc9f: sub rcx, rbx
    rcx = t214;

    // 0x180facca2: mov r11, qword ptr [rbp - 0x18]
    r11 = v5331;

    // 0x180facca6: imul rcx, r11
    rcx = v6939;

    // 0x180faccb4: imul rsi, rbx
    rsi = t215;

    // 0x180faccb8: sub rsi, rcx
    rsi = t216;

    // 0x180faccbf: lea r9, [rcx + rbx]
    r9 = t217;

    // 0x180faccc3: add rcx, rsi
    rcx = v6949;

    // 0x180faccc6: neg rcx
    rcx = t218;

    // 0x180faccc9: mov r10, rcx
    r10 = v6981;

    // 0x180facccc: sub r10, rbx
    r10 = t219;

    // 0x180facccf: add rax, r10
    rax = t220;

    // 0x180faccd2: add rsi, r9
    rsi = v6971;

    // 0x180faccd9: sub rcx, rax
    rcx = v6981;

    // 0x180faccdc: add rsi, rax
    rsi = v7007;

    // 0x180faccdf: mov r9, qword ptr [rbp - 0x20]
    r9 = v6065;

    // 0x180facce7: add rsi, rcx
    rsi = v7027;

    // 0x180faccf8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3269;

    // 0x180faccff: sub rcx, rbx
    rcx = t221;

    // 0x180facd08: or rax, r9
    rax = v7081;

    // 0x180facd0b: imul rcx, rax
    rcx = v7071;

    // 0x180facd0f: add rcx, rbx
    rcx = t222;

    // 0x180facd31: mov r14, qword ptr [rbp - 0x10]
    r14 = v6278;

    // 0x180facd35: imul r9, r14
    r9 = v7127;

    // 0x180facd46: mov r9, qword ptr [rbp - 0x128]
    r9 = v3362;

    // 0x180facd4d: imul rsi, r9
    rsi = v7145;

    // 0x180facd51: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3284;

    // 0x180facd55: sub r9, rbx
    r9 = t223;

    // 0x180facd58: add r9, rcx
    r9 = t224;

    // 0x180facd65: add rcx, r9
    rcx = t225;

    // 0x180facd68: imul rcx, r11
    rcx = v7171;

    // 0x180facd76: imul r9, rbx
    r9 = t226;

    // 0x180facd7a: sub r9, rcx
    r9 = t227;

    // 0x180facd81: add r9, rcx
    r9 = v7179;

    // 0x180facd84: lea rcx, [r9 + rbx]
    rcx = t228;

    // 0x180facd88: neg r9
    r9 = t229;

    // 0x180facd8b: mov r10, r9
    r10 = v7211;

    // 0x180facd8e: sub r10, rbx
    r10 = t230;

    // 0x180facd91: add r10, qword ptr [rbp - 0x80]
    r10 = t231;

    // 0x180facd99: add rcx, r10
    rcx = v7209;

    // 0x180facd9c: sub r9, r10
    r9 = v7211;

    // 0x180facd9f: mov r13, qword ptr [rbp - 0x20]
    r13 = v6065;

    // 0x180facda7: add r9, rcx
    r9 = v7241;

    // 0x180facdbc: mov r9, qword ptr [rbp - 0x88]
    r9 = v3297;

    // 0x180facdc3: imul rcx, r9
    rcx = t232;

    // 0x180facdcb: add rcx, r9
    rcx = v7284;

    // 0x180facde0: imul rcx, r14
    rcx = v7313;

    // 0x180facdf1: imul r9, qword ptr [rbp - 0x50]
    r9 = v3310;

    // 0x180face16: add rdi, r8
    rdi = t233;

    // 0x180face19: add rdi, rcx
    rdi = v7352;

    // 0x180face20: mov r11, r15
    r11 = v6830;

    // 0x180face23: add rdx, rdi
    rdx = v6912;

    // 0x180face26: sub rcx, rdi
    rcx = v7346;

    // 0x180face2d: add rcx, rdx
    rcx = v7374;

    // 0x180face38: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3349;

    // 0x180face3c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4151;

    // 0x180face40: sub rcx, rdx
    rcx = t234;

    // 0x180face43: imul rcx, rax
    rcx = v7417;

    // 0x180face47: add rcx, rdx
    rcx = t235;

    // 0x180face64: mov rax, qword ptr [rbp - 0x138]
    rax = v3375;

    // 0x180face70: mov r10, qword ptr [rbp - 0x108]
    r10 = v3765;

    // 0x180face77: imul rdx, r10
    rdx = t236;

    // 0x180face7b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3204;

    // 0x180face82: mov rsi, r9
    rsi = v7478;

    // 0x180face95: sub rsi, rdx
    rsi = t237;

    // 0x180facea2: add rdi, rsi
    rdi = t238;

    // 0x180facea5: mov r14, qword ptr [rbp - 0xf8]
    r14 = v4935;

    // 0x180faceac: imul rdi, r14
    rdi = v7510;

    // 0x180faceb0: mov r8, qword ptr [rbp - 0xe0]
    r8 = v5659;

    // 0x180faceb7: add r8, rsi
    r8 = t239;

    // 0x180faceba: sub r8, rdi
    r8 = t240;

    // 0x180facebd: mov rbx, r8
    rbx = v7534;

    // 0x180faceca: add r8, rbx
    r8 = t241;

    // 0x180facecd: add rsi, qword ptr [rbp - 0x38]
    rsi = t242;

    // 0x180faced1: or rdx, rax
    rdx = t243;

    // 0x180faced4: add rdx, rdi
    rdx = t244;

    // 0x180faced7: sub rsi, rdi
    rsi = t245;

    // 0x180faceda: mov r15, qword ptr [rbp - 0x40]
    r15 = v5628;

    // 0x180facee2: add rdx, r8
    rdx = v7569;

    // 0x180facee5: sub rsi, r8
    rsi = v7577;

    // 0x180facef2: add rdi, rsi
    rdi = t246;

    // 0x180facef9: add rdi, rdx
    rdi = v7591;

    // 0x180facf04: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3816;

    // 0x180facf13: add rcx, qword ptr [rbp - 0x118]
    rcx = t247;

    // 0x180facf1a: imul rcx, r10
    rcx = t248;

    // 0x180facf1e: add rcx, rax
    rcx = t249;

    // 0x180facf35: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3230;

    // 0x180facf3c: mov rcx, r9
    rcx = v7478;

    // 0x180facf61: imul rax, r10
    rax = t250;

    // 0x180facf6f: imul rcx, r10
    rcx = t251;

    // 0x180facf7d: add rdx, rcx
    rdx = t252;

    // 0x180facf80: imul rdx, r14
    rdx = v7742;

    // 0x180facf84: sub rcx, rdx
    rcx = t253;

    // 0x180facf91: add rsi, rcx
    rsi = t254;

    // 0x180facf9c: sub rcx, rsi
    rcx = v7754;

    // 0x180facfa9: add rdi, rcx
    rdi = t255;

    // 0x180facfac: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7786;

    // 0x180facfb1: sub rcx, rdi
    rcx = t256;

    // 0x180facfbe: add r8, rcx
    r8 = t257;

    // 0x180facfc5: sub rcx, r8
    rcx = v7798;

    // 0x180facfd2: add r9, rcx
    r9 = t258;

    // 0x180facfd9: sub rcx, r9
    rcx = v7820;

    // 0x180facfe6: add r10, rcx
    r10 = t259;

    // 0x180facfed: add rax, rbx
    rax = t260;

    // 0x180facff0: add rax, rdx
    rax = t261;

    // 0x180facff3: add rax, rsi
    rax = v7872;

    // 0x180facff6: add rax, rdi
    rax = t262;

    // 0x180facff9: add rax, r8
    rax = v7888;

    // 0x180facffc: add rax, r9
    rax = v7896;

    // 0x180facfff: add rax, r10
    rax = v7904;

    // 0x180fad00c: add rcx, rax
    rcx = t263;

    // 0x180fad00f: add rcx, qword ptr [rbp - 0x28]
    rcx = t264;

    // 0x180fad01a: pop rbp
    rbp = v2057;

    // 0x1803c681f: mov rsp, r12
    rsp = v6686;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6312;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6423;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6856;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7041;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7099;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7263;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7294;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7329;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7394;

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
    rax = v7429;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7147;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180032822: mov rsi, r8
    rsi = v7970;

    // 0x180032825: shl rsi, 0x18
    rsi = t265;

    // 0x180032829: or rsi, rcx
    rsi = t266;

    // 0x180032836: mov r8, rsi
    r8 = v8155;

    // 0x180032839: imul r8, rax
    r8 = t267;

    // 0x18003283d: mov r13, r8
    r13 = v8166;

    // 0x180032840: shr r13, 0x20
    r13 = t268;

    // 0x180032844: mov rcx, r8
    rcx = v8166;

    // 0x180032847: shr rcx, 0x3c
    rcx = t269;

    // 0x18003284b: shr r13, cl
    r13 = t270;

    // 0x18003284e: mov rdi, rdx
    rdi = v7980;

    // 0x180032851: xor r13, r8
    r13 = t271;

    // 0x180032854: imul r13, rax
    r13 = t272;

    // 0x180032858: xor r13, rsi
    r13 = t273;

    // 0x180032869: imul rax, r13
    rax = t274;

    // 0x180032877: xor rcx, rax
    rcx = t275;

    // 0x18003287a: add rcx, rdx
    rcx = v8225;

    // 0x180032887: imul rax, r13
    rax = t276;

    // 0x180032895: xor r8, rax
    r8 = t277;

    // 0x1800328a7: imul rax, r13
    rax = t278;

    // 0x1800328b5: xor rcx, rax
    rcx = t279;

    // 0x1800328c1: mov rcx, qword ptr [rdi + 8]
    rcx = 0x0;

    // 0x1800328cf: imul r8, r13
    r8 = t280;

    // 0x1800328dd: xor rax, rsi
    rax = t281;

    // 0x1800328e0: xor rax, r8
    rax = t282;

    // 0x1800328ed: imul r8, r13
    r8 = t283;

    // 0x1800328f8: sub r10, r8
    r10 = t284;

    // 0x180032900: mov rdx, r9
    rdx = v7992;

    // 0x180032903: mov r8, rdi
    r8 = v8195;

    // 0x180032906: mov r9, rax
    r9 = v8305;

    // 0x180032909: call r10
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t285;
    *(uint8_t*)0x7fff001fee4e = t286;
    *(uint8_t*)0x7fff001fee4d = t287;
    *(uint8_t*)0x7fff001fee4c = t288;
    *(uint8_t*)0x7fff001fee4b = t289;
    *(uint8_t*)0x7fff001fee4a = t290;
    *(uint8_t*)0x7fff001fee49 = t291;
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
    *(uint8_t*)0x7fff001fee7f = t292;
    *(uint8_t*)0x7fff001fee7e = t293;
    *(uint8_t*)0x7fff001fee7d = t294;
    *(uint8_t*)0x7fff001fee7c = t295;
    *(uint8_t*)0x7fff001fee7b = t296;
    *(uint8_t*)0x7fff001fee7a = t297;
    *(uint8_t*)0x7fff001fee79 = t298;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t299;
    *(uint8_t*)0x7fff001fee26 = t300;
    *(uint8_t*)0x7fff001fee25 = t301;
    *(uint8_t*)0x7fff001fee24 = t302;
    *(uint8_t*)0x7fff001fee23 = t303;
    *(uint8_t*)0x7fff001fee22 = t304;
    *(uint8_t*)0x7fff001fee21 = t305;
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
    *(uint8_t*)0x7fff001feebf = t306;
    *(uint8_t*)0x7fff001feebe = t307;
    *(uint8_t*)0x7fff001feebd = t308;
    *(uint8_t*)0x7fff001feebc = t309;
    *(uint8_t*)0x7fff001feebb = t310;
    *(uint8_t*)0x7fff001feeba = t311;
    *(uint8_t*)0x7fff001feeb9 = t312;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t313;
    *(uint8_t*)0x7fff001feec6 = t314;
    *(uint8_t*)0x7fff001feec5 = t315;
    *(uint8_t*)0x7fff001feec4 = t316;
    *(uint8_t*)0x7fff001feec3 = t317;
    *(uint8_t*)0x7fff001feec2 = t318;
    *(uint8_t*)0x7fff001feec1 = t319;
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
    *(uint8_t*)0x7fff001feee7 = t320;
    *(uint8_t*)0x7fff001feee6 = t321;
    *(uint8_t*)0x7fff001feee5 = t322;
    *(uint8_t*)0x7fff001feee4 = t323;
    *(uint8_t*)0x7fff001feee3 = t324;
    *(uint8_t*)0x7fff001feee2 = t325;
    *(uint8_t*)0x7fff001feee1 = t326;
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
    *(uint8_t*)0x7fff001feeff = t327;
    *(uint8_t*)0x7fff001feefe = t328;
    *(uint8_t*)0x7fff001feefd = t329;
    *(uint8_t*)0x7fff001feefc = t330;
    *(uint8_t*)0x7fff001feefb = t331;
    *(uint8_t*)0x7fff001feefa = t332;
    *(uint8_t*)0x7fff001feef9 = t333;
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
    *(uint8_t*)0x7fff001fef0f = t334;
    *(uint8_t*)0x7fff001fef0e = t335;
    *(uint8_t*)0x7fff001fef0d = t336;
    *(uint8_t*)0x7fff001fef0c = t337;
    *(uint8_t*)0x7fff001fef0b = t338;
    *(uint8_t*)0x7fff001fef0a = t339;
    *(uint8_t*)0x7fff001fef09 = t340;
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
    *(uint8_t*)0x7fff001fef37 = t341;
    *(uint8_t*)0x7fff001fef36 = t342;
    *(uint8_t*)0x7fff001fef35 = t343;
    *(uint8_t*)0x7fff001fef34 = t344;
    *(uint8_t*)0x7fff001fef33 = t345;
    *(uint8_t*)0x7fff001fef32 = t346;
    *(uint8_t*)0x7fff001fef31 = t347;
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
    *(uint8_t*)0x7fff001fef67 = t348;
    *(uint8_t*)0x7fff001fef66 = t349;
    *(uint8_t*)0x7fff001fef65 = t350;
    *(uint8_t*)0x7fff001fef64 = t351;
    *(uint8_t*)0x7fff001fef63 = t352;
    *(uint8_t*)0x7fff001fef62 = t353;
    *(uint8_t*)0x7fff001fef61 = t354;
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
    *(uint8_t*)0x7fff001fef7f = t355;
    *(uint8_t*)0x7fff001fef7e = t356;
    *(uint8_t*)0x7fff001fef7d = t357;
    *(uint8_t*)0x7fff001fef7c = t358;
    *(uint8_t*)0x7fff001fef7b = t359;
    *(uint8_t*)0x7fff001fef7a = t360;
    *(uint8_t*)0x7fff001fef79 = t361;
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
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t362;
    *(uint8_t*)0x7fff001fefbe = t363;
    *(uint8_t*)0x7fff001fefbd = t364;
    *(uint8_t*)0x7fff001fefbc = t365;
    *(uint8_t*)0x7fff001fefbb = t366;
    *(uint8_t*)0x7fff001fefba = t367;
    *(uint8_t*)0x7fff001fefb9 = t368;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e5086: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e7dcc6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e7dcd1: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x8fc3643ee119521f4d413ad92b44faad;

    // 0x180e7dce7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180fabf49: push rbp
    *(uint8_t*)0x7fff001fee37 = t362;
    *(uint8_t*)0x7fff001fee36 = t363;
    *(uint8_t*)0x7fff001fee35 = t364;
    *(uint8_t*)0x7fff001fee34 = t365;
    *(uint8_t*)0x7fff001fee33 = t366;
    *(uint8_t*)0x7fff001fee32 = t367;
    *(uint8_t*)0x7fff001fee31 = t368;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180fabf6b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe8afd10b6fbeb843;

    // 0x180fabf6e: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180fabf7e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe8afd10b6fbeb844;

    // 0x180fac035: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t369;
    *(uint8_t*)0x7fff001fedee = t370;
    *(uint8_t*)0x7fff001feded = t371;
    *(uint8_t*)0x7fff001fedec = t372;
    *(uint8_t*)0x7fff001fedeb = t373;
    *(uint8_t*)0x7fff001fedea = t374;
    *(uint8_t*)0x7fff001fede9 = t375;
    *(uint64_t*)0x7fff001fede8 = v2891;

    // 0x180fac05b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t376;
    *(uint8_t*)0x7fff001fee1e = t377;
    *(uint8_t*)0x7fff001fee1d = t378;
    *(uint8_t*)0x7fff001fee1c = t379;
    *(uint8_t*)0x7fff001fee1b = t380;
    *(uint8_t*)0x7fff001fee1a = t381;
    *(uint8_t*)0x7fff001fee19 = t382;
    *(uint64_t*)0x7fff001fee18 = v3006;

    // 0x180fac075: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = t383;

    // 0x180fac0b4: cmp r10, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x180fac0bb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xb7;
    *(uint8_t*)0x7fff001fed96 = 0x7b;
    *(uint8_t*)0x7fff001fed95 = 0x76;
    *(uint8_t*)0x7fff001fed94 = 0x68;
    *(uint8_t*)0x7fff001fed93 = 0xcc;
    *(uint8_t*)0x7fff001fed92 = 0xa;
    *(uint8_t*)0x7fff001fed91 = 0xe8;
    *(uint64_t*)0x7fff001fed90 = v3204;

    // 0x180fac0c7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t385;
    *(uint8_t*)0x7fff001fed36 = t386;
    *(uint8_t*)0x7fff001fed35 = t387;
    *(uint8_t*)0x7fff001fed34 = t388;
    *(uint8_t*)0x7fff001fed33 = t389;
    *(uint8_t*)0x7fff001fed32 = t390;
    *(uint8_t*)0x7fff001fed31 = t391;
    *(uint64_t*)0x7fff001fed30 = v3217;

    // 0x180fac0d3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x7f;
    *(uint8_t*)0x7fff001fed9a = 0xff;
    *(uint8_t*)0x7fff001fed99 = 0xb6;
    *(uint64_t*)0x7fff001fed98 = v3230;

    // 0x180fac0df: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t392;
    *(uint8_t*)0x7fff001fee06 = t393;
    *(uint8_t*)0x7fff001fee05 = t394;
    *(uint8_t*)0x7fff001fee04 = t395;
    *(uint8_t*)0x7fff001fee03 = t396;
    *(uint8_t*)0x7fff001fee02 = t397;
    *(uint8_t*)0x7fff001fee01 = t398;
    *(uint64_t*)0x7fff001fee00 = v3243;

    // 0x180fac0eb: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t399;
    *(uint8_t*)0x7fff001fedc6 = t400;
    *(uint8_t*)0x7fff001fedc5 = t401;
    *(uint8_t*)0x7fff001fedc4 = t402;
    *(uint8_t*)0x7fff001fedc3 = t403;
    *(uint8_t*)0x7fff001fedc2 = t404;
    *(uint8_t*)0x7fff001fedc1 = t405;
    *(uint64_t*)0x7fff001fedc0 = v3256;

    // 0x180fac0f7: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t406;
    *(uint8_t*)0x7fff001feda6 = t407;
    *(uint8_t*)0x7fff001feda5 = t408;
    *(uint8_t*)0x7fff001feda4 = t409;
    *(uint8_t*)0x7fff001feda3 = t410;
    *(uint8_t*)0x7fff001feda2 = t411;
    *(uint8_t*)0x7fff001feda1 = t412;
    *(uint64_t*)0x7fff001feda0 = v3269;

    // 0x180fac10e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t413;
    *(uint8_t*)0x7fff001fedce = t414;
    *(uint8_t*)0x7fff001fedcd = t415;
    *(uint8_t*)0x7fff001fedcc = t416;
    *(uint8_t*)0x7fff001fedcb = t417;
    *(uint8_t*)0x7fff001fedca = t418;
    *(uint8_t*)0x7fff001fedc9 = t419;
    *(uint64_t*)0x7fff001fedc8 = v3284;

    // 0x180fac11a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t420;
    *(uint8_t*)0x7fff001fedae = t421;
    *(uint8_t*)0x7fff001fedad = t422;
    *(uint8_t*)0x7fff001fedac = t423;
    *(uint8_t*)0x7fff001fedab = t424;
    *(uint8_t*)0x7fff001fedaa = t425;
    *(uint8_t*)0x7fff001feda9 = t426;
    *(uint64_t*)0x7fff001feda8 = v3297;

    // 0x180fac129: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v3310;

    // 0x180fac135: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t427;
    *(uint8_t*)0x7fff001fed16 = t428;
    *(uint8_t*)0x7fff001fed15 = t429;
    *(uint8_t*)0x7fff001fed14 = t430;
    *(uint8_t*)0x7fff001fed13 = t431;
    *(uint8_t*)0x7fff001fed12 = t432;
    *(uint8_t*)0x7fff001fed11 = t433;
    *(uint64_t*)0x7fff001fed10 = v3323;

    // 0x180fac144: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2673;

    // 0x180fac153: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3349;

    // 0x180fac15f: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t434;
    *(uint8_t*)0x7fff001fed0e = t435;
    *(uint8_t*)0x7fff001fed0d = t436;
    *(uint8_t*)0x7fff001fed0c = t437;
    *(uint8_t*)0x7fff001fed0b = t438;
    *(uint8_t*)0x7fff001fed0a = t439;
    *(uint8_t*)0x7fff001fed09 = t440;
    *(uint64_t*)0x7fff001fed08 = v3362;

    // 0x180fac16e: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x4d;
    *(uint8_t*)0x7fff001fecfe = 0x41;
    *(uint8_t*)0x7fff001fecfd = 0x3a;
    *(uint8_t*)0x7fff001fecfc = 0xd9;
    *(uint8_t*)0x7fff001fecfb = 0x2b;
    *(uint8_t*)0x7fff001fecfa = 0x44;
    *(uint8_t*)0x7fff001fecf9 = 0xfa;
    *(uint64_t*)0x7fff001fecf8 = v3375;

    // 0x180fac184: mov qword ptr [rdi + r12], rax
    *(uint8_t*)0x7fff001fed8f = t406;
    *(uint8_t*)0x7fff001fed8e = t407;
    *(uint8_t*)0x7fff001fed8d = t408;
    *(uint8_t*)0x7fff001fed8c = t409;
    *(uint8_t*)0x7fff001fed8b = t410;
    *(uint8_t*)0x7fff001fed8a = t411;
    *(uint8_t*)0x7fff001fed89 = t412;
    *(uint64_t*)0x7fff001fed88 = v3269;

    // 0x180fac1ad: mov qword ptr [r9 + r12], r8
    *(uint8_t*)0x7fff001fed8f = t441;
    *(uint8_t*)0x7fff001fed8e = t442;
    *(uint8_t*)0x7fff001fed8d = t443;
    *(uint8_t*)0x7fff001fed8c = t444;
    *(uint8_t*)0x7fff001fed8b = t445;
    *(uint8_t*)0x7fff001fed8a = t446;
    *(uint8_t*)0x7fff001fed89 = t447;
    *(uint64_t*)0x7fff001fed88 = v3282;

    // 0x180fac1d2: mov qword ptr [r8 + r12], rcx
    *(uint8_t*)0x7fff001fed8f = t448;
    *(uint8_t*)0x7fff001fed8e = t449;
    *(uint8_t*)0x7fff001fed8d = t450;
    *(uint8_t*)0x7fff001fed8c = t451;
    *(uint8_t*)0x7fff001fed8b = t452;
    *(uint8_t*)0x7fff001fed8a = t453;
    *(uint8_t*)0x7fff001fed89 = t454;
    *(uint64_t*)0x7fff001fed88 = v3336;

    // 0x180fac1f7: mov qword ptr [rdi + r12], r13
    *(uint64_t*)0x7fff001fed88 = v3310;

    // 0x180fac21c: mov qword ptr [rdi + r12], rsi
    *(uint8_t*)0x7fff001fed8f = t427;
    *(uint8_t*)0x7fff001fed8e = t428;
    *(uint8_t*)0x7fff001fed8d = t429;
    *(uint8_t*)0x7fff001fed8c = t430;
    *(uint8_t*)0x7fff001fed8b = t431;
    *(uint8_t*)0x7fff001fed8a = t432;
    *(uint8_t*)0x7fff001fed89 = t433;
    *(uint64_t*)0x7fff001fed88 = v3323;

    // 0x180fac245: mov qword ptr [rdi + r12], rax
    *(uint8_t*)0x7fff001fed8f = t455;
    *(uint8_t*)0x7fff001fed8e = t456;
    *(uint8_t*)0x7fff001fed8d = t457;
    *(uint8_t*)0x7fff001fed8c = t458;
    *(uint8_t*)0x7fff001fed8b = t459;
    *(uint8_t*)0x7fff001fed8a = t460;
    *(uint8_t*)0x7fff001fed89 = t461;
    *(uint64_t*)0x7fff001fed88 = v3604;

    // 0x180fac26a: mov qword ptr [rdi + r12], r10
    *(uint8_t*)0x7fff001fed8f = t434;
    *(uint8_t*)0x7fff001fed8e = t435;
    *(uint8_t*)0x7fff001fed8d = t436;
    *(uint8_t*)0x7fff001fed8c = t437;
    *(uint8_t*)0x7fff001fed8b = t438;
    *(uint8_t*)0x7fff001fed8a = t439;
    *(uint8_t*)0x7fff001fed89 = t440;
    *(uint64_t*)0x7fff001fed88 = v3362;

    // 0x180fac296: mov qword ptr [rdi + r12], rax
    *(uint8_t*)0x7fff001fed8f = t462;
    *(uint8_t*)0x7fff001fed8e = t463;
    *(uint8_t*)0x7fff001fed8d = t464;
    *(uint8_t*)0x7fff001fed8c = t465;
    *(uint8_t*)0x7fff001fed8b = t466;
    *(uint8_t*)0x7fff001fed8a = t467;
    *(uint8_t*)0x7fff001fed89 = t468;
    *(uint64_t*)0x7fff001fed88 = v3690;

    // 0x180fac2d5: mov qword ptr [rdi + r12], r8
    *(uint64_t*)0x7fff001fed88 = v3741;

    // 0x180fac2d9: and r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t469;

    // 0x180fac302: mov qword ptr [rsi + r12], rax
    *(uint8_t*)0x7fff001fed8f = t470;
    *(uint8_t*)0x7fff001fed8e = t471;
    *(uint8_t*)0x7fff001fed8d = t472;
    *(uint8_t*)0x7fff001fed8c = t473;
    *(uint8_t*)0x7fff001fed8b = t474;
    *(uint8_t*)0x7fff001fed8a = t475;
    *(uint8_t*)0x7fff001fed89 = t476;
    *(uint64_t*)0x7fff001fed88 = v3803;

    // 0x180fac30a: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t477;
    *(uint8_t*)0x7fff001fed06 = t478;
    *(uint8_t*)0x7fff001fed05 = t479;
    *(uint8_t*)0x7fff001fed04 = t480;
    *(uint8_t*)0x7fff001fed03 = t481;
    *(uint8_t*)0x7fff001fed02 = t482;
    *(uint8_t*)0x7fff001fed01 = t483;
    *(uint64_t*)0x7fff001fed00 = v3816;

    // 0x180fac311: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t484;
    *(uint8_t*)0x7fff001fed2e = t485;
    *(uint8_t*)0x7fff001fed2d = t486;
    *(uint8_t*)0x7fff001fed2c = t487;
    *(uint8_t*)0x7fff001fed2b = t488;
    *(uint8_t*)0x7fff001fed2a = t489;
    *(uint8_t*)0x7fff001fed29 = t490;
    *(uint64_t*)0x7fff001fed28 = v3765;

    // 0x180fac318: lea ecx, [rax + 0xc]
    *(bytes<0>*)<sym> = t491;

    // 0x180fac321: and ecx, r13d
    *(bytes<0>*)<sym> = t492;

    // 0x180fac32d: cmp ecx, 0xc
    *(bytes<0>*)<sym> = t493;

    // 0x180fac334: add esi, edi
    *(bytes<0>*)<sym> = t494;

    // 0x180fac347: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t495;

    // 0x180fac356: movzx esi, dil
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x180fac3fc: mov eax, dword ptr [rcx + r12]
    *(bytes<0>*)<sym> = t498;

    // 0x180fac400: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t499;
    *(uint8_t*)0x7fff001fedb6 = t500;
    *(uint8_t*)0x7fff001fedb5 = t501;
    *(uint8_t*)0x7fff001fedb4 = t502;
    *(uint8_t*)0x7fff001fedb3 = t474;
    *(uint8_t*)0x7fff001fedb2 = t475;
    *(uint8_t*)0x7fff001fedb1 = t476;
    *(uint64_t*)0x7fff001fedb0 = v4104;

    // 0x180fac40c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t503;
    *(uint8_t*)0x7fff001fed4e = t504;
    *(uint8_t*)0x7fff001fed4d = t505;
    *(uint8_t*)0x7fff001fed4c = t506;
    *(uint8_t*)0x7fff001fed4b = t507;
    *(uint8_t*)0x7fff001fed4a = t508;
    *(uint8_t*)0x7fff001fed49 = t509;
    *(uint64_t*)0x7fff001fed48 = v4121;

    // 0x180fac41f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t510;
    *(uint8_t*)0x7fff001fedbe = t511;
    *(uint8_t*)0x7fff001fedbd = t512;
    *(uint8_t*)0x7fff001fedbc = t513;
    *(uint8_t*)0x7fff001fedbb = t514;
    *(uint8_t*)0x7fff001fedba = t515;
    *(uint8_t*)0x7fff001fedb9 = t516;
    *(uint64_t*)0x7fff001fedb8 = v4151;

    // 0x180fac427: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v4169;

    // 0x180fac42f: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4184;

    // 0x180fac441: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4220;

    // 0x180fac44f: mov ebx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x180fac451: and ebx, r13d
    *(bytes<0>*)<sym> = t518;

    // 0x180fac454: mov ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x180fac456: and ecx, 0x47b429e
    *(bytes<0>*)<sym> = t519;

    // 0x180fac45c: add ecx, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x180fac45e: lea r9d, [rax + 0x247b429e]
    *(bytes<0>*)<sym> = t521;

    // 0x180fac465: and r9d, r13d
    *(bytes<0>*)<sym> = t522;

    // 0x180fac468: neg ecx
    *(bytes<0>*)<sym> = t523;

    // 0x180fac46a: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t524;

    // 0x180fac46d: add edx, 0x247b429e
    *(bytes<0>*)<sym> = t525;

    // 0x180fac473: and edx, r13d
    *(bytes<0>*)<sym> = t526;

    // 0x180fac47d: mov esi, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x180fac47f: and esi, r13d
    *(bytes<0>*)<sym> = t528;

    // 0x180fac48c: and r8d, 0x2e8dba15
    *(bytes<0>*)<sym> = t529;

    // 0x180fac495: cmp edx, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x180fac49c: cmp r9d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x180fac49f: adc ecx, 0x3746dd0a
    *(bytes<0>*)<sym> = t532;

    // 0x180fac4a8: sub r9d, r8d
    *(bytes<0>*)<sym> = t533;

    // 0x180fac4ab: sub r9d, edi
    *(bytes<0>*)<sym> = t534;

    // 0x180fac4b8: and ebx, r13d
    *(bytes<0>*)<sym> = t535;

    // 0x180fac4ca: and ecx, r13d
    *(bytes<0>*)<sym> = t536;

    // 0x180fac4cd: cmp ebx, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x180fac4d2: add r8d, edi
    *(bytes<0>*)<sym> = t538;

    // 0x180fac4d5: neg r8d
    *(bytes<0>*)<sym> = t539;

    // 0x180fac4d8: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t540;

    // 0x180fac4ec: cmp ecx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x180fac4f9: movzx ecx, r9b
    *(bytes<0>*)<sym> = t542;
    *(bytes<0>*)<sym> = t543;

    // 0x180fac511: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t544;
    *(uint8_t*)0x7fff001fedde = t545;
    *(uint8_t*)0x7fff001feddd = t546;
    *(uint8_t*)0x7fff001feddc = t547;
    *(uint8_t*)0x7fff001feddb = t548;
    *(uint8_t*)0x7fff001fedda = t549;
    *(uint8_t*)0x7fff001fedd9 = t550;
    *(uint64_t*)0x7fff001fedd8 = v4569;

    // 0x180fac563: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t551;
    *(uint8_t*)0x7fff001fed1e = t552;
    *(uint8_t*)0x7fff001fed1d = t553;
    *(uint8_t*)0x7fff001fed1c = t554;
    *(uint8_t*)0x7fff001fed1b = t555;
    *(uint8_t*)0x7fff001fed1a = t556;
    *(uint8_t*)0x7fff001fed19 = t557;
    *(uint64_t*)0x7fff001fed18 = v4665;

    // 0x180fac56e: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4683;

    // 0x180fac592: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6a8b6e24d5d8b1a0;

    // 0x180fac64a: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe0;

    // 0x180fac653: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4935;

    // 0x180fac6ad: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa56acacace277262;

    // 0x180fac6c2: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5057;

    // 0x180fac719: cmp r14, rax
    *(bytes<0>*)<sym> = 0x353119fb185e5c6d;

    // 0x180fac71c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180fac72a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x353119fb185e5c6e;

    // 0x180fac78e: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0xce;
    *(uint8_t*)0x7fff001fed6e = 0x4d;
    *(uint8_t*)0x7fff001fed6d = 0x47;
    *(uint8_t*)0x7fff001fed6c = 0x97;
    *(uint8_t*)0x7fff001fed6b = 0xb0;
    *(uint8_t*)0x7fff001fed6a = 0x63;
    *(uint8_t*)0x7fff001fed69 = 0x74;
    *(uint64_t*)0x7fff001fed68 = v2815;

    // 0x180fac7a7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5331;

    // 0x180fac7c4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5371;

    // 0x180fac80a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5458;

    // 0x180fac856: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbbf51515f6ee887;

    // 0x180fac85d: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5569;

    // 0x180fac898: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5628;

    // 0x180fac8a6: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x93;
    *(uint8_t*)0x7fff001fed56 = 0xd5;
    *(uint8_t*)0x7fff001fed55 = 0x89;
    *(uint8_t*)0x7fff001fed54 = 0x34;
    *(uint8_t*)0x7fff001fed53 = 0x2;
    *(uint8_t*)0x7fff001fed52 = 0xfc;
    *(uint8_t*)0x7fff001fed51 = 0x77;
    *(uint64_t*)0x7fff001fed50 = v5659;

    // 0x180fac9e5: mov qword ptr [rdx + r12], rcx
    *(uint8_t*)0x7fff001fed8f = t558;
    *(uint8_t*)0x7fff001fed8e = t559;
    *(uint8_t*)0x7fff001fed8d = t560;
    *(uint8_t*)0x7fff001fed8c = t561;
    *(uint8_t*)0x7fff001fed8b = t562;
    *(uint8_t*)0x7fff001fed8a = t563;
    *(uint8_t*)0x7fff001fed89 = t564;
    *(uint64_t*)0x7fff001fed88 = v6016;

    // 0x180fac9ff: mov qword ptr [rdx + r12], rcx
    *(uint8_t*)0x7fff001fed8f = t565;
    *(uint8_t*)0x7fff001fed8e = t566;
    *(uint8_t*)0x7fff001fed8d = t567;
    *(uint8_t*)0x7fff001fed8c = t568;
    *(uint8_t*)0x7fff001fed8b = t569;
    *(uint8_t*)0x7fff001fed8a = t570;
    *(uint8_t*)0x7fff001fed89 = t571;
    *(uint64_t*)0x7fff001fed88 = v6039;

    // 0x180faca3d: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t572;
    *(uint8_t*)0x7fff001fedfe = t573;
    *(uint8_t*)0x7fff001fedfd = t574;
    *(uint8_t*)0x7fff001fedfc = t575;
    *(uint8_t*)0x7fff001fedfb = t576;
    *(uint8_t*)0x7fff001fedfa = t577;
    *(uint8_t*)0x7fff001fedf9 = t578;
    *(uint64_t*)0x7fff001fedf8 = v6116;

    // 0x180faca7b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t579;
    *(uint8_t*)0x7fff001fee0e = t580;
    *(uint8_t*)0x7fff001fee0d = t581;
    *(uint8_t*)0x7fff001fee0c = t582;
    *(uint8_t*)0x7fff001fee0b = t583;
    *(uint8_t*)0x7fff001fee0a = t584;
    *(uint8_t*)0x7fff001fee09 = t585;
    *(uint64_t*)0x7fff001fee08 = v6208;

    // 0x180faca7f: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6001;

    // 0x180facaaf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6278;

    // 0x180facb24: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6065;

    // 0x180facb33: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t586;
    *(uint8_t*)0x7fff001fee06 = t587;
    *(uint8_t*)0x7fff001fee05 = t588;
    *(uint8_t*)0x7fff001fee04 = t589;
    *(uint8_t*)0x7fff001fee03 = t590;
    *(uint8_t*)0x7fff001fee02 = t591;
    *(uint8_t*)0x7fff001fee01 = t592;
    *(uint64_t*)0x7fff001fee00 = v6433;

    // 0x180facb37: mov edx, ebx
    *(bytes<0>*)<sym> = t593;

    // 0x180facb52: mov r10d, edx
    *(bytes<0>*)<sym> = t594;

    // 0x180facb5a: and r10d, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x180facb6a: mov esi, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x180facb6c: or esi, r14d
    *(bytes<0>*)<sym> = t597;

    // 0x180facb6f: lea r15d, [rdx - 1]
    *(bytes<0>*)<sym> = t598;

    // 0x180facb73: and r15d, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x180facb78: cmp r15d, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x180facb81: cmp r10d, r15d
    *(bytes<0>*)<sym> = t601;

    // 0x180facb93: mov dword ptr [r15 + r12], r10d
    *(uint8_t*)0x7fff001fed8b = t474;
    *(uint8_t*)0x7fff001fed8a = t475;
    *(uint8_t*)0x7fff001fed89 = t476;
    *(uint32_t*)0x7fff001fed88 = v4103;

    // 0x180facb97: add ebx, eax
    *(bytes<0>*)<sym> = t602;

    // 0x180facb99: lea r10d, [rbx + r14]
    *(bytes<0>*)<sym> = t603;

    // 0x180facba0: and r15d, ecx
    *(bytes<0>*)<sym> = t604;

    // 0x180facba3: sub r10d, esi
    *(bytes<0>*)<sym> = t605;

    // 0x180facba6: sub r10d, r8d
    *(bytes<0>*)<sym> = t606;

    // 0x180facba9: and ecx, r10d
    *(bytes<0>*)<sym> = t607;

    // 0x180facbb0: and edx, 0x3fffffff
    *(bytes<0>*)<sym> = t608;

    // 0x180facbb9: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t609;

    // 0x180facbc4: cmp r15d, r14d
    *(bytes<0>*)<sym> = t610;

    // 0x180facbcc: cmp ecx, r15d
    *(bytes<0>*)<sym> = t611;

    // 0x180facbda: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t612;
    *(uint8_t*)0x7fff001fee46 = t613;
    *(uint8_t*)0x7fff001fee45 = t614;
    *(uint8_t*)0x7fff001fee44 = t615;
    *(uint8_t*)0x7fff001fee43 = t616;
    *(uint8_t*)0x7fff001fee42 = t617;
    *(uint8_t*)0x7fff001fee41 = t618;
    *(uint64_t*)0x7fff001fee40 = v6688;

    // 0x180facbde: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t619;
    *(uint8_t*)0x7fff001fee4e = t620;
    *(uint8_t*)0x7fff001fee4d = t621;
    *(uint8_t*)0x7fff001fee4c = t622;
    *(uint8_t*)0x7fff001fee4b = t623;
    *(uint8_t*)0x7fff001fee4a = t624;
    *(uint8_t*)0x7fff001fee49 = t625;
    *(uint64_t*)0x7fff001fee48 = v6312;

    // 0x180facbe3: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t626;
    *(uint8_t*)0x7fff001fee7e = t627;
    *(uint8_t*)0x7fff001fee7d = t628;
    *(uint8_t*)0x7fff001fee7c = t629;
    *(uint8_t*)0x7fff001fee7b = t630;
    *(uint8_t*)0x7fff001fee7a = t631;
    *(uint8_t*)0x7fff001fee79 = t632;
    *(uint64_t*)0x7fff001fee78 = v6423;

    // 0x180facbeb: add esi, r8d
    *(bytes<0>*)<sym> = t633;

    // 0x180facbee: neg esi
    *(bytes<0>*)<sym> = t634;

    // 0x180facbf0: test esi, 0x30000001
    *(bytes<0>*)<sym> = t635;

    // 0x180facc0f: movzx eax, bl
    *(bytes<0>*)<sym> = t636;
    *(bytes<0>*)<sym> = t637;

    // 0x180facc42: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x60;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x4;
    *(uint64_t*)0x7fff001feeb8 = v6856;

    // 0x180faccea: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t638;
    *(uint8_t*)0x7fff001feec6 = t639;
    *(uint8_t*)0x7fff001feec5 = t640;
    *(uint8_t*)0x7fff001feec4 = t641;
    *(uint8_t*)0x7fff001feec3 = t642;
    *(uint8_t*)0x7fff001feec2 = t643;
    *(uint8_t*)0x7fff001feec1 = t644;
    *(uint64_t*)0x7fff001feec0 = v7041;

    // 0x180facd12: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t645;
    *(uint8_t*)0x7fff001feee6 = t646;
    *(uint8_t*)0x7fff001feee5 = t647;
    *(uint8_t*)0x7fff001feee4 = t648;
    *(uint8_t*)0x7fff001feee3 = t649;
    *(uint8_t*)0x7fff001feee2 = t650;
    *(uint8_t*)0x7fff001feee1 = t651;
    *(uint64_t*)0x7fff001feee0 = v7099;

    // 0x180facdaa: mov qword ptr [r12 + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t652;
    *(uint8_t*)0x7fff001fef0e = t653;
    *(uint8_t*)0x7fff001fef0d = t654;
    *(uint8_t*)0x7fff001fef0c = t655;
    *(uint8_t*)0x7fff001fef0b = t656;
    *(uint8_t*)0x7fff001fef0a = t657;
    *(uint8_t*)0x7fff001fef09 = t658;
    *(uint64_t*)0x7fff001fef08 = v7263;

    // 0x180facdce: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v7294;

    // 0x180facdf6: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7329;

    // 0x180face30: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t666;
    *(uint8_t*)0x7fff001fef66 = t667;
    *(uint8_t*)0x7fff001fef65 = t668;
    *(uint8_t*)0x7fff001fef64 = t669;
    *(uint8_t*)0x7fff001fef63 = t670;
    *(uint8_t*)0x7fff001fef62 = t671;
    *(uint8_t*)0x7fff001fef61 = t672;
    *(uint64_t*)0x7fff001fef60 = v7394;

    // 0x180face4a: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t673;
    *(uint8_t*)0x7fff001fefb6 = t674;
    *(uint8_t*)0x7fff001fefb5 = t675;
    *(uint8_t*)0x7fff001fefb4 = t676;
    *(uint8_t*)0x7fff001fefb3 = t677;
    *(uint8_t*)0x7fff001fefb2 = t678;
    *(uint8_t*)0x7fff001fefb1 = t679;
    *(uint64_t*)0x7fff001fefb0 = v7429;

    // 0x180face52: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t680;
    *(uint8_t*)0x7fff001fefbe = t681;
    *(uint8_t*)0x7fff001fefbd = t682;
    *(uint8_t*)0x7fff001fefbc = t683;
    *(uint8_t*)0x7fff001fefbb = t684;
    *(uint8_t*)0x7fff001fefba = t685;
    *(uint8_t*)0x7fff001fefb9 = t686;
    *(uint64_t*)0x7fff001fefb8 = v7147;

    // 0x180facefc: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t687;
    *(uint8_t*)0x7fff001fefde = t688;
    *(uint8_t*)0x7fff001fefdd = t689;
    *(uint8_t*)0x7fff001fefdc = t690;
    *(uint8_t*)0x7fff001fefdb = t691;
    *(uint8_t*)0x7fff001fefda = t692;
    *(uint8_t*)0x7fff001fefd9 = t693;
    *(uint64_t*)0x7fff001fefd8 = v7621;

    // 0x180facf0b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t694;
    *(uint8_t*)0x7fff001fefe6 = t695;
    *(uint8_t*)0x7fff001fefe5 = t696;
    *(uint8_t*)0x7fff001fefe4 = t697;
    *(uint8_t*)0x7fff001fefe3 = t698;
    *(uint8_t*)0x7fff001fefe2 = t699;
    *(uint8_t*)0x7fff001fefe1 = t700;
    *(uint64_t*)0x7fff001fefe0 = v7640;

    // 0x180facf21: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t701;
    *(uint8_t*)0x7fff001fefee = t702;
    *(uint8_t*)0x7fff001fefed = t703;
    *(uint8_t*)0x7fff001fefec = t704;
    *(uint8_t*)0x7fff001fefeb = t705;
    *(uint8_t*)0x7fff001fefea = t706;
    *(uint8_t*)0x7fff001fefe9 = t707;
    *(uint64_t*)0x7fff001fefe8 = v7665;

    // 0x180facf4f: mov qword ptr [r12 + 0x1b8], rax
    *(uint64_t*)0x7fff001feff8 = v7709;

    // 0x1803c6822: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x68;
    *(uint64_t*)0x7fff001fee38 = 0x1803c6827;

    // 0x1803c682f: call 0x180032812
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x68;
    *(uint64_t*)0x7fff001feff8 = 0x1803c6834;

    // 0x180032812: push r15
    *(uint8_t*)0x7fff001feff7 = t708;
    *(uint8_t*)0x7fff001feff6 = t709;
    *(uint8_t*)0x7fff001feff5 = t710;
    *(uint8_t*)0x7fff001feff4 = t711;
    *(uint8_t*)0x7fff001feff3 = t712;
    *(uint8_t*)0x7fff001feff2 = t713;
    *(uint8_t*)0x7fff001feff1 = t714;
    *(uint64_t*)0x7fff001feff0 = v7986;

    // 0x180032814: push r14
    *(uint8_t*)0x7fff001fefef = t715;
    *(uint8_t*)0x7fff001fefee = t716;
    *(uint8_t*)0x7fff001fefed = t717;
    *(uint8_t*)0x7fff001fefec = t718;
    *(uint8_t*)0x7fff001fefeb = t719;
    *(uint8_t*)0x7fff001fefea = t720;
    *(uint8_t*)0x7fff001fefe9 = t721;
    *(uint64_t*)0x7fff001fefe8 = v7990;

    // 0x180032816: push r13
    *(uint8_t*)0x7fff001fefe7 = t722;
    *(uint8_t*)0x7fff001fefe6 = t723;
    *(uint8_t*)0x7fff001fefe5 = t724;
    *(uint8_t*)0x7fff001fefe4 = t725;
    *(uint8_t*)0x7fff001fefe3 = t726;
    *(uint8_t*)0x7fff001fefe2 = t727;
    *(uint8_t*)0x7fff001fefe1 = t728;
    *(uint64_t*)0x7fff001fefe0 = v8010;

    // 0x180032818: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8000;

    // 0x18003281a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t729;
    *(uint8_t*)0x7fff001fefd6 = t730;
    *(uint8_t*)0x7fff001fefd5 = t731;
    *(uint8_t*)0x7fff001fefd4 = t732;
    *(uint8_t*)0x7fff001fefd3 = t733;
    *(uint8_t*)0x7fff001fefd2 = t734;
    *(uint8_t*)0x7fff001fefd1 = t735;
    *(uint64_t*)0x7fff001fefd0 = v8006;

    // 0x18003281b: push rdi
    *(uint8_t*)0x7fff001fefcf = t736;
    *(uint8_t*)0x7fff001fefce = t737;
    *(uint8_t*)0x7fff001fefcd = t738;
    *(uint8_t*)0x7fff001fefcc = t739;
    *(uint8_t*)0x7fff001fefcb = t740;
    *(uint8_t*)0x7fff001fefca = t741;
    *(uint8_t*)0x7fff001fefc9 = t742;
    *(uint64_t*)0x7fff001fefc8 = v7964;

    // 0x18003281c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t743;
    *(uint8_t*)0x7fff001fefc6 = t744;
    *(uint8_t*)0x7fff001fefc5 = t745;
    *(uint8_t*)0x7fff001fefc4 = t746;
    *(uint8_t*)0x7fff001fefc3 = t747;
    *(uint8_t*)0x7fff001fefc2 = t748;
    *(uint8_t*)0x7fff001fefc1 = t749;
    *(uint64_t*)0x7fff001fefc0 = v8020;

    // 0x18003281d: push rbx
    *(uint8_t*)0x7fff001fefbf = t750;
    *(uint8_t*)0x7fff001fefbe = t751;
    *(uint8_t*)0x7fff001fefbd = t752;
    *(uint8_t*)0x7fff001fefbc = t753;
    *(uint8_t*)0x7fff001fefbb = t754;
    *(uint8_t*)0x7fff001fefba = t755;
    *(uint8_t*)0x7fff001fefb9 = t756;
    *(uint64_t*)0x7fff001fefb8 = v7998;

    // 0x180032898: cmp rcx, r8
    *(bytes<0>*)<sym> = t757;

    // 0x1800328b8: cmp qword ptr [r9 + 0x18], rcx
    *(bytes<0>*)<sym> = t758;

    // 0x1800328fb: mov qword ptr [rsp + 0x20], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8215;

    // 0x180032909: call r10
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x3;
    *(uint8_t*)0x7fff001fef79 = 0x29;
    *(uint64_t*)0x7fff001fef78 = 0x18003290c;

    // 0x2c40a2f52f88f853: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t759;
    *(uint8_t*)0x43e57c6272dea98a = t759;

    // 0x2c40a2f52f88f855: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t760;
    *(uint8_t*)0x43e57c6272dea98a = t760;

    // 0x2c40a2f52f88f857: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t761;
    *(uint8_t*)0x43e57c6272dea98a = t761;

    // 0x2c40a2f52f88f859: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t762;
    *(uint8_t*)0x43e57c6272dea98a = t762;

    // 0x2c40a2f52f88f85b: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t763;
    *(uint8_t*)0x43e57c6272dea98a = t763;

    // 0x2c40a2f52f88f85d: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t764;
    *(uint8_t*)0x43e57c6272dea98a = t764;

    // 0x2c40a2f52f88f85f: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t765;
    *(uint8_t*)0x43e57c6272dea98a = t765;

    // 0x2c40a2f52f88f861: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t766;
    *(uint8_t*)0x43e57c6272dea98a = t766;

    // 0x2c40a2f52f88f863: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t767;
    *(uint8_t*)0x43e57c6272dea98a = t767;

    // 0x2c40a2f52f88f865: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t768;
    *(uint8_t*)0x43e57c6272dea98a = t768;

    // 0x2c40a2f52f88f867: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t769;
    *(uint8_t*)0x43e57c6272dea98a = t769;

    // 0x2c40a2f52f88f869: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t770;
    *(uint8_t*)0x43e57c6272dea98a = t770;

    // 0x2c40a2f52f88f86b: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t771;
    *(uint8_t*)0x43e57c6272dea98a = t771;

    // 0x2c40a2f52f88f86d: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t772;
    *(uint8_t*)0x43e57c6272dea98a = t772;

    // 0x2c40a2f52f88f86f: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t773;
    *(uint8_t*)0x43e57c6272dea98a = t773;

    // 0x2c40a2f52f88f871: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t774;
    *(uint8_t*)0x43e57c6272dea98a = t774;

    // 0x2c40a2f52f88f873: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t775;
    *(uint8_t*)0x43e57c6272dea98a = t775;

    // 0x2c40a2f52f88f875: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t776;
    *(uint8_t*)0x43e57c6272dea98a = t776;

    // 0x2c40a2f52f88f877: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t777;
    *(uint8_t*)0x43e57c6272dea98a = t777;

    // 0x2c40a2f52f88f879: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t778;
    *(uint8_t*)0x43e57c6272dea98a = t778;

    // 0x2c40a2f52f88f87b: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t779;
    *(uint8_t*)0x43e57c6272dea98a = t779;

    // 0x2c40a2f52f88f87d: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t780;
    *(uint8_t*)0x43e57c6272dea98a = t780;

    // 0x2c40a2f52f88f87f: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t781;
    *(uint8_t*)0x43e57c6272dea98a = t781;

    // 0x2c40a2f52f88f881: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t782;
    *(uint8_t*)0x43e57c6272dea98a = t782;

    // 0x2c40a2f52f88f883: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t783;
    *(uint8_t*)0x43e57c6272dea98a = t783;

    // 0x2c40a2f52f88f885: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t784;
    *(uint8_t*)0x43e57c6272dea98a = t784;

    // 0x2c40a2f52f88f887: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t785;
    *(uint8_t*)0x43e57c6272dea98a = t785;

    // 0x2c40a2f52f88f889: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t786;
    *(uint8_t*)0x43e57c6272dea98a = t786;

    // 0x2c40a2f52f88f88b: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t787;
    *(uint8_t*)0x43e57c6272dea98a = t787;

    // 0x2c40a2f52f88f88d: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t788;
    *(uint8_t*)0x43e57c6272dea98a = t788;

    // 0x2c40a2f52f88f88f: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t789;
    *(uint8_t*)0x43e57c6272dea98a = t789;

    // 0x2c40a2f52f88f891: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t790;
    *(uint8_t*)0x43e57c6272dea98a = t790;

    // 0x2c40a2f52f88f893: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t791;
    *(uint8_t*)0x43e57c6272dea98a = t791;

    // 0x2c40a2f52f88f895: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t792;
    *(uint8_t*)0x43e57c6272dea98a = t792;

    // 0x2c40a2f52f88f897: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t793;
    *(uint8_t*)0x43e57c6272dea98a = t793;

    // 0x2c40a2f52f88f899: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t794;
    *(uint8_t*)0x43e57c6272dea98a = t794;

    // 0x2c40a2f52f88f89b: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t795;
    *(uint8_t*)0x43e57c6272dea98a = t795;

    // 0x2c40a2f52f88f89d: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t796;
    *(uint8_t*)0x43e57c6272dea98a = t796;

    // 0x2c40a2f52f88f89f: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t797;
    *(uint8_t*)0x43e57c6272dea98a = t797;

    // 0x2c40a2f52f88f8a1: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t798;
    *(uint8_t*)0x43e57c6272dea98a = t798;

    // 0x2c40a2f52f88f8a3: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t799;
    *(uint8_t*)0x43e57c6272dea98a = t799;

    // 0x2c40a2f52f88f8a5: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t800;
    *(uint8_t*)0x43e57c6272dea98a = t800;

    // 0x2c40a2f52f88f8a7: add byte ptr [rax], al
    *(uint8_t*)0x43e57c6272dea98a = t801;
    *(uint8_t*)0x43e57c6272dea98a = t801;
```
