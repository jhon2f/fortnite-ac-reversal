# Devirtualized pseudocode — chain bdll_1803e9f6a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e9f6a` |
| seed | `0xd3c98be4c2b6099a` |
| insns_emulated | `2763` |
| expected_insns | `2702` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f862c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2421 |
| raw mem_writes | 2910 |
| stmts after lifting | 5331 |
| constant-only writes before fold | 3425 |
| constant-only writes after fold  | 3425 |
| byte-stores coalesced | 289 |
| stmts killed by DCE | 2010 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff390
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4224 ^ v4222)
    t2 = (v4226 * v4222)
    t3 = (v4237 >> 0x3c)
    t4 = (v4246 >> 0x20)
    t5 = (v4248 >> (zext<64>(extract<7:0>(v4239)) & 0x3f))
    t6 = (v4264 ^ v4262)
    t7 = (v4266 * v4262)
    t8 = (v4277 >> 0x3c)
    t9 = (v4286 >> 0x20)
   t10 = (v4288 >> (zext<64>(extract<7:0>(v4279)) & 0x3f))
   t11 = (v4255 ^ v4233)
   t12 = (v4302 * v4222)
   t13 = (v4295 ^ v4273)
   t14 = (v4313 * v4262)
   t15 = (v4309 ^ v4320)
   t16 = (v4331 ^ v4324)
   t17 = (v4353 ^ v4340)
   t18 = (v4355 * v4340)
   t19 = (v4366 >> 0x3c)
   t20 = (v4375 >> 0x20)
   t21 = (v4377 >> (zext<64>(extract<7:0>(v4368)) & 0x3f))
   t22 = (v4384 ^ v4362)
   t23 = (v4391 * v4340)
   t24 = (v4398 ^ v4320)
   t25 = (v4409 ^ v4402)
   t26 = (v4420 ^ v4418)
   t27 = (v4422 * v4418)
   t28 = (v4433 >> 0x3c)
   t29 = (v4442 >> 0x20)
   t30 = (v4444 >> (zext<64>(extract<7:0>(v4435)) & 0x3f))
   t31 = (v4411 | v4333)
   t32 = (v4451 ^ v4429)
   t33 = (v4465 * v4418)
   t34 = (v4472 ^ v4320)
   t35 = (v4483 ^ v4476)
   t36 = (v4485 | v4458)
   t37 = concat(0x0, ((v4497 == 0) ? 0x1 : 0x0))
   t38 = (v4560 * v4545)
   t39 = (v4568 & v4566)
   t40 = (v4562 + v4566)
   t41 = (v4579 & v4566)
   t42 = (0x3f + v4562)
   t43 = (v4590 & v4566)
   t44 = concat(0x0, (((~(v4608) & ~(v4612)) == 1) ? 0x1 : 0x0))
   t45 = concat(0x0, (((~(v4638) & ~(v4642)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4654)
   t47 = zext<?>(v4657)
   t48 = (v4666 | v4588)
   t49 = (v4577 - v4668)
   t50 = (v4675 & v4566)
   t51 = zext<?>(v4701)
   t52 = zext<?>(v4704)
   t53 = zext<?>(v4715)
   t54 = concat(0x0, (((~(v4733) & ~(v4737)) == 1) ? 0x1 : 0x0))
   t55 = (v4562 >> 0x22)
   t56 = zext<?>(v4757)
   t57 = zext<?>(v4766)
   t58 = zext<?>(v4777)
   t59 = (v4748 >> 0x3f)
   t60 = zext<?>(v4794)
   t61 = zext<?>(v4802)
   t62 = concat(extract<63:8>(v4785), (extract<7:0>(v4785) ^ extract<7:0>(v4802)))
   t63 = concat(extract<63:8>(v4817), (extract<7:0>(v4802) ^ extract<7:0>(v4777)))
   t64 = concat(extract<63:8>(v4817), ((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))))
   t65 = concat(extract<63:8>(v4817), (((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ extract<7:0>(v4777)))
   t66 = (v4767 << 0x22)
   t67 = (v4840 | v4705)
   t68 = (v4856 ^ v4854)
   t69 = (v4858 * v4854)
   t70 = (v4869 >> 0x3c)
   t71 = (v4878 >> 0x20)
   t72 = (v4880 >> (zext<64>(extract<7:0>(v4871)) & 0x3f))
   t73 = (v4887 ^ v4865)
   t74 = (v4903 ^ v4901)
   t75 = (v4905 * v4901)
   t76 = (v4916 >> 0x3c)
   t77 = (v4925 >> 0x20)
   t78 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t79 = (v4894 * v4854)
   t80 = (v4934 ^ v4912)
   t81 = (v4945 * v4901)
   t82 = (v4952 ^ v4941)
   t83 = (v4965 ^ v4963)
   t84 = (v4967 * v4963)
   t85 = (v4978 >> 0x3c)
   t86 = (v4987 >> 0x20)
   t87 = (v4989 >> (zext<64>(extract<7:0>(v4980)) & 0x3f))
   t88 = (v5003 ^ v4956)
   t89 = (v4996 ^ v4974)
   t90 = (v5012 * v4963)
   t91 = (v5019 ^ v4941)
   t92 = (v5030 ^ v5023)
   t93 = (v5032 | v5005)
   t94 = (v4847 ^ v5046)
   t95 = (v5048 * v5046)
   t96 = (v5059 >> 0x3c)
   t97 = (v5068 >> 0x20)
   t98 = (v5070 >> (zext<64>(extract<7:0>(v5061)) & 0x3f))
   t99 = (v5077 ^ v5055)
  t100 = (v5084 * v5046)
  t101 = (v5091 ^ v4941)
  t102 = (v5102 ^ v5095)
  t103 = (v5104 | v5039)
  t104 = concat(extract<63:8>(v4817), ~((((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ extract<7:0>(v4777))))
  t105 = concat(extract<63:8>(v5039), ((v5116 == 0) ? 0x1 : 0x0))
  t106 = concat(extract<63:8>(v5039), (((v5116 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ extract<7:0>(v4777)))))
  t107 = concat(extract<63:8>(v4803), (extract<7:0>(v4802) ^ (((v5116 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ extract<7:0>(v4777))))))
  t108 = concat(extract<63:8>(v4803), ((extract<7:0>(v4802) ^ (((v5116 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ extract<7:0>(v4777))))) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))))
  t109 = concat(extract<63:8>(v4803), (((extract<7:0>(v4802) ^ (((v5116 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ extract<7:0>(v4777))))) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ (((v5116 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ extract<7:0>(v4777))))))
  t110 = zext<?>(v5151)
  t111 = concat(extract<63:8>(v5055), 0x0)
  t112 = (v5391 * v4220)
  t113 = (v5566 * v5547)
  t114 = zext<?>(v5834)
  t115 = zext<?>(v5843)
  t116 = (v5844 << 0x22)
  t117 = (v5852 + v4683)
  t118 = (v5867 * v5859)
  t119 = (v5875 * v5873)
  t120 = (v5881 + v5457)
  t121 = (v5883 + v5662)
  t122 = (v6327 * v2048)
  t123 = (v6431 * v6433)
  t124 = (v6459 * v6433)
  t125 = (v6502 * v6504)
  t126 = (v6592 - v6594)
  t127 = (v6604 + v6594)
  t128 = (v7099 - v7063)
  t129 = (v7109 - v7069)
  t130 = (v7119 + v7111)
  t131 = (v7069 + v7063)
  t132 = (v7101 - v7347)
  t133 = (v7362 + v7354)
  t134 = (v7347 + v7063)
  t135 = (v9371 ^ v9367)
  t136 = (v9373 * v9367)
  t137 = (v9384 >> 0x3c)
  t138 = (v9393 >> 0x20)
  t139 = (v9395 >> (zext<64>(extract<7:0>(v9386)) & 0x3f))
  t140 = (v9411 ^ v9409)
  t141 = (v9413 * v9409)
  t142 = (v9424 >> 0x3c)
  t143 = (v9433 >> 0x20)
  t144 = (v9435 >> (zext<64>(extract<7:0>(v9426)) & 0x3f))
  t145 = (v9402 ^ v9380)
  t146 = (v9449 * v9367)
  t147 = (v9442 ^ v9420)
  t148 = (v9460 * v9409)
  t149 = concat(extract<63:8>(v9420), 0x0)
  t150 = (v9467 ^ v9456)
  t151 = concat(0xe33b58b6e94bac, ((v9514 == 1) ? 0x1 : 0x0))
  t152 = (v9524 ^ v9522)
  t153 = (v9526 * v9522)
  t154 = (v9537 >> 0x3c)
  t155 = (v9546 >> 0x20)
  t156 = (v9548 >> (zext<64>(extract<7:0>(v9539)) & 0x3f))
  t157 = (v9555 ^ v9533)
  t158 = (v9562 * v9522)
  t159 = (v9569 ^ v9456)
  t160 = concat(0x0, ((v9595 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v9599)
  t162 = (v9611 ^ v9609)
  t163 = (v9613 * v9609)
  t164 = (v9624 >> 0x3c)
  t165 = (v9633 >> 0x20)
  t166 = (v9635 >> (zext<64>(extract<7:0>(v9626)) & 0x3f))
  t167 = (v9642 ^ v9620)
  t168 = (v9649 * v9609)
  t169 = zext<?>(v9660)
  t170 = concat(extract<63:8>(v9661), (((v9514 == 1) ? 0x1 : 0x0) & ((v9595 == 1) ? 0x1 : 0x0)))
  t171 = concat(extract<63:8>(v9661), 0x0)
  t172 = (v9656 ^ v9456)
  t173 = concat(0x0, ((v9699 == 1) ? 0x1 : 0x0))
  t174 = (v9369 ^ v9788)
  t175 = (v9790 * v9788)
  t176 = (v9801 >> 0x3c)
  t177 = (v9810 >> 0x20)
  t178 = (v9812 >> (zext<64>(extract<7:0>(v9803)) & 0x3f))
  t179 = (v9819 ^ v9797)
  t180 = (v9843 * v9788)
  t181 = (v9850 ^ v9456)
  t182 = (v9904 + v9896)
  t183 = (v10112 * v10114)
  t184 = (v10165 * v10149)
  t185 = (v10208 * v10210)
  t186 = (v10236 * v10210)
  t187 = (v10312 * v10314)
  t188 = (v10418 * v10420)
  t189 = (v10444 * v10420)
  t190 = concat(0x0, (((v9699 == 1) ? 0x1 : 0x0) & ((v9514 == 1) ? 0x1 : 0x0)))
  t191 = concat(extract<63:8>(v10420), 0x0)
  t192 = zext<?>(v10671)
  t193 = (v11137 + v10943)
  t194 = (v11183 + v11175)
  t195 = (v11473 + v9854)
  t196 = (v11523 + v11515)
  t197 = zext<?>(v11891)
  t198 = zext<?>(v12222)
  t199 = zext<?>(v12343)
  t200 = zext<?>(v12374)
  t201 = zext<?>(v12495)
  t202 = (v14141 ^ v14139)
  t203 = (v14143 * v14139)
  t204 = (v14154 >> 0x3c)
  t205 = (v14163 >> 0x20)
  t206 = (v14165 >> (zext<64>(extract<7:0>(v14156)) & 0x3f))
  t207 = (v14181 ^ v14179)
  t208 = (v14183 * v14179)
  t209 = (v14194 >> 0x3c)
  t210 = (v14203 >> 0x20)
  t211 = (v14205 >> (zext<64>(extract<7:0>(v14196)) & 0x3f))
  t212 = (v14172 ^ v14150)
  t213 = (v14219 * v14139)
  t214 = (v14212 ^ v14190)
  t215 = (v14230 * v14179)
  t216 = (v14226 ^ v14237)
  t217 = (v14248 ^ v14241)
  t218 = (v14270 ^ v14257)
  t219 = (v14272 * v14257)
  t220 = (v14283 >> 0x3c)
  t221 = (v14292 >> 0x20)
  t222 = (v14294 >> (zext<64>(extract<7:0>(v14285)) & 0x3f))
  t223 = (v14301 ^ v14279)
  t224 = (v14308 * v14257)
  t225 = (v14315 ^ v14237)
  t226 = (v14326 ^ v14319)
  t227 = (v14337 ^ v14335)
  t228 = (v14339 * v14335)
  t229 = (v14350 >> 0x3c)
  t230 = (v14359 >> 0x20)
  t231 = (v14361 >> (zext<64>(extract<7:0>(v14352)) & 0x3f))
  t232 = (v14328 | v14250)
  t233 = (v14368 ^ v14346)
  t234 = (v14382 * v14335)
  t235 = (v14389 ^ v14237)
  t236 = (v14400 ^ v14393)
  t237 = (v14402 | v14375)
  t238 = concat(0x0, ((v14414 == 0) ? 0x1 : 0x0))
  t239 = (v14477 * v14462)
  t240 = (v14485 & v14483)
  t241 = (v14479 + v14483)
  t242 = (v14496 & v14483)
  t243 = (0x3f + v14479)
  t244 = (v14507 & v14483)
  t245 = concat(0x0, (((~(v14525) & ~(v14529)) == 1) ? 0x1 : 0x0))
  t246 = concat(0x0, (((~(v14555) & ~(v14559)) == 1) ? 0x1 : 0x0))
  t247 = zext<?>(v14571)
  t248 = zext<?>(v14574)
  t249 = (v14583 | v14505)
  t250 = (v14494 - v14585)
  t251 = (v14592 & v14483)
  t252 = zext<?>(v14618)
  t253 = zext<?>(v14621)
  t254 = zext<?>(v14632)
  t255 = concat(0x0, (((~(v14650) & ~(v14654)) == 1) ? 0x1 : 0x0))
  t256 = (v14479 >> 0x22)
  t257 = zext<?>(v14674)
  t258 = zext<?>(v14683)
  t259 = zext<?>(v14694)
  t260 = (v14665 >> 0x3f)
  t261 = zext<?>(v14711)
  t262 = zext<?>(v14719)
  t263 = concat(extract<63:8>(v14702), (extract<7:0>(v14702) ^ extract<7:0>(v14719)))
  t264 = concat(extract<63:8>(v14734), (extract<7:0>(v14719) ^ extract<7:0>(v14694)))
  t265 = concat(extract<63:8>(v14734), ((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))))
  t266 = concat(extract<63:8>(v14734), (((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ extract<7:0>(v14694)))
  t267 = (v14684 << 0x22)
  t268 = (v14757 | v14622)
  t269 = (v14773 ^ v14771)
  t270 = (v14775 * v14771)
  t271 = (v14786 >> 0x3c)
  t272 = (v14795 >> 0x20)
  t273 = (v14797 >> (zext<64>(extract<7:0>(v14788)) & 0x3f))
  t274 = (v14804 ^ v14782)
  t275 = (v14820 ^ v14818)
  t276 = (v14822 * v14818)
  t277 = (v14833 >> 0x3c)
  t278 = (v14842 >> 0x20)
  t279 = (v14844 >> (zext<64>(extract<7:0>(v14835)) & 0x3f))
  t280 = (v14811 * v14771)
  t281 = (v14851 ^ v14829)
  t282 = (v14862 * v14818)
  t283 = (v14869 ^ v14858)
  t284 = (v14882 ^ v14880)
  t285 = (v14884 * v14880)
  t286 = (v14895 >> 0x3c)
  t287 = (v14904 >> 0x20)
  t288 = (v14906 >> (zext<64>(extract<7:0>(v14897)) & 0x3f))
  t289 = (v14920 ^ v14873)
  t290 = (v14913 ^ v14891)
  t291 = (v14929 * v14880)
  t292 = (v14936 ^ v14858)
  t293 = (v14947 ^ v14940)
  t294 = (v14949 | v14922)
  t295 = (v14764 ^ v14963)
  t296 = (v14965 * v14963)
  t297 = (v14976 >> 0x3c)
  t298 = (v14985 >> 0x20)
  t299 = (v14987 >> (zext<64>(extract<7:0>(v14978)) & 0x3f))
  t300 = (v14994 ^ v14972)
  t301 = (v15001 * v14963)
  t302 = (v15008 ^ v14858)
  t303 = (v15019 ^ v15012)
  t304 = (v15021 | v14956)
  t305 = concat(extract<63:8>(v14734), ~((((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ extract<7:0>(v14694))))
  t306 = concat(extract<63:8>(v14956), ((v15033 == 0) ? 0x1 : 0x0))
  t307 = concat(extract<63:8>(v14956), (((v15033 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ extract<7:0>(v14694)))))
  t308 = concat(extract<63:8>(v14720), (extract<7:0>(v14719) ^ (((v15033 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ extract<7:0>(v14694))))))
  t309 = concat(extract<63:8>(v14720), ((extract<7:0>(v14719) ^ (((v15033 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ extract<7:0>(v14694))))) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))))
  t310 = concat(extract<63:8>(v14720), (((extract<7:0>(v14719) ^ (((v15033 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ extract<7:0>(v14694))))) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ (((v15033 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ extract<7:0>(v14694))))))
  t311 = zext<?>(v15068)
  t312 = concat(extract<63:8>(v14972), 0x1)
  t313 = (v15483 * v15464)
  t314 = zext<?>(v15751)
  t315 = zext<?>(v15760)
  t316 = (v15761 << 0x22)
  t317 = (v15769 + v14600)
  t318 = (v15784 * v15776)
  t319 = (v15792 * v15790)
  t320 = (v15798 + v15374)
  t321 = (v15800 + v15579)
  t322 = (v16348 * v16350)
  t323 = (v16362 * v16358)
  t324 = (v16364 + v16352)
  t325 = (v16376 * v16350)
  t326 = (v16358 * v16346)
  t327 = (v16382 + v16378)
  t328 = extract<63:56>(v2059)
  t329 = extract<55:48>(v2059)
  t330 = extract<47:40>(v2059)
  t331 = extract<39:32>(v2059)
  t332 = extract<31:24>(v2059)
  t333 = extract<23:16>(v2059)
  t334 = extract<15:8>(v2059)
  t335 = extract<63:56>(v2050)
  t336 = extract<55:48>(v2050)
  t337 = extract<47:40>(v2050)
  t338 = extract<39:32>(v2050)
  t339 = extract<31:24>(v2050)
  t340 = extract<23:16>(v2050)
  t341 = extract<15:8>(v2050)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2048)
  t350 = extract<55:48>(v2048)
  t351 = extract<47:40>(v2048)
  t352 = extract<39:32>(v2048)
  t353 = extract<31:24>(v2048)
  t354 = extract<23:16>(v2048)
  t355 = extract<15:8>(v2048)
  t356 = extract<63:56>(v2049)
  t357 = extract<55:48>(v2049)
  t358 = extract<47:40>(v2049)
  t359 = extract<39:32>(v2049)
  t360 = extract<31:24>(v2049)
  t361 = extract<23:16>(v2049)
  t362 = extract<15:8>(v2049)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2054)
  t371 = extract<55:48>(v2054)
  t372 = extract<47:40>(v2054)
  t373 = extract<39:32>(v2054)
  t374 = extract<31:24>(v2054)
  t375 = extract<23:16>(v2054)
  t376 = extract<15:8>(v2054)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2247)
  t385 = extract<55:48>(v2247)
  t386 = extract<47:40>(v2247)
  t387 = extract<39:32>(v2247)
  t388 = extract<31:24>(v2247)
  t389 = extract<23:16>(v2247)
  t390 = extract<15:8>(v2247)
  t391 = extract<63:56>(v2058)
  t392 = extract<55:48>(v2058)
  t393 = extract<47:40>(v2058)
  t394 = extract<39:32>(v2058)
  t395 = extract<31:24>(v2058)
  t396 = extract<23:16>(v2058)
  t397 = extract<15:8>(v2058)
  t398 = extract<63:56>(v2053)
  t399 = extract<55:48>(v2053)
  t400 = extract<47:40>(v2053)
  t401 = extract<39:32>(v2053)
  t402 = extract<31:24>(v2053)
  t403 = extract<23:16>(v2053)
  t404 = extract<15:8>(v2053)
  t405 = extract<63:56>(v2057)
  t406 = extract<55:48>(v2057)
  t407 = extract<47:40>(v2057)
  t408 = extract<39:32>(v2057)
  t409 = extract<31:24>(v2057)
  t410 = extract<23:16>(v2057)
  t411 = extract<15:8>(v2057)
  t412 = extract<63:56>(v4220)
  t413 = extract<55:48>(v4220)
  t414 = extract<47:40>(v4220)
  t415 = extract<39:32>(v4220)
  t416 = extract<31:24>(v4220)
  t417 = extract<23:16>(v4220)
  t418 = extract<15:8>(v4220)
  t419 = extract<63:56>(v4545)
  t420 = extract<55:48>(v4545)
  t421 = extract<47:40>(v4545)
  t422 = extract<39:32>(v4545)
  t423 = extract<31:24>(v4545)
  t424 = extract<23:16>(v4545)
  t425 = extract<15:8>(v4545)
  t426 = (v4592 - v4581)
  t427 = (v4570 - v4592)
  t428 = (v4570 - 0x1)
  t429 = extract<31:0>((v4644 + v4614))
  t430 = ((v4654 + 0xffffffff) + zext<?>(v4648))
  t431 = extract<63:56>(v4683)
  t432 = extract<55:48>(v4683)
  t433 = extract<47:40>(v4683)
  t434 = extract<39:32>(v4683)
  t435 = extract<31:24>(v4683)
  t436 = extract<23:16>(v4683)
  t437 = extract<15:8>(v4683)
  t438 = extract<31:0>(v4668)
  t439 = ~(v4701)
  t440 = (v4705 - v4683)
  t441 = (v4657 + zext<?>(v4709))
  t442 = (v4683 - v4581)
  t443 = extract<31:0>(v4739)
  t444 = (extract<31:0>(v4750) + extract<31:0>(v4644))
  t445 = (v4715 - extract<31:0>(v4739))
  t446 = (v4766 >> 0x1f)
  t447 = (v4757 >> 0x1d)
  t448 = (v4794 & 0x1)
  t449 = (((extract<7:0>(v4802) ^ (((v5116 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ extract<7:0>(v4777))))) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ (((v5116 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4802) ^ extract<7:0>(v4777)) & (extract<7:0>(v4785) ^ extract<7:0>(v4802))) ^ extract<7:0>(v4777)))))
  t450 = zext<?>(v5150)
  t451 = extract<63:56>(v5431)
  t452 = extract<55:48>(v5431)
  t453 = extract<47:40>(v5431)
  t454 = extract<39:32>(v5431)
  t455 = extract<31:24>(v5431)
  t456 = extract<23:16>(v5431)
  t457 = extract<15:8>(v5431)
  t458 = extract<63:56>(v5444)
  t459 = extract<55:48>(v5444)
  t460 = extract<47:40>(v5444)
  t461 = extract<39:32>(v5444)
  t462 = extract<31:24>(v5444)
  t463 = extract<23:16>(v5444)
  t464 = extract<15:8>(v5444)
  t465 = extract<63:56>(v5457)
  t466 = extract<55:48>(v5457)
  t467 = extract<47:40>(v5457)
  t468 = extract<39:32>(v5457)
  t469 = extract<31:24>(v5457)
  t470 = extract<23:16>(v5457)
  t471 = extract<15:8>(v5457)
  t472 = extract<63:56>(v5399)
  t473 = extract<55:48>(v5399)
  t474 = extract<47:40>(v5399)
  t475 = extract<39:32>(v5399)
  t476 = extract<31:24>(v5399)
  t477 = extract<23:16>(v5399)
  t478 = extract<15:8>(v5399)
  t479 = extract<63:56>(v5578)
  t480 = extract<55:48>(v5578)
  t481 = extract<47:40>(v5578)
  t482 = extract<39:32>(v5578)
  t483 = extract<31:24>(v5578)
  t484 = extract<23:16>(v5578)
  t485 = extract<15:8>(v5578)
  t486 = (v4757 + concat(v4621, v4622, v4623, v4624))
  t487 = (v5834 - extract<31:0>(v4739))
  t488 = extract<63:56>(v6329)
  t489 = extract<55:48>(v6329)
  t490 = extract<47:40>(v6329)
  t491 = extract<39:32>(v6329)
  t492 = extract<31:24>(v6329)
  t493 = extract<23:16>(v6329)
  t494 = extract<15:8>(v6329)
  t495 = extract<63:56>(v6373)
  t496 = extract<55:48>(v6373)
  t497 = extract<47:40>(v6373)
  t498 = extract<39:32>(v6373)
  t499 = extract<31:24>(v6373)
  t500 = extract<23:16>(v6373)
  t501 = extract<15:8>(v6373)
  t502 = extract<63:56>(v6483)
  t503 = extract<55:48>(v6483)
  t504 = extract<47:40>(v6483)
  t505 = extract<39:32>(v6483)
  t506 = extract<31:24>(v6483)
  t507 = extract<23:16>(v6483)
  t508 = extract<15:8>(v6483)
  t509 = extract<63:56>(v6514)
  t510 = extract<55:48>(v6514)
  t511 = extract<47:40>(v6514)
  t512 = extract<39:32>(v6514)
  t513 = extract<31:24>(v6514)
  t514 = extract<23:16>(v6514)
  t515 = extract<15:8>(v6514)
  t516 = extract<63:56>(v6608)
  t517 = extract<55:48>(v6608)
  t518 = extract<47:40>(v6608)
  t519 = extract<39:32>(v6608)
  t520 = extract<31:24>(v6608)
  t521 = extract<23:16>(v6608)
  t522 = extract<15:8>(v6608)
  t523 = extract<63:56>(v6984)
  t524 = extract<55:48>(v6984)
  t525 = extract<47:40>(v6984)
  t526 = extract<39:32>(v6984)
  t527 = extract<31:24>(v6984)
  t528 = extract<23:16>(v6984)
  t529 = extract<15:8>(v6984)
  t530 = extract<63:56>(v7024)
  t531 = extract<55:48>(v7024)
  t532 = extract<47:40>(v7024)
  t533 = extract<39:32>(v7024)
  t534 = extract<31:24>(v7024)
  t535 = extract<23:16>(v7024)
  t536 = extract<15:8>(v7024)
  t537 = extract<63:56>(v7037)
  t538 = extract<55:48>(v7037)
  t539 = extract<47:40>(v7037)
  t540 = extract<39:32>(v7037)
  t541 = extract<31:24>(v7037)
  t542 = extract<23:16>(v7037)
  t543 = extract<15:8>(v7037)
  t544 = extract<63:56>(v7063)
  t545 = extract<55:48>(v7063)
  t546 = extract<47:40>(v7063)
  t547 = extract<39:32>(v7063)
  t548 = extract<31:24>(v7063)
  t549 = extract<23:16>(v7063)
  t550 = extract<15:8>(v7063)
  t551 = extract<63:56>(v7196)
  t552 = extract<55:48>(v7196)
  t553 = extract<47:40>(v7196)
  t554 = extract<39:32>(v7196)
  t555 = extract<31:24>(v7196)
  t556 = extract<23:16>(v7196)
  t557 = extract<15:8>(v7196)
  t558 = extract<63:56>(v7209)
  t559 = extract<55:48>(v7209)
  t560 = extract<47:40>(v7209)
  t561 = extract<39:32>(v7209)
  t562 = extract<31:24>(v7209)
  t563 = extract<23:16>(v7209)
  t564 = extract<15:8>(v7209)
  t565 = extract<63:56>(v7222)
  t566 = extract<55:48>(v7222)
  t567 = extract<47:40>(v7222)
  t568 = extract<39:32>(v7222)
  t569 = extract<31:24>(v7222)
  t570 = extract<23:16>(v7222)
  t571 = extract<15:8>(v7222)
  t572 = extract<63:56>(v7237)
  t573 = extract<55:48>(v7237)
  t574 = extract<47:40>(v7237)
  t575 = extract<39:32>(v7237)
  t576 = extract<31:24>(v7237)
  t577 = extract<23:16>(v7237)
  t578 = extract<15:8>(v7237)
  t579 = extract<63:56>(v7250)
  t580 = extract<55:48>(v7250)
  t581 = extract<47:40>(v7250)
  t582 = extract<39:32>(v7250)
  t583 = extract<31:24>(v7250)
  t584 = extract<23:16>(v7250)
  t585 = extract<15:8>(v7250)
  t586 = extract<63:56>(v7276)
  t587 = extract<55:48>(v7276)
  t588 = extract<47:40>(v7276)
  t589 = extract<39:32>(v7276)
  t590 = extract<31:24>(v7276)
  t591 = extract<23:16>(v7276)
  t592 = extract<15:8>(v7276)
  t593 = extract<63:56>(v7289)
  t594 = extract<55:48>(v7289)
  t595 = extract<47:40>(v7289)
  t596 = extract<39:32>(v7289)
  t597 = extract<31:24>(v7289)
  t598 = extract<23:16>(v7289)
  t599 = extract<15:8>(v7289)
  t600 = (v9499 - v9506)
  t601 = ((v9514 == 1) ? 0x1 : 0x0)
  t602 = (v9573 - v9580)
  t603 = extract<31:0>(v9597)
  t604 = ((v9595 == 1) ? 0x1 : 0x0)
  t605 = extract<31:0>(v9516)
  t606 = (v9677 - v9684)
  t607 = extract<63:56>(v9854)
  t608 = extract<55:48>(v9854)
  t609 = extract<47:40>(v9854)
  t610 = extract<39:32>(v9854)
  t611 = extract<31:24>(v9854)
  t612 = extract<23:16>(v9854)
  t613 = extract<15:8>(v9854)
  t614 = extract<63:56>(v10187)
  t615 = extract<55:48>(v10187)
  t616 = extract<47:40>(v10187)
  t617 = extract<39:32>(v10187)
  t618 = extract<31:24>(v10187)
  t619 = extract<23:16>(v10187)
  t620 = extract<15:8>(v10187)
  t621 = extract<63:56>(v10258)
  t622 = extract<55:48>(v10258)
  t623 = extract<47:40>(v10258)
  t624 = extract<39:32>(v10258)
  t625 = extract<31:24>(v10258)
  t626 = extract<23:16>(v10258)
  t627 = extract<15:8>(v10258)
  t628 = extract<63:56>(v10466)
  t629 = extract<55:48>(v10466)
  t630 = extract<47:40>(v10466)
  t631 = extract<39:32>(v10466)
  t632 = extract<31:24>(v10466)
  t633 = extract<23:16>(v10466)
  t634 = extract<15:8>(v10466)
  t635 = concat(v6617, v6618, v6619, v6620, v6621, v6622, v6623, v6624, v11089, v11090, v11091, v11092, v11093, v11094, v11095, v11096)
  t636 = concat(v10475, v10476, v10477, v10478, v10479, v10480, v10481, v10482, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t637 = concat(v6417, v6418, v6419, v6420, v6421, v6422, v6423, v6424, v6382, v6383, v6384, v6385, v6386, v6387, v6388, v6389)
  t638 = concat(v10267, v10268, v10269, v10270, v10271, v10272, v10273, v10274, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t639 = concat(v10196, v10197, v10198, v10199, v10200, v10201, v10202, v10203, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t640 = extract<63:56>(v11801)
  t641 = extract<55:48>(v11801)
  t642 = extract<47:40>(v11801)
  t643 = extract<39:32>(v11801)
  t644 = extract<31:24>(v11801)
  t645 = extract<23:16>(v11801)
  t646 = extract<15:8>(v11801)
  t647 = extract<63:56>(v14137)
  t648 = extract<55:48>(v14137)
  t649 = extract<47:40>(v14137)
  t650 = extract<39:32>(v14137)
  t651 = extract<31:24>(v14137)
  t652 = extract<23:16>(v14137)
  t653 = extract<15:8>(v14137)
  t654 = extract<63:56>(v14462)
  t655 = extract<55:48>(v14462)
  t656 = extract<47:40>(v14462)
  t657 = extract<39:32>(v14462)
  t658 = extract<31:24>(v14462)
  t659 = extract<23:16>(v14462)
  t660 = extract<15:8>(v14462)
  t661 = (v14509 - v14498)
  t662 = (v14487 - v14509)
  t663 = (v14487 - 0x1)
  t664 = extract<31:0>((v14561 + v14531))
  t665 = ((v14571 + 0xffffffff) + zext<?>(v14565))
  t666 = extract<63:56>(v14600)
  t667 = extract<55:48>(v14600)
  t668 = extract<47:40>(v14600)
  t669 = extract<39:32>(v14600)
  t670 = extract<31:24>(v14600)
  t671 = extract<23:16>(v14600)
  t672 = extract<15:8>(v14600)
  t673 = extract<31:0>(v14585)
  t674 = ~(v14618)
  t675 = (v14622 - v14600)
  t676 = (v14574 + zext<?>(v14626))
  t677 = (v14600 - v14498)
  t678 = extract<31:0>(v14656)
  t679 = (extract<31:0>(v14667) + extract<31:0>(v14561))
  t680 = (v14632 - extract<31:0>(v14656))
  t681 = (v14683 >> 0x1f)
  t682 = (v14674 >> 0x1d)
  t683 = (v14711 & 0x1)
  t684 = (((extract<7:0>(v14719) ^ (((v15033 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ extract<7:0>(v14694))))) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ (((v15033 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v14719) ^ extract<7:0>(v14694)) & (extract<7:0>(v14702) ^ extract<7:0>(v14719))) ^ extract<7:0>(v14694)))))
  t685 = zext<?>(v15067)
  t686 = extract<63:56>(v15348)
  t687 = extract<55:48>(v15348)
  t688 = extract<47:40>(v15348)
  t689 = extract<39:32>(v15348)
  t690 = extract<31:24>(v15348)
  t691 = extract<23:16>(v15348)
  t692 = extract<15:8>(v15348)
  t693 = extract<63:56>(v15374)
  t694 = extract<55:48>(v15374)
  t695 = extract<47:40>(v15374)
  t696 = extract<39:32>(v15374)
  t697 = extract<31:24>(v15374)
  t698 = extract<23:16>(v15374)
  t699 = extract<15:8>(v15374)
  t700 = extract<63:56>(v15316)
  t701 = extract<55:48>(v15316)
  t702 = extract<47:40>(v15316)
  t703 = extract<39:32>(v15316)
  t704 = extract<31:24>(v15316)
  t705 = extract<23:16>(v15316)
  t706 = extract<15:8>(v15316)
  t707 = extract<63:56>(v15495)
  t708 = extract<55:48>(v15495)
  t709 = extract<47:40>(v15495)
  t710 = extract<39:32>(v15495)
  t711 = extract<31:24>(v15495)
  t712 = extract<23:16>(v15495)
  t713 = extract<15:8>(v15495)
  t714 = (v14674 + concat(v14538, v14539, v14540, v14541))
  t715 = (v15751 - extract<31:0>(v14656))
  t716 = extract<63:56>(v16246)
  t717 = extract<55:48>(v16246)
  t718 = extract<47:40>(v16246)
  t719 = extract<39:32>(v16246)
  t720 = extract<31:24>(v16246)
  t721 = extract<23:16>(v16246)
  t722 = extract<15:8>(v16246)
  t723 = extract<63:56>(v16290)
  t724 = extract<55:48>(v16290)
  t725 = extract<47:40>(v16290)
  t726 = extract<39:32>(v16290)
  t727 = extract<31:24>(v16290)
  t728 = extract<23:16>(v16290)
  t729 = extract<15:8>(v16290)
  t730 = extract<63:56>(v16400)
  t731 = extract<55:48>(v16400)
  t732 = extract<47:40>(v16400)
  t733 = extract<39:32>(v16400)
  t734 = extract<31:24>(v16400)
  t735 = extract<23:16>(v16400)
  t736 = extract<15:8>(v16400)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1814f91b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1815cf1c2: mov rsi, rax
    rsi = v2816;

    // 0x1815cf1cc: mov rcx, rsi
    rcx = v2829;

    // 0x1815cf1d3: mov rdi, rsi
    rdi = v2829;

    // 0x1815cf1dd: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x1815cf1f6: mov r8, rax
    r8 = v2816;

    // 0x1815cf200: mov rcx, r8
    rcx = v2882;

    // 0x1815cf207: mov rsi, r8
    rsi = v2882;

    // 0x1815cf232: mov r8, rax
    r8 = v2816;

    // 0x1815cf23c: mov rcx, r8
    rcx = v2950;

    // 0x1815cf243: mov r9, r8
    r9 = v2950;

    // 0x1815cf26b: mov r10, rax
    r10 = v2816;

    // 0x1815cf275: mov rcx, r10
    rcx = v3010;

    // 0x1815cf27c: mov r11, r10
    r11 = v3010;

    // 0x1815cf2ba: mov rcx, rax
    rcx = v3098;

    // 0x1815cf2c1: mov r9, rax
    r9 = v3098;

    // 0x1815cf2cb: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v2757;

    // 0x1815cf2ff: mov rsi, r10
    rsi = v3127;

    // 0x1815cf31e: mov r13, r10
    r13 = v3127;

    // 0x1815cf335: sub rsi, rax
    rsi = v3234;

    // 0x1815cf338: imul rsi, rcx
    rsi = v3236;

    // 0x1815cf346: mov r9, r14
    r9 = v2858;

    // 0x1815cf349: xor r9, r8
    r9 = v3248;

    // 0x1815cf350: mov rcx, r9
    rcx = v3259;

    // 0x1815cf357: mov rdi, r9
    rdi = v3259;

    // 0x1815cf36b: mov r11, r14
    r11 = v2858;

    // 0x1815cf36e: xor r11, r10
    r11 = v3288;

    // 0x1815cf375: mov rcx, r11
    rcx = v3299;

    // 0x1815cf37c: mov rbx, r11
    rbx = v3299;

    // 0x1815cf3a4: mov r11, rcx
    r11 = v3359;

    // 0x1815cf3b6: mov r9, r14
    r9 = v2858;

    // 0x1815cf3b9: xor r9, r8
    r9 = v3379;

    // 0x1815cf3c0: mov rcx, r9
    rcx = v3390;

    // 0x1815cf3c7: mov r10, r9
    r10 = v3390;

    // 0x1815cf3ed: mov rcx, r11
    rcx = v3366;

    // 0x1815cf402: mov r9, r14
    r9 = v2858;

    // 0x1815cf40a: xor r9, r8
    r9 = v3475;

    // 0x1815cf411: mov rcx, r9
    rcx = v3497;

    // 0x1815cf418: mov r10, r9
    r10 = v3497;

    // 0x1815cf443: mov r10, rcx
    r10 = v3571;

    // 0x1815cf453: mov r9, r14
    r9 = v2858;

    // 0x1815cf456: xor r9, r8
    r9 = v3577;

    // 0x1815cf45d: mov rcx, r9
    rcx = v3588;

    // 0x1815cf464: mov r11, r9
    r11 = v3588;

    // 0x1815cf480: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x1815cf490: add rsi, rax
    rsi = v3244;

    // 0x1815cf493: mov rcx, r11
    rcx = v3648;

    // 0x1815cf4ba: add r15, rsi
    r15 = v3666;

    // 0x1815cf4c7: mov r8, rdx
    r8 = v3646;

    // 0x1815cf4d1: mov rcx, r8
    rcx = v3729;

    // 0x1815cf4d8: mov rsi, r8
    rsi = v3729;

    // 0x1815cf4ec: mov r10, rdx
    r10 = v3646;

    // 0x1815cf4f6: mov rcx, r10
    rcx = v3769;

    // 0x1815cf4fd: mov r11, r10
    r11 = v3769;

    // 0x1815cf52f: mov r9, rdx
    r9 = v3646;

    // 0x1815cf539: mov rcx, r9
    rcx = v3847;

    // 0x1815cf540: mov r10, r9
    r10 = v3847;

    // 0x1815cf589: mov r14, r9
    r14 = v3946;

    // 0x1815cf59d: mov r10, rdx
    r10 = v3646;

    // 0x1815cf5a7: mov rcx, r10
    rcx = v3972;

    // 0x1815cf5ae: mov r11, r10
    r11 = v3972;

    // 0x1815cf5d7: mov r9, rax
    r9 = v4043;

    // 0x1815cf5eb: mov rcx, rdx
    rcx = v4056;

    // 0x1815cf5f2: mov rax, rdx
    rax = v4056;

    // 0x1815cf61d: mov rcx, rax
    rcx = v4116;

    // 0x1815cf623: sub rcx, r14
    rcx = v4136;

    // 0x1815cf626: mov r8, r14
    r8 = v3950;

    // 0x1815cf63f: mov r10, rax
    r10 = v4175;

    // 0x1815cf660: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1815cf66f: mov r11, rax
    r11 = v4220;

    // 0x1815cf672: xor r11, rsi
    r11 = t1;

    // 0x1815cf675: imul r11, rsi
    r11 = t2;

    // 0x1815cf679: mov rcx, r11
    rcx = v4233;

    // 0x1815cf67c: shr rcx, 0x3c
    rcx = t3;

    // 0x1815cf680: mov rdi, r11
    rdi = v4233;

    // 0x1815cf683: shr rdi, 0x20
    rdi = t4;

    // 0x1815cf687: shr rdi, cl
    rdi = t5;

    // 0x1815cf694: mov r14, rax
    r14 = v4220;

    // 0x1815cf697: xor r14, rbx
    r14 = t6;

    // 0x1815cf69a: imul r14, rbx
    r14 = t7;

    // 0x1815cf69e: mov rcx, r14
    rcx = v4273;

    // 0x1815cf6a1: shr rcx, 0x3c
    rcx = t8;

    // 0x1815cf6a5: mov rdx, r14
    rdx = v4273;

    // 0x1815cf6a8: shr rdx, 0x20
    rdx = t9;

    // 0x1815cf6ac: shr rdx, cl
    rdx = t10;

    // 0x1815cf6af: xor rdi, r11
    rdi = t11;

    // 0x1815cf6b2: imul rdi, rsi
    rdi = t12;

    // 0x1815cf6b6: xor rdx, r14
    rdx = t13;

    // 0x1815cf6b9: imul rdx, rbx
    rdx = t14;

    // 0x1815cf6bd: xor rdi, rdx
    rdi = t15;

    // 0x1815cf6ca: xor rsi, rdi
    rsi = t16;

    // 0x1815cf6dc: mov r11, rax
    r11 = v4220;

    // 0x1815cf6df: xor r11, rdi
    r11 = t17;

    // 0x1815cf6e2: imul r11, rdi
    r11 = t18;

    // 0x1815cf6e6: mov rcx, r11
    rcx = v4362;

    // 0x1815cf6e9: shr rcx, 0x3c
    rcx = t19;

    // 0x1815cf6ed: mov rbx, r11
    rbx = v4362;

    // 0x1815cf6f0: shr rbx, 0x20
    rbx = t20;

    // 0x1815cf6f4: shr rbx, cl
    rbx = t21;

    // 0x1815cf6f7: xor rbx, r11
    rbx = t22;

    // 0x1815cf6fa: imul rbx, rdi
    rbx = t23;

    // 0x1815cf6fe: xor rbx, rdx
    rbx = t24;

    // 0x1815cf70b: xor rdi, rbx
    rdi = t25;

    // 0x1815cf718: mov rbx, rax
    rbx = v4220;

    // 0x1815cf71b: xor rbx, r11
    rbx = t26;

    // 0x1815cf71e: imul rbx, r11
    rbx = t27;

    // 0x1815cf722: mov rcx, rbx
    rcx = v4429;

    // 0x1815cf725: shr rcx, 0x3c
    rcx = t28;

    // 0x1815cf729: mov r14, rbx
    r14 = v4429;

    // 0x1815cf72c: shr r14, 0x20
    r14 = t29;

    // 0x1815cf730: shr r14, cl
    r14 = t30;

    // 0x1815cf733: or rdi, rsi
    rdi = t31;

    // 0x1815cf736: xor r14, rbx
    r14 = t32;

    // 0x1815cf739: imul r14, r11
    r14 = t33;

    // 0x1815cf73d: xor r14, rdx
    r14 = t34;

    // 0x1815cf74a: xor rcx, r14
    rcx = t35;

    // 0x1815cf74d: or rcx, rdi
    rcx = t36;

    // 0x1815cf755: setne al
    rax = t37;

    // 0x1815cf760: lea r9, [r15 + r8]
    r9 = v3710;

    // 0x1815cf764: add r9, r10
    r9 = v4521;

    // 0x1815cf778: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1815cf796: imul rbx, rcx
    rbx = t38;

    // 0x1815cf7a4: mov r11, rbx
    r11 = v4562;

    // 0x1815cf7a7: and r11, rcx
    r11 = t39;

    // 0x1815cf7aa: lea rdx, [rbx + rcx]
    rdx = t40;

    // 0x1815cf7ae: mov r14, rdx
    r14 = v4577;

    // 0x1815cf7b1: and r14, rcx
    r14 = t41;

    // 0x1815cf7b4: lea r13, [rbx + 0x3f]
    r13 = t42;

    // 0x1815cf7b8: mov rbp, r13
    rbp = v4588;

    // 0x1815cf7bb: and rbp, rcx
    rbp = t43;

    // 0x1815cf7c3: seta al
    rax = t44;

    // 0x1815cf7ca: mov rdi, r12
    rdi = v2673;

    // 0x1815cf7d3: seta r12b
    r12 = t45;

    // 0x1815cf7db: lea esi, [r12 + rax]
    rsi = t46;

    // 0x1815cf7df: adc esi, -1
    rsi = t47;

    // 0x1815cf7ec: or rbp, r13
    rbp = t48;

    // 0x1815cf7ef: sub rdx, rbp
    rdx = t49;

    // 0x1815cf7f2: and rdx, rcx
    rdx = t50;

    // 0x1815cf7fa: mov ecx, ebp
    rcx = t51;

    // 0x1815cf7fc: not ecx
    rcx = t52;

    // 0x1815cf801: adc esi, 0
    rsi = t53;

    // 0x1815cf809: seta al
    rax = t54;

    // 0x1815cf810: mov r14, rbx
    r14 = v4562;

    // 0x1815cf813: shr rbx, 0x22
    rbx = t55;

    // 0x1815cf817: add ebx, r12d
    rbx = t56;

    // 0x1815cf81a: sub esi, eax
    rsi = t57;

    // 0x1815cf81c: mov ebp, esi
    rbp = t57;

    // 0x1815cf81e: shr ebp, 0x1f
    rbp = t58;

    // 0x1815cf821: shr r14, 0x3f
    r14 = t59;

    // 0x1815cf825: mov r12d, ebx
    r12 = t56;

    // 0x1815cf828: shr r12d, 0x1d
    r12 = t60;

    // 0x1815cf82c: and r12d, 1
    r12 = t61;

    // 0x1815cf830: xor r14b, r12b
    r14 = t62;

    // 0x1815cf833: mov r13d, r12d
    r13 = t61;

    // 0x1815cf836: xor r13b, bpl
    r13 = t63;

    // 0x1815cf839: and r13b, r14b
    r13 = t64;

    // 0x1815cf83c: xor r13b, bpl
    r13 = t65;

    // 0x1815cf83f: shl rsi, 0x22
    rsi = t66;

    // 0x1815cf843: or rsi, rcx
    rsi = t67;

    // 0x1815cf850: mov r11, rsi
    r11 = v4847;

    // 0x1815cf853: xor r11, r8
    r11 = t68;

    // 0x1815cf856: imul r11, r8
    r11 = t69;

    // 0x1815cf85a: mov rcx, r11
    rcx = v4865;

    // 0x1815cf85d: shr rcx, 0x3c
    rcx = t70;

    // 0x1815cf861: mov rbp, r11
    rbp = v4865;

    // 0x1815cf864: shr rbp, 0x20
    rbp = t71;

    // 0x1815cf868: shr rbp, cl
    rbp = t72;

    // 0x1815cf86b: xor rbp, r11
    rbp = t73;

    // 0x1815cf878: mov rdx, rsi
    rdx = v4847;

    // 0x1815cf87b: xor rdx, r11
    rdx = t74;

    // 0x1815cf87e: imul rdx, r11
    rdx = t75;

    // 0x1815cf882: mov rcx, rdx
    rcx = v4912;

    // 0x1815cf885: shr rcx, 0x3c
    rcx = t76;

    // 0x1815cf889: mov rax, rdx
    rax = v4912;

    // 0x1815cf88c: shr rax, 0x20
    rax = t77;

    // 0x1815cf890: shr rax, cl
    rax = t78;

    // 0x1815cf893: imul rbp, r8
    rbp = t79;

    // 0x1815cf897: xor rax, rdx
    rax = t80;

    // 0x1815cf89a: imul rax, r11
    rax = t81;

    // 0x1815cf89e: xor rax, rbp
    rax = t82;

    // 0x1815cf8ab: mov r8, rsi
    r8 = v4847;

    // 0x1815cf8ae: xor r8, rdx
    r8 = t83;

    // 0x1815cf8b1: imul r8, rdx
    r8 = t84;

    // 0x1815cf8b5: mov rcx, r8
    rcx = v4974;

    // 0x1815cf8b8: shr rcx, 0x3c
    rcx = t85;

    // 0x1815cf8bc: mov r11, r8
    r11 = v4974;

    // 0x1815cf8bf: shr r11, 0x20
    r11 = t86;

    // 0x1815cf8c3: shr r11, cl
    r11 = t87;

    // 0x1815cf8d0: xor rcx, rax
    rcx = t88;

    // 0x1815cf8d3: xor r11, r8
    r11 = t89;

    // 0x1815cf8d6: imul r11, rdx
    r11 = t90;

    // 0x1815cf8da: xor r11, rbp
    r11 = t91;

    // 0x1815cf8e7: xor rax, r11
    rax = t92;

    // 0x1815cf8ea: or rax, rcx
    rax = t93;

    // 0x1815cf8f7: xor rsi, rdx
    rsi = t94;

    // 0x1815cf8fa: imul rsi, rdx
    rsi = t95;

    // 0x1815cf8fe: mov rcx, rsi
    rcx = v5055;

    // 0x1815cf901: shr rcx, 0x3c
    rcx = t96;

    // 0x1815cf905: mov r8, rsi
    r8 = v5055;

    // 0x1815cf908: shr r8, 0x20
    r8 = t97;

    // 0x1815cf90c: shr r8, cl
    r8 = t98;

    // 0x1815cf90f: xor r8, rsi
    r8 = t99;

    // 0x1815cf912: imul r8, rdx
    r8 = t100;

    // 0x1815cf916: xor r8, rbp
    r8 = t101;

    // 0x1815cf923: xor rcx, r8
    rcx = t102;

    // 0x1815cf926: or rcx, rax
    rcx = t103;

    // 0x1815cf929: not r13b
    r13 = t104;

    // 0x1815cf92c: setne al
    rax = t105;

    // 0x1815cf92f: and al, r13b
    rax = t106;

    // 0x1815cf932: xor r12b, al
    r12 = t107;

    // 0x1815cf935: and r12b, r14b
    r12 = t108;

    // 0x1815cf938: xor r12b, al
    r12 = t109;

    // 0x1815cf93b: movzx eax, r12b
    rax = t110;

    // 0x1815cf943: mov rdx, rax
    rdx = v5154;

    // 0x1815cf946: add r9, r10
    r9 = v4523;

    // 0x1815cf956: mov r11, rdi
    r11 = v4627;

    // 0x1815cf959: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x1815cf964: add r15, qword ptr [rsp + 0x58]
    r15 = v5196;

    // 0x1815cf969: add r15, qword ptr [rsp + 0x40]
    r15 = v5204;

    // 0x1815cf96e: add r15, r10
    r15 = v5212;

    // 0x1815cf982: mov rdi, rdx
    rdi = v5161;

    // 0x1815cf98d: add rcx, rax
    rcx = v5230;

    // 0x1815cf990: mov r10, rcx
    r10 = v5255;

    // 0x1815cf998: mov rdx, qword ptr [rsp + 0x60]
    rdx = v3553;

    // 0x1815cf9a2: mov r9, qword ptr [rsp + 0x28]
    r9 = v3214;

    // 0x1815cf9ac: mov rcx, qword ptr [rsp + 0xa0]
    rcx = v4087;

    // 0x1815cf9b4: mov rbp, qword ptr [rsp + 0x98]
    rbp = v3933;

    // 0x1815cf9bc: or rcx, rbp
    rcx = v5293;

    // 0x1815cf9bf: mov sil, byte ptr [rsp + 8]
    rsi = t111;

    // 0x1815cf9d7: or rdx, rcx
    rdx = v5295;

    // 0x1815cf9df: mov rax, rdi
    rax = v5242;

    // 0x1815cf9e2: mov r8, qword ptr [rsp + 0x20]
    r8 = v4503;

    // 0x1815cf9e7: or rax, r8
    rax = v5356;

    // 0x1815cf9ef: or rax, rdx
    rax = v5336;

    // 0x1815cfa0a: add rdx, rcx
    rdx = v5389;

    // 0x1815cfa0d: imul rdx, qword ptr [rsp + 0x48]
    rdx = t112;

    // 0x1815cfa13: mov rcx, r11
    rcx = v5181;

    // 0x1815cfa1e: mov rsi, qword ptr [r11 + 0x50]
    rsi = v2234;

    // 0x1815cfa2e: mov rsi, qword ptr [r11 + 0xc8]
    rsi = v2051;

    // 0x1815cfa3d: mov rsi, qword ptr [r11 + 0x120]
    rsi = v2058;

    // 0x1815cfa49: mov r11, qword ptr [r11 + 0x178]
    r11 = v2057;

    // 0x1815cfa64: mov r12, qword ptr [rcx + 0x198]
    r12 = v2729;

    // 0x1815cfa92: add rax, rcx
    rax = v5524;

    // 0x1815cfa9d: mov rax, r8
    rax = v5356;

    // 0x1815cfaa0: mov rsi, qword ptr [rsp + 0x90]
    rsi = v4545;

    // 0x1815cfaac: mov rdx, rax
    rdx = v5549;

    // 0x1815cfac1: imul rax, rsi
    rax = t113;

    // 0x1815cfad3: add rsi, rax
    rsi = v5568;

    // 0x1815cfadb: mov rax, r8
    rax = v5356;

    // 0x1815cfaea: mov rcx, rax
    rcx = v5610;

    // 0x1815cfb11: add rdx, rax
    rdx = v5629;

    // 0x1815cfb26: mov rcx, r9
    rcx = v5285;

    // 0x1815cfb32: mov rsi, qword ptr [rsp + 0x70]
    rsi = v2858;

    // 0x1815cfb37: mov rdx, rsi
    rdx = v5684;

    // 0x1815cfb44: or rcx, rdx
    rcx = v5695;

    // 0x1815cfb55: imul rdx, rcx
    rdx = v5706;

    // 0x1815cfb59: sub rdx, rsi
    rdx = v5708;

    // 0x1815cfb5c: mov rdi, qword ptr [rsp + 0x80]
    rdi = v3216;

    // 0x1815cfb64: imul rdx, rdi
    rdx = v5712;

    // 0x1815cfb6f: mov r13, qword ptr [rsp + 0x88]
    r13 = v3617;

    // 0x1815cfb7b: add r10, rdx
    r10 = v5722;

    // 0x1815cfba0: lea rdx, [r10 + rsi]
    rdx = v5744;

    // 0x1815cfbb1: sub r10, rsi
    r10 = v5793;

    // 0x1815cfbc5: add ebx, dword ptr [rsp]
    rbx = t114;

    // 0x1815cfbc8: sub ebx, dword ptr [rsp + 0x50]
    rbx = t115;

    // 0x1815cfbcc: shl rbx, 0x22
    rbx = t116;

    // 0x1815cfbd0: add rbx, qword ptr [rsp + 0x38]
    rbx = t117;

    // 0x1815cfbdf: imul r12, rbx
    r12 = t118;

    // 0x1815cfbe3: mov rcx, rbx
    rcx = v5859;

    // 0x1815cfbf0: imul rbx, rcx
    rbx = t119;

    // 0x1815cfbfe: add rdx, r11
    rdx = t120;

    // 0x1815cfc01: add rdx, rax
    rdx = t121;

    // 0x1815cfc04: mov r11, rbp
    r11 = v5293;

    // 0x1815cfc15: sub rsi, rdx
    rsi = v5905;

    // 0x1815cfc18: mov r8, qword ptr [rsp + 0xa0]
    r8 = v4087;

    // 0x1815cfc24: add rsi, rdx
    rsi = v5901;

    // 0x1815cfc36: sub rdx, rsi
    rdx = v5940;

    // 0x1815cfc44: mov rax, qword ptr [rsp + 0x18]
    rax = v5183;

    // 0x1815cfc49: sub rax, rsi
    rax = v5965;

    // 0x1815cfc4c: sub rax, rdx
    rax = v5967;

    // 0x1815cfc6f: mov rsi, r11
    rsi = v5899;

    // 0x1815cfc72: or rsi, rdi
    rsi = v5720;

    // 0x1815cfc75: or rsi, r13
    rsi = v6016;

    // 0x1815cfc7c: or r13, rdi
    r13 = v5720;

    // 0x1815cfc97: imul rax, r13
    rax = v6054;

    // 0x1815cfcb4: sub rax, rcx
    rax = v6062;

    // 0x1815cfcc4: mov rdx, r8
    rdx = v5915;

    // 0x1815cfcd0: sub rax, rcx
    rax = v6091;

    // 0x1815cfce0: mov r8, qword ptr [rsp + 0x20]
    r8 = v4503;

    // 0x1815cfcee: sub rax, rcx
    rax = v6126;

    // 0x1815cfcfe: mov rcx, qword ptr [rsp + 0xe8]
    rcx = v5161;

    // 0x1815cfd06: mov r9, qword ptr [rsp + 0x30]
    r9 = v5578;

    // 0x1815cfd0f: mov r13, qword ptr [rsp + 0xb8]
    r13 = v5639;

    // 0x1815cfd1b: mov rax, qword ptr [rsp + 8]
    rax = v5793;

    // 0x1815cfd29: sub r10, rax
    r10 = v5826;

    // 0x1815cfd30: mov r11, rdx
    r11 = v6109;

    // 0x1815cfd33: sub r14, rax
    r14 = v5758;

    // 0x1815cfd36: sub r14, r10
    r14 = v6224;

    // 0x1815cfd3d: sub r15, rax
    r15 = v5772;

    // 0x1815cfd40: sub r15, r10
    r15 = v6244;

    // 0x1815cfd43: sub r15, r14
    r15 = v6252;

    // 0x1815cfd4a: mov rax, qword ptr [rsp + 0x10]
    rax = v5470;

    // 0x1815cfd4f: sub r12, rax
    r12 = v5869;

    // 0x1815cfd5b: sub rbx, rax
    rbx = v5877;

    // 0x1815cfd5e: sub rbx, r12
    rbx = v6297;

    // 0x1815cfd65: mov r8, qword ptr [rsp]
    r8 = v5985;

    // 0x1815cfd6d: mov rax, rcx
    rax = v6179;

    // 0x1815cfd70: mov rcx, qword ptr [rsp + 0xe0]
    rcx = v5181;

    // 0x1815cfd78: mov rdx, qword ptr [rsp + 0xd8]
    rdx = v5526;

    // 0x1815cfd80: imul rdx, qword ptr [rcx + 0x78]
    rdx = t122;

    // 0x1815cfda4: add rax, qword ptr [rsp + 0x90]
    rax = v4545;

    // 0x1815cfdac: add r9, rax
    r9 = v6365;

    // 0x1815cfdc9: add r12, qword ptr [rsp + 0xc8]
    r12 = v5429;

    // 0x1815cfdd1: mov rax, r13
    rax = v6189;

    // 0x1815cfdd4: add rax, r12
    rax = v6398;

    // 0x1815cfdde: mov r12, rcx
    r12 = v6325;

    // 0x1815cfdef: mov rdi, qword ptr [rsp + 0xf0]
    rdi = v5431;

    // 0x1815cfdf7: imul rdx, rdi
    rdx = t123;

    // 0x1815cfdfb: mov rax, qword ptr [rsp + 0x40]
    rax = v5336;

    // 0x1815cfe12: add rcx, rdx
    rcx = v6435;

    // 0x1815cfe1f: imul rdx, rdi
    rdx = t124;

    // 0x1815cfe27: add rax, rdx
    rax = v6461;

    // 0x1815cfe2a: mov rdx, qword ptr [rsp + 0x60]
    rdx = v5358;

    // 0x1815cfe33: add rax, rcx
    rax = v6451;

    // 0x1815cfe48: mov rcx, qword ptr [rsp + 0x48]
    rcx = v5444;

    // 0x1815cfe4d: imul rax, rcx
    rax = t125;

    // 0x1815cfe55: add rax, rcx
    rax = v6504;

    // 0x1815cfe60: mov rax, qword ptr [rsp + 0x28]
    rax = v5780;

    // 0x1815cfe65: add rax, qword ptr [rsp + 8]
    rax = v6533;

    // 0x1815cfe6a: add rax, r10
    rax = v6535;

    // 0x1815cfe6d: add rax, r14
    rax = v6543;

    // 0x1815cfe70: add r15, rax
    r15 = v6551;

    // 0x1815cfe7b: or rsi, r11
    rsi = v6023;

    // 0x1815cfe7e: or rsi, rdx
    rsi = v6578;

    // 0x1815cfe81: mov rax, qword ptr [rsp + 0xa8]
    rax = v5457;

    // 0x1815cfe89: mov rcx, qword ptr [rsp + 0xb0]
    rcx = v5483;

    // 0x1815cfe91: sub rax, rcx
    rax = t126;

    // 0x1815cfe94: imul rsi, rax
    rsi = v6596;

    // 0x1815cfe98: add rsi, rcx
    rsi = t127;

    // 0x1815cfea3: mov rax, qword ptr [rsp + 0x10]
    rax = v5470;

    // 0x1815cfea8: mov rcx, qword ptr [rsp + 0x30]
    rcx = v6282;

    // 0x1815cfead: add rax, rcx
    rax = v6629;

    // 0x1815cfeb0: add rbx, rax
    rbx = v6631;

    // 0x1815cfebb: mov rcx, qword ptr [rsp + 0x70]
    rcx = v5950;

    // 0x1815cfec0: add rcx, qword ptr [rsp + 0x50]
    rcx = v5921;

    // 0x1815cfecf: add rax, rcx
    rax = v6668;

    // 0x1815cfed2: add rax, r8
    rax = v6670;

    // 0x1815cfed5: mov rdx, qword ptr [rsp + 0x18]
    rdx = v5183;

    // 0x1815cfeda: add rbp, rdx
    rbp = v6686;

    // 0x1815cfeef: mov rcx, qword ptr [rsp + 0xf8]
    rcx = v4116;

    // 0x1815cfefd: mov rdi, rcx
    rdi = v6719;

    // 0x1815cff00: mov r9, qword ptr [rsp + 0x68]
    r9 = v5416;

    // 0x1815cff29: sub rcx, rdx
    rcx = v6747;

    // 0x1815cff30: add rcx, rdx
    rcx = v6743;

    // 0x1815cff3d: sub rdx, rcx
    rdx = v6769;

    // 0x1815cff4a: add rsi, rcx
    rsi = v6779;

    // 0x1815cff4d: mov r8, qword ptr [rsp + 0x20]
    r8 = v4503;

    // 0x1815cff56: add rsi, rdx
    rsi = v6781;

    // 0x1815cff72: add rcx, rbp
    rcx = v6688;

    // 0x1815cff93: add rsi, rdx
    rsi = v6848;

    // 0x1815cffaf: add rcx, rax
    rcx = v6885;

    // 0x1815cffc4: imul rax, qword ptr [rsp + 0x88]
    rax = v6912;

    // 0x1815cffd0: add rax, qword ptr [rsp + 0x80]
    rax = v6918;

    // 0x1815cffd8: add rax, qword ptr [rsp + 0x78]
    rax = v6926;

    // 0x1815cffdd: add rax, qword ptr [rsp + 0x38]
    rax = v6934;

    // 0x1815cffe2: add rax, qword ptr [rsp]
    rax = v6942;

    // 0x1815cffff: pop rbp
    rbp = v2057;

    // 0x18098f4f1: mov rbp, rsp
    rbp = v6989;

    // 0x18098f4fb: mov rax, qword ptr [r12]
    rax = v5263;

    // 0x18098f506: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18098f512: mov rax, qword ptr [r12 + 0x38]
    rax = v5399;

    // 0x18098f51e: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18098f52a: mov r10, qword ptr [r12 + 0x178]
    r10 = v6608;

    // 0x18098f532: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v6860;

    // 0x18098f559: mov rbx, rdx
    rbx = v7093;

    // 0x18098f563: mov rdi, rcx
    rdi = v7097;

    // 0x18098f566: sub rdi, r10
    rdi = t128;

    // 0x18098f569: mov rax, rdi
    rax = v7101;

    // 0x18098f56c: sub rax, rsi
    rax = t129;

    // 0x18098f579: add rdx, rax
    rdx = t130;

    // 0x18098f580: add rsi, r10
    rsi = t131;

    // 0x18098f58a: add rsi, rdx
    rsi = v7133;

    // 0x18098f5c1: mov rax, qword ptr [r12 + 0x78]
    rax = v6329;

    // 0x18098f5cd: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18098f5dc: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18098f5eb: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18098f5f3: mov rax, qword ptr [r12 + 0xc8]
    rax = v6483;

    // 0x18098f602: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x18098f620: mov rax, qword ptr [r12 + 0x120]
    rax = v6514;

    // 0x18098f62c: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x18098f659: mov r14, qword ptr [r12 + 0x170]
    r14 = v6559;

    // 0x18098f661: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v6795;

    // 0x18098f684: sub rdi, rsi
    rdi = t132;

    // 0x18098f691: add r8, rdi
    r8 = t133;

    // 0x18098f698: add rsi, r10
    rsi = t134;

    // 0x18098f69b: add rsi, r8
    rsi = v7376;

    // 0x18098f6bd: mov rdi, rcx
    rdi = v7405;

    // 0x18098f6d7: add rsi, r8
    rsi = v7437;

    // 0x18098f6fc: mov rdi, rcx
    rdi = v7405;

    // 0x18098f716: add rsi, r8
    rsi = v7501;

    // 0x18098f734: mov rsi, rcx
    rsi = v7405;

    // 0x18098f74e: add rax, rdi
    rax = v7554;

    // 0x18098f762: mov rsi, rcx
    rsi = v7405;

    // 0x18098f77c: add rax, rdi
    rax = v7614;

    // 0x18098f790: mov rsi, rcx
    rsi = v7405;

    // 0x18098f7aa: add rax, rdi
    rax = v7674;

    // 0x18098f7be: mov rsi, rcx
    rsi = v7405;

    // 0x18098f7d8: add rax, rdi
    rax = v7734;

    // 0x18098f7ec: mov rsi, rcx
    rsi = v7405;

    // 0x18098f806: add rax, rdi
    rax = v7794;

    // 0x18098f835: add rax, rsi
    rax = v7859;

    // 0x18098f849: mov rdx, r8
    rdx = v7519;

    // 0x18098f84c: xor r8, rsi
    r8 = v7890;

    // 0x18098f853: mov rcx, r8
    rcx = v7901;

    // 0x18098f85a: mov rdi, r8
    rdi = v7901;

    // 0x18098f86e: mov r10, rdx
    r10 = v7892;

    // 0x18098f871: mov rax, rdx
    rax = v7892;

    // 0x18098f874: xor r10, r9
    r10 = v7930;

    // 0x18098f87b: mov rcx, r10
    rcx = v7943;

    // 0x18098f882: mov rdx, r10
    rdx = v7943;

    // 0x18098f8b4: mov r8, rax
    r8 = v7934;

    // 0x18098f8b7: xor r8, rdi
    r8 = v8011;

    // 0x18098f8be: mov rcx, r8
    rcx = v8022;

    // 0x18098f8c5: mov r9, r8
    r9 = v8022;

    // 0x18098f8f0: mov r9, rax
    r9 = v7934;

    // 0x18098f8fa: xor r9, rdi
    r9 = v8078;

    // 0x18098f901: mov rcx, r9
    rcx = v8100;

    // 0x18098f908: mov r10, r9
    r10 = v8100;

    // 0x18098f93c: mov r9, rax
    r9 = v7934;

    // 0x18098f93f: xor r9, r8
    r9 = v8172;

    // 0x18098f946: mov rcx, r9
    rcx = v8183;

    // 0x18098f94d: mov r10, r9
    r10 = v8183;

    // 0x18098f954: shr r10, cl
    r10 = v8198;

    // 0x18098f97c: mov r10, rcx
    r10 = v8251;

    // 0x18098f989: mov rax, r14
    rax = v7328;

    // 0x18098f98c: mov rdi, r14
    rdi = v7328;

    // 0x18098f996: mov rcx, rdi
    rcx = v8270;

    // 0x18098f99d: mov rdx, rdi
    rdx = v8270;

    // 0x18098f9b4: mov r8, r14
    r8 = v7328;

    // 0x18098f9be: mov rcx, r8
    rcx = v8317;

    // 0x18098f9c5: mov r9, r8
    r9 = v8317;

    // 0x18098f9cc: shr r9, cl
    r9 = v8332;

    // 0x18098f9dd: mov r14, rbx
    r14 = v7095;

    // 0x18098f9f5: mov rsi, r10
    rsi = v8255;

    // 0x18098f9fb: mov r13, rsi
    r13 = v8407;

    // 0x18098fa0f: sub r11, r10
    r11 = v8428;

    // 0x18098fa41: mov rdi, rax
    rdi = v8259;

    // 0x18098fa4b: mov rcx, rdi
    rcx = v8495;

    // 0x18098fa52: mov r8, rdi
    r8 = v8495;

    // 0x18098fa79: mov r10, rsi
    r10 = v8559;

    // 0x18098fa8d: mov rdi, rax
    rdi = v8259;

    // 0x18098fa9e: mov rcx, rdi
    rcx = v8596;

    // 0x18098faa5: mov r8, rdi
    r8 = v8596;

    // 0x18098fae9: mov rcx, rax
    rcx = v8694;

    // 0x18098faf0: mov r8, rax
    r8 = v8694;

    // 0x18098fb15: mov r14, r13
    r14 = v8415;

    // 0x18098fb18: sub r14, r11
    r14 = v8772;

    // 0x18098fb28: add rax, r14
    rax = v8784;

    // 0x18098fb2f: mov rbx, rax
    rbx = v8800;

    // 0x18098fb43: mov r10, qword ptr [rbp - 0x60]
    r10 = v7065;

    // 0x18098fb57: mov r8, r15
    r8 = v7330;

    // 0x18098fb61: mov rcx, r8
    rcx = v8842;

    // 0x18098fb68: mov rsi, r8
    rsi = v8842;

    // 0x18098fb7c: mov r11, r15
    r11 = v7330;

    // 0x18098fb86: mov rcx, r11
    rcx = v8882;

    // 0x18098fb8d: mov rdx, r11
    rdx = v8882;

    // 0x18098fba8: mov r11, r10
    r11 = v8819;

    // 0x18098fbb0: sub r14, rbx
    r14 = v8774;

    // 0x18098fbc4: add r13, r14
    r13 = v8967;

    // 0x18098fbf7: mov rdi, r15
    rdi = v7330;

    // 0x18098fc01: mov rcx, rdi
    rcx = v9040;

    // 0x18098fc08: mov r9, rdi
    r9 = v9040;

    // 0x18098fc3b: mov rdi, r15
    rdi = v7330;

    // 0x18098fc45: mov rcx, rdi
    rcx = v9114;

    // 0x18098fc4c: mov r9, rdi
    r9 = v9114;

    // 0x18098fc8d: mov rcx, r15
    rcx = v9212;

    // 0x18098fc94: mov rax, r15
    rax = v9212;

    // 0x18098fcaf: add rax, r14
    rax = v9252;

    // 0x18098fcb2: sub rax, r13
    rax = v9270;

    // 0x18098fceb: mov rax, r14
    rax = v8948;

    // 0x18098fcee: sub rax, rcx
    rax = v9347;

    // 0x18098fcfb: add r8, rax
    r8 = v9357;

    // 0x18098fd08: mov rdi, qword ptr [rbp - 0x78]
    rdi = v7276;

    // 0x18098fd0c: mov r9, rdi
    r9 = v9369;

    // 0x18098fd0f: xor r9, r10
    r9 = t135;

    // 0x18098fd12: imul r9, r10
    r9 = t136;

    // 0x18098fd16: mov rcx, r9
    rcx = v9380;

    // 0x18098fd19: shr rcx, 0x3c
    rcx = t137;

    // 0x18098fd1d: mov rax, r9
    rax = v9380;

    // 0x18098fd20: shr rax, 0x20
    rax = t138;

    // 0x18098fd24: shr rax, cl
    rax = t139;

    // 0x18098fd31: mov rbx, rdi
    rbx = v9369;

    // 0x18098fd34: xor rbx, rdx
    rbx = t140;

    // 0x18098fd37: imul rbx, rdx
    rbx = t141;

    // 0x18098fd3b: mov rcx, rbx
    rcx = v9420;

    // 0x18098fd3e: shr rcx, 0x3c
    rcx = t142;

    // 0x18098fd42: mov r15, rbx
    r15 = v9420;

    // 0x18098fd45: shr r15, 0x20
    r15 = t143;

    // 0x18098fd49: shr r15, cl
    r15 = t144;

    // 0x18098fd4c: xor rax, r9
    rax = t145;

    // 0x18098fd4f: imul rax, r10
    rax = t146;

    // 0x18098fd53: xor r15, rbx
    r15 = t147;

    // 0x18098fd56: imul r15, rdx
    r15 = t148;

    // 0x18098fd5d: mov bl, byte ptr [rbp - 1]
    rbx = t149;

    // 0x18098fd6d: xor r15, rax
    r15 = t150;

    // 0x18098fd7d: sete sil
    rsi = t151;

    // 0x18098fd8f: mov r9, rdi
    r9 = v9369;

    // 0x18098fd92: xor r9, rdx
    r9 = t152;

    // 0x18098fd95: imul r9, rdx
    r9 = t153;

    // 0x18098fd99: mov rcx, r9
    rcx = v9533;

    // 0x18098fd9c: shr rcx, 0x3c
    rcx = t154;

    // 0x18098fda0: mov r11, r9
    r11 = v9533;

    // 0x18098fda3: shr r11, 0x20
    r11 = t155;

    // 0x18098fda7: shr r11, cl
    r11 = t156;

    // 0x18098fdaa: xor r11, r9
    r11 = t157;

    // 0x18098fdad: imul r11, rdx
    r11 = t158;

    // 0x18098fdb1: xor r11, rax
    r11 = t159;

    // 0x18098fdc3: sete dl
    rdx = t160;

    // 0x18098fdc6: mov r9d, edx
    r9 = t161;

    // 0x18098fdd6: mov r11, rdi
    r11 = v9369;

    // 0x18098fdd9: xor r11, rdx
    r11 = t162;

    // 0x18098fddc: imul r11, rdx
    r11 = t163;

    // 0x18098fde0: mov rcx, r11
    rcx = v9620;

    // 0x18098fde3: shr rcx, 0x3c
    rcx = t164;

    // 0x18098fde7: mov r15, r11
    r15 = v9620;

    // 0x18098fdea: shr r15, 0x20
    r15 = t165;

    // 0x18098fdee: shr r15, cl
    r15 = t166;

    // 0x18098fdf1: xor r15, r11
    r15 = t167;

    // 0x18098fdf4: imul r15, rdx
    r15 = t168;

    // 0x18098fdf8: mov edx, esi
    rdx = t169;

    // 0x18098fdfa: and dl, r9b
    rdx = t170;

    // 0x18098fdfd: and dl, bl
    rdx = t171;

    // 0x18098fdff: xor r15, rax
    r15 = t172;

    // 0x18098fe1b: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7562;

    // 0x18098fe34: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7622;

    // 0x18098fe4d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7682;

    // 0x18098fe66: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7742;

    // 0x18098fe7c: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7802;

    // 0x18098fe88: sete bl
    rbx = t173;

    // 0x18098fe95: xor rdi, rsi
    rdi = t174;

    // 0x18098fe98: imul rdi, rsi
    rdi = t175;

    // 0x18098fe9c: mov rcx, rdi
    rcx = v9797;

    // 0x18098fe9f: shr rcx, 0x3c
    rcx = t176;

    // 0x18098fea3: mov r10, rdi
    r10 = v9797;

    // 0x18098fea6: shr r10, 0x20
    r10 = t177;

    // 0x18098feaa: shr r10, cl
    r10 = t178;

    // 0x18098feb7: mov r11, qword ptr [rbp - 0xd8]
    r11 = v7871;

    // 0x18098fec6: xor r10, rdi
    r10 = t179;

    // 0x18098fec9: imul r10, rsi
    r10 = t180;

    // 0x18098fecd: xor r10, rax
    r10 = t181;

    // 0x18098fed4: add r14, r10
    r14 = v9854;

    // 0x18098fed7: sub r14, r13
    r14 = v9872;

    // 0x18098feda: sub r14, r12
    r14 = v9880;

    // 0x18098fedd: sub r14, r8
    r14 = v9888;

    // 0x18098feea: add rax, r14
    rax = t182;

    // 0x18098feed: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7011;

    // 0x18098fef4: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8255;

    // 0x18098fefb: add rcx, rsi
    rcx = v9914;

    // 0x18098fefe: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8446;

    // 0x18098ff02: add rsi, rcx
    rsi = v9918;

    // 0x18098ff05: add rsi, qword ptr [rbp - 0xb8]
    rsi = v9928;

    // 0x18098ff0c: add rsi, qword ptr [rbp - 0x98]
    rsi = v9936;

    // 0x18098ff13: add rsi, r8
    rsi = v9944;

    // 0x18098ff32: add rsi, rax
    rsi = v9986;

    // 0x18098ff35: mov rdi, rsi
    rdi = v9994;

    // 0x18098ff3c: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7024;

    // 0x18098ff43: mov r8, qword ptr [rbp - 0xc8]
    r8 = v7934;

    // 0x18098ff4a: sub rdx, r8
    rdx = v10015;

    // 0x18098ff4d: or r14, qword ptr [rbp - 0x80]
    r14 = v9482;

    // 0x18098ff51: mov rsi, r14
    rsi = v10027;

    // 0x18098ff54: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8977;

    // 0x18098ff58: or rsi, rcx
    rsi = v10036;

    // 0x18098ff5b: mov r13, qword ptr [rbp - 0x38]
    r13 = v8376;

    // 0x18098ff5f: mov rax, r13
    rax = v10045;

    // 0x18098ff62: mov r10, qword ptr [rbp - 0x68]
    r10 = v8754;

    // 0x18098ff66: or rax, r10
    rax = v10049;

    // 0x18098ff69: mov r9, qword ptr [rbp - 0x58]
    r9 = v9298;

    // 0x18098ff6d: or rax, r9
    rax = v10058;

    // 0x18098ff70: or rax, rsi
    rax = v10038;

    // 0x18098ff77: add rdx, r8
    rdx = v10017;

    // 0x18098ff7a: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6427;

    // 0x18098ff98: mov r15, qword ptr [rbp - 0x120]
    r15 = v7037;

    // 0x18098ff9f: imul r8, r15
    r8 = t183;

    // 0x18098ffa3: mov rdx, rcx
    rdx = v10036;

    // 0x18098ffa6: or rdx, r13
    rdx = v10045;

    // 0x18098ffa9: or rdx, r9
    rdx = v10058;

    // 0x18098ffac: or rdx, r10
    rdx = v10049;

    // 0x18098ffaf: mov r10, rdx
    r10 = v10136;

    // 0x18098ffb6: mov rcx, r15
    rcx = v10114;

    // 0x18098ffc7: add r15, r8
    r15 = v10116;

    // 0x18098ffd4: imul r8, rcx
    r8 = t184;

    // 0x18098ffdc: add r10, r8
    r10 = v10167;

    // 0x18098ffe3: add r10, r15
    r10 = v10157;

    // 0x18098fff9: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7196;

    // 0x180990000: imul r8, rcx
    r8 = t185;

    // 0x180990004: mov r10, rdx
    r10 = v10136;

    // 0x180990019: add r15, r8
    r15 = v10212;

    // 0x180990026: imul r8, rcx
    r8 = t186;

    // 0x18099002e: add r10, r8
    r10 = v10238;

    // 0x180990035: add r10, r15
    r10 = v10228;

    // 0x18099003d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7209;

    // 0x180990044: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9773;

    // 0x180990048: sub rcx, rdi
    rcx = v10277;

    // 0x18099004f: add rcx, rdi
    rcx = v10279;

    // 0x180990064: mov r8, qword ptr [rbp - 0x128]
    r8 = v7222;

    // 0x18099006b: imul rdi, r8
    rdi = t187;

    // 0x18099006f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9756;

    // 0x180990073: sub r8, rcx
    r8 = v10314;

    // 0x180990076: mov r10, r8
    r10 = v10322;

    // 0x180990079: mov r15, r13
    r15 = v10045;

    // 0x180990080: sub rdi, rcx
    rdi = v10316;

    // 0x180990087: sub rdi, r10
    rdi = v10338;

    // 0x18099008a: sub r8, r10
    r8 = v10322;

    // 0x18099008d: mov r13, qword ptr [rbp - 0x68]
    r13 = v8754;

    // 0x180990095: add r11, rdi
    r11 = v10366;

    // 0x180990098: sub r8, rdi
    r8 = v10356;

    // 0x18099009b: or rsi, r9
    rsi = v10058;

    // 0x1809900a2: add r8, r11
    r8 = v10370;

    // 0x1809900bb: mov r10, qword ptr [rbp - 0x138]
    r10 = v7237;

    // 0x1809900c2: imul rdi, r10
    rdi = t188;

    // 0x1809900d8: add r8, rdi
    r8 = v10422;

    // 0x1809900e5: imul rdi, r10
    rdi = t189;

    // 0x1809900ed: add rdx, rdi
    rdx = v10446;

    // 0x1809900f4: add rdx, r8
    rdx = v10436;

    // 0x1809900ff: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7250;

    // 0x180990106: mov rsi, qword ptr [rbp - 0x130]
    rsi = v7455;

    // 0x18099010d: sub rdx, rsi
    rdx = v10485;

    // 0x180990114: add rdx, rsi
    rdx = v10487;

    // 0x18099011f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7263;

    // 0x180990126: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9722;

    // 0x18099012d: sub rdx, rcx
    rdx = v10520;

    // 0x180990134: add rdx, rcx
    rdx = v10522;

    // 0x18099013f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7276;

    // 0x180990143: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v9705;

    // 0x18099014a: sub rdx, rcx
    rdx = v10555;

    // 0x180990151: add rdx, rcx
    rdx = v10557;

    // 0x18099015c: mov rdx, qword ptr [rbp - 0x150]
    rdx = v7289;

    // 0x180990163: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9739;

    // 0x18099016a: sub rdx, rcx
    rdx = v10590;

    // 0x180990171: add rdx, rcx
    rdx = v10592;

    // 0x180990174: mov rax, rdx
    rax = v10606;

    // 0x180990181: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7315;

    // 0x180990188: sub rdx, rsi
    rdx = v10620;

    // 0x180990190: mov rdi, qword ptr [rbp - 0x160]
    rdi = v7302;

    // 0x180990197: sbb rdi, r8
    rdi = v10632;

    // 0x1809901a2: and bl, byte ptr [rbp - 2]
    rbx = t190;

    // 0x1809901a5: mov r10b, byte ptr [rbp - 1]
    r10 = t191;

    // 0x1809901af: mov r9d, dword ptr [rbp - 0x44]
    r9 = t192;

    // 0x1809901bb: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7095;

    // 0x1809901ca: mov r10, qword ptr [rbp - 0x60]
    r10 = v7065;

    // 0x1809901ef: mov rax, qword ptr [rbp - 0xe0]
    rax = v8559;

    // 0x1809901fd: mov rcx, rax
    rcx = v10780;

    // 0x180990207: add rdx, rdi
    rdx = v10794;

    // 0x18099020a: add rax, rsi
    rax = v10618;

    // 0x18099022e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v8259;

    // 0x180990239: mov r8, r15
    r8 = v10332;

    // 0x18099024a: mov rdx, r8
    rdx = v10856;

    // 0x180990251: add rdx, rdi
    rdx = v10850;

    // 0x180990266: add rax, r8
    rax = v10882;

    // 0x18099026d: mov rdi, r11
    rdi = v10848;

    // 0x180990274: sub r8, rax
    r8 = v10876;

    // 0x180990277: add rdi, r8
    rdi = v10900;

    // 0x180990281: add rsi, r8
    rsi = v10927;

    // 0x18099028e: mov rcx, r10
    rcx = v10703;

    // 0x1809902c5: mov r10, qword ptr [rbp - 0x170]
    r10 = v7181;

    // 0x1809902d2: add rax, rdx
    rax = v10868;

    // 0x1809902d5: mov r15, qword ptr [rbp - 0x70]
    r15 = v8977;

    // 0x1809902dd: sub r10, rdi
    r10 = v11000;

    // 0x1809902e0: sub r11, rdi
    r11 = v11008;

    // 0x1809902e3: add rax, rdi
    rax = v11016;

    // 0x1809902e6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9298;

    // 0x1809902ee: sub r11, r10
    r11 = v11038;

    // 0x1809902f1: add rax, r10
    rax = v11046;

    // 0x1809902f8: add rax, r11
    rax = v11068;

    // 0x180990303: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7011;

    // 0x18099030a: mov rax, rsi
    rax = v11099;

    // 0x18099030d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9830;

    // 0x180990311: sub rax, rcx
    rax = v11101;

    // 0x180990326: add rdx, rcx
    rdx = v11103;

    // 0x180990329: mov rdi, qword ptr [rbp - 0x168]
    rdi = v7063;

    // 0x180990330: sub rdi, rdx
    rdi = v11135;

    // 0x180990333: add rdi, r8
    rdi = t193;

    // 0x180990340: sub rax, rdx
    rax = v11153;

    // 0x180990347: add rdx, rax
    rdx = v11163;

    // 0x18099034a: sub rdi, rax
    rdi = v11145;

    // 0x180990357: add rax, rdi
    rax = t194;

    // 0x18099035e: add rax, rdx
    rax = v11167;

    // 0x18099036b: sub rdx, rax
    rdx = v11205;

    // 0x180990372: add rdx, rax
    rdx = v11197;

    // 0x18099037f: sub rax, rdx
    rax = v11227;

    // 0x180990386: add rax, rdx
    rax = v11219;

    // 0x1809903a2: add rax, r9
    rax = v10952;

    // 0x1809903a5: mov r9, qword ptr [rbp - 0x178]
    r9 = v7050;

    // 0x1809903ac: mov r10, qword ptr [rbp - 0xf8]
    r10 = v8407;

    // 0x1809903b6: mov rdx, r10
    rdx = v11286;

    // 0x1809903bc: mov r11, qword ptr [rbp - 0x110]
    r11 = v8734;

    // 0x1809903c3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9252;

    // 0x1809903e5: sub rdx, rsi
    rdx = v11296;

    // 0x1809903e8: sub r10, rsi
    r10 = v11286;

    // 0x1809903eb: add rsi, rdi
    rsi = v11324;

    // 0x180990402: add r8, rax
    r8 = v11274;

    // 0x180990416: add rax, r8
    rax = v11386;

    // 0x180990437: add r8, rdi
    r8 = v11428;

    // 0x180990453: mov r8, r10
    r8 = v11348;

    // 0x180990456: mov rdx, r10
    rdx = v11348;

    // 0x180990459: sub rdx, rax
    rdx = v11475;

    // 0x18099046e: add r8, qword ptr [rbp - 0x30]
    r8 = t195;

    // 0x180990472: sub r8, rax
    r8 = v11499;

    // 0x180990475: sub r8, rdi
    r8 = v11507;

    // 0x180990482: add rdx, r8
    rdx = t196;

    // 0x18099048a: add rsi, qword ptr [rbp - 0x88]
    rsi = v11356;

    // 0x180990491: add rsi, rax
    rsi = v11537;

    // 0x180990494: add rsi, rdi
    rsi = v11545;

    // 0x1809904a4: add rax, rdx
    rax = v11563;

    // 0x1809904cd: add rcx, rax
    rcx = v11602;

    // 0x1809904e2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8376;

    // 0x180990502: add rcx, rdi
    rcx = v11647;

    // 0x180990509: sub rdi, rcx
    rdi = v11643;

    // 0x180990516: add rdx, rdi
    rdx = v11669;

    // 0x18099051d: sub rdi, rdx
    rdi = v11661;

    // 0x18099052a: add rsi, rdi
    rsi = v11691;

    // 0x180990531: sub rdi, rsi
    rdi = v11683;

    // 0x18099053e: add rdi, r8
    rdi = v11713;

    // 0x18099054c: add rax, r9
    rax = v11282;

    // 0x18099054f: add rax, rcx
    rax = v11735;

    // 0x180990552: add rax, rdx
    rax = v11743;

    // 0x180990555: add rax, rsi
    rax = v11751;

    // 0x180990558: add rax, rdi
    rax = v11759;

    // 0x180990573: pop rbp
    rbp = v6984;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v11440;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v11571;

    // 0x180390c4e: mov rsp, r12
    rsp = v10086;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t197;
    zmm0 = t198;
    zmm0 = t199;
    zmm0 = t200;
    zmm0 = t201;

    // 0x180390c85: mov r12, rsp
    r12 = v12608;

    // 0x1815cf1c2: mov rsi, rax
    rsi = v12733;

    // 0x1815cf1c5: xor rsi, rdx
    rsi = v12735;

    // 0x1815cf1cc: mov rcx, rsi
    rcx = v12746;

    // 0x1815cf1d3: mov rdi, rsi
    rdi = v12746;

    // 0x1815cf1f6: mov r8, rax
    r8 = v12733;

    // 0x1815cf1f9: xor r8, rdx
    r8 = v12788;

    // 0x1815cf200: mov rcx, r8
    rcx = v12799;

    // 0x1815cf207: mov rsi, r8
    rsi = v12799;

    // 0x1815cf232: mov r8, rax
    r8 = v12733;

    // 0x1815cf235: xor r8, rdi
    r8 = v12856;

    // 0x1815cf23c: mov rcx, r8
    rcx = v12867;

    // 0x1815cf243: mov r9, r8
    r9 = v12867;

    // 0x1815cf26b: mov r10, rax
    r10 = v12733;

    // 0x1815cf26e: xor r10, rdi
    r10 = v12916;

    // 0x1815cf275: mov rcx, r10
    rcx = v12927;

    // 0x1815cf27c: mov r11, r10
    r11 = v12927;

    // 0x1815cf2b3: xor rax, r8
    rax = v13006;

    // 0x1815cf2ba: mov rcx, rax
    rcx = v13015;

    // 0x1815cf2c1: mov r9, rax
    r9 = v13015;

    // 0x1815cf2cb: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v12674;

    // 0x1815cf2ff: mov rsi, r10
    rsi = v13044;

    // 0x1815cf31e: mov r13, r10
    r13 = v13044;

    // 0x1815cf335: sub rsi, rax
    rsi = v13151;

    // 0x1815cf346: mov r9, r14
    r9 = v12775;

    // 0x1815cf350: mov rcx, r9
    rcx = v13176;

    // 0x1815cf357: mov rdi, r9
    rdi = v13176;

    // 0x1815cf36b: mov r11, r14
    r11 = v12775;

    // 0x1815cf375: mov rcx, r11
    rcx = v13216;

    // 0x1815cf37c: mov rbx, r11
    rbx = v13216;

    // 0x1815cf3a4: mov r11, rcx
    r11 = v13276;

    // 0x1815cf3b6: mov r9, r14
    r9 = v12775;

    // 0x1815cf3c0: mov rcx, r9
    rcx = v13307;

    // 0x1815cf3c7: mov r10, r9
    r10 = v13307;

    // 0x1815cf3ed: mov rcx, r11
    rcx = v13283;

    // 0x1815cf402: mov r9, r14
    r9 = v12775;

    // 0x1815cf411: mov rcx, r9
    rcx = v13414;

    // 0x1815cf418: mov r10, r9
    r10 = v13414;

    // 0x1815cf443: mov r10, rcx
    r10 = v13488;

    // 0x1815cf453: mov r9, r14
    r9 = v12775;

    // 0x1815cf45d: mov rcx, r9
    rcx = v13505;

    // 0x1815cf464: mov r11, r9
    r11 = v13505;

    // 0x1815cf480: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v12659;

    // 0x1815cf490: add rsi, rax
    rsi = v13090;

    // 0x1815cf493: mov rcx, r11
    rcx = v13565;

    // 0x1815cf496: sub rcx, rsi
    rcx = v13591;

    // 0x1815cf4ba: add r15, rsi
    r15 = v13583;

    // 0x1815cf4c7: mov r8, rdx
    r8 = v13563;

    // 0x1815cf4d1: mov rcx, r8
    rcx = v13646;

    // 0x1815cf4d8: mov rsi, r8
    rsi = v13646;

    // 0x1815cf4ec: mov r10, rdx
    r10 = v13563;

    // 0x1815cf4f6: mov rcx, r10
    rcx = v13686;

    // 0x1815cf4fd: mov r11, r10
    r11 = v13686;

    // 0x1815cf52f: mov r9, rdx
    r9 = v13563;

    // 0x1815cf539: mov rcx, r9
    rcx = v13764;

    // 0x1815cf540: mov r10, r9
    r10 = v13764;

    // 0x1815cf576: sub r9, r15
    r9 = v13840;

    // 0x1815cf589: mov r14, r9
    r14 = v13863;

    // 0x1815cf59d: mov r10, rdx
    r10 = v13563;

    // 0x1815cf5a7: mov rcx, r10
    rcx = v13889;

    // 0x1815cf5ae: mov r11, r10
    r11 = v13889;

    // 0x1815cf5d7: mov r9, rax
    r9 = v13960;

    // 0x1815cf5eb: mov rcx, rdx
    rcx = v13973;

    // 0x1815cf5f2: mov rax, rdx
    rax = v13973;

    // 0x1815cf61d: mov rcx, rax
    rcx = v14033;

    // 0x1815cf620: sub rcx, r15
    rcx = v14051;

    // 0x1815cf623: sub rcx, r14
    rcx = v14053;

    // 0x1815cf626: mov r8, r14
    r8 = v13867;

    // 0x1815cf63f: mov r10, rax
    r10 = v14092;

    // 0x1815cf660: mov rax, qword ptr [r12 + 0x38]
    rax = v10187;

    // 0x1815cf66f: mov r11, rax
    r11 = v14137;

    // 0x1815cf672: xor r11, rsi
    r11 = t202;

    // 0x1815cf675: imul r11, rsi
    r11 = t203;

    // 0x1815cf679: mov rcx, r11
    rcx = v14150;

    // 0x1815cf67c: shr rcx, 0x3c
    rcx = t204;

    // 0x1815cf680: mov rdi, r11
    rdi = v14150;

    // 0x1815cf683: shr rdi, 0x20
    rdi = t205;

    // 0x1815cf687: shr rdi, cl
    rdi = t206;

    // 0x1815cf694: mov r14, rax
    r14 = v14137;

    // 0x1815cf697: xor r14, rbx
    r14 = t207;

    // 0x1815cf69a: imul r14, rbx
    r14 = t208;

    // 0x1815cf69e: mov rcx, r14
    rcx = v14190;

    // 0x1815cf6a1: shr rcx, 0x3c
    rcx = t209;

    // 0x1815cf6a5: mov rdx, r14
    rdx = v14190;

    // 0x1815cf6a8: shr rdx, 0x20
    rdx = t210;

    // 0x1815cf6ac: shr rdx, cl
    rdx = t211;

    // 0x1815cf6af: xor rdi, r11
    rdi = t212;

    // 0x1815cf6b2: imul rdi, rsi
    rdi = t213;

    // 0x1815cf6b6: xor rdx, r14
    rdx = t214;

    // 0x1815cf6b9: imul rdx, rbx
    rdx = t215;

    // 0x1815cf6bd: xor rdi, rdx
    rdi = t216;

    // 0x1815cf6ca: xor rsi, rdi
    rsi = t217;

    // 0x1815cf6dc: mov r11, rax
    r11 = v14137;

    // 0x1815cf6df: xor r11, rdi
    r11 = t218;

    // 0x1815cf6e2: imul r11, rdi
    r11 = t219;

    // 0x1815cf6e6: mov rcx, r11
    rcx = v14279;

    // 0x1815cf6e9: shr rcx, 0x3c
    rcx = t220;

    // 0x1815cf6ed: mov rbx, r11
    rbx = v14279;

    // 0x1815cf6f0: shr rbx, 0x20
    rbx = t221;

    // 0x1815cf6f4: shr rbx, cl
    rbx = t222;

    // 0x1815cf6f7: xor rbx, r11
    rbx = t223;

    // 0x1815cf6fa: imul rbx, rdi
    rbx = t224;

    // 0x1815cf6fe: xor rbx, rdx
    rbx = t225;

    // 0x1815cf70b: xor rdi, rbx
    rdi = t226;

    // 0x1815cf718: mov rbx, rax
    rbx = v14137;

    // 0x1815cf71b: xor rbx, r11
    rbx = t227;

    // 0x1815cf71e: imul rbx, r11
    rbx = t228;

    // 0x1815cf722: mov rcx, rbx
    rcx = v14346;

    // 0x1815cf725: shr rcx, 0x3c
    rcx = t229;

    // 0x1815cf729: mov r14, rbx
    r14 = v14346;

    // 0x1815cf72c: shr r14, 0x20
    r14 = t230;

    // 0x1815cf730: shr r14, cl
    r14 = t231;

    // 0x1815cf733: or rdi, rsi
    rdi = t232;

    // 0x1815cf736: xor r14, rbx
    r14 = t233;

    // 0x1815cf739: imul r14, r11
    r14 = t234;

    // 0x1815cf73d: xor r14, rdx
    r14 = t235;

    // 0x1815cf74a: xor rcx, r14
    rcx = t236;

    // 0x1815cf74d: or rcx, rdi
    rcx = t237;

    // 0x1815cf755: setne al
    rax = t238;

    // 0x1815cf764: add r9, r10
    r9 = v14096;

    // 0x1815cf771: sub r10, r9
    r10 = v14448;

    // 0x1815cf778: mov rcx, qword ptr [r12 + 0x80]
    rcx = v6373;

    // 0x1815cf796: imul rbx, rcx
    rbx = t239;

    // 0x1815cf7a4: mov r11, rbx
    r11 = v14479;

    // 0x1815cf7a7: and r11, rcx
    r11 = t240;

    // 0x1815cf7aa: lea rdx, [rbx + rcx]
    rdx = t241;

    // 0x1815cf7ae: mov r14, rdx
    r14 = v14494;

    // 0x1815cf7b1: and r14, rcx
    r14 = t242;

    // 0x1815cf7b4: lea r13, [rbx + 0x3f]
    r13 = t243;

    // 0x1815cf7b8: mov rbp, r13
    rbp = v14505;

    // 0x1815cf7bb: and rbp, rcx
    rbp = t244;

    // 0x1815cf7c3: seta al
    rax = t245;

    // 0x1815cf7ca: mov rdi, r12
    rdi = v12617;

    // 0x1815cf7d3: seta r12b
    r12 = t246;

    // 0x1815cf7db: lea esi, [r12 + rax]
    rsi = t247;

    // 0x1815cf7df: adc esi, -1
    rsi = t248;

    // 0x1815cf7ec: or rbp, r13
    rbp = t249;

    // 0x1815cf7ef: sub rdx, rbp
    rdx = t250;

    // 0x1815cf7f2: and rdx, rcx
    rdx = t251;

    // 0x1815cf7fa: mov ecx, ebp
    rcx = t252;

    // 0x1815cf7fc: not ecx
    rcx = t253;

    // 0x1815cf801: adc esi, 0
    rsi = t254;

    // 0x1815cf809: seta al
    rax = t255;

    // 0x1815cf810: mov r14, rbx
    r14 = v14479;

    // 0x1815cf813: shr rbx, 0x22
    rbx = t256;

    // 0x1815cf817: add ebx, r12d
    rbx = t257;

    // 0x1815cf81a: sub esi, eax
    rsi = t258;

    // 0x1815cf81c: mov ebp, esi
    rbp = t258;

    // 0x1815cf81e: shr ebp, 0x1f
    rbp = t259;

    // 0x1815cf821: shr r14, 0x3f
    r14 = t260;

    // 0x1815cf825: mov r12d, ebx
    r12 = t257;

    // 0x1815cf828: shr r12d, 0x1d
    r12 = t261;

    // 0x1815cf82c: and r12d, 1
    r12 = t262;

    // 0x1815cf830: xor r14b, r12b
    r14 = t263;

    // 0x1815cf833: mov r13d, r12d
    r13 = t262;

    // 0x1815cf836: xor r13b, bpl
    r13 = t264;

    // 0x1815cf839: and r13b, r14b
    r13 = t265;

    // 0x1815cf83c: xor r13b, bpl
    r13 = t266;

    // 0x1815cf83f: shl rsi, 0x22
    rsi = t267;

    // 0x1815cf843: or rsi, rcx
    rsi = t268;

    // 0x1815cf850: mov r11, rsi
    r11 = v14764;

    // 0x1815cf853: xor r11, r8
    r11 = t269;

    // 0x1815cf856: imul r11, r8
    r11 = t270;

    // 0x1815cf85a: mov rcx, r11
    rcx = v14782;

    // 0x1815cf85d: shr rcx, 0x3c
    rcx = t271;

    // 0x1815cf861: mov rbp, r11
    rbp = v14782;

    // 0x1815cf864: shr rbp, 0x20
    rbp = t272;

    // 0x1815cf868: shr rbp, cl
    rbp = t273;

    // 0x1815cf86b: xor rbp, r11
    rbp = t274;

    // 0x1815cf878: mov rdx, rsi
    rdx = v14764;

    // 0x1815cf87b: xor rdx, r11
    rdx = t275;

    // 0x1815cf87e: imul rdx, r11
    rdx = t276;

    // 0x1815cf882: mov rcx, rdx
    rcx = v14829;

    // 0x1815cf885: shr rcx, 0x3c
    rcx = t277;

    // 0x1815cf889: mov rax, rdx
    rax = v14829;

    // 0x1815cf88c: shr rax, 0x20
    rax = t278;

    // 0x1815cf890: shr rax, cl
    rax = t279;

    // 0x1815cf893: imul rbp, r8
    rbp = t280;

    // 0x1815cf897: xor rax, rdx
    rax = t281;

    // 0x1815cf89a: imul rax, r11
    rax = t282;

    // 0x1815cf89e: xor rax, rbp
    rax = t283;

    // 0x1815cf8ab: mov r8, rsi
    r8 = v14764;

    // 0x1815cf8ae: xor r8, rdx
    r8 = t284;

    // 0x1815cf8b1: imul r8, rdx
    r8 = t285;

    // 0x1815cf8b5: mov rcx, r8
    rcx = v14891;

    // 0x1815cf8b8: shr rcx, 0x3c
    rcx = t286;

    // 0x1815cf8bc: mov r11, r8
    r11 = v14891;

    // 0x1815cf8bf: shr r11, 0x20
    r11 = t287;

    // 0x1815cf8c3: shr r11, cl
    r11 = t288;

    // 0x1815cf8d0: xor rcx, rax
    rcx = t289;

    // 0x1815cf8d3: xor r11, r8
    r11 = t290;

    // 0x1815cf8d6: imul r11, rdx
    r11 = t291;

    // 0x1815cf8da: xor r11, rbp
    r11 = t292;

    // 0x1815cf8e7: xor rax, r11
    rax = t293;

    // 0x1815cf8ea: or rax, rcx
    rax = t294;

    // 0x1815cf8f7: xor rsi, rdx
    rsi = t295;

    // 0x1815cf8fa: imul rsi, rdx
    rsi = t296;

    // 0x1815cf8fe: mov rcx, rsi
    rcx = v14972;

    // 0x1815cf901: shr rcx, 0x3c
    rcx = t297;

    // 0x1815cf905: mov r8, rsi
    r8 = v14972;

    // 0x1815cf908: shr r8, 0x20
    r8 = t298;

    // 0x1815cf90c: shr r8, cl
    r8 = t299;

    // 0x1815cf90f: xor r8, rsi
    r8 = t300;

    // 0x1815cf912: imul r8, rdx
    r8 = t301;

    // 0x1815cf916: xor r8, rbp
    r8 = t302;

    // 0x1815cf923: xor rcx, r8
    rcx = t303;

    // 0x1815cf926: or rcx, rax
    rcx = t304;

    // 0x1815cf929: not r13b
    r13 = t305;

    // 0x1815cf92c: setne al
    rax = t306;

    // 0x1815cf92f: and al, r13b
    rax = t307;

    // 0x1815cf932: xor r12b, al
    r12 = t308;

    // 0x1815cf935: and r12b, r14b
    r12 = t309;

    // 0x1815cf938: xor r12b, al
    r12 = t310;

    // 0x1815cf93b: movzx eax, r12b
    rax = t311;

    // 0x1815cf943: mov rdx, rax
    rdx = v15071;

    // 0x1815cf946: add r9, r10
    r9 = v14458;

    // 0x1815cf953: sub rax, r9
    rax = v15088;

    // 0x1815cf956: mov r11, rdi
    r11 = v14544;

    // 0x1815cf959: mov rcx, qword ptr [rdi]
    rcx = v12640;

    // 0x1815cf961: add r15, rcx
    r15 = v15100;

    // 0x1815cf964: add r15, qword ptr [rsp + 0x58]
    r15 = v15113;

    // 0x1815cf969: add r15, qword ptr [rsp + 0x40]
    r15 = v15121;

    // 0x1815cf96e: add r15, r10
    r15 = v15129;

    // 0x1815cf982: mov rdi, rdx
    rdi = v15078;

    // 0x1815cf98d: add rcx, rax
    rcx = v15147;

    // 0x1815cf990: mov r10, rcx
    r10 = v15172;

    // 0x1815cf998: mov rdx, qword ptr [rsp + 0x60]
    rdx = v13470;

    // 0x1815cf9a2: mov r9, qword ptr [rsp + 0x28]
    r9 = v13131;

    // 0x1815cf9ac: mov rcx, qword ptr [rsp + 0xa0]
    rcx = v14004;

    // 0x1815cf9b4: mov rbp, qword ptr [rsp + 0x98]
    rbp = v13850;

    // 0x1815cf9bc: or rcx, rbp
    rcx = v15210;

    // 0x1815cf9bf: mov sil, byte ptr [rsp + 8]
    rsi = t312;

    // 0x1815cf9d7: or rdx, rcx
    rdx = v15251;

    // 0x1815cf9df: mov rax, rdi
    rax = v15159;

    // 0x1815cf9e2: mov r8, qword ptr [rsp + 0x20]
    r8 = v14420;

    // 0x1815cf9e7: or rax, r8
    rax = v15273;

    // 0x1815cf9ef: or rax, rdx
    rax = v15253;

    // 0x1815cf9fc: imul rcx, rax
    rcx = v15300;

    // 0x1815cfa0d: imul rdx, qword ptr [rsp + 0x48]
    rdx = v14137;

    // 0x1815cfa13: mov rcx, r11
    rcx = v15098;

    // 0x1815cfa2e: mov rsi, qword ptr [r11 + 0xc8]
    rsi = v10466;

    // 0x1815cfa49: mov r11, qword ptr [r11 + 0x178]
    r11 = v6608;

    // 0x1815cfa84: imul rcx, rax
    rcx = v15435;

    // 0x1815cfa9d: mov rax, r8
    rax = v15273;

    // 0x1815cfaa0: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14462;

    // 0x1815cfaac: mov rdx, rax
    rdx = v15466;

    // 0x1815cfac1: imul rax, rsi
    rax = t313;

    // 0x1815cfad3: add rsi, rax
    rsi = v15485;

    // 0x1815cfadb: mov rax, r8
    rax = v15273;

    // 0x1815cfaea: mov rcx, rax
    rcx = v15527;

    // 0x1815cfb11: add rdx, rax
    rdx = v15546;

    // 0x1815cfb26: mov rcx, r9
    rcx = v15202;

    // 0x1815cfb32: mov rsi, qword ptr [rsp + 0x70]
    rsi = v12775;

    // 0x1815cfb37: mov rdx, rsi
    rdx = v15601;

    // 0x1815cfb44: or rcx, rdx
    rcx = v15612;

    // 0x1815cfb5c: mov rdi, qword ptr [rsp + 0x80]
    rdi = v13133;

    // 0x1815cfb68: imul r10, rsi
    r10 = v15621;

    // 0x1815cfb6c: sub r10, rdx
    r10 = v15643;

    // 0x1815cfb6f: mov r13, qword ptr [rsp + 0x88]
    r13 = v13534;

    // 0x1815cfb7b: add r10, rdx
    r10 = v15639;

    // 0x1815cfb88: imul r14, rsi
    r14 = v15669;

    // 0x1815cfb8c: sub r14, r10
    r14 = v15671;

    // 0x1815cfb99: imul r15, rsi
    r15 = v15683;

    // 0x1815cfb9d: sub r15, r10
    r15 = v15685;

    // 0x1815cfbc2: add r10, rcx
    r10 = v15729;

    // 0x1815cfbc5: add ebx, dword ptr [rsp]
    rbx = t314;

    // 0x1815cfbc8: sub ebx, dword ptr [rsp + 0x50]
    rbx = t315;

    // 0x1815cfbcc: shl rbx, 0x22
    rbx = t316;

    // 0x1815cfbd0: add rbx, qword ptr [rsp + 0x38]
    rbx = t317;

    // 0x1815cfbdf: imul r12, rbx
    r12 = t318;

    // 0x1815cfbe3: mov rcx, rbx
    rcx = v15776;

    // 0x1815cfbf0: imul rbx, rcx
    rbx = t319;

    // 0x1815cfbfe: add rdx, r11
    rdx = t320;

    // 0x1815cfc01: add rdx, rax
    rdx = t321;

    // 0x1815cfc04: mov r11, rbp
    r11 = v15210;

    // 0x1815cfc15: sub rsi, rdx
    rsi = v15822;

    // 0x1815cfc18: mov r8, qword ptr [rsp + 0xa0]
    r8 = v14004;

    // 0x1815cfc24: add rsi, rdx
    rsi = v15818;

    // 0x1815cfc36: sub rdx, rsi
    rdx = v15857;

    // 0x1815cfc44: mov rax, qword ptr [rsp + 0x18]
    rax = v15100;

    // 0x1815cfc49: sub rax, rsi
    rax = v15882;

    // 0x1815cfc4c: sub rax, rdx
    rax = v15884;

    // 0x1815cfc6f: mov rsi, r11
    rsi = v15816;

    // 0x1815cfc72: or rsi, rdi
    rsi = v15637;

    // 0x1815cfc75: or rsi, r13
    rsi = v15655;

    // 0x1815cfc7c: or r13, rdi
    r13 = v15637;

    // 0x1815cfca5: add rcx, rax
    rcx = v15983;

    // 0x1815cfcb4: sub rax, rcx
    rax = v15979;

    // 0x1815cfcc1: add rcx, rax
    rcx = v16016;

    // 0x1815cfcc4: mov rdx, r8
    rdx = v15832;

    // 0x1815cfcd0: sub rax, rcx
    rax = v16008;

    // 0x1815cfcdd: add rcx, rax
    rcx = v16051;

    // 0x1815cfce0: mov r8, qword ptr [rsp + 0x20]
    r8 = v14420;

    // 0x1815cfcee: sub rax, rcx
    rax = v16043;

    // 0x1815cfcfb: add rdi, rax
    rdi = v16086;

    // 0x1815cfcfe: mov rcx, qword ptr [rsp + 0xe8]
    rcx = v15078;

    // 0x1815cfd06: mov r9, qword ptr [rsp + 0x30]
    r9 = v15495;

    // 0x1815cfd0f: mov r13, qword ptr [rsp + 0xb8]
    r13 = v15556;

    // 0x1815cfd1b: mov rax, qword ptr [rsp + 8]
    rax = v15710;

    // 0x1815cfd29: sub r10, rax
    r10 = v15743;

    // 0x1815cfd30: mov r11, rdx
    r11 = v16026;

    // 0x1815cfd33: sub r14, rax
    r14 = v15675;

    // 0x1815cfd36: sub r14, r10
    r14 = v16141;

    // 0x1815cfd3d: sub r15, rax
    r15 = v15689;

    // 0x1815cfd40: sub r15, r10
    r15 = v16161;

    // 0x1815cfd43: sub r15, r14
    r15 = v16169;

    // 0x1815cfd4a: mov rax, qword ptr [rsp + 0x10]
    rax = v15387;

    // 0x1815cfd4f: sub r12, rax
    r12 = v15786;

    // 0x1815cfd5b: sub rbx, rax
    rbx = v15794;

    // 0x1815cfd5e: sub rbx, r12
    rbx = v16214;

    // 0x1815cfd65: mov r8, qword ptr [rsp]
    r8 = v15902;

    // 0x1815cfd6d: mov rax, rcx
    rax = v16096;

    // 0x1815cfd70: mov rcx, qword ptr [rsp + 0xe0]
    rcx = v15098;

    // 0x1815cfd78: mov rdx, qword ptr [rsp + 0xd8]
    rdx = v15443;

    // 0x1815cfd80: imul rdx, qword ptr [rcx + 0x78]
    rdx = v10258;

    // 0x1815cfda4: add rax, qword ptr [rsp + 0x90]
    rax = v14462;

    // 0x1815cfdac: add r9, rax
    r9 = v16282;

    // 0x1815cfdc9: add r12, qword ptr [rsp + 0xc8]
    r12 = v15346;

    // 0x1815cfdd1: mov rax, r13
    rax = v16106;

    // 0x1815cfdd4: add rax, r12
    rax = v16315;

    // 0x1815cfdde: mov r12, rcx
    r12 = v16242;

    // 0x1815cfdef: mov rdi, qword ptr [rsp + 0xf0]
    rdi = v15348;

    // 0x1815cfdf7: imul rdx, rdi
    rdx = t322;

    // 0x1815cfdfb: mov rax, qword ptr [rsp + 0x40]
    rax = v15253;

    // 0x1815cfe00: imul rax, rdi
    rax = v16350;

    // 0x1815cfe0e: imul rcx, rax
    rcx = t323;

    // 0x1815cfe12: add rcx, rdx
    rcx = t324;

    // 0x1815cfe1f: imul rdx, rdi
    rdx = t325;

    // 0x1815cfe23: imul rax, r13
    rax = t326;

    // 0x1815cfe27: add rax, rdx
    rax = t327;

    // 0x1815cfe2a: mov rdx, qword ptr [rsp + 0x60]
    rdx = v15275;

    // 0x1815cfe33: add rax, rcx
    rax = v16368;

    // 0x1815cfe48: mov rcx, qword ptr [rsp + 0x48]
    rcx = v15361;

    // 0x1815cfe55: add rax, rcx
    rax = v16421;

    // 0x1815cfe60: mov rax, qword ptr [rsp + 0x28]
    rax = v15697;

    // 0x1815cfe65: add rax, qword ptr [rsp + 8]
    rax = v16450;

    // 0x1815cfe6a: add rax, r10
    rax = v16452;

    // 0x1815cfe6d: add rax, r14
    rax = v16460;

    // 0x1815cfe70: add r15, rax
    r15 = v16468;

    // 0x1815cfe7b: or rsi, r11
    rsi = v16139;

    // 0x1815cfe7e: or rsi, rdx
    rsi = v16394;

    // 0x1815cfe81: mov rax, qword ptr [rsp + 0xa8]
    rax = v15374;

    // 0x1815cfe89: mov rcx, qword ptr [rsp + 0xb0]
    rcx = v15400;

    // 0x1815cfe91: sub rax, rcx
    rax = v16509;

    // 0x1815cfe98: add rsi, rcx
    rsi = v16511;

    // 0x1815cfea3: mov rax, qword ptr [rsp + 0x10]
    rax = v15387;

    // 0x1815cfea8: mov rcx, qword ptr [rsp + 0x30]
    rcx = v16199;

    // 0x1815cfead: add rax, rcx
    rax = v16546;

    // 0x1815cfeb0: add rbx, rax
    rbx = v16548;

    // 0x1815cfebb: mov rcx, qword ptr [rsp + 0x70]
    rcx = v15867;

    // 0x1815cfec0: add rcx, qword ptr [rsp + 0x50]
    rcx = v15838;

    // 0x1815cfecf: add rax, rcx
    rax = v16585;

    // 0x1815cfed2: add rax, r8
    rax = v16587;

    // 0x1815cfed5: mov rdx, qword ptr [rsp + 0x18]
    rdx = v15100;

    // 0x1815cfeda: add rbp, rdx
    rbp = v16603;

    // 0x1815cfeef: mov rcx, qword ptr [rsp + 0xf8]
    rcx = v14033;

    // 0x1815cfefd: mov rdi, rcx
    rdi = v16636;

    // 0x1815cff00: mov r9, qword ptr [rsp + 0x68]
    r9 = v15333;

    // 0x1815cff29: sub rcx, rdx
    rcx = v16664;

    // 0x1815cff30: add rcx, rdx
    rcx = v16660;

    // 0x1815cff3d: sub rdx, rcx
    rdx = v16686;

    // 0x1815cff4a: add rsi, rcx
    rsi = v16696;

    // 0x1815cff4d: mov r8, qword ptr [rsp + 0x20]
    r8 = v14420;

    // 0x1815cff56: add rsi, rdx
    rsi = v16698;

    // 0x1815cff72: add rcx, rbp
    rcx = v16605;

    // 0x1815cff93: add rsi, rdx
    rsi = v16765;

    // 0x1815cffaf: add rcx, rax
    rcx = v16802;

    // 0x1815cffcd: add rax, r9
    rax = v16646;

    // 0x1815cffd0: add rax, qword ptr [rsp + 0x80]
    rax = v16835;

    // 0x1815cffd8: add rax, qword ptr [rsp + 0x78]
    rax = v16843;

    // 0x1815cffdd: add rax, qword ptr [rsp + 0x38]
    rax = v16851;

    // 0x1815cffe2: add rax, qword ptr [rsp]
    rax = v16859;

    // 0x1815cffff: pop rbp
    rbp = v11801;

    // 0x1803f861c: mov rsp, r12
    rsp = v16344;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15316;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16246;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16290;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v16325;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = 0x0;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = 0x0;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v16400;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16431;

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
    rax = v16476;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v16525;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v16556;

    // 0x1803f862c: ret
    rsp = 0x7fff001ff390;

    // 0x1803e9f72: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9f;
    *(uint64_t*)0x7fff001fee38 = 0x1803e9f77;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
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
    *(uint8_t*)0x7fff001fee7f = t335;
    *(uint8_t*)0x7fff001fee7e = t336;
    *(uint8_t*)0x7fff001fee7d = t337;
    *(uint8_t*)0x7fff001fee7c = t338;
    *(uint8_t*)0x7fff001fee7b = t339;
    *(uint8_t*)0x7fff001fee7a = t340;
    *(uint8_t*)0x7fff001fee79 = t341;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001feebf = t349;
    *(uint8_t*)0x7fff001feebe = t350;
    *(uint8_t*)0x7fff001feebd = t351;
    *(uint8_t*)0x7fff001feebc = t352;
    *(uint8_t*)0x7fff001feebb = t353;
    *(uint8_t*)0x7fff001feeba = t354;
    *(uint8_t*)0x7fff001feeb9 = t355;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t356;
    *(uint8_t*)0x7fff001feec6 = t357;
    *(uint8_t*)0x7fff001feec5 = t358;
    *(uint8_t*)0x7fff001feec4 = t359;
    *(uint8_t*)0x7fff001feec3 = t360;
    *(uint8_t*)0x7fff001feec2 = t361;
    *(uint8_t*)0x7fff001feec1 = t362;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t363;
    *(uint8_t*)0x7fff001feee6 = t364;
    *(uint8_t*)0x7fff001feee5 = t365;
    *(uint8_t*)0x7fff001feee4 = t366;
    *(uint8_t*)0x7fff001feee3 = t367;
    *(uint8_t*)0x7fff001feee2 = t368;
    *(uint8_t*)0x7fff001feee1 = t369;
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
    *(uint8_t*)0x7fff001feeff = t370;
    *(uint8_t*)0x7fff001feefe = t371;
    *(uint8_t*)0x7fff001feefd = t372;
    *(uint8_t*)0x7fff001feefc = t373;
    *(uint8_t*)0x7fff001feefb = t374;
    *(uint8_t*)0x7fff001feefa = t375;
    *(uint8_t*)0x7fff001feef9 = t376;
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
    *(uint8_t*)0x7fff001fef0f = t377;
    *(uint8_t*)0x7fff001fef0e = t378;
    *(uint8_t*)0x7fff001fef0d = t379;
    *(uint8_t*)0x7fff001fef0c = t380;
    *(uint8_t*)0x7fff001fef0b = t381;
    *(uint8_t*)0x7fff001fef0a = t382;
    *(uint8_t*)0x7fff001fef09 = t383;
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
    *(uint8_t*)0x7fff001fef37 = t384;
    *(uint8_t*)0x7fff001fef36 = t385;
    *(uint8_t*)0x7fff001fef35 = t386;
    *(uint8_t*)0x7fff001fef34 = t387;
    *(uint8_t*)0x7fff001fef33 = t388;
    *(uint8_t*)0x7fff001fef32 = t389;
    *(uint8_t*)0x7fff001fef31 = t390;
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
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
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
    *(uint8_t*)0x7fff001fef7f = t398;
    *(uint8_t*)0x7fff001fef7e = t399;
    *(uint8_t*)0x7fff001fef7d = t400;
    *(uint8_t*)0x7fff001fef7c = t401;
    *(uint8_t*)0x7fff001fef7b = t402;
    *(uint8_t*)0x7fff001fef7a = t403;
    *(uint8_t*)0x7fff001fef79 = t404;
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
    *(uint8_t*)0x7fff001fefbf = t405;
    *(uint8_t*)0x7fff001fefbe = t406;
    *(uint8_t*)0x7fff001fefbd = t407;
    *(uint8_t*)0x7fff001fefbc = t408;
    *(uint8_t*)0x7fff001fefbb = t409;
    *(uint8_t*)0x7fff001fefba = t410;
    *(uint8_t*)0x7fff001fefb9 = t411;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803e9f81: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1814f91ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1814f91d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1814f91ea: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1814f91ff: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x1815cf1a8: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1815cf2e9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xaffd44b414e8dc39;

    // 0x1815cf302: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x216e07f2bebda6db;

    // 0x1815cf316: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x216e07f2bebda6dc;

    // 0x1815cf323: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3216;

    // 0x1815cf3a7: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fed40 = v3359;

    // 0x1815cf3e8: mov qword ptr [rsp + 0x68], r8
    *(uint64_t*)0x7fff001fed98 = v3439;

    // 0x1815cf405: mov qword ptr [rsp + 0x70], r14
    *(uint64_t*)0x7fff001feda0 = v2858;

    // 0x1815cf43b: mov qword ptr [rsp + 0x60], r8
    *(uint64_t*)0x7fff001fed90 = v3553;

    // 0x1815cf471: mov qword ptr [rsp + 0x88], r10
    *(uint64_t*)0x7fff001fedb8 = v3617;

    // 0x1815cf48b: mov qword ptr [rsp + 0x78], r11
    *(uint64_t*)0x7fff001feda8 = v3648;

    // 0x1815cf4b4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfd20ed7c8544785c;

    // 0x1815cf561: mov qword ptr [rsp + 0x28], r13
    *(uint64_t*)0x7fff001fed58 = v3214;

    // 0x1815cf57d: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001fedc8 = v3933;

    // 0x1815cf5d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3319ecd6ed93f8d2;

    // 0x1815cf603: mov qword ptr [rsp + 0xa0], r9
    *(uint64_t*)0x7fff001fedd0 = v4087;

    // 0x1815cf615: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fee2a = 0xea;
    *(uint8_t*)0x7fff001fee29 = 0xaa;
    *(uint64_t*)0x7fff001fee28 = v4116;

    // 0x1815cf629: mov qword ptr [rsp + 0x58], r14
    *(uint64_t*)0x7fff001fed88 = v3950;

    // 0x1815cf642: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001fed70 = v4175;

    // 0x1815cf653: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x923aab4f02d905fa;

    // 0x1815cf65c: mov dword ptr [rsp + 0x18], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1815cf6d7: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001fed7f = t412;
    *(uint8_t*)0x7fff001fed7e = t413;
    *(uint8_t*)0x7fff001fed7d = t414;
    *(uint8_t*)0x7fff001fed7c = t415;
    *(uint8_t*)0x7fff001fed7b = t416;
    *(uint8_t*)0x7fff001fed7a = t417;
    *(uint8_t*)0x7fff001fed79 = t418;
    *(uint64_t*)0x7fff001fed78 = v4220;

    // 0x1815cf75b: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fed50 = v4503;

    // 0x1815cf780: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001fedc7 = t419;
    *(uint8_t*)0x7fff001fedc6 = t420;
    *(uint8_t*)0x7fff001fedc5 = t421;
    *(uint8_t*)0x7fff001fedc4 = t422;
    *(uint8_t*)0x7fff001fedc3 = t423;
    *(uint8_t*)0x7fff001fedc2 = t424;
    *(uint8_t*)0x7fff001fedc1 = t425;
    *(uint64_t*)0x7fff001fedc0 = v4545;

    // 0x1815cf7c0: cmp rbp, r14
    *(bytes<0>*)<sym> = t426;

    // 0x1815cf7c6: mov qword ptr [rsp], rax
    *(uint64_t*)0x7fff001fed30 = v4614;

    // 0x1815cf7d0: cmp r11, rbp
    *(bytes<0>*)<sym> = t427;

    // 0x1815cf7d7: cmp r11, 1
    *(bytes<0>*)<sym> = t428;

    // 0x1815cf7db: lea esi, [r12 + rax]
    *(bytes<0>*)<sym> = t429;

    // 0x1815cf7df: adc esi, -1
    *(bytes<0>*)<sym> = t430;

    // 0x1815cf7f5: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fed6f = t431;
    *(uint8_t*)0x7fff001fed6e = t432;
    *(uint8_t*)0x7fff001fed6d = t433;
    *(uint8_t*)0x7fff001fed6c = t434;
    *(uint8_t*)0x7fff001fed6b = t435;
    *(uint8_t*)0x7fff001fed6a = t436;
    *(uint8_t*)0x7fff001fed69 = t437;
    *(uint64_t*)0x7fff001fed68 = v4683;

    // 0x1815cf7fa: mov ecx, ebp
    *(bytes<0>*)<sym> = t438;

    // 0x1815cf7fc: not ecx
    *(bytes<0>*)<sym> = t439;

    // 0x1815cf7fe: cmp rcx, rdx
    *(bytes<0>*)<sym> = t440;

    // 0x1815cf801: adc esi, 0
    *(bytes<0>*)<sym> = t441;

    // 0x1815cf806: cmp rdx, r14
    *(bytes<0>*)<sym> = t442;

    // 0x1815cf80c: mov dword ptr [rsp + 0x50], eax
    *(uint32_t*)0x7fff001fed80 = t443;

    // 0x1815cf817: add ebx, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x1815cf81a: sub esi, eax
    *(bytes<0>*)<sym> = t445;

    // 0x1815cf81e: shr ebp, 0x1f
    *(bytes<0>*)<sym> = t446;

    // 0x1815cf828: shr r12d, 0x1d
    *(bytes<0>*)<sym> = t447;

    // 0x1815cf82c: and r12d, 1
    *(bytes<0>*)<sym> = t448;

    // 0x1815cf93b: movzx eax, r12b
    *(bytes<0>*)<sym> = t449;
    *(bytes<0>*)<sym> = t450;

    // 0x1815cf95c: mov qword ptr [rsp + 0x18], rcx
    *(uint64_t*)0x7fff001fed48 = v5183;

    // 0x1815cf985: mov qword ptr [rsp + 0xe8], rdx
    *(uint64_t*)0x7fff001fee18 = v5161;

    // 0x1815cf993: mov qword ptr [rsp + 0x58], rcx
    *(uint64_t*)0x7fff001fed88 = v5255;

    // 0x1815cf9da: mov qword ptr [rsp + 0x40], rdx
    *(uint64_t*)0x7fff001fed70 = v5336;

    // 0x1815cf9ea: mov qword ptr [rsp + 0x60], rax
    *(uint64_t*)0x7fff001fed90 = v5358;

    // 0x1815cfa16: mov qword ptr [rsp + 0xe0], r11
    *(uint64_t*)0x7fff001fee10 = v5181;

    // 0x1815cfa22: mov qword ptr [rsp + 0x68], rsi
    *(uint64_t*)0x7fff001fed98 = v5416;

    // 0x1815cfa35: mov qword ptr [rsp + 0xf0], rsi
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
    *(uint64_t*)0x7fff001fee20 = v5431;

    // 0x1815cfa44: mov qword ptr [rsp + 0x48], rsi
    *(uint8_t*)0x7fff001fed7f = t458;
    *(uint8_t*)0x7fff001fed7e = t459;
    *(uint8_t*)0x7fff001fed7d = t460;
    *(uint8_t*)0x7fff001fed7c = t461;
    *(uint8_t*)0x7fff001fed7b = t462;
    *(uint8_t*)0x7fff001fed7a = t463;
    *(uint8_t*)0x7fff001fed79 = t464;
    *(uint64_t*)0x7fff001fed78 = v5444;

    // 0x1815cfa50: mov qword ptr [rsp + 0xa8], r11
    *(uint8_t*)0x7fff001feddf = t465;
    *(uint8_t*)0x7fff001fedde = t466;
    *(uint8_t*)0x7fff001feddd = t467;
    *(uint8_t*)0x7fff001feddc = t468;
    *(uint8_t*)0x7fff001feddb = t469;
    *(uint8_t*)0x7fff001fedda = t470;
    *(uint8_t*)0x7fff001fedd9 = t471;
    *(uint64_t*)0x7fff001fedd8 = v5457;

    // 0x1815cfa5f: mov qword ptr [rsp + 0x10], rsi
    *(uint64_t*)0x7fff001fed40 = v5470;

    // 0x1815cfa6b: mov qword ptr [rsp + 0xb0], r12
    *(uint64_t*)0x7fff001fede0 = v5483;

    // 0x1815cfa73: mov qword ptr [rcx], r10
    *(uint64_t*)0x7fff001fee40 = v5263;

    // 0x1815cfa76: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t472;
    *(uint8_t*)0x7fff001fee7e = t473;
    *(uint8_t*)0x7fff001fee7d = t474;
    *(uint8_t*)0x7fff001fee7c = t475;
    *(uint8_t*)0x7fff001fee7b = t476;
    *(uint8_t*)0x7fff001fee7a = t477;
    *(uint8_t*)0x7fff001fee79 = t478;
    *(uint64_t*)0x7fff001fee78 = v5399;

    // 0x1815cfa95: mov qword ptr [rsp + 0xd8], rax
    *(uint64_t*)0x7fff001fee08 = v5526;

    // 0x1815cfaaf: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fee00 = v5549;

    // 0x1815cfad6: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fed67 = t479;
    *(uint8_t*)0x7fff001fed66 = t480;
    *(uint8_t*)0x7fff001fed65 = t481;
    *(uint8_t*)0x7fff001fed64 = t482;
    *(uint8_t*)0x7fff001fed63 = t483;
    *(uint8_t*)0x7fff001fed62 = t484;
    *(uint8_t*)0x7fff001fed61 = t485;
    *(uint64_t*)0x7fff001fed60 = v5578;

    // 0x1815cfade: mov qword ptr [rsp + 0xc8], rdi
    *(uint64_t*)0x7fff001fedf8 = v5429;

    // 0x1815cfaed: mov qword ptr [rsp + 0xc0], rax
    *(uint64_t*)0x7fff001fedf0 = v5610;

    // 0x1815cfb14: mov qword ptr [rsp + 0xb8], rdx
    *(uint64_t*)0x7fff001fede8 = v5639;

    // 0x1815cfba4: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fed58 = v5780;

    // 0x1815cfbac: mov qword ptr [rsp + 8], r10
    *(uint64_t*)0x7fff001fed38 = v5793;

    // 0x1815cfbc5: add ebx, dword ptr [rsp]
    *(bytes<0>*)<sym> = t486;

    // 0x1815cfbc8: sub ebx, dword ptr [rsp + 0x50]
    *(bytes<0>*)<sym> = t487;

    // 0x1815cfc27: mov qword ptr [rsp + 0x50], rsi
    *(uint64_t*)0x7fff001fed80 = v5921;

    // 0x1815cfc3f: mov qword ptr [rsp + 0x70], rdx
    *(uint64_t*)0x7fff001feda0 = v5950;

    // 0x1815cfc5c: mov qword ptr [rsp], rdx
    *(uint64_t*)0x7fff001fed30 = v5985;

    // 0x1815cfc7f: mov qword ptr [rsp + 0x88], r13
    *(uint64_t*)0x7fff001fedb8 = v6034;

    // 0x1815cfcac: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6076;

    // 0x1815cfccb: mov qword ptr [rsp + 0x78], rcx
    *(uint64_t*)0x7fff001feda8 = v6111;

    // 0x1815cfce9: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fed68 = v6146;

    // 0x1815cfd24: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed38 = v6195;

    // 0x1815cfd56: mov qword ptr [rsp + 0x30], r12
    *(uint64_t*)0x7fff001fed60 = v6282;

    // 0x1815cfd89: mov qword ptr [rsp], rdi
    *(uint64_t*)0x7fff001fed30 = v6333;

    // 0x1815cfd8d: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t488;
    *(uint8_t*)0x7fff001feebe = t489;
    *(uint8_t*)0x7fff001feebd = t490;
    *(uint8_t*)0x7fff001feebc = t491;
    *(uint8_t*)0x7fff001feebb = t492;
    *(uint8_t*)0x7fff001feeba = t493;
    *(uint8_t*)0x7fff001feeb9 = t494;
    *(uint64_t*)0x7fff001feeb8 = v6329;

    // 0x1815cfdaf: mov qword ptr [rcx + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t495;
    *(uint8_t*)0x7fff001feec6 = t496;
    *(uint8_t*)0x7fff001feec5 = t497;
    *(uint8_t*)0x7fff001feec4 = t498;
    *(uint8_t*)0x7fff001feec3 = t499;
    *(uint8_t*)0x7fff001feec2 = t500;
    *(uint8_t*)0x7fff001feec1 = t501;
    *(uint64_t*)0x7fff001feec0 = v6373;

    // 0x1815cfdd7: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6408;

    // 0x1815cfe36: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t502;
    *(uint8_t*)0x7fff001fef0e = t503;
    *(uint8_t*)0x7fff001fef0d = t504;
    *(uint8_t*)0x7fff001fef0c = t505;
    *(uint8_t*)0x7fff001fef0b = t506;
    *(uint8_t*)0x7fff001fef0a = t507;
    *(uint8_t*)0x7fff001fef09 = t508;
    *(uint64_t*)0x7fff001fef08 = v6483;

    // 0x1815cfe58: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t509;
    *(uint8_t*)0x7fff001fef66 = t510;
    *(uint8_t*)0x7fff001fef65 = t511;
    *(uint8_t*)0x7fff001fef64 = t512;
    *(uint8_t*)0x7fff001fef63 = t513;
    *(uint8_t*)0x7fff001fef62 = t514;
    *(uint8_t*)0x7fff001fef61 = t515;
    *(uint64_t*)0x7fff001fef60 = v6514;

    // 0x1815cfe73: mov qword ptr [r12 + 0x170], r15
    *(uint64_t*)0x7fff001fefb0 = v6559;

    // 0x1815cfe9b: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t516;
    *(uint8_t*)0x7fff001fefbe = t517;
    *(uint8_t*)0x7fff001fefbd = t518;
    *(uint8_t*)0x7fff001fefbc = t519;
    *(uint8_t*)0x7fff001fefbb = t520;
    *(uint8_t*)0x7fff001fefba = t521;
    *(uint8_t*)0x7fff001fefb9 = t522;
    *(uint64_t*)0x7fff001fefb8 = v6608;

    // 0x1815cfeb3: mov qword ptr [r12 + 0x190], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v6639;

    // 0x1815cfedd: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6678;

    // 0x1815cff59: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v6795;

    // 0x1815cff96: mov qword ptr [r12 + 0x1a8], rsi
    *(uint64_t*)0x7fff001fefe8 = v6860;

    // 0x1815cffb2: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v6893;

    // 0x18098f4f0: push rbp
    *(uint8_t*)0x7fff001fee37 = t523;
    *(uint8_t*)0x7fff001fee36 = t524;
    *(uint8_t*)0x7fff001fee35 = t525;
    *(uint8_t*)0x7fff001fee34 = t526;
    *(uint8_t*)0x7fff001fee33 = t527;
    *(uint8_t*)0x7fff001fee32 = t528;
    *(uint8_t*)0x7fff001fee31 = t529;
    *(uint64_t*)0x7fff001fee30 = v6984;

    // 0x18098f4ff: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x18;
    *(uint8_t*)0x7fff001feda6 = 0x96;
    *(uint8_t*)0x7fff001feda5 = 0x35;
    *(uint8_t*)0x7fff001feda4 = 0x18;
    *(uint8_t*)0x7fff001feda3 = 0xc0;
    *(uint8_t*)0x7fff001feda2 = 0x23;
    *(uint8_t*)0x7fff001feda1 = 0x94;
    *(uint64_t*)0x7fff001feda0 = v7011;

    // 0x18098f50b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t530;
    *(uint8_t*)0x7fff001fed2e = t531;
    *(uint8_t*)0x7fff001fed2d = t532;
    *(uint8_t*)0x7fff001fed2c = t533;
    *(uint8_t*)0x7fff001fed2b = t534;
    *(uint8_t*)0x7fff001fed2a = t535;
    *(uint8_t*)0x7fff001fed29 = t536;
    *(uint64_t*)0x7fff001fed28 = v7024;

    // 0x18098f517: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t537;
    *(uint8_t*)0x7fff001fed16 = t538;
    *(uint8_t*)0x7fff001fed15 = t539;
    *(uint8_t*)0x7fff001fed14 = t540;
    *(uint8_t*)0x7fff001fed13 = t541;
    *(uint8_t*)0x7fff001fed12 = t542;
    *(uint8_t*)0x7fff001fed11 = t543;
    *(uint64_t*)0x7fff001fed10 = v7037;

    // 0x18098f523: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x7f;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xb6;
    *(uint64_t*)0x7fff001fecb8 = v7050;

    // 0x18098f553: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf14b47ee0b484654;

    // 0x18098f583: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t544;
    *(uint8_t*)0x7fff001fecce = t545;
    *(uint8_t*)0x7fff001feccd = t546;
    *(uint8_t*)0x7fff001feccc = t547;
    *(uint8_t*)0x7fff001feccb = t548;
    *(uint8_t*)0x7fff001fecca = t549;
    *(uint8_t*)0x7fff001fecc9 = t550;
    *(uint64_t*)0x7fff001fecc8 = v7063;

    // 0x18098f5ba: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0xe9;
    *(uint8_t*)0x7fff001fecc6 = 0xda;
    *(uint8_t*)0x7fff001fecc5 = 0x41;
    *(uint8_t*)0x7fff001fecc4 = 0x55;
    *(uint8_t*)0x7fff001fecc3 = 0xae;
    *(uint8_t*)0x7fff001fecc2 = 0x52;
    *(uint8_t*)0x7fff001fecc1 = 0xad;
    *(uint64_t*)0x7fff001fecc0 = v7181;

    // 0x18098f5c6: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t551;
    *(uint8_t*)0x7fff001fed36 = t552;
    *(uint8_t*)0x7fff001fed35 = t553;
    *(uint8_t*)0x7fff001fed34 = t554;
    *(uint8_t*)0x7fff001fed33 = t555;
    *(uint8_t*)0x7fff001fed32 = t556;
    *(uint8_t*)0x7fff001fed31 = t557;
    *(uint64_t*)0x7fff001fed30 = v7196;

    // 0x18098f5d5: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t558;
    *(uint8_t*)0x7fff001fed1e = t559;
    *(uint8_t*)0x7fff001fed1d = t560;
    *(uint8_t*)0x7fff001fed1c = t561;
    *(uint8_t*)0x7fff001fed1b = t562;
    *(uint8_t*)0x7fff001fed1a = t563;
    *(uint8_t*)0x7fff001fed19 = t564;
    *(uint64_t*)0x7fff001fed18 = v7209;

    // 0x18098f5e4: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t565;
    *(uint8_t*)0x7fff001fed0e = t566;
    *(uint8_t*)0x7fff001fed0d = t567;
    *(uint8_t*)0x7fff001fed0c = t568;
    *(uint8_t*)0x7fff001fed0b = t569;
    *(uint8_t*)0x7fff001fed0a = t570;
    *(uint8_t*)0x7fff001fed09 = t571;
    *(uint64_t*)0x7fff001fed08 = v7222;

    // 0x18098f5fb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t572;
    *(uint8_t*)0x7fff001fecfe = t573;
    *(uint8_t*)0x7fff001fecfd = t574;
    *(uint8_t*)0x7fff001fecfc = t575;
    *(uint8_t*)0x7fff001fecfb = t576;
    *(uint8_t*)0x7fff001fecfa = t577;
    *(uint8_t*)0x7fff001fecf9 = t578;
    *(uint64_t*)0x7fff001fecf8 = v7237;

    // 0x18098f60a: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t579;
    *(uint8_t*)0x7fff001fecf6 = t580;
    *(uint8_t*)0x7fff001fecf5 = t581;
    *(uint8_t*)0x7fff001fecf4 = t582;
    *(uint8_t*)0x7fff001fecf3 = t583;
    *(uint8_t*)0x7fff001fecf2 = t584;
    *(uint8_t*)0x7fff001fecf1 = t585;
    *(uint64_t*)0x7fff001fecf0 = v7250;

    // 0x18098f619: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v7263;

    // 0x18098f628: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t586;
    *(uint8_t*)0x7fff001fedbe = t587;
    *(uint8_t*)0x7fff001fedbd = t588;
    *(uint8_t*)0x7fff001fedbc = t589;
    *(uint8_t*)0x7fff001fedbb = t590;
    *(uint8_t*)0x7fff001fedba = t591;
    *(uint8_t*)0x7fff001fedb9 = t592;
    *(uint64_t*)0x7fff001fedb8 = v7276;

    // 0x18098f634: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t593;
    *(uint8_t*)0x7fff001fece6 = t594;
    *(uint8_t*)0x7fff001fece5 = t595;
    *(uint8_t*)0x7fff001fece4 = t596;
    *(uint8_t*)0x7fff001fece3 = t597;
    *(uint8_t*)0x7fff001fece2 = t598;
    *(uint8_t*)0x7fff001fece1 = t599;
    *(uint64_t*)0x7fff001fece0 = v7289;

    // 0x18098f643: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7302;

    // 0x18098f652: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7315;

    // 0x18098f673: mov qword ptr [r9 + rsi], r8
    *(uint8_t*)0xffffffffffffffcf = 0x0;
    *(uint8_t*)0xffffffffffffffce = 0x0;
    *(uint8_t*)0xffffffffffffffcd = 0x0;
    *(uint8_t*)0xffffffffffffffcc = 0x0;
    *(uint8_t*)0xffffffffffffffcb = 0x0;
    *(uint8_t*)0xffffffffffffffca = 0x0;
    *(uint8_t*)0xffffffffffffffc9 = 0x0;
    *(uint64_t*)0xffffffffffffffc8 = v7171;

    // 0x18098f6e8: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7455;

    // 0x18098f751: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7562;

    // 0x18098f77f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7622;

    // 0x18098f7ad: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7682;

    // 0x18098f7db: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7742;

    // 0x18098f809: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7802;

    // 0x18098f81a: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x20;
    *(uint8_t*)0x7fff001fedd6 = 0xbb;
    *(uint8_t*)0x7fff001fedd5 = 0xeb;
    *(uint8_t*)0x7fff001fedd4 = 0x7c;
    *(uint8_t*)0x7fff001fedd3 = 0x51;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xa4;
    *(uint64_t*)0x7fff001fedd0 = v7065;

    // 0x18098f838: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x1b;
    *(uint8_t*)0x7fff001fed5e = 0x23;
    *(uint8_t*)0x7fff001fed5d = 0xc7;
    *(uint8_t*)0x7fff001fed5c = 0xd1;
    *(uint8_t*)0x7fff001fed5b = 0x13;
    *(uint8_t*)0x7fff001fed5a = 0x9f;
    *(uint8_t*)0x7fff001fed59 = 0x1a;
    *(uint64_t*)0x7fff001fed58 = v7871;

    // 0x18098f8f3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7934;

    // 0x18098f96b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x121df6091ebf1584;

    // 0x18098f9e0: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7095;

    // 0x18098f9ea: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8376;

    // 0x18098f9ee: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8255;

    // 0x18098f9fe: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8407;

    // 0x18098fa1d: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v8446;

    // 0x18098fa2e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbeccc22e1fd74de9;

    // 0x18098fa34: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x18098fa72: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x90acd4b117a0ebfb;

    // 0x18098fa7c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8559;

    // 0x18098fa90: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xc2;
    *(uint8_t*)0x7fff001fed4e = 0x2e;
    *(uint8_t*)0x7fff001fed4d = 0x1;
    *(uint8_t*)0x7fff001fed4c = 0xc9;
    *(uint8_t*)0x7fff001fed4b = 0xec;
    *(uint8_t*)0x7fff001fed4a = 0x6e;
    *(uint8_t*)0x7fff001fed49 = 0xa3;
    *(uint64_t*)0x7fff001fed48 = v8259;

    // 0x18098facb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x99f2eca155651f4e;

    // 0x18098fad5: mov dword ptr [rbp - 0x50], esi
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18098fb04: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x5f;
    *(uint8_t*)0x7fff001fed26 = 0x84;
    *(uint8_t*)0x7fff001fed25 = 0x6;
    *(uint8_t*)0x7fff001fed24 = 0xa3;
    *(uint8_t*)0x7fff001fed23 = 0xda;
    *(uint8_t*)0x7fff001fed22 = 0xbf;
    *(uint8_t*)0x7fff001fed21 = 0x4f;
    *(uint64_t*)0x7fff001fed20 = v8734;

    // 0x18098fb11: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8754;

    // 0x18098fb32: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8800;

    // 0x18098fb47: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc26fc80858074d92;

    // 0x18098fbab: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18098fbb3: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v6427;

    // 0x18098fbca: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8977;

    // 0x18098fbe1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xf0abe713e391d79f;

    // 0x18098fbea: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x18098fc26: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x46d6bf4d538f209e;

    // 0x18098fc2d: mov byte ptr [rbp - 4], r8b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18098fc71: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9fffe328af400cbe;

    // 0x18098fc79: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x18098fca8: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xe3;
    *(uint8_t*)0x7fff001fed46 = 0xd1;
    *(uint8_t*)0x7fff001fed45 = 0x4e;
    *(uint8_t*)0x7fff001fed44 = 0x7c;
    *(uint8_t*)0x7fff001fed43 = 0xd1;
    *(uint8_t*)0x7fff001fed42 = 0x54;
    *(uint8_t*)0x7fff001fed41 = 0x15;
    *(uint64_t*)0x7fff001fed40 = v9252;

    // 0x18098fcc7: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9298;

    // 0x18098fcd9: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa5a7512c80b7831c;

    // 0x18098fcdc: seta byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18098fce4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9334;

    // 0x18098fd65: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9482;

    // 0x18098fd7a: cmp r15, rcx
    *(bytes<0>*)<sym> = t600;

    // 0x18098fd81: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t601;
    *(uint8_t*)0x7fff001fee2e = t601;

    // 0x18098fdc0: cmp r11, rcx
    *(bytes<0>*)<sym> = t602;

    // 0x18098fdc6: mov r9d, edx
    *(bytes<0>*)<sym> = t603;

    // 0x18098fdc9: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t604;
    *(uint32_t*)0x7fff001fedec = t603;

    // 0x18098fdf8: mov edx, esi
    *(bytes<0>*)<sym> = t605;

    // 0x18098fe0e: cmp r15, rcx
    *(bytes<0>*)<sym> = t606;

    // 0x18098fe23: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9705;

    // 0x18098fe3c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9722;

    // 0x18098fe55: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9739;

    // 0x18098fe6e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9756;

    // 0x18098fe84: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9773;

    // 0x18098fec2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9830;

    // 0x18098fed0: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t607;
    *(uint8_t*)0x7fff001fee06 = t608;
    *(uint8_t*)0x7fff001fee05 = t609;
    *(uint8_t*)0x7fff001fee04 = t610;
    *(uint8_t*)0x7fff001fee03 = t611;
    *(uint8_t*)0x7fff001fee02 = t612;
    *(uint8_t*)0x7fff001fee01 = t613;
    *(uint64_t*)0x7fff001fee00 = v9854;

    // 0x18098ff21: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9962;

    // 0x18098ff38: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x32;
    *(uint8_t*)0x7fff001fedf6 = 0x7a;
    *(uint8_t*)0x7fff001fedf5 = 0x54;
    *(uint8_t*)0x7fff001fedf4 = 0x11;
    *(uint8_t*)0x7fff001fedf3 = 0x4d;
    *(uint8_t*)0x7fff001fedf2 = 0x19;
    *(uint8_t*)0x7fff001fedf1 = 0x7e;
    *(uint64_t*)0x7fff001fedf0 = v9994;

    // 0x18098ff81: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = 0x32;
    *(uint8_t*)0x7fff001fee46 = 0x7a;
    *(uint8_t*)0x7fff001fee45 = 0x54;
    *(uint8_t*)0x7fff001fee44 = 0x11;
    *(uint8_t*)0x7fff001fee43 = 0x4d;
    *(uint8_t*)0x7fff001fee42 = 0x19;
    *(uint8_t*)0x7fff001fee41 = 0x7e;
    *(uint64_t*)0x7fff001fee40 = v10002;

    // 0x18098ff85: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10078;

    // 0x18098ffe6: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t614;
    *(uint8_t*)0x7fff001fee7e = t615;
    *(uint8_t*)0x7fff001fee7d = t616;
    *(uint8_t*)0x7fff001fee7c = t617;
    *(uint8_t*)0x7fff001fee7b = t618;
    *(uint8_t*)0x7fff001fee7a = t619;
    *(uint8_t*)0x7fff001fee79 = t620;
    *(uint64_t*)0x7fff001fee78 = v10187;

    // 0x180990038: mov qword ptr [r12 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t621;
    *(uint8_t*)0x7fff001feebe = t622;
    *(uint8_t*)0x7fff001feebd = t623;
    *(uint8_t*)0x7fff001feebc = t624;
    *(uint8_t*)0x7fff001feebb = t625;
    *(uint8_t*)0x7fff001feeba = t626;
    *(uint8_t*)0x7fff001feeb9 = t627;
    *(uint64_t*)0x7fff001feeb8 = v10258;

    // 0x180990052: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v10293;

    // 0x1809900a5: mov qword ptr [r12 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v10397;

    // 0x1809900f7: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t628;
    *(uint8_t*)0x7fff001fef0e = t629;
    *(uint8_t*)0x7fff001fef0d = t630;
    *(uint8_t*)0x7fff001fef0c = t631;
    *(uint8_t*)0x7fff001fef0b = t632;
    *(uint8_t*)0x7fff001fef0a = t633;
    *(uint8_t*)0x7fff001fef09 = t634;
    *(uint64_t*)0x7fff001fef08 = v10466;

    // 0x180990117: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10501;

    // 0x180990137: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v10536;

    // 0x180990154: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v10571;

    // 0x18099019a: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v10614;

    // 0x1809901af: mov r9d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t603;

    // 0x180990210: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10806;

    // 0x180990218: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v10814;

    // 0x1809902fb: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11080;

    // 0x180990389: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v11241;

    // 0x18099043a: mov qword ptr [r12 + 0x1a0], r8
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint64_t*)0x7fff001fefe0 = v11440;

    // 0x1809904a7: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0xb3;
    *(uint64_t*)0x7fff001fefe8 = v11571;

    // 0x1809904d0: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0xff;
    *(uint8_t*)0x7fff001feff6 = 0xc6;
    *(uint8_t*)0x7fff001feff5 = 0x4c;
    *(uint8_t*)0x7fff001feff4 = 0x61;
    *(uint8_t*)0x7fff001feff3 = 0x1;
    *(uint8_t*)0x7fff001feff2 = 0xb;
    *(uint8_t*)0x7fff001feff1 = 0x74;
    *(uint64_t*)0x7fff001feff0 = v11614;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v11805;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint128_t*)0x7fff001ff358 = 0x0;
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint8_t*)0x7fff001ff350 = 0x0;
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint128_t*)0x7fff001ff348 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t635;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff347 = v6617;
    *(uint8_t*)0x7fff001ff346 = v6618;
    *(uint8_t*)0x7fff001ff345 = v6619;
    *(uint8_t*)0x7fff001ff344 = v6620;
    *(uint8_t*)0x7fff001ff343 = v6621;
    *(uint8_t*)0x7fff001ff342 = v6622;
    *(uint8_t*)0x7fff001ff341 = v6623;
    *(uint8_t*)0x7fff001ff33f = v11089;
    *(uint8_t*)0x7fff001ff33e = v11090;
    *(uint8_t*)0x7fff001ff33d = v11091;
    *(uint8_t*)0x7fff001ff33c = v11092;
    *(uint8_t*)0x7fff001ff33b = v11093;
    *(uint8_t*)0x7fff001ff33a = v11094;
    *(uint8_t*)0x7fff001ff339 = v11095;
    *(uint128_t*)0x7fff001ff338 = v11891;
    *(uint8_t*)0x7fff001ff337 = 0x0;
    *(uint8_t*)0x7fff001ff336 = 0x0;
    *(uint8_t*)0x7fff001ff335 = 0x0;
    *(uint8_t*)0x7fff001ff334 = 0x0;
    *(uint8_t*)0x7fff001ff333 = 0x0;
    *(uint8_t*)0x7fff001ff332 = 0x0;
    *(uint8_t*)0x7fff001ff331 = 0x0;
    *(uint8_t*)0x7fff001ff330 = 0x0;
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint128_t*)0x7fff001ff328 = 0x0;
    *(uint8_t*)0x7fff001ff327 = 0x0;
    *(uint8_t*)0x7fff001ff326 = 0x0;
    *(uint8_t*)0x7fff001ff325 = 0x0;
    *(uint8_t*)0x7fff001ff324 = 0x0;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x0;
    *(uint8_t*)0x7fff001ff321 = 0x0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint8_t*)0x7fff001ff310 = 0x0;
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint128_t*)0x7fff001ff308 = 0x0;
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint8_t*)0x7fff001ff300 = 0x0;
    *(uint8_t*)0x7fff001ff2ff = 0x0;
    *(uint8_t*)0x7fff001ff2fe = 0x0;
    *(uint8_t*)0x7fff001ff2fd = 0x0;
    *(uint8_t*)0x7fff001ff2fc = 0x0;
    *(uint8_t*)0x7fff001ff2fb = 0x0;
    *(uint8_t*)0x7fff001ff2fa = 0x0;
    *(uint8_t*)0x7fff001ff2f9 = 0x0;
    *(uint128_t*)0x7fff001ff2f8 = 0x0;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint8_t*)0x7fff001ff2d0 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint8_t*)0x7fff001ff2c0 = 0x0;
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t636;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff297 = v10475;
    *(uint8_t*)0x7fff001ff296 = v10476;
    *(uint8_t*)0x7fff001ff295 = v10477;
    *(uint8_t*)0x7fff001ff294 = v10478;
    *(uint8_t*)0x7fff001ff293 = v10479;
    *(uint8_t*)0x7fff001ff292 = v10480;
    *(uint8_t*)0x7fff001ff291 = v10481;
    *(uint8_t*)0x7fff001ff28f = v2401;
    *(uint8_t*)0x7fff001ff28e = v2402;
    *(uint8_t*)0x7fff001ff28d = v2403;
    *(uint8_t*)0x7fff001ff28c = v2404;
    *(uint8_t*)0x7fff001ff28b = v2405;
    *(uint8_t*)0x7fff001ff28a = v2406;
    *(uint8_t*)0x7fff001ff289 = v2407;
    *(uint128_t*)0x7fff001ff288 = v12222;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t637;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff257 = v6417;
    *(uint8_t*)0x7fff001ff256 = v6418;
    *(uint8_t*)0x7fff001ff255 = v6419;
    *(uint8_t*)0x7fff001ff254 = v6420;
    *(uint8_t*)0x7fff001ff253 = v6421;
    *(uint8_t*)0x7fff001ff252 = v6422;
    *(uint8_t*)0x7fff001ff251 = v6423;
    *(uint8_t*)0x7fff001ff24f = v6382;
    *(uint8_t*)0x7fff001ff24e = v6383;
    *(uint8_t*)0x7fff001ff24d = v6384;
    *(uint8_t*)0x7fff001ff24c = v6385;
    *(uint8_t*)0x7fff001ff24b = v6386;
    *(uint8_t*)0x7fff001ff24a = v6387;
    *(uint8_t*)0x7fff001ff249 = v6388;
    *(uint128_t*)0x7fff001ff248 = v12343;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t638;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff247 = v10267;
    *(uint8_t*)0x7fff001ff246 = v10268;
    *(uint8_t*)0x7fff001ff245 = v10269;
    *(uint8_t*)0x7fff001ff244 = v10270;
    *(uint8_t*)0x7fff001ff243 = v10271;
    *(uint8_t*)0x7fff001ff242 = v10272;
    *(uint8_t*)0x7fff001ff241 = v10273;
    *(uint8_t*)0x7fff001ff23f = v2275;
    *(uint8_t*)0x7fff001ff23e = v2276;
    *(uint8_t*)0x7fff001ff23d = v2277;
    *(uint8_t*)0x7fff001ff23c = v2278;
    *(uint8_t*)0x7fff001ff23b = v2279;
    *(uint8_t*)0x7fff001ff23a = v2280;
    *(uint8_t*)0x7fff001ff239 = v2281;
    *(uint128_t*)0x7fff001ff238 = v12374;
    *(uint8_t*)0x7fff001ff237 = 0x0;
    *(uint8_t*)0x7fff001ff236 = 0x0;
    *(uint8_t*)0x7fff001ff235 = 0x0;
    *(uint8_t*)0x7fff001ff234 = 0x0;
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint8_t*)0x7fff001ff230 = 0x0;
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint128_t*)0x7fff001ff228 = 0x0;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x1;
    *(uint8_t*)0x7fff001ff21b = 0x7f;
    *(uint8_t*)0x7fff001ff21a = 0xff;
    *(uint8_t*)0x7fff001ff219 = 0xb6;
    *(uint128_t*)0x7fff001ff218 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint8_t*)0x7fff001ff210 = 0x0;
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint128_t*)0x7fff001ff208 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t639;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff207 = v10196;
    *(uint8_t*)0x7fff001ff206 = v10197;
    *(uint8_t*)0x7fff001ff205 = v10198;
    *(uint8_t*)0x7fff001ff204 = v10199;
    *(uint8_t*)0x7fff001ff203 = v10200;
    *(uint8_t*)0x7fff001ff202 = v10201;
    *(uint8_t*)0x7fff001ff201 = v10202;
    *(uint8_t*)0x7fff001ff1ff = v2146;
    *(uint8_t*)0x7fff001ff1fe = v2147;
    *(uint8_t*)0x7fff001ff1fd = v2148;
    *(uint8_t*)0x7fff001ff1fc = v2149;
    *(uint8_t*)0x7fff001ff1fb = v2150;
    *(uint8_t*)0x7fff001ff1fa = v2151;
    *(uint8_t*)0x7fff001ff1f9 = v2152;
    *(uint128_t*)0x7fff001ff1f8 = v12495;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x2;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x327a54114d197e71;

    // 0x180a9c540: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff1c8 = v12640;

    // 0x180a9c54e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001ff368 = v12659;

    // 0x180a9c563: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001ff370 = v12674;

    // 0x1815cf1a8: push rbp
    *(uint8_t*)0x7fff001ff1b7 = t640;
    *(uint8_t*)0x7fff001ff1b6 = t641;
    *(uint8_t*)0x7fff001ff1b5 = t642;
    *(uint8_t*)0x7fff001ff1b4 = t643;
    *(uint8_t*)0x7fff001ff1b3 = t644;
    *(uint8_t*)0x7fff001ff1b2 = t645;
    *(uint8_t*)0x7fff001ff1b1 = t646;
    *(uint64_t*)0x7fff001ff1b0 = v11801;

    // 0x1815cf2e9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2eb2c86c34354800;

    // 0x1815cf302: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe4ee81181be0f847;

    // 0x1815cf316: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe4ee81181be0f848;

    // 0x1815cf323: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001ff130 = v13133;

    // 0x1815cf3a7: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001ff0c0 = v13276;

    // 0x1815cf3e8: mov qword ptr [rsp + 0x68], r8
    *(uint64_t*)0x7fff001ff118 = v13356;

    // 0x1815cf405: mov qword ptr [rsp + 0x70], r14
    *(uint64_t*)0x7fff001ff120 = v12775;

    // 0x1815cf43b: mov qword ptr [rsp + 0x60], r8
    *(uint64_t*)0x7fff001ff110 = v13470;

    // 0x1815cf471: mov qword ptr [rsp + 0x88], r10
    *(uint64_t*)0x7fff001ff138 = v13534;

    // 0x1815cf48b: mov qword ptr [rsp + 0x78], r11
    *(uint64_t*)0x7fff001ff128 = v13565;

    // 0x1815cf4b4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc0a166a1e267c9c8;

    // 0x1815cf561: mov qword ptr [rsp + 0x28], r13
    *(uint64_t*)0x7fff001ff0d8 = v13131;

    // 0x1815cf57d: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint64_t*)0x7fff001ff148 = v13850;

    // 0x1815cf5d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x87dbece11da5f63;

    // 0x1815cf603: mov qword ptr [rsp + 0xa0], r9
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint64_t*)0x7fff001ff150 = v14004;

    // 0x1815cf615: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001ff1af = 0x87;
    *(uint8_t*)0x7fff001ff1ae = 0xde;
    *(uint8_t*)0x7fff001ff1ad = 0x9;
    *(uint8_t*)0x7fff001ff1ac = 0xb5;
    *(uint8_t*)0x7fff001ff1ab = 0xfc;
    *(uint8_t*)0x7fff001ff1aa = 0xfa;
    *(uint8_t*)0x7fff001ff1a9 = 0x32;
    *(uint64_t*)0x7fff001ff1a8 = v14033;

    // 0x1815cf629: mov qword ptr [rsp + 0x58], r14
    *(uint64_t*)0x7fff001ff108 = v13867;

    // 0x1815cf642: mov qword ptr [rsp + 0x40], rax
    *(uint64_t*)0x7fff001ff0f0 = v14092;

    // 0x1815cf653: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x55bb24745ffc5766;

    // 0x1815cf65c: mov dword ptr [rsp + 0x18], eax
    *(uint32_t*)0x7fff001ff0c8 = 0x0;

    // 0x1815cf6d7: mov qword ptr [rsp + 0x48], rax
    *(uint8_t*)0x7fff001ff0ff = t647;
    *(uint8_t*)0x7fff001ff0fe = t648;
    *(uint8_t*)0x7fff001ff0fd = t649;
    *(uint8_t*)0x7fff001ff0fc = t650;
    *(uint8_t*)0x7fff001ff0fb = t651;
    *(uint8_t*)0x7fff001ff0fa = t652;
    *(uint8_t*)0x7fff001ff0f9 = t653;
    *(uint64_t*)0x7fff001ff0f8 = v14137;

    // 0x1815cf75b: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint64_t*)0x7fff001ff0d0 = v14420;

    // 0x1815cf780: mov qword ptr [rsp + 0x90], rcx
    *(uint8_t*)0x7fff001ff147 = t654;
    *(uint8_t*)0x7fff001ff146 = t655;
    *(uint8_t*)0x7fff001ff145 = t656;
    *(uint8_t*)0x7fff001ff144 = t657;
    *(uint8_t*)0x7fff001ff143 = t658;
    *(uint8_t*)0x7fff001ff142 = t659;
    *(uint8_t*)0x7fff001ff141 = t660;
    *(uint64_t*)0x7fff001ff140 = v14462;

    // 0x1815cf7c0: cmp rbp, r14
    *(bytes<0>*)<sym> = t661;

    // 0x1815cf7c6: mov qword ptr [rsp], rax
    *(uint64_t*)0x7fff001ff0b0 = v14531;

    // 0x1815cf7d0: cmp r11, rbp
    *(bytes<0>*)<sym> = t662;

    // 0x1815cf7d7: cmp r11, 1
    *(bytes<0>*)<sym> = t663;

    // 0x1815cf7db: lea esi, [r12 + rax]
    *(bytes<0>*)<sym> = t664;

    // 0x1815cf7df: adc esi, -1
    *(bytes<0>*)<sym> = t665;

    // 0x1815cf7f5: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001ff0ef = t666;
    *(uint8_t*)0x7fff001ff0ee = t667;
    *(uint8_t*)0x7fff001ff0ed = t668;
    *(uint8_t*)0x7fff001ff0ec = t669;
    *(uint8_t*)0x7fff001ff0eb = t670;
    *(uint8_t*)0x7fff001ff0ea = t671;
    *(uint8_t*)0x7fff001ff0e9 = t672;
    *(uint64_t*)0x7fff001ff0e8 = v14600;

    // 0x1815cf7fa: mov ecx, ebp
    *(bytes<0>*)<sym> = t673;

    // 0x1815cf7fc: not ecx
    *(bytes<0>*)<sym> = t674;

    // 0x1815cf7fe: cmp rcx, rdx
    *(bytes<0>*)<sym> = t675;

    // 0x1815cf801: adc esi, 0
    *(bytes<0>*)<sym> = t676;

    // 0x1815cf806: cmp rdx, r14
    *(bytes<0>*)<sym> = t677;

    // 0x1815cf80c: mov dword ptr [rsp + 0x50], eax
    *(uint32_t*)0x7fff001ff100 = t678;

    // 0x1815cf817: add ebx, r12d
    *(bytes<0>*)<sym> = t679;

    // 0x1815cf81a: sub esi, eax
    *(bytes<0>*)<sym> = t680;

    // 0x1815cf81e: shr ebp, 0x1f
    *(bytes<0>*)<sym> = t681;

    // 0x1815cf828: shr r12d, 0x1d
    *(bytes<0>*)<sym> = t682;

    // 0x1815cf82c: and r12d, 1
    *(bytes<0>*)<sym> = t683;

    // 0x1815cf93b: movzx eax, r12b
    *(bytes<0>*)<sym> = t684;
    *(bytes<0>*)<sym> = t685;

    // 0x1815cf95c: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001ff0cf = 0xd2;
    *(uint8_t*)0x7fff001ff0ce = 0x1b;
    *(uint8_t*)0x7fff001ff0cd = 0x80;
    *(uint8_t*)0x7fff001ff0cc = 0x27;
    *(uint8_t*)0x7fff001ff0cb = 0x86;
    *(uint8_t*)0x7fff001ff0ca = 0x49;
    *(uint8_t*)0x7fff001ff0c9 = 0x36;
    *(uint64_t*)0x7fff001ff0c8 = v15100;

    // 0x1815cf985: mov qword ptr [rsp + 0xe8], rdx
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint64_t*)0x7fff001ff198 = v15078;

    // 0x1815cf993: mov qword ptr [rsp + 0x58], rcx
    *(uint8_t*)0x7fff001ff10f = 0xa9;
    *(uint8_t*)0x7fff001ff10e = 0x50;
    *(uint8_t*)0x7fff001ff10d = 0xf4;
    *(uint8_t*)0x7fff001ff10c = 0x54;
    *(uint8_t*)0x7fff001ff10b = 0xea;
    *(uint8_t*)0x7fff001ff10a = 0x3f;
    *(uint8_t*)0x7fff001ff109 = 0x6d;
    *(uint64_t*)0x7fff001ff108 = v15172;

    // 0x1815cf9da: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v15253;

    // 0x1815cf9ea: mov qword ptr [rsp + 0x60], rax
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v15275;

    // 0x1815cfa16: mov qword ptr [rsp + 0xe0], r11
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x7f;
    *(uint8_t*)0x7fff001ff194 = 0xff;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x1f;
    *(uint8_t*)0x7fff001ff191 = 0xf1;
    *(uint64_t*)0x7fff001ff190 = v15098;

    // 0x1815cfa22: mov qword ptr [rsp + 0x68], rsi
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x1;
    *(uint8_t*)0x7fff001ff11b = 0x7f;
    *(uint8_t*)0x7fff001ff11a = 0xff;
    *(uint8_t*)0x7fff001ff119 = 0xb6;
    *(uint64_t*)0x7fff001ff118 = v15333;

    // 0x1815cfa35: mov qword ptr [rsp + 0xf0], rsi
    *(uint8_t*)0x7fff001ff1a7 = t686;
    *(uint8_t*)0x7fff001ff1a6 = t687;
    *(uint8_t*)0x7fff001ff1a5 = t688;
    *(uint8_t*)0x7fff001ff1a4 = t689;
    *(uint8_t*)0x7fff001ff1a3 = t690;
    *(uint8_t*)0x7fff001ff1a2 = t691;
    *(uint8_t*)0x7fff001ff1a1 = t692;
    *(uint64_t*)0x7fff001ff1a0 = v15348;

    // 0x1815cfa44: mov qword ptr [rsp + 0x48], rsi
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v15361;

    // 0x1815cfa50: mov qword ptr [rsp + 0xa8], r11
    *(uint8_t*)0x7fff001ff15f = t693;
    *(uint8_t*)0x7fff001ff15e = t694;
    *(uint8_t*)0x7fff001ff15d = t695;
    *(uint8_t*)0x7fff001ff15c = t696;
    *(uint8_t*)0x7fff001ff15b = t697;
    *(uint8_t*)0x7fff001ff15a = t698;
    *(uint8_t*)0x7fff001ff159 = t699;
    *(uint64_t*)0x7fff001ff158 = v15374;

    // 0x1815cfa5f: mov qword ptr [rsp + 0x10], rsi
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint64_t*)0x7fff001ff0c0 = v15387;

    // 0x1815cfa6b: mov qword ptr [rsp + 0xb0], r12
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint64_t*)0x7fff001ff160 = v15400;

    // 0x1815cfa73: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001ff1cf = 0xa9;
    *(uint8_t*)0x7fff001ff1ce = 0x50;
    *(uint8_t*)0x7fff001ff1cd = 0xf4;
    *(uint8_t*)0x7fff001ff1cc = 0x54;
    *(uint8_t*)0x7fff001ff1cb = 0xea;
    *(uint8_t*)0x7fff001ff1ca = 0x3f;
    *(uint8_t*)0x7fff001ff1c9 = 0x6d;
    *(uint64_t*)0x7fff001ff1c8 = v15180;

    // 0x1815cfa76: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001ff207 = t700;
    *(uint8_t*)0x7fff001ff206 = t701;
    *(uint8_t*)0x7fff001ff205 = t702;
    *(uint8_t*)0x7fff001ff204 = t703;
    *(uint8_t*)0x7fff001ff203 = t704;
    *(uint8_t*)0x7fff001ff202 = t705;
    *(uint8_t*)0x7fff001ff201 = t706;
    *(uint64_t*)0x7fff001ff200 = v15316;

    // 0x1815cfa95: mov qword ptr [rsp + 0xd8], rax
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint64_t*)0x7fff001ff188 = v15443;

    // 0x1815cfaaf: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v15466;

    // 0x1815cfad6: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001ff0e7 = t707;
    *(uint8_t*)0x7fff001ff0e6 = t708;
    *(uint8_t*)0x7fff001ff0e5 = t709;
    *(uint8_t*)0x7fff001ff0e4 = t710;
    *(uint8_t*)0x7fff001ff0e3 = t711;
    *(uint8_t*)0x7fff001ff0e2 = t712;
    *(uint8_t*)0x7fff001ff0e1 = t713;
    *(uint64_t*)0x7fff001ff0e0 = v15495;

    // 0x1815cfade: mov qword ptr [rsp + 0xc8], rdi
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint64_t*)0x7fff001ff178 = v15346;

    // 0x1815cfaed: mov qword ptr [rsp + 0xc0], rax
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint64_t*)0x7fff001ff170 = v15527;

    // 0x1815cfb14: mov qword ptr [rsp + 0xb8], rdx
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint64_t*)0x7fff001ff168 = v15556;

    // 0x1815cfba4: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v15697;

    // 0x1815cfbac: mov qword ptr [rsp + 8], r10
    *(uint64_t*)0x7fff001ff0b8 = v15710;

    // 0x1815cfbc5: add ebx, dword ptr [rsp]
    *(bytes<0>*)<sym> = t714;

    // 0x1815cfbc8: sub ebx, dword ptr [rsp + 0x50]
    *(bytes<0>*)<sym> = t715;

    // 0x1815cfc27: mov qword ptr [rsp + 0x50], rsi
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint64_t*)0x7fff001ff100 = v15838;

    // 0x1815cfc3f: mov qword ptr [rsp + 0x70], rdx
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v15867;

    // 0x1815cfc5c: mov qword ptr [rsp], rdx
    *(uint64_t*)0x7fff001ff0b0 = v15902;

    // 0x1815cfc7f: mov qword ptr [rsp + 0x88], r13
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v15951;

    // 0x1815cfcac: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v15993;

    // 0x1815cfccb: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint64_t*)0x7fff001ff128 = v16028;

    // 0x1815cfce9: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v16063;

    // 0x1815cfd24: mov qword ptr [rsp + 8], rax
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v16112;

    // 0x1815cfd56: mov qword ptr [rsp + 0x30], r12
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v16199;

    // 0x1815cfd89: mov qword ptr [rsp], rdi
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v16250;

    // 0x1815cfd8d: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001ff247 = t716;
    *(uint8_t*)0x7fff001ff246 = t717;
    *(uint8_t*)0x7fff001ff245 = t718;
    *(uint8_t*)0x7fff001ff244 = t719;
    *(uint8_t*)0x7fff001ff243 = t720;
    *(uint8_t*)0x7fff001ff242 = t721;
    *(uint8_t*)0x7fff001ff241 = t722;
    *(uint64_t*)0x7fff001ff240 = v16246;

    // 0x1815cfdaf: mov qword ptr [rcx + 0x80], r9
    *(uint8_t*)0x7fff001ff24f = t723;
    *(uint8_t*)0x7fff001ff24e = t724;
    *(uint8_t*)0x7fff001ff24d = t725;
    *(uint8_t*)0x7fff001ff24c = t726;
    *(uint8_t*)0x7fff001ff24b = t727;
    *(uint8_t*)0x7fff001ff24a = t728;
    *(uint8_t*)0x7fff001ff249 = t729;
    *(uint64_t*)0x7fff001ff248 = v16290;

    // 0x1815cfdd7: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint64_t*)0x7fff001ff250 = v16325;

    // 0x1815cfe36: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001ff297 = t730;
    *(uint8_t*)0x7fff001ff296 = t731;
    *(uint8_t*)0x7fff001ff295 = t732;
    *(uint8_t*)0x7fff001ff294 = t733;
    *(uint8_t*)0x7fff001ff293 = t734;
    *(uint8_t*)0x7fff001ff292 = t735;
    *(uint8_t*)0x7fff001ff291 = t736;
    *(uint64_t*)0x7fff001ff290 = v16400;

    // 0x1815cfe58: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint64_t*)0x7fff001ff2e8 = v16431;

    // 0x1815cfe73: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint64_t*)0x7fff001ff338 = v16476;

    // 0x1815cfe9b: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint64_t*)0x7fff001ff340 = v16525;

    // 0x1815cfeb3: mov qword ptr [r12 + 0x190], rbx
    *(uint8_t*)0x7fff001ff35f = 0x0;
    *(uint8_t*)0x7fff001ff35e = 0x0;
    *(uint8_t*)0x7fff001ff35d = 0x0;
    *(uint8_t*)0x7fff001ff35c = 0x0;
    *(uint8_t*)0x7fff001ff35b = 0x0;
    *(uint8_t*)0x7fff001ff35a = 0x0;
    *(uint8_t*)0x7fff001ff359 = 0x0;
    *(uint64_t*)0x7fff001ff358 = v16556;

    // 0x1815cfedd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff367 = 0xbb;
    *(uint8_t*)0x7fff001ff366 = 0x12;
    *(uint8_t*)0x7fff001ff365 = 0xa0;
    *(uint8_t*)0x7fff001ff364 = 0xc1;
    *(uint8_t*)0x7fff001ff363 = 0xd2;
    *(uint8_t*)0x7fff001ff362 = 0x2d;
    *(uint8_t*)0x7fff001ff361 = 0x7b;
    *(uint64_t*)0x7fff001ff360 = v16595;

    // 0x1815cff59: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001ff36f = 0xd4;
    *(uint8_t*)0x7fff001ff36e = 0xc7;
    *(uint8_t*)0x7fff001ff36d = 0xbf;
    *(uint8_t*)0x7fff001ff36c = 0x84;
    *(uint8_t*)0x7fff001ff36b = 0x5;
    *(uint8_t*)0x7fff001ff36a = 0xc7;
    *(uint8_t*)0x7fff001ff369 = 0x8e;
    *(uint64_t*)0x7fff001ff368 = v16712;

    // 0x1815cff96: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001ff377 = 0x20;
    *(uint8_t*)0x7fff001ff376 = 0xbb;
    *(uint8_t*)0x7fff001ff375 = 0xeb;
    *(uint8_t*)0x7fff001ff374 = 0x7c;
    *(uint8_t*)0x7fff001ff373 = 0x51;
    *(uint8_t*)0x7fff001ff372 = 0xff;
    *(uint8_t*)0x7fff001ff371 = 0xa4;
    *(uint64_t*)0x7fff001ff370 = v16777;

    // 0x1815cffb2: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001ff37f = 0x11;
    *(uint8_t*)0x7fff001ff37e = 0x6b;
    *(uint8_t*)0x7fff001ff37d = 0x9f;
    *(uint8_t*)0x7fff001ff37c = 0x2;
    *(uint8_t*)0x7fff001ff37b = 0x5e;
    *(uint8_t*)0x7fff001ff37a = 0x81;
    *(uint8_t*)0x7fff001ff379 = 0xff;
    *(uint64_t*)0x7fff001ff378 = v16810;

    // 0x1803f861f: call 0x180390039
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x1;
    *(uint8_t*)0x7fff001ff1c3 = 0x80;
    *(uint8_t*)0x7fff001ff1c2 = 0x3f;
    *(uint8_t*)0x7fff001ff1c1 = 0x86;
    *(uint64_t*)0x7fff001ff1c0 = 0x1803f8624;
```
