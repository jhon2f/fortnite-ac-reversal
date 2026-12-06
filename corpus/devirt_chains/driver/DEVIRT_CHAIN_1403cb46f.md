# Devirtualized pseudocode — chain driver_1403cb46f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cb46f` |
| seed | `0xa5513a37837e5afd` |
| insns_emulated | `4000` |
| expected_insns | `4178` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141921fd0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3359 |
| raw mem_writes | 3404 |
| stmts after lifting | 6763 |
| constant-only writes before fold | 5354 |
| constant-only writes after fold  | 5354 |
| byte-stores coalesced | 393 |
| stmts killed by DCE | 3981 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5ec5f0b8fb406e9e
   rdx = 0x1
   r12 = 0xffffff
   r13 = 0xa24cf638dc760b9
   rsp = 0x7fff001fea70
   rip = 0x141921fd3
```

## CSE common sub-expressions

```
    t1 = (v2809 * v2794)
    t2 = zext<?>(v2815)
    t3 = zext<?>(v2818)
    t4 = zext<?>(v2833)
    t5 = zext<?>(v2836)
    t6 = zext<?>(v2839)
    t7 = zext<?>(v2847)
    t8 = zext<?>(v2855)
    t9 = zext<?>(v2858)
   t10 = zext<?>(v2867)
   t11 = (v2875 >> 0x18)
   t12 = zext<?>(v2884)
   t13 = zext<?>(v2887)
   t14 = (v2895 >> 0x18)
   t15 = zext<?>(v2917)
   t16 = zext<?>(v2931)
   t17 = concat(0x0, (((~(v2957) & ~(v2961)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v2965)
   t19 = zext<?>(v2968)
   t20 = zext<?>(v2979)
   t21 = concat(0x0, ((v2996 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v3004)
   t23 = zext<?>(v3007)
   t24 = (v3015 << 0x18)
   t25 = (v2868 | v3017)
   t26 = (v2792 >> 0x30)
   t27 = (v3038 >> 0x30)
   t28 = concat(0x0, (((~(v3069) & ~(v3073)) == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, ((v3089 == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v3093)
   t31 = zext<?>(v3101)
   t32 = zext<?>(v3109)
   t33 = zext<?>(v3126)
   t34 = concat(0x0, ((v3124 == 0) ? 0x1 : 0x0))
   t35 = concat(0x0, ((v3143 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v3147)
   t37 = zext<?>(v3155)
   t38 = zext<?>(v3167)
   t39 = zext<?>(v3176)
   t40 = zext<?>(v3185)
   t41 = zext<?>(v3194)
   t42 = (v3195 << 0x30)
   t43 = (v3024 & v3209)
   t44 = (v3211 | v3202)
   t45 = (v3521 ^ v3519)
   t46 = (v3523 * v3519)
   t47 = (v3534 >> 0x3c)
   t48 = (v3543 >> 0x20)
   t49 = (v3545 >> (zext<64>(extract<7:0>(v3536)) & 0x3f))
   t50 = (v3561 ^ v3559)
   t51 = (v3563 * v3559)
   t52 = (v3574 >> 0x3c)
   t53 = (v3583 >> 0x20)
   t54 = (v3585 >> (zext<64>(extract<7:0>(v3576)) & 0x3f))
   t55 = (v3552 ^ v3530)
   t56 = (v3599 * v3519)
   t57 = (v3592 ^ v3570)
   t58 = (v3610 * v3559)
   t59 = (v3621 - v3218)
   t60 = (v3617 ^ v3606)
   t61 = concat(0x0, ((v3709 == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, ((v3709 == 0) ? 0x1 : 0x0))
   t63 = (v3897 ^ v3884)
   t64 = (v3899 * v3884)
   t65 = (v3910 >> 0x3c)
   t66 = (v3919 >> 0x20)
   t67 = (v3921 >> (zext<64>(extract<7:0>(v3912)) & 0x3f))
   t68 = (v3928 ^ v3906)
   t69 = (v3935 * v3884)
   t70 = (v3942 ^ v3685)
   t71 = (v3964 ^ v3957)
   t72 = concat(0x0, ((v3978 == 0) ? 0x1 : 0x0))
   t73 = (v3517 ^ v3993)
   t74 = (v3995 * v3993)
   t75 = (v4006 >> 0x3c)
   t76 = (v4015 >> 0x20)
   t77 = (v4017 >> (zext<64>(extract<7:0>(v4008)) & 0x3f))
   t78 = (v4024 ^ v4002)
   t79 = (v4031 * v3993)
   t80 = (v4038 ^ v3685)
   t81 = (v4049 ^ v4042)
   t82 = concat(0x0, ((v4063 == 0) ? 0x1 : 0x0))
   t83 = (v4416 ^ v4414)
   t84 = (v4420 * v4414)
   t85 = (v4431 >> 0x3c)
   t86 = (v4440 >> 0x20)
   t87 = (v4442 >> (zext<64>(extract<7:0>(v4433)) & 0x3f))
   t88 = (v4458 ^ v4456)
   t89 = (v4462 * v4456)
   t90 = (v4473 >> 0x3c)
   t91 = (v4482 >> 0x20)
   t92 = (v4484 >> (zext<64>(extract<7:0>(v4475)) & 0x3f))
   t93 = (v4449 ^ v4427)
   t94 = (v4498 * v4414)
   t95 = (v4491 ^ v4469)
   t96 = (v4509 * v4456)
   t97 = (v4516 ^ v4505)
   t98 = (v4527 ^ v4520)
   t99 = (v4538 ^ v4536)
  t100 = (v4553 * v4536)
  t101 = (v4564 >> 0x3c)
  t102 = (v4573 >> 0x20)
  t103 = (v4575 >> (zext<64>(extract<7:0>(v4566)) & 0x3f))
  t104 = (v4582 ^ v4560)
  t105 = (v4589 * v4536)
  t106 = (v4596 ^ v4505)
  t107 = (v4620 ^ v4613)
  t108 = (v4622 | v4529)
  t109 = concat(extract<63:8>(v4529), ((v4698 == 1) ? 0x1 : 0x0))
  t110 = (v4704 ^ v4702)
  t111 = (v4706 * v4702)
  t112 = (v4717 >> 0x3c)
  t113 = (v4726 >> 0x20)
  t114 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
  t115 = (v4735 ^ v4713)
  t116 = (v4742 * v4702)
  t117 = concat(extract<63:8>(v4529), 0x0)
  t118 = (v4749 ^ v4600)
  t119 = concat(0x0, ((v4775 == 1) ? 0x1 : 0x0))
  t120 = (v3991 | v3724)
  t121 = (v4808 | v4801)
  t122 = (v4810 | v4819)
  t123 = (v4857 | v4875)
  t124 = (v4900 * v4893)
  t125 = (v4906 + v4902)
  t126 = (v4908 * 0x600000000400)
  t127 = zext<?>(v4937)
  t128 = zext<?>(v4942)
  t129 = (v4950 >> 0x18)
  t130 = concat(0x0, (((~(v4981) & ~(v4985)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v4989)
  t132 = zext<?>(v5000)
  t133 = (v5001 << 0x18)
  t134 = (v5005 | v4943)
  t135 = zext<?>(v5019)
  t136 = (v5027 >> 0x30)
  t137 = zext<?>(v5036)
  t138 = concat(0x0, (((~(v5054) & ~(v5058)) == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((v5074 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5078)
  t141 = zext<?>(v5086)
  t142 = zext<?>(v5094)
  t143 = (v5095 << 0x30)
  t144 = (v5012 & v5110)
  t145 = (v5112 | v5103)
  t146 = (v5137 - v5119)
  t147 = zext<?>(v5266)
  t148 = concat(extract<63:8>(v5306), 0x0)
  t149 = concat(extract<63:8>(v5037), 0x1)
  t150 = zext<?>(v5509)
  t151 = zext<?>(v5526)
  t152 = concat(extract<63:8>(v5527), (extract<7:0>((0x4 + v5510)) - 0x1))
  t153 = concat(extract<63:8>(v5527), ((extract<7:0>((0x4 + v5510)) - 0x1) - 0x3))
  t154 = zext<?>(v5547)
  t155 = concat(extract<63:8>(v5527), (((extract<7:0>((0x4 + v5510)) - 0x1) - 0x3) << 0x3))
  t156 = concat(extract<63:8>(v5527), ((((extract<7:0>((0x4 + v5510)) - 0x1) - 0x3) << 0x3) | 0x7))
  t157 = concat(extract<63:8>(v5529), (extract<7:0>((0x4 + v5510)) & 0x7))
  t158 = concat(extract<63:8>(v5548), (((extract<7:0>((0x4 + v5510)) - 0x1) - 0x3) & 0x7))
  t159 = concat(0xffffff, ((v5580 == 1) ? 0x1 : 0x0))
  t160 = concat(extract<63:8>(v5510), 0x0)
  t161 = concat(extract<63:8>(v5510), ((v5580 == 1) ? 0x1 : 0x0))
  t162 = concat(0xffffff, (((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0))
  t163 = concat(0x0, (((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0))
  t164 = concat(extract<63:8>(v5510), (((v5580 == 1) ? 0x1 : 0x0) - (((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0)))
  t165 = concat(extract<63:8>(v5510), ((((v5580 == 1) ? 0x1 : 0x0) - (((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0)) << 0x6))
  t166 = concat(extract<63:8>(v5527), (((((extract<7:0>((0x4 + v5510)) - 0x1) - 0x3) << 0x3) | 0x7) & 0x3f))
  t167 = concat(extract<63:8>(v5527), ((((((extract<7:0>((0x4 + v5510)) - 0x1) - 0x3) << 0x3) | 0x7) & 0x3f) | ((((v5580 == 1) ? 0x1 : 0x0) - (((~(v5614) & ~(v5618)) == 1) ? 0x1 : 0x0)) << 0x6)))
  t168 = zext<?>(v10049)
  t169 = concat(extract<63:8>(v10050), extract<7:0>((v10031 + v10040)))
  t170 = concat(extract<63:8>(v10052), (extract<7:0>((v10031 + v10040)) & 0x7))
  t171 = zext<?>(v10071)
  t172 = concat(extract<63:8>(v10072), 0x0)
  t173 = zext<?>(v10090)
  t174 = concat(0x0, (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0))
  t175 = concat(extract<63:8>(v10050), (extract<7:0>((v10031 + v10040)) & 0x7))
  t176 = concat(extract<63:8>(v10091), (extract<7:0>((v10083 + v10074)) + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)))
  t177 = zext<?>(v10144)
  t178 = zext<?>(v10163)
  t179 = concat(extract<63:8>(v10091), ((extract<7:0>((v10083 + v10074)) + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) << 0x3))
  t180 = concat(extract<63:8>(v10091), (((extract<7:0>((v10083 + v10074)) + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v10031 + v10040)) & 0x7)))
  t181 = concat(extract<63:8>(v10145), ((extract<7:0>((v10083 + v10074)) + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) & 0x7))
  t182 = concat(extract<63:8>(v10164), ((extract<7:0>((v10083 + v10074)) + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) & 0x7))
  t183 = concat(extract<63:8>(v10050), (((~(v10217) & ~(v10221)) == 1) ? 0x1 : 0x0))
  t184 = concat(0x8c536, (0xdd + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)))
  t185 = concat(0x8c536, ((v10238 == 1) ? 0x1 : 0x0))
  t186 = concat(0x8c536, (((v10238 == 1) ? 0x1 : 0x0) & (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)))
  t187 = concat(0x8c536, ((((v10238 == 1) ? 0x1 : 0x0) & (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) | (((~(v10217) & ~(v10221)) == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v10145), 0x0)
  t189 = concat(extract<63:8>(v10164), 0x1)
  t190 = concat(extract<63:8>(v10164), 0x0)
  t191 = concat(0x4629b6, (0x3 + ((((v10238 == 1) ? 0x1 : 0x0) & (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) | (((~(v10217) & ~(v10221)) == 1) ? 0x1 : 0x0))))
  t192 = concat(0x4629b6, ((0x3 + ((((v10238 == 1) ? 0x1 : 0x0) & (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) | (((~(v10217) & ~(v10221)) == 1) ? 0x1 : 0x0))) << 0x6))
  t193 = concat(extract<63:8>(v10091), ((((extract<7:0>((v10083 + v10074)) + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v10031 + v10040)) & 0x7)) & 0x3f))
  t194 = concat(extract<63:8>(v10091), (((((extract<7:0>((v10083 + v10074)) + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v10031 + v10040)) & 0x7)) & 0x3f) | ((0x3 + ((((v10238 == 1) ? 0x1 : 0x0) & (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) | (((~(v10217) & ~(v10221)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t195 = (v11316 | v3973)
  t196 = zext<?>(v11330)
  t197 = concat(0x0, ((v11323 == 1) ? 0x1 : 0x0))
  t198 = (v11344 ^ v11342)
  t199 = (v11346 * v11342)
  t200 = (v11357 >> 0x3c)
  t201 = (v11366 >> 0x20)
  t202 = (v11368 >> (zext<64>(extract<7:0>(v11359)) & 0x3f))
  t203 = zext<?>(v11384)
  t204 = (v11375 ^ v11353)
  t205 = (v11403 * v11342)
  t206 = (v11410 ^ v3685)
  t207 = (v11442 + v11434)
  t208 = (v11444 * v11385)
  t209 = (v11535 - v11498)
  t210 = (v11551 - v11498)
  t211 = (v11553 - v11547)
  t212 = (v11609 + v11561)
  t213 = (v11652 - v11498)
  t214 = (v11654 - v11547)
  t215 = (v11678 + v11670)
  t216 = (v11498 + v11688)
  t217 = (v11690 + v11692)
  t218 = (v11692 + v11498)
  t219 = (v11706 + v11702)
  t220 = (v11724 ^ v11722)
  t221 = (v11726 * v11722)
  t222 = (v11737 >> 0x3c)
  t223 = (v11746 >> 0x20)
  t224 = zext<?>(v11755)
  t225 = (v11748 >> (zext<64>(extract<7:0>(v11739)) & 0x3f))
  t226 = (v11765 - v11714)
  t227 = (v11758 ^ v11733)
  t228 = (v11775 * v11722)
  t229 = (v11782 ^ v4505)
  t230 = (v11786 - v11498)
  t231 = (v11793 - v11547)
  t232 = (v11694 + v11702)
  t233 = (v11809 - v11702)
  t234 = (v11855 + v11847)
  t235 = (v11952 - v11946)
  t236 = (v11909 - v11946)
  t237 = (v12031 * v12033)
  t238 = (v12039 * v12035)
  t239 = (v12045 * v12035)
  t240 = (v12041 + v12033)
  t241 = (v12059 - v12033)
  t242 = (v12080 + v12061)
  t243 = (v12051 + v12096)
  t244 = (v12047 - v12096)
  t245 = (v12154 + v12100)
  t246 = (v12188 * v5267)
  t247 = (v12196 + v5293)
  t248 = (v12208 - v12200)
  t249 = (v12225 + v12200)
  t250 = (v12270 * v12250)
  t251 = (v12282 * v12029)
  t252 = (v12262 + v12290)
  t253 = -(v12290)
  t254 = (v12330 + v12294)
  t255 = zext<?>(v12355)
  t256 = zext<?>(v12364)
  t257 = zext<?>(v12375)
  t258 = zext<?>(v12383)
  t259 = zext<?>(v12394)
  t260 = zext<?>(v12432)
  t261 = zext<?>(v12440)
  t262 = zext<?>(v12458)
  t263 = zext<?>(v12475)
  t264 = (v12476 << 0x18)
  t265 = (v12441 | v12484)
  t266 = (v12491 & v12507)
  t267 = (v12523 * v12516)
  t268 = (v12580 * v12516)
  t269 = concat(extract<63:8>(v12029), 0x0)
  t270 = zext<?>(v22231)
  t271 = zext<?>(v22240)
  t272 = zext<?>(v22248)
  t273 = zext<?>(v22259)
  t274 = zext<?>(v22293)
  t275 = zext<?>(v22308)
  t276 = concat(extract<63:8>(v22294), 0x0)
  t277 = concat(extract<63:8>(v22294), 0x1)
  t278 = zext<?>(v23110)
  t279 = zext<?>(v23129)
  t280 = (v23138 << 0x18)
  t281 = (v22309 | v23140)
  t282 = concat(0x0, (((~(v23163) & ~(v23167)) == 1) ? 0x1 : 0x0))
  t283 = concat(0x0, (extract<15:0>(v23169) - zext<?>(v23190)))
  t284 = zext<?>(v23215)
  t285 = (v23216 << 0x30)
  t286 = (v23147 & v23225)
  t287 = (v23227 | v23218)
  t288 = (v23241 * v23234)
  t289 = (v23243 + v23247)
  t290 = (v23279 * v11385)
  t291 = (v23302 - v23287)
  t292 = (v23326 - v23287)
  t293 = (v23334 + v23287)
  t294 = (v23342 - v23316)
  t295 = (v23350 + v23316)
  t296 = (v23455 * v23457)
  t297 = (v23463 | v23291)
  t298 = (v23465 * v23457)
  t299 = (v23478 * v23476)
  t300 = (v23482 + v23459)
  t301 = (v23480 * v23453)
  t302 = (v23498 * v23457)
  t303 = (v23457 * v23476)
  t304 = (v23500 + v23519)
  t305 = (v23527 + v23494)
  t306 = (v23504 + v23494)
  t307 = (v23884 * v23892)
  t308 = (v23866 - v23894)
  t309 = (v23914 + v23906)
  t310 = (v23916 + v23926)
  t311 = (v24014 - v23510)
  t312 = (v24024 + v24016)
  t313 = extract<63:56>(v2048)
  t314 = extract<55:48>(v2048)
  t315 = extract<47:40>(v2048)
  t316 = extract<39:32>(v2048)
  t317 = extract<31:24>(v2048)
  t318 = extract<23:16>(v2048)
  t319 = extract<15:8>(v2048)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2054)
  t328 = extract<55:48>(v2054)
  t329 = extract<47:40>(v2054)
  t330 = extract<39:32>(v2054)
  t331 = extract<31:24>(v2054)
  t332 = extract<23:16>(v2054)
  t333 = extract<15:8>(v2054)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2056)
  t342 = extract<55:48>(v2056)
  t343 = extract<47:40>(v2056)
  t344 = extract<39:32>(v2056)
  t345 = extract<31:24>(v2056)
  t346 = extract<23:16>(v2056)
  t347 = extract<15:8>(v2056)
  t348 = extract<63:56>(v2051)
  t349 = extract<55:48>(v2051)
  t350 = extract<47:40>(v2051)
  t351 = extract<39:32>(v2051)
  t352 = extract<31:24>(v2051)
  t353 = extract<23:16>(v2051)
  t354 = extract<15:8>(v2051)
  t355 = extract<63:56>(v2053)
  t356 = extract<55:48>(v2053)
  t357 = extract<47:40>(v2053)
  t358 = extract<39:32>(v2053)
  t359 = extract<31:24>(v2053)
  t360 = extract<23:16>(v2053)
  t361 = extract<15:8>(v2053)
  t362 = extract<63:56>(v2055)
  t363 = extract<55:48>(v2055)
  t364 = extract<47:40>(v2055)
  t365 = extract<39:32>(v2055)
  t366 = extract<31:24>(v2055)
  t367 = extract<23:16>(v2055)
  t368 = extract<15:8>(v2055)
  t369 = extract<63:56>(v2057)
  t370 = extract<55:48>(v2057)
  t371 = extract<47:40>(v2057)
  t372 = extract<39:32>(v2057)
  t373 = extract<31:24>(v2057)
  t374 = extract<23:16>(v2057)
  t375 = extract<15:8>(v2057)
  t376 = extract<63:56>(v2403)
  t377 = extract<55:48>(v2403)
  t378 = extract<47:40>(v2403)
  t379 = extract<39:32>(v2403)
  t380 = extract<31:24>(v2403)
  t381 = extract<23:16>(v2403)
  t382 = extract<15:8>(v2403)
  t383 = extract<63:56>(v2059)
  t384 = extract<55:48>(v2059)
  t385 = extract<47:40>(v2059)
  t386 = extract<39:32>(v2059)
  t387 = extract<31:24>(v2059)
  t388 = extract<23:16>(v2059)
  t389 = extract<15:8>(v2059)
  t390 = extract<63:56>(v2049)
  t391 = extract<55:48>(v2049)
  t392 = extract<47:40>(v2049)
  t393 = extract<39:32>(v2049)
  t394 = extract<31:24>(v2049)
  t395 = extract<23:16>(v2049)
  t396 = extract<15:8>(v2049)
  t397 = extract<63:56>(v2794)
  t398 = extract<55:48>(v2794)
  t399 = extract<47:40>(v2794)
  t400 = extract<39:32>(v2794)
  t401 = extract<31:24>(v2794)
  t402 = extract<23:16>(v2794)
  t403 = extract<15:8>(v2794)
  t404 = extract<31:0>(v2811)
  t405 = (v2815 & 0xffffff)
  t406 = extract<31:24>(v2818)
  t407 = extract<23:16>(v2818)
  t408 = extract<15:8>(v2818)
  t409 = extract<7:0>(v2818)
  t410 = extract<31:0>((v2811 + v2792))
  t411 = extract<31:0>(v2792)
  t412 = (v2836 & 0xffffff)
  t413 = (v2833 & 0xffffff)
  t414 = (v2855 + 0xffffffdc)
  t415 = (v2858 & 0xffffff)
  t416 = extract<31:0>(v2877)
  t417 = (v2884 & 0xffffff)
  t418 = extract<63:56>(v2811)
  t419 = extract<55:48>(v2811)
  t420 = extract<47:40>(v2811)
  t421 = extract<39:32>(v2811)
  t422 = extract<31:24>(v2811)
  t423 = extract<23:16>(v2811)
  t424 = extract<15:8>(v2811)
  t425 = extract<31:0>(v2910)
  t426 = extract<63:56>(v2910)
  t427 = extract<55:48>(v2910)
  t428 = extract<47:40>(v2910)
  t429 = extract<39:32>(v2910)
  t430 = extract<31:24>(v2910)
  t431 = extract<23:16>(v2910)
  t432 = extract<15:8>(v2910)
  t433 = (v2917 & 0xffffff)
  t434 = extract<31:24>(v2931)
  t435 = extract<23:16>(v2931)
  t436 = extract<15:8>(v2931)
  t437 = extract<7:0>(v2931)
  t438 = (v2839 - v2847)
  t439 = extract<31:0>((v2963 + v2910))
  t440 = (extract<31:0>(v2877) + v2965)
  t441 = (v2968 & 0xffffff)
  t442 = (v2867 - 0xffffdc)
  t443 = extract<31:0>((v3002 + v2969))
  t444 = (v3004 - 0x1)
  t445 = extract<63:56>(v3040)
  t446 = extract<55:48>(v3040)
  t447 = extract<47:40>(v3040)
  t448 = extract<39:32>(v3040)
  t449 = extract<31:24>(v3040)
  t450 = extract<23:16>(v3040)
  t451 = extract<15:8>(v3040)
  t452 = (v2887 - v2979)
  t453 = (v2965 & 0xffffff)
  t454 = (extract<31:0>(v3091) & extract<31:0>(v2963))
  t455 = (v3093 | extract<31:0>(v3075))
  t456 = ~(v3007)
  t457 = (v3109 & 0xffffff)
  t458 = (v3126 & 0xffffff)
  t459 = (extract<31:0>(v3145) & extract<31:0>(v3002))
  t460 = (v3147 | extract<31:0>(v3129))
  t461 = (extract<31:0>(v3031) + extract<31:0>(v3047))
  t462 = (v3167 + v3101)
  t463 = (v3176 + v3155)
  t464 = (v3185 - 0x1)
  t465 = extract<63:56>(v3218)
  t466 = extract<55:48>(v3218)
  t467 = extract<47:40>(v3218)
  t468 = extract<39:32>(v3218)
  t469 = extract<31:24>(v3218)
  t470 = extract<23:16>(v3218)
  t471 = extract<15:8>(v3218)
  t472 = extract<63:56>(v3631)
  t473 = extract<55:48>(v3631)
  t474 = extract<47:40>(v3631)
  t475 = extract<39:32>(v3631)
  t476 = extract<31:24>(v3631)
  t477 = extract<23:16>(v3631)
  t478 = extract<15:8>(v3631)
  t479 = (v3678 - v3687)
  t480 = extract<63:56>(v3517)
  t481 = extract<55:48>(v3517)
  t482 = extract<47:40>(v3517)
  t483 = extract<39:32>(v3517)
  t484 = extract<31:24>(v3517)
  t485 = extract<23:16>(v3517)
  t486 = extract<15:8>(v3517)
  t487 = extract<63:56>(v3685)
  t488 = extract<55:48>(v3685)
  t489 = extract<47:40>(v3685)
  t490 = extract<39:32>(v3685)
  t491 = extract<31:24>(v3685)
  t492 = extract<23:16>(v3685)
  t493 = extract<15:8>(v3685)
  t494 = extract<63:56>(v3973)
  t495 = extract<55:48>(v3973)
  t496 = extract<47:40>(v3973)
  t497 = extract<39:32>(v3973)
  t498 = extract<31:24>(v3973)
  t499 = extract<23:16>(v3973)
  t500 = extract<15:8>(v3973)
  t501 = extract<63:56>(v4058)
  t502 = extract<55:48>(v4058)
  t503 = extract<47:40>(v4058)
  t504 = extract<39:32>(v4058)
  t505 = extract<31:24>(v4058)
  t506 = extract<23:16>(v4058)
  t507 = extract<15:8>(v4058)
  t508 = extract<63:56>(v4460)
  t509 = extract<55:48>(v4460)
  t510 = extract<47:40>(v4460)
  t511 = extract<39:32>(v4460)
  t512 = extract<31:24>(v4460)
  t513 = extract<23:16>(v4460)
  t514 = extract<15:8>(v4460)
  t515 = extract<63:56>(v4505)
  t516 = extract<55:48>(v4505)
  t517 = extract<47:40>(v4505)
  t518 = extract<39:32>(v4505)
  t519 = extract<31:24>(v4505)
  t520 = extract<23:16>(v4505)
  t521 = extract<15:8>(v4505)
  t522 = (v4760 - v4767)
  t523 = extract<63:56>(v4857)
  t524 = extract<55:48>(v4857)
  t525 = extract<47:40>(v4857)
  t526 = extract<39:32>(v4857)
  t527 = extract<31:24>(v4857)
  t528 = extract<23:16>(v4857)
  t529 = extract<15:8>(v4857)
  t530 = extract<63:56>(v4918)
  t531 = extract<55:48>(v4918)
  t532 = extract<47:40>(v4918)
  t533 = extract<39:32>(v4918)
  t534 = extract<31:24>(v4918)
  t535 = extract<23:16>(v4918)
  t536 = extract<15:8>(v4918)
  t537 = extract<31:0>((v4933 + v4935))
  t538 = (v4937 & 0xffffff)
  t539 = extract<63:56>(v4933)
  t540 = extract<55:48>(v4933)
  t541 = extract<47:40>(v4933)
  t542 = extract<39:32>(v4933)
  t543 = extract<31:24>(v4933)
  t544 = extract<23:16>(v4933)
  t545 = extract<15:8>(v4933)
  t546 = (v2818 - v4942)
  t547 = (extract<31:0>(v4965) + extract<31:0>(v4987))
  t548 = extract<31:0>((v4990 + v4998))
  t549 = (v5000 & 0xffffff)
  t550 = (extract<31:0>(v5029) + extract<31:0>(v3040))
  t551 = (v2931 - v5019)
  t552 = (v4989 & 0xffffff)
  t553 = (extract<31:0>(v5076) & extract<31:0>(v4987))
  t554 = (v5078 | extract<31:0>(v5060))
  t555 = (v5086 + v5036)
  t556 = extract<63:56>(v5119)
  t557 = extract<55:48>(v5119)
  t558 = extract<47:40>(v5119)
  t559 = extract<39:32>(v5119)
  t560 = extract<31:24>(v5119)
  t561 = extract<23:16>(v5119)
  t562 = extract<15:8>(v5119)
  t563 = extract<63:56>(v5147)
  t564 = extract<55:48>(v5147)
  t565 = extract<47:40>(v5147)
  t566 = extract<39:32>(v5147)
  t567 = extract<31:24>(v5147)
  t568 = extract<23:16>(v5147)
  t569 = extract<15:8>(v5147)
  t570 = extract<63:56>(v5175)
  t571 = extract<55:48>(v5175)
  t572 = extract<47:40>(v5175)
  t573 = extract<39:32>(v5175)
  t574 = extract<31:24>(v5175)
  t575 = extract<23:16>(v5175)
  t576 = extract<15:8>(v5175)
  t577 = extract<63:56>(v5188)
  t578 = extract<55:48>(v5188)
  t579 = extract<47:40>(v5188)
  t580 = extract<39:32>(v5188)
  t581 = extract<31:24>(v5188)
  t582 = extract<23:16>(v5188)
  t583 = extract<15:8>(v5188)
  t584 = extract<63:56>(v5227)
  t585 = extract<55:48>(v5227)
  t586 = extract<47:40>(v5227)
  t587 = extract<39:32>(v5227)
  t588 = extract<31:24>(v5227)
  t589 = extract<23:16>(v5227)
  t590 = extract<15:8>(v5227)
  t591 = extract<63:56>(v5240)
  t592 = extract<55:48>(v5240)
  t593 = extract<47:40>(v5240)
  t594 = extract<39:32>(v5240)
  t595 = extract<31:24>(v5240)
  t596 = extract<23:16>(v5240)
  t597 = extract<15:8>(v5240)
  t598 = extract<31:0>(v2057)
  t599 = extract<63:56>(v5267)
  t600 = extract<55:48>(v5267)
  t601 = extract<47:40>(v5267)
  t602 = extract<39:32>(v5267)
  t603 = extract<63:56>(v5293)
  t604 = extract<55:48>(v5293)
  t605 = extract<47:40>(v5293)
  t606 = extract<39:32>(v5293)
  t607 = extract<31:24>(v5293)
  t608 = extract<23:16>(v5293)
  t609 = extract<15:8>(v5293)
  t610 = extract<63:56>(v5306)
  t611 = extract<55:48>(v5306)
  t612 = extract<47:40>(v5306)
  t613 = extract<39:32>(v5306)
  t614 = extract<31:24>(v5306)
  t615 = extract<23:16>(v5306)
  t616 = extract<15:8>(v5306)
  t617 = extract<31:0>(v5481)
  t618 = extract<31:0>((0x4 + v5510))
  t619 = extract<31:0>(v5539)
  t620 = ((extract<7:0>((0x4 + v5510)) & 0x7) - 0x3)
  t621 = ((((extract<7:0>((0x4 + v5510)) - 0x1) - 0x3) & 0x7) - (extract<7:0>((0x4 + v5510)) & 0x7))
  t622 = extract<31:0>((v10031 + v10040))
  t623 = extract<31:0>(v10040)
  t624 = extract<31:0>((v10083 + v10074))
  t625 = -((extract<7:0>((v10031 + v10040)) & 0x7))
  t626 = extract<31:0>(v10136)
  t627 = extract<31:0>(v10155)
  t628 = -(((extract<7:0>((v10083 + v10074)) + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) & 0x7))
  t629 = ((0xdd + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) & 0x7)
  t630 = (((((extract<7:0>((v10083 + v10074)) + (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>((v10031 + v10040)) & 0x7)) & 0x3f) | ((0x3 + ((((v10238 == 1) ? 0x1 : 0x0) & (((~(v10111) & ~(v10115)) == 1) ? 0x1 : 0x0)) | (((~(v10217) & ~(v10221)) == 1) ? 0x1 : 0x0))) << 0x6))
  t631 = zext<?>(v11329)
  t632 = extract<31:24>(v11330)
  t633 = extract<23:16>(v11330)
  t634 = extract<15:8>(v11330)
  t635 = (extract<31:0>(v11382) & extract<31:0>(v11340))
  t636 = extract<63:56>(v11385)
  t637 = extract<55:48>(v11385)
  t638 = extract<47:40>(v11385)
  t639 = extract<39:32>(v11385)
  t640 = extract<31:24>(v11384)
  t641 = extract<23:16>(v11384)
  t642 = extract<15:8>(v11384)
  t643 = extract<63:56>(v11414)
  t644 = extract<55:48>(v11414)
  t645 = extract<47:40>(v11414)
  t646 = extract<39:32>(v11414)
  t647 = extract<31:24>(v11414)
  t648 = extract<23:16>(v11414)
  t649 = extract<15:8>(v11414)
  t650 = extract<31:0>(v11739)
  t651 = extract<63:56>(v11871)
  t652 = extract<55:48>(v11871)
  t653 = extract<47:40>(v11871)
  t654 = extract<39:32>(v11871)
  t655 = extract<31:24>(v11871)
  t656 = extract<23:16>(v11871)
  t657 = extract<15:8>(v11871)
  t658 = extract<63:56>(v12010)
  t659 = extract<55:48>(v12010)
  t660 = extract<47:40>(v12010)
  t661 = extract<39:32>(v12010)
  t662 = extract<31:24>(v12010)
  t663 = extract<23:16>(v12010)
  t664 = extract<15:8>(v12010)
  t665 = extract<63:56>(v12158)
  t666 = extract<55:48>(v12158)
  t667 = extract<47:40>(v12158)
  t668 = extract<39:32>(v12158)
  t669 = extract<31:24>(v12158)
  t670 = extract<23:16>(v12158)
  t671 = extract<15:8>(v12158)
  t672 = extract<63:56>(v12229)
  t673 = extract<55:48>(v12229)
  t674 = extract<47:40>(v12229)
  t675 = extract<39:32>(v12229)
  t676 = extract<31:24>(v12229)
  t677 = extract<23:16>(v12229)
  t678 = extract<15:8>(v12229)
  t679 = extract<63:56>(v12334)
  t680 = extract<55:48>(v12334)
  t681 = extract<47:40>(v12334)
  t682 = extract<39:32>(v12334)
  t683 = extract<31:24>(v12334)
  t684 = extract<23:16>(v12334)
  t685 = extract<15:8>(v12334)
  t686 = (0x9b6e9 + v11330)
  t687 = (v12355 + 0x6200000)
  t688 = (0xa9b6e9 & v11330)
  t689 = (v12375 + v12375)
  t690 = (v12364 - v12383)
  t691 = (v12364 & 0xffffff)
  t692 = (v12394 & 0xffffff)
  t693 = (v12432 - v11330)
  t694 = (0x46 + zext<?>(v12450))
  t695 = (v12432 - v12440)
  t696 = (v12458 - zext<?>(v12469))
  t697 = extract<63:56>(v12525)
  t698 = extract<55:48>(v12525)
  t699 = extract<47:40>(v12525)
  t700 = extract<39:32>(v12525)
  t701 = extract<31:24>(v12525)
  t702 = extract<23:16>(v12525)
  t703 = extract<15:8>(v12525)
  t704 = extract<63:56>(v12582)
  t705 = extract<55:48>(v12582)
  t706 = extract<47:40>(v12582)
  t707 = extract<39:32>(v12582)
  t708 = extract<31:24>(v12582)
  t709 = extract<23:16>(v12582)
  t710 = extract<15:8>(v12582)
  t711 = (0xbdf59eec + v11330)
  t712 = (0xdf59eec & v11330)
  t713 = (v22240 + v22240)
  t714 = (v22231 - v22248)
  t715 = (v22231 & 0xffffff)
  t716 = extract<31:24>(v22293)
  t717 = extract<23:16>(v22293)
  t718 = extract<15:8>(v22293)
  t719 = (v22259 & 0xffffff)
  t720 = (v22293 - 0xf59eec)
  t721 = (0xbd + zext<?>(v23100))
  t722 = (v22293 - v22308)
  t723 = (v23110 - zext<?>(v23121))
  t724 = (0xbd - v23110)
  t725 = (v23110 - v23129)
  t726 = (extract<15:0>(v23169) - zext<?>(v23190))
  t727 = zext<?>(v23214)
  t728 = extract<63:56>(v23579)
  t729 = extract<55:48>(v23579)
  t730 = extract<47:40>(v23579)
  t731 = extract<39:32>(v23579)
  t732 = extract<31:24>(v23579)
  t733 = extract<23:16>(v23579)
  t734 = extract<15:8>(v23579)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427b572c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14191e31e: mov rbp, rsp
    rbp = v2770;

    // 0x14191e321: sub rsp, 0x3c0
    rsp = 0x7fff001fea70;

    // 0x14191e328: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14191e32d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14191e34c: imul rsi, rcx
    rsi = t1;

    // 0x14191e350: mov ecx, esi
    rcx = t2;

    // 0x14191e352: and ecx, r9d
    rcx = t3;

    // 0x14191e35b: lea edx, [rsi + rax]
    rdx = t4;

    // 0x14191e35e: mov ebx, eax
    rbx = t5;

    // 0x14191e360: and ebx, r9d
    rbx = t6;

    // 0x14191e363: and edx, r9d
    rdx = t7;

    // 0x14191e366: lea r14d, [rsi + rax]
    r14 = t8;

    // 0x14191e36a: add r14d, -0x24
    r14 = t9;

    // 0x14191e36e: and r14d, r9d
    r14 = t10;

    // 0x14191e371: mov rcx, rax
    rcx = v2792;

    // 0x14191e374: shr rcx, 0x18
    rcx = t11;

    // 0x14191e378: mov edi, ecx
    rdi = t12;

    // 0x14191e37a: and edi, r9d
    rdi = t13;

    // 0x14191e37d: mov r8, rsi
    r8 = v2811;

    // 0x14191e380: mov r11, rsi
    r11 = v2811;

    // 0x14191e38a: shr r8, 0x18
    r8 = t14;

    // 0x14191e38e: mov esi, r8d
    rsi = t15;

    // 0x14191e398: and esi, r9d
    rsi = t16;

    // 0x14191e3ab: seta sil
    rsi = t17;

    // 0x14191e3af: lea ebx, [rsi + r8]
    rbx = t18;

    // 0x14191e3b3: add ecx, ebx
    rcx = t19;

    // 0x14191e3b5: mov r9d, ecx
    r9 = t19;

    // 0x14191e3b8: and r9d, r10d
    r9 = t20;

    // 0x14191e3c4: setb dl
    rdx = t21;

    // 0x14191e3c7: lea r8d, [rdx + rcx]
    r8 = t22;

    // 0x14191e3cb: dec r8d
    r8 = t23;

    // 0x14191e3ce: mov r10, r8
    r10 = v3008;

    // 0x14191e3d1: shl r10, 0x18
    r10 = t24;

    // 0x14191e3d5: or r14, r10
    r14 = t25;

    // 0x14191e3d8: shr rax, 0x30
    rax = t26;

    // 0x14191e3dc: mov r10, r11
    r10 = v2897;

    // 0x14191e3df: shr r10, 0x30
    r10 = t27;

    // 0x14191e3e3: mov r11, r10
    r11 = v3040;

    // 0x14191e3f3: seta r10b
    r10 = t28;

    // 0x14191e3ff: sete dil
    rdi = t29;

    // 0x14191e403: and edi, esi
    rdi = t30;

    // 0x14191e405: or edi, r10d
    rdi = t31;

    // 0x14191e408: not r8d
    r8 = t32;

    // 0x14191e414: lea ecx, [rdx + rcx]
    rcx = t33;

    // 0x14191e417: setne sil
    rsi = t34;

    // 0x14191e424: sete r8b
    r8 = t35;

    // 0x14191e428: and r8d, edx
    r8 = t36;

    // 0x14191e42b: or r8d, esi
    r8 = t37;

    // 0x14191e42e: mov r9, r12
    r9 = v2673;

    // 0x14191e431: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14191e439: add eax, r11d
    rax = t38;

    // 0x14191e43c: add eax, edi
    rax = t39;

    // 0x14191e43e: add eax, r8d
    rax = t40;

    // 0x14191e441: dec eax
    rax = t41;

    // 0x14191e443: shl rax, 0x30
    rax = t42;

    // 0x14191e451: and r14, rdx
    r14 = t43;

    // 0x14191e454: or r14, rax
    r14 = t44;

    // 0x14191e46a: mov rdx, rcx
    rdx = v3165;

    // 0x14191e496: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x14191e49e: mov r11, r9
    r11 = v3163;

    // 0x14191e4b2: mov rdi, r12
    rdi = v3298;

    // 0x14191e4b5: xor rdi, rax
    rdi = v3313;

    // 0x14191e4bc: mov rcx, rdi
    rcx = v3324;

    // 0x14191e4c3: mov rsi, rdi
    rsi = v3324;

    // 0x14191e4da: mov r8, r12
    r8 = v3298;

    // 0x14191e4dd: xor r8, rdi
    r8 = v3360;

    // 0x14191e4e4: mov rcx, r8
    rcx = v3371;

    // 0x14191e4eb: mov rdx, r8
    rdx = v3371;

    // 0x14191e50a: mov r8, r12
    r8 = v3298;

    // 0x14191e50d: xor r8, rax
    r8 = v3415;

    // 0x14191e514: mov rcx, r8
    rcx = v3426;

    // 0x14191e51b: mov rdi, r8
    rdi = v3426;

    // 0x14191e532: mov r10, r12
    r10 = v3298;

    // 0x14191e535: xor r10, r9
    r10 = v3462;

    // 0x14191e53c: mov rcx, r10
    rcx = v3473;

    // 0x14191e543: mov r8, r10
    r8 = v3473;

    // 0x14191e558: mov r15, qword ptr [r11 + 8]
    r15 = v2048;

    // 0x14191e566: mov r9, r15
    r9 = v3517;

    // 0x14191e569: xor r9, r14
    r9 = t45;

    // 0x14191e56c: imul r9, r14
    r9 = t46;

    // 0x14191e570: mov rcx, r9
    rcx = v3530;

    // 0x14191e573: shr rcx, 0x3c
    rcx = t47;

    // 0x14191e577: mov rax, r9
    rax = v3530;

    // 0x14191e57a: shr rax, 0x20
    rax = t48;

    // 0x14191e57e: shr rax, cl
    rax = t49;

    // 0x14191e58b: mov r11, r15
    r11 = v3517;

    // 0x14191e58e: xor r11, r10
    r11 = t50;

    // 0x14191e591: imul r11, r10
    r11 = t51;

    // 0x14191e595: mov rcx, r11
    rcx = v3570;

    // 0x14191e598: shr rcx, 0x3c
    rcx = t52;

    // 0x14191e59c: mov rbx, r11
    rbx = v3570;

    // 0x14191e59f: shr rbx, 0x20
    rbx = t53;

    // 0x14191e5a3: shr rbx, cl
    rbx = t54;

    // 0x14191e5a6: xor rax, r9
    rax = t55;

    // 0x14191e5a9: imul rax, r14
    rax = t56;

    // 0x14191e5ad: xor rbx, r11
    rbx = t57;

    // 0x14191e5b0: imul rbx, r10
    rbx = t58;

    // 0x14191e5bb: sub rcx, qword ptr [rbp - 0xb8]
    rcx = t59;

    // 0x14191e5c2: imul rcx, r13
    rcx = v3623;

    // 0x14191e5dd: xor rbx, rax
    rbx = t60;

    // 0x14191e5e0: mov rdx, rax
    rdx = v3606;

    // 0x14191e5f5: sete al
    rax = t61;

    // 0x14191e5ff: setne r9b
    r9 = t62;

    // 0x14191e65b: or rdi, rcx
    rdi = v3785;

    // 0x14191e673: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3165;

    // 0x14191e692: mov rdi, r15
    rdi = v3517;

    // 0x14191e695: xor rdi, rsi
    rdi = t63;

    // 0x14191e698: imul rdi, rsi
    rdi = t64;

    // 0x14191e69c: mov rcx, rdi
    rcx = v3906;

    // 0x14191e69f: shr rcx, 0x3c
    rcx = t65;

    // 0x14191e6a3: mov r8, rdi
    r8 = v3906;

    // 0x14191e6a6: shr r8, 0x20
    r8 = t66;

    // 0x14191e6aa: shr r8, cl
    r8 = t67;

    // 0x14191e6ad: xor r8, rdi
    r8 = t68;

    // 0x14191e6b0: imul r8, rsi
    r8 = t69;

    // 0x14191e6bb: xor r8, rdx
    r8 = t70;

    // 0x14191e6ca: xor rax, r8
    rax = t71;

    // 0x14191e6d4: setne sil
    rsi = t72;

    // 0x14191e6e2: xor r15, rdi
    r15 = t73;

    // 0x14191e6e5: imul r15, rdi
    r15 = t74;

    // 0x14191e6e9: mov rcx, r15
    rcx = v4002;

    // 0x14191e6ec: shr rcx, 0x3c
    rcx = t75;

    // 0x14191e6f0: mov r9, r15
    r9 = v4002;

    // 0x14191e6f3: shr r9, 0x20
    r9 = t76;

    // 0x14191e6f7: shr r9, cl
    r9 = t77;

    // 0x14191e6fa: xor r9, r15
    r9 = t78;

    // 0x14191e6fd: imul r9, rdi
    r9 = t79;

    // 0x14191e701: xor r9, rdx
    r9 = t80;

    // 0x14191e710: xor rax, r9
    rax = t81;

    // 0x14191e71a: setne cl
    rcx = t82;

    // 0x14191e72e: mov r9, r12
    r9 = v3298;

    // 0x14191e731: xor r9, rdi
    r9 = v4089;

    // 0x14191e738: mov rcx, r9
    rcx = v4100;

    // 0x14191e73f: mov r8, r9
    r8 = v4100;

    // 0x14191e753: mov r10, r12
    r10 = v3298;

    // 0x14191e756: xor r10, rax
    r10 = v4129;

    // 0x14191e75d: mov rcx, r10
    rcx = v4140;

    // 0x14191e764: mov r11, r10
    r11 = v4140;

    // 0x14191e79d: mov r9, r12
    r9 = v3298;

    // 0x14191e7a0: xor r9, r8
    r9 = v4207;

    // 0x14191e7a7: mov rcx, r9
    rcx = v4229;

    // 0x14191e7ae: mov r10, r9
    r10 = v4229;

    // 0x14191e7c2: mov rax, r11
    rax = v4187;

    // 0x14191e7e0: xor r12, r9
    r12 = v4298;

    // 0x14191e7e7: mov rcx, r12
    rcx = v4307;

    // 0x14191e7ee: mov r11, r12
    r11 = v4307;

    // 0x14191e815: mov rdx, rbx
    rdx = v3870;

    // 0x14191e82b: mov rbx, rdi
    rbx = v4406;

    // 0x14191e82e: mov rax, qword ptr [rbp - 0x260]
    rax = v3163;

    // 0x14191e835: mov rax, qword ptr [rax + 0x158]
    rax = v2059;

    // 0x14191e846: mov r8, rax
    r8 = v4412;

    // 0x14191e849: mov r11, rax
    r11 = v4412;

    // 0x14191e84c: xor r8, rdi
    r8 = t83;

    // 0x14191e84f: imul r8, rdi
    r8 = t84;

    // 0x14191e853: mov rcx, r8
    rcx = v4427;

    // 0x14191e856: shr rcx, 0x3c
    rcx = t85;

    // 0x14191e85a: mov rax, r8
    rax = v4427;

    // 0x14191e85d: shr rax, 0x20
    rax = t86;

    // 0x14191e861: shr rax, cl
    rax = t87;

    // 0x14191e86e: mov r10, r11
    r10 = v4418;

    // 0x14191e871: mov r15, r11
    r15 = v4418;

    // 0x14191e874: xor r10, r9
    r10 = t88;

    // 0x14191e877: imul r10, r9
    r10 = t89;

    // 0x14191e87b: mov rcx, r10
    rcx = v4469;

    // 0x14191e87e: shr rcx, 0x3c
    rcx = t90;

    // 0x14191e882: mov r11, r10
    r11 = v4469;

    // 0x14191e885: shr r11, 0x20
    r11 = t91;

    // 0x14191e889: shr r11, cl
    r11 = t92;

    // 0x14191e88c: xor rax, r8
    rax = t93;

    // 0x14191e88f: imul rax, rdi
    rax = t94;

    // 0x14191e893: xor r11, r10
    r11 = t95;

    // 0x14191e896: imul r11, r9
    r11 = t96;

    // 0x14191e89a: xor r11, rax
    r11 = t97;

    // 0x14191e8a7: xor rdi, r11
    rdi = t98;

    // 0x14191e8b4: mov r9, r15
    r9 = v4460;

    // 0x14191e8b7: mov r12, r15
    r12 = v4460;

    // 0x14191e8c1: xor r9, r8
    r9 = t99;

    // 0x14191e8c4: imul r9, r8
    r9 = t100;

    // 0x14191e8c8: mov rcx, r9
    rcx = v4560;

    // 0x14191e8cb: shr rcx, 0x3c
    rcx = t101;

    // 0x14191e8cf: mov r10, r9
    r10 = v4560;

    // 0x14191e8d2: shr r10, 0x20
    r10 = t102;

    // 0x14191e8d6: shr r10, cl
    r10 = t103;

    // 0x14191e8d9: xor r10, r9
    r10 = t104;

    // 0x14191e8dc: imul r10, r8
    r10 = t105;

    // 0x14191e8e0: mov r15, rax
    r15 = v4505;

    // 0x14191e8ea: xor r10, rax
    r10 = t106;

    // 0x14191e8f7: xor rcx, r10
    rcx = t107;

    // 0x14191e8fa: mov r11, rbx
    r11 = v4408;

    // 0x14191e91d: mov r13, rdx
    r13 = v4372;

    // 0x14191e925: or rcx, rdi
    rcx = t108;

    // 0x14191e928: sete dil
    rdi = t109;

    // 0x14191e936: mov r9, r12
    r9 = v4540;

    // 0x14191e939: xor r9, r8
    r9 = t110;

    // 0x14191e93c: imul r9, r8
    r9 = t111;

    // 0x14191e940: mov rcx, r9
    rcx = v4713;

    // 0x14191e943: shr rcx, 0x3c
    rcx = t112;

    // 0x14191e947: mov r10, r9
    r10 = v4713;

    // 0x14191e94a: shr r10, 0x20
    r10 = t113;

    // 0x14191e94e: shr r10, cl
    r10 = t114;

    // 0x14191e951: xor r10, r9
    r10 = t115;

    // 0x14191e954: imul r10, r8
    r10 = t116;

    // 0x14191e958: and dil, dl
    rdi = t117;

    // 0x14191e95b: xor r10, r15
    r10 = t118;

    // 0x14191e971: sete r8b
    r8 = t119;

    // 0x14191e983: or rsi, qword ptr [rbp - 0x28]
    rsi = t120;

    // 0x14191e987: mov rcx, qword ptr [rbp - 0x270]
    rcx = v4076;

    // 0x14191e98e: or rcx, rsi
    rcx = t121;

    // 0x14191e991: mov rdx, rax
    rdx = v4662;

    // 0x14191e994: or rdx, r11
    rdx = v4817;

    // 0x14191e9a8: or r14, rax
    r14 = v4374;

    // 0x14191e9ab: or rcx, rdx
    rcx = t122;

    // 0x14191e9b5: or r14, r8
    r14 = v4850;

    // 0x14191e9bf: or rcx, r14
    rcx = t123;

    // 0x14191e9cc: imul rdx, rcx
    rdx = t124;

    // 0x14191e9da: add rax, rdx
    rax = t125;

    // 0x14191e9dd: mov r12, qword ptr [rbp - 0x260]
    r12 = v3163;

    // 0x14191e9e4: imul rax, qword ptr [r12 + 0x48]
    rax = t126;

    // 0x14191e9f1: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14191e9f9: mov rax, qword ptr [rbp - 0x310]
    rax = v2811;

    // 0x14191ea00: lea esi, [rcx + rax]
    rsi = t127;

    // 0x14191ea08: and esi, ebx
    rsi = t128;

    // 0x14191ea0a: mov rdx, rcx
    rdx = v4933;

    // 0x14191ea0d: mov r8, rcx
    r8 = v4933;

    // 0x14191ea17: shr rdx, 0x18
    rdx = t129;

    // 0x14191ea23: seta cl
    rcx = t130;

    // 0x14191ea26: add edx, ecx
    rdx = t131;

    // 0x14191ea28: mov rax, qword ptr [rbp - 0x338]
    rax = v2910;

    // 0x14191ea2f: lea r9d, [rdx + rax]
    r9 = t132;

    // 0x14191ea33: mov edi, r9d
    rdi = t132;

    // 0x14191ea36: shl r9, 0x18
    r9 = t133;

    // 0x14191ea3a: or r9, rsi
    r9 = t134;

    // 0x14191ea3d: and edi, ebx
    rdi = t135;

    // 0x14191ea3f: mov rsi, r8
    rsi = v4952;

    // 0x14191ea42: shr rsi, 0x30
    rsi = t136;

    // 0x14191ea46: add esi, dword ptr [rbp - 0x308]
    rsi = t137;

    // 0x14191ea54: seta bl
    rbx = t138;

    // 0x14191ea5f: sete dil
    rdi = t139;

    // 0x14191ea63: and edi, ecx
    rdi = t140;

    // 0x14191ea65: or edi, ebx
    rdi = t141;

    // 0x14191ea67: add edi, esi
    rdi = t142;

    // 0x14191ea69: shl rdi, 0x30
    rdi = t143;

    // 0x14191ea77: and r9, rax
    r9 = t144;

    // 0x14191ea7a: or r9, rdi
    r9 = t145;

    // 0x14191ea8b: sub rax, r9
    rax = t146;

    // 0x14191ea8e: imul rax, qword ptr [rbp - 0x90]
    rax = v5139;

    // 0x14191ea9d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14191eaa8: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14191eab4: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14191eac3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14191ead2: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14191eae1: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14191eaf0: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14191eb0e: mov eax, dword ptr [r12 + 0x120]
    rax = t147;

    // 0x14191eb2c: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14191eb3b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3218;

    // 0x14191eb42: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3631;

    // 0x14191eb49: mov al, byte ptr [rdx + rax]
    rax = t148;

    // 0x14191eb53: and al, 7
    rax = t148;

    // 0x14191eb95: mov r10, rax
    r10 = v5388;

    // 0x14191ebca: setne sil
    rsi = t149;

    // 0x14191ebd7: lea edi, [rax + rsi]
    rdi = t150;

    // 0x14191ebde: lea ecx, [rdi + 4]
    rcx = t151;

    // 0x14191ebe1: mov r8d, ecx
    r8 = t151;

    // 0x14191ebe4: sub cl, bl
    rcx = t152;

    // 0x14191ebe6: sub cl, al
    rcx = t153;

    // 0x14191ebe8: mov r9d, ecx
    r9 = t154;

    // 0x14191ebeb: shl cl, 3
    rcx = t155;

    // 0x14191ebee: or cl, dl
    rcx = t156;

    // 0x14191ebf0: and r8b, 7
    r8 = t157;

    // 0x14191ebf4: and r9b, 7
    r9 = t158;

    // 0x14191ebfc: setb dl
    rdx = t159;

    // 0x14191ec03: sete dil
    rdi = t160;

    // 0x14191ec07: and dil, sil
    rdi = t160;

    // 0x14191ec0a: or dil, dl
    rdi = t161;

    // 0x14191ec10: seta dl
    rdx = t162;

    // 0x14191ec1e: or al, dl
    rax = t163;

    // 0x14191ec20: sub dil, al
    rdi = t164;

    // 0x14191ec23: shl dil, 6
    rdi = t165;

    // 0x14191ec27: and cl, 0x3f
    rcx = t166;

    // 0x14191ec2a: or cl, dil
    rcx = t167;

    // 0x14191ec3f: mov r8, r10
    r8 = v5394;

    // 0x14191ec6d: mov r10, rcx
    r10 = v5759;

    // 0x14191ec7a: mov r14, r8
    r14 = v5718;

    // 0x14191ee99: mov rdx, rsi
    rdx = v6512;

    // 0x14191ef1b: mov rbx, qword ptr [rbp - 0x88]
    rbx = v5807;

    // 0x14191efdc: mov rax, qword ptr [rbp - 0x1c8]
    rax = v6390;

    // 0x14191efe6: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v6450;

    // 0x14191eff6: mov rax, qword ptr [rbp - 0x70]
    rax = v6512;

    // 0x14191f010: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v6647;

    // 0x14191f041: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v6487;

    // 0x14191f05f: mov r15, qword ptr [rbp - 0x1c0]
    r15 = v6528;

    // 0x14191f094: mov r14, r15
    r14 = v7250;

    // 0x14191f0ba: mov r9, r14
    r9 = v7323;

    // 0x14191f0d7: mov r12, rcx
    r12 = v7407;

    // 0x14191f0e9: mov rcx, r13
    rcx = v7216;

    // 0x14191f1ec: mov r10, qword ptr [rbp - 0x70]
    r10 = v6512;

    // 0x14191f218: mov r10, qword ptr [rbp - 0x18]
    r10 = v7407;

    // 0x14191f2fd: mov rax, qword ptr [rbp - 0x18]
    rax = v7407;

    // 0x14191f369: mov rsi, rax
    rsi = v8381;

    // 0x14191f384: mov rax, qword ptr [rbp - 0x20]
    rax = v7474;

    // 0x14191f49d: mov rax, qword ptr [rbp - 0x120]
    rax = v7290;

    // 0x14191f4a7: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7474;

    // 0x14191f622: mov r13, rdx
    r13 = v9325;

    // 0x14191f747: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9346;

    // 0x14191f7c0: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5310;

    // 0x14191f7ca: lea r11d, [rdi + rsi]
    r11 = t168;

    // 0x14191f7ce: mov eax, r11d
    rax = t168;

    // 0x14191f7d5: sub r11b, cl
    r11 = t169;

    // 0x14191f7d8: and al, 7
    rax = t170;

    // 0x14191f7da: mov r14d, esi
    r14 = t171;

    // 0x14191f7dd: shr r14b, 3
    r14 = t172;

    // 0x14191f7e8: lea edx, [r9 + r14]
    rdx = t173;

    // 0x14191f7ec: and r14b, 7
    r14 = t172;

    // 0x14191f7f9: seta r12b
    r12 = t174;

    // 0x14191f7fd: and r11b, 7
    r11 = t175;

    // 0x14191f808: add dl, r12b
    rdx = t176;

    // 0x14191f80b: mov eax, edx
    rax = t177;

    // 0x14191f80d: sub dl, bl
    rdx = t176;

    // 0x14191f80f: sub dl, r15b
    rdx = t176;

    // 0x14191f812: mov ecx, edx
    rcx = t178;

    // 0x14191f814: shl dl, 3
    rdx = t179;

    // 0x14191f817: or dl, r11b
    rdx = t180;

    // 0x14191f81a: and al, 7
    rax = t181;

    // 0x14191f81c: and cl, 7
    rcx = t182;

    // 0x14191f81f: shr sil, 6
    rsi = t148;

    // 0x14191f82e: seta r11b
    r11 = t183;

    // 0x14191f832: add r9b, r12b
    r9 = t184;

    // 0x14191f839: sete r9b
    r9 = t185;

    // 0x14191f83d: and r9b, r12b
    r9 = t186;

    // 0x14191f840: or r9b, r11b
    r9 = t187;

    // 0x14191f845: seta al
    rax = t188;

    // 0x14191f850: sete cl
    rcx = t189;

    // 0x14191f853: and cl, r15b
    rcx = t190;

    // 0x14191f856: or cl, al
    rcx = t190;

    // 0x14191f858: add cl, r8b
    rcx = t190;

    // 0x14191f85e: add dil, r9b
    rdi = t191;

    // 0x14191f861: sub dil, cl
    rdi = t191;

    // 0x14191f864: shl dil, 6
    rdi = t192;

    // 0x14191f868: and dl, 0x3f
    rdx = t193;

    // 0x14191f86b: or dl, dil
    rdx = t194;

    // 0x14191f878: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3165;

    // 0x14191f889: mov rdi, rax
    rdi = v10369;

    // 0x14191f88c: mov rsi, rax
    rsi = v10369;

    // 0x14191f88f: mov r12, qword ptr [rbp - 0x148]
    r12 = v5201;

    // 0x14191f8a6: mov r11, rcx
    r11 = v10362;

    // 0x14191f8ad: mov r15, qword ptr [rbp - 0x48]
    r15 = v3850;

    // 0x14191f8b1: imul rcx, r15
    rcx = v10397;

    // 0x14191f8d0: mov rax, r14
    rax = v10419;

    // 0x14191f8f5: add r11, r9
    r11 = v10455;

    // 0x14191f91f: imul rdi, r15
    rdi = v10516;

    // 0x14191f930: add r9, rcx
    r9 = v10552;

    // 0x14191f96f: mov rcx, r12
    rcx = v10375;

    // 0x14191f978: mov rax, rcx
    rax = v10640;

    // 0x14191f988: imul rcx, r15
    rcx = v10652;

    // 0x14191f993: mov rax, r14
    rax = v10419;

    // 0x14191f9df: mov r8, r9
    r8 = v10712;

    // 0x14191f9f2: mov r11, rdi
    r11 = v10729;

    // 0x14191fa00: mov rax, qword ptr [rbp - 0x1e8]
    rax = v5119;

    // 0x14191fa07: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5147;

    // 0x14191fa1e: or r8, rcx
    r8 = v10735;

    // 0x14191fa5a: or r8, rax
    r8 = v10912;

    // 0x14191fa67: mov rdx, r8
    rdx = v10928;

    // 0x14191fa6a: xor rdx, rax
    rdx = v10935;

    // 0x14191fa71: mov rcx, rdx
    rcx = v10946;

    // 0x14191fa78: mov rsi, rdx
    rsi = v10946;

    // 0x14191fa8f: mov r9, r8
    r9 = v10928;

    // 0x14191fa92: xor r9, rdx
    r9 = v10982;

    // 0x14191fa99: mov rcx, r9
    rcx = v10993;

    // 0x14191faa0: mov rdi, r9
    rdi = v10993;

    // 0x14191fabf: mov rdx, r8
    rdx = v10928;

    // 0x14191fac2: xor rdx, rax
    rdx = v11037;

    // 0x14191fac9: mov rcx, rdx
    rcx = v11048;

    // 0x14191fad0: mov r9, rdx
    r9 = v11048;

    // 0x14191fafb: mov r9, r8
    r9 = v10928;

    // 0x14191fafe: xor r9, rdx
    r9 = v11104;

    // 0x14191fb05: mov rcx, r9
    rcx = v11115;

    // 0x14191fb0c: mov r11, r9
    r11 = v11115;

    // 0x14191fb56: mov rdx, r8
    rdx = v10928;

    // 0x14191fb59: xor rdx, rax
    rdx = v11215;

    // 0x14191fb60: mov rcx, rdx
    rcx = v11226;

    // 0x14191fb67: mov r11, rdx
    r11 = v11226;

    // 0x14191fb9f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4058;

    // 0x14191fba6: or rcx, qword ptr [rbp - 0x170]
    rcx = t195;

    // 0x14191fbad: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3218;

    // 0x14191fbb4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3631;

    // 0x14191fbbb: movzx ecx, byte ptr [rdx + rcx]
    rcx = t196;

    // 0x14191fbc5: sete al
    rax = t197;

    // 0x14191fbd2: mov rdi, qword ptr [rbp - 0x200]
    rdi = v3517;

    // 0x14191fbd9: xor rdi, rdx
    rdi = t198;

    // 0x14191fbdc: imul rdi, rdx
    rdi = t199;

    // 0x14191fbe0: mov rcx, rdi
    rcx = v11353;

    // 0x14191fbe3: shr rcx, 0x3c
    rcx = t200;

    // 0x14191fbe7: mov rsi, rdi
    rsi = v11353;

    // 0x14191fbea: shr rsi, 0x20
    rsi = t201;

    // 0x14191fbee: shr rsi, cl
    rsi = t202;

    // 0x14191fbf1: mov r11, qword ptr [rbp - 0x180]
    r11 = v3711;

    // 0x14191fbf8: and r11d, eax
    r11 = t203;

    // 0x14191fc02: xor rsi, rdi
    rsi = t204;

    // 0x14191fc05: imul rsi, rdx
    rsi = t205;

    // 0x14191fc09: xor rsi, qword ptr [rbp - 0x1f0]
    rsi = t206;

    // 0x14191fc17: mov rax, rsi
    rax = v11414;

    // 0x14191fc1a: sub rax, r9
    rax = v11432;

    // 0x14191fc27: add rdi, rax
    rdi = t207;

    // 0x14191fc34: mov rsi, qword ptr [rbp - 0x1d8]
    rsi = v3298;

    // 0x14191fc3b: mov rdx, rsi
    rdx = v11454;

    // 0x14191fc3e: xor rdx, rax
    rdx = v11452;

    // 0x14191fc45: mov rcx, rdx
    rcx = v11465;

    // 0x14191fc4c: mov rbx, rdx
    rbx = v11465;

    // 0x14191fc56: imul rdi, r11
    rdi = t208;

    // 0x14191fc5a: add rdi, r9
    rdi = v11494;

    // 0x14191fc79: sub r9, rdi
    r9 = t209;

    // 0x14191fc7c: mov r13, qword ptr [rbp - 0x240]
    r13 = v4374;

    // 0x14191fc83: imul r9, r13
    r9 = v11537;

    // 0x14191fc87: mov rax, rbx
    rax = v11517;

    // 0x14191fc8a: sub rax, rdi
    rax = t210;

    // 0x14191fc8d: sub rax, r9
    rax = t211;

    // 0x14191fc9a: mov rbx, rsi
    rbx = v11454;

    // 0x14191fc9d: xor rbx, rdx
    rbx = v11569;

    // 0x14191fca4: mov rcx, rbx
    rcx = v11580;

    // 0x14191fcab: mov r14, rbx
    r14 = v11580;

    // 0x14191fcbf: add r11, rax
    r11 = t212;

    // 0x14191fcdf: mov rax, r14
    rax = v11630;

    // 0x14191fce2: sub rax, rdi
    rax = t213;

    // 0x14191fce5: sub rax, r9
    rax = t214;

    // 0x14191fce8: sub rax, r11
    rax = v11662;

    // 0x14191fcf5: add r14, rax
    r14 = t215;

    // 0x14191fcf8: mov rax, qword ptr [rbp - 0x318]
    rax = v5162;

    // 0x14191fcff: lea rbx, [rdi + rax]
    rbx = t216;

    // 0x14191fd03: lea rdx, [r9 + r11]
    rdx = v11547;

    // 0x14191fd07: add rbx, rdx
    rbx = t217;

    // 0x14191fd0a: imul r14, qword ptr [rbp - 0x330]
    r14 = v11680;

    // 0x14191fd12: add rdx, rdi
    rdx = t218;

    // 0x14191fd15: add rdx, r14
    rdx = t219;

    // 0x14191fd22: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4460;

    // 0x14191fd29: xor rsi, r12
    rsi = t220;

    // 0x14191fd2c: imul rsi, r12
    rsi = t221;

    // 0x14191fd30: mov rax, rsi
    rax = v11733;

    // 0x14191fd33: shr rax, 0x3c
    rax = t222;

    // 0x14191fd37: mov r15, rsi
    r15 = v11733;

    // 0x14191fd3a: shr r15, 0x20
    r15 = t223;

    // 0x14191fd3e: mov ecx, eax
    rcx = t224;

    // 0x14191fd40: shr r15, cl
    r15 = t225;

    // 0x14191fd4d: sub rcx, rdx
    rcx = t226;

    // 0x14191fd50: xor r15, rsi
    r15 = t227;

    // 0x14191fd53: imul r15, r12
    r15 = t228;

    // 0x14191fd57: xor r15, qword ptr [rbp - 0xc8]
    r15 = t229;

    // 0x14191fd5e: sub r15, rdi
    r15 = t230;

    // 0x14191fd61: sub r15, r9
    r15 = t231;

    // 0x14191fd64: sub r15, r11
    r15 = v11801;

    // 0x14191fd67: add rbx, r14
    rbx = t232;

    // 0x14191fd6a: sub r15, r14
    r15 = t233;

    // 0x14191fd6d: mov r9, qword ptr [rbp - 0x258]
    r9 = v4837;

    // 0x14191fd78: add rbx, rcx
    rbx = v11817;

    // 0x14191fd7b: sub r15, rcx
    r15 = v11825;

    // 0x14191fd88: add rax, r15
    rax = t234;

    // 0x14191fd8b: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v4783;

    // 0x14191fd96: add rax, rbx
    rax = v11839;

    // 0x14191fda0: mov r15, qword ptr [rbp - 0x178]
    r15 = v3165;

    // 0x14191fdb3: mov rdx, qword ptr [rbp - 0x200]
    rdx = v3517;

    // 0x14191fdba: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v3298;

    // 0x14191fdc1: sub rdx, r11
    rdx = v11905;

    // 0x14191fdc4: mov rax, qword ptr [rbp - 0x248]
    rax = v3266;

    // 0x14191fdd3: mov rsi, qword ptr [rbp - 0x2e8]
    rsi = v4819;

    // 0x14191fdda: or rbx, rsi
    rbx = v11935;

    // 0x14191fddd: mov rax, rbx
    rax = v11937;

    // 0x14191fde0: imul rax, rdx
    rax = v11909;

    // 0x14191fde4: mov rcx, qword ptr [rbp - 0x340]
    rcx = v2794;

    // 0x14191fdeb: sub rcx, r11
    rcx = v11950;

    // 0x14191fdee: sub rcx, rax
    rcx = t235;

    // 0x14191fdf1: sub rdx, rax
    rdx = t236;

    // 0x14191fdf4: add rax, r11
    rax = v11946;

    // 0x14191fdfb: add rax, rcx
    rax = v11976;

    // 0x14191fdfe: sub rdx, rcx
    rdx = v11968;

    // 0x14191fe05: mov r11, rdi
    r11 = v11865;

    // 0x14191fe08: add rdx, rax
    rdx = v11988;

    // 0x14191fe12: mov r12, qword ptr [rbp - 0x180]
    r12 = v11385;

    // 0x14191fe19: mov rax, r12
    rax = v12029;

    // 0x14191fe1c: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5175;

    // 0x14191fe23: imul rax, rdx
    rax = t237;

    // 0x14191fe31: imul rcx, rax
    rcx = t238;

    // 0x14191fe3f: imul r14, rax
    r14 = t239;

    // 0x14191fe43: add rcx, rdx
    rcx = t240;

    // 0x14191fe46: mov rax, r14
    rax = v12047;

    // 0x14191fe49: sub rax, rdx
    rax = t241;

    // 0x14191fe66: add rdi, rax
    rdi = t242;

    // 0x14191fe69: imul rdi, r13
    rdi = v12088;

    // 0x14191fe6d: add rcx, rdi
    rcx = t243;

    // 0x14191fe70: sub r14, rdi
    r14 = t244;

    // 0x14191fe73: or r9, r11
    r9 = v12008;

    // 0x14191fe76: mov rax, rsi
    rax = v11935;

    // 0x14191fe79: or rax, r9
    rax = v12123;

    // 0x14191fe8a: imul r14, rax
    r14 = v12108;

    // 0x14191fe8e: add r14, rcx
    r14 = t245;

    // 0x14191feb2: imul rcx, qword ptr [rbp - 0xc0]
    rcx = t246;

    // 0x14191feba: add rcx, qword ptr [rbp - 0x300]
    rcx = t247;

    // 0x14191fec1: mov rax, qword ptr [rbp - 0xf0]
    rax = v5188;

    // 0x14191fec8: sub rax, rcx
    rax = t248;

    // 0x14191fecb: or rbx, r9
    rbx = v11937;

    // 0x14191fece: imul rbx, rax
    rbx = v12210;

    // 0x14191fed2: add rbx, rcx
    rbx = t249;

    // 0x14191fedc: mov rax, qword ptr [rbp - 0x1e8]
    rax = v11287;

    // 0x14191fee3: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5227;

    // 0x14191fefc: add rcx, rdi
    rcx = v12250;

    // 0x14191ff09: imul rdx, rdi
    rdx = t250;

    // 0x14191ff1b: add rdx, rdi
    rdx = v12272;

    // 0x14191ff1e: imul rdx, r12
    rdx = t251;

    // 0x14191ff22: add rcx, rdx
    rcx = t252;

    // 0x14191ff25: sub rdi, rdx
    rdi = t253;

    // 0x14191ff28: mov rax, qword ptr [rbp - 0x250]
    rax = v4875;

    // 0x14191ff2f: or rax, rsi
    rax = v12310;

    // 0x14191ff39: imul rdi, rax
    rdi = v12302;

    // 0x14191ff3d: add rdi, rcx
    rdi = t254;

    // 0x14191ff47: mov edx, dword ptr [rbp - 0x170]
    rdx = t196;

    // 0x14191ff4d: add r10d, edx
    r10 = t255;

    // 0x14191ff50: add r10d, dword ptr [rbp - 0x20]
    r10 = t256;

    // 0x14191ff5a: and ecx, edx
    rcx = t257;

    // 0x14191ff5c: add ecx, ecx
    rcx = t258;

    // 0x14191ff5e: mov eax, r10d
    rax = t256;

    // 0x14191ff61: sub r10d, ecx
    r10 = t259;

    // 0x14191ff7e: and eax, ecx
    rax = t260;

    // 0x14191ff80: and r10d, ecx
    r10 = t261;

    // 0x14191ff89: adc ecx, 0
    rcx = t262;

    // 0x14191ff8f: sbb ecx, 0
    rcx = t263;

    // 0x14191ff92: shl rcx, 0x18
    rcx = t264;

    // 0x14191ff96: or r10, rcx
    r10 = t265;

    // 0x14191ffb4: and r10, rcx
    r10 = t266;

    // 0x14191ffb7: or r10, rax
    r10 = v12509;

    // 0x14191ffc4: imul rax, r10
    rax = t267;

    // 0x14191ffd9: mov rdi, r8
    rdi = v10928;

    // 0x14191ffdc: xor rdi, rsi
    rdi = v12540;

    // 0x14191ffe3: mov rcx, rdi
    rcx = v12551;

    // 0x14191ffea: mov rdx, rdi
    rdx = v12551;

    // 0x14191fffe: imul rax, r10
    rax = t268;

    // 0x141920013: xor r8, rax
    r8 = v12597;

    // 0x14192001a: mov rcx, r8
    rcx = v12606;

    // 0x141920021: mov r9, r8
    r9 = v12606;

    // 0x14192007c: mov rdx, r15
    rdx = v11890;

    // 0x141920094: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5396;

    // 0x14192016e: seta r12b
    r12 = t269;

    // 0x141920179: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5440;

    // 0x141920226: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5807;

    // 0x141920233: mov rcx, rdx
    rcx = v13417;

    // 0x141920240: mov rax, rdi
    rax = v13421;

    // 0x14192024b: mov r9, rdi
    r9 = v13421;

    // 0x141920260: mov r14, r9
    r14 = v13483;

    // 0x14192026b: mov r9, qword ptr [rbp - 0x130]
    r9 = v5759;

    // 0x14192029f: mov r15, r14
    r15 = v13510;

    // 0x1419202e3: mov rdi, r9
    rdi = v13528;

    // 0x1419203c5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12980;

    // 0x1419203f1: mov r13, rcx
    r13 = v14120;

    // 0x141920421: mov rdi, r13
    rdi = v14127;

    // 0x141920489: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12714;

    // 0x1419204c5: mov r14, qword ptr [rbp - 0x78]
    r14 = v13510;

    // 0x14192057f: mov rdi, rsi
    rdi = v14698;

    // 0x141920600: mov rax, qword ptr [rbp - 0x20]
    rax = v14079;

    // 0x14192060b: mov r9, r10
    r9 = v14884;

    // 0x1419206a6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14127;

    // 0x1419206b0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v14229;

    // 0x1419206b8: mov rsi, r9
    rsi = v14902;

    // 0x1419206f5: mov r10, r11
    r10 = v15115;

    // 0x14192075b: mov rcx, rax
    rcx = v15400;

    // 0x141920797: mov r15, qword ptr [rbp - 0x10]
    r15 = v15031;

    // 0x1419207de: mov rcx, qword ptr [rbp - 0x38]
    rcx = v15073;

    // 0x14192081e: mov r8, rdx
    r8 = v15716;

    // 0x1419208c5: mov rbx, qword ptr [rbp - 0x138]
    rbx = v15277;

    // 0x1419208e5: mov r8, qword ptr [rbp - 0x140]
    r8 = v15400;

    // 0x1419208ec: mov r10, qword ptr [rbp - 0x78]
    r10 = v15453;

    // 0x1419208f7: mov r8, qword ptr [rbp - 0xd0]
    r8 = v15520;

    // 0x1419208fe: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v15585;

    // 0x14192091b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v15259;

    // 0x14192092c: mov rdx, qword ptr [rbp - 0x130]
    rdx = v14252;

    // 0x141920936: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v14698;

    // 0x141920940: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14902;

    // 0x141920a6e: mov rax, qword ptr [rbp - 0x18]
    rax = v14229;

    // 0x141920abd: mov rax, qword ptr [rbp - 0x78]
    rax = v15453;

    // 0x141920ac1: mov r11, qword ptr [rbp - 0xc8]
    r11 = v15585;

    // 0x141920b1c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v15844;

    // 0x141920b27: mov rax, qword ptr [rbp - 0x70]
    rax = v15812;

    // 0x141920b94: mov rsi, qword ptr [rbp - 0x208]
    rsi = v15861;

    // 0x141920bd3: mov rax, qword ptr [rbp - 0x10]
    rax = v15489;

    // 0x141920c79: mov r9, qword ptr [rbp - 0x350]
    r9 = v16154;

    // 0x141920cbd: mov rax, qword ptr [rbp - 0x110]
    rax = v15716;

    // 0x141920d17: mov rax, qword ptr [rbp - 0x130]
    rax = v16349;

    // 0x141920d1e: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v16323;

    // 0x141920d33: mov rsi, r9
    rsi = v17349;

    // 0x141920d8f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v16233;

    // 0x141920da4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v14846;

    // 0x141920daf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14902;

    // 0x141920f0f: mov rax, qword ptr [rbp - 0xf0]
    rax = v16323;

    // 0x141920f5d: mov r8, qword ptr [rbp - 0x18]
    r8 = v16635;

    // 0x141920fbd: mov r9, qword ptr [rbp - 0x208]
    r9 = v17266;

    // 0x141920fdb: mov rbx, qword ptr [rbp - 0x210]
    rbx = v17233;

    // 0x141921006: mov r12, qword ptr [rbp - 0x78]
    r12 = v16688;

    // 0x14192102d: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16794;

    // 0x141921103: mov rdx, qword ptr [rbp - 0x28]
    rdx = v17727;

    // 0x141921113: mov rax, qword ptr [rbp - 0x188]
    rax = v15134;

    // 0x14192111f: mov r9, rdx
    r9 = v18978;

    // 0x141921128: mov rax, qword ptr [rbp - 0x138]
    rax = v15277;

    // 0x141921132: mov r8, qword ptr [rbp - 0x220]
    r8 = v16187;

    // 0x14192118c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16208;

    // 0x1419211d4: mov rsi, r8
    rsi = v19025;

    // 0x1419212ac: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3165;

    // 0x1419212f3: mov rcx, qword ptr [rbp - 0x228]
    rcx = v12915;

    // 0x141921405: mov rcx, qword ptr [rbp - 0x230]
    rcx = v12695;

    // 0x141921414: mov rdx, rcx
    rdx = v20083;

    // 0x141921455: mov r10, qword ptr [rbp - 0x48]
    r10 = v18938;

    // 0x141921460: mov rax, qword ptr [rbp - 0x28]
    rax = v18996;

    // 0x1419216c6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v20636;

    // 0x1419217e2: mov r9, qword ptr [rbp - 0x10]
    r9 = v20904;

    // 0x141921862: mov rcx, qword ptr [rbp - 0x80]
    rcx = v21466;

    // 0x141921866: mov r14, qword ptr [rbp - 0x58]
    r14 = v21447;

    // 0x1419218d4: mov r9, rax
    r9 = v21842;

    // 0x14192190d: mov r8, rsi
    r8 = v21912;

    // 0x14192191d: mov rcx, rax
    rcx = v21937;

    // 0x14192194f: mov rax, qword ptr [rbp - 0x28]
    rax = v20636;

    // 0x14192196b: mov rcx, qword ptr [rbp - 0x190]
    rcx = v21094;

    // 0x1419219e2: mov r10d, dword ptr [rbp - 0x170]
    r10 = t196;

    // 0x1419219e9: add r9d, r10d
    r9 = t270;

    // 0x1419219ec: and edi, r10d
    rdi = t271;

    // 0x1419219ef: add edi, edi
    rdi = t272;

    // 0x1419219f1: mov r10d, r9d
    r10 = t270;

    // 0x1419219f4: sub r9d, edi
    r9 = t273;

    // 0x141921a08: and r10d, edi
    r10 = t274;

    // 0x141921a12: and r9d, edi
    r9 = t275;

    // 0x141921a20: mov rdi, qword ptr [rbp - 0x28]
    rdi = v20636;

    // 0x141921a62: sete r10b
    r10 = t276;

    // 0x141921a66: and r10b, r15b
    r10 = t276;

    // 0x141921acf: or r10b, al
    r10 = t277;

    // 0x141921b04: mov r13, qword ptr [rbp - 0x168]
    r13 = v21540;

    // 0x141921b0b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v21447;

    // 0x141921b30: mov r8, qword ptr [rbp - 0x238]
    r8 = v10478;

    // 0x141921b37: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3298;

    // 0x141921b85: mov rdx, qword ptr [rbp - 0x230]
    rdx = v21937;

    // 0x141921bee: mov r14, qword ptr [rbp - 0x140]
    r14 = v21966;

    // 0x141921c25: mov rsi, qword ptr [rbp - 0x28]
    rsi = v22334;

    // 0x141921c45: mov edx, dword ptr [rbp - 0x170]
    rdx = t274;

    // 0x141921c53: adc ecx, 0
    rcx = t278;

    // 0x141921c59: mov edx, ecx
    rdx = t278;

    // 0x141921c5b: sbb edx, 0
    rdx = t279;

    // 0x141921c5e: mov rsi, rdx
    rsi = v23130;

    // 0x141921c61: shl rsi, 0x18
    rsi = t280;

    // 0x141921c65: or r9, rsi
    r9 = t281;

    // 0x141921c6c: seta sil
    rsi = t282;

    // 0x141921c7a: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v10564;

    // 0x141921c81: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v10602;

    // 0x141921c95: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v10660;

    // 0x141921ca0: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v10693;

    // 0x141921cab: sbb si, 0
    rsi = t283;

    // 0x141921caf: movzx eax, si
    rax = t284;

    // 0x141921cb2: shl rax, 0x30
    rax = t285;

    // 0x141921cc0: and r9, r14
    r9 = t286;

    // 0x141921cc3: or r9, rax
    r9 = t287;

    // 0x141921cd0: imul rax, r9
    rax = t288;

    // 0x141921cd4: mov r8, qword ptr [rbp - 0x360]
    r8 = v12582;

    // 0x141921cdb: add rax, r8
    rax = t289;

    // 0x141921cde: mov r14, qword ptr [rbp - 0x1e8]
    r14 = v11287;

    // 0x141921cf3: mov rdi, qword ptr [rbp - 0x1d8]
    rdi = v3298;

    // 0x141921cfe: sub r8, rax
    r8 = v23247;

    // 0x141921d01: add rdx, r8
    rdx = v23271;

    // 0x141921d04: imul rdx, qword ptr [rbp - 0x180]
    rdx = t290;

    // 0x141921d0c: mov r11, qword ptr [rbp - 0x240]
    r11 = v4374;

    // 0x141921d13: mov r9, qword ptr [rbp - 0x2e8]
    r9 = v4819;

    // 0x141921d1d: lea rsi, [r8 + rdi]
    rsi = v23271;

    // 0x141921d21: mov r10, r8
    r10 = v23271;

    // 0x141921d24: mov r8, rdi
    r8 = v23265;

    // 0x141921d27: sub rsi, rdx
    rsi = t291;

    // 0x141921d2a: imul rsi, r9
    rsi = v23308;

    // 0x141921d3c: add rdi, r10
    rdi = v23304;

    // 0x141921d3f: add rax, qword ptr [rbp - 0x368]
    rax = v12525;

    // 0x141921d46: sub rdi, rdx
    rdi = t292;

    // 0x141921d49: add rax, rdx
    rax = t293;

    // 0x141921d4c: sub rdi, rsi
    rdi = t294;

    // 0x141921d4f: add rax, rsi
    rax = t295;

    // 0x141921d52: mov rsi, qword ptr [rbp - 0x378]
    rsi = v12116;

    // 0x141921d5d: add rax, rdi
    rax = v23366;

    // 0x141921d60: mov rdx, qword ptr [rbp - 0x3b8]
    rdx = v3792;

    // 0x141921d67: or rdx, qword ptr [rbp - 0x3b0]
    rdx = v3821;

    // 0x141921d6e: mov rdi, qword ptr [rbp - 0x278]
    rdi = v3761;

    // 0x141921d75: or rdi, rdx
    rdi = v23390;

    // 0x141921d78: or rdi, qword ptr [rbp - 0x248]
    rdi = v3266;

    // 0x141921d7f: or rdi, rsi
    rdi = v23374;

    // 0x141921d82: mov rdx, qword ptr [rbp - 0x398]
    rdx = v5240;

    // 0x141921d89: sub rdx, rcx
    rdx = v23420;

    // 0x141921d90: add rdi, rcx
    rdi = v23204;

    // 0x141921da8: mov r13, qword ptr [rbp - 0x268]
    r13 = v4933;

    // 0x141921daf: imul rdx, r13
    rdx = t296;

    // 0x141921db3: mov r8, qword ptr [rbp - 0x270]
    r8 = v4857;

    // 0x141921dba: or r8, r11
    r8 = t297;

    // 0x141921dbd: imul r8, r13
    r8 = t298;

    // 0x141921dcb: mov rsi, r8
    rsi = v23472;

    // 0x141921dce: mov r9, r8
    r9 = v23472;

    // 0x141921dd1: imul rsi, rdi
    rsi = t299;

    // 0x141921dd5: add rsi, rdx
    rsi = t300;

    // 0x141921dd8: imul r9, rcx
    r9 = t301;

    // 0x141921de0: imul r8, r13
    r8 = t302;

    // 0x141921de4: imul r13, rdi
    r13 = t303;

    // 0x141921e03: add rcx, rdx
    rcx = 0x5ec5f0b8fb406e9e;

    // 0x141921e06: add r8, rcx
    r8 = t304;

    // 0x141921e09: add r8, r9
    r8 = t305;

    // 0x141921e0c: add r13, r9
    r13 = t306;

    // 0x141921e17: add rsi, r8
    rsi = v23486;

    // 0x141921e1a: sub r13, r8
    r13 = v23543;

    // 0x141921e1d: mov r8, r13
    r8 = v23563;

    // 0x141921e20: mov rdi, qword ptr [rbp - 0x1f8]
    rdi = v4783;

    // 0x141921e2b: add r8, rsi
    r8 = v23555;

    // 0x141921e3f: mov r13, qword ptr [rbp - 0x370]
    r13 = v12666;

    // 0x141921e56: mov r8, qword ptr [rbp - 0x3a0]
    r8 = v5343;

    // 0x141921e6e: mov r11, r8
    r11 = v23619;

    // 0x141921e71: mov r15, r8
    r15 = v23619;

    // 0x141921e7e: mov r12d, 0xffffff
    r12 = 0xffffff;

    // 0x141921e84: mov r8, rdi
    r8 = v23611;

    // 0x141921ef4: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v5253;

    // 0x141921efb: sub rdi, rsi
    rdi = v23830;

    // 0x141921f0b: mov r15, r14
    r15 = v23257;

    // 0x141921f20: sub r8, rdi
    r8 = v23844;

    // 0x141921f23: add rdi, rsi
    rdi = v23834;

    // 0x141921f26: mov rsi, r9
    rsi = v23862;

    // 0x141921f29: add rsi, r8
    rsi = v23866;

    // 0x141921f2c: mov r11, qword ptr [rbp - 0x180]
    r11 = v11385;

    // 0x141921f33: imul rsi, r11
    rsi = t307;

    // 0x141921f37: sub r8, rsi
    r8 = t308;

    // 0x141921f3a: add rdi, rsi
    rdi = v23894;

    // 0x141921f47: add r14, rdi
    r14 = t309;

    // 0x141921f4a: mov rbx, qword ptr [rbp - 0x250]
    rbx = v12312;

    // 0x141921f51: imul r8, rbx
    r8 = v23898;

    // 0x141921f55: add r14, r8
    r14 = t310;

    // 0x141921f58: mov r8, r15
    r8 = v23854;

    // 0x141921f5b: mov rsi, qword ptr [rbp - 0x2f8]
    rsi = v5280;

    // 0x141921f74: add rdi, rsi
    rdi = v23940;

    // 0x141921f77: mov r10, rdi
    r10 = v23952;

    // 0x141921f96: add r9, rdi
    r9 = v23970;

    // 0x141921f99: imul r9, r11
    r9 = 0x0;

    // 0x141921f9d: add r10, r9
    r10 = v23982;

    // 0x141921fa0: sub rdi, r9
    rdi = v23970;

    // 0x141921fa7: add rdi, r10
    rdi = v23986;

    // 0x141921faa: mov rsi, qword ptr [rbp - 0x300]
    rsi = v5293;

    // 0x141921fb1: sub rsi, rdx
    rsi = t311;

    // 0x141921fbe: add r8, rsi
    r8 = t312;

    // 0x141921fd0: and edx, 1
    rdx = 0x1;

    // 0x1403cb477: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1403cb47c;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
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
    *(uint8_t*)0x7fff001fee77 = t320;
    *(uint8_t*)0x7fff001fee76 = t321;
    *(uint8_t*)0x7fff001fee75 = t322;
    *(uint8_t*)0x7fff001fee74 = t323;
    *(uint8_t*)0x7fff001fee73 = t324;
    *(uint8_t*)0x7fff001fee72 = t325;
    *(uint8_t*)0x7fff001fee71 = t326;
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
    *(uint8_t*)0x7fff001fee97 = t327;
    *(uint8_t*)0x7fff001fee96 = t328;
    *(uint8_t*)0x7fff001fee95 = t329;
    *(uint8_t*)0x7fff001fee94 = t330;
    *(uint8_t*)0x7fff001fee93 = t331;
    *(uint8_t*)0x7fff001fee92 = t332;
    *(uint8_t*)0x7fff001fee91 = t333;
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
    *(uint8_t*)0x7fff001feecf = t334;
    *(uint8_t*)0x7fff001feece = t335;
    *(uint8_t*)0x7fff001feecd = t336;
    *(uint8_t*)0x7fff001feecc = t337;
    *(uint8_t*)0x7fff001feecb = t338;
    *(uint8_t*)0x7fff001feeca = t339;
    *(uint8_t*)0x7fff001feec9 = t340;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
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
    *(uint8_t*)0x7fff001fef2f = t348;
    *(uint8_t*)0x7fff001fef2e = t349;
    *(uint8_t*)0x7fff001fef2d = t350;
    *(uint8_t*)0x7fff001fef2c = t351;
    *(uint8_t*)0x7fff001fef2b = t352;
    *(uint8_t*)0x7fff001fef2a = t353;
    *(uint8_t*)0x7fff001fef29 = t354;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t355;
    *(uint8_t*)0x7fff001fef3e = t356;
    *(uint8_t*)0x7fff001fef3d = t357;
    *(uint8_t*)0x7fff001fef3c = t358;
    *(uint8_t*)0x7fff001fef3b = t359;
    *(uint8_t*)0x7fff001fef3a = t360;
    *(uint8_t*)0x7fff001fef39 = t361;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t362;
    *(uint8_t*)0x7fff001fef46 = t363;
    *(uint8_t*)0x7fff001fef45 = t364;
    *(uint8_t*)0x7fff001fef44 = t365;
    *(uint8_t*)0x7fff001fef43 = t366;
    *(uint8_t*)0x7fff001fef42 = t367;
    *(uint8_t*)0x7fff001fef41 = t368;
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
    *(uint8_t*)0x7fff001fef67 = t369;
    *(uint8_t*)0x7fff001fef66 = t370;
    *(uint8_t*)0x7fff001fef65 = t371;
    *(uint8_t*)0x7fff001fef64 = t372;
    *(uint8_t*)0x7fff001fef63 = t373;
    *(uint8_t*)0x7fff001fef62 = t374;
    *(uint8_t*)0x7fff001fef61 = t375;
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
    *(uint8_t*)0x7fff001fef97 = t376;
    *(uint8_t*)0x7fff001fef96 = t377;
    *(uint8_t*)0x7fff001fef95 = t378;
    *(uint8_t*)0x7fff001fef94 = t379;
    *(uint8_t*)0x7fff001fef93 = t380;
    *(uint8_t*)0x7fff001fef92 = t381;
    *(uint8_t*)0x7fff001fef91 = t382;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t383;
    *(uint8_t*)0x7fff001fef9e = t384;
    *(uint8_t*)0x7fff001fef9d = t385;
    *(uint8_t*)0x7fff001fef9c = t386;
    *(uint8_t*)0x7fff001fef9b = t387;
    *(uint8_t*)0x7fff001fef9a = t388;
    *(uint8_t*)0x7fff001fef99 = t389;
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
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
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

    // 0x1403cb486: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427b573d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xd5;
    *(uint8_t*)0x7fff001fee46 = 0x59;
    *(uint8_t*)0x7fff001fee45 = 0x4;
    *(uint8_t*)0x7fff001fee44 = 0xd3;
    *(uint8_t*)0x7fff001fee43 = 0x5c;
    *(uint8_t*)0x7fff001fee42 = 0x1c;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427b574e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x4e;
    *(uint8_t*)0x7fff001fefde = 0xfd;
    *(uint8_t*)0x7fff001fefdd = 0xe8;
    *(uint8_t*)0x7fff001fefdc = 0x90;
    *(uint8_t*)0x7fff001fefdb = 0xe4;
    *(uint8_t*)0x7fff001fefda = 0xae;
    *(uint8_t*)0x7fff001fefd9 = 0x30;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14191e31d: push rbp
    *(uint8_t*)0x7fff001fee37 = t369;
    *(uint8_t*)0x7fff001fee36 = t370;
    *(uint8_t*)0x7fff001fee35 = t371;
    *(uint8_t*)0x7fff001fee34 = t372;
    *(uint8_t*)0x7fff001fee33 = t373;
    *(uint8_t*)0x7fff001fee32 = t374;
    *(uint8_t*)0x7fff001fee31 = t375;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14191e335: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = t397;
    *(uint8_t*)0x7fff001feaf6 = t398;
    *(uint8_t*)0x7fff001feaf5 = t399;
    *(uint8_t*)0x7fff001feaf4 = t400;
    *(uint8_t*)0x7fff001feaf3 = t401;
    *(uint8_t*)0x7fff001feaf2 = t402;
    *(uint8_t*)0x7fff001feaf1 = t403;
    *(uint64_t*)0x7fff001feaf0 = v2794;

    // 0x14191e350: mov ecx, esi
    *(bytes<0>*)<sym> = t404;

    // 0x14191e352: and ecx, r9d
    *(bytes<0>*)<sym> = t405;

    // 0x14191e355: mov dword ptr [rbp - 0x1dc], ecx
    *(uint8_t*)0x7fff001fec57 = t406;
    *(uint8_t*)0x7fff001fec56 = t407;
    *(uint8_t*)0x7fff001fec55 = t408;
    *(uint8_t*)0x7fff001fec54 = t409;
    *(uint32_t*)0x7fff001fec54 = v2818;

    // 0x14191e35b: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t410;

    // 0x14191e35e: mov ebx, eax
    *(bytes<0>*)<sym> = t411;

    // 0x14191e360: and ebx, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x14191e363: and edx, r9d
    *(bytes<0>*)<sym> = t413;

    // 0x14191e366: lea r14d, [rsi + rax]
    *(bytes<0>*)<sym> = t410;

    // 0x14191e36a: add r14d, -0x24
    *(bytes<0>*)<sym> = t414;

    // 0x14191e36e: and r14d, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x14191e378: mov edi, ecx
    *(bytes<0>*)<sym> = t416;

    // 0x14191e37a: and edi, r9d
    *(bytes<0>*)<sym> = t417;

    // 0x14191e383: mov qword ptr [rbp - 0x310], rsi
    *(uint8_t*)0x7fff001feb27 = t418;
    *(uint8_t*)0x7fff001feb26 = t419;
    *(uint8_t*)0x7fff001feb25 = t420;
    *(uint8_t*)0x7fff001feb24 = t421;
    *(uint8_t*)0x7fff001feb23 = t422;
    *(uint8_t*)0x7fff001feb22 = t423;
    *(uint8_t*)0x7fff001feb21 = t424;
    *(uint64_t*)0x7fff001feb20 = v2811;

    // 0x14191e38e: mov esi, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x14191e391: mov qword ptr [rbp - 0x338], r8
    *(uint8_t*)0x7fff001feaff = t426;
    *(uint8_t*)0x7fff001feafe = t427;
    *(uint8_t*)0x7fff001feafd = t428;
    *(uint8_t*)0x7fff001feafc = t429;
    *(uint8_t*)0x7fff001feafb = t430;
    *(uint8_t*)0x7fff001feafa = t431;
    *(uint8_t*)0x7fff001feaf9 = t432;
    *(uint64_t*)0x7fff001feaf8 = v2910;

    // 0x14191e398: and esi, r9d
    *(bytes<0>*)<sym> = t433;

    // 0x14191e3a1: mov dword ptr [rbp - 0x1e0], esi
    *(uint8_t*)0x7fff001fec53 = t434;
    *(uint8_t*)0x7fff001fec52 = t435;
    *(uint8_t*)0x7fff001fec51 = t436;
    *(uint8_t*)0x7fff001fec50 = t437;
    *(uint32_t*)0x7fff001fec50 = v2931;

    // 0x14191e3a9: cmp ebx, edx
    *(bytes<0>*)<sym> = t438;

    // 0x14191e3af: lea ebx, [rsi + r8]
    *(bytes<0>*)<sym> = t439;

    // 0x14191e3b3: add ecx, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x14191e3b8: and r9d, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x14191e3bd: cmp r14d, 0xffffdc
    *(bytes<0>*)<sym> = t442;

    // 0x14191e3c7: lea r8d, [rdx + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x14191e3cb: dec r8d
    *(bytes<0>*)<sym> = t444;

    // 0x14191e3e6: mov qword ptr [rbp - 0x308], r10
    *(uint8_t*)0x7fff001feb2f = t445;
    *(uint8_t*)0x7fff001feb2e = t446;
    *(uint8_t*)0x7fff001feb2d = t447;
    *(uint8_t*)0x7fff001feb2c = t448;
    *(uint8_t*)0x7fff001feb2b = t449;
    *(uint8_t*)0x7fff001feb2a = t450;
    *(uint8_t*)0x7fff001feb29 = t451;
    *(uint64_t*)0x7fff001feb28 = v3040;

    // 0x14191e3f0: cmp edi, r9d
    *(bytes<0>*)<sym> = t452;

    // 0x14191e3f9: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t453;

    // 0x14191e403: and edi, esi
    *(bytes<0>*)<sym> = t454;

    // 0x14191e405: or edi, r10d
    *(bytes<0>*)<sym> = t455;

    // 0x14191e408: not r8d
    *(bytes<0>*)<sym> = t456;

    // 0x14191e40d: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t457;

    // 0x14191e414: lea ecx, [rdx + rcx]
    *(bytes<0>*)<sym> = t443;

    // 0x14191e41e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t458;

    // 0x14191e428: and r8d, edx
    *(bytes<0>*)<sym> = t459;

    // 0x14191e42b: or r8d, esi
    *(bytes<0>*)<sym> = t460;

    // 0x14191e439: add eax, r11d
    *(bytes<0>*)<sym> = t461;

    // 0x14191e43c: add eax, edi
    *(bytes<0>*)<sym> = t462;

    // 0x14191e43e: add eax, r8d
    *(bytes<0>*)<sym> = t463;

    // 0x14191e441: dec eax
    *(bytes<0>*)<sym> = t464;

    // 0x14191e457: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = t465;
    *(uint8_t*)0x7fff001fed7e = t466;
    *(uint8_t*)0x7fff001fed7d = t467;
    *(uint8_t*)0x7fff001fed7c = t468;
    *(uint8_t*)0x7fff001fed7b = t469;
    *(uint8_t*)0x7fff001fed7a = t470;
    *(uint8_t*)0x7fff001fed79 = t471;
    *(uint64_t*)0x7fff001fed78 = v3218;

    // 0x14191e46d: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x4e;
    *(uint8_t*)0x7fff001fecbe = 0xfd;
    *(uint8_t*)0x7fff001fecbd = 0xe8;
    *(uint8_t*)0x7fff001fecbc = 0x90;
    *(uint8_t*)0x7fff001fecbb = 0xe4;
    *(uint8_t*)0x7fff001fecba = 0xae;
    *(uint8_t*)0x7fff001fecb9 = 0x30;
    *(uint64_t*)0x7fff001fecb8 = v3165;

    // 0x14191e474: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x19b4338524a992b3;

    // 0x14191e47b: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3266;

    // 0x14191e48f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x19b4338524a992b4;

    // 0x14191e4a1: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x7f;
    *(uint8_t*)0x7fff001febd4 = 0xff;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x1f;
    *(uint8_t*)0x7fff001febd1 = 0xee;
    *(uint64_t*)0x7fff001febd0 = v3163;

    // 0x14191e5c6: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t472;
    *(uint8_t*)0x7fff001fed2e = t473;
    *(uint8_t*)0x7fff001fed2d = t474;
    *(uint8_t*)0x7fff001fed2c = t475;
    *(uint8_t*)0x7fff001fed2b = t476;
    *(uint8_t*)0x7fff001fed2a = t477;
    *(uint8_t*)0x7fff001fed29 = t478;
    *(uint64_t*)0x7fff001fed28 = v3631;

    // 0x14191e5cd: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x81;
    *(uint8_t*)0x7fff001fed36 = 0x97;
    *(uint8_t*)0x7fff001fed35 = 0xee;
    *(uint8_t*)0x7fff001fed34 = 0x2c;
    *(uint64_t*)0x7fff001fed30 = v3411;

    // 0x14191e5f2: cmp rbx, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x14191e5f8: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3711;

    // 0x14191e603: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3724;

    // 0x14191e616: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191e61c: mov qword ptr [rbp - 0x278], rax
    *(uint64_t*)0x7fff001febb8 = v3761;

    // 0x14191e639: mov qword ptr [rbp - 0x3b8], rax
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v3792;

    // 0x14191e652: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v3821;

    // 0x14191e665: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3850;

    // 0x14191e67a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x82b745fe13ceb346;

    // 0x14191e68b: mov qword ptr [rbp - 0x200], r15
    *(uint8_t*)0x7fff001fec37 = t480;
    *(uint8_t*)0x7fff001fec36 = t481;
    *(uint8_t*)0x7fff001fec35 = t482;
    *(uint8_t*)0x7fff001fec34 = t483;
    *(uint8_t*)0x7fff001fec33 = t484;
    *(uint8_t*)0x7fff001fec32 = t485;
    *(uint8_t*)0x7fff001fec31 = t486;
    *(uint64_t*)0x7fff001fec30 = v3517;

    // 0x14191e6b4: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = t487;
    *(uint8_t*)0x7fff001fec46 = t488;
    *(uint8_t*)0x7fff001fec45 = t489;
    *(uint8_t*)0x7fff001fec44 = t490;
    *(uint8_t*)0x7fff001fec43 = t491;
    *(uint8_t*)0x7fff001fec42 = t492;
    *(uint8_t*)0x7fff001fec41 = t493;
    *(uint64_t*)0x7fff001fec40 = v3685;

    // 0x14191e6cd: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t494;
    *(uint8_t*)0x7fff001fecc6 = t495;
    *(uint8_t*)0x7fff001fecc5 = t496;
    *(uint8_t*)0x7fff001fecc4 = t497;
    *(uint8_t*)0x7fff001fecc3 = t498;
    *(uint8_t*)0x7fff001fecc2 = t499;
    *(uint8_t*)0x7fff001fecc1 = t500;
    *(uint64_t*)0x7fff001fecc0 = v3973;

    // 0x14191e713: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t501;
    *(uint8_t*)0x7fff001fed96 = t502;
    *(uint8_t*)0x7fff001fed95 = t503;
    *(uint8_t*)0x7fff001fed94 = t504;
    *(uint8_t*)0x7fff001fed93 = t505;
    *(uint8_t*)0x7fff001fed92 = t506;
    *(uint8_t*)0x7fff001fed91 = t507;
    *(uint64_t*)0x7fff001fed90 = v4058;

    // 0x14191e71d: mov qword ptr [rbp - 0x270], rcx
    *(uint64_t*)0x7fff001febc0 = v4076;

    // 0x14191e796: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v3298;

    // 0x14191e7c5: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4187;

    // 0x14191e81b: mov qword ptr [rbp - 0x240], r14
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v4374;

    // 0x14191e8ba: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = t508;
    *(uint8_t*)0x7fff001fed0e = t509;
    *(uint8_t*)0x7fff001fed0d = t510;
    *(uint8_t*)0x7fff001fed0c = t511;
    *(uint8_t*)0x7fff001fed0b = t512;
    *(uint8_t*)0x7fff001fed0a = t513;
    *(uint8_t*)0x7fff001fed09 = t514;
    *(uint64_t*)0x7fff001fed08 = v4460;

    // 0x14191e8e3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t515;
    *(uint8_t*)0x7fff001fed6e = t516;
    *(uint8_t*)0x7fff001fed6d = t517;
    *(uint8_t*)0x7fff001fed6c = t518;
    *(uint8_t*)0x7fff001fed6b = t519;
    *(uint8_t*)0x7fff001fed6a = t520;
    *(uint8_t*)0x7fff001fed69 = t521;
    *(uint64_t*)0x7fff001fed68 = v4505;

    // 0x14191e8fd: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v3296;

    // 0x14191e907: mov qword ptr [rbp - 0x328], r11
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v4642;

    // 0x14191e914: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v4662;

    // 0x14191e968: cmp r10, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x14191e97c: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4783;

    // 0x14191e997: mov qword ptr [rbp - 0x2e8], rdx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v4819;

    // 0x14191e9a1: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v4837;

    // 0x14191e9ae: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t523;
    *(uint8_t*)0x7fff001febc6 = t524;
    *(uint8_t*)0x7fff001febc5 = t525;
    *(uint8_t*)0x7fff001febc4 = t526;
    *(uint8_t*)0x7fff001febc3 = t527;
    *(uint8_t*)0x7fff001febc2 = t528;
    *(uint8_t*)0x7fff001febc1 = t529;
    *(uint64_t*)0x7fff001febc0 = v4857;

    // 0x14191e9b8: mov qword ptr [rbp - 0x250], r14
    *(uint64_t*)0x7fff001febe0 = v4875;

    // 0x14191e9ea: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = t530;
    *(uint8_t*)0x7fff001fea8e = t531;
    *(uint8_t*)0x7fff001fea8d = t532;
    *(uint8_t*)0x7fff001fea8c = t533;
    *(uint8_t*)0x7fff001fea8b = t534;
    *(uint8_t*)0x7fff001fea8a = t535;
    *(uint8_t*)0x7fff001fea89 = t536;
    *(uint64_t*)0x7fff001fea88 = v4918;

    // 0x14191ea00: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t537;

    // 0x14191ea08: and esi, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x14191ea10: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t539;
    *(uint8_t*)0x7fff001febce = t540;
    *(uint8_t*)0x7fff001febcd = t541;
    *(uint8_t*)0x7fff001febcc = t542;
    *(uint8_t*)0x7fff001febcb = t543;
    *(uint8_t*)0x7fff001febca = t544;
    *(uint8_t*)0x7fff001febc9 = t545;
    *(uint64_t*)0x7fff001febc8 = v4933;

    // 0x14191ea1d: cmp dword ptr [rbp - 0x1dc], esi
    *(bytes<0>*)<sym> = t546;

    // 0x14191ea26: add edx, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x14191ea2f: lea r9d, [rdx + rax]
    *(bytes<0>*)<sym> = t548;

    // 0x14191ea3d: and edi, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x14191ea46: add esi, dword ptr [rbp - 0x308]
    *(bytes<0>*)<sym> = t550;

    // 0x14191ea4e: cmp dword ptr [rbp - 0x1e0], edi
    *(bytes<0>*)<sym> = t551;

    // 0x14191ea59: test edx, 0xffffff
    *(bytes<0>*)<sym> = t552;

    // 0x14191ea63: and edi, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x14191ea65: or edi, ebx
    *(bytes<0>*)<sym> = t554;

    // 0x14191ea67: add edi, esi
    *(bytes<0>*)<sym> = t555;

    // 0x14191ea7d: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t556;
    *(uint8_t*)0x7fff001fec4e = t557;
    *(uint8_t*)0x7fff001fec4d = t558;
    *(uint8_t*)0x7fff001fec4c = t559;
    *(uint8_t*)0x7fff001fec4b = t560;
    *(uint8_t*)0x7fff001fec4a = t561;
    *(uint8_t*)0x7fff001fec49 = t562;
    *(uint64_t*)0x7fff001fec48 = v5119;

    // 0x14191ea96: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t563;
    *(uint8_t*)0x7fff001fed56 = t564;
    *(uint8_t*)0x7fff001fed55 = t565;
    *(uint8_t*)0x7fff001fed54 = t566;
    *(uint8_t*)0x7fff001fed53 = t567;
    *(uint8_t*)0x7fff001fed52 = t568;
    *(uint8_t*)0x7fff001fed51 = t569;
    *(uint64_t*)0x7fff001fed50 = v5147;

    // 0x14191eaa1: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0xd5;
    *(uint8_t*)0x7fff001feb1e = 0x59;
    *(uint8_t*)0x7fff001feb1d = 0x4;
    *(uint8_t*)0x7fff001feb1c = 0xd3;
    *(uint8_t*)0x7fff001feb1b = 0x5c;
    *(uint8_t*)0x7fff001feb1a = 0x1c;
    *(uint8_t*)0x7fff001feb19 = 0xe4;
    *(uint64_t*)0x7fff001feb18 = v5162;

    // 0x14191eaad: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t570;
    *(uint8_t*)0x7fff001fed4e = t571;
    *(uint8_t*)0x7fff001fed4d = t572;
    *(uint8_t*)0x7fff001fed4c = t573;
    *(uint8_t*)0x7fff001fed4b = t574;
    *(uint8_t*)0x7fff001fed4a = t575;
    *(uint8_t*)0x7fff001fed49 = t576;
    *(uint64_t*)0x7fff001fed48 = v5175;

    // 0x14191eabc: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t577;
    *(uint8_t*)0x7fff001fed46 = t578;
    *(uint8_t*)0x7fff001fed45 = t579;
    *(uint8_t*)0x7fff001fed44 = t580;
    *(uint8_t*)0x7fff001fed43 = t581;
    *(uint8_t*)0x7fff001fed42 = t582;
    *(uint8_t*)0x7fff001fed41 = t583;
    *(uint64_t*)0x7fff001fed40 = v5188;

    // 0x14191eacb: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint64_t*)0x7fff001fece8 = v5201;

    // 0x14191eada: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x1;
    *(uint8_t*)0x7fff001feb13 = 0x40;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x3d;
    *(uint64_t*)0x7fff001feb10 = v5214;

    // 0x14191eae9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t584;
    *(uint8_t*)0x7fff001fed66 = t585;
    *(uint8_t*)0x7fff001fed65 = t586;
    *(uint8_t*)0x7fff001fed64 = t587;
    *(uint8_t*)0x7fff001fed63 = t588;
    *(uint8_t*)0x7fff001fed62 = t589;
    *(uint8_t*)0x7fff001fed61 = t590;
    *(uint64_t*)0x7fff001fed60 = v5227;

    // 0x14191eaf8: mov qword ptr [rbp - 0x398], rax
    *(uint8_t*)0x7fff001fea9f = t591;
    *(uint8_t*)0x7fff001fea9e = t592;
    *(uint8_t*)0x7fff001fea9d = t593;
    *(uint8_t*)0x7fff001fea9c = t594;
    *(uint8_t*)0x7fff001fea9b = t595;
    *(uint8_t*)0x7fff001fea9a = t596;
    *(uint8_t*)0x7fff001fea99 = t597;
    *(uint64_t*)0x7fff001fea98 = v5240;

    // 0x14191eb07: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v5253;

    // 0x14191eb0e: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t598;

    // 0x14191eb16: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t599;
    *(uint8_t*)0x7fff001fed76 = t600;
    *(uint8_t*)0x7fff001fed75 = t601;
    *(uint8_t*)0x7fff001fed74 = t602;
    *(uint8_t*)0x7fff001fed73 = t373;
    *(uint8_t*)0x7fff001fed72 = t374;
    *(uint8_t*)0x7fff001fed71 = t375;
    *(uint64_t*)0x7fff001fed70 = v5267;

    // 0x14191eb25: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v5280;

    // 0x14191eb34: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = t603;
    *(uint8_t*)0x7fff001feb36 = t604;
    *(uint8_t*)0x7fff001feb35 = t605;
    *(uint8_t*)0x7fff001feb34 = t606;
    *(uint8_t*)0x7fff001feb33 = t607;
    *(uint8_t*)0x7fff001feb32 = t608;
    *(uint8_t*)0x7fff001feb31 = t609;
    *(uint64_t*)0x7fff001feb30 = v5293;

    // 0x14191eb4c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t610;
    *(uint8_t*)0x7fff001fecf6 = t611;
    *(uint8_t*)0x7fff001fecf5 = t612;
    *(uint8_t*)0x7fff001fecf4 = t613;
    *(uint8_t*)0x7fff001fecf3 = t614;
    *(uint8_t*)0x7fff001fecf2 = t615;
    *(uint8_t*)0x7fff001fecf1 = t616;
    *(uint64_t*)0x7fff001fecf0 = v5310;

    // 0x14191eb69: mov qword ptr [rbp - 0x3a0], rax
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v5343;

    // 0x14191ebaa: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5396;

    // 0x14191ebba: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v5440;

    // 0x14191ebc7: cmp cl, 7
    *(bytes<0>*)<sym> = 0xff;

    // 0x14191ebce: cmp dl, bl
    *(bytes<0>*)<sym> = 0x7;

    // 0x14191ebd2: cmp dl, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14191ebd7: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t617;

    // 0x14191ebde: lea ecx, [rdi + 4]
    *(bytes<0>*)<sym> = t618;

    // 0x14191ebe8: mov r9d, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x14191ebf8: cmp r8b, 3
    *(bytes<0>*)<sym> = t620;

    // 0x14191ebff: cmp dil, 7
    *(bytes<0>*)<sym> = 0xfa;

    // 0x14191ec0d: cmp r9b, r8b
    *(bytes<0>*)<sym> = t621;

    // 0x14191ec17: test al, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x14191ec70: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v5759;

    // 0x14191ec91: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ec9b: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ecb9: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5807;

    // 0x14191ed00: cmp si, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ed0e: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v5854;

    // 0x14191ed19: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ed36: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ed4c: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191edd2: mov dword ptr [rbp - 0x238], r10d
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x14191edfa: mov qword ptr [rbp - 0x1c8], rdx
    *(uint64_t*)0x7fff001fec68 = v6390;

    // 0x14191ee11: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ee37: mov qword ptr [rbp - 0x1a8], r13
    *(uint64_t*)0x7fff001fec88 = v6487;

    // 0x14191ee5a: mov qword ptr [rbp - 0x1c0], rdx
    *(uint64_t*)0x7fff001fec70 = v6528;

    // 0x14191ee70: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x2a7;

    // 0x14191ee7c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6579;

    // 0x14191ee80: mov qword ptr [rbp - 0x1a0], r14
    *(uint64_t*)0x7fff001fec90 = v6450;

    // 0x14191ee9c: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6512;

    // 0x14191eea5: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v6647;

    // 0x14191eeaf: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191eecc: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ef01: cmp dword ptr [rbp - 0xa8], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ef0b: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ef4f: cmp word ptr [rbp - 0x20], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ef6d: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191ef7b: cmp dx, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191efa1: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191f066: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x350;

    // 0x14191f087: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v7290;

    // 0x14191f090: cmp r15w, si
    *(bytes<0>*)<sym> = 0x200;

    // 0x14191f0da: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7407;

    // 0x14191f0fc: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7474;

    // 0x14191f12f: mov dword ptr [rbp - 0x1a8], r11d
    *(uint32_t*)0x7fff001fec88 = 0x1ae;

    // 0x14191f13a: mov dword ptr [rbp - 0x1c8], r11d
    *(uint32_t*)0x7fff001fec68 = 0x35;

    // 0x14191f14a: cmp dword ptr [rbp - 0x94], r11d
    *(bytes<0>*)<sym> = 0xfffffe5c;

    // 0x14191f170: cmp bx, r13w
    *(bytes<0>*)<sym> = 0xfda4;

    // 0x14191f178: mov dword ptr [rbp - 0x1d0], r10d
    *(uint32_t*)0x7fff001fec60 = 0x0;

    // 0x14191f1a7: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191f1ba: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191f1c7: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v7741;

    // 0x14191f221: cmp r12w, r13w
    *(bytes<0>*)<sym> = 0xffdf;

    // 0x14191f228: mov dword ptr [rbp - 0x1c0], ebx
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x14191f231: test dword ptr [rbp - 0x158], 0x3ff
    *(bytes<0>*)<sym> = 0x21;

    // 0x14191f23f: mov dword ptr [rbp - 0x1b0], r8d
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x14191f24f: cmp r9w, cx
    *(bytes<0>*)<sym> = 0xfe3f;

    // 0x14191f25d: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x3c2;

    // 0x14191f265: mov dword ptr [rbp - 0x158], ebx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x14191f283: cmp r12w, si
    *(bytes<0>*)<sym> = 0x3e;

    // 0x14191f28a: mov dword ptr [rbp - 0x1a0], ecx
    *(uint32_t*)0x7fff001fec90 = 0x1;

    // 0x14191f296: mov dword ptr [rbp - 0x198], r9d
    *(uint32_t*)0x7fff001fec98 = 0x1;

    // 0x14191f2b9: mov dword ptr [rbp - 0x1b8], r15d
    *(uint32_t*)0x7fff001fec78 = 0xa;

    // 0x14191f2de: cmp word ptr [rbp - 0x1a8], si
    *(bytes<0>*)<sym> = 0xff7d;

    // 0x14191f313: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8241;

    // 0x14191f363: cmp si, cx
    *(bytes<0>*)<sym> = 0x27d;

    // 0x14191f36c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8381;

    // 0x14191f397: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x67;

    // 0x14191f3a2: cmp dword ptr [rbp - 0x38], eax
    *(bytes<0>*)<sym> = 0xfffffe06;

    // 0x14191f3ba: cmp word ptr [rbp - 0x3c], r14w
    *(bytes<0>*)<sym> = 0xfdfa;

    // 0x14191f3e5: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0xfff8;

    // 0x14191f40d: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x138;

    // 0x14191f428: cmp r11w, di
    *(bytes<0>*)<sym> = 0xfec8;

    // 0x14191f43c: cmp word ptr [rbp - 0x80], bx
    *(bytes<0>*)<sym> = 0xfec9;

    // 0x14191f447: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x5;

    // 0x14191f454: cmp r12w, di
    *(bytes<0>*)<sym> = 0xfffb;

    // 0x14191f4c5: cmp r15w, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x2fe;

    // 0x14191f4fd: cmp dword ptr [rbp - 0x10], edx
    *(bytes<0>*)<sym> = 0x1af;

    // 0x14191f50d: cmp cx, di
    *(bytes<0>*)<sym> = 0xfe51;

    // 0x14191f538: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x3b3;

    // 0x14191f54e: cmp r8w, di
    *(bytes<0>*)<sym> = 0xffb3;

    // 0x14191f5fa: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v9346;

    // 0x14191f5fe: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0xffffff26;

    // 0x14191f650: cmp edx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x5fa000;

    // 0x14191f676: cmp dword ptr [rbp - 0xb0], r9d
    *(bytes<0>*)<sym> = 0xffffff3d;

    // 0x14191f68f: cmp dword ptr [rbp - 0x80], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191f69a: cmp r15w, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191f6bd: cmp edi, edx
    *(bytes<0>*)<sym> = 0x1c2000;

    // 0x14191f6d2: cmp esi, edx
    *(bytes<0>*)<sym> = 0x4c;

    // 0x14191f6da: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x4c;

    // 0x14191f714: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x9b;

    // 0x14191f722: cmp bx, 0x40
    *(bytes<0>*)<sym> = 0x9b;

    // 0x14191f784: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v9932;

    // 0x14191f795: cmp r8w, si
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x14191f79e: cmp cx, ax
    *(bytes<0>*)<sym> = 0x62;

    // 0x14191f7ca: lea r11d, [rdi + rsi]
    *(bytes<0>*)<sym> = t622;

    // 0x14191f7da: mov r14d, esi
    *(bytes<0>*)<sym> = t623;

    // 0x14191f7e8: lea edx, [r9 + r14]
    *(bytes<0>*)<sym> = t624;

    // 0x14191f7f6: cmp byte ptr [rbp - 0x64], al
    *(bytes<0>*)<sym> = t625;

    // 0x14191f801: cmp r11b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191f80b: mov eax, edx
    *(bytes<0>*)<sym> = t626;

    // 0x14191f812: mov ecx, edx
    *(bytes<0>*)<sym> = t627;

    // 0x14191f82b: cmp r14b, al
    *(bytes<0>*)<sym> = t628;

    // 0x14191f835: test r9b, 7
    *(bytes<0>*)<sym> = t629;

    // 0x14191f843: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191f84d: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191f8bf: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x82b745fe13ceb345;

    // 0x14191f8c2: setb byte ptr [rbp - 0x94]
    *(uint8_t*)0x7fff001fed9c = 0x1;

    // 0x14191f8f8: mov qword ptr [rbp - 0x238], r11
    *(uint8_t*)0x7fff001febff = 0xfe;
    *(uint8_t*)0x7fff001febfe = 0x31;
    *(uint8_t*)0x7fff001febfd = 0x9;
    *(uint8_t*)0x7fff001febfc = 0x99;
    *(uint8_t*)0x7fff001febfb = 0xd6;
    *(uint8_t*)0x7fff001febfa = 0xcc;
    *(uint8_t*)0x7fff001febf9 = 0x5c;
    *(uint64_t*)0x7fff001febf8 = v10478;

    // 0x14191f933: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x39;
    *(uint8_t*)0x7fff001fec7e = 0xde;
    *(uint8_t*)0x7fff001fec7d = 0xc2;
    *(uint8_t*)0x7fff001fec7c = 0xd9;
    *(uint8_t*)0x7fff001fec7b = 0x6f;
    *(uint8_t*)0x7fff001fec7a = 0xfd;
    *(uint8_t*)0x7fff001fec79 = 0xfb;
    *(uint64_t*)0x7fff001fec78 = v10564;

    // 0x14191f95b: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x40;
    *(uint8_t*)0x7fff001fec82 = 0x27;
    *(uint8_t*)0x7fff001fec81 = 0xc2;
    *(uint64_t*)0x7fff001fec80 = v10602;

    // 0x14191f98c: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x5;
    *(uint64_t*)0x7fff001fec88 = v10660;

    // 0x14191f9a0: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v10693;

    // 0x14191f9fb: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191fa0e: mov byte ptr [rsi + rax], dl
    *(uint8_t*)0x7fff001feae8 = t630;
    *(uint8_t*)0x7fff001feae8 = t630;

    // 0x14191fa31: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191fa39: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191fb30: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xb4;
    *(uint8_t*)0x7fff001fecde = 0x5a;
    *(uint8_t*)0x7fff001fecdd = 0xb1;
    *(uint8_t*)0x7fff001fecdc = 0x73;
    *(uint8_t*)0x7fff001fecdb = 0x71;
    *(uint8_t*)0x7fff001fecda = 0x15;
    *(uint8_t*)0x7fff001fecd9 = 0xdc;
    *(uint64_t*)0x7fff001fecd8 = v11171;

    // 0x14191fb85: cmp r11, rax
    *(bytes<0>*)<sym> = 0x819a27e98bb3b4b;

    // 0x14191fb92: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11287;

    // 0x14191fbbb: movzx ecx, byte ptr [rdx + rcx]
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x14191fbbf: mov dword ptr [rbp - 0x170], ecx
    *(uint8_t*)0x7fff001fecc3 = t632;
    *(uint8_t*)0x7fff001fecc2 = t633;
    *(uint8_t*)0x7fff001fecc1 = t634;
    *(uint32_t*)0x7fff001fecc0 = v11330;

    // 0x14191fbf8: and r11d, eax
    *(bytes<0>*)<sym> = t635;

    // 0x14191fbfb: mov qword ptr [rbp - 0x180], r11
    *(uint8_t*)0x7fff001fecb7 = t636;
    *(uint8_t*)0x7fff001fecb6 = t637;
    *(uint8_t*)0x7fff001fecb5 = t638;
    *(uint8_t*)0x7fff001fecb4 = t639;
    *(uint8_t*)0x7fff001fecb3 = t640;
    *(uint8_t*)0x7fff001fecb2 = t641;
    *(uint8_t*)0x7fff001fecb1 = t642;
    *(uint64_t*)0x7fff001fecb0 = v11385;

    // 0x14191fc10: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t643;
    *(uint8_t*)0x7fff001fec66 = t644;
    *(uint8_t*)0x7fff001fec65 = t645;
    *(uint8_t*)0x7fff001fec64 = t646;
    *(uint8_t*)0x7fff001fec63 = t647;
    *(uint8_t*)0x7fff001fec62 = t648;
    *(uint8_t*)0x7fff001fec61 = t649;
    *(uint64_t*)0x7fff001fec60 = v11414;

    // 0x14191fc68: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = 0x2b;
    *(uint8_t*)0x7fff001fec6e = 0x95;
    *(uint8_t*)0x7fff001fec6d = 0x5d;
    *(uint8_t*)0x7fff001fec6c = 0x65;
    *(uint8_t*)0x7fff001fec6b = 0x71;
    *(uint8_t*)0x7fff001fec6a = 0x10;
    *(uint8_t*)0x7fff001fec69 = 0x3f;
    *(uint64_t*)0x7fff001fec68 = v11517;

    // 0x14191fcd0: mov qword ptr [rbp - 0x1c0], r14
    *(uint8_t*)0x7fff001fec77 = 0x92;
    *(uint8_t*)0x7fff001fec76 = 0x2b;
    *(uint8_t*)0x7fff001fec75 = 0x2d;
    *(uint8_t*)0x7fff001fec74 = 0x4e;
    *(uint8_t*)0x7fff001fec73 = 0x19;
    *(uint8_t*)0x7fff001fec72 = 0xe5;
    *(uint8_t*)0x7fff001fec71 = 0xa7;
    *(uint64_t*)0x7fff001fec70 = v11630;

    // 0x14191fd3e: mov ecx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x14191fd99: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t651;
    *(uint8_t*)0x7fff001fec46 = t652;
    *(uint8_t*)0x7fff001fec45 = t653;
    *(uint8_t*)0x7fff001fec44 = t654;
    *(uint8_t*)0x7fff001fec43 = t655;
    *(uint8_t*)0x7fff001fec42 = t656;
    *(uint8_t*)0x7fff001fec41 = t657;
    *(uint64_t*)0x7fff001fec40 = v11871;

    // 0x14191fdad: mov byte ptr [rbp - 0x95], cl
    *(uint8_t*)0x7fff001fed9b = 0x84;

    // 0x14191fe0b: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = t658;
    *(uint8_t*)0x7fff001fec36 = t659;
    *(uint8_t*)0x7fff001fec35 = t660;
    *(uint8_t*)0x7fff001fec34 = t661;
    *(uint8_t*)0x7fff001fec33 = t662;
    *(uint8_t*)0x7fff001fec32 = t663;
    *(uint8_t*)0x7fff001fec31 = t664;
    *(uint64_t*)0x7fff001fec30 = v12010;

    // 0x14191fe7c: mov qword ptr [rbp - 0x378], r9
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v12116;

    // 0x14191fe83: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v12125;

    // 0x14191fe91: mov qword ptr [rbp - 0x390], r14
    *(uint8_t*)0x7fff001feaa7 = t665;
    *(uint8_t*)0x7fff001feaa6 = t666;
    *(uint8_t*)0x7fff001feaa5 = t667;
    *(uint8_t*)0x7fff001feaa4 = t668;
    *(uint8_t*)0x7fff001feaa3 = t669;
    *(uint8_t*)0x7fff001feaa2 = t670;
    *(uint8_t*)0x7fff001feaa1 = t671;
    *(uint64_t*)0x7fff001feaa0 = v12158;

    // 0x14191fed5: mov qword ptr [rbp - 0x388], rbx
    *(uint8_t*)0x7fff001feaaf = t672;
    *(uint8_t*)0x7fff001feaae = t673;
    *(uint8_t*)0x7fff001feaad = t674;
    *(uint8_t*)0x7fff001feaac = t675;
    *(uint8_t*)0x7fff001feaab = t676;
    *(uint8_t*)0x7fff001feaaa = t677;
    *(uint8_t*)0x7fff001feaa9 = t678;
    *(uint64_t*)0x7fff001feaa8 = v12229;

    // 0x14191ff32: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v12312;

    // 0x14191ff40: mov qword ptr [rbp - 0x380], rdi
    *(uint8_t*)0x7fff001feab7 = t679;
    *(uint8_t*)0x7fff001feab6 = t680;
    *(uint8_t*)0x7fff001feab5 = t681;
    *(uint8_t*)0x7fff001feab4 = t682;
    *(uint8_t*)0x7fff001feab3 = t683;
    *(uint8_t*)0x7fff001feab2 = t684;
    *(uint8_t*)0x7fff001feab1 = t685;
    *(uint64_t*)0x7fff001feab0 = v12334;

    // 0x14191ff4d: add r10d, edx
    *(bytes<0>*)<sym> = t686;

    // 0x14191ff50: add r10d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t687;

    // 0x14191ff5a: and ecx, edx
    *(bytes<0>*)<sym> = t688;

    // 0x14191ff5c: add ecx, ecx
    *(bytes<0>*)<sym> = t689;

    // 0x14191ff61: sub r10d, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x14191ff7e: and eax, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x14191ff80: and r10d, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x14191ff83: cmp eax, edx
    *(bytes<0>*)<sym> = t693;

    // 0x14191ff89: adc ecx, 0
    *(bytes<0>*)<sym> = t694;

    // 0x14191ff8c: cmp eax, r10d
    *(bytes<0>*)<sym> = t695;

    // 0x14191ff8f: sbb ecx, 0
    *(bytes<0>*)<sym> = t696;

    // 0x14191ffc8: mov qword ptr [rbp - 0x368], rax
    *(uint8_t*)0x7fff001feacf = t697;
    *(uint8_t*)0x7fff001feace = t698;
    *(uint8_t*)0x7fff001feacd = t699;
    *(uint8_t*)0x7fff001feacc = t700;
    *(uint8_t*)0x7fff001feacb = t701;
    *(uint8_t*)0x7fff001feaca = t702;
    *(uint8_t*)0x7fff001feac9 = t703;
    *(uint64_t*)0x7fff001feac8 = v12525;

    // 0x141920002: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = t704;
    *(uint8_t*)0x7fff001fead6 = t705;
    *(uint8_t*)0x7fff001fead5 = t706;
    *(uint8_t*)0x7fff001fead4 = t707;
    *(uint8_t*)0x7fff001fead3 = t708;
    *(uint8_t*)0x7fff001fead2 = t709;
    *(uint8_t*)0x7fff001fead1 = t710;
    *(uint64_t*)0x7fff001fead0 = v12582;

    // 0x14192004b: mov qword ptr [rbp - 0x370], r9
    *(uint8_t*)0x7fff001feac7 = 0xa;
    *(uint8_t*)0x7fff001feac6 = 0x24;
    *(uint8_t*)0x7fff001feac5 = 0xcf;
    *(uint8_t*)0x7fff001feac4 = 0x63;
    *(uint8_t*)0x7fff001feac3 = 0x8d;
    *(uint8_t*)0x7fff001feac2 = 0xc7;
    *(uint8_t*)0x7fff001feac1 = 0x60;
    *(uint64_t*)0x7fff001feac0 = v12666;

    // 0x1419200d3: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x34;
    *(uint8_t*)0x7fff001feda2 = 0x1c;
    *(uint8_t*)0x7fff001feda1 = 0xa2;
    *(uint32_t*)0x7fff001feda0 = 0x341ca230;

    // 0x1419200e7: mov dword ptr [rbp - 0xb0], edx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x10;

    // 0x1419200fd: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint64_t*)0x7fff001fec08 = v12915;

    // 0x141920104: mov qword ptr [rbp - 0x230], rdi
    *(uint64_t*)0x7fff001fec00 = v12695;

    // 0x14192012d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v12980;

    // 0x141920131: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v12714;

    // 0x141920167: cmp byte ptr [rbp - 0x110], r9b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x141920172: cmp cl, r13b
    *(bytes<0>*)<sym> = 0xfe;

    // 0x1419201a2: cmp sil, r13b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x1419201c6: cmp dil, dl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1419201cf: test r10b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1419201dd: cmp r11b, r15b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1419201e6: test r14b, 7
    *(bytes<0>*)<sym> = 0x4;

    // 0x1419201fb: cmp r13b, r15b
    *(bytes<0>*)<sym> = 0xfb;

    // 0x141920201: test r8b, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x141920275: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141920284: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419202a2: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v13510;

    // 0x1419202d7: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419202f0: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141920314: cmp r8w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14192032e: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419203d8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v14079;

    // 0x14192041d: cmp r10w, r13w
    *(bytes<0>*)<sym> = 0xfd4c;

    // 0x141920424: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14127;

    // 0x14192043a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v14229;

    // 0x14192044a: mov qword ptr [rbp - 0x130], r13
    *(uint64_t*)0x7fff001fed00 = v14252;

    // 0x141920461: cmp dx, r13w
    *(bytes<0>*)<sym> = 0xfd61;

    // 0x141920472: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x29f;

    // 0x1419204b6: cmp dword ptr [rbp - 0xe8], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419204bf: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419204ee: cmp word ptr [rbp - 0x70], r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141920510: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14192051f: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141920543: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141920582: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v14698;

    // 0x1419205bb: cmp cx, ax
    *(bytes<0>*)<sym> = 0xfe2b;

    // 0x1419205d1: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x1d5;

    // 0x1419205e5: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint64_t*)0x7fff001fed38 = v14846;

    // 0x141920661: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v15031;

    // 0x14192067c: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v15073;

    // 0x14192069f: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v15134;

    // 0x1419206cc: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v14902;

    // 0x1419206df: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x20a;

    // 0x1419206fb: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v15259;

    // 0x141920705: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v15277;

    // 0x141920735: cmp r8w, di
    *(bytes<0>*)<sym> = 0x14c;

    // 0x14192073c: mov dword ptr [rbp - 0x120], eax
    *(uint32_t*)0x7fff001fed10 = 0x1;

    // 0x14192075e: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v15400;

    // 0x141920783: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v15453;

    // 0x14192079f: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v15489;

    // 0x1419207b2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v15520;

    // 0x1419207d7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15585;

    // 0x1419207e5: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15605;

    // 0x1419207f7: cmp r12w, word ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0xffd8;

    // 0x14192080c: cmp word ptr [rbp - 0x48], si
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x141920821: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15716;

    // 0x14192084e: mov dword ptr [rbp - 0x210], r9d
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x141920868: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v15812;

    // 0x141920878: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v15844;

    // 0x141920881: mov qword ptr [rbp - 0x208], rdi
    *(uint64_t*)0x7fff001fec28 = v15861;

    // 0x14192088a: cmp si, r10w
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x141920891: mov qword ptr [rbp - 0x218], rdx
    *(uint64_t*)0x7fff001fec18 = v15894;

    // 0x1419208a4: cmp r12w, di
    *(bytes<0>*)<sym> = 0x1a0;

    // 0x1419208ab: mov dword ptr [rbp - 0x168], ebx
    *(uint32_t*)0x7fff001fecc8 = 0x1;

    // 0x1419208cc: cmp bx, di
    *(bytes<0>*)<sym> = 0x340;

    // 0x1419208d6: mov dword ptr [rbp - 0x2b0], r8d
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x1;
    *(uint32_t*)0x7fff001feb80 = 0x1;

    // 0x141920951: mov dword ptr [rbp - 0x2c4], r8d
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint32_t*)0x7fff001feb6c = 0x0;

    // 0x141920964: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x1;
    *(uint64_t*)0x7fff001feae0 = v16154;

    // 0x14192096e: mov dword ptr [rbp - 0x294], r12d
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x89;
    *(uint8_t*)0x7fff001feb9c = 0x25;
    *(uint32_t*)0x7fff001feb9c = 0x8925;

    // 0x141920978: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v16187;

    // 0x141920984: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v16208;

    // 0x141920990: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v16233;

    // 0x14192099e: mov dword ptr [rbp - 0x2b8], edx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x1419209a6: mov dword ptr [rbp - 0x2b4], eax
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0xd;
    *(uint8_t*)0x7fff001feb7c = 0xd5;
    *(uint32_t*)0x7fff001feb7c = 0xdd5;

    // 0x1419209ce: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v16323;

    // 0x1419209d5: mov dword ptr [rbp - 0x2dc], edx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x1;
    *(uint32_t*)0x7fff001feb54 = 0x1;

    // 0x1419209e4: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v16349;

    // 0x141920a08: mov dword ptr [rbp - 0x2d8], esi
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint8_t*)0x7fff001feb58 = 0xf;
    *(uint32_t*)0x7fff001feb58 = 0xf;

    // 0x141920a13: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x1;
    *(uint64_t*)0x7fff001fead8 = v16419;

    // 0x141920a22: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x1;
    *(uint8_t*)0x7fff001feba0 = 0xe1;
    *(uint32_t*)0x7fff001feba0 = 0x1e1;

    // 0x141920a33: mov dword ptr [rbp - 0x2cc], edx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x1a;
    *(uint32_t*)0x7fff001feb64 = 0x1a;

    // 0x141920a3f: mov dword ptr [rbp - 0x2d4], eax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x34;
    *(uint32_t*)0x7fff001feb5c = 0x34;

    // 0x141920a56: cmp word ptr [rbp - 0xa0], cx
    *(bytes<0>*)<sym> = 0xfd60;

    // 0x141920a62: mov dword ptr [rbp - 0x2ac], eax
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x141920a74: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x2a0;

    // 0x141920a81: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x141920ab9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16635;

    // 0x141920ad9: cmp ax, si
    *(bytes<0>*)<sym> = 0xfdc0;

    // 0x141920ae0: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v16688;

    // 0x141920af3: cmp si, r11w
    *(bytes<0>*)<sym> = 0x100;

    // 0x141920b02: mov dword ptr [rbp - 0x2c8], ebx
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0xa0;
    *(uint32_t*)0x7fff001feb68 = 0xa0;

    // 0x141920b0b: mov dword ptr [rbp - 0x2d0], ebx
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x14;
    *(uint8_t*)0x7fff001feb60 = 0x0;
    *(uint32_t*)0x7fff001feb60 = 0x1400;

    // 0x141920b23: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v16794;

    // 0x141920b2e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v16814;

    // 0x141920b39: mov dword ptr [rbp - 0x2bc], edx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x1;
    *(uint8_t*)0x7fff001feb74 = 0xc2;
    *(uint32_t*)0x7fff001feb74 = 0x1c2;

    // 0x141920b42: mov dword ptr [rbp - 0x2c0], edx
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x38;
    *(uint8_t*)0x7fff001feb70 = 0x40;
    *(uint32_t*)0x7fff001feb70 = 0x3840;

    // 0x141920b5d: cmp word ptr [rbp - 0x110], cx
    *(bytes<0>*)<sym> = 0xffe5;

    // 0x141920b69: mov dword ptr [rbp - 0x28c], eax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x141920b7e: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x3e5;

    // 0x141920b87: mov dword ptr [rbp - 0x288], ebx
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x141920bae: cmp cx, di
    *(bytes<0>*)<sym> = 0xfdc0;

    // 0x141920bc5: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141920c12: mov dword ptr [rbp - 0x298], eax
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x15;
    *(uint32_t*)0x7fff001feb98 = 0x15;

    // 0x141920c29: mov dword ptr [rbp - 0x29c], edx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0xe;
    *(uint32_t*)0x7fff001feb94 = 0xe;

    // 0x141920c3a: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x1c;
    *(uint64_t*)0x7fff001fec20 = v17233;

    // 0x141920c47: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x1;
    *(uint8_t*)0x7fff001feb90 = 0x65;
    *(uint32_t*)0x7fff001feb90 = 0x165;

    // 0x141920c52: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x2c;
    *(uint64_t*)0x7fff001fec28 = v17266;

    // 0x141920c5e: mov dword ptr [rbp - 0x15c], edx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x48;
    *(uint8_t*)0x7fff001fecd4 = 0xa0;
    *(uint32_t*)0x7fff001fecd4 = 0x48a0;

    // 0x141920c69: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x2f9;

    // 0x141920c70: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v17329;

    // 0x141920c80: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0xff99;

    // 0x141920c87: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v17359;

    // 0x141920c94: mov dword ptr [rbp - 0x2a4], edi
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x1;
    *(uint32_t*)0x7fff001feb8c = 0x1;

    // 0x141920ca6: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x1b8;

    // 0x141920cb1: mov dword ptr [rbp - 0x280], r12d
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x141920cca: cmp ax, cx
    *(bytes<0>*)<sym> = 0x248;

    // 0x141920cd1: mov dword ptr [rbp - 0x27c], esi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint32_t*)0x7fff001febb4 = 0x1;

    // 0x141920ce3: mov dword ptr [rbp - 0x284], esi
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x3;
    *(uint8_t*)0x7fff001febac = 0xdc;
    *(uint32_t*)0x7fff001febac = 0x3dc;

    // 0x141920ceb: cmp word ptr [rbp - 0xa8], cx
    *(bytes<0>*)<sym> = 0x2db;

    // 0x141920cf9: mov dword ptr [rbp - 0x160], esi
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint8_t*)0x7fff001fecd0 = 0x1;
    *(uint32_t*)0x7fff001fecd0 = 0x1;

    // 0x141920d02: test dword ptr [rbp - 0x294], 0x3ff
    *(bytes<0>*)<sym> = 0x125;

    // 0x141920d97: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v17727;

    // 0x141920dba: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17782;

    // 0x141920ded: cmp word ptr [rbp - 0x2b8], si
    *(bytes<0>*)<sym> = 0xfe2b;

    // 0x141920e16: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x1d5;

    // 0x141920e28: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x141920e4b: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141920e88: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x207;

    // 0x141920e98: cmp r10w, ax
    *(bytes<0>*)<sym> = 0xfdf9;

    // 0x141920ea3: cmp word ptr [rbp - 0x110], ax
    *(bytes<0>*)<sym> = 0xfff7;

    // 0x141920eb9: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x9;

    // 0x141920f21: cmp dx, ax
    *(bytes<0>*)<sym> = 0x280;

    // 0x141920f4c: cmp si, dx
    *(bytes<0>*)<sym> = 0xfde0;

    // 0x141920f70: cmp r8w, dx
    *(bytes<0>*)<sym> = 0xffc0;

    // 0x141920f85: cmp r11w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141920fd3: cmp si, ax
    *(bytes<0>*)<sym> = 0xa0;

    // 0x141920ff1: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141921023: cmp cx, r11w
    *(bytes<0>*)<sym> = 0x17c;

    // 0x141921068: cmp dx, bx
    *(bytes<0>*)<sym> = 0xfe98;

    // 0x1419210b4: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0xa8;

    // 0x1419210c4: cmp word ptr [rbp - 0x48], cx
    *(bytes<0>*)<sym> = 0xfe5c;

    // 0x1419210f7: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18938;

    // 0x141921165: cmp di, dx
    *(bytes<0>*)<sym> = 0xfc7e;

    // 0x14192116f: cmp cx, dx
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x14192119a: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v18996;

    // 0x1419211cb: cmp si, dx
    *(bytes<0>*)<sym> = 0xfcdb;

    // 0x1419211de: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x325;

    // 0x141921203: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14192121d: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141921322: mov dword ptr [rbp - 0x38], eax
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0xc;

    // 0x141921337: mov dword ptr [rbp - 0x70], ecx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x16;

    // 0x141921341: mov dword ptr [rbp - 0x10], r10d
    *(uint32_t*)0x7fff001fee20 = 0x160;

    // 0x141921359: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x11;

    // 0x141921383: mov dword ptr [rbp - 0x58], eax
    *(uint32_t*)0x7fff001fedd8 = 0x240;

    // 0x1419213a0: cmp bx, r9w
    *(bytes<0>*)<sym> = 0xfe90;

    // 0x1419213dc: cmp dx, bx
    *(bytes<0>*)<sym> = 0xfe0d;

    // 0x1419213f0: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x1f3;

    // 0x141921434: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x5;

    // 0x14192143d: cmp dword ptr [rbp - 0xf0], eax
    *(bytes<0>*)<sym> = 0xff894000;

    // 0x141921447: cmp edi, eax
    *(bytes<0>*)<sym> = 0xff8ea000;

    // 0x14192146c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v20215;

    // 0x141921484: cmp word ptr [rbp - 0x20], cx
    *(bytes<0>*)<sym> = 0xfc2d;

    // 0x1419214a3: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x3d3;

    // 0x1419214b4: cmp di, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419214dd: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14192154d: cmp si, cx
    *(bytes<0>*)<sym> = 0xff10;

    // 0x141921563: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0xf0;

    // 0x14192157f: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x4b;
    *(uint32_t*)0x7fff001fee04 = 0x4b;

    // 0x141921591: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v20636;

    // 0x1419215e9: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x8;

    // 0x14192160f: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x19;

    // 0x141921642: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0xa;

    // 0x14192165b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v20904;

    // 0x14192166a: cmp word ptr [rbp - 0x50], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x14192167b: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x13;

    // 0x141921692: cmp si, ax
    *(bytes<0>*)<sym> = 0xfe80;

    // 0x1419216ac: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x2a0;

    // 0x1419216c0: mov dword ptr [rbp - 0x220], ecx
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x1;
    *(uint32_t*)0x7fff001fec10 = 0x147;

    // 0x1419216cd: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v21094;

    // 0x1419216db: cmp ax, r14w
    *(bytes<0>*)<sym> = 0x154;

    // 0x1419216e2: mov dword ptr [rbp - 0x188], ecx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x1;

    // 0x1419216ea: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x200;

    // 0x1419216f1: mov dword ptr [rbp - 0x228], eax
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x141921733: mov dword ptr [rbp - 0x110], r8d
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x141921745: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0xc;

    // 0x141921756: mov dword ptr [rbp - 0xf0], ecx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x16;

    // 0x14192176a: mov dword ptr [rbp - 0x128], r8d
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x1a;

    // 0x141921775: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x1;
    *(uint32_t*)0x7fff001fed68 = 0x138;

    // 0x14192177e: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x27;
    *(uint32_t*)0x7fff001fecf8 = 0x2700;

    // 0x141921786: mov dword ptr [rbp - 0x130], ecx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x2;
    *(uint32_t*)0x7fff001fed00 = 0x2cc;

    // 0x1419217a0: mov dword ptr [rbp - 0x114], r14d
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x1;
    *(uint8_t*)0x7fff001fed1c = 0x67;
    *(uint32_t*)0x7fff001fed1c = 0x167;

    // 0x1419217a9: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x2;
    *(uint32_t*)0x7fff001fed60 = 0x2cc;

    // 0x1419217c5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21447;

    // 0x1419217da: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x1;
    *(uint64_t*)0x7fff001fedb0 = v21466;

    // 0x1419217de: shr dword ptr [rbp - 0x50], 5
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x9;

    // 0x1419217ee: mov dword ptr [rbp - 0xc0], r11d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0xfa;

    // 0x1419217f9: mov dword ptr [rbp - 0xe0], r11d
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x1f;
    *(uint32_t*)0x7fff001fed50 = 0x1f40;

    // 0x141921803: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x98;
    *(uint32_t*)0x7fff001fedcc = 0x98;

    // 0x14192180d: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x13;
    *(uint64_t*)0x7fff001fecc8 = v21540;

    // 0x14192181c: cmp word ptr [rbp - 0x150], cx
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x141921832: cmp cx, r15w
    *(bytes<0>*)<sym> = 0xfe80;

    // 0x141921842: cmp word ptr [rbp - 0x78], si
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x14192184a: mov dword ptr [rbp - 0x150], r8d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x141921853: cmp si, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xfec0;

    // 0x14192185c: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x141921874: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x1f;
    *(uint64_t*)0x7fff001fee20 = v21681;

    // 0x141921883: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x2c;
    *(uint32_t*)0x7fff001fedb8 = 0x2c00;

    // 0x141921895: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x15;

    // 0x1419218a5: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x1;
    *(uint32_t*)0x7fff001fed90 = 0x150;

    // 0x1419218b6: mov dword ptr [rbp - 0x148], r8d
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x1;
    *(uint32_t*)0x7fff001fece8 = 0x165;

    // 0x1419218cd: cmp r15w, r13w
    *(bytes<0>*)<sym> = 0x279;

    // 0x1419218d7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v21842;

    // 0x1419218e4: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0xf;

    // 0x1419218ee: mov dword ptr [rbp - 0xd8], r8d
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0xf0;

    // 0x141921904: cmp word ptr [rbp - 0x18], r10w
    *(bytes<0>*)<sym> = 0x299;

    // 0x141921910: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v21912;

    // 0x141921920: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x4b;
    *(uint64_t*)0x7fff001fec00 = v21937;

    // 0x14192192d: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x5f;
    *(uint64_t*)0x7fff001fecf0 = v21966;

    // 0x14192193b: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x3;
    *(uint8_t*)0x7fff001fedf4 = 0x50;
    *(uint32_t*)0x7fff001fedf4 = 0x350;

    // 0x141921946: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3;
    *(uint32_t*)0x7fff001fee18 = 0x3d3;

    // 0x14192195c: cmp r10w, bx
    *(bytes<0>*)<sym> = 0xfe99;

    // 0x141921978: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x167;

    // 0x14192199c: cmp word ptr [rbp - 0x114], bx
    *(bytes<0>*)<sym> = 0xfeb9;

    // 0x1419219b5: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x2b9;

    // 0x1419219e9: add r9d, r10d
    *(bytes<0>*)<sym> = t711;

    // 0x1419219ec: and edi, r10d
    *(bytes<0>*)<sym> = t712;

    // 0x1419219ef: add edi, edi
    *(bytes<0>*)<sym> = t713;

    // 0x1419219f4: sub r9d, edi
    *(bytes<0>*)<sym> = t714;

    // 0x141921a05: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0xf5;
    *(uint8_t*)0x7fff001fee2d = 0x9e;
    *(uint8_t*)0x7fff001fee2c = 0xec;
    *(uint32_t*)0x7fff001fee2c = 0xf59eec;

    // 0x141921a08: and r10d, edi
    *(bytes<0>*)<sym> = t715;

    // 0x141921a0b: mov dword ptr [rbp - 0x170], r10d
    *(uint8_t*)0x7fff001fecc3 = t716;
    *(uint8_t*)0x7fff001fecc2 = t717;
    *(uint8_t*)0x7fff001fecc1 = t718;
    *(uint32_t*)0x7fff001fecc0 = v22293;

    // 0x141921a12: and r9d, edi
    *(bytes<0>*)<sym> = t719;

    // 0x141921a1a: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x3d;

    // 0x141921a27: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v22334;

    // 0x141921a2b: cmp word ptr [rbp - 0x18], r14w
    *(bytes<0>*)<sym> = 0x321;

    // 0x141921a3a: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0xdf;

    // 0x141921a4f: cmp bx, r14w
    *(bytes<0>*)<sym> = 0x32d;

    // 0x141921a5c: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0xd3;

    // 0x141921ada: cmp word ptr [rbp - 0xf8], cx
    *(bytes<0>*)<sym> = 0xfd40;

    // 0x141921afa: cmp r15w, cx
    *(bytes<0>*)<sym> = 0xff00;

    // 0x141921b1f: cmp di, cx
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x141921b3e: mov qword ptr [rdi + r8], rdx
    *(uint64_t*)0x7fff001fea70 = v22679;

    // 0x141921b4f: cmp r8w, cx
    *(bytes<0>*)<sym> = 0xff40;

    // 0x141921b94: cmp bx, dx
    *(bytes<0>*)<sym> = 0xff60;

    // 0x141921bb8: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x1cb;

    // 0x141921be3: cmp r8w, ax
    *(bytes<0>*)<sym> = 0xfeae;

    // 0x141921bfa: cmp r8w, r14w
    *(bytes<0>*)<sym> = 0xffff;

    // 0x141921c04: cmp dx, word ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0x1d;

    // 0x141921c0c: cmp bx, word ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x200;

    // 0x141921c4b: cmp edx, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t720;

    // 0x141921c53: adc ecx, 0
    *(bytes<0>*)<sym> = t721;

    // 0x141921c56: cmp edx, r9d
    *(bytes<0>*)<sym> = t722;

    // 0x141921c5b: sbb edx, 0
    *(bytes<0>*)<sym> = t723;

    // 0x141921c6a: cmp eax, ecx
    *(bytes<0>*)<sym> = t724;

    // 0x141921c88: mov qword ptr [rax + rdi], r8
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x1;
    *(uint8_t*)0x7fff001fea73 = 0x40;
    *(uint8_t*)0x7fff001fea72 = 0x27;
    *(uint8_t*)0x7fff001fea71 = 0xc2;
    *(uint64_t*)0x7fff001fea70 = v23175;

    // 0x141921c8c: cmp ecx, edx
    *(bytes<0>*)<sym> = t725;

    // 0x141921caf: movzx eax, si
    *(bytes<0>*)<sym> = t726;
    *(bytes<0>*)<sym> = t727;

    // 0x141921d93: mov qword ptr [rbp - 0x278], rdi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v23434;

    // 0x141921e2e: mov qword ptr [rbp - 0x268], r8
    *(uint8_t*)0x7fff001febcf = t728;
    *(uint8_t*)0x7fff001febce = t729;
    *(uint8_t*)0x7fff001febcd = t730;
    *(uint8_t*)0x7fff001febcc = t731;
    *(uint8_t*)0x7fff001febcb = t732;
    *(uint8_t*)0x7fff001febca = t733;
    *(uint8_t*)0x7fff001febc9 = t734;
    *(uint64_t*)0x7fff001febc8 = v23579;

    // 0x141921e8d: cmp r10d, esi
    *(bytes<0>*)<sym> = 0xfffbb293;

    // 0x141921eb4: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xff193c8d;

    // 0x141921ebe: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0xe6c373;
```
