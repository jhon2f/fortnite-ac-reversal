# Devirtualized pseudocode — chain driver_1403e10fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e10fa` |
| seed | `0x9a125fa804cfdb50` |
| insns_emulated | `4000` |
| expected_insns | `2286` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd252b0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2128 |
| raw mem_writes | 5495 |
| stmts after lifting | 4473 |
| constant-only writes before fold | 2547 |
| constant-only writes after fold  | 2547 |
| byte-stores coalesced | 226 |
| stmts killed by DCE | 1773 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x63bf85e14dacad9f
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd252b2
```

## CSE common sub-expressions

```
    t1 = (v4109 ^ v4107)
    t2 = (v4113 * v4107)
    t3 = (v4124 >> 0x3c)
    t4 = (v4133 >> 0x20)
    t5 = (v4135 >> (zext<64>(extract<7:0>(v4126)) & 0x3f))
    t6 = (v4151 ^ v4149)
    t7 = (v4153 * v4149)
    t8 = (v4164 >> 0x3c)
    t9 = (v4173 >> 0x20)
   t10 = (v4175 >> (zext<64>(extract<7:0>(v4166)) & 0x3f))
   t11 = (v4142 ^ v4120)
   t12 = (v4189 * v4107)
   t13 = (v4182 ^ v4160)
   t14 = (v4200 * v4149)
   t15 = (v4207 ^ v4196)
   t16 = (v4218 + v4211)
   t17 = (v4230 ^ v4228)
   t18 = (v4232 * v4228)
   t19 = (v4243 >> 0x3c)
   t20 = (v4252 >> 0x20)
   t21 = (v4254 >> (zext<64>(extract<7:0>(v4245)) & 0x3f))
   t22 = (v4261 ^ v4239)
   t23 = (v4268 * v4228)
   t24 = (v4275 ^ v4196)
   t25 = (v4286 ^ v4279)
   t26 = (v4297 ^ v4295)
   t27 = (v4310 * v4295)
   t28 = (v4321 >> 0x3c)
   t29 = (v4330 >> 0x20)
   t30 = (v4332 >> (zext<64>(extract<7:0>(v4323)) & 0x3f))
   t31 = (v4339 ^ v4317)
   t32 = (v4346 * v4295)
   t33 = (v4353 ^ v4196)
   t34 = (v4364 ^ v4357)
   t35 = (v4366 | v4288)
   t36 = concat(0x0, ((v4385 == 1) ? 0x1 : 0x0))
   t37 = (v4391 ^ v4389)
   t38 = (v4393 * v4389)
   t39 = (v4404 >> 0x3c)
   t40 = (v4413 >> 0x20)
   t41 = (v4415 >> (zext<64>(extract<7:0>(v4406)) & 0x3f))
   t42 = (v4422 ^ v4400)
   t43 = (v4531 * v4389)
   t44 = (v4538 ^ v4196)
   t45 = concat(0x0, ((v4564 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4612)
   t47 = (v4220 * v4620)
   t48 = (v4865 - v4852)
   t49 = (v4888 + v4852)
   t50 = (v5041 - v5048)
   t51 = (v5064 + v5056)
   t52 = (v5286 - v5078)
   t53 = (v5490 - v5078)
   t54 = (v5492 - v5309)
   t55 = (v5548 + v5500)
   t56 = (v5792 + v5078)
   t57 = (v5802 - v5794)
   t58 = (v5907 - v5078)
   t59 = (v5909 - v5309)
   t60 = (v5941 + v5933)
   t61 = (v5794 + v4429)
   t62 = (v5967 + v5959)
   t63 = (v6051 * v6055)
   t64 = (v6078 - v6061)
   t65 = (v6057 + v6088)
   t66 = (v6053 - v6103)
   t67 = (v6166 - v6061)
   t68 = (v6061 + v6111)
   t69 = (v6173 - v6111)
   t70 = (v6181 + v6143)
   t71 = (v6183 - v6143)
   t72 = (v6263 - v6261)
   t73 = (v6134 | v6055)
   t74 = (v6273 | v6071)
   t75 = (v6265 * v6289)
   t76 = (v6300 - v6261)
   t77 = (v6302 - v6296)
   t78 = (v6296 + v6261)
   t79 = (v6351 | v6353)
   t80 = (v6349 + v6353)
   t81 = (v6362 - v6355)
   t82 = (v6374 & v6376)
   t83 = (v6364 & v6376)
   t84 = (v6399 >> 0x21)
   t85 = zext<?>(v6410)
   t86 = zext<?>(v6426)
   t87 = (v6366 & v6376)
   t88 = zext<?>(v6450)
   t89 = (v6451 << 0x21)
   t90 = (v6459 | v6435)
   t91 = (v6475 | v6353)
   t92 = (v6473 + v6353)
   t93 = (v6484 - v6477)
   t94 = (v6496 - v6466)
   t95 = (v6498 * v6289)
   t96 = (v6486 & v6510)
   t97 = (v6353 >> 0x24)
   t98 = zext<?>(v6546)
   t99 = zext<?>(v6562)
  t100 = (v6488 & v6510)
  t101 = zext<?>(v6586)
  t102 = (v6587 << 0x24)
  t103 = (v6608 | v6571)
  t104 = (v6615 - v6466)
  t105 = (v6506 + v6466)
  t106 = (v6622 - v6506)
  t107 = (v6792 * v6302)
  t108 = (v6799 + v6803)
  t109 = (v6824 - v6473)
  t110 = (v6826 * v6289)
  t111 = -(v6834)
  t112 = (v6858 + v6473)
  t113 = (v6983 * v6985)
  t114 = (v6991 * v6985)
  t115 = (v6997 + v6993)
  t116 = (v6993 - v7007)
  t117 = (v7019 + v7011)
  t118 = (v7041 + v7033)
  t119 = (v7033 - v7051)
  t120 = (v7063 + v7055)
  t121 = (v7085 + v7077)
  t122 = (v7107 + v7099)
  t123 = (v6987 + v2894)
  t124 = (v7121 + v7007)
  t125 = (v7137 + v7051)
  t126 = (v7177 + v7169)
  t127 = (v7179 + v5994)
  t128 = zext<?>(v7345)
  t129 = zext<?>(v7350)
  t130 = (v7358 >> 0x1d)
  t131 = concat(0x0, ((v7389 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v7397)
  t133 = (v7406 << 0x1d)
  t134 = (v7351 | v7408)
  t135 = (v7422 >> 0x3a)
  t136 = concat(extract<63:8>(v7398), ((v7436 == 1) ? 0x1 : 0x0))
  t137 = concat(0x0, (((v7389 == 1) ? 0x1 : 0x0) & ((v7436 == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, ((((v7389 == 1) ? 0x1 : 0x0) & ((v7436 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7424)))
  t139 = zext<?>(v7456)
  t140 = (v7457 << 0x3a)
  t141 = (v7415 & v7466)
  t142 = (v7468 - v7475)
  t143 = (v7477 + v7459)
  t144 = (v7570 - v7506)
  t145 = (v7590 + v7220)
  t146 = (v7727 + 0xfffffffffffffec0)
  t147 = -(v7590)
  t148 = (v7857 * v7842)
  t149 = (v7864 - v7475)
  t150 = (v7719 + v7868)
  t151 = (v8013 + v7868)
  t152 = (v8032 + v7868)
  t153 = (v8051 + v7868)
  t154 = (v8070 + v7868)
  t155 = (v8089 + v7868)
  t156 = (v9836 ^ v9832)
  t157 = (v9838 * v9832)
  t158 = (v9849 >> 0x3c)
  t159 = (v9858 >> 0x20)
  t160 = (v9860 >> (zext<64>(extract<7:0>(v9851)) & 0x3f))
  t161 = (v9867 ^ v9845)
  t162 = (v9883 ^ v9881)
  t163 = (v9885 * v9881)
  t164 = (v9896 >> 0x3c)
  t165 = (v9905 >> 0x20)
  t166 = (v9907 >> (zext<64>(extract<7:0>(v9898)) & 0x3f))
  t167 = (v9874 * v9832)
  t168 = (v9914 ^ v9892)
  t169 = (v9925 * v9881)
  t170 = (v9932 ^ v9921)
  t171 = (v9945 ^ v9943)
  t172 = (v9947 * v9943)
  t173 = (v9958 >> 0x3c)
  t174 = (v9967 >> 0x20)
  t175 = (v9969 >> (zext<64>(extract<7:0>(v9960)) & 0x3f))
  t176 = (v9983 + v9936)
  t177 = (v9976 ^ v9954)
  t178 = (v9993 * v9943)
  t179 = (v10000 ^ v9921)
  t180 = (v10011 ^ v10004)
  t181 = (v10022 ^ v10020)
  t182 = (v10024 * v10020)
  t183 = (v10035 >> 0x3c)
  t184 = (v10044 >> 0x20)
  t185 = (v10046 >> (zext<64>(extract<7:0>(v10037)) & 0x3f))
  t186 = (v10053 ^ v10031)
  t187 = (v10060 * v10020)
  t188 = (v10067 ^ v9921)
  t189 = (v10078 ^ v10071)
  t190 = (v10080 | v10013)
  t191 = concat(0x0, ((v10099 == 1) ? 0x1 : 0x0))
  t192 = (v10235 ^ v10233)
  t193 = (v10237 * v10233)
  t194 = (v10248 >> 0x3c)
  t195 = (v10257 >> 0x20)
  t196 = (v10259 >> (zext<64>(extract<7:0>(v10250)) & 0x3f))
  t197 = (v10266 ^ v10244)
  t198 = (v10309 * v10233)
  t199 = (v10316 ^ v9921)
  t200 = concat(0x0, ((v10342 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v10436)
  t202 = (v9985 * v10437)
  t203 = (v10663 - v10626)
  t204 = (v10673 + v10626)
  t205 = (v10863 - v10870)
  t206 = (v10886 + v10878)
  t207 = (v10910 ^ v10908)
  t208 = (v10912 * v10908)
  t209 = (v10923 >> 0x3c)
  t210 = (v10932 >> 0x20)
  t211 = (v10934 >> (zext<64>(extract<7:0>(v10925)) & 0x3f))
  t212 = (v10950 ^ v10948)
  t213 = (v10952 * v10948)
  t214 = (v10963 >> 0x3c)
  t215 = (v10972 >> 0x20)
  t216 = (v10974 >> (zext<64>(extract<7:0>(v10965)) & 0x3f))
  t217 = (v10941 ^ v10919)
  t218 = (v10988 * v10908)
  t219 = (v10981 ^ v10959)
  t220 = (v10999 * v10948)
  t221 = (v11006 ^ v10995)
  t222 = (v11017 ^ v11010)
  t223 = (v11028 ^ v11026)
  t224 = (v11030 * v11026)
  t225 = (v11041 >> 0x3c)
  t226 = (v11050 >> 0x20)
  t227 = (v11052 >> (zext<64>(extract<7:0>(v11043)) & 0x3f))
  t228 = (v11059 ^ v11037)
  t229 = (v11066 * v11026)
  t230 = (v11073 ^ v10995)
  t231 = (v11084 ^ v11077)
  t232 = (v11095 ^ v11093)
  t233 = (v11097 * v11093)
  t234 = (v11108 >> 0x3c)
  t235 = (v11117 >> 0x20)
  t236 = (v11119 >> (zext<64>(extract<7:0>(v11110)) & 0x3f))
  t237 = (v11086 | v11019)
  t238 = (v11126 ^ v11104)
  t239 = (v11140 * v11093)
  t240 = (v11147 ^ v10995)
  t241 = (v11158 ^ v11151)
  t242 = (v11191 - v10900)
  t243 = (v11160 | v11133)
  t244 = concat(0x0, ((v11223 == 1) ? 0x1 : 0x0))
  t245 = (v9834 ^ v11249)
  t246 = (v11251 * v11249)
  t247 = (v11262 >> 0x3c)
  t248 = (v11271 >> 0x20)
  t249 = (v11273 >> (zext<64>(extract<7:0>(v11264)) & 0x3f))
  t250 = (v11280 ^ v11258)
  t251 = (v11287 * v11249)
  t252 = (v11294 ^ v10995)
  t253 = (v11298 - v10900)
  t254 = (v11334 + v11326)
  t255 = (v11348 ^ v11344)
  t256 = (v11350 * v11344)
  t257 = (v11361 >> 0x3c)
  t258 = (v11370 >> 0x20)
  t259 = (v11372 >> (zext<64>(extract<7:0>(v11363)) & 0x3f))
  t260 = (v11379 ^ v11357)
  t261 = (v11395 ^ v11393)
  t262 = (v11397 * v11393)
  t263 = (v11408 >> 0x3c)
  t264 = (v11417 >> 0x20)
  t265 = (v11419 >> (zext<64>(extract<7:0>(v11410)) & 0x3f))
  t266 = (v11386 * v11344)
  t267 = (v11426 ^ v11404)
  t268 = (v11437 * v11393)
  t269 = (v11473 - v11465)
  t270 = (v11433 ^ v11444)
  t271 = concat(0x9311e538aa028f, ((v11515 == 1) ? 0x1 : 0x0))
  t272 = (v11525 ^ v11523)
  t273 = (v11529 * v11523)
  t274 = (v11540 >> 0x3c)
  t275 = (v11549 >> 0x20)
  t276 = (v11551 >> (zext<64>(extract<7:0>(v11542)) & 0x3f))
  t277 = (v11558 ^ v11536)
  t278 = (v11565 * v11523)
  t279 = (v11572 ^ v11444)
  t280 = concat(0x0, ((v11598 == 1) ? 0x1 : 0x0))
  t281 = (v11615 ^ v11613)
  t282 = (v11617 * v11613)
  t283 = (v11628 >> 0x3c)
  t284 = (v11637 >> 0x20)
  t285 = (v11639 >> (zext<64>(extract<7:0>(v11630)) & 0x3f))
  t286 = (v11646 ^ v11624)
  t287 = (v11653 * v11613)
  t288 = zext<?>(v11664)
  t289 = concat(extract<63:8>(v11665), (((v11515 == 1) ? 0x1 : 0x0) & ((v11598 == 1) ? 0x1 : 0x0)))
  t290 = concat(extract<63:8>(v11665), 0x0)
  t291 = (v11660 ^ v11444)
  t292 = concat(0x0, ((v11703 == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v11724)
  t294 = (v11527 ^ v11734)
  t295 = (v11736 * v11734)
  t296 = (v11747 >> 0x3c)
  t297 = (v11756 >> 0x20)
  t298 = (v11758 >> (zext<64>(extract<7:0>(v11749)) & 0x3f))
  t299 = (v11765 ^ v11743)
  t300 = (v11772 * v11734)
  t301 = (v11779 ^ v11444)
  t302 = (v11783 - v10900)
  t303 = (v11822 + v11814)
  t304 = (v11465 + v9264)
  t305 = (v11848 + v11840)
  t306 = -(v11933)
  t307 = (v11943 + v11933)
  t308 = (v11955 - v11947)
  t309 = -(v11947)
  t310 = concat(extract<63:8>(v12143), 0xfc)
  t311 = zext<?>(v12279)
  t312 = zext<?>(v12282)
  t313 = zext<?>(v12290)
  t314 = zext<?>(v12299)
  t315 = zext<?>(v12304)
  t316 = zext<?>(v12312)
  t317 = zext<?>(v12321)
  t318 = zext<?>(v12324)
  t319 = zext<?>(v12335)
  t320 = (v12343 >> 0x1f)
  t321 = (v12352 >> 0x1e)
  t322 = zext<?>(v12361)
  t323 = concat(0x0, ((v12378 == 1) ? 0x1 : 0x0))
  t324 = concat(0x0, (((~(v12395) & ~(v12399)) == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v12418)
  t326 = zext<?>(v12429)
  t327 = zext<?>(v12434)
  t328 = zext<?>(v12443)
  t329 = (v12444 << 0x1f)
  t330 = (v12336 | v12454)
  t331 = zext<?>(v12468)
  t332 = zext<?>(v12476)
  t333 = (v12484 >> 0x3e)
  t334 = concat(extract<63:8>(v12419), ((v12498 == 1) ? 0x1 : 0x0))
  t335 = concat(0x0, (((v12378 == 1) ? 0x1 : 0x0) & ((v12498 == 1) ? 0x1 : 0x0)))
  t336 = concat(0x6695e2, ((v12511 == 1) ? 0x1 : 0x0))
  t337 = concat(0x6695e2, (((v12511 == 1) ? 0x1 : 0x0) | (((v12378 == 1) ? 0x1 : 0x0) & ((v12498 == 1) ? 0x1 : 0x0))))
  t338 = concat(0x0, (((~(v12528) & ~(v12532)) == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v12553)
  t340 = zext<?>(v12561)
  t341 = concat(0x14014ff, ((v12575 == 1) ? 0x1 : 0x0))
  t342 = concat(0x6695e2, ((((v12511 == 1) ? 0x1 : 0x0) | (((v12378 == 1) ? 0x1 : 0x0) & ((v12498 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12486)))
  t343 = concat(0x0, ((((~(v12395) & ~(v12399)) == 1) ? 0x1 : 0x0) & ((v12575 == 1) ? 0x1 : 0x0)))
  t344 = concat(0x0, (((((~(v12395) & ~(v12399)) == 1) ? 0x1 : 0x0) & ((v12575 == 1) ? 0x1 : 0x0)) | (((~(v12528) & ~(v12532)) == 1) ? 0x1 : 0x0)))
  t345 = concat(0x6695e2, (((((v12511 == 1) ? 0x1 : 0x0) | (((v12378 == 1) ? 0x1 : 0x0) & ((v12498 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12486)) - ((((((~(v12395) & ~(v12399)) == 1) ? 0x1 : 0x0) & ((v12575 == 1) ? 0x1 : 0x0)) | (((~(v12528) & ~(v12532)) == 1) ? 0x1 : 0x0)) + zext<?>(v12601))))
  t346 = zext<?>(v12612)
  t347 = (v12613 << 0x3e)
  t348 = (v12461 & v12622)
  t349 = (v12624 | v12615)
  t350 = (v12899 - v12892)
  t351 = (v12909 + v12901)
  t352 = zext<?>(v13063)
  t353 = zext<?>(v13071)
  t354 = zext<?>(v13095)
  t355 = (v13061 >> 0x1d)
  t356 = zext<?>(v13139)
  t357 = zext<?>(v13142)
  t358 = concat(0x0, (((~(v13159) & ~(v13163)) == 1) ? 0x1 : 0x0))
  t359 = concat(0x0, (((~(v13176) & ~(v13180)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v13184)
  t361 = zext<?>(v13195)
  t362 = zext<?>(v13203)
  t363 = zext<?>(v13212)
  t364 = zext<?>(v13221)
  t365 = (v13213 << 0x1d)
  t366 = (v13252 >> 0x3a)
  t367 = concat(0x0, extract<7:0>(v13254))
  t368 = concat(0x0, (((~(v13272) & ~(v13276)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v13280)
  t370 = concat(extract<63:8>(v13281), ((v13294 == 1) ? 0x1 : 0x0))
  t371 = concat(0x0, ((((~(v13159) & ~(v13163)) == 1) ? 0x1 : 0x0) & ((v13294 == 1) ? 0x1 : 0x0)))
  t372 = concat(0x0, (((((~(v13159) & ~(v13163)) == 1) ? 0x1 : 0x0) & ((v13294 == 1) ? 0x1 : 0x0)) | (((~(v13272) & ~(v13276)) == 1) ? 0x1 : 0x0)))
  t373 = concat(extract<63:8>(v13281), (((~(v13314) & ~(v13318)) == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v13322)
  t375 = zext<?>(v13331)
  t376 = concat(extract<63:8>(v13196), ((v13345 == 1) ? 0x1 : 0x0))
  t377 = concat(0x0, (extract<7:0>(v13254) + (((((~(v13159) & ~(v13163)) == 1) ? 0x1 : 0x0) & ((v13294 == 1) ? 0x1 : 0x0)) | (((~(v13272) & ~(v13276)) == 1) ? 0x1 : 0x0))))
  t378 = concat(0x0, ((((~(v13176) & ~(v13180)) == 1) ? 0x1 : 0x0) & ((v13345 == 1) ? 0x1 : 0x0)))
  t379 = concat(0x0, (((((~(v13176) & ~(v13180)) == 1) ? 0x1 : 0x0) & ((v13345 == 1) ? 0x1 : 0x0)) | (((~(v13314) & ~(v13318)) == 1) ? 0x1 : 0x0)))
  t380 = concat(0x0, ((((((~(v13176) & ~(v13180)) == 1) ? 0x1 : 0x0) & ((v13345 == 1) ? 0x1 : 0x0)) | (((~(v13314) & ~(v13318)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13254)))
  t381 = concat(0x0, ((extract<7:0>(v13254) + (((((~(v13159) & ~(v13163)) == 1) ? 0x1 : 0x0) & ((v13294 == 1) ? 0x1 : 0x0)) | (((~(v13272) & ~(v13276)) == 1) ? 0x1 : 0x0))) - ((((((~(v13176) & ~(v13180)) == 1) ? 0x1 : 0x0) & ((v13345 == 1) ? 0x1 : 0x0)) | (((~(v13314) & ~(v13318)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13254))))
  t382 = (v13236 & v13395)
  t383 = zext<?>(v13405)
  t384 = (v13406 << 0x3a)
  t385 = (v13397 | v13408)
  t386 = (v13447 - v13415)
  t387 = (v13463 & v13465)
  t388 = (v13437 & v13465)
  t389 = (v13426 >> 0x29)
  t390 = zext<?>(v13497)
  t391 = zext<?>(v13513)
  t392 = zext<?>(v13537)
  t393 = (v13538 << 0x29)
  t394 = -(v13555)
  t395 = (v13563 + v13546)
  t396 = (v14057 * v14059)
  t397 = (v14095 * v14097)
  t398 = (v14216 - v14212)
  t399 = (v14195 - v14212)
  t400 = (v14285 * v14287)
  t401 = zext<?>(v14355)
  t402 = concat(extract<63:8>(v14356), (((v11703 == 1) ? 0x1 : 0x0) & ((v11515 == 1) ? 0x1 : 0x0)))
  t403 = concat(extract<63:8>(v14356), 0x0)
  t404 = -(v14425)
  t405 = concat(extract<63:8>(v14590), 0x1)
  t406 = (v14669 * v14425)
  t407 = (v14671 - v14665)
  t408 = (v14689 + v14425)
  t409 = -(v14689)
  t410 = (v14707 - v14425)
  t411 = (v14772 * v14774)
  t412 = (v14780 * v14774)
  t413 = (v14786 + v14782)
  t414 = (v14782 - v14796)
  t415 = (v14808 + v14800)
  t416 = (v14830 + v14822)
  t417 = (v14852 + v14844)
  t418 = (v14874 + v14866)
  t419 = (v14776 + v7607)
  t420 = (v14888 + v14796)
  t421 = (v14928 + v14446)
  t422 = (v14944 + v14936)
  t423 = (v15116 << 0x30)
  t424 = (v15171 | v15010)
  t425 = extract<63:56>(v2048)
  t426 = extract<55:48>(v2048)
  t427 = extract<47:40>(v2048)
  t428 = extract<39:32>(v2048)
  t429 = extract<31:24>(v2048)
  t430 = extract<23:16>(v2048)
  t431 = extract<15:8>(v2048)
  t432 = extract<63:56>(v2050)
  t433 = extract<55:48>(v2050)
  t434 = extract<47:40>(v2050)
  t435 = extract<39:32>(v2050)
  t436 = extract<31:24>(v2050)
  t437 = extract<23:16>(v2050)
  t438 = extract<15:8>(v2050)
  t439 = extract<63:56>(v2054)
  t440 = extract<55:48>(v2054)
  t441 = extract<47:40>(v2054)
  t442 = extract<39:32>(v2054)
  t443 = extract<31:24>(v2054)
  t444 = extract<23:16>(v2054)
  t445 = extract<15:8>(v2054)
  t446 = extract<63:56>(v2058)
  t447 = extract<55:48>(v2058)
  t448 = extract<47:40>(v2058)
  t449 = extract<39:32>(v2058)
  t450 = extract<31:24>(v2058)
  t451 = extract<23:16>(v2058)
  t452 = extract<15:8>(v2058)
  t453 = extract<63:56>(v2056)
  t454 = extract<55:48>(v2056)
  t455 = extract<47:40>(v2056)
  t456 = extract<39:32>(v2056)
  t457 = extract<31:24>(v2056)
  t458 = extract<23:16>(v2056)
  t459 = extract<15:8>(v2056)
  t460 = extract<63:56>(v2051)
  t461 = extract<55:48>(v2051)
  t462 = extract<47:40>(v2051)
  t463 = extract<39:32>(v2051)
  t464 = extract<31:24>(v2051)
  t465 = extract<23:16>(v2051)
  t466 = extract<15:8>(v2051)
  t467 = extract<63:56>(v2053)
  t468 = extract<55:48>(v2053)
  t469 = extract<47:40>(v2053)
  t470 = extract<39:32>(v2053)
  t471 = extract<31:24>(v2053)
  t472 = extract<23:16>(v2053)
  t473 = extract<15:8>(v2053)
  t474 = extract<63:56>(v2055)
  t475 = extract<55:48>(v2055)
  t476 = extract<47:40>(v2055)
  t477 = extract<39:32>(v2055)
  t478 = extract<31:24>(v2055)
  t479 = extract<23:16>(v2055)
  t480 = extract<15:8>(v2055)
  t481 = extract<63:56>(v2057)
  t482 = extract<55:48>(v2057)
  t483 = extract<47:40>(v2057)
  t484 = extract<39:32>(v2057)
  t485 = extract<31:24>(v2057)
  t486 = extract<23:16>(v2057)
  t487 = extract<15:8>(v2057)
  t488 = extract<63:56>(v2403)
  t489 = extract<55:48>(v2403)
  t490 = extract<47:40>(v2403)
  t491 = extract<39:32>(v2403)
  t492 = extract<31:24>(v2403)
  t493 = extract<23:16>(v2403)
  t494 = extract<15:8>(v2403)
  t495 = extract<63:56>(v2059)
  t496 = extract<55:48>(v2059)
  t497 = extract<47:40>(v2059)
  t498 = extract<39:32>(v2059)
  t499 = extract<31:24>(v2059)
  t500 = extract<23:16>(v2059)
  t501 = extract<15:8>(v2059)
  t502 = extract<63:56>(v2049)
  t503 = extract<55:48>(v2049)
  t504 = extract<47:40>(v2049)
  t505 = extract<39:32>(v2049)
  t506 = extract<31:24>(v2049)
  t507 = extract<23:16>(v2049)
  t508 = extract<15:8>(v2049)
  t509 = extract<63:56>(v4111)
  t510 = extract<55:48>(v4111)
  t511 = extract<47:40>(v4111)
  t512 = extract<39:32>(v4111)
  t513 = extract<31:24>(v4111)
  t514 = extract<23:16>(v4111)
  t515 = extract<15:8>(v4111)
  t516 = extract<63:56>(v4442)
  t517 = extract<55:48>(v4442)
  t518 = extract<47:40>(v4442)
  t519 = extract<39:32>(v4442)
  t520 = extract<31:24>(v4442)
  t521 = extract<23:16>(v4442)
  t522 = extract<15:8>(v4442)
  t523 = extract<63:56>(v4455)
  t524 = extract<55:48>(v4455)
  t525 = extract<47:40>(v4455)
  t526 = extract<39:32>(v4455)
  t527 = extract<31:24>(v4455)
  t528 = extract<23:16>(v4455)
  t529 = extract<15:8>(v4455)
  t530 = extract<63:56>(v4468)
  t531 = extract<55:48>(v4468)
  t532 = extract<47:40>(v4468)
  t533 = extract<39:32>(v4468)
  t534 = extract<31:24>(v4468)
  t535 = extract<23:16>(v4468)
  t536 = extract<15:8>(v4468)
  t537 = extract<63:56>(v4481)
  t538 = extract<55:48>(v4481)
  t539 = extract<47:40>(v4481)
  t540 = extract<39:32>(v4481)
  t541 = extract<31:24>(v4481)
  t542 = extract<23:16>(v4481)
  t543 = extract<15:8>(v4481)
  t544 = extract<63:56>(v4494)
  t545 = extract<55:48>(v4494)
  t546 = extract<47:40>(v4494)
  t547 = extract<39:32>(v4494)
  t548 = extract<31:24>(v4494)
  t549 = extract<23:16>(v4494)
  t550 = extract<15:8>(v4494)
  t551 = extract<63:56>(v4507)
  t552 = extract<55:48>(v4507)
  t553 = extract<47:40>(v4507)
  t554 = extract<39:32>(v4507)
  t555 = extract<31:24>(v4507)
  t556 = extract<23:16>(v4507)
  t557 = extract<15:8>(v4507)
  t558 = (v4542 - v4549)
  t559 = (extract<31:0>(v4568) & extract<31:0>(v4387))
  t560 = extract<63:56>(v4613)
  t561 = extract<55:48>(v4613)
  t562 = extract<47:40>(v4613)
  t563 = extract<39:32>(v4613)
  t564 = extract<31:24>(v4612)
  t565 = extract<23:16>(v4612)
  t566 = extract<15:8>(v4612)
  t567 = extract<63:56>(v5994)
  t568 = extract<55:48>(v5994)
  t569 = extract<47:40>(v5994)
  t570 = extract<39:32>(v5994)
  t571 = extract<31:24>(v5994)
  t572 = extract<23:16>(v5994)
  t573 = extract<15:8>(v5994)
  t574 = extract<63:56>(v6229)
  t575 = extract<55:48>(v6229)
  t576 = extract<47:40>(v6229)
  t577 = extract<39:32>(v6229)
  t578 = extract<31:24>(v6229)
  t579 = extract<23:16>(v6229)
  t580 = extract<15:8>(v6229)
  t581 = extract<63:56>(v6302)
  t582 = extract<55:48>(v6302)
  t583 = extract<47:40>(v6302)
  t584 = extract<39:32>(v6302)
  t585 = extract<31:24>(v6302)
  t586 = extract<23:16>(v6302)
  t587 = extract<15:8>(v6302)
  t588 = extract<31:0>(v6401)
  t589 = (v6385 - v6378)
  t590 = (extract<31:0>(v6401) + zext<?>(v6420))
  t591 = (v6385 - v6435)
  t592 = (v6426 - (v6410 + zext<?>(v6444)))
  t593 = extract<31:0>(v6537)
  t594 = (v6521 - v6514)
  t595 = (extract<31:0>(v6537) + zext<?>(v6556))
  t596 = (v6521 - v6571)
  t597 = (v6562 - (v6546 + zext<?>(v6580)))
  t598 = extract<63:56>(v6341)
  t599 = extract<55:48>(v6341)
  t600 = extract<47:40>(v6341)
  t601 = extract<39:32>(v6341)
  t602 = extract<31:24>(v6341)
  t603 = extract<23:16>(v6341)
  t604 = extract<15:8>(v6341)
  t605 = extract<63:56>(v6646)
  t606 = extract<55:48>(v6646)
  t607 = extract<47:40>(v6646)
  t608 = extract<39:32>(v6646)
  t609 = extract<31:24>(v6646)
  t610 = extract<23:16>(v6646)
  t611 = extract<15:8>(v6646)
  t612 = extract<63:56>(v6805)
  t613 = extract<55:48>(v6805)
  t614 = extract<47:40>(v6805)
  t615 = extract<39:32>(v6805)
  t616 = extract<31:24>(v6805)
  t617 = extract<23:16>(v6805)
  t618 = extract<15:8>(v6805)
  t619 = extract<63:56>(v6866)
  t620 = extract<55:48>(v6866)
  t621 = extract<47:40>(v6866)
  t622 = extract<39:32>(v6866)
  t623 = extract<31:24>(v6866)
  t624 = extract<23:16>(v6866)
  t625 = extract<15:8>(v6866)
  t626 = extract<63:56>(v7203)
  t627 = extract<55:48>(v7203)
  t628 = extract<47:40>(v7203)
  t629 = extract<39:32>(v7203)
  t630 = extract<31:24>(v7203)
  t631 = extract<23:16>(v7203)
  t632 = extract<15:8>(v7203)
  t633 = extract<31:0>((0x30 + v7341))
  t634 = (v7345 & 0x1fffffff)
  t635 = extract<63:56>(v7341)
  t636 = extract<55:48>(v7341)
  t637 = extract<47:40>(v7341)
  t638 = extract<39:32>(v7341)
  t639 = extract<31:24>(v7341)
  t640 = extract<23:16>(v7341)
  t641 = extract<15:8>(v7341)
  t642 = (v7350 - 0x30)
  t643 = (extract<31:0>(v7373) + extract<31:0>(v7395))
  t644 = (v7397 & 0x1fffffff)
  t645 = ((((v7389 == 1) ? 0x1 : 0x0) & ((v7436 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7424))
  t646 = zext<?>(v7455)
  t647 = extract<63:56>(v7729)
  t648 = extract<55:48>(v7729)
  t649 = extract<47:40>(v7729)
  t650 = extract<39:32>(v7729)
  t651 = extract<31:24>(v7729)
  t652 = extract<23:16>(v7729)
  t653 = extract<15:8>(v7729)
  t654 = extract<63:56>(v7842)
  t655 = extract<55:48>(v7842)
  t656 = extract<47:40>(v7842)
  t657 = extract<39:32>(v7842)
  t658 = extract<31:24>(v7842)
  t659 = extract<23:16>(v7842)
  t660 = extract<15:8>(v7842)
  t661 = extract<63:56>(v8097)
  t662 = extract<55:48>(v8097)
  t663 = extract<47:40>(v8097)
  t664 = extract<39:32>(v8097)
  t665 = extract<31:24>(v8097)
  t666 = extract<23:16>(v8097)
  t667 = extract<15:8>(v8097)
  t668 = extract<63:56>(v8116)
  t669 = extract<55:48>(v8116)
  t670 = extract<47:40>(v8116)
  t671 = extract<39:32>(v8116)
  t672 = extract<31:24>(v8116)
  t673 = extract<23:16>(v8116)
  t674 = extract<15:8>(v8116)
  t675 = extract<63:56>(v8135)
  t676 = extract<55:48>(v8135)
  t677 = extract<47:40>(v8135)
  t678 = extract<39:32>(v8135)
  t679 = extract<31:24>(v8135)
  t680 = extract<23:16>(v8135)
  t681 = extract<15:8>(v8135)
  t682 = extract<63:56>(v8154)
  t683 = extract<55:48>(v8154)
  t684 = extract<47:40>(v8154)
  t685 = extract<39:32>(v8154)
  t686 = extract<31:24>(v8154)
  t687 = extract<23:16>(v8154)
  t688 = extract<15:8>(v8154)
  t689 = extract<63:56>(v8188)
  t690 = extract<55:48>(v8188)
  t691 = extract<47:40>(v8188)
  t692 = extract<39:32>(v8188)
  t693 = extract<31:24>(v8188)
  t694 = extract<23:16>(v8188)
  t695 = extract<15:8>(v8188)
  t696 = extract<63:56>(v9264)
  t697 = extract<55:48>(v9264)
  t698 = extract<47:40>(v9264)
  t699 = extract<39:32>(v9264)
  t700 = extract<31:24>(v9264)
  t701 = extract<23:16>(v9264)
  t702 = extract<15:8>(v9264)
  t703 = extract<63:56>(v9277)
  t704 = extract<55:48>(v9277)
  t705 = extract<47:40>(v9277)
  t706 = extract<39:32>(v9277)
  t707 = extract<31:24>(v9277)
  t708 = extract<23:16>(v9277)
  t709 = extract<15:8>(v9277)
  t710 = extract<63:56>(v9290)
  t711 = extract<55:48>(v9290)
  t712 = extract<47:40>(v9290)
  t713 = extract<39:32>(v9290)
  t714 = extract<31:24>(v9290)
  t715 = extract<23:16>(v9290)
  t716 = extract<15:8>(v9290)
  t717 = extract<63:56>(v9303)
  t718 = extract<55:48>(v9303)
  t719 = extract<47:40>(v9303)
  t720 = extract<39:32>(v9303)
  t721 = extract<31:24>(v9303)
  t722 = extract<23:16>(v9303)
  t723 = extract<15:8>(v9303)
  t724 = extract<63:56>(v9316)
  t725 = extract<55:48>(v9316)
  t726 = extract<47:40>(v9316)
  t727 = extract<39:32>(v9316)
  t728 = extract<31:24>(v9316)
  t729 = extract<23:16>(v9316)
  t730 = extract<15:8>(v9316)
  t731 = extract<63:56>(v9329)
  t732 = extract<55:48>(v9329)
  t733 = extract<47:40>(v9329)
  t734 = extract<39:32>(v9329)
  t735 = extract<31:24>(v9329)
  t736 = extract<23:16>(v9329)
  t737 = extract<15:8>(v9329)
  t738 = extract<63:56>(v9342)
  t739 = extract<55:48>(v9342)
  t740 = extract<47:40>(v9342)
  t741 = extract<39:32>(v9342)
  t742 = extract<31:24>(v9342)
  t743 = extract<23:16>(v9342)
  t744 = extract<15:8>(v9342)
  t745 = extract<63:56>(v9355)
  t746 = extract<55:48>(v9355)
  t747 = extract<47:40>(v9355)
  t748 = extract<39:32>(v9355)
  t749 = extract<31:24>(v9355)
  t750 = extract<23:16>(v9355)
  t751 = extract<15:8>(v9355)
  t752 = extract<63:56>(v9368)
  t753 = extract<55:48>(v9368)
  t754 = extract<47:40>(v9368)
  t755 = extract<39:32>(v9368)
  t756 = extract<31:24>(v9368)
  t757 = extract<23:16>(v9368)
  t758 = extract<15:8>(v9368)
  t759 = extract<63:56>(v9420)
  t760 = extract<55:48>(v9420)
  t761 = extract<47:40>(v9420)
  t762 = extract<39:32>(v9420)
  t763 = extract<31:24>(v9420)
  t764 = extract<23:16>(v9420)
  t765 = extract<15:8>(v9420)
  t766 = (v10320 - v10327)
  t767 = (extract<31:0>(v10394) & extract<31:0>(v10231))
  t768 = extract<63:56>(v10437)
  t769 = extract<55:48>(v10437)
  t770 = extract<47:40>(v10437)
  t771 = extract<39:32>(v10437)
  t772 = extract<31:24>(v10436)
  t773 = extract<23:16>(v10436)
  t774 = extract<15:8>(v10436)
  t775 = extract<63:56>(v10900)
  t776 = extract<55:48>(v10900)
  t777 = extract<47:40>(v10900)
  t778 = extract<39:32>(v10900)
  t779 = extract<31:24>(v10900)
  t780 = extract<23:16>(v10900)
  t781 = extract<15:8>(v10900)
  t782 = (v11500 - v11507)
  t783 = (v11576 - v11583)
  t784 = extract<31:0>(v11517)
  t785 = (v11681 - v11688)
  t786 = extract<31:0>(v11722)
  t787 = extract<63:56>(v11884)
  t788 = extract<55:48>(v11884)
  t789 = extract<47:40>(v11884)
  t790 = extract<39:32>(v11884)
  t791 = extract<31:24>(v11884)
  t792 = extract<23:16>(v11884)
  t793 = extract<15:8>(v11884)
  t794 = extract<63:56>(v12143)
  t795 = extract<55:48>(v12143)
  t796 = extract<47:40>(v12143)
  t797 = extract<39:32>(v12143)
  t798 = extract<31:24>(v12143)
  t799 = extract<23:16>(v12143)
  t800 = extract<15:8>(v12143)
  t801 = extract<31:0>(v12162)
  t802 = (v12279 & 0x1776ae29)
  t803 = (v12282 + v12282)
  t804 = extract<31:0>((v12162 + v12277))
  t805 = (v12299 & 0x7fffffff)
  t806 = -(v12290)
  t807 = extract<31:0>((v12162 + v12313))
  t808 = (v12321 + 0x1776ae29)
  t809 = (v12324 & 0x7fffffff)
  t810 = (extract<31:0>(v12354) & 0x4d2bc4d0)
  t811 = (v12304 - 0x1776ae29)
  t812 = (v12335 - v12304)
  t813 = extract<63:56>(v12162)
  t814 = extract<55:48>(v12162)
  t815 = extract<47:40>(v12162)
  t816 = extract<39:32>(v12162)
  t817 = extract<31:24>(v12162)
  t818 = extract<23:16>(v12162)
  t819 = extract<15:8>(v12162)
  t820 = (extract<31:0>(v12345) + extract<31:0>(v12384))
  t821 = extract<31:0>((v12419 + v12427))
  t822 = (v12429 - v12361)
  t823 = (v12434 - extract<31:0>(v12401))
  t824 = (v12429 & 0x7fffffff)
  t825 = (v12443 & 0x7fffffff)
  t826 = (v12418 & 0x7fffffff)
  t827 = (v12468 - 0x6695e268)
  t828 = (v12476 - v12468)
  t829 = (v12361 | extract<31:0>(v12401))
  t830 = -(v12553)
  t831 = (v12561 & 0x7fffffff)
  t832 = (((((v12511 == 1) ? 0x1 : 0x0) | (((v12378 == 1) ? 0x1 : 0x0) & ((v12498 == 1) ? 0x1 : 0x0))) + extract<7:0>(v12486)) - ((((((~(v12395) & ~(v12399)) == 1) ? 0x1 : 0x0) & ((v12575 == 1) ? 0x1 : 0x0)) | (((~(v12528) & ~(v12532)) == 1) ? 0x1 : 0x0)) + zext<?>(v12601)))
  t833 = zext<?>(v12611)
  t834 = extract<63:56>(v12640)
  t835 = extract<55:48>(v12640)
  t836 = extract<47:40>(v12640)
  t837 = extract<39:32>(v12640)
  t838 = extract<31:24>(v12640)
  t839 = extract<23:16>(v12640)
  t840 = extract<15:8>(v12640)
  t841 = extract<31:0>(v13061)
  t842 = (v13071 & 0x1fffffff)
  t843 = extract<31:0>(v13114)
  t844 = -(v13095)
  t845 = (v13139 + extract<31:0>(v13165))
  t846 = (v13184 & 0x1fffffff)
  t847 = (v13184 - v13142)
  t848 = (v13203 - extract<31:0>(v13182))
  t849 = (0x1fffffff & v13212)
  t850 = -(v13195)
  t851 = (extract<31:0>(v13114) + extract<31:0>(v13165))
  t852 = (v13280 & 0x1fffffff)
  t853 = (v13221 - v13195)
  t854 = (v13142 + extract<31:0>(v13182))
  t855 = -(v13322)
  t856 = (v13331 & 0x1fffffff)
  t857 = ((extract<7:0>(v13254) + (((((~(v13159) & ~(v13163)) == 1) ? 0x1 : 0x0) & ((v13294 == 1) ? 0x1 : 0x0)) | (((~(v13272) & ~(v13276)) == 1) ? 0x1 : 0x0))) - ((((((~(v13176) & ~(v13180)) == 1) ? 0x1 : 0x0) & ((v13345 == 1) ? 0x1 : 0x0)) | (((~(v13314) & ~(v13318)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13254)))
  t858 = zext<?>(v13404)
  t859 = extract<31:0>(v13488)
  t860 = (v13474 - v13467)
  t861 = (extract<31:0>(v13488) + zext<?>(v13507))
  t862 = (v13513 - (v13497 + zext<?>(v13531)))
  t863 = extract<63:56>(v14266)
  t864 = extract<55:48>(v14266)
  t865 = extract<47:40>(v14266)
  t866 = extract<39:32>(v14266)
  t867 = extract<31:24>(v14266)
  t868 = extract<23:16>(v14266)
  t869 = extract<15:8>(v14266)
  t870 = extract<63:56>(v14446)
  t871 = extract<55:48>(v14446)
  t872 = extract<47:40>(v14446)
  t873 = extract<39:32>(v14446)
  t874 = extract<31:24>(v14446)
  t875 = extract<23:16>(v14446)
  t876 = extract<15:8>(v14446)
  t877 = extract<63:56>(v14459)
  t878 = extract<55:48>(v14459)
  t879 = extract<47:40>(v14459)
  t880 = extract<39:32>(v14459)
  t881 = extract<31:24>(v14459)
  t882 = extract<23:16>(v14459)
  t883 = extract<15:8>(v14459)
  t884 = extract<63:56>(v13908)
  t885 = extract<55:48>(v13908)
  t886 = extract<47:40>(v13908)
  t887 = extract<39:32>(v13908)
  t888 = extract<31:24>(v13908)
  t889 = extract<23:16>(v13908)
  t890 = extract<15:8>(v13908)
  t891 = extract<63:56>(v14069)
  t892 = extract<55:48>(v14069)
  t893 = extract<47:40>(v14069)
  t894 = extract<39:32>(v14069)
  t895 = extract<31:24>(v14069)
  t896 = extract<23:16>(v14069)
  t897 = extract<15:8>(v14069)
  t898 = extract<63:56>(v14107)
  t899 = extract<55:48>(v14107)
  t900 = extract<47:40>(v14107)
  t901 = extract<39:32>(v14107)
  t902 = extract<31:24>(v14107)
  t903 = extract<23:16>(v14107)
  t904 = extract<15:8>(v14107)
  t905 = extract<63:56>(v14590)
  t906 = extract<55:48>(v14590)
  t907 = extract<47:40>(v14590)
  t908 = extract<39:32>(v14590)
  t909 = extract<31:24>(v14590)
  t910 = extract<23:16>(v14590)
  t911 = extract<15:8>(v14590)
  t912 = extract<63:56>(v14297)
  t913 = extract<55:48>(v14297)
  t914 = extract<47:40>(v14297)
  t915 = extract<39:32>(v14297)
  t916 = extract<31:24>(v14297)
  t917 = extract<23:16>(v14297)
  t918 = extract<15:8>(v14297)
  t919 = extract<63:56>(v14753)
  t920 = extract<55:48>(v14753)
  t921 = extract<47:40>(v14753)
  t922 = extract<39:32>(v14753)
  t923 = extract<31:24>(v14753)
  t924 = extract<23:16>(v14753)
  t925 = extract<15:8>(v14753)
  t926 = extract<63:56>(v14992)
  t927 = extract<55:48>(v14992)
  t928 = extract<47:40>(v14992)
  t929 = extract<39:32>(v14992)
  t930 = extract<31:24>(v14992)
  t931 = extract<23:16>(v14992)
  t932 = extract<15:8>(v14992)
  t933 = extract<63:56>(v15032)
  t934 = extract<55:48>(v15032)
  t935 = extract<47:40>(v15032)
  t936 = extract<39:32>(v15032)
  t937 = extract<31:24>(v15032)
  t938 = extract<23:16>(v15032)
  t939 = extract<15:8>(v15032)
  t940 = extract<63:56>(v15030)
  t941 = extract<55:48>(v15030)
  t942 = extract<47:40>(v15030)
  t943 = extract<39:32>(v15030)
  t944 = extract<31:24>(v15030)
  t945 = extract<23:16>(v15030)
  t946 = extract<15:8>(v15030)
  t947 = extract<7:0>(v15178)
  t948 = (0x2 * extract<7:0>(v15178))
  t949 = (0x3 * extract<7:0>(v15178))
  t950 = (0x4 * extract<7:0>(v15178))
  t951 = (0x5 * extract<7:0>(v15178))
  t952 = (0x6 * extract<7:0>(v15178))
  t953 = (0x7 * extract<7:0>(v15178))
  t954 = (0x8 * extract<7:0>(v15178))
  t955 = (0x9 * extract<7:0>(v15178))
  t956 = (0xa * extract<7:0>(v15178))
  t957 = (0xb * extract<7:0>(v15178))
  t958 = (0xc * extract<7:0>(v15178))
  t959 = (0xd * extract<7:0>(v15178))
  t960 = (0xe * extract<7:0>(v15178))
  t961 = (0xf * extract<7:0>(v15178))
  t962 = (0x10 * extract<7:0>(v15178))
  t963 = (0x11 * extract<7:0>(v15178))
  t964 = (0x12 * extract<7:0>(v15178))
  t965 = (0x13 * extract<7:0>(v15178))
  t966 = (0x14 * extract<7:0>(v15178))
  t967 = (0x15 * extract<7:0>(v15178))
  t968 = (0x16 * extract<7:0>(v15178))
  t969 = (0x17 * extract<7:0>(v15178))
  t970 = (0x18 * extract<7:0>(v15178))
  t971 = (0x19 * extract<7:0>(v15178))
  t972 = (0x1a * extract<7:0>(v15178))
  t973 = (0x1b * extract<7:0>(v15178))
  t974 = (0x1c * extract<7:0>(v15178))
  t975 = (0x1d * extract<7:0>(v15178))
  t976 = (0x1e * extract<7:0>(v15178))
  t977 = (0x1f * extract<7:0>(v15178))
  t978 = (0x20 * extract<7:0>(v15178))
  t979 = (0x21 * extract<7:0>(v15178))
  t980 = (0x22 * extract<7:0>(v15178))
  t981 = (0x23 * extract<7:0>(v15178))
  t982 = (0x24 * extract<7:0>(v15178))
  t983 = (0x25 * extract<7:0>(v15178))
  t984 = (0x26 * extract<7:0>(v15178))
  t985 = (0x27 * extract<7:0>(v15178))
  t986 = (0x28 * extract<7:0>(v15178))
  t987 = (0x29 * extract<7:0>(v15178))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142031ca4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14163d1c9: mov rbp, rsp
    rbp = v2770;

    // 0x14163d1e6: mov rax, rsi
    rax = v2792;

    // 0x14163d1fd: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14163d222: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14163d231: mov rdx, rax
    rdx = v2896;

    // 0x14163d237: imul rdx, rcx
    rdx = v2900;

    // 0x14163d23f: mov r9, rcx
    r9 = v2892;

    // 0x14163d24f: mov rdx, rax
    rdx = v2896;

    // 0x14163d255: mov rcx, rdx
    rcx = v2936;

    // 0x14163d268: imul rsi, r9
    rsi = v2956;

    // 0x14163d2a5: imul rcx, r9
    rcx = v3014;

    // 0x14163d2a9: mov r11, r9
    r11 = v2923;

    // 0x14163d2bf: mov r9, rsi
    r9 = v3069;

    // 0x14163d2f0: add r10, rsi
    r10 = v3127;

    // 0x14163d304: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14163d30f: mov rdx, rax
    rdx = v3169;

    // 0x14163d339: imul rsi, r11
    rsi = v3189;

    // 0x14163d35e: add r10, rdx
    r10 = v3271;

    // 0x14163d38f: imul r15, r11
    r15 = v3341;

    // 0x14163d3bd: imul rdx, rdi
    rdx = v3401;

    // 0x14163d3ce: mov r10, r8
    r10 = v2848;

    // 0x14163d3f5: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14163d3fd: mov rdi, r8
    rdi = v3481;

    // 0x14163d40e: mov rax, rdi
    rax = v3485;

    // 0x14163d414: mov rcx, rax
    rcx = v3496;

    // 0x14163d417: add r15, rsi
    r15 = v3469;

    // 0x14163d449: mov rdi, rdx
    rdi = v3563;

    // 0x14163d45b: add rax, rcx
    rax = v3501;

    // 0x14163d48b: mov r13, rax
    r13 = v3586;

    // 0x14163d492: mov rsi, rax
    rsi = v3586;

    // 0x14163d4dd: mov rdx, rax
    rdx = v3586;

    // 0x14163d551: mov rax, qword ptr [rbp - 0x80]
    rax = v2894;

    // 0x14163d558: mov rcx, rdx
    rcx = v3982;

    // 0x14163d575: mov r13, qword ptr [rbp - 0x88]
    r13 = v2848;

    // 0x14163d582: mov rbx, qword ptr [rbp - 8]
    rbx = v3050;

    // 0x14163d586: imul rdx, rbx
    rdx = v4022;

    // 0x14163d5af: add rdi, rsi
    rdi = v4083;

    // 0x14163d5b2: mov r14, qword ptr [rbp - 0x60]
    r14 = v2673;

    // 0x14163d5b6: mov rcx, qword ptr [r14 + 0x88]
    rcx = v2058;

    // 0x14163d5c7: mov rsi, rcx
    rsi = v4105;

    // 0x14163d5ca: mov r11, rcx
    r11 = v4105;

    // 0x14163d5cd: xor rsi, rax
    rsi = t1;

    // 0x14163d5d0: imul rsi, rax
    rsi = t2;

    // 0x14163d5d4: mov rcx, rsi
    rcx = v4120;

    // 0x14163d5d7: shr rcx, 0x3c
    rcx = t3;

    // 0x14163d5db: mov rdx, rsi
    rdx = v4120;

    // 0x14163d5de: shr rdx, 0x20
    rdx = t4;

    // 0x14163d5e2: shr rdx, cl
    rdx = t5;

    // 0x14163d5ef: mov r9, r11
    r9 = v4111;

    // 0x14163d5f2: xor r9, r8
    r9 = t6;

    // 0x14163d5f5: imul r9, r8
    r9 = t7;

    // 0x14163d5f9: mov rcx, r9
    rcx = v4160;

    // 0x14163d5fc: shr rcx, 0x3c
    rcx = t8;

    // 0x14163d600: mov r10, r9
    r10 = v4160;

    // 0x14163d603: shr r10, 0x20
    r10 = t9;

    // 0x14163d607: shr r10, cl
    r10 = t10;

    // 0x14163d60a: xor rdx, rsi
    rdx = t11;

    // 0x14163d60d: imul rdx, rax
    rdx = t12;

    // 0x14163d611: xor r10, r9
    r10 = t13;

    // 0x14163d614: imul r10, r8
    r10 = t14;

    // 0x14163d618: xor r10, rdx
    r10 = t15;

    // 0x14163d625: add rax, r10
    rax = t16;

    // 0x14163d632: mov r8, r11
    r8 = v4111;

    // 0x14163d635: xor r8, rsi
    r8 = t17;

    // 0x14163d638: imul r8, rsi
    r8 = t18;

    // 0x14163d63c: mov rcx, r8
    rcx = v4239;

    // 0x14163d63f: shr rcx, 0x3c
    rcx = t19;

    // 0x14163d643: mov r9, r8
    r9 = v4239;

    // 0x14163d646: shr r9, 0x20
    r9 = t20;

    // 0x14163d64a: shr r9, cl
    r9 = t21;

    // 0x14163d64d: xor r9, r8
    r9 = t22;

    // 0x14163d650: imul r9, rsi
    r9 = t23;

    // 0x14163d654: xor r9, rdx
    r9 = t24;

    // 0x14163d661: xor r8, r9
    r8 = t25;

    // 0x14163d66e: mov r9, r11
    r9 = v4111;

    // 0x14163d675: xor r9, rsi
    r9 = t26;

    // 0x14163d678: imul r9, rsi
    r9 = t27;

    // 0x14163d67c: mov rcx, r9
    rcx = v4317;

    // 0x14163d67f: shr rcx, 0x3c
    rcx = t28;

    // 0x14163d683: mov r10, r9
    r10 = v4317;

    // 0x14163d686: shr r10, 0x20
    r10 = t29;

    // 0x14163d68a: shr r10, cl
    r10 = t30;

    // 0x14163d68d: xor r10, r9
    r10 = t31;

    // 0x14163d690: imul r10, rsi
    r10 = t32;

    // 0x14163d694: xor r10, rdx
    r10 = t33;

    // 0x14163d6a1: xor rcx, r10
    rcx = t34;

    // 0x14163d6a6: or rcx, r8
    rcx = t35;

    // 0x14163d6a9: sete sil
    rsi = t36;

    // 0x14163d6b7: mov r9, r11
    r9 = v4111;

    // 0x14163d6ba: xor r9, r8
    r9 = t37;

    // 0x14163d6bd: imul r9, r8
    r9 = t38;

    // 0x14163d6c1: mov rcx, r9
    rcx = v4400;

    // 0x14163d6c4: shr rcx, 0x3c
    rcx = t39;

    // 0x14163d6c8: mov r10, r9
    r10 = v4400;

    // 0x14163d6cb: shr r10, 0x20
    r10 = t40;

    // 0x14163d6cf: shr r10, cl
    r10 = t41;

    // 0x14163d6d2: mov r11, qword ptr [r14]
    r11 = v2710;

    // 0x14163d6d9: mov r11, qword ptr [r14 + 8]
    r11 = v2048;

    // 0x14163d6e4: mov r11, qword ptr [r14 + 0x30]
    r11 = v2050;

    // 0x14163d6ef: mov r11, qword ptr [r14 + 0x50]
    r11 = v2054;

    // 0x14163d6fa: mov r11, qword ptr [r14 + 0xe8]
    r11 = v2051;

    // 0x14163d708: mov r11, qword ptr [r14 + 0x150]
    r11 = v2403;

    // 0x14163d713: mov r11, qword ptr [r14 + 0x170]
    r11 = v2049;

    // 0x14163d721: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2857;

    // 0x14163d725: mov r11, qword ptr [rbp - 0x20]
    r11 = v2908;

    // 0x14163d732: xor r10, r9
    r10 = t42;

    // 0x14163d735: imul r10, r8
    r10 = t43;

    // 0x14163d739: xor r10, rdx
    r10 = t44;

    // 0x14163d74b: sete dl
    rdx = t45;

    // 0x14163d74e: mov r9, rdx
    r9 = v4566;

    // 0x14163d75b: mov r12, qword ptr [rbp - 0x50]
    r12 = v2792;

    // 0x14163d75f: mov r8, r12
    r8 = v4572;

    // 0x14163d769: mov rcx, r8
    rcx = v4583;

    // 0x14163d770: mov r11, r8
    r11 = v4583;

    // 0x14163d77a: and r9d, esi
    r9 = t46;

    // 0x14163d77d: mov r14, r9
    r14 = v4613;

    // 0x14163d795: mov rsi, r12
    rsi = v4572;

    // 0x14163d79f: mov rcx, rsi
    rcx = v4655;

    // 0x14163d7a6: mov r8, rsi
    r8 = v4655;

    // 0x14163d7d1: mov r9, r12
    r9 = v4572;

    // 0x14163d7db: mov rcx, r9
    rcx = v4722;

    // 0x14163d7e2: mov rsi, r9
    rsi = v4722;

    // 0x14163d800: mov r9, r12
    r9 = v4572;

    // 0x14163d80a: mov rcx, r9
    rcx = v4780;

    // 0x14163d811: mov r10, r9
    r10 = v4780;

    // 0x14163d842: imul rax, r14
    rax = t47;

    // 0x14163d846: mov r10, rbx
    r10 = v4049;

    // 0x14163d856: sub r14, rax
    r14 = t48;

    // 0x14163d860: imul r14, rsi
    r14 = v4867;

    // 0x14163d874: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2976;

    // 0x14163d88a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3139;

    // 0x14163d8a0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3294;

    // 0x14163d8ba: mov rsi, r12
    rsi = v4572;

    // 0x14163d8c4: mov rcx, rsi
    rcx = v4970;

    // 0x14163d8cb: mov r8, rsi
    r8 = v4970;

    // 0x14163d8f4: add r14, rax
    r14 = t49;

    // 0x14163d8f7: sub r8, r14
    r8 = t50;

    // 0x14163d904: add rsi, r8
    rsi = t51;

    // 0x14163d90b: add rsi, r14
    rsi = v5048;

    // 0x14163d918: mov r11, qword ptr [rbp - 0x70]
    r11 = v3481;

    // 0x14163d91c: mov rax, r11
    rax = v5088;

    // 0x14163d91f: xor rax, rdi
    rax = v5086;

    // 0x14163d926: mov rcx, rax
    rcx = v5099;

    // 0x14163d92d: mov rdx, rax
    rdx = v5099;

    // 0x14163d944: mov r10, r11
    r10 = v5088;

    // 0x14163d947: xor r10, r8
    r10 = v5135;

    // 0x14163d94e: mov rcx, r10
    rcx = v5146;

    // 0x14163d955: mov rax, r10
    rax = v5146;

    // 0x14163d977: mov r8, r11
    r8 = v5088;

    // 0x14163d97a: xor r8, rdi
    r8 = v5197;

    // 0x14163d981: mov rcx, r8
    rcx = v5208;

    // 0x14163d988: mov r10, r8
    r10 = v5208;

    // 0x14163d9b6: mov r14, r13
    r14 = v4032;

    // 0x14163d9bc: mov r8, qword ptr [rbp - 0x10]
    r8 = v3370;

    // 0x14163d9cd: sub rdi, rsi
    rdi = t52;

    // 0x14163d9d8: imul rdi, r9
    rdi = v5288;

    // 0x14163d9ef: mov r9, r11
    r9 = v5088;

    // 0x14163d9f2: mov r10, r11
    r10 = v5088;

    // 0x14163d9f5: xor r10, r8
    r10 = v5329;

    // 0x14163d9fc: mov rcx, r10
    rcx = v5342;

    // 0x14163da03: mov r11, r10
    r11 = v5342;

    // 0x14163da2b: mov r15, r8
    r15 = v5406;

    // 0x14163da38: mov r10, r9
    r10 = v5331;

    // 0x14163da3b: xor r10, r8
    r10 = v5410;

    // 0x14163da42: mov rcx, r10
    rcx = v5421;

    // 0x14163da49: mov r11, r10
    r11 = v5421;

    // 0x14163da50: shr r11, cl
    r11 = v5436;

    // 0x14163da59: mov r9, r15
    r9 = v5452;

    // 0x14163da6d: mov rax, r11
    rax = v5472;

    // 0x14163da70: sub rax, rsi
    rax = t53;

    // 0x14163da73: sub rax, rdi
    rax = t54;

    // 0x14163da80: mov r10, r12
    r10 = v4572;

    // 0x14163da8a: mov rcx, r10
    rcx = v5519;

    // 0x14163da91: mov r13, r10
    r13 = v5519;

    // 0x14163daa5: add rdx, rax
    rdx = t55;

    // 0x14163dab9: mov r8, r12
    r8 = v4572;

    // 0x14163dac3: mov rcx, r8
    rcx = v5580;

    // 0x14163daca: mov r10, r8
    r10 = v5580;

    // 0x14163daf5: mov rbx, r12
    rbx = v4572;

    // 0x14163daff: mov rcx, rbx
    rcx = v5647;

    // 0x14163db06: mov r8, rbx
    r8 = v5647;

    // 0x14163db24: mov rbx, r12
    rbx = v4572;

    // 0x14163db2e: mov rcx, rbx
    rcx = v5705;

    // 0x14163db35: mov r15, rbx
    r15 = v5705;

    // 0x14163db6a: mov r11, qword ptr [rbp - 0x48]
    r11 = v3071;

    // 0x14163db74: lea rax, [rdi + rdx]
    rax = v5309;

    // 0x14163db78: add rax, rsi
    rax = t56;

    // 0x14163db85: sub r8, rax
    r8 = t57;

    // 0x14163dba1: mov r10, rcx
    r10 = v5840;

    // 0x14163dbae: mov r11, r12
    r11 = v4572;

    // 0x14163dbb8: mov rcx, r11
    rcx = v5860;

    // 0x14163dbbf: mov rbx, r11
    rbx = v5860;

    // 0x14163dbd3: mov rcx, rbx
    rcx = v5900;

    // 0x14163dbd6: sub rcx, rsi
    rcx = t58;

    // 0x14163dbd9: sub rcx, rdi
    rcx = t59;

    // 0x14163dbdc: sub rcx, rdx
    rcx = v5917;

    // 0x14163dbdf: sub rcx, r8
    rcx = v5925;

    // 0x14163dbec: add rsi, rcx
    rsi = t60;

    // 0x14163dbef: add rax, qword ptr [rbp - 0x78]
    rax = t61;

    // 0x14163dbf3: add rax, r8
    rax = v5951;

    // 0x14163dc00: add r12, rax
    r12 = t62;

    // 0x14163dc03: mov r13, r10
    r13 = v5847;

    // 0x14163dc11: add r12, rsi
    r12 = v5969;

    // 0x14163dc18: mov rdx, r14
    rdx = v5273;

    // 0x14163dc23: mov rax, qword ptr [rbp - 0x18]
    rax = v4910;

    // 0x14163dc2a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4442;

    // 0x14163dc31: sub rsi, rax
    rsi = v6041;

    // 0x14163dc34: mov rcx, rsi
    rcx = v6043;

    // 0x14163dc37: mov r8, rsi
    r8 = v6043;

    // 0x14163dc3a: mov r11, qword ptr [rbp - 0x20]
    r11 = v4613;

    // 0x14163dc3e: imul rcx, r11
    rcx = t63;

    // 0x14163dc42: add rax, rcx
    rax = v6057;

    // 0x14163dc45: mov r10, qword ptr [rbp - 0x28]
    r10 = v5012;

    // 0x14163dc49: or r10, qword ptr [rbp - 0x40]
    r10 = v4875;

    // 0x14163dc4d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4111;

    // 0x14163dc51: sub rsi, rax
    rsi = t64;

    // 0x14163dc54: imul rsi, r10
    rsi = v6080;

    // 0x14163dc5c: add rcx, rsi
    rcx = t65;

    // 0x14163dc5f: mov rdi, rsi
    rdi = v6088;

    // 0x14163dc62: sub r8, rcx
    r8 = t66;

    // 0x14163dc6c: mov rcx, r9
    rcx = v5459;

    // 0x14163dc6f: mov r14, qword ptr [rbp - 8]
    r14 = v5296;

    // 0x14163dc73: or rcx, r14
    rcx = v6134;

    // 0x14163dc76: imul r8, rcx
    r8 = v6113;

    // 0x14163dc7a: mov rcx, rdx
    rcx = v6013;

    // 0x14163dc83: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4927;

    // 0x14163dc8a: sub rsi, rax
    rsi = t67;

    // 0x14163dc8d: lea rcx, [rax + rdi]
    rcx = t68;

    // 0x14163dc91: sub rsi, rdi
    rsi = t69;

    // 0x14163dc94: add rcx, r8
    rcx = t70;

    // 0x14163dc97: sub rsi, r8
    rsi = t71;

    // 0x14163dc9a: or r13, qword ptr [rbp - 0x10]
    r13 = v5812;

    // 0x14163dca6: add rsi, rcx
    rsi = v6191;

    // 0x14163dca9: mov rax, qword ptr [rbp - 0x60]
    rax = v2673;

    // 0x14163dcb4: mov rax, qword ptr [rbp - 0x38]
    rax = v4944;

    // 0x14163dcb8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4455;

    // 0x14163dcbf: sub rdx, rax
    rdx = t72;

    // 0x14163dcc2: or r14, r11
    r14 = t73;

    // 0x14163dcc5: or r14, r10
    r14 = t74;

    // 0x14163dcc8: mov r11, r14
    r11 = v6280;

    // 0x14163dccb: or r11, r9
    r11 = v6287;

    // 0x14163dcce: imul rdx, r11
    rdx = t75;

    // 0x14163dcd2: mov r15, qword ptr [rbp - 0x68]
    r15 = v4494;

    // 0x14163dcd6: sub r15, rax
    r15 = t76;

    // 0x14163dcdd: sub r15, rdx
    r15 = t77;

    // 0x14163dce0: add rdx, rax
    rdx = t78;

    // 0x14163dce7: add r15, rdx
    r15 = v6329;

    // 0x14163dcea: mov r8, qword ptr [rbp - 0x18]
    r8 = v4910;

    // 0x14163dcee: mov rsi, r8
    rsi = v6349;

    // 0x14163dcf1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4468;

    // 0x14163dcf8: or rsi, rdi
    rsi = t79;

    // 0x14163dcfb: lea r12, [r8 + rdi]
    r12 = t80;

    // 0x14163dcff: mov r13, r12
    r13 = v6362;

    // 0x14163dd02: sub r12, rsi
    r12 = t81;

    // 0x14163dd05: mov rsi, rdi
    rsi = v6353;

    // 0x14163dd12: and rsi, rdx
    rsi = t82;

    // 0x14163dd15: and r13, rdx
    r13 = t83;

    // 0x14163dd1c: mov rax, rdi
    rax = v6353;

    // 0x14163dd1f: shr rax, 0x21
    rax = t84;

    // 0x14163dd26: or ecx, eax
    rcx = t85;

    // 0x14163dd2b: adc r8d, eax
    r8 = t86;

    // 0x14163dd2e: and r12, rdx
    r12 = t87;

    // 0x14163dd34: sbb r8d, ecx
    r8 = t88;

    // 0x14163dd37: shl r8, 0x21
    r8 = t89;

    // 0x14163dd3b: or r8, r12
    r8 = t90;

    // 0x14163dd3e: mov r10, qword ptr [rbp - 0x30]
    r10 = v4927;

    // 0x14163dd42: mov rax, r10
    rax = v6473;

    // 0x14163dd45: or rax, rdi
    rax = t91;

    // 0x14163dd48: lea rsi, [r10 + rdi]
    rsi = t92;

    // 0x14163dd4c: mov rcx, rsi
    rcx = v6484;

    // 0x14163dd4f: sub rsi, rax
    rsi = t93;

    // 0x14163dd52: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4481;

    // 0x14163dd59: sub rdx, r8
    rdx = t94;

    // 0x14163dd5c: imul rdx, r11
    rdx = t95;

    // 0x14163dd6a: mov r13, r10
    r13 = v6473;

    // 0x14163dd70: and rcx, r9
    rcx = t96;

    // 0x14163dd73: mov r12, r10
    r12 = v6473;

    // 0x14163dd7a: shr rdi, 0x24
    rdi = t97;

    // 0x14163dd81: or eax, edi
    rax = t98;

    // 0x14163dd86: adc r12d, edi
    r12 = t99;

    // 0x14163dd89: and rsi, r9
    rsi = t100;

    // 0x14163dd8f: sbb r12d, eax
    r12 = t101;

    // 0x14163dd92: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x14163dd9a: shl r12, 0x24
    r12 = t102;

    // 0x14163dd9e: or r12, rsi
    r12 = t103;

    // 0x14163dda1: sub r12, r8
    r12 = t104;

    // 0x14163dda4: lea rax, [rdx + r8]
    rax = t105;

    // 0x14163dda8: sub r12, rdx
    r12 = t106;

    // 0x14163ddab: mov r8, qword ptr [rbp - 0x58]
    r8 = v6207;

    // 0x14163ddb3: add r12, rax
    r12 = v6630;

    // 0x14163ddbd: mov r12, rcx
    r12 = v6595;

    // 0x14163ddca: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3481;

    // 0x14163ddce: mov rax, rdx
    rax = v6669;

    // 0x14163ddd5: add rax, qword ptr [rbp - 0xd0]
    rax = v3982;

    // 0x14163dddc: imul rax, qword ptr [rbp - 0x50]
    rax = v6677;

    // 0x14163de04: add rdi, rax
    rdi = v6685;

    // 0x14163de0d: mov r15, qword ptr [rbp - 8]
    r15 = v5296;

    // 0x14163de11: imul rcx, r15
    rcx = v6720;

    // 0x14163de1b: mov rax, r8
    rax = v6640;

    // 0x14163de1e: mov r9, qword ptr [rbp - 0x90]
    r9 = v5459;

    // 0x14163de25: or rax, r9
    rax = v6760;

    // 0x14163de2c: add rsi, rdi
    rsi = v6742;

    // 0x14163de37: or rax, r14
    rax = v6280;

    // 0x14163de3a: imul rax, qword ptr [rbp - 0x68]
    rax = t107;

    // 0x14163de3f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4944;

    // 0x14163de43: add rax, rdx
    rax = t108;

    // 0x14163de4e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4507;

    // 0x14163de55: sub rcx, r10
    rcx = t109;

    // 0x14163de58: imul rcx, r11
    rcx = t110;

    // 0x14163de5f: sub rdx, rcx
    rdx = t111;

    // 0x14163de66: add rdx, rcx
    rdx = v6834;

    // 0x14163de69: add rdx, r10
    rdx = t112;

    // 0x14163de89: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4429;

    // 0x14163de8d: add rax, rsi
    rax = v6899;

    // 0x14163deaa: mov r11, qword ptr [rbp - 0x98]
    r11 = v5847;

    // 0x14163deb5: add rdx, rcx
    rdx = v6921;

    // 0x14163dee2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4613;

    // 0x14163dee6: imul rax, rcx
    rax = t113;

    // 0x14163def4: imul rsi, rcx
    rsi = t114;

    // 0x14163df02: add rcx, rsi
    rcx = t115;

    // 0x14163df05: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6999;

    // 0x14163df0a: sub rsi, rcx
    rsi = t116;

    // 0x14163df17: add rdi, rsi
    rdi = t117;

    // 0x14163df1f: sub rsi, rdi
    rsi = v7011;

    // 0x14163df2c: add r8, rsi
    r8 = t118;

    // 0x14163df2f: imul r8, r15
    r8 = v7043;

    // 0x14163df33: sub rsi, r8
    rsi = t119;

    // 0x14163df40: add rdx, rsi
    rdx = t120;

    // 0x14163df47: sub rsi, rdx
    rsi = v7055;

    // 0x14163df54: add r9, rsi
    r9 = t121;

    // 0x14163df5c: sub rsi, r9
    rsi = v7077;

    // 0x14163df69: add r10, rsi
    r10 = t122;

    // 0x14163df70: add rax, qword ptr [rbp - 0x80]
    rax = t123;

    // 0x14163df74: add rax, rcx
    rax = t124;

    // 0x14163df77: add rax, rdi
    rax = v7129;

    // 0x14163df7a: add rax, r8
    rax = t125;

    // 0x14163df7d: add rax, rdx
    rax = v7145;

    // 0x14163df80: add rax, r9
    rax = v7153;

    // 0x14163df83: add rax, r10
    rax = v7161;

    // 0x14163df90: add rcx, rax
    rcx = t126;

    // 0x14163df93: add rcx, qword ptr [rbp - 0x48]
    rcx = t127;

    // 0x14163df9e: pop rbp
    rbp = v2057;

    // 0x141fd838c: mov rbp, rsp
    rbp = v7208;

    // 0x141fd8396: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6935;

    // 0x141fd839e: mov rsi, r12
    rsi = v6665;

    // 0x141fd83e9: mov r9, rdx
    r9 = v7293;

    // 0x141fd83fe: mov r14, rdx
    r14 = v7314;

    // 0x141fd8410: mov r12, rcx
    r12 = v7230;

    // 0x141fd8416: mov r15, rdx
    r15 = v7337;

    // 0x141fd8419: mov rdx, qword ptr [rsi + 0x150]
    rdx = v6805;

    // 0x141fd8420: mov rdi, rsi
    rdi = v7232;

    // 0x141fd8423: lea eax, [rdx + 0x30]
    rax = t128;

    // 0x141fd842b: and eax, ecx
    rax = t129;

    // 0x141fd842d: mov rcx, rdx
    rcx = v7341;

    // 0x141fd8430: mov r8, rdx
    r8 = v7341;

    // 0x141fd843a: shr rcx, 0x1d
    rcx = t130;

    // 0x141fd8443: setb dl
    rdx = t131;

    // 0x141fd8446: add ecx, edx
    rcx = t132;

    // 0x141fd8448: mov rsi, rcx
    rsi = v7398;

    // 0x141fd844b: shl rsi, 0x1d
    rsi = t133;

    // 0x141fd844f: or rax, rsi
    rax = t134;

    // 0x141fd8452: mov rsi, r8
    rsi = v7360;

    // 0x141fd8455: shr rsi, 0x3a
    rsi = t135;

    // 0x141fd845f: sete cl
    rcx = t136;

    // 0x141fd8462: and dl, cl
    rdx = t137;

    // 0x141fd8464: add dl, sil
    rdx = t138;

    // 0x141fd8467: movzx ecx, dl
    rcx = t139;

    // 0x141fd846a: shl rcx, 0x3a
    rcx = t140;

    // 0x141fd8478: and rax, rdx
    rax = t141;

    // 0x141fd8482: sub rax, r13
    rax = t142;

    // 0x141fd8485: add rax, rcx
    rax = t143;

    // 0x141fd8493: imul rax, r15
    rax = v7485;

    // 0x141fd84a1: mov rcx, rsi
    rcx = v7493;

    // 0x141fd84ae: mov rdx, rsi
    rdx = v7493;

    // 0x141fd84c5: sub r10, rax
    r10 = t144;

    // 0x141fd84cc: add r10, rax
    r10 = v7506;

    // 0x141fd84dc: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x141fd8504: imul rdx, r15
    rdx = v7649;

    // 0x141fd852c: add r8, rdx
    r8 = v7657;

    // 0x141fd8549: lea rcx, [r10 + rbp]
    rcx = t145;

    // 0x141fd854d: add rcx, -0x140
    rcx = t146;

    // 0x141fd855b: neg r10
    r10 = t147;

    // 0x141fd859a: mov r8, qword ptr [rdi + 0x158]
    r8 = v2059;

    // 0x141fd85b5: imul rdx, r8
    rdx = t148;

    // 0x141fd85b9: sub rdx, r13
    rdx = t149;

    // 0x141fd85bc: add r11, rdx
    r11 = t150;

    // 0x141fd85c3: mov rdi, r9
    rdi = v7295;

    // 0x141fd8697: add rsi, rdx
    rsi = t151;

    // 0x141fd869e: add r8, rdx
    r8 = t152;

    // 0x141fd86a5: add r11, rdx
    r11 = t153;

    // 0x141fd86ac: add r9, rdx
    r9 = t154;

    // 0x141fd86be: add rbx, rdx
    rbx = t155;

    // 0x141fd8700: mov r9, rdx
    r9 = v8248;

    // 0x141fd8720: imul rdx, r15
    rdx = v8277;

    // 0x141fd875e: add rdx, rsi
    rdx = v8349;

    // 0x141fd8768: sub rcx, rsi
    rcx = v8341;

    // 0x141fd877c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v7343;

    // 0x141fd8783: mov rdx, qword ptr [rbx + 0xa8]
    rdx = v2315;

    // 0x141fd878a: mov rcx, rdx
    rcx = v8411;

    // 0x141fd878d: mov r8, rdx
    r8 = v8411;

    // 0x141fd87c0: imul rsi, r15
    rsi = v8444;

    // 0x141fd87f7: add rax, rcx
    rax = v8527;

    // 0x141fd87fe: sub rdx, rcx
    rdx = v8519;

    // 0x141fd882c: mov rsi, rcx
    rsi = v8603;

    // 0x141fd884f: mov rax, rcx
    rax = v8628;

    // 0x141fd8855: mov r13, r9
    r13 = v8256;

    // 0x141fd8882: mov r9, rsi
    r9 = v8701;

    // 0x141fd88af: imul rsi, r15
    rsi = v8739;

    // 0x141fd88f5: sub rdx, rcx
    rdx = v8818;

    // 0x141fd8908: add rsi, rcx
    rsi = v8848;

    // 0x141fd890b: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7295;

    // 0x141fd8913: add rsi, rax
    rsi = v8856;

    // 0x141fd891d: mov rax, qword ptr [rbx + 0xf0]
    rax = v6773;

    // 0x141fd8924: mov rsi, rax
    rsi = v8889;

    // 0x141fd8927: mov r8, rax
    r8 = v8889;

    // 0x141fd893f: mov rax, rsi
    rax = v8906;

    // 0x141fd8945: mov rcx, rax
    rcx = v8917;

    // 0x141fd8950: mov rax, qword ptr [rbp - 0x20]
    rax = v8097;

    // 0x141fd895c: mov rax, qword ptr [rbp - 0x18]
    rax = v8116;

    // 0x141fd8968: mov rax, qword ptr [rbp - 0x28]
    rax = v8135;

    // 0x141fd8974: mov rax, qword ptr [rbp - 0x40]
    rax = v8154;

    // 0x141fd8980: mov rax, qword ptr [rbp - 0x38]
    rax = v8188;

    // 0x141fd899f: mov rax, qword ptr [rbp - 0x10]
    rax = v8390;

    // 0x141fd89ab: mov rax, qword ptr [rbp - 0x30]
    rax = v8573;

    // 0x141fd89dc: mov rdi, rax
    rdi = v9111;

    // 0x141fd89df: add rdi, rcx
    rdi = v8922;

    // 0x141fd8a16: mov rcx, rdi
    rcx = v9118;

    // 0x141fd8a23: mov r8, rdi
    r8 = v9118;

    // 0x141fd8a39: mov rax, qword ptr [rbp - 0x110]
    rax = v7343;

    // 0x141fd8a40: mov r13, qword ptr [rax]
    r13 = v5994;

    // 0x141fd8a4a: mov r13, qword ptr [rax + 8]
    r13 = v6229;

    // 0x141fd8a55: mov r13, qword ptr [rax + 0x30]
    r13 = v6341;

    // 0x141fd8a60: mov r13, qword ptr [rax + 0x50]
    r13 = v2054;

    // 0x141fd8a6b: mov r13, qword ptr [rax + 0x88]
    r13 = v2058;

    // 0x141fd8a76: mov r13, qword ptr [rax + 0xe8]
    r13 = v6646;

    // 0x141fd8a84: mov r13, qword ptr [rax + 0xf8]
    r13 = v2053;

    // 0x141fd8a92: mov r13, qword ptr [rax + 0x100]
    r13 = v2055;

    // 0x141fd8aa0: mov r13, qword ptr [rax + 0x120]
    r13 = v2057;

    // 0x141fd8ad8: mov rax, qword ptr [rax + 0x170]
    rax = v6866;

    // 0x141fd8ae6: mov rax, qword ptr [rbp - 0xd8]
    rax = v7729;

    // 0x141fd8b15: mov r10, rdi
    r10 = v9118;

    // 0x141fd8b6e: mov rdx, rax
    rdx = v9646;

    // 0x141fd8b8b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7607;

    // 0x141fd8b95: mov rdi, rdx
    rdi = v9653;

    // 0x141fd8ba2: mov r14, qword ptr [rbp - 0x50]
    r14 = v7339;

    // 0x141fd8ba6: imul rax, r14
    rax = v9697;

    // 0x141fd8be5: add rax, rsi
    rax = v9771;

    // 0x141fd8be8: sub rdx, rsi
    rdx = v9763;

    // 0x141fd8bfd: add rcx, rax
    rcx = v9783;

    // 0x141fd8c11: mov r15, qword ptr [rbp - 0x58]
    r15 = v9316;

    // 0x141fd8c15: mov rsi, r15
    rsi = v9834;

    // 0x141fd8c18: xor rsi, rax
    rsi = t156;

    // 0x141fd8c1b: imul rsi, rax
    rsi = t157;

    // 0x141fd8c1f: mov rcx, rsi
    rcx = v9845;

    // 0x141fd8c22: shr rcx, 0x3c
    rcx = t158;

    // 0x141fd8c26: mov rdx, rsi
    rdx = v9845;

    // 0x141fd8c29: shr rdx, 0x20
    rdx = t159;

    // 0x141fd8c2d: shr rdx, cl
    rdx = t160;

    // 0x141fd8c30: xor rdx, rsi
    rdx = t161;

    // 0x141fd8c3d: mov r8, r15
    r8 = v9834;

    // 0x141fd8c40: xor r8, rdi
    r8 = t162;

    // 0x141fd8c43: imul r8, rdi
    r8 = t163;

    // 0x141fd8c47: mov rcx, r8
    rcx = v9892;

    // 0x141fd8c4a: shr rcx, 0x3c
    rcx = t164;

    // 0x141fd8c4e: mov rsi, r8
    rsi = v9892;

    // 0x141fd8c51: shr rsi, 0x20
    rsi = t165;

    // 0x141fd8c55: shr rsi, cl
    rsi = t166;

    // 0x141fd8c58: imul rdx, rax
    rdx = t167;

    // 0x141fd8c5c: xor rsi, r8
    rsi = t168;

    // 0x141fd8c5f: imul rsi, rdi
    rsi = t169;

    // 0x141fd8c63: xor rsi, rdx
    rsi = t170;

    // 0x141fd8c70: mov r8, r15
    r8 = v9834;

    // 0x141fd8c73: xor r8, rdi
    r8 = t171;

    // 0x141fd8c76: imul r8, rdi
    r8 = t172;

    // 0x141fd8c7a: mov rcx, r8
    rcx = v9954;

    // 0x141fd8c7d: shr rcx, 0x3c
    rcx = t173;

    // 0x141fd8c81: mov r9, r8
    r9 = v9954;

    // 0x141fd8c84: shr r9, 0x20
    r9 = t174;

    // 0x141fd8c88: shr r9, cl
    r9 = t175;

    // 0x141fd8c95: add rax, rsi
    rax = t176;

    // 0x141fd8c98: xor r9, r8
    r9 = t177;

    // 0x141fd8c9b: imul r9, rdi
    r9 = t178;

    // 0x141fd8c9f: xor r9, rdx
    r9 = t179;

    // 0x141fd8cac: xor rdi, r9
    rdi = t180;

    // 0x141fd8cb9: mov r8, r15
    r8 = v9834;

    // 0x141fd8cbc: xor r8, rsi
    r8 = t181;

    // 0x141fd8cbf: imul r8, rsi
    r8 = t182;

    // 0x141fd8cc3: mov rcx, r8
    rcx = v10031;

    // 0x141fd8cc6: shr rcx, 0x3c
    rcx = t183;

    // 0x141fd8cca: mov r9, r8
    r9 = v10031;

    // 0x141fd8ccd: shr r9, 0x20
    r9 = t184;

    // 0x141fd8cd1: shr r9, cl
    r9 = t185;

    // 0x141fd8cd4: xor r9, r8
    r9 = t186;

    // 0x141fd8cd7: imul r9, rsi
    r9 = t187;

    // 0x141fd8cdb: xor r9, rdx
    r9 = t188;

    // 0x141fd8ce8: xor rcx, r9
    rcx = t189;

    // 0x141fd8ced: or rcx, rdi
    rcx = t190;

    // 0x141fd8cf0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7800;

    // 0x141fd8cf4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7827;

    // 0x141fd8d1a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7884;

    // 0x141fd8d26: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8938;

    // 0x141fd8d2f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8955;

    // 0x141fd8d38: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8972;

    // 0x141fd8d41: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8989;

    // 0x141fd8d4a: sete sil
    rsi = t191;

    // 0x141fd8d58: mov r8, r15
    r8 = v9834;

    // 0x141fd8d5b: xor r8, rdi
    r8 = t192;

    // 0x141fd8d5e: imul r8, rdi
    r8 = t193;

    // 0x141fd8d62: mov rcx, r8
    rcx = v10244;

    // 0x141fd8d65: shr rcx, 0x3c
    rcx = t194;

    // 0x141fd8d69: mov r9, r8
    r9 = v10244;

    // 0x141fd8d6c: shr r9, 0x20
    r9 = t195;

    // 0x141fd8d70: shr r9, cl
    r9 = t196;

    // 0x141fd8d73: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8173;

    // 0x141fd8d7f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8218;

    // 0x141fd8d86: mov r10, qword ptr [rbp - 0x38]
    r10 = v9006;

    // 0x141fd8d8e: xor r9, r8
    r9 = t197;

    // 0x141fd8d91: imul r9, rdi
    r9 = t198;

    // 0x141fd8d95: xor r9, rdx
    r9 = t199;

    // 0x141fd8da7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9021;

    // 0x141fd8db3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9036;

    // 0x141fd8dbc: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8361;

    // 0x141fd8dc3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9053;

    // 0x141fd8dcb: sete dl
    rdx = t200;

    // 0x141fd8dce: mov r9, rdx
    r9 = v10392;

    // 0x141fd8ddb: mov r8, r11
    r8 = v10390;

    // 0x141fd8dde: xor r8, rdi
    r8 = v10396;

    // 0x141fd8de5: mov rcx, r8
    rcx = v10407;

    // 0x141fd8dec: mov rdx, r8
    rdx = v10407;

    // 0x141fd8df6: and r9d, esi
    r9 = t201;

    // 0x141fd8e11: mov rdi, r11
    rdi = v10390;

    // 0x141fd8e14: xor rdi, rsi
    rdi = v10466;

    // 0x141fd8e1b: mov rcx, rdi
    rcx = v10477;

    // 0x141fd8e22: mov r8, rdi
    r8 = v10477;

    // 0x141fd8e43: mov r10, rcx
    r10 = v10526;

    // 0x141fd8e57: mov rdi, r11
    rdi = v10390;

    // 0x141fd8e5a: xor rdi, rsi
    rdi = v10546;

    // 0x141fd8e61: mov rcx, rdi
    rcx = v10557;

    // 0x141fd8e68: mov r8, rdi
    r8 = v10557;

    // 0x141fd8e89: mov rdi, rcx
    rdi = v10606;

    // 0x141fd8e93: imul rax, r9
    rax = t202;

    // 0x141fd8eb4: sub rsi, rax
    rsi = t203;

    // 0x141fd8eb7: imul rsi, rcx
    rsi = v10665;

    // 0x141fd8ebb: mov rcx, r10
    rcx = v10533;

    // 0x141fd8ed2: mov r8, r11
    r8 = v10390;

    // 0x141fd8ed5: xor r8, rdi
    r8 = v10688;

    // 0x141fd8edc: mov rcx, r8
    rcx = v10710;

    // 0x141fd8ee3: mov r9, r8
    r9 = v10710;

    // 0x141fd8ef4: mov r8, r14
    r8 = v9705;

    // 0x141fd8f20: mov r10, rdi
    r10 = v10792;

    // 0x141fd8f31: mov r8, r11
    r8 = v10390;

    // 0x141fd8f34: xor r8, rdi
    r8 = v10812;

    // 0x141fd8f3b: mov rcx, r8
    rcx = v10823;

    // 0x141fd8f42: mov r9, r8
    r9 = v10823;

    // 0x141fd8f56: add rsi, rax
    rsi = t204;

    // 0x141fd8f59: sub r9, rsi
    r9 = t205;

    // 0x141fd8f66: add rax, r9
    rax = t206;

    // 0x141fd8f6d: add rax, rsi
    rax = v10870;

    // 0x141fd8f7a: mov rdi, r15
    rdi = v9834;

    // 0x141fd8f7d: xor rdi, rdx
    rdi = t207;

    // 0x141fd8f80: imul rdi, rdx
    rdi = t208;

    // 0x141fd8f84: mov rcx, rdi
    rcx = v10919;

    // 0x141fd8f87: shr rcx, 0x3c
    rcx = t209;

    // 0x141fd8f8b: mov rsi, rdi
    rsi = v10919;

    // 0x141fd8f8e: shr rsi, 0x20
    rsi = t210;

    // 0x141fd8f92: shr rsi, cl
    rsi = t211;

    // 0x141fd8f9f: mov r9, r15
    r9 = v9834;

    // 0x141fd8fa2: xor r9, r8
    r9 = t212;

    // 0x141fd8fa5: imul r9, r8
    r9 = t213;

    // 0x141fd8fa9: mov rcx, r9
    rcx = v10959;

    // 0x141fd8fac: shr rcx, 0x3c
    rcx = t214;

    // 0x141fd8fb0: mov r10, r9
    r10 = v10959;

    // 0x141fd8fb3: shr r10, 0x20
    r10 = t215;

    // 0x141fd8fb7: shr r10, cl
    r10 = t216;

    // 0x141fd8fba: xor rsi, rdi
    rsi = t217;

    // 0x141fd8fbd: imul rsi, rdx
    rsi = t218;

    // 0x141fd8fc1: xor r10, r9
    r10 = t219;

    // 0x141fd8fc4: imul r10, r8
    r10 = t220;

    // 0x141fd8fc8: xor r10, rsi
    r10 = t221;

    // 0x141fd8fd5: xor rdx, r10
    rdx = t222;

    // 0x141fd8fe2: mov r8, r15
    r8 = v9834;

    // 0x141fd8fe5: xor r8, rdi
    r8 = t223;

    // 0x141fd8fe8: imul r8, rdi
    r8 = t224;

    // 0x141fd8fec: mov rcx, r8
    rcx = v11037;

    // 0x141fd8fef: shr rcx, 0x3c
    rcx = t225;

    // 0x141fd8ff3: mov r9, r8
    r9 = v11037;

    // 0x141fd8ff6: shr r9, 0x20
    r9 = t226;

    // 0x141fd8ffa: shr r9, cl
    r9 = t227;

    // 0x141fd8ffd: xor r9, r8
    r9 = t228;

    // 0x141fd9000: imul r9, rdi
    r9 = t229;

    // 0x141fd9004: xor r9, rsi
    r9 = t230;

    // 0x141fd9011: xor rdi, r9
    rdi = t231;

    // 0x141fd901e: mov r9, r15
    r9 = v9834;

    // 0x141fd9021: xor r9, r8
    r9 = t232;

    // 0x141fd9024: imul r9, r8
    r9 = t233;

    // 0x141fd9028: mov rcx, r9
    rcx = v11104;

    // 0x141fd902b: shr rcx, 0x3c
    rcx = t234;

    // 0x141fd902f: mov r10, r9
    r10 = v11104;

    // 0x141fd9032: shr r10, 0x20
    r10 = t235;

    // 0x141fd9036: shr r10, cl
    r10 = t236;

    // 0x141fd9039: or rdi, rdx
    rdi = t237;

    // 0x141fd903c: xor r10, r9
    r10 = t238;

    // 0x141fd903f: imul r10, r8
    r10 = t239;

    // 0x141fd9043: xor r10, rsi
    r10 = t240;

    // 0x141fd9050: xor rcx, r10
    rcx = t241;

    // 0x141fd9053: mov r8, qword ptr [rbp - 0x48]
    r8 = v7316;

    // 0x141fd905a: mov rdx, r12
    rdx = v7335;

    // 0x141fd9070: sub r13, rax
    r13 = t242;

    // 0x141fd907f: or rcx, rdi
    rcx = t243;

    // 0x141fd9087: sete cl
    rcx = t244;

    // 0x141fd908d: mov r11, rcx
    r11 = v11229;

    // 0x141fd909e: xor r15, rdi
    r15 = t245;

    // 0x141fd90a1: imul r15, rdi
    r15 = t246;

    // 0x141fd90a5: mov rcx, r15
    rcx = v11258;

    // 0x141fd90a8: shr rcx, 0x3c
    rcx = t247;

    // 0x141fd90ac: mov r9, r15
    r9 = v11258;

    // 0x141fd90af: shr r9, 0x20
    r9 = t248;

    // 0x141fd90b3: shr r9, cl
    r9 = t249;

    // 0x141fd90b6: xor r9, r15
    r9 = t250;

    // 0x141fd90b9: imul r9, rdi
    r9 = t251;

    // 0x141fd90bd: xor r9, rsi
    r9 = t252;

    // 0x141fd90c0: sub r9, rax
    r9 = t253;

    // 0x141fd90c3: mov rsi, rax
    rsi = v10900;

    // 0x141fd90ca: sub r9, r13
    r9 = v11305;

    // 0x141fd90d7: add r15, r9
    r15 = t254;

    // 0x141fd90e4: mov rax, qword ptr [rbp - 0xf8]
    rax = v9355;

    // 0x141fd90eb: mov r9, rax
    r9 = v11346;

    // 0x141fd90ee: xor r9, r8
    r9 = t255;

    // 0x141fd90f1: imul r9, r8
    r9 = t256;

    // 0x141fd90f5: mov rcx, r9
    rcx = v11357;

    // 0x141fd90f8: shr rcx, 0x3c
    rcx = t257;

    // 0x141fd90fc: mov rdi, r9
    rdi = v11357;

    // 0x141fd90ff: shr rdi, 0x20
    rdi = t258;

    // 0x141fd9103: shr rdi, cl
    rdi = t259;

    // 0x141fd9106: xor rdi, r9
    rdi = t260;

    // 0x141fd9113: mov r10, rax
    r10 = v11346;

    // 0x141fd9116: xor r10, r9
    r10 = t261;

    // 0x141fd9119: imul r10, r9
    r10 = t262;

    // 0x141fd911d: mov rcx, r10
    rcx = v11404;

    // 0x141fd9120: shr rcx, 0x3c
    rcx = t263;

    // 0x141fd9124: mov rbx, r10
    rbx = v11404;

    // 0x141fd9127: shr rbx, 0x20
    rbx = t264;

    // 0x141fd912b: shr rbx, cl
    rbx = t265;

    // 0x141fd912e: imul rdi, r8
    rdi = t266;

    // 0x141fd9132: xor rbx, r10
    rbx = t267;

    // 0x141fd9135: imul rbx, r9
    rbx = t268;

    // 0x141fd913f: mov r14, qword ptr [rbp - 0x78]
    r14 = v7295;

    // 0x141fd914a: add r9, rsi
    r9 = v11313;

    // 0x141fd9157: sub r10, r9
    r10 = t269;

    // 0x141fd9165: xor rdi, rbx
    rdi = t270;

    // 0x141fd9175: sete r12b
    r12 = t271;

    // 0x141fd918a: mov r8, rax
    r8 = v11346;

    // 0x141fd918d: mov rdx, rax
    rdx = v11346;

    // 0x141fd9190: xor r8, rdi
    r8 = t272;

    // 0x141fd9193: imul r8, rdi
    r8 = t273;

    // 0x141fd9197: mov rcx, r8
    rcx = v11536;

    // 0x141fd919a: shr rcx, 0x3c
    rcx = t274;

    // 0x141fd919e: mov r11, r8
    r11 = v11536;

    // 0x141fd91a1: shr r11, 0x20
    r11 = t275;

    // 0x141fd91a5: shr r11, cl
    r11 = t276;

    // 0x141fd91a8: xor r11, r8
    r11 = t277;

    // 0x141fd91ab: imul r11, rdi
    r11 = t278;

    // 0x141fd91af: xor r11, rbx
    r11 = t279;

    // 0x141fd91c1: sete dil
    rdi = t280;

    // 0x141fd91d6: mov r8, rax
    r8 = v11346;

    // 0x141fd91d9: xor r8, rsi
    r8 = t281;

    // 0x141fd91dc: imul r8, rsi
    r8 = t282;

    // 0x141fd91e0: mov rcx, r8
    rcx = v11624;

    // 0x141fd91e3: shr rcx, 0x3c
    rcx = t283;

    // 0x141fd91e7: mov r11, r8
    r11 = v11624;

    // 0x141fd91ea: shr r11, 0x20
    r11 = t284;

    // 0x141fd91ee: shr r11, cl
    r11 = t285;

    // 0x141fd91f1: xor r11, r8
    r11 = t286;

    // 0x141fd91f4: imul r11, rsi
    r11 = t287;

    // 0x141fd91f8: mov r8d, r12d
    r8 = t288;

    // 0x141fd91fb: and r8b, dil
    r8 = t289;

    // 0x141fd91fe: and r8b, r14b
    r8 = t290;

    // 0x141fd9201: xor r11, rbx
    r11 = t291;

    // 0x141fd9213: mov rax, qword ptr [rbp - 0x60]
    rax = v8544;

    // 0x141fd9217: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9070;

    // 0x141fd9223: sete dil
    rdi = t292;

    // 0x141fd9227: mov r12d, edi
    r12 = t293;

    // 0x141fd9237: xor rdx, rdi
    rdx = t294;

    // 0x141fd923a: imul rdx, rdi
    rdx = t295;

    // 0x141fd923e: mov rcx, rdx
    rcx = v11743;

    // 0x141fd9241: shr rcx, 0x3c
    rcx = t296;

    // 0x141fd9245: mov r14, rdx
    r14 = v11743;

    // 0x141fd9248: shr r14, 0x20
    r14 = t297;

    // 0x141fd924c: shr r14, cl
    r14 = t298;

    // 0x141fd924f: xor r14, rdx
    r14 = t299;

    // 0x141fd9252: imul r14, rdi
    r14 = t300;

    // 0x141fd9256: xor r14, rbx
    r14 = t301;

    // 0x141fd9259: sub r14, qword ptr [rbp - 0x50]
    r14 = t302;

    // 0x141fd925d: sub r14, r13
    r14 = v11790;

    // 0x141fd9260: sub r14, r15
    r14 = v11798;

    // 0x141fd9263: sub r14, r10
    r14 = v11806;

    // 0x141fd9270: add rax, r14
    rax = t303;

    // 0x141fd9273: add r9, qword ptr [rbp - 0x88]
    r9 = t304;

    // 0x141fd927a: add r9, r10
    r9 = v11832;

    // 0x141fd9287: add rcx, r9
    rcx = t305;

    // 0x141fd9295: mov r9, rdx
    r9 = v11860;

    // 0x141fd929c: add rcx, rax
    rcx = v11850;

    // 0x141fd92a6: mov r15, qword ptr [rbp - 0xf0]
    r15 = v7335;

    // 0x141fd92b6: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10105;

    // 0x141fd92ba: mov rax, rsi
    rax = v11922;

    // 0x141fd92c0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9316;

    // 0x141fd92c4: sub rax, rcx
    rax = t306;

    // 0x141fd92c7: imul rax, qword ptr [rbp - 0x38]
    rax = v11935;

    // 0x141fd92cc: add rax, rcx
    rax = t307;

    // 0x141fd92cf: mov r11, qword ptr [rbp - 0x100]
    r11 = v9277;

    // 0x141fd92d6: sub r11, rax
    r11 = t308;

    // 0x141fd92e5: mov r10, qword ptr [rbp - 0x10]
    r10 = v10792;

    // 0x141fd92e9: mov rdi, r10
    rdi = v11989;

    // 0x141fd92f0: sub rsi, rax
    rsi = t309;

    // 0x141fd92f3: sub rsi, rdi
    rsi = v11997;

    // 0x141fd92ff: sub r11, rdx
    r11 = v11957;

    // 0x141fd9302: add rdx, rax
    rdx = v11947;

    // 0x141fd930e: mov r8, qword ptr [rbp - 0x40]
    r8 = v10390;

    // 0x141fd9315: sub r8, rax
    r8 = t309;

    // 0x141fd9318: sub r8, rdi
    r8 = v12061;

    // 0x141fd931b: sub r8, rsi
    r8 = v12069;

    // 0x141fd931e: mov rax, r11
    rax = v12019;

    // 0x141fd9321: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11229;

    // 0x141fd9329: add rdx, rax
    rdx = v12027;

    // 0x141fd932c: sub r8, rax
    r8 = v12077;

    // 0x141fd932f: sub r11, rax
    r11 = v12019;

    // 0x141fd9337: add rdx, r8
    rdx = v12093;

    // 0x141fd933a: mov rax, r11
    rax = v12109;

    // 0x141fd933d: sub rax, r8
    rax = v12129;

    // 0x141fd9344: add rax, rdx
    rax = v12121;

    // 0x141fd934e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9290;

    // 0x141fd9355: mov r12, rdi
    r12 = v12162;

    // 0x141fd9358: sub r12, qword ptr [rbp - 0x30]
    r12 = v12164;

    // 0x141fd9362: mov al, byte ptr [rbp - 0x70]
    rax = t310;

    // 0x141fd9367: or al, byte ptr [rbp - 1]
    rax = t310;

    // 0x141fd9374: mov rax, r10
    rax = v11989;

    // 0x141fd9377: or rax, rdx
    rax = v12194;

    // 0x141fd939b: mov ecx, edi
    rcx = t311;

    // 0x141fd939d: and ecx, edx
    rcx = t312;

    // 0x141fd939f: add ecx, ecx
    rcx = t313;

    // 0x141fd93a1: lea esi, [rdi + rdx]
    rsi = t314;

    // 0x141fd93aa: and esi, r9d
    rsi = t315;

    // 0x141fd93ad: neg ecx
    rcx = t316;

    // 0x141fd93af: lea r15d, [rdi + rcx]
    r15 = t317;

    // 0x141fd93b3: add r15d, 0x1776ae29
    r15 = t318;

    // 0x141fd93ba: mov r13, rdi
    r13 = v12162;

    // 0x141fd93bd: and r15d, r9d
    r15 = t319;

    // 0x141fd93c0: mov r14, rdi
    r14 = v12162;

    // 0x141fd93c3: shr r14, 0x1f
    r14 = t320;

    // 0x141fd93c7: mov r10, rdi
    r10 = v12162;

    // 0x141fd93ca: shr r10, 0x1e
    r10 = t321;

    // 0x141fd93ce: and r10d, 0x4d2bc4d0
    r10 = t322;

    // 0x141fd93d9: setb cl
    rcx = t323;

    // 0x141fd93e2: seta r8b
    r8 = t324;

    // 0x141fd93e6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9085;

    // 0x141fd93f8: add r14d, ecx
    r14 = t325;

    // 0x141fd9400: lea esi, [r14 + rdx]
    rsi = t326;

    // 0x141fd9404: mov ebx, esi
    rbx = t326;

    // 0x141fd9406: sub esi, r10d
    rsi = t327;

    // 0x141fd9409: sub esi, r8d
    rsi = t328;

    // 0x141fd940c: mov r11d, esi
    r11 = t328;

    // 0x141fd940f: shl rsi, 0x1f
    rsi = t329;

    // 0x141fd9413: or r15, rsi
    r15 = t330;

    // 0x141fd9416: and ebx, r9d
    rbx = t331;

    // 0x141fd9419: and r11d, r9d
    r11 = t332;

    // 0x141fd941c: mov rsi, rdi
    rsi = v12162;

    // 0x141fd941f: shr rsi, 0x3e
    rsi = t333;

    // 0x141fd942a: sete r14b
    r14 = t334;

    // 0x141fd942e: and cl, r14b
    rcx = t335;

    // 0x141fd9433: setb dl
    rdx = t336;

    // 0x141fd9436: or dl, cl
    rdx = t337;

    // 0x141fd943b: seta cl
    rcx = t338;

    // 0x141fd9448: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8870;

    // 0x141fd944f: mov rbx, qword ptr [rbp - 0x148]
    rbx = v9813;

    // 0x141fd945a: or r10d, r8d
    r10 = t339;

    // 0x141fd945d: neg r10d
    r10 = t340;

    // 0x141fd9467: sete bl
    rbx = t341;

    // 0x141fd946a: add dl, sil
    rdx = t342;

    // 0x141fd946d: and r8b, bl
    r8 = t343;

    // 0x141fd9470: or r8b, cl
    r8 = t344;

    // 0x141fd9478: sbb dl, r8b
    rdx = t345;

    // 0x141fd947b: movzx ecx, dl
    rcx = t346;

    // 0x141fd947e: shl rcx, 0x3e
    rcx = t347;

    // 0x141fd948c: and r15, rdx
    r15 = t348;

    // 0x141fd948f: or r15, rcx
    r15 = t349;

    // 0x141fd9492: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11709;

    // 0x141fd9496: sub r15, rdx
    r15 = v12631;

    // 0x141fd94a0: mov rcx, r15
    rcx = v12640;

    // 0x141fd94a3: sub rcx, rax
    rcx = v12659;

    // 0x141fd94a6: sub r12, rax
    r12 = v12166;

    // 0x141fd94a9: add rax, rdx
    rax = v12638;

    // 0x141fd94ac: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11483;

    // 0x141fd94b4: add rax, rcx
    rax = v12687;

    // 0x141fd94b7: sub r12, rcx
    r12 = v12669;

    // 0x141fd94ba: mov r8, qword ptr [rbp - 0x60]
    r8 = v11860;

    // 0x141fd94c2: add r12, rax
    r12 = v12691;

    // 0x141fd94d6: mov r10, qword ptr [rbp - 0xf0]
    r10 = v7335;

    // 0x141fd94f7: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7493;

    // 0x141fd9508: mov rax, qword ptr [rbp - 0x48]
    rax = v12194;

    // 0x141fd950c: or rax, qword ptr [rbp - 0x20]
    rax = v11201;

    // 0x141fd9510: or rax, qword ptr [rbp - 0x18]
    rax = v11229;

    // 0x141fd9518: or rax, qword ptr [rbp - 0x10]
    rax = v10792;

    // 0x141fd9520: sub rdx, rsi
    rdx = v12769;

    // 0x141fd9523: add rsi, rcx
    rsi = v12736;

    // 0x141fd9533: mov rsi, r8
    rsi = v12707;

    // 0x141fd9536: mov r9, r8
    r9 = v12707;

    // 0x141fd9539: or rsi, rdi
    rsi = v12685;

    // 0x141fd953c: mov r8, rdi
    r8 = v12685;

    // 0x141fd9543: mov r11, rsi
    r11 = v12845;

    // 0x141fd954d: add rcx, rdx
    rcx = v12833;

    // 0x141fd9564: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9316;

    // 0x141fd9568: sub rsi, rdx
    rsi = t350;

    // 0x141fd9575: add rcx, rsi
    rcx = t351;

    // 0x141fd9578: mov rsi, qword ptr [rbp - 0x158]
    rsi = v8665;

    // 0x141fd958d: sub rsi, rax
    rsi = v12933;

    // 0x141fd9590: mov rdi, rsi
    rdi = v12941;

    // 0x141fd95a0: sub rcx, rax
    rcx = v12911;

    // 0x141fd95a3: add rax, rdx
    rax = v12892;

    // 0x141fd95aa: mov r10, r8
    r10 = v12852;

    // 0x141fd95ad: sub rcx, rsi
    rcx = v12961;

    // 0x141fd95b0: add rax, rsi
    rax = v12969;

    // 0x141fd95c4: add rdx, rcx
    rdx = v13001;

    // 0x141fd95cb: mov rax, qword ptr [rbp - 0x108]
    rax = v8786;

    // 0x141fd95d6: add rax, qword ptr [rbp - 0x150]
    rax = v8415;

    // 0x141fd95e4: mov r9, qword ptr [rbp - 0x68]
    r9 = v10105;

    // 0x141fd95eb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9355;

    // 0x141fd95f2: or eax, ecx
    rax = t352;

    // 0x141fd95f4: lea r12d, [r9 + rcx]
    r12 = t353;

    // 0x141fd95f8: mov edx, r12d
    rdx = t353;

    // 0x141fd9608: and edx, eax
    rdx = t354;

    // 0x141fd9612: mov r15, rcx
    r15 = v13061;

    // 0x141fd9615: shr rcx, 0x1d
    rcx = t355;

    // 0x141fd9619: mov r13, r9
    r13 = v13057;

    // 0x141fd9626: lea ebx, [rcx + r13]
    rbx = t356;

    // 0x141fd962a: or r13d, ecx
    r13 = t357;

    // 0x141fd9631: seta al
    rax = t358;

    // 0x141fd963a: seta r8b
    r8 = t359;

    // 0x141fd963e: add ebx, eax
    rbx = t360;

    // 0x141fd9640: mov esi, ebx
    rsi = t360;

    // 0x141fd9642: and esi, edi
    rsi = t361;

    // 0x141fd9644: sub ebx, r13d
    rbx = t362;

    // 0x141fd9647: sub ebx, r8d
    rbx = t363;

    // 0x141fd964a: and edi, ebx
    rdi = t364;

    // 0x141fd964c: shl rbx, 0x1d
    rbx = t365;

    // 0x141fd9650: or r12, rbx
    r12 = v13229;

    // 0x141fd9653: mov r14, r9
    r14 = v13057;

    // 0x141fd965a: mov rdx, r15
    rdx = v13112;

    // 0x141fd965d: shr rdx, 0x3a
    rdx = t366;

    // 0x141fd9664: or bl, dl
    rbx = t367;

    // 0x141fd9669: seta r11b
    r11 = t368;

    // 0x141fd966d: add ecx, eax
    rcx = t369;

    // 0x141fd9675: sete cl
    rcx = t370;

    // 0x141fd9678: and al, cl
    rax = t371;

    // 0x141fd967a: or al, r11b
    rax = t372;

    // 0x141fd967f: seta cl
    rcx = t373;

    // 0x141fd9682: add r13d, r8d
    r13 = t374;

    // 0x141fd9685: neg r13d
    r13 = t375;

    // 0x141fd968f: sete sil
    rsi = t376;

    // 0x141fd9693: add r14b, dl
    r14 = t367;

    // 0x141fd9696: add r14b, al
    r14 = t377;

    // 0x141fd9699: and r8b, sil
    r8 = t378;

    // 0x141fd969c: or r8b, cl
    r8 = t379;

    // 0x141fd969f: add r8b, bl
    r8 = t380;

    // 0x141fd96a2: sub r14b, r8b
    r14 = t381;

    // 0x141fd96af: and r12, rax
    r12 = t382;

    // 0x141fd96b2: movzx eax, r14b
    rax = t383;

    // 0x141fd96b6: shl rax, 0x3a
    rax = t384;

    // 0x141fd96ba: or r12, rax
    r12 = t385;

    // 0x141fd96bd: mov r11, r9
    r11 = v13057;

    // 0x141fd96c0: mov rcx, r9
    rcx = v13057;

    // 0x141fd96c3: mov rdi, qword ptr [rbp - 0x168]
    rdi = v9303;

    // 0x141fd96ca: or rcx, rdi
    rcx = v13426;

    // 0x141fd96cd: lea rax, [r9 + rdi]
    rax = v13426;

    // 0x141fd96d1: mov rdx, rax
    rdx = v13435;

    // 0x141fd96d7: mov r9, qword ptr [rbp - 0x170]
    r9 = v9329;

    // 0x141fd96de: sub r9, r12
    r9 = t386;

    // 0x141fd96e1: mov rbx, qword ptr [rbp - 0x50]
    rbx = v12214;

    // 0x141fd96e9: mov rcx, rdi
    rcx = v13426;

    // 0x141fd96f6: and rcx, r8
    rcx = t387;

    // 0x141fd96f9: and rdx, r8
    rdx = t388;

    // 0x141fd9700: shr rdi, 0x29
    rdi = t389;

    // 0x141fd9707: or esi, edi
    rsi = t390;

    // 0x141fd970c: adc r11d, edi
    r11 = t391;

    // 0x141fd9715: sbb r11d, esi
    r11 = t392;

    // 0x141fd9718: shl r11, 0x29
    r11 = t393;

    // 0x141fd971c: mov rcx, rbx
    rcx = v13459;

    // 0x141fd971f: add r12, rbx
    r12 = v13415;

    // 0x141fd9722: sub rax, r12
    rax = t394;

    // 0x141fd9725: add rax, r11
    rax = t395;

    // 0x141fd972d: add rcx, rax
    rcx = v13579;

    // 0x141fd9730: sub r9, rcx
    r9 = v13449;

    // 0x141fd9733: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10390;

    // 0x141fd9737: mov r8, rbx
    r8 = v13599;

    // 0x141fd975e: or rcx, rdx
    rcx = v13639;

    // 0x141fd9761: mov rdi, r9
    rdi = v13591;

    // 0x141fd97cc: sub rcx, r12
    rcx = t394;

    // 0x141fd97cf: add rcx, rdx
    rcx = v13826;

    // 0x141fd97d2: sub rcx, rax
    rcx = v13834;

    // 0x141fd97d5: add rax, r12
    rax = v13555;

    // 0x141fd97d8: sub rcx, rdi
    rcx = v13842;

    // 0x141fd97db: sub r9, rdi
    r9 = v13591;

    // 0x141fd97de: add rax, rdi
    rax = v13850;

    // 0x141fd97e5: sub r9, rcx
    r9 = v13866;

    // 0x141fd97e8: add rax, rcx
    rax = v13874;

    // 0x141fd97eb: mov r14, qword ptr [rbp - 0x60]
    r14 = v11860;

    // 0x141fd97f3: add rax, r9
    rax = v13894;

    // 0x141fd97f6: mov r10, qword ptr [rbp - 0x48]
    r10 = v12786;

    // 0x141fd97fa: mov r15, qword ptr [rbp - 0x90]
    r15 = v12845;

    // 0x141fd9801: or r10, r15
    r10 = v13918;

    // 0x141fd9804: mov r8, qword ptr [rbp - 0x10]
    r8 = v10792;

    // 0x141fd9808: or r10, r8
    r10 = v13927;

    // 0x141fd980b: mov r9, r10
    r9 = v13929;

    // 0x141fd980e: or r8, qword ptr [rbp - 0x38]
    r8 = v10645;

    // 0x141fd9820: mov rsi, qword ptr [rbp - 0x190]
    rsi = v8889;

    // 0x141fd982b: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v9653;

    // 0x141fd9835: imul rcx, r8
    rcx = v13966;

    // 0x141fd983c: mov r10, qword ptr [rbp - 0x18]
    r10 = v11229;

    // 0x141fd9840: mov rdx, r10
    rdx = v13986;

    // 0x141fd9843: or rdx, qword ptr [rbp - 0x20]
    rdx = v11201;

    // 0x141fd9855: sub rdi, rcx
    rdi = v13999;

    // 0x141fd986a: sub rdx, rcx
    rdx = v14017;

    // 0x141fd986d: sub rdx, rdi
    rdx = v14021;

    // 0x141fd9870: add rdi, rcx
    rdi = v13978;

    // 0x141fd9877: add rdi, rdx
    rdi = v14045;

    // 0x141fd9884: mov rcx, qword ptr [rbp - 0x178]
    rcx = v9342;

    // 0x141fd988b: imul r12, rcx
    r12 = t396;

    // 0x141fd9893: add r12, rcx
    r12 = v14059;

    // 0x141fd9896: mov r8, qword ptr [rbp - 0x30]
    r8 = v11709;

    // 0x141fd989a: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9355;

    // 0x141fd98a1: sub rcx, r8
    rcx = v14079;

    // 0x141fd98a8: mov rcx, r9
    rcx = v14089;

    // 0x141fd98b5: mov rdx, qword ptr [rbp - 0x180]
    rdx = v9368;

    // 0x141fd98bc: imul r9, rdx
    r9 = t397;

    // 0x141fd98c4: add r9, rdx
    r9 = v14097;

    // 0x141fd98d8: mov r11, qword ptr [rbp - 0x188]
    r11 = v9381;

    // 0x141fd98fd: mov rbx, r13
    rbx = v14155;

    // 0x141fd9900: or rbx, r14
    rbx = v14162;

    // 0x141fd9903: imul rbx, rsi
    rbx = v14136;

    // 0x141fd9917: mov rsi, qword ptr [rbp - 0x118]
    rsi = v7341;

    // 0x141fd991e: sub rsi, r8
    rsi = v14193;

    // 0x141fd9921: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v12241;

    // 0x141fd9928: or rdx, r10
    rdx = v14203;

    // 0x141fd992b: imul rdx, rsi
    rdx = v14195;

    // 0x141fd992f: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v12640;

    // 0x141fd9936: sub rbx, rdx
    rbx = t398;

    // 0x141fd9939: sub rsi, rdx
    rsi = t399;

    // 0x141fd993c: add rdx, r8
    rdx = v14212;

    // 0x141fd9944: add rdx, rbx
    rdx = v14234;

    // 0x141fd9947: sub rsi, rbx
    rsi = v14226;

    // 0x141fd994e: add rsi, rdx
    rsi = v14246;

    // 0x141fd9962: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v7842;

    // 0x141fd9969: imul r10, rsi
    r10 = t400;

    // 0x141fd9971: add r10, rsi
    r10 = v14287;

    // 0x141fd9974: add rcx, r8
    rcx = v14077;

    // 0x141fd9977: mov r8, rcx
    r8 = v14305;

    // 0x141fd997a: mov r14, qword ptr [rbp - 0x198]
    r14 = v9407;

    // 0x141fd9992: mov rbx, qword ptr [rbp - 0x1a0]
    rbx = v9394;

    // 0x141fd99ac: mov edx, dword ptr [rbp - 0x80]
    rdx = t401;

    // 0x141fd99af: and dl, byte ptr [rbp - 0x98]
    rdx = t402;

    // 0x141fd99b5: and dl, byte ptr [rbp - 0x78]
    rdx = t403;

    // 0x141fd99bb: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11600;

    // 0x141fd99c5: or r14, r13
    r14 = v14155;

    // 0x141fd99cc: imul r14, rsi
    r14 = v14339;

    // 0x141fd99d7: mov r15, r14
    r15 = v14398;

    // 0x141fd99e1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10768;

    // 0x141fd99ef: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v9420;

    // 0x141fd99f6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10390;

    // 0x141fd99fa: sub rcx, rsi
    rcx = t404;

    // 0x141fd9a04: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7343;

    // 0x141fd9a0b: mov r14, qword ptr [rbp - 0x88]
    r14 = v11884;

    // 0x141fd9a15: mov r13, qword ptr [rbp - 0x100]
    r13 = v12143;

    // 0x141fd9a20: mov r13, qword ptr [rbp - 0xb0]
    r13 = v12713;

    // 0x141fd9a2b: mov r13, qword ptr [rbp - 0xe8]
    r13 = v12871;

    // 0x141fd9a36: mov r13, qword ptr [rbp - 0x58]
    r13 = v13013;

    // 0x141fd9a41: mov r13, qword ptr [rbp - 0x108]
    r13 = v13038;

    // 0x141fd9a79: mov rax, qword ptr [rbp - 0x118]
    rax = v14266;

    // 0x141fd9a9c: mov r12, rdx
    r12 = v14444;

    // 0x141fd9a9f: setne al
    rax = t405;

    // 0x141fd9aa2: or al, byte ptr [rbp - 1]
    rax = t405;

    // 0x141fd9aab: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11201;

    // 0x141fd9aaf: or rax, rdi
    rax = v14649;

    // 0x141fd9ab2: imul rax, rcx
    rax = v14429;

    // 0x141fd9ac0: imul rcx, rsi
    rcx = t406;

    // 0x141fd9ac4: sub rcx, rax
    rcx = t407;

    // 0x141fd9ac7: mov r8, qword ptr [rbp - 0x18]
    r8 = v11229;

    // 0x141fd9acf: add rcx, rax
    rcx = v14665;

    // 0x141fd9ad2: lea rax, [rcx + rsi]
    rax = t408;

    // 0x141fd9ad6: neg rcx
    rcx = t409;

    // 0x141fd9ad9: mov rdx, rcx
    rdx = v14699;

    // 0x141fd9adc: sub rdx, rsi
    rdx = t410;

    // 0x141fd9adf: add rdx, qword ptr [rbp - 0x30]
    rdx = v14709;

    // 0x141fd9ae3: mov r9, qword ptr [rbp - 0x28]
    r9 = v11483;

    // 0x141fd9aeb: add rax, rdx
    rax = v14697;

    // 0x141fd9aee: sub rcx, rdx
    rcx = v14699;

    // 0x141fd9af1: mov r10, qword ptr [rbp - 0x60]
    r10 = v11860;

    // 0x141fd9af9: add rcx, rax
    rcx = v14731;

    // 0x141fd9b0e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v10437;

    // 0x141fd9b15: imul rax, rcx
    rax = t411;

    // 0x141fd9b23: imul rdx, rcx
    rdx = t412;

    // 0x141fd9b31: add rcx, rdx
    rcx = t413;

    // 0x141fd9b34: imul rcx, qword ptr [rbp - 0x10]
    rcx = v14788;

    // 0x141fd9b39: sub rdx, rcx
    rdx = t414;

    // 0x141fd9b46: add rsi, rdx
    rsi = t415;

    // 0x141fd9b4d: sub rdx, rsi
    rdx = v14800;

    // 0x141fd9b5a: add rdi, rdx
    rdi = t416;

    // 0x141fd9b61: sub rdx, rdi
    rdx = v14822;

    // 0x141fd9b6e: add r8, rdx
    r8 = t417;

    // 0x141fd9b75: sub rdx, r8
    rdx = v14844;

    // 0x141fd9b82: add r9, rdx
    r9 = t418;

    // 0x141fd9b89: add rax, qword ptr [rbp - 0x130]
    rax = t419;

    // 0x141fd9b90: add rax, rcx
    rax = t420;

    // 0x141fd9b93: add rax, rsi
    rax = v14896;

    // 0x141fd9b96: add rax, rdi
    rax = v14904;

    // 0x141fd9b99: add rax, r8
    rax = v14912;

    // 0x141fd9b9c: add rax, r9
    rax = v14920;

    // 0x141fd9b9f: add rax, r14
    rax = t421;

    // 0x141fd9bac: add rcx, rax
    rcx = t422;

    // 0x141fd9bb6: pop rbp
    rbp = v7203;

    // 0x1404305af: mov rsp, r12
    rsp = v14636;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14459;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14472;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14485;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14498;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13908;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14049;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14069;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14313;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14107;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14185;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14590;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14297;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14753;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14986;

    // 0x14014ff7b: mov rax, rcx
    rax = v14980;

    // 0x14014ff88: mov r10, rsi
    r10 = v15114;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15122;

    // 0x14014ff96: mov rcx, r10
    rcx = v15122;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15036;

    // 0x14014ffa3: xor rbx, r10
    rbx = v15144;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v15160;

    // 0x14014ffad: shl rax, 0x30
    rax = t423;

    // 0x14014ffb1: or rax, r9
    rax = t424;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v15209;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v15211;

    // 0x140150003: sub r9, rdx
    r9 = v15231;

    // 0x140150006: mov rdx, rax
    rdx = v15178;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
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
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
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
    *(uint8_t*)0x7fff001fee97 = t439;
    *(uint8_t*)0x7fff001fee96 = t440;
    *(uint8_t*)0x7fff001fee95 = t441;
    *(uint8_t*)0x7fff001fee94 = t442;
    *(uint8_t*)0x7fff001fee93 = t443;
    *(uint8_t*)0x7fff001fee92 = t444;
    *(uint8_t*)0x7fff001fee91 = t445;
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
    *(uint8_t*)0x7fff001feecf = t446;
    *(uint8_t*)0x7fff001feece = t447;
    *(uint8_t*)0x7fff001feecd = t448;
    *(uint8_t*)0x7fff001feecc = t449;
    *(uint8_t*)0x7fff001feecb = t450;
    *(uint8_t*)0x7fff001feeca = t451;
    *(uint8_t*)0x7fff001feec9 = t452;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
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
    *(uint8_t*)0x7fff001fef2f = t460;
    *(uint8_t*)0x7fff001fef2e = t461;
    *(uint8_t*)0x7fff001fef2d = t462;
    *(uint8_t*)0x7fff001fef2c = t463;
    *(uint8_t*)0x7fff001fef2b = t464;
    *(uint8_t*)0x7fff001fef2a = t465;
    *(uint8_t*)0x7fff001fef29 = t466;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t467;
    *(uint8_t*)0x7fff001fef3e = t468;
    *(uint8_t*)0x7fff001fef3d = t469;
    *(uint8_t*)0x7fff001fef3c = t470;
    *(uint8_t*)0x7fff001fef3b = t471;
    *(uint8_t*)0x7fff001fef3a = t472;
    *(uint8_t*)0x7fff001fef39 = t473;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t474;
    *(uint8_t*)0x7fff001fef46 = t475;
    *(uint8_t*)0x7fff001fef45 = t476;
    *(uint8_t*)0x7fff001fef44 = t477;
    *(uint8_t*)0x7fff001fef43 = t478;
    *(uint8_t*)0x7fff001fef42 = t479;
    *(uint8_t*)0x7fff001fef41 = t480;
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
    *(uint8_t*)0x7fff001fef67 = t481;
    *(uint8_t*)0x7fff001fef66 = t482;
    *(uint8_t*)0x7fff001fef65 = t483;
    *(uint8_t*)0x7fff001fef64 = t484;
    *(uint8_t*)0x7fff001fef63 = t485;
    *(uint8_t*)0x7fff001fef62 = t486;
    *(uint8_t*)0x7fff001fef61 = t487;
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
    *(uint8_t*)0x7fff001fef97 = t488;
    *(uint8_t*)0x7fff001fef96 = t489;
    *(uint8_t*)0x7fff001fef95 = t490;
    *(uint8_t*)0x7fff001fef94 = t491;
    *(uint8_t*)0x7fff001fef93 = t492;
    *(uint8_t*)0x7fff001fef92 = t493;
    *(uint8_t*)0x7fff001fef91 = t494;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t495;
    *(uint8_t*)0x7fff001fef9e = t496;
    *(uint8_t*)0x7fff001fef9d = t497;
    *(uint8_t*)0x7fff001fef9c = t498;
    *(uint8_t*)0x7fff001fef9b = t499;
    *(uint8_t*)0x7fff001fef9a = t500;
    *(uint8_t*)0x7fff001fef99 = t501;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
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

    // 0x1403e1111: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142031cb5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142031cc6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14163d1c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t481;
    *(uint8_t*)0x7fff001fee36 = t482;
    *(uint8_t*)0x7fff001fee35 = t483;
    *(uint8_t*)0x7fff001fee34 = t484;
    *(uint8_t*)0x7fff001fee33 = t485;
    *(uint8_t*)0x7fff001fee32 = t486;
    *(uint8_t*)0x7fff001fee31 = t487;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14163d1d8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14163d1f7: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x30;

    // 0x14163d20c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2857;

    // 0x14163d21c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x61826bbe5ef9b886;

    // 0x14163d23b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2908;

    // 0x14163d272: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v2976;

    // 0x14163d2a2: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0xb821c70f;

    // 0x14163d2b8: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xd20eb8cd52d30576;

    // 0x14163d2e5: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2894;

    // 0x14163d2f3: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3139;

    // 0x14163d335: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3050;

    // 0x14163d356: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3071;

    // 0x14163d361: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3294;

    // 0x14163d39f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xf9ada64c7952b1e;

    // 0x14163d3a6: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3370;

    // 0x14163d3d1: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v2848;

    // 0x14163d42c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v3481;

    // 0x14163d4a1: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d4aa: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d4b4: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x14163d4f2: test r13d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d502: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d513: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d521: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14163d54a: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v3982;

    // 0x14163d671: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t509;
    *(uint8_t*)0x7fff001fedde = t510;
    *(uint8_t*)0x7fff001feddd = t511;
    *(uint8_t*)0x7fff001feddc = t512;
    *(uint8_t*)0x7fff001feddb = t513;
    *(uint8_t*)0x7fff001fedda = t514;
    *(uint8_t*)0x7fff001fedd9 = t515;
    *(uint64_t*)0x7fff001fedd8 = v4111;

    // 0x14163d6d5: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v4429;

    // 0x14163d6dd: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t516;
    *(uint8_t*)0x7fff001fed8e = t517;
    *(uint8_t*)0x7fff001fed8d = t518;
    *(uint8_t*)0x7fff001fed8c = t519;
    *(uint8_t*)0x7fff001fed8b = t520;
    *(uint8_t*)0x7fff001fed8a = t521;
    *(uint8_t*)0x7fff001fed89 = t522;
    *(uint64_t*)0x7fff001fed88 = v4442;

    // 0x14163d6e8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t523;
    *(uint8_t*)0x7fff001fed86 = t524;
    *(uint8_t*)0x7fff001fed85 = t525;
    *(uint8_t*)0x7fff001fed84 = t526;
    *(uint8_t*)0x7fff001fed83 = t527;
    *(uint8_t*)0x7fff001fed82 = t528;
    *(uint8_t*)0x7fff001fed81 = t529;
    *(uint64_t*)0x7fff001fed80 = v4455;

    // 0x14163d6f3: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t530;
    *(uint8_t*)0x7fff001fed7e = t531;
    *(uint8_t*)0x7fff001fed7d = t532;
    *(uint8_t*)0x7fff001fed7c = t533;
    *(uint8_t*)0x7fff001fed7b = t534;
    *(uint8_t*)0x7fff001fed7a = t535;
    *(uint8_t*)0x7fff001fed79 = t536;
    *(uint64_t*)0x7fff001fed78 = v4468;

    // 0x14163d701: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t537;
    *(uint8_t*)0x7fff001fed76 = t538;
    *(uint8_t*)0x7fff001fed75 = t539;
    *(uint8_t*)0x7fff001fed74 = t540;
    *(uint8_t*)0x7fff001fed73 = t541;
    *(uint8_t*)0x7fff001fed72 = t542;
    *(uint8_t*)0x7fff001fed71 = t543;
    *(uint64_t*)0x7fff001fed70 = v4481;

    // 0x14163d70f: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t544;
    *(uint8_t*)0x7fff001fedce = t545;
    *(uint8_t*)0x7fff001fedcd = t546;
    *(uint8_t*)0x7fff001fedcc = t547;
    *(uint8_t*)0x7fff001fedcb = t548;
    *(uint8_t*)0x7fff001fedca = t549;
    *(uint8_t*)0x7fff001fedc9 = t550;
    *(uint64_t*)0x7fff001fedc8 = v4494;

    // 0x14163d71a: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t551;
    *(uint8_t*)0x7fff001fed6e = t552;
    *(uint8_t*)0x7fff001fed6d = t553;
    *(uint8_t*)0x7fff001fed6c = t554;
    *(uint8_t*)0x7fff001fed6b = t555;
    *(uint8_t*)0x7fff001fed6a = t556;
    *(uint8_t*)0x7fff001fed69 = t557;
    *(uint64_t*)0x7fff001fed68 = v4507;

    // 0x14163d72d: mov word ptr [r11 + rcx], r14w
    *(uint16_t*)0x7fff001fed58 = 0xc70f;

    // 0x14163d748: cmp r10, rcx
    *(bytes<0>*)<sym> = t558;

    // 0x14163d77a: and r9d, esi
    *(bytes<0>*)<sym> = t559;

    // 0x14163d780: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t560;
    *(uint8_t*)0x7fff001fee16 = t561;
    *(uint8_t*)0x7fff001fee15 = t562;
    *(uint8_t*)0x7fff001fee14 = t563;
    *(uint8_t*)0x7fff001fee13 = t564;
    *(uint8_t*)0x7fff001fee12 = t565;
    *(uint8_t*)0x7fff001fee11 = t566;
    *(uint64_t*)0x7fff001fee10 = v4613;

    // 0x14163d85c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4875;

    // 0x14163d87c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4910;

    // 0x14163d892: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4927;

    // 0x14163d8a8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4944;

    // 0x14163d8df: mov qword ptr [rcx + r15], rdi
    *(uint64_t*)0x7fff001fed58 = v4095;

    // 0x14163d8e6: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5012;

    // 0x14163d9d4: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5296;

    // 0x14163da24: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x713b107ae775fff3;

    // 0x14163da66: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5472;

    // 0x14163db8b: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v5812;

    // 0x14163dc06: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v5847;

    // 0x14163dc14: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = t567;
    *(uint8_t*)0x7fff001fedee = t568;
    *(uint8_t*)0x7fff001feded = t569;
    *(uint8_t*)0x7fff001fedec = t570;
    *(uint8_t*)0x7fff001fedeb = t571;
    *(uint8_t*)0x7fff001fedea = t572;
    *(uint8_t*)0x7fff001fede9 = t573;
    *(uint64_t*)0x7fff001fede8 = v5994;

    // 0x14163dc58: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v6071;

    // 0x14163dc65: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5459;

    // 0x14163dca2: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v6207;

    // 0x14163dcad: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t567;
    *(uint8_t*)0x7fff001fee46 = t568;
    *(uint8_t*)0x7fff001fee45 = t569;
    *(uint8_t*)0x7fff001fee44 = t570;
    *(uint8_t*)0x7fff001fee43 = t571;
    *(uint8_t*)0x7fff001fee42 = t572;
    *(uint8_t*)0x7fff001fee41 = t573;
    *(uint64_t*)0x7fff001fee40 = v5994;

    // 0x14163dcb0: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t574;
    *(uint8_t*)0x7fff001fee4e = t575;
    *(uint8_t*)0x7fff001fee4d = t576;
    *(uint8_t*)0x7fff001fee4c = t577;
    *(uint8_t*)0x7fff001fee4b = t578;
    *(uint8_t*)0x7fff001fee4a = t579;
    *(uint8_t*)0x7fff001fee49 = t580;
    *(uint64_t*)0x7fff001fee48 = v6229;

    // 0x14163dcd9: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t581;
    *(uint8_t*)0x7fff001fedce = t582;
    *(uint8_t*)0x7fff001fedcd = t583;
    *(uint8_t*)0x7fff001fedcc = t584;
    *(uint8_t*)0x7fff001fedcb = t585;
    *(uint8_t*)0x7fff001fedca = t586;
    *(uint8_t*)0x7fff001fedc9 = t587;
    *(uint64_t*)0x7fff001fedc8 = v6302;

    // 0x14163dd26: or ecx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x14163dd28: cmp r13, rsi
    *(bytes<0>*)<sym> = t589;

    // 0x14163dd2b: adc r8d, eax
    *(bytes<0>*)<sym> = t590;

    // 0x14163dd31: cmp r13, r12
    *(bytes<0>*)<sym> = t591;

    // 0x14163dd34: sbb r8d, ecx
    *(bytes<0>*)<sym> = t592;

    // 0x14163dd81: or eax, edi
    *(bytes<0>*)<sym> = t593;

    // 0x14163dd83: cmp rcx, r13
    *(bytes<0>*)<sym> = t594;

    // 0x14163dd86: adc r12d, edi
    *(bytes<0>*)<sym> = t595;

    // 0x14163dd8c: cmp rcx, rsi
    *(bytes<0>*)<sym> = t596;

    // 0x14163dd8f: sbb r12d, eax
    *(bytes<0>*)<sym> = t597;

    // 0x14163dd96: mov qword ptr [rcx + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t598;
    *(uint8_t*)0x7fff001fee76 = t599;
    *(uint8_t*)0x7fff001fee75 = t600;
    *(uint8_t*)0x7fff001fee74 = t601;
    *(uint8_t*)0x7fff001fee73 = t602;
    *(uint8_t*)0x7fff001fee72 = t603;
    *(uint8_t*)0x7fff001fee71 = t604;
    *(uint64_t*)0x7fff001fee70 = v6341;

    // 0x14163ddb6: mov qword ptr [rcx + 0xe8], r12
    *(uint8_t*)0x7fff001fef2f = t605;
    *(uint8_t*)0x7fff001fef2e = t606;
    *(uint8_t*)0x7fff001fef2d = t607;
    *(uint8_t*)0x7fff001fef2c = t608;
    *(uint8_t*)0x7fff001fef2b = t609;
    *(uint8_t*)0x7fff001fef2a = t610;
    *(uint8_t*)0x7fff001fef29 = t611;
    *(uint64_t*)0x7fff001fef28 = v6646;

    // 0x14163de2f: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v6773;

    // 0x14163de46: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t612;
    *(uint8_t*)0x7fff001fef96 = t613;
    *(uint8_t*)0x7fff001fef95 = t614;
    *(uint8_t*)0x7fff001fef94 = t615;
    *(uint8_t*)0x7fff001fef93 = t616;
    *(uint8_t*)0x7fff001fef92 = t617;
    *(uint8_t*)0x7fff001fef91 = t618;
    *(uint64_t*)0x7fff001fef90 = v6805;

    // 0x14163de6c: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t619;
    *(uint8_t*)0x7fff001fefb6 = t620;
    *(uint8_t*)0x7fff001fefb5 = t621;
    *(uint8_t*)0x7fff001fefb4 = t622;
    *(uint8_t*)0x7fff001fefb3 = t623;
    *(uint8_t*)0x7fff001fefb2 = t624;
    *(uint8_t*)0x7fff001fefb1 = t625;
    *(uint64_t*)0x7fff001fefb0 = v6866;

    // 0x14163deb8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6935;

    // 0x14163ded0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6964;

    // 0x141fd838b: push rbp
    *(uint8_t*)0x7fff001fee37 = t626;
    *(uint8_t*)0x7fff001fee36 = t627;
    *(uint8_t*)0x7fff001fee35 = t628;
    *(uint8_t*)0x7fff001fee34 = t629;
    *(uint8_t*)0x7fff001fee33 = t630;
    *(uint8_t*)0x7fff001fee32 = t631;
    *(uint8_t*)0x7fff001fee31 = t632;
    *(uint64_t*)0x7fff001fee30 = v7203;

    // 0x141fd83ab: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xc2e8a1ab257c2445;

    // 0x141fd83ae: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141fd83bc: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x157ab0a011f78461;

    // 0x141fd83bf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141fd83cd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfa2f8d7f99db0dd7;

    // 0x141fd83e3: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xc2e8a1ab257c2446;

    // 0x141fd83f8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfa2f8d7f99db0dd8;

    // 0x141fd840d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x157ab0a011f78462;

    // 0x141fd8423: lea eax, [rdx + 0x30]
    *(bytes<0>*)<sym> = t633;

    // 0x141fd842b: and eax, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x141fd8433: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t635;
    *(uint8_t*)0x7fff001fed1e = t636;
    *(uint8_t*)0x7fff001fed1d = t637;
    *(uint8_t*)0x7fff001fed1c = t638;
    *(uint8_t*)0x7fff001fed1b = t639;
    *(uint8_t*)0x7fff001fed1a = t640;
    *(uint8_t*)0x7fff001fed19 = t641;
    *(uint64_t*)0x7fff001fed18 = v7341;

    // 0x141fd8440: cmp eax, 0x30
    *(bytes<0>*)<sym> = t642;

    // 0x141fd8446: add ecx, edx
    *(bytes<0>*)<sym> = t643;

    // 0x141fd8459: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t644;

    // 0x141fd8467: movzx ecx, dl
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x141fd848c: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v7493;

    // 0x141fd84b5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30;

    // 0x141fd84e3: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v7343;

    // 0x141fd84ea: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v7607;

    // 0x141fd8554: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t647;
    *(uint8_t*)0x7fff001fed5e = t648;
    *(uint8_t*)0x7fff001fed5d = t649;
    *(uint8_t*)0x7fff001fed5c = t650;
    *(uint8_t*)0x7fff001fed5b = t651;
    *(uint8_t*)0x7fff001fed5a = t652;
    *(uint8_t*)0x7fff001fed59 = t653;
    *(uint64_t*)0x7fff001fed58 = v7729;

    // 0x141fd858b: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x33;
    *(uint8_t*)0x7fff001fedc1 = 0x75;
    *(uint64_t*)0x7fff001fedc0 = v7800;

    // 0x141fd8596: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v7827;

    // 0x141fd85a1: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t654;
    *(uint8_t*)0x7fff001fec7e = t655;
    *(uint8_t*)0x7fff001fec7d = t656;
    *(uint8_t*)0x7fff001fec7c = t657;
    *(uint8_t*)0x7fff001fec7b = t658;
    *(uint8_t*)0x7fff001fec7a = t659;
    *(uint8_t*)0x7fff001fec79 = t660;
    *(uint64_t*)0x7fff001fec78 = v7842;

    // 0x141fd85c6: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7295;

    // 0x141fd85ca: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v7884;

    // 0x141fd85de: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = 0x32;
    *(uint8_t*)0x7fff001fec86 = 0xd1;
    *(uint8_t*)0x7fff001fec85 = 0x8a;
    *(uint8_t*)0x7fff001fec84 = 0xf5;
    *(uint8_t*)0x7fff001fec83 = 0x17;
    *(uint8_t*)0x7fff001fec82 = 0x27;
    *(uint8_t*)0x7fff001fec81 = 0xc7;
    *(uint64_t*)0x7fff001fec80 = v7914;

    // 0x141fd85f5: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0xbb;
    *(uint8_t*)0x7fff001fed0e = 0xa8;
    *(uint8_t*)0x7fff001fed0d = 0x2f;
    *(uint8_t*)0x7fff001fed0c = 0x5e;
    *(uint8_t*)0x7fff001fed0b = 0x8a;
    *(uint8_t*)0x7fff001fed0a = 0xa9;
    *(uint8_t*)0x7fff001fed09 = 0xe8;
    *(uint64_t*)0x7fff001fed08 = v7941;

    // 0x141fd8600: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7960;

    // 0x141fd860f: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x55fd0101;

    // 0x141fd869a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t661;
    *(uint8_t*)0x7fff001fee16 = t662;
    *(uint8_t*)0x7fff001fee15 = t663;
    *(uint8_t*)0x7fff001fee14 = t664;
    *(uint8_t*)0x7fff001fee13 = t665;
    *(uint8_t*)0x7fff001fee12 = t666;
    *(uint8_t*)0x7fff001fee11 = t667;
    *(uint64_t*)0x7fff001fee10 = v8097;

    // 0x141fd86a1: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t668;
    *(uint8_t*)0x7fff001fee1e = t669;
    *(uint8_t*)0x7fff001fee1d = t670;
    *(uint8_t*)0x7fff001fee1c = t671;
    *(uint8_t*)0x7fff001fee1b = t672;
    *(uint8_t*)0x7fff001fee1a = t673;
    *(uint8_t*)0x7fff001fee19 = t674;
    *(uint64_t*)0x7fff001fee18 = v8116;

    // 0x141fd86a8: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t675;
    *(uint8_t*)0x7fff001fee0e = t676;
    *(uint8_t*)0x7fff001fee0d = t677;
    *(uint8_t*)0x7fff001fee0c = t678;
    *(uint8_t*)0x7fff001fee0b = t679;
    *(uint8_t*)0x7fff001fee0a = t680;
    *(uint8_t*)0x7fff001fee09 = t681;
    *(uint64_t*)0x7fff001fee08 = v8135;

    // 0x141fd86af: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t682;
    *(uint8_t*)0x7fff001fedf6 = t683;
    *(uint8_t*)0x7fff001fedf5 = t684;
    *(uint8_t*)0x7fff001fedf4 = t685;
    *(uint8_t*)0x7fff001fedf3 = t686;
    *(uint8_t*)0x7fff001fedf2 = t687;
    *(uint8_t*)0x7fff001fedf1 = t688;
    *(uint64_t*)0x7fff001fedf0 = v8154;

    // 0x141fd86b7: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v8173;

    // 0x141fd86c1: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t689;
    *(uint8_t*)0x7fff001fedfe = t690;
    *(uint8_t*)0x7fff001fedfd = t691;
    *(uint8_t*)0x7fff001fedfc = t692;
    *(uint8_t*)0x7fff001fedfb = t693;
    *(uint8_t*)0x7fff001fedfa = t694;
    *(uint8_t*)0x7fff001fedf9 = t695;
    *(uint64_t*)0x7fff001fedf8 = v8188;

    // 0x141fd86df: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v8218;

    // 0x141fd8761: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v8361;

    // 0x141fd8778: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8390;

    // 0x141fd87c4: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v7339;

    // 0x141fd87f3: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v7316;

    // 0x141fd87fa: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8544;

    // 0x141fd880e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8573;

    // 0x141fd883d: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v8415;

    // 0x141fd8848: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xbc;
    *(uint8_t*)0x7fff001fecd6 = 0x16;
    *(uint8_t*)0x7fff001fecd5 = 0x5b;
    *(uint8_t*)0x7fff001fecd4 = 0xcc;
    *(uint8_t*)0x7fff001fecd3 = 0x8;
    *(uint8_t*)0x7fff001fecd2 = 0xa7;
    *(uint8_t*)0x7fff001fecd1 = 0x30;
    *(uint64_t*)0x7fff001fecd0 = v8628;

    // 0x141fd8868: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x61;
    *(uint8_t*)0x7fff001fecde = 0x77;
    *(uint8_t*)0x7fff001fecdd = 0x1a;
    *(uint8_t*)0x7fff001fecdc = 0xf2;
    *(uint8_t*)0x7fff001fecdb = 0x29;
    *(uint8_t*)0x7fff001fecda = 0x92;
    *(uint8_t*)0x7fff001fecd9 = 0xaa;
    *(uint64_t*)0x7fff001fecd8 = v8665;

    // 0x141fd88d7: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v8786;

    // 0x141fd8916: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v8870;

    // 0x141fd892a: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v8889;

    // 0x141fd8958: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8938;

    // 0x141fd8964: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8955;

    // 0x141fd8970: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8972;

    // 0x141fd897c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v8989;

    // 0x141fd8988: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9006;

    // 0x141fd8990: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9021;

    // 0x141fd899b: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9036;

    // 0x141fd89a7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9053;

    // 0x141fd89b3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9070;

    // 0x141fd89bb: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v9085;

    // 0x141fd8a33: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd8a43: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t696;
    *(uint8_t*)0x7fff001fedae = t697;
    *(uint8_t*)0x7fff001fedad = t698;
    *(uint8_t*)0x7fff001fedac = t699;
    *(uint8_t*)0x7fff001fedab = t700;
    *(uint8_t*)0x7fff001fedaa = t701;
    *(uint8_t*)0x7fff001feda9 = t702;
    *(uint64_t*)0x7fff001feda8 = v9264;

    // 0x141fd8a4e: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = t703;
    *(uint8_t*)0x7fff001fed36 = t704;
    *(uint8_t*)0x7fff001fed35 = t705;
    *(uint8_t*)0x7fff001fed34 = t706;
    *(uint8_t*)0x7fff001fed33 = t707;
    *(uint8_t*)0x7fff001fed32 = t708;
    *(uint8_t*)0x7fff001fed31 = t709;
    *(uint64_t*)0x7fff001fed30 = v9277;

    // 0x141fd8a59: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t710;
    *(uint8_t*)0x7fff001feda6 = t711;
    *(uint8_t*)0x7fff001feda5 = t712;
    *(uint8_t*)0x7fff001feda4 = t713;
    *(uint8_t*)0x7fff001feda3 = t714;
    *(uint8_t*)0x7fff001feda2 = t715;
    *(uint8_t*)0x7fff001feda1 = t716;
    *(uint64_t*)0x7fff001feda0 = v9290;

    // 0x141fd8a64: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = t717;
    *(uint8_t*)0x7fff001fecce = t718;
    *(uint8_t*)0x7fff001feccd = t719;
    *(uint8_t*)0x7fff001feccc = t720;
    *(uint8_t*)0x7fff001feccb = t721;
    *(uint8_t*)0x7fff001fecca = t722;
    *(uint8_t*)0x7fff001fecc9 = t723;
    *(uint64_t*)0x7fff001fecc8 = v9303;

    // 0x141fd8a72: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t724;
    *(uint8_t*)0x7fff001fedde = t725;
    *(uint8_t*)0x7fff001feddd = t726;
    *(uint8_t*)0x7fff001feddc = t727;
    *(uint8_t*)0x7fff001feddb = t728;
    *(uint8_t*)0x7fff001fedda = t729;
    *(uint8_t*)0x7fff001fedd9 = t730;
    *(uint64_t*)0x7fff001fedd8 = v9316;

    // 0x141fd8a7d: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = t731;
    *(uint8_t*)0x7fff001fecc6 = t732;
    *(uint8_t*)0x7fff001fecc5 = t733;
    *(uint8_t*)0x7fff001fecc4 = t734;
    *(uint8_t*)0x7fff001fecc3 = t735;
    *(uint8_t*)0x7fff001fecc2 = t736;
    *(uint8_t*)0x7fff001fecc1 = t737;
    *(uint64_t*)0x7fff001fecc0 = v9329;

    // 0x141fd8a8b: mov qword ptr [rbp - 0x178], r13
    *(uint8_t*)0x7fff001fecbf = t738;
    *(uint8_t*)0x7fff001fecbe = t739;
    *(uint8_t*)0x7fff001fecbd = t740;
    *(uint8_t*)0x7fff001fecbc = t741;
    *(uint8_t*)0x7fff001fecbb = t742;
    *(uint8_t*)0x7fff001fecba = t743;
    *(uint8_t*)0x7fff001fecb9 = t744;
    *(uint64_t*)0x7fff001fecb8 = v9342;

    // 0x141fd8a99: mov qword ptr [rbp - 0xf8], r13
    *(uint8_t*)0x7fff001fed3f = t745;
    *(uint8_t*)0x7fff001fed3e = t746;
    *(uint8_t*)0x7fff001fed3d = t747;
    *(uint8_t*)0x7fff001fed3c = t748;
    *(uint8_t*)0x7fff001fed3b = t749;
    *(uint8_t*)0x7fff001fed3a = t750;
    *(uint8_t*)0x7fff001fed39 = t751;
    *(uint64_t*)0x7fff001fed38 = v9355;

    // 0x141fd8aa7: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = t752;
    *(uint8_t*)0x7fff001fecb6 = t753;
    *(uint8_t*)0x7fff001fecb5 = t754;
    *(uint8_t*)0x7fff001fecb4 = t755;
    *(uint8_t*)0x7fff001fecb3 = t756;
    *(uint8_t*)0x7fff001fecb2 = t757;
    *(uint8_t*)0x7fff001fecb1 = t758;
    *(uint64_t*)0x7fff001fecb0 = v9368;

    // 0x141fd8ab5: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v9381;

    // 0x141fd8ac3: mov qword ptr [rbp - 0x1a0], r13
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v9394;

    // 0x141fd8ad1: mov qword ptr [rbp - 0x198], r13
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9407;

    // 0x141fd8adf: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t759;
    *(uint8_t*)0x7fff001fec8e = t760;
    *(uint8_t*)0x7fff001fec8d = t761;
    *(uint8_t*)0x7fff001fec8c = t762;
    *(uint8_t*)0x7fff001fec8b = t763;
    *(uint8_t*)0x7fff001fec8a = t764;
    *(uint8_t*)0x7fff001fec89 = t765;
    *(uint64_t*)0x7fff001fec88 = v9420;

    // 0x141fd8af4: mov word ptr [r10 + rax], r13w
    *(uint8_t*)0x31 = 0x1;
    *(uint8_t*)0x30 = 0x1;
    *(uint16_t*)0x30 = 0x101;

    // 0x141fd8af9: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x2be578;

    // 0x141fd8b41: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fd8b4c: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x4dac8c;

    // 0x141fd8b98: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x8c;
    *(uint8_t*)0x7fff001fed5e = 0x6;
    *(uint8_t*)0x7fff001fed5d = 0x26;
    *(uint8_t*)0x7fff001fed5c = 0xd6;
    *(uint8_t*)0x7fff001fed5b = 0x46;
    *(uint8_t*)0x7fff001fed5a = 0x2b;
    *(uint8_t*)0x7fff001fed59 = 0xe5;
    *(uint64_t*)0x7fff001fed58 = v9653;

    // 0x141fd8c00: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x40;
    *(uint8_t*)0x7fff001fecea = 0x14;
    *(uint8_t*)0x7fff001fece9 = 0xff;
    *(uint64_t*)0x7fff001fece8 = v9813;

    // 0x141fd8cfc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10105;

    // 0x141fd8d8a: mov qword ptr [r10 + r13], rcx
    *(uint64_t*)0x7fff001fecf0 = v10294;

    // 0x141fd8da4: cmp r9, rcx
    *(bytes<0>*)<sym> = t766;

    // 0x141fd8db7: movups xmmword ptr [rcx + r13], xmm0
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint8_t*)0x7fff001fecf8 = 0xff;
    *(uint128_t*)0x7fff001fecf0 = 0xffffffffffffffffbba82f5e8aa9e8ee;

    // 0x141fd8df6: and r9d, esi
    *(bytes<0>*)<sym> = t767;

    // 0x141fd8df9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t768;
    *(uint8_t*)0x7fff001fed66 = t769;
    *(uint8_t*)0x7fff001fed65 = t770;
    *(uint8_t*)0x7fff001fed64 = t771;
    *(uint8_t*)0x7fff001fed63 = t772;
    *(uint8_t*)0x7fff001fed62 = t773;
    *(uint8_t*)0x7fff001fed61 = t774;
    *(uint64_t*)0x7fff001fed60 = v10437;

    // 0x141fd8e46: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xf2;
    *(uint8_t*)0x7fff001fed6e = 0x7b;
    *(uint8_t*)0x7fff001fed6d = 0xb4;
    *(uint8_t*)0x7fff001fed6c = 0x6c;
    *(uint8_t*)0x7fff001fed6b = 0x4b;
    *(uint8_t*)0x7fff001fed6a = 0x3f;
    *(uint8_t*)0x7fff001fed69 = 0xb7;
    *(uint64_t*)0x7fff001fed68 = v10526;

    // 0x141fd8e8c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xaf;
    *(uint8_t*)0x7fff001fed76 = 0x35;
    *(uint8_t*)0x7fff001fed75 = 0x2;
    *(uint8_t*)0x7fff001fed74 = 0x67;
    *(uint8_t*)0x7fff001fed73 = 0x74;
    *(uint8_t*)0x7fff001fed72 = 0x4b;
    *(uint8_t*)0x7fff001fed71 = 0x4d;
    *(uint64_t*)0x7fff001fed70 = v10606;

    // 0x141fd8ea6: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10645;

    // 0x141fd8ece: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10390;

    // 0x141fd8f0a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x7f;
    *(uint8_t*)0x7fff001fed7e = 0xa8;
    *(uint8_t*)0x7fff001fed7d = 0xd1;
    *(uint8_t*)0x7fff001fed7c = 0x7f;
    *(uint8_t*)0x7fff001fed7b = 0x62;
    *(uint8_t*)0x7fff001fed7a = 0xa;
    *(uint8_t*)0x7fff001fed79 = 0xfe;
    *(uint64_t*)0x7fff001fed78 = v10768;

    // 0x141fd8f23: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v10792;

    // 0x141fd905d: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x93;
    *(uint8_t*)0x7fff001fed46 = 0x11;
    *(uint8_t*)0x7fff001fed45 = 0xe5;
    *(uint8_t*)0x7fff001fed44 = 0x38;
    *(uint8_t*)0x7fff001fed43 = 0xaa;
    *(uint8_t*)0x7fff001fed42 = 0x2;
    *(uint8_t*)0x7fff001fed41 = 0x8f;
    *(uint64_t*)0x7fff001fed40 = v7335;

    // 0x141fd9077: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11201;

    // 0x141fd9090: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11229;

    // 0x141fd90c6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t775;
    *(uint8_t*)0x7fff001fede6 = t776;
    *(uint8_t*)0x7fff001fede5 = t777;
    *(uint8_t*)0x7fff001fede4 = t778;
    *(uint8_t*)0x7fff001fede3 = t779;
    *(uint8_t*)0x7fff001fede2 = t780;
    *(uint8_t*)0x7fff001fede1 = t781;
    *(uint64_t*)0x7fff001fede0 = v10900;

    // 0x141fd915d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11483;

    // 0x141fd9172: cmp rdi, rcx
    *(bytes<0>*)<sym> = t782;

    // 0x141fd91be: cmp r11, rcx
    *(bytes<0>*)<sym> = t783;

    // 0x141fd91c5: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11600;

    // 0x141fd91f8: mov r8d, r12d
    *(bytes<0>*)<sym> = t784;

    // 0x141fd9210: cmp r11, rcx
    *(bytes<0>*)<sym> = t785;

    // 0x141fd921f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11709;

    // 0x141fd9227: mov r12d, edi
    *(bytes<0>*)<sym> = t786;

    // 0x141fd922a: mov dword ptr [rbp - 0x80], edi
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t786;

    // 0x141fd9298: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11860;

    // 0x141fd929f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t787;
    *(uint8_t*)0x7fff001fedae = t788;
    *(uint8_t*)0x7fff001fedad = t789;
    *(uint8_t*)0x7fff001fedac = t790;
    *(uint8_t*)0x7fff001fedab = t791;
    *(uint8_t*)0x7fff001fedaa = t792;
    *(uint8_t*)0x7fff001feda9 = t793;
    *(uint64_t*)0x7fff001feda8 = v11884;

    // 0x141fd9347: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t794;
    *(uint8_t*)0x7fff001fed36 = t795;
    *(uint8_t*)0x7fff001fed35 = t796;
    *(uint8_t*)0x7fff001fed34 = t797;
    *(uint8_t*)0x7fff001fed33 = t798;
    *(uint8_t*)0x7fff001fed32 = t799;
    *(uint8_t*)0x7fff001fed31 = t800;
    *(uint64_t*)0x7fff001fed30 = v12143;

    // 0x141fd9370: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v12194;

    // 0x141fd937a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12214;

    // 0x141fd9386: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12241;

    // 0x141fd939b: mov ecx, edi
    *(bytes<0>*)<sym> = t801;

    // 0x141fd939d: and ecx, edx
    *(bytes<0>*)<sym> = t802;

    // 0x141fd939f: add ecx, ecx
    *(bytes<0>*)<sym> = t803;

    // 0x141fd93a1: lea esi, [rdi + rdx]
    *(bytes<0>*)<sym> = t804;

    // 0x141fd93aa: and esi, r9d
    *(bytes<0>*)<sym> = t805;

    // 0x141fd93ad: neg ecx
    *(bytes<0>*)<sym> = t806;

    // 0x141fd93af: lea r15d, [rdi + rcx]
    *(bytes<0>*)<sym> = t807;

    // 0x141fd93b3: add r15d, 0x1776ae29
    *(bytes<0>*)<sym> = t808;

    // 0x141fd93bd: and r15d, r9d
    *(bytes<0>*)<sym> = t809;

    // 0x141fd93ce: and r10d, 0x4d2bc4d0
    *(bytes<0>*)<sym> = t810;

    // 0x141fd93d7: cmp esi, edx
    *(bytes<0>*)<sym> = t811;

    // 0x141fd93df: cmp r15d, esi
    *(bytes<0>*)<sym> = t812;

    // 0x141fd93f4: mov qword ptr [rdx + rsi], rdi
    *(uint8_t*)0x7fff001fecf7 = t813;
    *(uint8_t*)0x7fff001fecf6 = t814;
    *(uint8_t*)0x7fff001fecf5 = t815;
    *(uint8_t*)0x7fff001fecf4 = t816;
    *(uint8_t*)0x7fff001fecf3 = t817;
    *(uint8_t*)0x7fff001fecf2 = t818;
    *(uint8_t*)0x7fff001fecf1 = t819;
    *(uint64_t*)0x7fff001fecf0 = v12162;

    // 0x141fd93f8: add r14d, ecx
    *(bytes<0>*)<sym> = t820;

    // 0x141fd9400: lea esi, [r14 + rdx]
    *(bytes<0>*)<sym> = t821;

    // 0x141fd9406: sub esi, r10d
    *(bytes<0>*)<sym> = t822;

    // 0x141fd9409: sub esi, r8d
    *(bytes<0>*)<sym> = t823;

    // 0x141fd9416: and ebx, r9d
    *(bytes<0>*)<sym> = t824;

    // 0x141fd9419: and r11d, r9d
    *(bytes<0>*)<sym> = t825;

    // 0x141fd9423: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = t826;

    // 0x141fd9431: cmp ebx, edx
    *(bytes<0>*)<sym> = t827;

    // 0x141fd9438: cmp r11d, ebx
    *(bytes<0>*)<sym> = t828;

    // 0x141fd9456: mov qword ptr [r11 + rdi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12540;

    // 0x141fd945a: or r10d, r8d
    *(bytes<0>*)<sym> = t829;

    // 0x141fd945d: neg r10d
    *(bytes<0>*)<sym> = t830;

    // 0x141fd9460: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t831;

    // 0x141fd947b: movzx ecx, dl
    *(bytes<0>*)<sym> = t832;
    *(bytes<0>*)<sym> = t833;

    // 0x141fd9499: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = t834;
    *(uint8_t*)0x7fff001fed8e = t835;
    *(uint8_t*)0x7fff001fed8d = t836;
    *(uint8_t*)0x7fff001fed8c = t837;
    *(uint8_t*)0x7fff001fed8b = t838;
    *(uint8_t*)0x7fff001fed8a = t839;
    *(uint8_t*)0x7fff001fed89 = t840;
    *(uint64_t*)0x7fff001fed88 = v12640;

    // 0x141fd94c5: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12713;

    // 0x141fd9514: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12786;

    // 0x141fd9546: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12845;

    // 0x141fd9550: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x63;
    *(uint8_t*)0x7fff001fed4e = 0xbf;
    *(uint8_t*)0x7fff001fed4d = 0x85;
    *(uint8_t*)0x7fff001fed4c = 0xe1;
    *(uint8_t*)0x7fff001fed4b = 0x4d;
    *(uint8_t*)0x7fff001fed4a = 0xac;
    *(uint8_t*)0x7fff001fed49 = 0xad;
    *(uint64_t*)0x7fff001fed48 = v12871;

    // 0x141fd95c7: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xbb;
    *(uint8_t*)0x7fff001fedde = 0x7b;
    *(uint8_t*)0x7fff001feddd = 0xa0;
    *(uint8_t*)0x7fff001feddc = 0xad;
    *(uint8_t*)0x7fff001feddb = 0xc3;
    *(uint8_t*)0x7fff001fedda = 0x7b;
    *(uint8_t*)0x7fff001fedd9 = 0xaa;
    *(uint64_t*)0x7fff001fedd8 = v13013;

    // 0x141fd95dd: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v13038;

    // 0x141fd95f2: or eax, ecx
    *(bytes<0>*)<sym> = t841;

    // 0x141fd95f4: lea r12d, [r9 + rcx]
    *(bytes<0>*)<sym> = t841;

    // 0x141fd9608: and edx, eax
    *(bytes<0>*)<sym> = t842;

    // 0x141fd9626: lea ebx, [rcx + r13]
    *(bytes<0>*)<sym> = t843;

    // 0x141fd962a: or r13d, ecx
    *(bytes<0>*)<sym> = t843;

    // 0x141fd962f: cmp esi, edx
    *(bytes<0>*)<sym> = t844;

    // 0x141fd9637: cmp r12d, edx
    *(bytes<0>*)<sym> = t844;

    // 0x141fd963e: add ebx, eax
    *(bytes<0>*)<sym> = t845;

    // 0x141fd9642: and esi, edi
    *(bytes<0>*)<sym> = t846;

    // 0x141fd9644: sub ebx, r13d
    *(bytes<0>*)<sym> = t847;

    // 0x141fd9647: sub ebx, r8d
    *(bytes<0>*)<sym> = t848;

    // 0x141fd964a: and edi, ebx
    *(bytes<0>*)<sym> = t849;

    // 0x141fd9666: cmp r11d, esi
    *(bytes<0>*)<sym> = t850;

    // 0x141fd966d: add ecx, eax
    *(bytes<0>*)<sym> = t851;

    // 0x141fd966f: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t852;

    // 0x141fd967d: cmp edi, esi
    *(bytes<0>*)<sym> = t853;

    // 0x141fd9682: add r13d, r8d
    *(bytes<0>*)<sym> = t854;

    // 0x141fd9685: neg r13d
    *(bytes<0>*)<sym> = t855;

    // 0x141fd9688: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = t856;

    // 0x141fd96b2: movzx eax, r14b
    *(bytes<0>*)<sym> = t857;
    *(bytes<0>*)<sym> = t858;

    // 0x141fd9707: or esi, edi
    *(bytes<0>*)<sym> = t859;

    // 0x141fd9709: cmp rdx, rcx
    *(bytes<0>*)<sym> = t860;

    // 0x141fd970c: adc r11d, edi
    *(bytes<0>*)<sym> = t861;

    // 0x141fd9712: cmp rdx, rax
    *(bytes<0>*)<sym> = v13474;

    // 0x141fd9715: sbb r11d, esi
    *(bytes<0>*)<sym> = t862;

    // 0x141fd9785: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x141fd979b: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x141fd97a8: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x141fd97b1: cmp edx, esi
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x141fd9812: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13938;

    // 0x141fd9951: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t863;
    *(uint8_t*)0x7fff001fed1e = t864;
    *(uint8_t*)0x7fff001fed1d = t865;
    *(uint8_t*)0x7fff001fed1c = t866;
    *(uint8_t*)0x7fff001fed1b = t867;
    *(uint8_t*)0x7fff001fed1a = t868;
    *(uint8_t*)0x7fff001fed19 = t869;
    *(uint64_t*)0x7fff001fed18 = v14266;

    // 0x141fd99ac: mov edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t786;

    // 0x141fd9a12: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = t870;
    *(uint8_t*)0x7fff001fee46 = t871;
    *(uint8_t*)0x7fff001fee45 = t872;
    *(uint8_t*)0x7fff001fee44 = t873;
    *(uint8_t*)0x7fff001fee43 = t874;
    *(uint8_t*)0x7fff001fee42 = t875;
    *(uint8_t*)0x7fff001fee41 = t876;
    *(uint64_t*)0x7fff001fee40 = v14446;

    // 0x141fd9a1c: mov qword ptr [rdx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t877;
    *(uint8_t*)0x7fff001fee4e = t878;
    *(uint8_t*)0x7fff001fee4d = t879;
    *(uint8_t*)0x7fff001fee4c = t880;
    *(uint8_t*)0x7fff001fee4b = t881;
    *(uint8_t*)0x7fff001fee4a = t882;
    *(uint8_t*)0x7fff001fee49 = t883;
    *(uint64_t*)0x7fff001fee48 = v14459;

    // 0x141fd9a27: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v14472;

    // 0x141fd9a32: mov qword ptr [rdx + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = 0x63;
    *(uint8_t*)0x7fff001fee8e = 0xbf;
    *(uint8_t*)0x7fff001fee8d = 0x85;
    *(uint8_t*)0x7fff001fee8c = 0xe1;
    *(uint8_t*)0x7fff001fee8b = 0x4d;
    *(uint8_t*)0x7fff001fee8a = 0xac;
    *(uint8_t*)0x7fff001fee89 = 0xad;
    *(uint64_t*)0x7fff001fee88 = v14485;

    // 0x141fd9a3a: mov qword ptr [rdx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = 0xbb;
    *(uint8_t*)0x7fff001feece = 0x7b;
    *(uint8_t*)0x7fff001feecd = 0xa0;
    *(uint8_t*)0x7fff001feecc = 0xad;
    *(uint8_t*)0x7fff001feecb = 0xc3;
    *(uint8_t*)0x7fff001feeca = 0x7b;
    *(uint8_t*)0x7fff001feec9 = 0xaa;
    *(uint64_t*)0x7fff001feec8 = v14498;

    // 0x141fd9a48: mov qword ptr [rdx + 0xa8], r13
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v14511;

    // 0x141fd9a4f: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t884;
    *(uint8_t*)0x7fff001fef2e = t885;
    *(uint8_t*)0x7fff001fef2d = t886;
    *(uint8_t*)0x7fff001fef2c = t887;
    *(uint8_t*)0x7fff001fef2b = t888;
    *(uint8_t*)0x7fff001fef2a = t889;
    *(uint8_t*)0x7fff001fef29 = t890;
    *(uint64_t*)0x7fff001fef28 = v13908;

    // 0x141fd9a56: mov qword ptr [rdx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14049;

    // 0x141fd9a5d: mov qword ptr [rdx + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t891;
    *(uint8_t*)0x7fff001fef3e = t892;
    *(uint8_t*)0x7fff001fef3d = t893;
    *(uint8_t*)0x7fff001fef3c = t894;
    *(uint8_t*)0x7fff001fef3b = t895;
    *(uint8_t*)0x7fff001fef3a = t896;
    *(uint8_t*)0x7fff001fef39 = t897;
    *(uint64_t*)0x7fff001fef38 = v14069;

    // 0x141fd9a64: mov qword ptr [rdx + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v14313;

    // 0x141fd9a6b: mov qword ptr [rdx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t898;
    *(uint8_t*)0x7fff001fef66 = t899;
    *(uint8_t*)0x7fff001fef65 = t900;
    *(uint8_t*)0x7fff001fef64 = t901;
    *(uint8_t*)0x7fff001fef63 = t902;
    *(uint8_t*)0x7fff001fef62 = t903;
    *(uint8_t*)0x7fff001fef61 = t904;
    *(uint64_t*)0x7fff001fef60 = v14107;

    // 0x141fd9a72: mov qword ptr [rdx + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14185;

    // 0x141fd9a80: mov qword ptr [rdx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t905;
    *(uint8_t*)0x7fff001fef96 = t906;
    *(uint8_t*)0x7fff001fef95 = t907;
    *(uint8_t*)0x7fff001fef94 = t908;
    *(uint8_t*)0x7fff001fef93 = t909;
    *(uint8_t*)0x7fff001fef92 = t910;
    *(uint8_t*)0x7fff001fef91 = t911;
    *(uint64_t*)0x7fff001fef90 = v14590;

    // 0x141fd9a87: mov qword ptr [rdx + 0x158], r10
    *(uint8_t*)0x7fff001fef9f = t912;
    *(uint8_t*)0x7fff001fef9e = t913;
    *(uint8_t*)0x7fff001fef9d = t914;
    *(uint8_t*)0x7fff001fef9c = t915;
    *(uint8_t*)0x7fff001fef9b = t916;
    *(uint8_t*)0x7fff001fef9a = t917;
    *(uint8_t*)0x7fff001fef99 = t918;
    *(uint64_t*)0x7fff001fef98 = v14297;

    // 0x141fd9a8e: mov qword ptr [rdx + 0x168], rbx
    *(uint64_t*)0x7fff001fefa8 = v14408;

    // 0x141fd9a95: mov qword ptr [rdx + 0x160], r15
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v14406;

    // 0x141fd9afc: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t919;
    *(uint8_t*)0x7fff001fefb6 = t920;
    *(uint8_t*)0x7fff001fefb5 = t921;
    *(uint8_t*)0x7fff001fefb4 = t922;
    *(uint8_t*)0x7fff001fefb3 = t923;
    *(uint8_t*)0x7fff001fefb2 = t924;
    *(uint8_t*)0x7fff001fefb1 = t925;
    *(uint64_t*)0x7fff001fefb0 = v14753;

    // 0x1404305b2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x5;
    *(uint64_t*)0x7fff001fee38 = 0x1404305b7;

    // 0x1404305bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x5;
    *(uint64_t*)0x7fff001feff8 = 0x1404305c3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t926;
    *(uint8_t*)0x7fff001feff6 = t927;
    *(uint8_t*)0x7fff001feff5 = t928;
    *(uint8_t*)0x7fff001feff4 = t929;
    *(uint8_t*)0x7fff001feff3 = t930;
    *(uint8_t*)0x7fff001feff2 = t931;
    *(uint8_t*)0x7fff001feff1 = t932;
    *(uint64_t*)0x7fff001feff0 = v14992;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0xbb;
    *(uint8_t*)0x7fff001fefee = 0x7b;
    *(uint8_t*)0x7fff001fefed = 0xa0;
    *(uint8_t*)0x7fff001fefec = 0xad;
    *(uint8_t*)0x7fff001fefeb = 0xc3;
    *(uint8_t*)0x7fff001fefea = 0x7b;
    *(uint8_t*)0x7fff001fefe9 = 0xaa;
    *(uint64_t*)0x7fff001fefe8 = v15000;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t933;
    *(uint8_t*)0x7fff001fefe6 = t934;
    *(uint8_t*)0x7fff001fefe5 = t935;
    *(uint8_t*)0x7fff001fefe4 = t936;
    *(uint8_t*)0x7fff001fefe3 = t937;
    *(uint8_t*)0x7fff001fefe2 = t938;
    *(uint8_t*)0x7fff001fefe1 = t939;
    *(uint64_t*)0x7fff001fefe0 = v15032;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t940;
    *(uint8_t*)0x7fff001fefde = t941;
    *(uint8_t*)0x7fff001fefdd = t942;
    *(uint8_t*)0x7fff001fefdc = t943;
    *(uint8_t*)0x7fff001fefdb = t944;
    *(uint8_t*)0x7fff001fefda = t945;
    *(uint8_t*)0x7fff001fefd9 = t946;
    *(uint64_t*)0x7fff001fefd8 = v15030;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;
```
