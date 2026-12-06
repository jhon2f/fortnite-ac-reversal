# Devirtualized pseudocode — chain driver_14041e32a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041e32a` |
| seed | `0x78e04a7b95ffad6f` |
| insns_emulated | `4000` |
| expected_insns | `7693` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140bd120e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3621 |
| raw mem_writes | 2763 |
| stmts after lifting | 6384 |
| constant-only writes before fold | 3880 |
| constant-only writes after fold  | 3880 |
| byte-stores coalesced | 283 |
| stmts killed by DCE | 2931 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.14 |

## Final register state (meta.final_regs)

```
   rax = 0xe486000
   rcx = 0xda2
   rdx = 0xee73ad96
   r12 = 0x7fff001fecc8
   r13 = 0x124ad
   rsp = 0x7fff001feb88
   rip = 0x140bd1210
```

## CSE common sub-expressions

```
    t1 = (v2874 - v2818)
    t2 = (v2884 - v2831)
    t3 = (v2899 + v2907)
    t4 = (v2934 + v2818)
    t5 = (v2936 + v2831)
    t6 = (v3321 - v2818)
    t7 = (v3342 - v3314)
    t8 = (v3344 + v3354)
    t9 = (v3472 - v3352)
   t10 = (v3485 + v3354)
   t11 = (v3529 - v3525)
   t12 = (v3543 + v2818)
   t13 = (v3545 + v3352)
   t14 = (v3525 + v3566)
   t15 = (v3617 + v3990)
   t16 = (v4022 - v3597)
   t17 = (v3597 + v3553)
   t18 = (v3597 + v4007)
   t19 = (v4045 - v4065)
   t20 = (v4081 + v4073)
   t21 = (v4093 - v4007)
   t22 = (v4095 + v4103)
   t23 = (v4132 + v4052)
   t24 = (v4134 + v4007)
   t25 = concat(extract<63:8>(v4142), 0x1)
   t26 = concat(extract<63:8>(v4142), 0x0)
   t27 = concat(extract<63:8>(v4142), 0xc)
   t28 = (v5935 - v5931)
   t29 = (v5937 + v5945)
   t30 = (v5931 + v4052)
   t31 = (v5981 - v5979)
   t32 = (v5991 + v6001)
   t33 = (v6005 - v4007)
   t34 = (v6025 - v6021)
   t35 = (v6021 + v4142)
   t36 = (v6205 - v6201)
   t37 = (v6215 + v6201)
   t38 = (v6191 - v6201)
   t39 = (v6233 + v6225)
   t40 = (v6345 - v2824)
   t41 = (v6347 + v6355)
   t42 = (v6369 - v6365)
   t43 = (v6365 + v2944)
   t44 = (v6343 + v6404)
   t45 = (v6404 + v2876)
   t46 = (v6395 + v5979)
   t47 = (v6424 - v6420)
   t48 = (v6432 + v6420)
   t49 = (v8365 ^ v8361)
   t50 = (v8367 * v8361)
   t51 = (v8378 >> 0x3c)
   t52 = (v8387 >> 0x20)
   t53 = (v8389 >> (zext<64>(extract<7:0>(v8380)) & 0x3f))
   t54 = (v8396 ^ v8374)
   t55 = (v8412 ^ v8410)
   t56 = (v8414 * v8410)
   t57 = (v8425 >> 0x3c)
   t58 = (v8434 >> 0x20)
   t59 = (v8436 >> (zext<64>(extract<7:0>(v8427)) & 0x3f))
   t60 = (v8403 * v8361)
   t61 = (v8443 ^ v8421)
   t62 = (v8454 * v8410)
   t63 = (v8450 ^ v8461)
   t64 = concat(0x0, ((v8533 == 1) ? 0x1 : 0x0))
   t65 = (v8539 ^ v8537)
   t66 = (v8541 * v8537)
   t67 = (v8552 >> 0x3c)
   t68 = (v8561 >> 0x20)
   t69 = (v8563 >> (zext<64>(extract<7:0>(v8554)) & 0x3f))
   t70 = (v8570 ^ v8548)
   t71 = (v8584 * v8537)
   t72 = (v8591 ^ v8461)
   t73 = concat(0x0, ((v8617 == 1) ? 0x1 : 0x0))
   t74 = (v8623 ^ v8621)
   t75 = (v8625 * v8621)
   t76 = (v8636 >> 0x3c)
   t77 = (v8645 >> 0x20)
   t78 = (v8647 >> (zext<64>(extract<7:0>(v8638)) & 0x3f))
   t79 = (v8654 ^ v8632)
   t80 = (v8661 * v8621)
   t81 = (v8668 ^ v8461)
   t82 = concat(0x0, ((v8687 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v8693)
   t84 = (v8363 ^ v8703)
   t85 = (v8705 * v8703)
   t86 = (v8716 >> 0x3c)
   t87 = (v8725 >> 0x20)
   t88 = (v8727 >> (zext<64>(extract<7:0>(v8718)) & 0x3f))
   t89 = (v8734 ^ v8712)
   t90 = (v8748 * v8703)
   t91 = (v8755 ^ v8461)
   t92 = (v8759 + v8123)
   t93 = (v8774 - v8255)
   t94 = (v8782 - v8316)
   t95 = (v8806 + v8798)
   t96 = (v8903 & v8899)
   t97 = (v8912 | v8905)
   t98 = (v8923 * v8921)
   t99 = (v8971 * v8967)
  t100 = (v8973 + v8925)
  t101 = (v9002 | v8905)
  t102 = (v9011 * v8914)
  t103 = (v9017 * v8967)
  t104 = (v9019 + v9013)
  t105 = (v9031 * v9004)
  t106 = (v9039 * v8921)
  t107 = (v9041 + v9023)
  t108 = (v9037 * v9053)
  t109 = (v9055 + v9023)
  t110 = (v9033 + v9023)
  t111 = (v8921 * v8901)
  t112 = (v9075 + v9023)
  t113 = (v9087 * v8901)
  t114 = (v9089 + v9023)
  t115 = (v9053 * v8901)
  t116 = (v9101 + v9023)
  t117 = (v9023 + v8901)
  t118 = (v9249 - v9283)
  t119 = (v9257 - v9283)
  t120 = (v9265 - v9283)
  t121 = (v9273 + v9283)
  t122 = (v9295 - v9321)
  t123 = (v9303 - v9321)
  t124 = (v9311 + v9321)
  t125 = (v9497 * v9499)
  t126 = (v9505 * v9499)
  t127 = (v9501 + v9479)
  t128 = (v9507 + v9479)
  t129 = (v9603 - v9619)
  t130 = (v9611 - v9619)
  t131 = (v9748 * v9750)
  t132 = concat(extract<63:8>(v9750), 0x1)
  t133 = (v10102 & v10100)
  t134 = (v10111 | v10104)
  t135 = (v10113 * v9824)
  t136 = (v9824 * v10100)
  t137 = (v10502 * v10100)
  t138 = (v10256 * v10100)
  t139 = -(v10434)
  t140 = (v10622 - v10434)
  t141 = (v10630 - v10434)
  t142 = (v10638 - v10434)
  t143 = (v10438 + v10680)
  t144 = (v10654 - v10680)
  t145 = (v10662 - v10680)
  t146 = (v10670 - v10680)
  t147 = (v10684 + v10718)
  t148 = (v10700 - v10718)
  t149 = (v10708 - v10718)
  t150 = (v10876 * v10878)
  t151 = (v11312 * v11394)
  t152 = (v11396 + v11338)
  t153 = (v11408 * v11394)
  t154 = (v11410 + v11338)
  t155 = (v11372 * v11394)
  t156 = (v11422 + v11338)
  t157 = (v11338 + v11394)
  t158 = (v11566 - v11600)
  t159 = (v11574 - v11600)
  t160 = (v11582 - v11600)
  t161 = (v11590 + v11600)
  t162 = (v11612 - v11636)
  t163 = (v11620 - v11636)
  t164 = (v11628 + v11636)
  t165 = (v12241 - v12237)
  t166 = (v12245 - v12200)
  t167 = (v12261 + v12253)
  t168 = (v12200 + v12237)
  t169 = (v12343 & v12319)
  t170 = (v12352 >> 0x25)
  t171 = zext<?>(v12383)
  t172 = concat(0x0, (((~(v12401) & ~(v12405)) == 1) ? 0x1 : 0x0))
  t173 = (v12543 + 0x18)
  t174 = (v12545 & v12319)
  t175 = zext<?>(v12581)
  t176 = (v12564 - v12237)
  t177 = (v12601 - v12306)
  t178 = (v12617 + v12609)
  t179 = (v12582 << 0x25)
  t180 = (v12619 + v12627)
  t181 = (v12306 + v12237)
  t182 = (v12666 + 0x20)
  t183 = (v12674 & v12319)
  t184 = zext<?>(v12699)
  t185 = (v12700 << 0x25)
  t186 = (v12708 | v12684)
  t187 = (v12722 - v12715)
  t188 = (v12715 - v12243)
  t189 = (v12760 * v12513)
  t190 = (v12779 >> 0x25)
  t191 = zext<?>(v12788)
  t192 = (v12797 & v12682)
  t193 = (v12806 & v12682)
  t194 = zext<?>(v12853)
  t195 = zext<?>(v12861)
  t196 = (v12878 * v12762)
  t197 = (v12885 >> 0x3f)
  t198 = zext<?>(v12907)
  t199 = concat(extract<63:8>(v12908), extract<7:0>(v12889))
  t200 = concat(0x0, extract<7:0>(v12861))
  t201 = concat(0x0, (extract<7:0>(v12861) & extract<7:0>(v12889)))
  t202 = concat(0x0, ((extract<7:0>(v12861) & extract<7:0>(v12889)) ^ extract<7:0>(v12861)))
  t203 = (v12849 << 0x25)
  t204 = (v12940 | v12819)
  t205 = (v12967 ^ v12965)
  t206 = (v12969 * v12965)
  t207 = (v12980 >> 0x3c)
  t208 = (v12989 >> 0x20)
  t209 = (v12991 >> (zext<64>(extract<7:0>(v12982)) & 0x3f))
  t210 = (v12998 ^ v12976)
  t211 = (v13014 ^ v13012)
  t212 = (v13016 * v13012)
  t213 = (v13027 >> 0x3c)
  t214 = (v13036 >> 0x20)
  t215 = (v13038 >> (zext<64>(extract<7:0>(v13029)) & 0x3f))
  t216 = (v13005 * v12965)
  t217 = (v13045 ^ v13023)
  t218 = (v13056 * v13012)
  t219 = (v13052 ^ v13063)
  t220 = (v13076 ^ v13074)
  t221 = (v13078 * v13074)
  t222 = (v13089 >> 0x3c)
  t223 = (v13098 >> 0x20)
  t224 = (v13100 >> (zext<64>(extract<7:0>(v13091)) & 0x3f))
  t225 = (v13114 ^ v13067)
  t226 = (v13107 ^ v13085)
  t227 = (v13123 * v13074)
  t228 = (v13130 ^ v13063)
  t229 = (v13141 ^ v13134)
  t230 = (v13143 | v13116)
  t231 = (v12947 ^ v13157)
  t232 = (v13159 * v13157)
  t233 = (v13170 >> 0x3c)
  t234 = (v13179 >> 0x20)
  t235 = (v13181 >> (zext<64>(extract<7:0>(v13172)) & 0x3f))
  t236 = (v13188 ^ v13166)
  t237 = (v13195 * v13157)
  t238 = (v13202 ^ v13063)
  t239 = (v13213 ^ v13206)
  t240 = (v13215 | v13150)
  t241 = concat(0x0, ~(((extract<7:0>(v12861) & extract<7:0>(v12889)) ^ extract<7:0>(v12861))))
  t242 = concat(extract<63:8>(v13150), ((v13227 == 0) ? 0x1 : 0x0))
  t243 = concat(extract<63:8>(v13150), (((v13227 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12861) & extract<7:0>(v12889)) ^ extract<7:0>(v12861)))))
  t244 = concat(0x0, (((v13227 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12861) & extract<7:0>(v12889)) ^ extract<7:0>(v12861)))))
  t245 = concat(0x0, ((((v13227 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12861) & extract<7:0>(v12889)) ^ extract<7:0>(v12861)))) & extract<7:0>(v12889)))
  t246 = concat(0x0, (((((v13227 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12861) & extract<7:0>(v12889)) ^ extract<7:0>(v12861)))) & extract<7:0>(v12889)) ^ (((v13227 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12861) & extract<7:0>(v12889)) ^ extract<7:0>(v12861))))))
  t247 = zext<?>(v13262)
  t248 = (v12724 * v13263)
  t249 = (v13276 + v12732)
  t250 = (v13297 - v13299)
  t251 = (v13309 - v13290)
  t252 = (v13319 + v13311)
  t253 = (v13299 - v13333)
  t254 = (v13366 & v13374)
  t255 = zext<?>(v13398)
  t256 = zext<?>(v13409)
  t257 = zext<?>(v13417)
  t258 = (v13399 << 0x25)
  t259 = (v13443 | v13383)
  t260 = concat(0x0, extract<7:0>(v13417))
  t261 = (v13491 ^ v13489)
  t262 = (v13493 * v13489)
  t263 = (v13504 >> 0x3c)
  t264 = (v13513 >> 0x20)
  t265 = (v13515 >> (zext<64>(extract<7:0>(v13506)) & 0x3f))
  t266 = concat(0x0, (extract<7:0>(v13417) & extract<7:0>(v13473)))
  t267 = concat(0x0, ((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))
  t268 = (v13522 ^ v13500)
  t269 = (v13543 * v13489)
  t270 = (v13556 ^ v13554)
  t271 = (v13558 * v13554)
  t272 = (v13569 >> 0x3c)
  t273 = (v13578 >> 0x20)
  t274 = (v13580 >> (zext<64>(extract<7:0>(v13571)) & 0x3f))
  t275 = (v13587 ^ v13565)
  t276 = (v13594 * v13554)
  t277 = (v13601 ^ v13550)
  t278 = (v13614 ^ v13612)
  t279 = (v13616 * v13612)
  t280 = (v13627 >> 0x3c)
  t281 = (v13636 >> 0x20)
  t282 = (v13638 >> (zext<64>(extract<7:0>(v13629)) & 0x3f))
  t283 = (v13652 ^ v13605)
  t284 = (v13645 ^ v13623)
  t285 = (v13661 * v13612)
  t286 = (v13668 ^ v13550)
  t287 = (v13450 ^ v13679)
  t288 = (v13681 * v13679)
  t289 = (v13692 >> 0x3c)
  t290 = (v13701 >> 0x20)
  t291 = (v13703 >> (zext<64>(extract<7:0>(v13694)) & 0x3f))
  t292 = (v13717 ^ v13672)
  t293 = (v13719 | v13654)
  t294 = (v13710 ^ v13688)
  t295 = (v13733 * v13679)
  t296 = (v13740 ^ v13550)
  t297 = (v13751 ^ v13744)
  t298 = (v13753 | v13726)
  t299 = concat(0x0, ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417))))
  t300 = concat(extract<63:8>(v13726), ((v13765 == 0) ? 0x1 : 0x0))
  t301 = concat(extract<63:8>(v13726), (((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))))
  t302 = concat(0x0, (((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))))
  t303 = concat(0x0, ((((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))) & extract<7:0>(v13473)))
  t304 = (v13290 + v13794)
  t305 = (v13804 + v13796)
  t306 = concat(0x0, (((((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))) & extract<7:0>(v13473)) ^ (((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417))))))
  t307 = zext<?>(v13832)
  t308 = concat(extract<63:8>(v13833), ~((((((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))) & extract<7:0>(v13473)) ^ (((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))))))
  t309 = concat(extract<63:8>(v13837), (v13261 | ~((((((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))) & extract<7:0>(v13473)) ^ (((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417))))))))
  t310 = zext<?>(v13847)
  t311 = zext<?>(v13850)
  t312 = (v13321 * v13851)
  t313 = (v13806 + v13858)
  t314 = (v13870 * v12515)
  t315 = (v13876 >> 0x25)
  t316 = zext<?>(v13885)
  t317 = (v13915 & v13917)
  t318 = (v13926 + 0x18)
  t319 = (v13928 & v13917)
  t320 = concat(0x0, (((~(v13963) & ~(v13967)) == 1) ? 0x1 : 0x0))
  t321 = zext<?>(v13994)
  t322 = (v13995 << 0x25)
  t323 = (v14010 | v13947)
  t324 = (v14024 - v14017)
  t325 = (v14017 - v14034)
  t326 = (v14026 * v13851)
  t327 = (v14044 + v14036)
  t328 = (v13301 - v14060)
  t329 = (v14075 + v14067)
  t330 = (v14060 + v13794)
  t331 = (v14093 + v14085)
  t332 = (v14077 * v13851)
  t333 = (v14107 + v14103)
  t334 = (v14149 + 0x26)
  t335 = (v14151 & v14159)
  t336 = zext<?>(v14178)
  t337 = (v14179 << 0x25)
  t338 = (v14187 | v14161)
  t339 = (v14201 - v14194)
  t340 = (v14194 - v14034)
  t341 = (v14203 * v13851)
  t342 = (v14219 + v14211)
  t343 = (v14270 * v13851)
  t344 = (v14302 + v14278)
  t345 = (v15829 * v12422)
  t346 = (v15835 & v15820)
  t347 = (v15831 >> 0x25)
  t348 = zext<?>(v15866)
  t349 = (v15867 << 0x25)
  t350 = (v15875 | v15837)
  t351 = (v15891 ^ v15889)
  t352 = (v15893 * v15889)
  t353 = (v15904 >> 0x3c)
  t354 = (v15913 >> 0x20)
  t355 = (v15915 >> (zext<64>(extract<7:0>(v15906)) & 0x3f))
  t356 = (v15922 ^ v15900)
  t357 = (v15938 ^ v15936)
  t358 = (v15940 * v15936)
  t359 = (v15951 >> 0x3c)
  t360 = (v15960 >> 0x20)
  t361 = (v15962 >> (zext<64>(extract<7:0>(v15953)) & 0x3f))
  t362 = (v15929 * v15889)
  t363 = (v15969 ^ v15947)
  t364 = (v15980 * v15936)
  t365 = (v15976 ^ v15987)
  t366 = concat(0x0, ((v16013 == 1) ? 0x1 : 0x0))
  t367 = (v16079 ^ v16077)
  t368 = (v16081 * v16077)
  t369 = (v16092 >> 0x3c)
  t370 = (v16101 >> 0x20)
  t371 = (v16103 >> (zext<64>(extract<7:0>(v16094)) & 0x3f))
  t372 = (v16110 ^ v16088)
  t373 = (v16132 * v16077)
  t374 = (v16139 ^ v15987)
  t375 = concat(0x0, ((v16165 == 1) ? 0x1 : 0x0))
  t376 = (v16173 ^ v16171)
  t377 = (v16175 * v16171)
  t378 = (v16186 >> 0x3c)
  t379 = (v16195 >> 0x20)
  t380 = (v16197 >> (zext<64>(extract<7:0>(v16188)) & 0x3f))
  t381 = (v16204 ^ v16182)
  t382 = (v16211 * v16171)
  t383 = (v16218 ^ v15987)
  t384 = concat(0x0, ((v16244 == 1) ? 0x1 : 0x0))
  t385 = (v15882 ^ v16264)
  t386 = (v16266 * v16264)
  t387 = (v16277 >> 0x3c)
  t388 = (v16286 >> 0x20)
  t389 = (v16288 >> (zext<64>(extract<7:0>(v16279)) & 0x3f))
  t390 = (v16295 ^ v16273)
  t391 = (v16302 * v16264)
  t392 = (v16309 ^ v15987)
  t393 = (v16349 + v16341)
  t394 = zext<?>(v16367)
  t395 = zext<?>(v16389)
  t396 = (v16542 * v16544)
  t397 = (v16578 * v16544)
  t398 = (v16580 + v12237)
  t399 = (v16584 + v16596)
  t400 = (v16611 + v16603)
  t401 = (v16621 * v16544)
  t402 = (v16544 * v16558)
  t403 = (v17134 * v17136)
  t404 = (v17155 * v17153)
  t405 = (v17157 + v17138)
  t406 = (v17169 * v17136)
  t407 = (v17149 * v17132)
  t408 = (v17136 * v17153)
  t409 = (v17175 + v17183)
  t410 = (v17187 + v17183)
  t411 = (v17311 * v12500)
  t412 = (v17532 + 0x28)
  t413 = (v17762 * v17736)
  t414 = (v17736 * v17748)
  t415 = (v17844 * v17846)
  t416 = (v17534 & v17878)
  t417 = (v17887 * v17846)
  t418 = (v17905 * v17846)
  t419 = zext<?>(v17921)
  t420 = (v17880 + v17907)
  t421 = (v17922 << 0x25)
  t422 = (v17941 + v17949)
  t423 = (v17964 * v17858)
  t424 = (v18159 + v18157)
  t425 = (v18657 - v18614)
  t426 = (v18659 - v18631)
  t427 = (v18675 + v18667)
  t428 = (v18631 + v18614)
  t429 = (v18702 + v18698)
  t430 = (v19392 + v18781)
  t431 = (v19394 + v19383)
  t432 = (v19667 - v18781)
  t433 = (v19648 + v19669)
  t434 = (v19685 - v18781)
  t435 = (v19648 + v19689)
  t436 = (v19752 - v19745)
  t437 = (v19773 + v19765)
  t438 = (v19745 + v18781)
  t439 = (v19841 + v19849)
  t440 = (v19923 + v18781)
  t441 = (v19936 + v19906)
  t442 = (v18781 - v19687)
  t443 = (v19997 + v19965)
  t444 = (v20012 + v20004)
  t445 = (v19915 + v19679)
  t446 = (v20022 + v19699)
  t447 = (v21057 + v21055)
  t448 = (v21059 + v21048)
  t449 = (v21077 + v21055)
  t450 = (v21103 + v21095)
  t451 = (v21919 - v21077)
  t452 = (v21929 + v21921)
  t453 = (v22002 - v21048)
  t454 = (v22012 + v22004)
  t455 = (v21968 + v18781)
  t456 = (v22074 + v22084)
  t457 = (v22672 + v22674)
  t458 = (v22676 + v22224)
  t459 = (v22716 + v22233)
  t460 = (v22737 + v22233)
  t461 = (v22739 - v22733)
  t462 = (v22733 + v22692)
  t463 = (v23052 + v22716)
  t464 = (v23052 + v19689)
  t465 = (v23205 - v23231)
  t466 = (v23043 + v22674)
  t467 = (v23243 + v23231)
  t468 = (v23251 + v23259)
  t469 = concat(extract<63:8>(v23231), 0x1)
  t470 = concat(extract<63:8>(v23231), 0x0)
  t471 = concat(extract<63:8>(v23231), 0xf)
  t472 = extract<63:56>(v2048)
  t473 = extract<55:48>(v2048)
  t474 = extract<47:40>(v2048)
  t475 = extract<39:32>(v2048)
  t476 = extract<31:24>(v2048)
  t477 = extract<23:16>(v2048)
  t478 = extract<15:8>(v2048)
  t479 = extract<63:56>(v2050)
  t480 = extract<55:48>(v2050)
  t481 = extract<47:40>(v2050)
  t482 = extract<39:32>(v2050)
  t483 = extract<31:24>(v2050)
  t484 = extract<23:16>(v2050)
  t485 = extract<15:8>(v2050)
  t486 = extract<63:56>(v2054)
  t487 = extract<55:48>(v2054)
  t488 = extract<47:40>(v2054)
  t489 = extract<39:32>(v2054)
  t490 = extract<31:24>(v2054)
  t491 = extract<23:16>(v2054)
  t492 = extract<15:8>(v2054)
  t493 = extract<63:56>(v2058)
  t494 = extract<55:48>(v2058)
  t495 = extract<47:40>(v2058)
  t496 = extract<39:32>(v2058)
  t497 = extract<31:24>(v2058)
  t498 = extract<23:16>(v2058)
  t499 = extract<15:8>(v2058)
  t500 = extract<63:56>(v2056)
  t501 = extract<55:48>(v2056)
  t502 = extract<47:40>(v2056)
  t503 = extract<39:32>(v2056)
  t504 = extract<31:24>(v2056)
  t505 = extract<23:16>(v2056)
  t506 = extract<15:8>(v2056)
  t507 = extract<63:56>(v2051)
  t508 = extract<55:48>(v2051)
  t509 = extract<47:40>(v2051)
  t510 = extract<39:32>(v2051)
  t511 = extract<31:24>(v2051)
  t512 = extract<23:16>(v2051)
  t513 = extract<15:8>(v2051)
  t514 = extract<63:56>(v2053)
  t515 = extract<55:48>(v2053)
  t516 = extract<47:40>(v2053)
  t517 = extract<39:32>(v2053)
  t518 = extract<31:24>(v2053)
  t519 = extract<23:16>(v2053)
  t520 = extract<15:8>(v2053)
  t521 = extract<63:56>(v2055)
  t522 = extract<55:48>(v2055)
  t523 = extract<47:40>(v2055)
  t524 = extract<39:32>(v2055)
  t525 = extract<31:24>(v2055)
  t526 = extract<23:16>(v2055)
  t527 = extract<15:8>(v2055)
  t528 = extract<63:56>(v2057)
  t529 = extract<55:48>(v2057)
  t530 = extract<47:40>(v2057)
  t531 = extract<39:32>(v2057)
  t532 = extract<31:24>(v2057)
  t533 = extract<23:16>(v2057)
  t534 = extract<15:8>(v2057)
  t535 = extract<63:56>(v2403)
  t536 = extract<55:48>(v2403)
  t537 = extract<47:40>(v2403)
  t538 = extract<39:32>(v2403)
  t539 = extract<31:24>(v2403)
  t540 = extract<23:16>(v2403)
  t541 = extract<15:8>(v2403)
  t542 = extract<63:56>(v2059)
  t543 = extract<55:48>(v2059)
  t544 = extract<47:40>(v2059)
  t545 = extract<39:32>(v2059)
  t546 = extract<31:24>(v2059)
  t547 = extract<23:16>(v2059)
  t548 = extract<15:8>(v2059)
  t549 = extract<63:56>(v2049)
  t550 = extract<55:48>(v2049)
  t551 = extract<47:40>(v2049)
  t552 = extract<39:32>(v2049)
  t553 = extract<31:24>(v2049)
  t554 = extract<23:16>(v2049)
  t555 = extract<15:8>(v2049)
  t556 = extract<63:56>(v2805)
  t557 = extract<55:48>(v2805)
  t558 = extract<47:40>(v2805)
  t559 = extract<39:32>(v2805)
  t560 = extract<31:24>(v2805)
  t561 = extract<23:16>(v2805)
  t562 = extract<15:8>(v2805)
  t563 = extract<63:56>(v2876)
  t564 = extract<55:48>(v2876)
  t565 = extract<47:40>(v2876)
  t566 = extract<39:32>(v2876)
  t567 = extract<31:24>(v2876)
  t568 = extract<23:16>(v2876)
  t569 = extract<15:8>(v2876)
  t570 = extract<63:56>(v2909)
  t571 = extract<55:48>(v2909)
  t572 = extract<47:40>(v2909)
  t573 = extract<39:32>(v2909)
  t574 = extract<31:24>(v2909)
  t575 = extract<23:16>(v2909)
  t576 = extract<15:8>(v2909)
  t577 = extract<63:56>(v2944)
  t578 = extract<55:48>(v2944)
  t579 = extract<47:40>(v2944)
  t580 = extract<39:32>(v2944)
  t581 = extract<31:24>(v2944)
  t582 = extract<23:16>(v2944)
  t583 = extract<15:8>(v2944)
  t584 = extract<63:56>(v2965)
  t585 = extract<55:48>(v2965)
  t586 = extract<47:40>(v2965)
  t587 = extract<39:32>(v2965)
  t588 = extract<31:24>(v2965)
  t589 = extract<23:16>(v2965)
  t590 = extract<15:8>(v2965)
  t591 = extract<63:56>(v2978)
  t592 = extract<55:48>(v2978)
  t593 = extract<47:40>(v2978)
  t594 = extract<39:32>(v2978)
  t595 = extract<31:24>(v2978)
  t596 = extract<23:16>(v2978)
  t597 = extract<15:8>(v2978)
  t598 = extract<63:56>(v3004)
  t599 = extract<55:48>(v3004)
  t600 = extract<47:40>(v3004)
  t601 = extract<39:32>(v3004)
  t602 = extract<31:24>(v3004)
  t603 = extract<23:16>(v3004)
  t604 = extract<15:8>(v3004)
  t605 = extract<63:56>(v3030)
  t606 = extract<55:48>(v3030)
  t607 = extract<47:40>(v3030)
  t608 = extract<39:32>(v3030)
  t609 = extract<31:24>(v3030)
  t610 = extract<23:16>(v3030)
  t611 = extract<15:8>(v3030)
  t612 = extract<63:56>(v3043)
  t613 = extract<55:48>(v3043)
  t614 = extract<47:40>(v3043)
  t615 = extract<39:32>(v3043)
  t616 = extract<31:24>(v3043)
  t617 = extract<23:16>(v3043)
  t618 = extract<15:8>(v3043)
  t619 = extract<63:56>(v3082)
  t620 = extract<55:48>(v3082)
  t621 = extract<47:40>(v3082)
  t622 = extract<39:32>(v3082)
  t623 = extract<31:24>(v3082)
  t624 = extract<23:16>(v3082)
  t625 = extract<15:8>(v3082)
  t626 = extract<63:56>(v3323)
  t627 = extract<55:48>(v3323)
  t628 = extract<47:40>(v3323)
  t629 = extract<39:32>(v3323)
  t630 = extract<31:24>(v3323)
  t631 = extract<23:16>(v3323)
  t632 = extract<15:8>(v3323)
  t633 = extract<63:56>(v3356)
  t634 = extract<55:48>(v3356)
  t635 = extract<47:40>(v3356)
  t636 = extract<39:32>(v3356)
  t637 = extract<31:24>(v3356)
  t638 = extract<23:16>(v3356)
  t639 = extract<15:8>(v3356)
  t640 = extract<63:56>(v3493)
  t641 = extract<55:48>(v3493)
  t642 = extract<47:40>(v3493)
  t643 = extract<39:32>(v3493)
  t644 = extract<31:24>(v3493)
  t645 = extract<23:16>(v3493)
  t646 = extract<15:8>(v3493)
  t647 = extract<63:56>(v2818)
  t648 = extract<55:48>(v2818)
  t649 = extract<47:40>(v2818)
  t650 = extract<39:32>(v2818)
  t651 = extract<31:24>(v2818)
  t652 = extract<23:16>(v2818)
  t653 = extract<15:8>(v2818)
  t654 = extract<63:56>(v3566)
  t655 = extract<55:48>(v3566)
  t656 = extract<47:40>(v3566)
  t657 = extract<39:32>(v3566)
  t658 = extract<31:24>(v3566)
  t659 = extract<23:16>(v3566)
  t660 = extract<15:8>(v3566)
  t661 = extract<63:56>(v3992)
  t662 = extract<55:48>(v3992)
  t663 = extract<47:40>(v3992)
  t664 = extract<39:32>(v3992)
  t665 = extract<31:24>(v3992)
  t666 = extract<23:16>(v3992)
  t667 = extract<15:8>(v3992)
  t668 = extract<63:56>(v4007)
  t669 = extract<55:48>(v4007)
  t670 = extract<47:40>(v4007)
  t671 = extract<39:32>(v4007)
  t672 = extract<31:24>(v4007)
  t673 = extract<23:16>(v4007)
  t674 = extract<15:8>(v4007)
  t675 = extract<63:56>(v4024)
  t676 = extract<55:48>(v4024)
  t677 = extract<47:40>(v4024)
  t678 = extract<39:32>(v4024)
  t679 = extract<31:24>(v4024)
  t680 = extract<23:16>(v4024)
  t681 = extract<15:8>(v4024)
  t682 = extract<63:56>(v4052)
  t683 = extract<55:48>(v4052)
  t684 = extract<47:40>(v4052)
  t685 = extract<39:32>(v4052)
  t686 = extract<31:24>(v4052)
  t687 = extract<23:16>(v4052)
  t688 = extract<15:8>(v4052)
  t689 = extract<63:56>(v4105)
  t690 = extract<55:48>(v4105)
  t691 = extract<47:40>(v4105)
  t692 = extract<39:32>(v4105)
  t693 = extract<31:24>(v4105)
  t694 = extract<23:16>(v4105)
  t695 = extract<15:8>(v4105)
  t696 = extract<63:56>(v4142)
  t697 = extract<55:48>(v4142)
  t698 = extract<47:40>(v4142)
  t699 = extract<39:32>(v4142)
  t700 = extract<31:24>(v4142)
  t701 = extract<23:16>(v4142)
  t702 = extract<15:8>(v4142)
  t703 = (v8511 - v8518)
  t704 = (v8595 - v8602)
  t705 = (v8672 - v8679)
  t706 = (extract<31:0>(v8691) & extract<31:0>(v8619))
  t707 = extract<63:56>(v9375)
  t708 = extract<55:48>(v9375)
  t709 = extract<47:40>(v9375)
  t710 = extract<39:32>(v9375)
  t711 = extract<31:24>(v9375)
  t712 = extract<23:16>(v9375)
  t713 = extract<15:8>(v9375)
  t714 = extract<63:56>(v9760)
  t715 = extract<55:48>(v9760)
  t716 = extract<47:40>(v9760)
  t717 = extract<39:32>(v9760)
  t718 = extract<31:24>(v9760)
  t719 = extract<23:16>(v9760)
  t720 = extract<15:8>(v9760)
  t721 = extract<63:56>(v10770)
  t722 = extract<55:48>(v10770)
  t723 = extract<47:40>(v10770)
  t724 = extract<39:32>(v10770)
  t725 = extract<31:24>(v10770)
  t726 = extract<23:16>(v10770)
  t727 = extract<15:8>(v10770)
  t728 = extract<63:56>(v10888)
  t729 = extract<55:48>(v10888)
  t730 = extract<47:40>(v10888)
  t731 = extract<39:32>(v10888)
  t732 = extract<31:24>(v10888)
  t733 = extract<23:16>(v10888)
  t734 = extract<15:8>(v10888)
  t735 = extract<63:56>(v11692)
  t736 = extract<55:48>(v11692)
  t737 = extract<47:40>(v11692)
  t738 = extract<39:32>(v11692)
  t739 = extract<31:24>(v11692)
  t740 = extract<23:16>(v11692)
  t741 = extract<15:8>(v11692)
  t742 = extract<63:56>(v12154)
  t743 = extract<55:48>(v12154)
  t744 = extract<47:40>(v12154)
  t745 = extract<39:32>(v12154)
  t746 = extract<31:24>(v12154)
  t747 = extract<23:16>(v12154)
  t748 = extract<15:8>(v12154)
  t749 = extract<31:0>(v12354)
  t750 = -(v12345)
  t751 = extract<63:56>(v12422)
  t752 = extract<55:48>(v12422)
  t753 = extract<47:40>(v12422)
  t754 = extract<39:32>(v12422)
  t755 = extract<31:24>(v12422)
  t756 = extract<23:16>(v12422)
  t757 = extract<15:8>(v12422)
  t758 = extract<63:56>(v12461)
  t759 = extract<55:48>(v12461)
  t760 = extract<47:40>(v12461)
  t761 = extract<39:32>(v12461)
  t762 = extract<31:24>(v12461)
  t763 = extract<23:16>(v12461)
  t764 = extract<15:8>(v12461)
  t765 = extract<63:56>(v12500)
  t766 = extract<55:48>(v12500)
  t767 = extract<47:40>(v12500)
  t768 = extract<39:32>(v12500)
  t769 = extract<31:24>(v12500)
  t770 = extract<23:16>(v12500)
  t771 = extract<15:8>(v12500)
  t772 = extract<63:56>(v12515)
  t773 = extract<55:48>(v12515)
  t774 = extract<47:40>(v12515)
  t775 = extract<39:32>(v12515)
  t776 = extract<31:24>(v12515)
  t777 = extract<23:16>(v12515)
  t778 = extract<15:8>(v12515)
  t779 = (v12564 - 0x18)
  t780 = ((v12383 + extract<31:0>(v12407)) + zext<?>(v12573))
  t781 = extract<63:56>(v12237)
  t782 = extract<55:48>(v12237)
  t783 = extract<47:40>(v12237)
  t784 = extract<39:32>(v12237)
  t785 = extract<31:24>(v12237)
  t786 = extract<23:16>(v12237)
  t787 = extract<15:8>(v12237)
  t788 = (v12684 - 0x20)
  t789 = ((v12383 + extract<31:0>(v12407)) + zext<?>(v12693))
  t790 = extract<63:56>(v12513)
  t791 = extract<55:48>(v12513)
  t792 = extract<47:40>(v12513)
  t793 = extract<39:32>(v12513)
  t794 = extract<31:24>(v12513)
  t795 = extract<23:16>(v12513)
  t796 = extract<15:8>(v12513)
  t797 = extract<31:0>(v12781)
  t798 = (v12788 >> 0x1a)
  t799 = (v12853 & 0x1)
  t800 = extract<63:56>(v12889)
  t801 = extract<55:48>(v12889)
  t802 = extract<47:40>(v12889)
  t803 = extract<39:32>(v12889)
  t804 = extract<31:24>(v12889)
  t805 = extract<23:16>(v12889)
  t806 = extract<15:8>(v12889)
  t807 = extract<31:0>(v12889)
  t808 = (((((v13227 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12861) & extract<7:0>(v12889)) ^ extract<7:0>(v12861)))) & extract<7:0>(v12889)) ^ (((v13227 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v12861) & extract<7:0>(v12889)) ^ extract<7:0>(v12861)))))
  t809 = zext<?>(v13261)
  t810 = extract<63:56>(v13263)
  t811 = extract<55:48>(v13263)
  t812 = extract<47:40>(v13263)
  t813 = extract<39:32>(v13263)
  t814 = extract<31:24>(v13262)
  t815 = extract<23:16>(v13262)
  t816 = extract<15:8>(v13262)
  t817 = extract<63:56>(v13337)
  t818 = extract<55:48>(v13337)
  t819 = extract<47:40>(v13337)
  t820 = extract<39:32>(v13337)
  t821 = extract<31:24>(v13337)
  t822 = extract<23:16>(v13337)
  t823 = extract<15:8>(v13337)
  t824 = (v12788 + zext<?>(v13392))
  t825 = (v13398 >> 0x1a)
  t826 = (v13409 & 0x1)
  t827 = extract<31:0>(v13814)
  t828 = (v13261 | ~((((((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))) & extract<7:0>(v13473)) ^ (((v13765 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v13417) & extract<7:0>(v13473)) ^ extract<7:0>(v13417)))))))
  t829 = zext<?>(v13846)
  t830 = (v13847 & 0x1)
  t831 = extract<31:0>(v13878)
  t832 = extract<63:56>(v13872)
  t833 = extract<55:48>(v13872)
  t834 = extract<47:40>(v13872)
  t835 = extract<39:32>(v13872)
  t836 = extract<31:24>(v13872)
  t837 = extract<23:16>(v13872)
  t838 = extract<15:8>(v13872)
  t839 = -(v13919)
  t840 = (v13947 - v13919)
  t841 = extract<63:56>(v13894)
  t842 = extract<55:48>(v13894)
  t843 = extract<47:40>(v13894)
  t844 = extract<39:32>(v13894)
  t845 = extract<31:24>(v13878)
  t846 = extract<23:16>(v13878)
  t847 = extract<15:8>(v13878)
  t848 = ((v13885 + extract<31:0>(v13969)) + zext<?>(v13973))
  t849 = (((~(v13963) & ~(v13967)) == 1) ? 0x1 : 0x0)
  t850 = extract<31:0>(v13969)
  t851 = (v14161 - v13919)
  t852 = ((v13885 + extract<31:0>(v13969)) + zext<?>(v14170))
  t853 = (extract<31:0>(v15851) + zext<?>(v15860))
  t854 = (v15991 - v15998)
  t855 = (v16143 - v16150)
  t856 = (v16222 - v16229)
  t857 = extract<63:56>(v16313)
  t858 = extract<55:48>(v16313)
  t859 = extract<47:40>(v16313)
  t860 = extract<39:32>(v16313)
  t861 = extract<31:24>(v16313)
  t862 = extract<23:16>(v16313)
  t863 = extract<15:8>(v16313)
  t864 = (0x1 & extract<31:0>(v16246))
  t865 = zext<?>(v13829)
  t866 = extract<63:56>(v16729)
  t867 = extract<55:48>(v16729)
  t868 = extract<47:40>(v16729)
  t869 = extract<39:32>(v16729)
  t870 = extract<31:24>(v16729)
  t871 = extract<23:16>(v16729)
  t872 = extract<15:8>(v16729)
  t873 = extract<63:56>(v17270)
  t874 = extract<55:48>(v17270)
  t875 = extract<47:40>(v17270)
  t876 = extract<39:32>(v17270)
  t877 = extract<31:24>(v17270)
  t878 = extract<23:16>(v17270)
  t879 = extract<15:8>(v17270)
  t880 = extract<63:56>(v17319)
  t881 = extract<55:48>(v17319)
  t882 = extract<47:40>(v17319)
  t883 = extract<39:32>(v17319)
  t884 = extract<31:24>(v17319)
  t885 = extract<23:16>(v17319)
  t886 = extract<15:8>(v17319)
  t887 = (v17880 - 0x28)
  t888 = ((v13885 + extract<31:0>(v13969)) + zext<?>(v17913))
  t889 = extract<63:56>(v17834)
  t890 = extract<55:48>(v17834)
  t891 = extract<47:40>(v17834)
  t892 = extract<39:32>(v17834)
  t893 = extract<31:24>(v17834)
  t894 = extract<23:16>(v17834)
  t895 = extract<15:8>(v17834)
  t896 = extract<63:56>(v18058)
  t897 = extract<55:48>(v18058)
  t898 = extract<47:40>(v18058)
  t899 = extract<39:32>(v18058)
  t900 = extract<31:24>(v18058)
  t901 = extract<23:16>(v18058)
  t902 = extract<15:8>(v18058)
  t903 = extract<63:56>(v18522)
  t904 = extract<55:48>(v18522)
  t905 = extract<47:40>(v18522)
  t906 = extract<39:32>(v18522)
  t907 = extract<31:24>(v18522)
  t908 = extract<23:16>(v18522)
  t909 = extract<15:8>(v18522)
  t910 = extract<63:56>(v18562)
  t911 = extract<55:48>(v18562)
  t912 = extract<47:40>(v18562)
  t913 = extract<39:32>(v18562)
  t914 = extract<31:24>(v18562)
  t915 = extract<23:16>(v18562)
  t916 = extract<15:8>(v18562)
  t917 = extract<63:56>(v18588)
  t918 = extract<55:48>(v18588)
  t919 = extract<47:40>(v18588)
  t920 = extract<39:32>(v18588)
  t921 = extract<31:24>(v18588)
  t922 = extract<23:16>(v18588)
  t923 = extract<15:8>(v18588)
  t924 = extract<63:56>(v18614)
  t925 = extract<55:48>(v18614)
  t926 = extract<47:40>(v18614)
  t927 = extract<39:32>(v18614)
  t928 = extract<31:24>(v18614)
  t929 = extract<23:16>(v18614)
  t930 = extract<15:8>(v18614)
  t931 = extract<63:56>(v18729)
  t932 = extract<55:48>(v18729)
  t933 = extract<47:40>(v18729)
  t934 = extract<39:32>(v18729)
  t935 = extract<31:24>(v18729)
  t936 = extract<23:16>(v18729)
  t937 = extract<15:8>(v18729)
  t938 = extract<63:56>(v18755)
  t939 = extract<55:48>(v18755)
  t940 = extract<47:40>(v18755)
  t941 = extract<39:32>(v18755)
  t942 = extract<31:24>(v18755)
  t943 = extract<23:16>(v18755)
  t944 = extract<15:8>(v18755)
  t945 = extract<63:56>(v18768)
  t946 = extract<55:48>(v18768)
  t947 = extract<47:40>(v18768)
  t948 = extract<39:32>(v18768)
  t949 = extract<31:24>(v18768)
  t950 = extract<23:16>(v18768)
  t951 = extract<15:8>(v18768)
  t952 = extract<63:56>(v18796)
  t953 = extract<55:48>(v18796)
  t954 = extract<47:40>(v18796)
  t955 = extract<39:32>(v18796)
  t956 = extract<31:24>(v18796)
  t957 = extract<23:16>(v18796)
  t958 = extract<15:8>(v18796)
  t959 = extract<63:56>(v18809)
  t960 = extract<55:48>(v18809)
  t961 = extract<47:40>(v18809)
  t962 = extract<39:32>(v18809)
  t963 = extract<31:24>(v18809)
  t964 = extract<23:16>(v18809)
  t965 = extract<15:8>(v18809)
  t966 = extract<63:56>(v19402)
  t967 = extract<55:48>(v19402)
  t968 = extract<47:40>(v19402)
  t969 = extract<39:32>(v19402)
  t970 = extract<31:24>(v19402)
  t971 = extract<23:16>(v19402)
  t972 = extract<15:8>(v19402)
  t973 = extract<63:56>(v19421)
  t974 = extract<55:48>(v19421)
  t975 = extract<47:40>(v19421)
  t976 = extract<39:32>(v19421)
  t977 = extract<31:24>(v19421)
  t978 = extract<23:16>(v19421)
  t979 = extract<15:8>(v19421)
  t980 = extract<63:56>(v19689)
  t981 = extract<55:48>(v19689)
  t982 = extract<47:40>(v19689)
  t983 = extract<39:32>(v19689)
  t984 = extract<31:24>(v19689)
  t985 = extract<23:16>(v19689)
  t986 = extract<15:8>(v19689)
  t987 = extract<63:56>(v19679)
  t988 = extract<55:48>(v19679)
  t989 = extract<47:40>(v19679)
  t990 = extract<39:32>(v19679)
  t991 = extract<31:24>(v19679)
  t992 = extract<23:16>(v19679)
  t993 = extract<15:8>(v19679)
  t994 = extract<63:56>(v18781)
  t995 = extract<55:48>(v18781)
  t996 = extract<47:40>(v18781)
  t997 = extract<39:32>(v18781)
  t998 = extract<31:24>(v18781)
  t999 = extract<23:16>(v18781)
  t1000 = extract<15:8>(v18781)
  t1001 = extract<63:56>(v19944)
  t1002 = extract<55:48>(v19944)
  t1003 = extract<47:40>(v19944)
  t1004 = extract<39:32>(v19944)
  t1005 = extract<31:24>(v19944)
  t1006 = extract<23:16>(v19944)
  t1007 = extract<15:8>(v19944)
  t1008 = extract<63:56>(v19965)
  t1009 = extract<55:48>(v19965)
  t1010 = extract<47:40>(v19965)
  t1011 = extract<39:32>(v19965)
  t1012 = extract<31:24>(v19965)
  t1013 = extract<23:16>(v19965)
  t1014 = extract<15:8>(v19965)
  t1015 = extract<63:56>(v21105)
  t1016 = extract<55:48>(v21105)
  t1017 = extract<47:40>(v21105)
  t1018 = extract<39:32>(v21105)
  t1019 = extract<31:24>(v21105)
  t1020 = extract<23:16>(v21105)
  t1021 = extract<15:8>(v21105)
  t1022 = extract<63:56>(v22684)
  t1023 = extract<55:48>(v22684)
  t1024 = extract<47:40>(v22684)
  t1025 = extract<39:32>(v22684)
  t1026 = extract<31:24>(v22684)
  t1027 = extract<23:16>(v22684)
  t1028 = extract<15:8>(v22684)
  t1029 = extract<63:56>(v22718)
  t1030 = extract<55:48>(v22718)
  t1031 = extract<47:40>(v22718)
  t1032 = extract<39:32>(v22718)
  t1033 = extract<31:24>(v22718)
  t1034 = extract<23:16>(v22718)
  t1035 = extract<15:8>(v22718)
  t1036 = extract<63:56>(v22739)
  t1037 = extract<55:48>(v22739)
  t1038 = extract<47:40>(v22739)
  t1039 = extract<39:32>(v22739)
  t1040 = extract<31:24>(v22739)
  t1041 = extract<23:16>(v22739)
  t1042 = extract<15:8>(v22739)
  t1043 = extract<63:56>(v23263)
  t1044 = extract<55:48>(v23263)
  t1045 = extract<47:40>(v23263)
  t1046 = extract<39:32>(v23263)
  t1047 = extract<31:24>(v23263)
  t1048 = extract<23:16>(v23263)
  t1049 = extract<15:8>(v23263)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1418fc1a4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14193979c: mov rbp, rsp
    rbp = v2770;

    // 0x1419397a6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419397b1: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1419397bd: mov r14, qword ptr [r12 + 0x120]
    r14 = v2057;

    // 0x1419397c5: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1419397da: mov rsi, rax
    rsi = v2824;

    // 0x1419397ff: sub rax, r14
    rax = t1;

    // 0x141939802: mov rcx, rax
    rcx = v2876;

    // 0x141939805: mov r10, rax
    r10 = v2876;

    // 0x14193980c: sub rcx, rsi
    rcx = t2;

    // 0x141939819: add rcx, rax
    rcx = t3;

    // 0x141939820: mov rax, rcx
    rax = v2909;

    // 0x141939831: add rcx, r14
    rcx = t4;

    // 0x141939834: add rcx, rsi
    rcx = t5;

    // 0x141939837: mov rdx, rcx
    rdx = v2944;

    // 0x14193983e: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14193984a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141939856: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141939865: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141939874: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141939883: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141939892: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1419398bf: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1419398dc: mov rdx, rcx
    rdx = v3095;

    // 0x1419398df: mov r9, rcx
    r9 = v3095;

    // 0x1419398e2: xor rdx, rax
    rdx = v3097;

    // 0x1419398e9: mov rcx, rdx
    rcx = v3110;

    // 0x1419398f0: mov rsi, rdx
    rsi = v3110;

    // 0x1419398fd: mov r8, rsi
    r8 = v3139;

    // 0x14193990a: mov rdi, r9
    rdi = v3101;

    // 0x14193990d: xor rdi, rsi
    rdi = v3148;

    // 0x141939914: mov rcx, rdi
    rcx = v3159;

    // 0x14193991b: mov rdx, rdi
    rdx = v3159;

    // 0x14193993d: mov rsi, r9
    rsi = v3101;

    // 0x141939940: mov r13, r9
    r13 = v3101;

    // 0x14193994a: xor rsi, rax
    rsi = v3210;

    // 0x141939951: mov rcx, rsi
    rcx = v3234;

    // 0x141939958: mov rdi, rsi
    rdi = v3234;

    // 0x141939979: mov r9, r8
    r9 = v3188;

    // 0x1419399a1: sub rax, r14
    rax = t6;

    // 0x1419399a8: mov rdi, rax
    rdi = v3323;

    // 0x1419399ab: sub rdi, rdx
    rdi = t7;

    // 0x1419399ae: mov r11, rdx
    r11 = v3314;

    // 0x1419399bb: add rdi, rax
    rdi = t8;

    // 0x1419399be: mov r15, rdi
    r15 = v3356;

    // 0x1419399c7: or rsi, rcx
    rsi = v3265;

    // 0x1419399d7: mov rdi, r13
    rdi = v3214;

    // 0x1419399da: xor rdi, rsi
    rdi = v3393;

    // 0x1419399e1: mov rcx, rdi
    rcx = v3404;

    // 0x1419399e8: mov r8, rdi
    r8 = v3404;

    // 0x141939a16: mov rsi, r10
    rsi = v2886;

    // 0x141939a20: sub rsi, r11
    rsi = t9;

    // 0x141939a23: add rsi, rax
    rsi = t10;

    // 0x141939a2a: mov rax, r13
    rax = v3465;

    // 0x141939a31: imul rax, r15
    rax = v3364;

    // 0x141939a35: mov rcx, rsi
    rcx = v3493;

    // 0x141939a38: sub rcx, rax
    rcx = t11;

    // 0x141939a4a: add rsi, r14
    rsi = t12;

    // 0x141939a4d: mov r15, r14
    r15 = v2818;

    // 0x141939a57: add rsi, r11
    rsi = t13;

    // 0x141939a61: add rax, rsi
    rax = t14;

    // 0x141939a97: lea rdx, [r8 + rcx]
    rdx = v3636;

    // 0x141939abc: mov rdi, r8
    rdi = v3593;

    // 0x141939abf: mov r9, r8
    r9 = v3593;

    // 0x141939ac2: xor rdi, rsi
    rdi = v3666;

    // 0x141939ac9: mov rcx, rdi
    rcx = v3679;

    // 0x141939ad0: mov rdx, rdi
    rdx = v3679;

    // 0x141939aeb: xor r8, rdi
    r8 = v3719;

    // 0x141939af2: mov rcx, r8
    rcx = v3728;

    // 0x141939af9: mov rsi, r8
    rsi = v3728;

    // 0x141939b17: mov r8, r9
    r8 = v3670;

    // 0x141939b1a: mov r14, r9
    r14 = v3670;

    // 0x141939b21: xor r8, rdi
    r8 = v3775;

    // 0x141939b28: mov rcx, r8
    rcx = v3799;

    // 0x141939b2f: mov r9, r8
    r9 = v3799;

    // 0x141939b6a: mov r8, r14
    r8 = v3779;

    // 0x141939b6d: xor r8, rdi
    r8 = v3871;

    // 0x141939b74: mov rcx, r8
    rcx = v3882;

    // 0x141939b7b: mov r9, r8
    r9 = v3882;

    // 0x141939bab: or r10, r13
    r10 = v3465;

    // 0x141939bb2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3323;

    // 0x141939bb6: lea rcx, [r11 + rdx]
    rcx = t15;

    // 0x141939bc1: mov rdx, r10
    rdx = v3972;

    // 0x141939bc4: imul rdx, rcx
    rdx = v3992;

    // 0x141939bcf: mov r13, qword ptr [rbp - 0x10]
    r13 = v2876;

    // 0x141939bd3: sub r13, rax
    r13 = t16;

    // 0x141939bea: lea rsi, [rax + r15]
    rsi = t17;

    // 0x141939bf5: add rax, rdx
    rax = t18;

    // 0x141939bf8: sub rcx, rax
    rcx = t19;

    // 0x141939c05: add rax, rcx
    rax = t20;

    // 0x141939c08: mov r8, rax
    r8 = v4083;

    // 0x141939c0b: mov rcx, r13
    rcx = v4024;

    // 0x141939c0e: sub rcx, rdx
    rcx = t21;

    // 0x141939c1b: add rcx, rax
    rcx = t22;

    // 0x141939c25: mov rax, rcx
    rax = v4105;

    // 0x141939c28: mov r9, qword ptr [rbp - 8]
    r9 = v2861;

    // 0x141939c3a: add rcx, rsi
    rcx = t23;

    // 0x141939c3d: add rcx, rdx
    rcx = t24;

    // 0x141939c68: setne cl
    rcx = t25;

    // 0x141939c6e: sbb cl, 0
    rcx = t26;

    // 0x141939c71: shl cl, 5
    rcx = t26;

    // 0x141939c74: or cl, sil
    rcx = t27;

    // 0x141939c84: mov r8, rdx
    r8 = v4250;

    // 0x141939cea: add rax, rsi
    rax = v4425;

    // 0x141939e95: mov rdx, rdi
    rdx = v5129;

    // 0x141939ea9: mov rsi, rdx
    rsi = v5189;

    // 0x141939eac: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2820;

    // 0x141939ed3: mov rcx, rsi
    rcx = v5196;

    // 0x141939ef6: mov r13, rcx
    r13 = v5280;

    // 0x141939ef9: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3101;

    // 0x141939f00: mov rcx, r8
    rcx = v5333;

    // 0x141939f10: mov r12, qword ptr [rbp - 0x78]
    r12 = v3670;

    // 0x141939f1b: mov rax, r8
    rax = v5333;

    // 0x141939f2c: or rax, rdi
    rax = v5350;

    // 0x141939f39: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3017;

    // 0x141939f40: mov r9, r11
    r9 = v5398;

    // 0x141939f43: xor r9, r8
    r9 = v5396;

    // 0x141939f4a: mov rcx, r9
    rcx = v5409;

    // 0x141939f51: mov rdi, r9
    rdi = v5409;

    // 0x141939f58: shr rdi, cl
    rdi = v5424;

    // 0x141939f68: mov r10, r11
    r10 = v5398;

    // 0x141939f6b: xor r10, r9
    r10 = v5445;

    // 0x141939f72: mov rcx, r10
    rcx = v5456;

    // 0x141939f79: mov rbx, r10
    rbx = v5456;

    // 0x141939f95: sub r14, rax
    r14 = v5500;

    // 0x141939f9b: mov r10, rbx
    r10 = v5496;

    // 0x141939fb8: mov r8, r11
    r8 = v5398;

    // 0x141939fbb: xor r8, rdi
    r8 = v5531;

    // 0x141939fc2: mov rcx, r8
    rcx = v5542;

    // 0x141939fc9: mov r9, r8
    r9 = v5542;

    // 0x141939fdd: mov r15, r10
    r15 = v5517;

    // 0x14193a002: mov r9, r11
    r9 = v5398;

    // 0x14193a005: xor r9, r8
    r9 = v5614;

    // 0x14193a00c: mov rcx, r9
    rcx = v5625;

    // 0x14193a013: mov r10, r9
    r10 = v5625;

    // 0x14193a01d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4142;

    // 0x14193a021: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4163;

    // 0x14193a06d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3465;

    // 0x14193a07f: mov r15, qword ptr [rbp - 0x40]
    r15 = v3954;

    // 0x14193a083: or r15, rcx
    r15 = v5760;

    // 0x14193a086: mov r9, r15
    r9 = v5791;

    // 0x14193a089: imul r9, r14
    r9 = v5502;

    // 0x14193a094: sub rcx, rax
    rcx = v5804;

    // 0x14193a09a: add r9, rax
    r9 = v5800;

    // 0x14193a09d: mov rdx, qword ptr [rbp - 8]
    rdx = v2861;

    // 0x14193a0da: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3992;

    // 0x14193a0e1: imul r8, r15
    r8 = v5929;

    // 0x14193a0e5: mov r9, qword ptr [rbp - 0x98]
    r9 = v4024;

    // 0x14193a0ec: sub r9, r8
    r9 = t28;

    // 0x14193a0f9: add r9, rcx
    r9 = t29;

    // 0x14193a0fc: add r8, qword ptr [rbp - 0xa0]
    r8 = t30;

    // 0x14193a107: add r8, r9
    r8 = v5955;

    // 0x14193a118: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2818;

    // 0x14193a11f: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3617;

    // 0x14193a126: sub r8, rcx
    r8 = t31;

    // 0x14193a129: add r8, rax
    r8 = v5983;

    // 0x14193a12c: mov r10, qword ptr [rbp - 0x80]
    r10 = v3972;

    // 0x14193a130: imul r14, r10
    r14 = v5502;

    // 0x14193a134: add r8, r14
    r8 = t32;

    // 0x14193a137: sub r8, qword ptr [rbp - 0xa8]
    r8 = t33;

    // 0x14193a13e: imul r8, rdi
    r8 = v6013;

    // 0x14193a142: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4105;

    // 0x14193a149: sub r14, r8
    r14 = t34;

    // 0x14193a14c: add r8, qword ptr [rbp - 0x28]
    r8 = t35;

    // 0x14193a150: mov rdi, r8
    rdi = v6035;

    // 0x14193a167: mov r11, rdx
    r11 = v5830;

    // 0x14193a1a8: mov r12, qword ptr [rbp - 0x70]
    r12 = v2820;

    // 0x14193a1b6: mov rax, qword ptr [rbp - 0x20]
    rax = v3356;

    // 0x14193a1ba: imul rax, r10
    rax = v6199;

    // 0x14193a1be: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3493;

    // 0x14193a1c2: sub rdi, rax
    rdi = t36;

    // 0x14193a1c5: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3566;

    // 0x14193a1cc: add r9, rax
    r9 = t37;

    // 0x14193a1cf: sub rdx, rax
    rdx = t38;

    // 0x14193a1dc: add rax, rdx
    rax = t39;

    // 0x14193a1df: mov r8, r11
    r8 = v6078;

    // 0x14193a220: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3323;

    // 0x14193a224: mov rax, rdi
    rax = v6343;

    // 0x14193a227: sub rax, qword ptr [rbp - 0x60]
    rax = t40;

    // 0x14193a235: add rax, rdx
    rax = t41;

    // 0x14193a238: imul rax, r15
    rax = v6357;

    // 0x14193a23c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2909;

    // 0x14193a240: sub rdx, rax
    rdx = t42;

    // 0x14193a243: add rax, qword ptr [rbp - 0x58]
    rax = t43;

    // 0x14193a269: add rdi, rsi
    rdi = t44;

    // 0x14193a26c: imul rdi, qword ptr [rbp - 0x88]
    rdi = v6412;

    // 0x14193a274: add rsi, qword ptr [rbp - 0x10]
    rsi = t45;

    // 0x14193a278: add rax, rcx
    rax = t46;

    // 0x14193a27b: sub rsi, rdi
    rsi = t47;

    // 0x14193a27e: add rax, rdi
    rax = t48;

    // 0x14193a285: add rax, rsi
    rax = v6448;

    // 0x14193a292: mov rsi, rdx
    rsi = v6391;

    // 0x14193a29c: mov rcx, rsi
    rcx = v6479;

    // 0x14193a2a3: mov rdi, rsi
    rdi = v6479;

    // 0x14193a2ba: mov r10, rdx
    r10 = v6391;

    // 0x14193a2c4: mov rcx, r10
    rcx = v6526;

    // 0x14193a2cb: mov rsi, r10
    rsi = v6526;

    // 0x14193a300: mov r8, rdx
    r8 = v6391;

    // 0x14193a30a: mov rcx, r8
    rcx = v6604;

    // 0x14193a311: mov r9, r8
    r9 = v6604;

    // 0x14193a34b: mov rcx, rdx
    rcx = v6676;

    // 0x14193a352: mov r8, rdx
    r8 = v6676;

    // 0x14193a395: mov rdi, rax
    rdi = v6744;

    // 0x14193a398: mov r10, rax
    r10 = v6744;

    // 0x14193a3a2: mov rcx, rdi
    rcx = v6765;

    // 0x14193a3a9: mov rax, rdi
    rax = v6765;

    // 0x14193a3c0: mov r9, r10
    r9 = v6756;

    // 0x14193a3ca: mov rcx, r9
    rcx = v6812;

    // 0x14193a3d1: mov rdi, r9
    rdi = v6812;

    // 0x14193a40f: mov r8, r10
    r8 = v6756;

    // 0x14193a419: mov rcx, r8
    rcx = v6908;

    // 0x14193a420: mov r9, r8
    r9 = v6908;

    // 0x14193a44f: mov r9, r10
    r9 = v6756;

    // 0x14193a459: mov rcx, r9
    rcx = v6978;

    // 0x14193a460: mov r10, r9
    r10 = v6978;

    // 0x14193a4bf: mov rdi, rax
    rdi = v7130;

    // 0x14193a4c2: mov r10, rax
    r10 = v7130;

    // 0x14193a4cc: mov rcx, rdi
    rcx = v7145;

    // 0x14193a4d3: mov rax, rdi
    rax = v7145;

    // 0x14193a4ea: mov r9, r10
    r9 = v7136;

    // 0x14193a4f4: mov rcx, r9
    rcx = v7192;

    // 0x14193a4fb: mov rdi, r9
    rdi = v7192;

    // 0x14193a51a: mov r8, r10
    r8 = v7136;

    // 0x14193a524: mov rcx, r8
    rcx = v7247;

    // 0x14193a52b: mov r9, r8
    r9 = v7247;

    // 0x14193a546: mov rcx, rax
    rcx = v7287;

    // 0x14193a55d: mov r15, rax
    r15 = v7287;

    // 0x14193a588: mov rax, r10
    rax = v7136;

    // 0x14193a599: mov rcx, r10
    rcx = v7402;

    // 0x14193a5a0: mov r11, r10
    r11 = v7402;

    // 0x14193a5b1: mov r12, qword ptr [rbp - 0x40]
    r12 = v3954;

    // 0x14193a5b5: or r8, r12
    r8 = v7442;

    // 0x14193a5e0: mov r11, rax
    r11 = v7382;

    // 0x14193a5ea: mov rcx, r11
    rcx = v7498;

    // 0x14193a5f1: mov r14, r11
    r14 = v7498;

    // 0x14193a623: or rdx, r9
    rdx = v7485;

    // 0x14193a626: or rdx, r8
    rdx = v7444;

    // 0x14193a637: mov rax, qword ptr [rbp - 0x78]
    rax = v3670;

    // 0x14193a63b: mov r11, rax
    r11 = v7606;

    // 0x14193a63e: xor r11, r9
    r11 = v7604;

    // 0x14193a645: mov rcx, r11
    rcx = v7617;

    // 0x14193a64c: mov r8, r11
    r8 = v7617;

    // 0x14193a660: mov r14, rax
    r14 = v7606;

    // 0x14193a663: xor r14, r10
    r14 = v7646;

    // 0x14193a66a: mov rcx, r14
    rcx = v7657;

    // 0x14193a671: mov rdi, r14
    rdi = v7657;

    // 0x14193a6a3: mov r10, rax
    r10 = v7606;

    // 0x14193a6a6: xor r10, r8
    r10 = v7724;

    // 0x14193a6ad: mov rcx, r10
    rcx = v7735;

    // 0x14193a6b4: mov r11, r10
    r11 = v7735;

    // 0x14193a6ed: mov r10, rax
    r10 = v7606;

    // 0x14193a6f0: mov rdx, rax
    rdx = v7606;

    // 0x14193a6f3: xor r10, r9
    r10 = v7811;

    // 0x14193a6fa: mov rcx, r10
    rcx = v7824;

    // 0x14193a701: mov r11, r10
    r11 = v7824;

    // 0x14193a72d: mov r10, rax
    r10 = v7885;

    // 0x14193a73e: mov r9, rdx
    r9 = v7815;

    // 0x14193a741: xor r9, r8
    r9 = v7905;

    // 0x14193a748: mov rcx, r9
    rcx = v7916;

    // 0x14193a74f: mov rax, r9
    rax = v7916;

    // 0x14193a763: mov r9, r15
    r9 = v7342;

    // 0x14193a770: mov rcx, rax
    rcx = v7965;

    // 0x14193a773: sub rcx, rsi
    rcx = v7984;

    // 0x14193a78d: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3101;

    // 0x14193a794: xor r8, rdi
    r8 = v8004;

    // 0x14193a79b: mov rcx, r8
    rcx = v8015;

    // 0x14193a7a2: mov rax, r8
    rax = v8015;

    // 0x14193a7b0: add r15, rsi
    r15 = v7791;

    // 0x14193a7be: mov rcx, rax
    rcx = v8067;

    // 0x14193a7d8: mov r13, qword ptr [rbp - 0x68]
    r13 = v7313;

    // 0x14193a7dc: sub r13, r15
    r13 = v8121;

    // 0x14193a802: mov rax, rcx
    rax = v8139;

    // 0x14193a805: sub rax, r15
    rax = v8169;

    // 0x14193a808: sub rax, r14
    rax = v8171;

    // 0x14193a815: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3017;

    // 0x14193a81c: xor rdi, rdx
    rdi = v8187;

    // 0x14193a823: mov rcx, rdi
    rcx = v8198;

    // 0x14193a82a: mov rsi, rdi
    rsi = v8198;

    // 0x14193a84f: imul r8, qword ptr [rbp - 0x48]
    r8 = v8229;

    // 0x14193a85e: mov rax, rsi
    rax = v8259;

    // 0x14193a861: sub rax, r15
    rax = v8278;

    // 0x14193a864: sub rax, r14
    rax = v8280;

    // 0x14193a877: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5751;

    // 0x14193a87b: imul rdi, rsi
    rdi = v8306;

    // 0x14193a87f: lea rcx, [r14 + r8]
    rcx = v8255;

    // 0x14193a88a: mov rax, r13
    rax = v8123;

    // 0x14193a8aa: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3030;

    // 0x14193a8b1: mov rax, r11
    rax = v8363;

    // 0x14193a8b4: xor rax, r12
    rax = t49;

    // 0x14193a8b7: imul rax, r12
    rax = t50;

    // 0x14193a8bb: mov rcx, rax
    rcx = v8374;

    // 0x14193a8be: shr rcx, 0x3c
    rcx = t51;

    // 0x14193a8c2: mov rbx, rax
    rbx = v8374;

    // 0x14193a8c5: shr rbx, 0x20
    rbx = t52;

    // 0x14193a8c9: shr rbx, cl
    rbx = t53;

    // 0x14193a8cc: xor rbx, rax
    rbx = t54;

    // 0x14193a8d9: mov rax, r11
    rax = v8363;

    // 0x14193a8dc: xor rax, r10
    rax = t55;

    // 0x14193a8df: imul rax, r10
    rax = t56;

    // 0x14193a8e3: mov rcx, rax
    rcx = v8421;

    // 0x14193a8e6: shr rcx, 0x3c
    rcx = t57;

    // 0x14193a8ea: mov rdx, rax
    rdx = v8421;

    // 0x14193a8ed: shr rdx, 0x20
    rdx = t58;

    // 0x14193a8f1: shr rdx, cl
    rdx = t59;

    // 0x14193a8f4: imul rbx, r12
    rbx = t60;

    // 0x14193a8f8: xor rdx, rax
    rdx = t61;

    // 0x14193a8fb: imul rdx, r10
    rdx = t62;

    // 0x14193a8ff: mov rax, qword ptr [rbp - 0x80]
    rax = v3972;

    // 0x14193a909: mov rax, qword ptr [rbp - 0x70]
    rax = v2820;

    // 0x14193a90d: mov rsi, qword ptr [rbp - 8]
    rsi = v2861;

    // 0x14193a91b: xor rbx, rdx
    rbx = t63;

    // 0x14193a92e: sete r12b
    r12 = t64;

    // 0x14193a93c: mov rbx, r11
    rbx = v8363;

    // 0x14193a93f: xor rbx, rax
    rbx = t65;

    // 0x14193a942: imul rbx, rax
    rbx = t66;

    // 0x14193a946: mov rcx, rbx
    rcx = v8548;

    // 0x14193a949: shr rcx, 0x3c
    rcx = t67;

    // 0x14193a94d: mov r10, rbx
    r10 = v8548;

    // 0x14193a950: shr r10, 0x20
    r10 = t68;

    // 0x14193a954: shr r10, cl
    r10 = t69;

    // 0x14193a95a: xor r10, rbx
    r10 = t70;

    // 0x14193a95d: imul r10, rax
    r10 = t71;

    // 0x14193a961: xor r10, rdx
    r10 = t72;

    // 0x14193a973: sete bl
    rbx = t73;

    // 0x14193a980: mov rax, r11
    rax = v8363;

    // 0x14193a983: xor rax, rsi
    rax = t74;

    // 0x14193a986: imul rax, rsi
    rax = t75;

    // 0x14193a98a: mov rcx, rax
    rcx = v8632;

    // 0x14193a98d: shr rcx, 0x3c
    rcx = t76;

    // 0x14193a991: mov r10, rax
    r10 = v8632;

    // 0x14193a994: shr r10, 0x20
    r10 = t77;

    // 0x14193a998: shr r10, cl
    r10 = t78;

    // 0x14193a99b: xor r10, rax
    r10 = t79;

    // 0x14193a99e: imul r10, rsi
    r10 = t80;

    // 0x14193a9a2: xor r10, rdx
    r10 = t81;

    // 0x14193a9b7: sete al
    rax = t82;

    // 0x14193a9ba: and eax, ebx
    rax = t83;

    // 0x14193a9bc: mov rbx, rax
    rbx = v8694;

    // 0x14193a9c9: xor r11, rax
    r11 = t84;

    // 0x14193a9cc: imul r11, rax
    r11 = t85;

    // 0x14193a9d0: mov rcx, r11
    rcx = v8712;

    // 0x14193a9d3: shr rcx, 0x3c
    rcx = t86;

    // 0x14193a9d7: mov rsi, r11
    rsi = v8712;

    // 0x14193a9da: shr rsi, 0x20
    rsi = t87;

    // 0x14193a9de: shr rsi, cl
    rsi = t88;

    // 0x14193a9e4: xor rsi, r11
    rsi = t89;

    // 0x14193a9e7: imul rsi, rax
    rsi = t90;

    // 0x14193a9eb: xor rsi, rdx
    rsi = t91;

    // 0x14193a9ee: add rsi, r13
    rsi = t92;

    // 0x14193a9f1: sub rsi, r14
    rsi = v8766;

    // 0x14193a9f4: sub rsi, r8
    rsi = t93;

    // 0x14193a9f7: sub rsi, rdi
    rsi = t94;

    // 0x14193a9fa: sub rsi, r9
    rsi = v8790;

    // 0x14193aa07: add rax, rsi
    rax = t95;

    // 0x14193aa1b: add r15, r9
    r15 = v8832;

    // 0x14193aa2f: mov r13, rbx
    r13 = v8741;

    // 0x14193aa32: add r12, rax
    r12 = v8850;

    // 0x14193aa4c: mov r10, qword ptr [rbp - 0x118]
    r10 = v2805;

    // 0x14193aa53: mov rsi, r10
    rsi = v8901;

    // 0x14193aa56: and rsi, rcx
    rsi = t96;

    // 0x14193aa5c: or rcx, rsi
    rcx = t97;

    // 0x14193aa69: mov rdi, rcx
    rdi = v8914;

    // 0x14193aa6c: imul rdi, rax
    rdi = t98;

    // 0x14193aa72: mov r8, qword ptr [rbp - 0x90]
    r8 = v7467;

    // 0x14193aa79: or r8, qword ptr [rbp - 0x98]
    r8 = v7360;

    // 0x14193aa83: mov r8, qword ptr [rbp - 0x18]
    r8 = v7562;

    // 0x14193aa8e: imul r8, rcx
    r8 = v8914;

    // 0x14193aa9c: imul rdx, r8
    rdx = t99;

    // 0x14193aaa0: add rdx, rdi
    rdx = t100;

    // 0x14193aaa3: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2820;

    // 0x14193aab3: or rdi, rsi
    rdi = t101;

    // 0x14193aac0: imul rsi, rcx
    rsi = t102;

    // 0x14193aace: imul rcx, r8
    rcx = t103;

    // 0x14193aad2: add rcx, rsi
    rcx = t104;

    // 0x14193aadf: imul r8, rdi
    r8 = t105;

    // 0x14193aae3: mov r9, rdi
    r9 = v9004;

    // 0x14193aae6: mov rsi, rdi
    rsi = v9004;

    // 0x14193aae9: imul rsi, rax
    rsi = t106;

    // 0x14193aaed: add rsi, rcx
    rsi = t107;

    // 0x14193aafa: imul r9, rdi
    r9 = t108;

    // 0x14193aafe: add r9, rcx
    r9 = t109;

    // 0x14193ab01: add r8, rcx
    r8 = t110;

    // 0x14193ab04: imul rax, r10
    rax = t111;

    // 0x14193ab08: add rax, rcx
    rax = t112;

    // 0x14193ab15: imul r14, r10
    r14 = t113;

    // 0x14193ab19: add r14, rcx
    r14 = t114;

    // 0x14193ab1c: imul rdi, r10
    rdi = t115;

    // 0x14193ab20: add rdi, rcx
    rdi = t116;

    // 0x14193ab23: add rcx, r10
    rcx = t117;

    // 0x14193ab2b: sub r9, rsi
    r9 = v9059;

    // 0x14193ab2e: sub r8, rsi
    r8 = v9067;

    // 0x14193ab31: sub rax, rsi
    rax = v9079;

    // 0x14193ab34: sub r14, rsi
    r14 = v9093;

    // 0x14193ab37: sub rdi, rsi
    rdi = v9105;

    // 0x14193ab3a: sub rcx, rsi
    rcx = v9113;

    // 0x14193ab3d: add rsi, rdx
    rsi = v8977;

    // 0x14193ab40: mov r11, qword ptr [rbp - 0x10]
    r11 = v7885;

    // 0x14193ab48: sub r8, r9
    r8 = v9133;

    // 0x14193ab4b: sub rax, r9
    rax = v9141;

    // 0x14193ab4e: sub r14, r9
    r14 = v9149;

    // 0x14193ab51: sub rdi, r9
    rdi = v9157;

    // 0x14193ab54: sub rcx, r9
    rcx = v9165;

    // 0x14193ab57: add rsi, r9
    rsi = v9173;

    // 0x14193ab5a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8103;

    // 0x14193ab62: sub rax, r8
    rax = v9195;

    // 0x14193ab65: sub r14, r8
    r14 = v9203;

    // 0x14193ab68: sub rdi, r8
    rdi = v9211;

    // 0x14193ab6b: sub rcx, r8
    rcx = v9219;

    // 0x14193ab6e: add rsi, r8
    rsi = v9227;

    // 0x14193ab71: mov r10, qword ptr [rbp - 0x48]
    r10 = v3465;

    // 0x14193ab75: imul rax, r10
    rax = v9241;

    // 0x14193ab79: sub r14, rax
    r14 = t118;

    // 0x14193ab7c: sub rdi, rax
    rdi = t119;

    // 0x14193ab7f: sub rcx, rax
    rcx = t120;

    // 0x14193ab82: add rsi, rax
    rsi = t121;

    // 0x14193ab85: mov r15, qword ptr [rbp - 0x38]
    r15 = v5751;

    // 0x14193ab89: imul r14, r15
    r14 = v9287;

    // 0x14193ab8d: sub rdi, r14
    rdi = t122;

    // 0x14193ab90: sub rcx, r14
    rcx = t123;

    // 0x14193ab93: add rsi, r14
    rsi = t124;

    // 0x14193ab96: mov r14, qword ptr [rbp - 0x30]
    r14 = v8489;

    // 0x14193ab9e: sub rcx, rdi
    rcx = v9333;

    // 0x14193aba1: add rsi, rdi
    rsi = v9341;

    // 0x14193aba8: add rsi, rcx
    rsi = v9363;

    // 0x14193abab: mov rax, qword ptr [rbp - 0x108]
    rax = v2673;

    // 0x14193abb9: mov r12, rax
    r12 = v9383;

    // 0x14193abc6: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6756;

    // 0x14193abd1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7586;

    // 0x14193abe7: add rax, rcx
    rax = v9413;

    // 0x14193ac06: add rdx, rcx
    rdx = v9445;

    // 0x14193ac0d: add rax, rdx
    rax = v9429;

    // 0x14193ac10: sub rcx, rdx
    rcx = v9439;

    // 0x14193ac2b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3101;

    // 0x14193ac4e: mov r11, qword ptr [rbp - 0x138]
    r11 = v2965;

    // 0x14193ac55: imul r8, r11
    r8 = t125;

    // 0x14193ac63: imul r9, r11
    r9 = t126;

    // 0x14193ac67: add rdx, rdi
    rdx = v9479;

    // 0x14193ac6a: add rsi, rdi
    rsi = v9479;

    // 0x14193ac6d: add r8, rdi
    r8 = t127;

    // 0x14193ac70: add r9, rdi
    r9 = t128;

    // 0x14193ac73: add rdx, rcx
    rdx = v9511;

    // 0x14193ac76: add rsi, rcx
    rsi = v9519;

    // 0x14193ac79: add r8, rcx
    r8 = v9527;

    // 0x14193ac7c: add r9, rcx
    r9 = v9535;

    // 0x14193ac83: add rax, rcx
    rax = v9461;

    // 0x14193ac86: sub rdx, rcx
    rdx = v9543;

    // 0x14193ac89: sub rsi, rcx
    rsi = v9551;

    // 0x14193ac8c: sub r8, rcx
    r8 = v9559;

    // 0x14193ac8f: sub r9, rcx
    r9 = v9567;

    // 0x14193ac92: imul rdx, r10
    rdx = v9587;

    // 0x14193ac9c: sub r8, rdx
    r8 = t129;

    // 0x14193ac9f: sub r9, rdx
    r9 = t130;

    // 0x14193aca6: add rax, rsi
    rax = v9655;

    // 0x14193aca9: sub r8, rsi
    r8 = v9639;

    // 0x14193acac: sub r9, rsi
    r9 = v9647;

    // 0x14193acb3: add rax, r8
    rax = v9683;

    // 0x14193acb6: sub r9, r8
    r9 = v9675;

    // 0x14193acc1: add r9, rax
    r9 = v9687;

    // 0x14193acc4: mov rdi, r12
    rdi = v9407;

    // 0x14193accc: mov rbx, r13
    rbx = v8862;

    // 0x14193accf: or rbx, r14
    rbx = v9349;

    // 0x14193acdc: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2978;

    // 0x14193ace3: imul rax, rcx
    rax = t131;

    // 0x14193aceb: add rax, rcx
    rax = v9750;

    // 0x14193acee: mov r11, qword ptr [rbp - 0x110]
    r11 = v5711;

    // 0x14193ad03: mov cl, byte ptr [rbp - 0x50]
    rcx = t132;

    // 0x14193ad06: or cl, byte ptr [rbp - 0x60]
    rcx = t132;

    // 0x14193ad09: or cl, byte ptr [rbp - 0x58]
    rcx = t132;

    // 0x14193ad0f: mov r15, qword ptr [rbp - 0xa0]
    r15 = v8090;

    // 0x14193ad1d: mov rdx, rsi
    rdx = v9805;

    // 0x14193ad2d: mov r12, r11
    r12 = v9777;

    // 0x14193ad57: or rdx, rcx
    rdx = v9885;

    // 0x14193ad64: mov rax, rdx
    rax = v9892;

    // 0x14193ad6e: mov rcx, rax
    rcx = v9910;

    // 0x14193ad75: mov rdi, rax
    rdi = v9910;

    // 0x14193ad7c: shr rdi, cl
    rdi = v9925;

    // 0x14193ad93: mov rcx, rdx
    rcx = v9955;

    // 0x14193ad9a: mov rax, rdx
    rax = v9955;

    // 0x14193ade8: add rax, rsi
    rax = v10008;

    // 0x14193adeb: imul rax, qword ptr [rbp - 0x18]
    rax = v10037;

    // 0x14193adf3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7046;

    // 0x14193ae0d: mov r14, qword ptr [rbp - 0x148]
    r14 = v3004;

    // 0x14193ae1b: and rcx, r14
    rcx = t133;

    // 0x14193ae21: or rdi, rcx
    rdi = t134;

    // 0x14193ae24: mov r11, r15
    r11 = v9803;

    // 0x14193ae2e: mov rcx, r11
    rcx = v10129;

    // 0x14193ae35: mov rdx, r11
    rdx = v10129;

    // 0x14193ae45: mov rax, r15
    rax = v9803;

    // 0x14193ae4f: mov rcx, rax
    rcx = v10182;

    // 0x14193ae56: mov r15, rax
    r15 = v10182;

    // 0x14193ae5d: shr r15, cl
    r15 = v10197;

    // 0x14193ae71: imul rdi, r9
    rdi = t135;

    // 0x14193ae75: add rdi, rsi
    rdi = v10240;

    // 0x14193ae87: mov rcx, r15
    rcx = v10233;

    // 0x14193ae8e: add rcx, rsi
    rcx = v10260;

    // 0x14193ae91: sub rcx, rdi
    rcx = v10264;

    // 0x14193aeb4: add r15, rsi
    r15 = v10292;

    // 0x14193aeb7: sub r15, rdi
    r15 = v10300;

    // 0x14193aeba: sub r15, rax
    r15 = v10308;

    // 0x14193aeca: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4250;

    // 0x14193aed1: mov r11, qword ptr [rbp - 0x130]
    r11 = v4161;

    // 0x14193aed8: add rdx, r11
    rdx = v10336;

    // 0x14193aedb: mov r13, qword ptr [rbp - 0x120]
    r13 = v4259;

    // 0x14193aee2: add r13, r13
    r13 = v10346;

    // 0x14193aee5: mov rcx, rdx
    rcx = v10338;

    // 0x14193aee8: mov r10, rdx
    r10 = v10338;

    // 0x14193aeeb: sub rcx, r13
    rcx = v10356;

    // 0x14193aeee: add r12, rdi
    r12 = v10252;

    // 0x14193aef1: add r12, rax
    r12 = v10296;

    // 0x14193aef4: mov r13, qword ptr [rbp - 0x20]
    r13 = v8103;

    // 0x14193aefc: add r12, r15
    r12 = v10386;

    // 0x14193aeff: imul r9, r14
    r9 = t136;

    // 0x14193af03: add r9, rsi
    r9 = v10398;

    // 0x14193af06: sub r9, rdi
    r9 = v10402;

    // 0x14193af09: sub r9, rax
    r9 = v10410;

    // 0x14193af0c: sub r9, r15
    r9 = v10418;

    // 0x14193af0f: imul r9, qword ptr [rbp - 0x48]
    r9 = v10426;

    // 0x14193af14: add r12, r9
    r12 = v10434;

    // 0x14193af36: or rcx, rdx
    rcx = v10488;

    // 0x14193af43: mov r11, rcx
    r11 = v10495;

    // 0x14193af4a: add r11, rsi
    r11 = v10158;

    // 0x14193af4d: imul r10, r14
    r10 = t137;

    // 0x14193af51: add r10, rsi
    r10 = v10518;

    // 0x14193af54: imul r8, r14
    r8 = t138;

    // 0x14193af58: add r8, rsi
    r8 = v10530;

    // 0x14193af5b: add rsi, r14
    rsi = v10100;

    // 0x14193af5e: sub r11, rdi
    r11 = v10510;

    // 0x14193af61: sub r10, rdi
    r10 = v10522;

    // 0x14193af64: sub r8, rdi
    r8 = v10534;

    // 0x14193af67: sub rsi, rdi
    rsi = v10542;

    // 0x14193af6a: sub r11, rax
    r11 = v10550;

    // 0x14193af6d: sub r10, rax
    r10 = v10558;

    // 0x14193af70: sub r8, rax
    r8 = v10566;

    // 0x14193af73: sub rsi, rax
    rsi = v10574;

    // 0x14193af76: sub r11, r15
    r11 = v10582;

    // 0x14193af79: sub r10, r15
    r10 = v10590;

    // 0x14193af7c: sub r8, r15
    r8 = v10598;

    // 0x14193af7f: sub rsi, r15
    rsi = v10606;

    // 0x14193af82: sub r11, r9
    r11 = t139;

    // 0x14193af85: sub r10, r9
    r10 = t140;

    // 0x14193af88: sub r8, r9
    r8 = t141;

    // 0x14193af8b: sub rsi, r9
    rsi = t142;

    // 0x14193af8e: mov r15, qword ptr [rbp - 0x38]
    r15 = v5751;

    // 0x14193af92: imul r11, r15
    r11 = v10646;

    // 0x14193af96: add r12, r11
    r12 = t143;

    // 0x14193af99: sub r10, r11
    r10 = t144;

    // 0x14193af9c: sub r8, r11
    r8 = t145;

    // 0x14193af9f: sub rsi, r11
    rsi = t146;

    // 0x14193afa2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8467;

    // 0x14193afa6: imul r10, rdi
    r10 = v10692;

    // 0x14193afaa: add r12, r10
    r12 = t147;

    // 0x14193afad: sub r8, r10
    r8 = t148;

    // 0x14193afb0: sub rsi, r10
    rsi = t149;

    // 0x14193afb8: add r12, r8
    r12 = v10722;

    // 0x14193afbb: sub rsi, r8
    rsi = v10738;

    // 0x14193afc3: add rsi, r12
    rsi = v10750;

    // 0x14193afc6: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x14193afe8: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3017;

    // 0x14193afef: sub rdx, rsi
    rdx = v10795;

    // 0x14193affa: sub rax, rdx
    rax = v10813;

    // 0x14193b001: add rax, rdx
    rax = v10809;

    // 0x14193b004: add rsi, rax
    rsi = v10829;

    // 0x14193b00e: add rax, rsi
    rax = v10837;

    // 0x14193b023: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3043;

    // 0x14193b02a: imul rax, rdx
    rax = t150;

    // 0x14193b032: add rax, rdx
    rax = v10878;

    // 0x14193b047: mov r8, qword ptr [rbp - 0x158]
    r8 = v3056;

    // 0x14193b052: mov rax, qword ptr [rbp - 0x28]
    rax = v7586;

    // 0x14193b076: add rax, rdx
    rax = v10911;

    // 0x14193b08b: add rdx, rsi
    rdx = v10923;

    // 0x14193b08e: mov rdi, rdx
    rdi = v10951;

    // 0x14193b091: mov r9, qword ptr [rbp - 0x10]
    r9 = v7885;

    // 0x14193b099: sub rsi, rdi
    rsi = v10923;

    // 0x14193b09c: add r8, rsi
    r8 = v10967;

    // 0x14193b0a3: add rdi, rsi
    rdi = v10983;

    // 0x14193b0a6: sub r8, rsi
    r8 = v10975;

    // 0x14193b0a9: add rax, rdi
    rax = v10987;

    // 0x14193b0ac: sub rdx, rdi
    rdx = v10951;

    // 0x14193b0af: mov r14, qword ptr [rbp - 0x48]
    r14 = v3465;

    // 0x14193b0b3: mov rsi, r8
    rsi = v10995;

    // 0x14193b0ba: add rax, rsi
    rax = v11023;

    // 0x14193b0bd: sub rdx, rsi
    rdx = v11011;

    // 0x14193b0c0: or rbx, r15
    rbx = v10678;

    // 0x14193b0c7: add rdx, rax
    rdx = v11027;

    // 0x14193b0d2: mov r11, qword ptr [rbp - 0x18]
    r11 = v8949;

    // 0x14193b0d6: mov rdx, r11
    rdx = v11073;

    // 0x14193b0eb: mov rdi, rcx
    rdi = v10495;

    // 0x14193b10a: add rcx, rdi
    rcx = v11091;

    // 0x14193b11b: add rdi, rsi
    rdi = v11083;

    // 0x14193b11e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3069;

    // 0x14193b129: add rax, rdi
    rax = v11115;

    // 0x14193b13a: add rdx, rdi
    rdx = v11115;

    // 0x14193b13d: add rsi, rdi
    rsi = v11115;

    // 0x14193b140: mov rdi, rax
    rdi = v11129;

    // 0x14193b143: mov r10, qword ptr [rbp - 0x40]
    r10 = v3954;

    // 0x14193b14b: sub rdx, rdi
    rdx = v11143;

    // 0x14193b14e: mov r8, rdx
    r8 = v11167;

    // 0x14193b155: sub rax, rdi
    rax = v11129;

    // 0x14193b158: sub rax, r8
    rax = v11181;

    // 0x14193b15b: sub rsi, rdi
    rsi = v11151;

    // 0x14193b15e: sub rsi, r8
    rsi = v11197;

    // 0x14193b165: sub rax, rsi
    rax = v11189;

    // 0x14193b168: add rsi, r8
    rsi = v11177;

    // 0x14193b16f: sub rdx, rsi
    rdx = v11167;

    // 0x14193b172: sub rdx, rax
    rdx = v11237;

    // 0x14193b179: add rdi, rcx
    rdi = v11101;

    // 0x14193b17c: add rdi, rsi
    rdi = v11225;

    // 0x14193b17f: add rdi, rax
    rdi = v11233;

    // 0x14193b182: add rdi, rdx
    rdi = v11253;

    // 0x14193b18d: mov rax, qword ptr [rbp - 0xe8]
    rax = v6296;

    // 0x14193b194: imul r11, rax
    r11 = v11300;

    // 0x14193b1d6: mov r9, qword ptr [rbp - 0x78]
    r9 = v3670;

    // 0x14193b1da: mov rcx, r9
    rcx = v11346;

    // 0x14193b1e1: add rcx, rax
    rcx = v11338;

    // 0x14193b204: add r9, rax
    r9 = v11338;

    // 0x14193b207: add r8, rax
    r8 = v11338;

    // 0x14193b20a: mov r11, qword ptr [rbp - 0x168]
    r11 = v3082;

    // 0x14193b211: imul rdx, r11
    rdx = t151;

    // 0x14193b215: add rdx, rax
    rdx = t152;

    // 0x14193b222: imul r10, r11
    r10 = t153;

    // 0x14193b226: add r10, rax
    r10 = t154;

    // 0x14193b229: imul rsi, r11
    rsi = t155;

    // 0x14193b22d: add rsi, rax
    rsi = t156;

    // 0x14193b230: add rax, r11
    rax = t157;

    // 0x14193b233: sub r9, rcx
    r9 = v11378;

    // 0x14193b236: sub r8, rcx
    r8 = v11386;

    // 0x14193b239: sub rdx, rcx
    rdx = v11400;

    // 0x14193b23c: sub r10, rcx
    r10 = v11414;

    // 0x14193b23f: sub rsi, rcx
    rsi = v11426;

    // 0x14193b242: sub rax, rcx
    rax = v11434;

    // 0x14193b245: add rcx, rdi
    rcx = v11324;

    // 0x14193b248: mov r11, qword ptr [rbp - 0x10]
    r11 = v7885;

    // 0x14193b250: sub r8, r9
    r8 = v11450;

    // 0x14193b253: sub rdx, r9
    rdx = v11458;

    // 0x14193b256: sub r10, r9
    r10 = v11466;

    // 0x14193b259: sub rsi, r9
    rsi = v11474;

    // 0x14193b25c: sub rax, r9
    rax = v11482;

    // 0x14193b25f: add rcx, r9
    rcx = v11490;

    // 0x14193b262: mov rbx, r13
    rbx = v10384;

    // 0x14193b269: sub rdx, r8
    rdx = v11512;

    // 0x14193b26c: sub r10, r8
    r10 = v11520;

    // 0x14193b26f: sub rsi, r8
    rsi = v11528;

    // 0x14193b272: sub rax, r8
    rax = v11536;

    // 0x14193b275: add rcx, r8
    rcx = v11544;

    // 0x14193b278: mov r9, r14
    r9 = v11019;

    // 0x14193b27b: imul rdx, r14
    rdx = v11558;

    // 0x14193b27f: sub r10, rdx
    r10 = t158;

    // 0x14193b282: sub rsi, rdx
    rsi = t159;

    // 0x14193b285: sub rax, rdx
    rax = t160;

    // 0x14193b288: add rcx, rdx
    rcx = t161;

    // 0x14193b28b: imul r10, r15
    r10 = v11604;

    // 0x14193b28f: sub rsi, r10
    rsi = t162;

    // 0x14193b292: sub rax, r10
    rax = t163;

    // 0x14193b295: add rcx, r10
    rcx = t164;

    // 0x14193b298: mov r13, qword ptr [rbp - 0x30]
    r13 = v8489;

    // 0x14193b2a0: sub rax, rsi
    rax = v11648;

    // 0x14193b2a3: add rcx, rsi
    rcx = v11656;

    // 0x14193b2a6: mov r14, qword ptr [rbp - 8]
    r14 = v8862;

    // 0x14193b2ae: add rcx, rax
    rcx = v11678;

    // 0x14193b2ca: mov r10, qword ptr [rbp - 0x28]
    r10 = v7586;

    // 0x14193b2d2: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7965;

    // 0x14193b2d9: sub rdx, rcx
    rdx = v11727;

    // 0x14193b2ed: add rax, rcx
    rax = v11723;

    // 0x14193b2f0: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7313;

    // 0x14193b2f4: sub rsi, rax
    rsi = v11759;

    // 0x14193b308: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8139;

    // 0x14193b30f: sub rdx, rax
    rdx = v11783;

    // 0x14193b312: sub rdx, rcx
    rdx = v11785;

    // 0x14193b315: mov rdi, rcx
    rdi = v11779;

    // 0x14193b325: imul rcx, r9
    rcx = v11805;

    // 0x14193b329: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8259;

    // 0x14193b330: sub rdx, rax
    rdx = v11817;

    // 0x14193b333: sub rdx, rdi
    rdx = v11819;

    // 0x14193b339: mov r8, rdx
    r8 = v11835;

    // 0x14193b349: add rcx, rdi
    rcx = v11813;

    // 0x14193b34c: imul rdx, r15
    rdx = v11847;

    // 0x14193b387: mov rsi, r10
    rsi = v11721;

    // 0x14193b392: add rcx, r8
    rcx = v11919;

    // 0x14193b3ab: add rsi, qword ptr [rbp - 0x170]
    rsi = v2991;

    // 0x14193b3bc: lea rax, [rdi + rcx]
    rax = v11972;

    // 0x14193b3c4: sub rdi, rax
    rdi = v11931;

    // 0x14193b3c7: mov r8, rbx
    r8 = v11552;

    // 0x14193b3ce: sub rdi, r8
    rdi = v11980;

    // 0x14193b3d1: mov r10, r8
    r10 = v11990;

    // 0x14193b3d4: add rdx, rdi
    rdx = v11958;

    // 0x14193b3d7: imul rdx, r9
    rdx = v12004;

    // 0x14193b3eb: imul r8, r15
    r8 = v12026;

    // 0x14193b3f9: sub rdi, rcx
    rdi = v12038;

    // 0x14193b40d: add rax, rsi
    rax = v11964;

    // 0x14193b410: add rax, r10
    rax = v12080;

    // 0x14193b419: add rax, rcx
    rax = v12104;

    // 0x14193b41c: add rax, r9
    rax = v12112;

    // 0x14193b43a: pop rbp
    rbp = v2057;

    // 0x142626f5d: mov rbp, rsp
    rbp = v12159;

    // 0x142626f67: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v10857;

    // 0x142626f76: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142626f7e: mov r8, qword ptr [r12 + 0x198]
    r8 = v11939;

    // 0x142626fab: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x142626fba: mov rcx, rsi
    rcx = v12239;

    // 0x142626fbd: mov r14, rsi
    r14 = v12239;

    // 0x142626fc0: sub rcx, r15
    rcx = t165;

    // 0x142626fc3: sub rcx, rdx
    rcx = t166;

    // 0x142626fd0: add rsi, rcx
    rsi = t167;

    // 0x142626fd7: mov r11, r9
    r11 = v12235;

    // 0x142626fde: add rdx, r15
    rdx = t168;

    // 0x142626fe1: add rdx, rsi
    rdx = v12288;

    // 0x142627009: mov rdi, rsi
    rdi = v12315;

    // 0x14262700f: mov r8, rdi
    r8 = v12323;

    // 0x142627016: lea rdi, [rsi + rax]
    rdi = v12194;

    // 0x14262701a: and rdi, r13
    rdi = t169;

    // 0x14262701d: mov r10, rax
    r10 = v12194;

    // 0x142627020: shr r10, 0x25
    r10 = t170;

    // 0x142627024: mov r9, rsi
    r9 = v12315;

    // 0x142627027: mov rbx, rsi
    rbx = v12315;

    // 0x142627032: add r10d, r9d
    r10 = t171;

    // 0x14262703a: seta sil
    rsi = t172;

    // 0x14262703e: mov rdi, qword ptr [r12]
    rdi = v8864;

    // 0x142627049: mov rdi, qword ptr [r12 + 8]
    rdi = v9375;

    // 0x142627055: mov rdi, qword ptr [r12 + 0x30]
    rdi = v9718;

    // 0x14262706d: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x14262707c: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142627088: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142627097: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v10770;

    // 0x1426270a6: mov r9, qword ptr [r12 + 0x100]
    r9 = v10888;

    // 0x1426270ae: mov rdi, qword ptr [r12 + 0x170]
    rdi = v11692;

    // 0x1426270d2: lea rdx, [rbx + rax]
    rdx = v12194;

    // 0x1426270d6: add rdx, 0x18
    rdx = t173;

    // 0x1426270e1: and rdx, r13
    rdx = t174;

    // 0x1426270e8: mov edi, r10d
    rdi = t171;

    // 0x1426270eb: adc edi, esi
    rdi = t175;

    // 0x1426270f4: sub rdx, r15
    rdx = t176;

    // 0x1426270f7: sub rdx, rcx
    rdx = t177;

    // 0x142627104: add r8, rdx
    r8 = t178;

    // 0x142627107: shl rdi, 0x25
    rdi = t179;

    // 0x14262710b: add r8, rdi
    r8 = t180;

    // 0x142627112: add rcx, r15
    rcx = t181;

    // 0x142627115: add rcx, r8
    rcx = v12646;

    // 0x142627126: add rax, rbx
    rax = v12194;

    // 0x142627129: add rax, 0x20
    rax = t182;

    // 0x14262712d: mov r11, r13
    r11 = v12319;

    // 0x142627130: and rax, r13
    rax = t183;

    // 0x142627137: adc r10d, esi
    r10 = t184;

    // 0x14262713a: shl r10, 0x25
    r10 = t185;

    // 0x14262713e: or r10, rax
    r10 = t186;

    // 0x142627145: sub r13, r10
    r13 = t187;

    // 0x142627148: sub r10, r14
    r10 = t188;

    // 0x14262714b: mov rax, rdi
    rax = v12664;

    // 0x142627160: mov rdx, r9
    rdx = v12513;

    // 0x14262716a: imul r8, r9
    r8 = t189;

    // 0x14262716e: mov r9, r8
    r9 = v12775;

    // 0x142627171: shr r9, 0x25
    r9 = t190;

    // 0x142627175: add r9d, eax
    r9 = t191;

    // 0x142627178: mov rcx, r8
    rcx = v12775;

    // 0x14262717b: and rcx, r11
    rcx = t192;

    // 0x14262717e: lea rax, [rdi + r8]
    rax = v12775;

    // 0x142627186: and rax, r11
    rax = t193;

    // 0x142627198: lea esi, [r9 + rcx]
    rsi = t191;

    // 0x14262719c: mov ecx, esi
    rcx = t191;

    // 0x14262719e: shr ecx, 0x1a
    rcx = t194;

    // 0x1426271a1: and ecx, 1
    rcx = t195;

    // 0x1426271b5: imul r11, rdx
    r11 = t196;

    // 0x1426271b9: shr r11, 0x3f
    r11 = t197;

    // 0x1426271c1: mov r14d, r11d
    r14 = t198;

    // 0x1426271c4: xor r14b, dil
    r14 = t199;

    // 0x1426271ca: xor r15b, cl
    r15 = t200;

    // 0x1426271cd: and r15b, r14b
    r15 = t201;

    // 0x1426271d0: xor r15b, cl
    r15 = t202;

    // 0x1426271d3: shl rsi, 0x25
    rsi = t203;

    // 0x1426271d7: or rsi, rax
    rsi = t204;

    // 0x1426271eb: mov rdx, rsi
    rdx = v12947;

    // 0x1426271ee: xor rdx, r12
    rdx = t205;

    // 0x1426271f1: imul rdx, r12
    rdx = t206;

    // 0x1426271f5: mov rcx, rdx
    rcx = v12976;

    // 0x1426271f8: shr rcx, 0x3c
    rcx = t207;

    // 0x1426271fc: mov rax, rdx
    rax = v12976;

    // 0x1426271ff: shr rax, 0x20
    rax = t208;

    // 0x142627203: shr rax, cl
    rax = t209;

    // 0x142627206: xor rax, rdx
    rax = t210;

    // 0x142627213: mov r11, rsi
    r11 = v12947;

    // 0x142627216: xor r11, rbx
    r11 = t211;

    // 0x142627219: imul r11, rbx
    r11 = t212;

    // 0x14262721d: mov rcx, r11
    rcx = v13023;

    // 0x142627220: shr rcx, 0x3c
    rcx = t213;

    // 0x142627224: mov rdx, r11
    rdx = v13023;

    // 0x142627227: shr rdx, 0x20
    rdx = t214;

    // 0x14262722b: shr rdx, cl
    rdx = t215;

    // 0x14262722e: imul rax, r12
    rax = t216;

    // 0x142627232: xor rdx, r11
    rdx = t217;

    // 0x142627235: imul rdx, rbx
    rdx = t218;

    // 0x142627239: xor rax, rdx
    rax = t219;

    // 0x142627246: mov rbx, rsi
    rbx = v12947;

    // 0x142627249: xor rbx, r11
    rbx = t220;

    // 0x14262724c: imul rbx, r11
    rbx = t221;

    // 0x142627250: mov rcx, rbx
    rcx = v13085;

    // 0x142627253: shr rcx, 0x3c
    rcx = t222;

    // 0x142627257: mov r12, rbx
    r12 = v13085;

    // 0x14262725a: shr r12, 0x20
    r12 = t223;

    // 0x14262725e: shr r12, cl
    r12 = t224;

    // 0x14262726b: xor rcx, rax
    rcx = t225;

    // 0x14262726e: xor r12, rbx
    r12 = t226;

    // 0x142627271: imul r12, r11
    r12 = t227;

    // 0x142627275: xor r12, rdx
    r12 = t228;

    // 0x142627282: xor rax, r12
    rax = t229;

    // 0x142627285: or rax, rcx
    rax = t230;

    // 0x142627292: xor rsi, r11
    rsi = t231;

    // 0x142627295: imul rsi, r11
    rsi = t232;

    // 0x142627299: mov rcx, rsi
    rcx = v13166;

    // 0x14262729c: shr rcx, 0x3c
    rcx = t233;

    // 0x1426272a0: mov rbx, rsi
    rbx = v13166;

    // 0x1426272a3: shr rbx, 0x20
    rbx = t234;

    // 0x1426272a7: shr rbx, cl
    rbx = t235;

    // 0x1426272aa: xor rbx, rsi
    rbx = t236;

    // 0x1426272ad: imul rbx, r11
    rbx = t237;

    // 0x1426272b1: xor rbx, rdx
    rbx = t238;

    // 0x1426272be: xor rcx, rbx
    rcx = t239;

    // 0x1426272c1: or rcx, rax
    rcx = t240;

    // 0x1426272c4: not r15b
    r15 = t241;

    // 0x1426272c7: setne al
    rax = t242;

    // 0x1426272ca: and al, r15b
    rax = t243;

    // 0x1426272cd: xor dil, al
    rdi = t244;

    // 0x1426272d0: and dil, r14b
    rdi = t245;

    // 0x1426272d3: xor dil, al
    rdi = t246;

    // 0x1426272d6: movzx eax, dil
    rax = t247;

    // 0x1426272de: imul r13, rax
    r13 = t248;

    // 0x1426272e2: add r13, r10
    r13 = t249;

    // 0x1426272f7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v12237;

    // 0x1426272fe: sub r12, rdx
    r12 = t250;

    // 0x142627301: mov rcx, r12
    rcx = v13301;

    // 0x142627304: sub rcx, rax
    rcx = t251;

    // 0x142627311: add rdi, rcx
    rdi = t252;

    // 0x142627325: sub rdx, rsi
    rdx = t253;

    // 0x14262732c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12664;

    // 0x142627330: add rdx, rcx
    rdx = v13335;

    // 0x142627333: add r8, rdx
    r8 = v12775;

    // 0x142627343: and r8, rsi
    r8 = t254;

    // 0x142627349: adc r9d, dword ptr [rbp - 0x80]
    r9 = t255;

    // 0x14262734d: mov esi, r9d
    rsi = t255;

    // 0x142627350: shr esi, 0x1a
    rsi = t256;

    // 0x142627353: and esi, 1
    rsi = t257;

    // 0x142627359: mov r13, qword ptr [rbp - 0x20]
    r13 = v12742;

    // 0x142627361: shl r9, 0x25
    r9 = t258;

    // 0x142627365: or r9, r8
    r9 = t259;

    // 0x142627370: mov r11, qword ptr [rbp - 8]
    r11 = v12889;

    // 0x142627374: xor r11b, r13b
    r11 = v13471;

    // 0x14262737a: xor dl, sil
    rdx = t260;

    // 0x142627387: mov rbx, r9
    rbx = v13450;

    // 0x14262738a: xor rbx, r8
    rbx = t261;

    // 0x14262738d: imul rbx, r8
    rbx = t262;

    // 0x142627391: mov rcx, rbx
    rcx = v13500;

    // 0x142627394: shr rcx, 0x3c
    rcx = t263;

    // 0x142627398: mov r10, rbx
    r10 = v13500;

    // 0x14262739b: shr r10, 0x20
    r10 = t264;

    // 0x14262739f: shr r10, cl
    r10 = t265;

    // 0x1426273a2: and dl, r11b
    rdx = t266;

    // 0x1426273a5: xor dl, sil
    rdx = t267;

    // 0x1426273a8: xor r10, rbx
    r10 = t268;

    // 0x1426273ab: imul r10, r8
    r10 = t269;

    // 0x1426273b9: mov rbx, r9
    rbx = v13450;

    // 0x1426273bc: xor rbx, rsi
    rbx = t270;

    // 0x1426273bf: imul rbx, rsi
    rbx = t271;

    // 0x1426273c3: mov rcx, rbx
    rcx = v13565;

    // 0x1426273c6: shr rcx, 0x3c
    rcx = t272;

    // 0x1426273ca: mov r8, rbx
    r8 = v13565;

    // 0x1426273cd: shr r8, 0x20
    r8 = t273;

    // 0x1426273d1: shr r8, cl
    r8 = t274;

    // 0x1426273d4: xor r8, rbx
    r8 = t275;

    // 0x1426273d7: imul r8, rsi
    r8 = t276;

    // 0x1426273db: xor r8, r10
    r8 = t277;

    // 0x1426273e8: mov r14, r9
    r14 = v13450;

    // 0x1426273eb: xor r14, rbx
    r14 = t278;

    // 0x1426273ee: imul r14, rbx
    r14 = t279;

    // 0x1426273f2: mov rcx, r14
    rcx = v13623;

    // 0x1426273f5: shr rcx, 0x3c
    rcx = t280;

    // 0x1426273f9: mov rsi, r14
    rsi = v13623;

    // 0x1426273fc: shr rsi, 0x20
    rsi = t281;

    // 0x142627400: shr rsi, cl
    rsi = t282;

    // 0x14262740d: xor r15, r8
    r15 = t283;

    // 0x142627410: xor rsi, r14
    rsi = t284;

    // 0x142627413: imul rsi, rbx
    rsi = t285;

    // 0x142627417: xor rsi, r10
    rsi = t286;

    // 0x142627424: xor r9, r8
    r9 = t287;

    // 0x142627427: imul r9, r8
    r9 = t288;

    // 0x14262742b: mov rcx, r9
    rcx = v13688;

    // 0x14262742e: shr rcx, 0x3c
    rcx = t289;

    // 0x142627432: mov rbx, r9
    rbx = v13688;

    // 0x142627435: shr rbx, 0x20
    rbx = t290;

    // 0x142627439: shr rbx, cl
    rbx = t291;

    // 0x142627446: xor rcx, rsi
    rcx = t292;

    // 0x142627449: or rcx, r15
    rcx = t293;

    // 0x14262744c: xor rbx, r9
    rbx = t294;

    // 0x14262744f: imul rbx, r8
    rbx = t295;

    // 0x142627453: xor rbx, r10
    rbx = t296;

    // 0x142627460: xor rsi, rbx
    rsi = t297;

    // 0x142627463: or rsi, rcx
    rsi = t298;

    // 0x142627466: not dl
    rdx = t299;

    // 0x142627468: setne cl
    rcx = t300;

    // 0x14262746b: and cl, dl
    rcx = t301;

    // 0x14262746d: mov rdx, r13
    rdx = v13464;

    // 0x142627470: xor dl, cl
    rdx = t302;

    // 0x142627472: and dl, r11b
    rdx = t303;

    // 0x142627475: mov r15, qword ptr [rbp - 0x78]
    r15 = v13337;

    // 0x142627479: add rax, r15
    rax = t304;

    // 0x142627486: add rsi, rax
    rsi = t305;

    // 0x142627489: xor dl, cl
    rdx = t306;

    // 0x14262748f: mov eax, edx
    rax = t307;

    // 0x142627491: not al
    rax = t308;

    // 0x142627493: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13263;

    // 0x142627497: or cl, al
    rcx = t309;

    // 0x142627499: movzx r9d, cl
    r9 = t310;

    // 0x14262749d: and r9d, 1
    r9 = t311;

    // 0x1426274a1: imul rdi, r9
    rdi = t312;

    // 0x1426274a5: add rsi, rdi
    rsi = t313;

    // 0x1426274b2: imul r11, qword ptr [rbp - 0xc8]
    r11 = t314;

    // 0x1426274ba: mov rcx, r11
    rcx = v13872;

    // 0x1426274bd: shr rcx, 0x25
    rcx = t315;

    // 0x1426274c1: add ecx, dword ptr [rbp - 0x38]
    rcx = t316;

    // 0x1426274c4: mov rdi, rcx
    rdi = v13886;

    // 0x1426274c7: mov r10, qword ptr [rbp - 0x28]
    r10 = v12235;

    // 0x1426274d3: mov r14, qword ptr [rbp - 0xb8]
    r14 = v12363;

    // 0x1426274da: lea rcx, [r11 + r14]
    rcx = v13872;

    // 0x1426274e8: and rcx, rax
    rcx = t317;

    // 0x1426274eb: lea rdx, [r11 + r14]
    rdx = v13872;

    // 0x1426274ef: add rdx, 0x18
    rdx = t318;

    // 0x1426274fa: and rdx, rax
    rdx = t319;

    // 0x142627503: seta bl
    rbx = t320;

    // 0x142627509: mov esi, edi
    rsi = t316;

    // 0x14262750b: mov r8, rdi
    r8 = v13894;

    // 0x142627512: adc esi, ebx
    rsi = t321;

    // 0x14262751a: shl rsi, 0x25
    rsi = t322;

    // 0x14262751e: or rsi, rdx
    rsi = t323;

    // 0x142627525: sub rax, rsi
    rax = t324;

    // 0x14262752f: sub rsi, r13
    rsi = t325;

    // 0x142627532: imul rax, r9
    rax = t326;

    // 0x142627536: add rax, rsi
    rax = t327;

    // 0x142627543: mov rdi, qword ptr [rbp - 0x48]
    rdi = v12196;

    // 0x14262754a: sub r12, rdx
    r12 = t328;

    // 0x142627557: add rsi, r12
    rsi = t329;

    // 0x14262755a: add rdx, r15
    rdx = t330;

    // 0x142627567: add r12, rdx
    r12 = t331;

    // 0x14262756a: imul rsi, r9
    rsi = t332;

    // 0x14262756e: mov rdx, r12
    rdx = v14095;

    // 0x142627571: add rdx, rsi
    rdx = t333;

    // 0x142627584: mov r12, r10
    r12 = v13896;

    // 0x142627587: lea rdx, [r11 + r14]
    rdx = v13872;

    // 0x14262758b: add rdx, 0x26
    rdx = t334;

    // 0x142627599: and rdx, rax
    rdx = t335;

    // 0x14262759f: mov ecx, r8d
    rcx = t316;

    // 0x1426275a2: adc ecx, ebx
    rcx = t336;

    // 0x1426275a4: shl rcx, 0x25
    rcx = t337;

    // 0x1426275a8: or rcx, rdx
    rcx = t338;

    // 0x1426275af: sub r11, rcx
    r11 = t339;

    // 0x1426275b2: sub rcx, r13
    rcx = t340;

    // 0x1426275b5: imul r11, r9
    r11 = t341;

    // 0x1426275b9: add r11, rcx
    r11 = t342;

    // 0x1426275c9: mov r8, qword ptr [rbp - 0x18]
    r8 = v12474;

    // 0x1426275e8: imul rsi, r9
    rsi = t343;

    // 0x1426275ec: mov rdx, r8
    rdx = v14240;

    // 0x142627602: add rax, rsi
    rax = t344;

    // 0x142627605: mov r10, rax
    r10 = v14310;

    // 0x142627631: mov rdi, rcx
    rdi = v14331;

    // 0x142627634: mov r14, rcx
    r14 = v14331;

    // 0x142627637: xor rdi, rsi
    rdi = v14335;

    // 0x14262763e: mov rcx, rdi
    rcx = v14348;

    // 0x142627645: mov rdx, rdi
    rdx = v14348;

    // 0x142627678: mov rsi, r14
    rsi = v14339;

    // 0x14262767b: xor rsi, rax
    rsi = v14417;

    // 0x142627682: mov rcx, rsi
    rcx = v14428;

    // 0x142627689: mov r9, rsi
    r9 = v14428;

    // 0x14262769d: mov r8, r14
    r8 = v14339;

    // 0x1426276a0: xor r8, rdi
    r8 = v14457;

    // 0x1426276a7: mov rcx, r8
    rcx = v14468;

    // 0x1426276ae: mov rbx, r8
    rbx = v14468;

    // 0x1426276e7: mov rsi, r14
    rsi = v14339;

    // 0x1426276ea: xor rsi, rax
    rsi = v14535;

    // 0x1426276f1: mov rcx, rsi
    rcx = v14557;

    // 0x1426276f8: mov r8, rsi
    r8 = v14557;

    // 0x142627725: mov r10, r12
    r10 = v14147;

    // 0x142627756: mov r8, r14
    r8 = v14339;

    // 0x142627759: xor r8, rdi
    r8 = v14689;

    // 0x142627760: mov rcx, r8
    rcx = v14700;

    // 0x142627767: mov rbx, r8
    rbx = v14700;

    // 0x1426277a7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v12530;

    // 0x1426277b5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v12664;

    // 0x1426277bd: mov r15, rdi
    r15 = v14808;

    // 0x1426277c5: mov r9, rcx
    r9 = v14795;

    // 0x1426277c8: mov r12, rcx
    r12 = v14795;

    // 0x1426277d2: mov r14, r9
    r14 = v14841;

    // 0x1426277e5: mov r8, r15
    r8 = v14820;

    // 0x1426277e8: mov r13, r15
    r13 = v14820;

    // 0x142627814: or rdx, r14
    rdx = v14944;

    // 0x14262781d: mov r9, r12
    r9 = v14839;

    // 0x14262782b: mov r14, r13
    r14 = v14874;

    // 0x14262787b: or rdx, rcx
    rdx = v15086;

    // 0x142627888: mov r8, rdx
    r8 = v15102;

    // 0x14262788b: xor r8, rsi
    r8 = v15109;

    // 0x142627892: mov rcx, r8
    rcx = v15120;

    // 0x142627899: mov rdi, r8
    rdi = v15120;

    // 0x1426278b0: mov rbx, rdx
    rbx = v15102;

    // 0x1426278b3: xor rbx, r8
    rbx = v15156;

    // 0x1426278ba: mov rcx, rbx
    rcx = v15167;

    // 0x1426278c1: mov r9, rbx
    r9 = v15167;

    // 0x1426278e0: mov rcx, r9
    rcx = v15211;

    // 0x1426278e3: sub rcx, rax
    rcx = v15229;

    // 0x1426278fd: mov r14, rdx
    r14 = v15102;

    // 0x142627900: xor r14, rbx
    r14 = v15249;

    // 0x142627907: mov rcx, r14
    rcx = v15260;

    // 0x14262790e: mov rsi, r14
    rsi = v15260;

    // 0x14262792c: mov r14, rdx
    r14 = v15102;

    // 0x14262792f: xor r14, rbx
    r14 = v15307;

    // 0x142627936: mov rcx, r14
    rcx = v15318;

    // 0x14262793d: mov r15, r14
    r15 = v15318;

    // 0x14262797e: xor rdx, rbx
    rdx = v15399;

    // 0x142627985: mov rcx, rdx
    rcx = v15408;

    // 0x14262798c: mov r14, rdx
    r14 = v15408;

    // 0x1426279bf: add r9, rax
    r9 = v14789;

    // 0x1426279cc: mov r8, qword ptr [rbp - 0xa8]
    r8 = v12448;

    // 0x1426279d3: mov rsi, r8
    rsi = v15501;

    // 0x1426279dd: mov rcx, rsi
    rcx = v15512;

    // 0x1426279e4: mov rax, rsi
    rax = v15512;

    // 0x1426279f8: mov rbx, r8
    rbx = v15501;

    // 0x142627a02: mov rcx, rbx
    rcx = v15552;

    // 0x142627a09: mov r14, rbx
    r14 = v15552;

    // 0x142627a3b: mov rdi, r8
    rdi = v15501;

    // 0x142627a45: mov rcx, rdi
    rcx = v15630;

    // 0x142627a4c: mov rbx, rdi
    rbx = v15630;

    // 0x142627a53: shr rbx, cl
    rbx = v15645;

    // 0x142627a77: mov rbx, r8
    rbx = v15501;

    // 0x142627a81: mov rcx, rbx
    rcx = v15697;

    // 0x142627a88: mov r14, rbx
    r14 = v15697;

    // 0x142627aac: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12196;

    // 0x142627ac1: mov rdx, r8
    rdx = v15780;

    // 0x142627ac4: sub rdx, r9
    rdx = v15782;

    // 0x142627ae7: mov rcx, rax
    rcx = v15814;

    // 0x142627b01: imul rdi, qword ptr [rbp - 0xc0]
    rdi = t345;

    // 0x142627b09: lea rsi, [rax + rdi]
    rsi = v15831;

    // 0x142627b0d: and rsi, rbx
    rsi = t346;

    // 0x142627b14: shr rdi, 0x25
    rdi = t347;

    // 0x142627b1b: adc edi, eax
    rdi = t348;

    // 0x142627b1d: shl rdi, 0x25
    rdi = t349;

    // 0x142627b21: or rdi, rsi
    rdi = t350;

    // 0x142627b2e: mov rax, rdi
    rax = v15882;

    // 0x142627b31: xor rax, rsi
    rax = t351;

    // 0x142627b34: imul rax, rsi
    rax = t352;

    // 0x142627b38: mov rcx, rax
    rcx = v15900;

    // 0x142627b3b: shr rcx, 0x3c
    rcx = t353;

    // 0x142627b3f: mov r14, rax
    r14 = v15900;

    // 0x142627b42: shr r14, 0x20
    r14 = t354;

    // 0x142627b46: shr r14, cl
    r14 = t355;

    // 0x142627b49: xor r14, rax
    r14 = t356;

    // 0x142627b56: mov r15, rdi
    r15 = v15882;

    // 0x142627b59: xor r15, r12
    r15 = t357;

    // 0x142627b5c: imul r15, r12
    r15 = t358;

    // 0x142627b60: mov rcx, r15
    rcx = v15947;

    // 0x142627b63: shr rcx, 0x3c
    rcx = t359;

    // 0x142627b67: mov rax, r15
    rax = v15947;

    // 0x142627b6a: shr rax, 0x20
    rax = t360;

    // 0x142627b6e: shr rax, cl
    rax = t361;

    // 0x142627b71: imul r14, rsi
    r14 = t362;

    // 0x142627b75: xor rax, r15
    rax = t363;

    // 0x142627b78: imul rax, r12
    rax = t364;

    // 0x142627b7c: xor r14, rax
    r14 = t365;

    // 0x142627b96: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12664;

    // 0x142627b9a: mov rbx, qword ptr [rbp - 8]
    rbx = v13898;

    // 0x142627ba2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v14117;

    // 0x142627bad: mov r10, qword ptr [rbp - 0x58]
    r10 = v14132;

    // 0x142627bbe: mov rbx, rcx
    rbx = v16015;

    // 0x142627bc1: sete r15b
    r15 = t366;

    // 0x142627bcf: mov r10, rdi
    r10 = v15882;

    // 0x142627bd2: xor r10, rsi
    r10 = t367;

    // 0x142627bd5: imul r10, rsi
    r10 = t368;

    // 0x142627bd9: mov rcx, r10
    rcx = v16088;

    // 0x142627bdc: shr rcx, 0x3c
    rcx = t369;

    // 0x142627be0: mov r14, r10
    r14 = v16088;

    // 0x142627be3: shr r14, 0x20
    r14 = t370;

    // 0x142627be7: shr r14, cl
    r14 = t371;

    // 0x142627bea: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14387;

    // 0x142627bee: mov r12, qword ptr [rbp - 0x60]
    r12 = v14617;

    // 0x142627bf6: xor r14, r10
    r14 = t372;

    // 0x142627bf9: imul r14, rsi
    r14 = t373;

    // 0x142627bfd: xor r14, rax
    r14 = t374;

    // 0x142627c0f: sete sil
    rsi = t375;

    // 0x142627c13: mov rbx, rsi
    rbx = v16167;

    // 0x142627c20: mov r10, rdi
    r10 = v15882;

    // 0x142627c23: xor r10, rsi
    r10 = t376;

    // 0x142627c26: imul r10, rsi
    r10 = t377;

    // 0x142627c2a: mov rcx, r10
    rcx = v16182;

    // 0x142627c2d: shr rcx, 0x3c
    rcx = t378;

    // 0x142627c31: mov r14, r10
    r14 = v16182;

    // 0x142627c34: shr r14, 0x20
    r14 = t379;

    // 0x142627c38: shr r14, cl
    r14 = t380;

    // 0x142627c3b: xor r14, r10
    r14 = t381;

    // 0x142627c3e: imul r14, rsi
    r14 = t382;

    // 0x142627c42: xor r14, rax
    r14 = t383;

    // 0x142627c55: sete r10b
    r10 = t384;

    // 0x142627c59: mov r14, qword ptr [rbp - 0x28]
    r14 = v12235;

    // 0x142627c6d: xor rdi, rsi
    rdi = t385;

    // 0x142627c70: imul rdi, rsi
    rdi = t386;

    // 0x142627c74: mov rcx, rdi
    rcx = v16273;

    // 0x142627c77: shr rcx, 0x3c
    rcx = t387;

    // 0x142627c7b: mov r11, rdi
    r11 = v16273;

    // 0x142627c7e: shr r11, 0x20
    r11 = t388;

    // 0x142627c82: shr r11, cl
    r11 = t389;

    // 0x142627c85: xor r11, rdi
    r11 = t390;

    // 0x142627c88: imul r11, rsi
    r11 = t391;

    // 0x142627c8c: xor r11, rax
    r11 = t392;

    // 0x142627c93: mov rcx, r11
    rcx = v16313;

    // 0x142627c96: sub rcx, r9
    rcx = v16331;

    // 0x142627c99: sub rcx, rdx
    rcx = v16333;

    // 0x142627ca6: add rax, rcx
    rax = t393;

    // 0x142627ca9: add rdx, r9
    rdx = v15491;

    // 0x142627cac: and r13d, r10d
    r13 = t394;

    // 0x142627cb5: movzx ecx, byte ptr [rbp - 0x20]
    rcx = t395;

    // 0x142627cb9: mov r15, r14
    r15 = v16248;

    // 0x142627cbf: mov rdi, rcx
    rdi = v16394;

    // 0x142627cc2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13263;

    // 0x142627ccb: mov rcx, rbx
    rcx = v16412;

    // 0x142627cce: mov rsi, rax
    rsi = v16351;

    // 0x142627cd5: mov r12, r13
    r12 = v16375;

    // 0x142627cd8: add rdx, rsi
    rdx = v16423;

    // 0x142627cdb: sub rax, rsi
    rax = v16351;

    // 0x142627ce8: sub rsi, rdx
    rsi = v16445;

    // 0x142627cef: mov rbx, rdi
    rbx = v16401;

    // 0x142627cf2: add rdx, rsi
    rdx = v16455;

    // 0x142627cf5: sub rax, rsi
    rax = v16437;

    // 0x142627cf8: sub r8, rdx
    r8 = v15780;

    // 0x142627cff: mov r11, r15
    r11 = v16405;

    // 0x142627d06: sub rax, r8
    rax = v16469;

    // 0x142627d09: add rdx, qword ptr [rbp - 0xd0]
    rdx = v12409;

    // 0x142627d10: add rdx, r8
    rdx = v16510;

    // 0x142627d17: mov r13, rcx
    r13 = v16419;

    // 0x142627d1a: add rdx, rax
    rdx = v16518;

    // 0x142627d2b: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v12422;

    // 0x142627d32: imul r8, rcx
    r8 = t396;

    // 0x142627d36: mov r15, qword ptr [rbp - 0x10]
    r15 = v15762;

    // 0x142627d3a: mov rsi, r15
    rsi = v16550;

    // 0x142627d4b: mov rax, rsi
    rax = v16554;

    // 0x142627d52: add rax, r8
    rax = v16546;

    // 0x142627d5d: imul rdi, rcx
    rdi = t397;

    // 0x142627d61: add rdi, qword ptr [rbp - 0xb0]
    rdi = t398;

    // 0x142627d72: mov r14, qword ptr [rbp - 0x48]
    r14 = v12196;

    // 0x142627d79: add rdi, r8
    rdi = t399;

    // 0x142627d86: add r9, rdi
    r9 = t400;

    // 0x142627d93: imul r8, rcx
    r8 = t401;

    // 0x142627d97: imul rcx, r10
    rcx = t402;

    // 0x142627d9b: add r8, rsi
    r8 = v16623;

    // 0x142627d9e: mov rdi, r12
    rdi = v16427;

    // 0x142627da5: sub rsi, rdi
    rsi = v16574;

    // 0x142627da8: add r9, rsi
    r9 = v16613;

    // 0x142627dab: add rcx, rsi
    rcx = v16627;

    // 0x142627db2: add rdi, r9
    rdi = v16669;

    // 0x142627db5: sub rcx, r9
    rcx = v16661;

    // 0x142627db8: add rax, rdi
    rax = v16566;

    // 0x142627dbb: sub r8, rdi
    r8 = v16631;

    // 0x142627dc2: add rax, rcx
    rax = v16689;

    // 0x142627dc5: sub r8, rcx
    r8 = v16697;

    // 0x142627dcc: add r8, rax
    r8 = v16709;

    // 0x142627dd9: mov rax, qword ptr [rbp - 0x120]
    rax = v12435;

    // 0x142627de6: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14749;

    // 0x142627e0a: mov r11, qword ptr [rbp - 0x118]
    r11 = v10778;

    // 0x142627e1c: or rsi, qword ptr [rbp - 0x18]
    rsi = v16800;

    // 0x142627e20: mov r8, rsi
    r8 = v16802;

    // 0x142627e35: add rdx, rdi
    rdx = v16741;

    // 0x142627e69: add rax, r9
    rax = v16837;

    // 0x142627e6c: add r8, rdi
    r8 = v16831;

    // 0x142627e6f: add rax, rdi
    rax = v16856;

    // 0x142627e72: mov r10, r12
    r10 = v16427;

    // 0x142627e75: mov rcx, r12
    rcx = v16427;

    // 0x142627e78: or rcx, r15
    rcx = v16550;

    // 0x142627e7b: mov r12, r15
    r12 = v16550;

    // 0x142627e7e: mov rdi, r8
    rdi = v16864;

    // 0x142627e85: sub rax, rdi
    rax = v16872;

    // 0x142627e95: add rdx, rdi
    rdx = v16895;

    // 0x142627e98: sub r8, rdi
    r8 = v16864;

    // 0x142627ea3: add rdx, r9
    rdx = v16944;

    // 0x142627ea6: sub r8, r9
    r8 = v16925;

    // 0x142627ea9: mov r14, r13
    r14 = v16530;

    // 0x142627eac: mov r15, qword ptr [rbp - 0x28]
    r15 = v16405;

    // 0x142627eb0: or r14, r15
    r14 = v16966;

    // 0x142627eb7: add r8, rdx
    r8 = v16948;

    // 0x142627ebe: mov rdx, r10
    rdx = v16880;

    // 0x142627ec5: mov rax, qword ptr [rbp - 0xa8]
    rax = v12448;

    // 0x142627eec: add rdx, rax
    rdx = v17011;

    // 0x142627eef: mov r9, qword ptr [rbp - 0x58]
    r9 = v16060;

    // 0x142627ef6: add r9, rdi
    r9 = v17039;

    // 0x142627efd: add rdx, r9
    rdx = v17029;

    // 0x142627f00: sub rdi, r9
    rdi = v17019;

    // 0x142627f07: add rax, rdi
    rax = v17075;

    // 0x142627f0e: add rdx, rdi
    rdx = v17059;

    // 0x142627f11: sub rax, rdi
    rax = v17079;

    // 0x142627f14: mov rbx, r13
    rbx = v16530;

    // 0x142627f1b: add rax, rdx
    rax = v17091;

    // 0x142627f30: mov rax, qword ptr [rbp - 0x128]
    rax = v12461;

    // 0x142627f37: imul r8, rax
    r8 = t403;

    // 0x142627f3b: or rsi, r12
    rsi = v16802;

    // 0x142627f3e: imul rsi, rax
    rsi = v17136;

    // 0x142627f4c: mov rdx, rsi
    rdx = v17149;

    // 0x142627f4f: imul rdx, r9
    rdx = t404;

    // 0x142627f53: add rdx, r8
    rdx = t405;

    // 0x142627f5a: imul r8, rax
    r8 = t406;

    // 0x142627f5e: add r8, qword ptr [rbp - 0x40]
    r8 = v17171;

    // 0x142627f62: imul rsi, rdi
    rsi = t407;

    // 0x142627f66: imul rax, r9
    rax = t408;

    // 0x142627f6a: add r8, rsi
    r8 = t409;

    // 0x142627f6d: add rax, rsi
    rax = t410;

    // 0x142627f70: mov r9, qword ptr [rbp - 0x60]
    r9 = v16459;

    // 0x142627f74: mov rsi, r9
    rsi = v17207;

    // 0x142627f77: or rsi, r10
    rsi = v16880;

    // 0x142627f7e: add rdx, rsi
    rdx = v17161;

    // 0x142627f81: sub rax, rsi
    rax = v17199;

    // 0x142627f84: sub r8, rsi
    r8 = v17191;

    // 0x142627f8b: add rdx, rax
    rdx = v17222;

    // 0x142627f8e: sub r8, rax
    r8 = v17238;

    // 0x142627f95: add r8, rdx
    r8 = v17250;

    // 0x142627f9f: or r14, rcx
    r14 = v16884;

    // 0x142627fa2: or r14, r9
    r14 = v17207;

    // 0x142627fbd: add rsi, rdx
    rsi = v17309;

    // 0x142627fc0: imul rsi, qword ptr [rbp - 0x130]
    rsi = t411;

    // 0x142627fcf: mov r12, r11
    r12 = v16776;

    // 0x142627fd2: mov rax, qword ptr [rbp - 0xa0]
    rax = v12530;

    // 0x142627fe8: mov rax, qword ptr [rbp - 0xf8]
    rax = v14841;

    // 0x142627ff8: or rdx, rax
    rdx = v17344;

    // 0x142628000: mov rax, qword ptr [rbp - 0xf0]
    rax = v14975;

    // 0x14262801d: or rdx, rsi
    rdx = v17417;

    // 0x14262802a: imul rsi, rdx
    rsi = v17440;

    // 0x142628038: imul r10, rdx
    r10 = v17446;

    // 0x142628046: mov rax, qword ptr [rbp - 0x88]
    rax = v12181;

    // 0x142628051: add rdx, r10
    rdx = v17448;

    // 0x142628059: add rsi, rdx
    rsi = v17442;

    // 0x14262805c: sub r10, rdx
    r10 = v17448;

    // 0x14262805f: mov r8, qword ptr [rbp - 0x100]
    r8 = v14339;

    // 0x142628066: add r8, r10
    r8 = v17480;

    // 0x14262806e: add rax, r10
    rax = v17480;

    // 0x142628071: sub rax, r8
    rax = v17502;

    // 0x142628081: mov rax, qword ptr [rbp - 0xb8]
    rax = v12363;

    // 0x142628088: mov rcx, qword ptr [rbp - 0x110]
    rcx = v13872;

    // 0x14262808f: lea rdx, [rcx + rax]
    rdx = v17530;

    // 0x142628093: add rdx, 0x28
    rdx = t412;

    // 0x142628097: lea rdi, [r10 + rax]
    rdi = v17480;

    // 0x14262809b: add r10, qword ptr [rbp - 0x70]
    r10 = v17480;

    // 0x14262809f: add rsi, r8
    rsi = v17472;

    // 0x1426280a2: sub rdi, r8
    rdi = v17542;

    // 0x1426280a5: sub r10, r8
    r10 = v17544;

    // 0x1426280a8: mov r8, r11
    r8 = v17520;

    // 0x1426280ab: mov r14, qword ptr [rbp - 0x10]
    r14 = v15762;

    // 0x1426280b3: add rsi, r8
    rsi = v17552;

    // 0x1426280b6: sub rdi, r8
    rdi = v17560;

    // 0x1426280b9: sub r10, r8
    r10 = v17568;

    // 0x1426280bc: sub r11, r8
    r11 = v17520;

    // 0x1426280bf: mov r8, rdi
    r8 = v17592;

    // 0x1426280c2: mov r13, qword ptr [rbp - 8]
    r13 = v16880;

    // 0x1426280ca: sub r10, r8
    r10 = v17600;

    // 0x1426280d1: sub r11, r8
    r11 = v17608;

    // 0x1426280d4: add r8, r10
    r8 = v17632;

    // 0x1426280d7: sub r11, r10
    r11 = v17636;

    // 0x1426280da: add rsi, r8
    rsi = v17584;

    // 0x1426280dd: sub rdi, r8
    rdi = v17592;

    // 0x1426280e4: add rsi, r11
    rsi = v17660;

    // 0x1426280e7: sub rdi, r11
    rdi = v17668;

    // 0x1426280ea: mov r10, rbx
    r10 = v17107;

    // 0x1426280f5: add rdi, rsi
    rdi = v17680;

    // 0x142628100: mov rsi, r13
    rsi = v17618;

    // 0x142628103: mov r11, r13
    r11 = v17618;

    // 0x142628106: mov rbx, qword ptr [rbp - 0x138]
    rbx = v12513;

    // 0x14262812d: add rsi, rbx
    rsi = v17736;

    // 0x14262813a: imul rax, rbx
    rax = t413;

    // 0x14262813e: add rax, rdi
    rax = v17764;

    // 0x142628145: mov r13, r9
    r13 = v17207;

    // 0x142628148: add rsi, rax
    rsi = v17754;

    // 0x14262814b: sub rdi, rax
    rdi = v17744;

    // 0x14262814e: imul rbx, r8
    rbx = t414;

    // 0x142628152: add rbx, rdi
    rbx = v17798;

    // 0x142628159: add rsi, rdi
    rsi = v17782;

    // 0x14262815c: sub rbx, rdi
    rbx = v17802;

    // 0x142628163: add rbx, rsi
    rbx = v17814;

    // 0x142628174: mov r9, qword ptr [rbp - 0xc8]
    r9 = v12515;

    // 0x14262817b: imul r8, r9
    r8 = t415;

    // 0x14262817f: mov r10, r14
    r10 = v17578;

    // 0x142628190: mov rsi, r10
    rsi = v17854;

    // 0x142628197: add rsi, r8
    rsi = v17848;

    // 0x1426281a8: and rdx, rax
    rdx = t416;

    // 0x1426281b5: imul r8, r9
    r8 = t417;

    // 0x1426281b9: add r8, r10
    r8 = v17889;

    // 0x1426281c4: imul rdi, r9
    rdi = t418;

    // 0x1426281cc: mov rax, qword ptr [rbp - 0x80]
    rax = v13894;

    // 0x1426281d0: adc eax, dword ptr [rbp - 0x94]
    rax = t419;

    // 0x1426281de: add rdx, rdi
    rdx = t420;

    // 0x1426281e1: shl rax, 0x25
    rax = t421;

    // 0x1426281e5: add rdx, rax
    rdx = t422;

    // 0x1426281e8: mov rdi, r9
    rdi = v17846;

    // 0x1426281eb: imul rdi, r14
    rdi = t423;

    // 0x1426281ef: sub r10, r11
    r10 = v17874;

    // 0x1426281f2: add rdx, r10
    rdx = v17956;

    // 0x1426281f5: add rdi, r10
    rdi = v17966;

    // 0x1426281fc: add r11, rdx
    r11 = v17994;

    // 0x1426281ff: sub rdi, rdx
    rdi = v17986;

    // 0x142628202: add rsi, r11
    rsi = v17866;

    // 0x142628205: sub r8, r11
    r8 = v17893;

    // 0x142628208: mov r14, r15
    r14 = v16966;

    // 0x14262820f: add rsi, rdi
    rsi = v18014;

    // 0x142628212: sub r8, rdi
    r8 = v18022;

    // 0x142628215: mov r15, qword ptr [rbp - 0x30]
    r15 = v17107;

    // 0x14262821d: add r8, rsi
    r8 = v18036;

    // 0x142628236: mov rax, qword ptr [rbp - 0x38]
    rax = v14771;

    // 0x14262823e: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12409;

    // 0x142628245: lea r8, [r9 + rdi]
    r8 = v18093;

    // 0x142628256: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15469;

    // 0x14262825e: add rdi, rdx
    rdi = v18109;

    // 0x14262826b: sub rsi, rdi
    rsi = v18121;

    // 0x14262826e: mov r10, qword ptr [rbp - 0x68]
    r10 = v16313;

    // 0x142628272: sub r10, rdi
    r10 = v18131;

    // 0x142628275: mov rdi, rsi
    rdi = v18123;

    // 0x142628278: mov r11, qword ptr [rbp - 0x10]
    r11 = v15762;

    // 0x142628280: sub r10, rdi
    r10 = v18133;

    // 0x142628283: mov rbx, r10
    rbx = v18149;

    // 0x142628290: add r10, rbx
    r10 = t424;

    // 0x142628293: add rdx, r8
    rdx = v18095;

    // 0x142628296: sub rsi, rdi
    rsi = v18123;

    // 0x142628299: add rdx, rdi
    rdx = v18169;

    // 0x14262829c: mov rdi, r10
    rdi = v18161;

    // 0x14262829f: mov rbx, qword ptr [rbp - 8]
    rbx = v16880;

    // 0x1426282a7: sub rsi, rdi
    rsi = v18177;

    // 0x1426282aa: sub r10, rdi
    r10 = v18161;

    // 0x1426282ad: add rdx, rdi
    rdx = v18185;

    // 0x1426282b4: sub r10, rsi
    r10 = v18209;

    // 0x1426282b7: add rdx, rsi
    rdx = v18217;

    // 0x1426282cb: add rsi, r10
    rsi = v18247;

    // 0x14262832a: add rdi, rsi
    rdi = v18332;

    // 0x142628331: sub rsi, rdi
    rsi = v18328;

    // 0x14262833e: lea r8, [rsi + rax]
    r8 = v18354;

    // 0x142628346: sub rsi, r8
    rsi = v18346;

    // 0x142628353: lea r10, [rsi + r9]
    r10 = v18370;

    // 0x14262835b: sub rsi, r10
    rsi = v18362;

    // 0x142628368: add r11, rsi
    r11 = v18386;

    // 0x14262836f: sub rsi, r11
    rsi = v18378;

    // 0x142628372: add rax, rsi
    rax = v18354;

    // 0x142628379: sub rsi, rax
    rsi = v18400;

    // 0x14262837c: add rsi, r9
    rsi = v18370;

    // 0x142628383: add rdx, qword ptr [rbp - 0xd8]
    rdx = v12487;

    // 0x14262838a: add rdx, rdi
    rdx = v18440;

    // 0x14262838d: add rdx, r8
    rdx = v18448;

    // 0x142628390: add rdx, r10
    rdx = v18456;

    // 0x142628393: add rdx, r11
    rdx = v18464;

    // 0x142628396: add rdx, rax
    rdx = v18472;

    // 0x142628399: add rdx, rsi
    rdx = v18480;

    // 0x1426283b4: pop rbp
    rbp = v12154;

    // 0x140bd0264: mov rbp, rsp
    rbp = v18527;

    // 0x140bd0267: sub rsp, 0x2a8
    rsp = 0x7fff001feb88;

    // 0x140bd026e: mov rax, qword ptr [r12]
    rax = v16763;

    // 0x140bd0279: mov rax, qword ptr [r12 + 8]
    rax = v16729;

    // 0x140bd0285: mov rax, qword ptr [r12 + 0x30]
    rax = v16979;

    // 0x140bd028e: mov rax, qword ptr [r12 + 0x50]
    rax = v9760;

    // 0x140bd029a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140bd02a6: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x140bd02b5: mov r9, qword ptr [r12 + 0x198]
    r9 = v18259;

    // 0x140bd02e2: sub rcx, rsi
    rcx = t425;

    // 0x140bd02e5: sub rcx, rax
    rcx = t426;

    // 0x140bd02f2: add rdx, rcx
    rdx = t427;

    // 0x140bd02f5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140bd0304: imul rdx, r14
    rdx = v18677;

    // 0x140bd0308: add rax, rsi
    rax = t428;

    // 0x140bd030b: add rax, rdx
    rax = t429;

    // 0x140bd0315: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v17319;

    // 0x140bd0324: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v17713;

    // 0x140bd0330: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140bd033f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v17834;

    // 0x140bd034e: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x140bd0356: mov rcx, qword ptr [r12 + 0x128]
    rcx = v11281;

    // 0x140bd0365: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140bd0371: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18058;

    // 0x140bd038a: mov rax, qword ptr [rcx + rax]
    rax = v16060;

    // 0x140bd03a3: mov rdi, rax
    rdi = v18824;

    // 0x140bd03a6: mov r11, rax
    r11 = v18824;

    // 0x140bd03d0: mov rdx, r11
    rdx = v18843;

    // 0x140bd03d7: mov r10, rdx
    r10 = v18908;

    // 0x140bd041d: mov r8, r11
    r8 = v18843;

    // 0x140bd0420: xor r8, rdx
    r8 = v19001;

    // 0x140bd0427: mov rcx, r8
    rcx = v19012;

    // 0x140bd042e: mov rbx, r8
    rbx = v19012;

    // 0x140bd044c: mov rdx, r11
    rdx = v18843;

    // 0x140bd044f: xor rdx, rax
    rdx = v19059;

    // 0x140bd0456: mov rcx, rdx
    rcx = v19070;

    // 0x140bd045d: mov r8, rdx
    r8 = v19070;

    // 0x140bd0471: mov r12, rbx
    r12 = v19055;

    // 0x140bd048b: mov r8, r11
    r8 = v18843;

    // 0x140bd048e: mov rbx, r11
    rbx = v18843;

    // 0x140bd0491: xor r8, rax
    r8 = v19128;

    // 0x140bd0498: mov rcx, r8
    rcx = v19141;

    // 0x140bd049f: mov r11, r8
    r11 = v19141;

    // 0x140bd04e0: mov r8, rbx
    r8 = v19132;

    // 0x140bd04ea: xor r8, rdx
    r8 = v19235;

    // 0x140bd04f1: mov rcx, r8
    rcx = v19257;

    // 0x140bd04f8: mov r11, r8
    r11 = v19257;

    // 0x140bd0538: mov r12, rcx
    r12 = v19328;

    // 0x140bd0542: sub rdx, rax
    rdx = v19353;

    // 0x140bd0545: add rax, rsi
    rax = v19041;

    // 0x140bd0548: imul rdx, r14
    rdx = v19361;

    // 0x140bd0559: mov r15, r9
    r15 = v18627;

    // 0x140bd0566: add r8, r13
    r8 = t430;

    // 0x140bd0569: add r8, rcx
    r8 = t431;

    // 0x140bd0570: mov r11, r8
    r11 = v19402;

    // 0x140bd05bc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v18908;

    // 0x140bd05e3: mov rdx, r9
    rdx = v19576;

    // 0x140bd05f1: mov rdi, r8
    rdi = v19592;

    // 0x140bd05f7: add rax, rdx
    rax = v19569;

    // 0x140bd05fa: sub rdi, rdx
    rdi = v19596;

    // 0x140bd05fd: imul rdi, r14
    rdi = v19612;

    // 0x140bd0620: mov rcx, r9
    rcx = v19576;

    // 0x140bd0623: sub rcx, r13
    rcx = t432;

    // 0x140bd0626: lea rax, [rdx + rcx]
    rax = t433;

    // 0x140bd062a: mov r9, rcx
    r9 = v19669;

    // 0x140bd0631: mov rdi, r8
    rdi = v19592;

    // 0x140bd0634: mov rbx, r8
    rbx = v19592;

    // 0x140bd0637: sub rdi, r13
    rdi = t434;

    // 0x140bd063a: lea rcx, [rdx + rdi]
    rcx = t435;

    // 0x140bd063e: mov r8, rdi
    r8 = v19689;

    // 0x140bd0645: sub rcx, rax
    rcx = v19697;

    // 0x140bd0648: imul rcx, r14
    rcx = v19712;

    // 0x140bd064c: add rax, r11
    rax = v19421;

    // 0x140bd0660: mov rcx, r9
    rcx = v19679;

    // 0x140bd0667: sub rcx, rax
    rcx = t436;

    // 0x140bd0674: add rdx, rcx
    rdx = t437;

    // 0x140bd0692: sub rcx, rdx
    rcx = v19807;

    // 0x140bd06a2: add rax, r13
    rax = t438;

    // 0x140bd06a5: add rax, rdx
    rax = v19833;

    // 0x140bd06a8: imul rdi, r14
    rdi = v19825;

    // 0x140bd06ac: add rax, rdi
    rax = t439;

    // 0x140bd06be: mov rcx, rdx
    rcx = v19863;

    // 0x140bd06c1: mov rdi, rdx
    rdi = v19863;

    // 0x140bd06c7: imul rcx, r14
    rcx = v19871;

    // 0x140bd0704: add rcx, r13
    rcx = t440;

    // 0x140bd0707: add rcx, rax
    rcx = t441;

    // 0x140bd070a: mov rdx, rcx
    rdx = v19944;

    // 0x140bd0714: sub r13, rbx
    r13 = t442;

    // 0x140bd072f: add rax, r13
    rax = t443;

    // 0x140bd073c: add rcx, rax
    rcx = t444;

    // 0x140bd073f: mov rax, rsi
    rax = v19915;

    // 0x140bd0749: add rsi, r9
    rsi = t445;

    // 0x140bd0750: lea r9, [rax + r8]
    r9 = t446;

    // 0x140bd0754: sub r9, rsi
    r9 = v20047;

    // 0x140bd075b: imul r9, r14
    r9 = v20049;

    // 0x140bd075f: add rsi, rdx
    rsi = v19952;

    // 0x140bd0773: imul rcx, r14
    rcx = v20014;

    // 0x140bd0787: mov r11, rdi
    r11 = v19869;

    // 0x140bd07e3: mov r12, r14
    r12 = v20233;

    // 0x140bd08b5: mov r10, r8
    r10 = v20465;

    // 0x140bd08e9: mov rax, qword ptr [rbp - 0x110]
    rax = v19869;

    // 0x140bd0946: mov rdi, rsi
    rdi = v20804;

    // 0x140bd095c: mov rsi, rcx
    rsi = v20843;

    // 0x140bd0963: or rdx, rsi
    rdx = v20539;

    // 0x140bd09cf: add rdx, rax
    rdx = v21028;

    // 0x140bd09dc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v19390;

    // 0x140bd09e3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v19965;

    // 0x140bd09f4: add r10, rcx
    r10 = t447;

    // 0x140bd09f7: add r10, r9
    r10 = t448;

    // 0x140bd0a0b: add rax, rcx
    rax = t449;

    // 0x140bd0a18: add r13, rax
    r13 = t450;

    // 0x140bd0a1f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v18655;

    // 0x140bd0a23: imul rdx, rcx
    rdx = v21036;

    // 0x140bd0a2b: imul r10, rcx
    r10 = v21067;

    // 0x140bd0a2f: imul r13, rcx
    r13 = v21105;

    // 0x140bd0a4b: mov rdx, rdi
    rdx = v21130;

    // 0x140bd0a87: mov r12, rdi
    r12 = v21130;

    // 0x140bd0acd: mov rdx, rdi
    rdx = v21130;

    // 0x140bd0ad0: xor rdx, rax
    rdx = v21351;

    // 0x140bd0ad7: mov rcx, rdx
    rcx = v21362;

    // 0x140bd0ade: mov rsi, rdx
    rsi = v21362;

    // 0x140bd0af5: mov rbx, rdi
    rbx = v21130;

    // 0x140bd0af8: xor rbx, r8
    rbx = v21398;

    // 0x140bd0aff: mov rcx, rbx
    rcx = v21409;

    // 0x140bd0b06: mov rdx, rbx
    rdx = v21409;

    // 0x140bd0b28: mov r8, rdi
    r8 = v21130;

    // 0x140bd0b2b: xor r8, rax
    r8 = v21460;

    // 0x140bd0b32: mov rcx, r8
    rcx = v21471;

    // 0x140bd0b39: mov rbx, r8
    rbx = v21471;

    // 0x140bd0b6e: mov rax, r15
    rax = v21344;

    // 0x140bd0b8a: mov rbx, rdi
    rbx = v21130;

    // 0x140bd0b8d: xor rbx, r8
    rbx = v21575;

    // 0x140bd0b94: mov rcx, rbx
    rcx = v21586;

    // 0x140bd0b9b: mov r14, rbx
    r14 = v21586;

    // 0x140bd0bce: mov rcx, r8
    rcx = v21654;

    // 0x140bd0bd8: mov rbx, rsi
    rbx = v21647;

    // 0x140bd0bdb: add rcx, rax
    rcx = v21551;

    // 0x140bd0bde: mov r15, qword ptr [rbp - 0x40]
    r15 = v18655;

    // 0x140bd0be2: imul rcx, r15
    rcx = v21672;

    // 0x140bd0c46: mov rdx, qword ptr [rbp - 0x98]
    rdx = v21171;

    // 0x140bd0c8e: mov rdi, r8
    rdi = v21654;

    // 0x140bd0c91: mov r12, r8
    r12 = v21654;

    // 0x140bd0c9a: mov r13, r11
    r13 = v21549;

    // 0x140bd0ca1: add rdi, rax
    rdi = v21895;

    // 0x140bd0ca4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v19679;

    // 0x140bd0ca8: mov rax, rsi
    rax = v21917;

    // 0x140bd0cab: sub rax, qword ptr [rbp - 0x38]
    rax = t451;

    // 0x140bd0cb9: add r10, rax
    r10 = t452;

    // 0x140bd0cc0: mov r14, rbx
    r14 = v21670;

    // 0x140bd0cc7: add r10, qword ptr [rbp - 0x48]
    r10 = v21105;

    // 0x140bd0cd5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v19390;

    // 0x140bd0cf9: mov rax, rsi
    rax = v21917;

    // 0x140bd0cfc: sub rax, r9
    rax = t453;

    // 0x140bd0d09: add r8, rax
    r8 = t454;

    // 0x140bd0d0c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v19349;

    // 0x140bd0d1a: sub r9, rdx
    r9 = v22028;

    // 0x140bd0d2e: add rax, r8
    rax = v22046;

    // 0x140bd0d31: add r11, qword ptr [rbp - 0x18]
    r11 = t455;

    // 0x140bd0d35: add r11, rdx
    r11 = v22066;

    // 0x140bd0d38: mov r14, r15
    r14 = v21680;

    // 0x140bd0d3b: imul rax, r15
    rax = v22058;

    // 0x140bd0d3f: add r11, rax
    r11 = t456;

    // 0x140bd0d59: mov r8, qword ptr [rbp - 0x70]
    r8 = v18601;

    // 0x140bd0d6a: mov r15, r13
    r15 = v21903;

    // 0x140bd0d77: sub rax, rdx
    rax = v22137;

    // 0x140bd0d7a: add r9, rdx
    r9 = v22145;

    // 0x140bd0d7d: mov rdx, r14
    rdx = v22082;

    // 0x140bd0d80: imul rax, r14
    rax = v22157;

    // 0x140bd0da8: imul rdi, rdx
    rdi = v21909;

    // 0x140bd0dac: imul r10, rdx
    r10 = v21956;

    // 0x140bd0dcd: mov rax, qword ptr [rbp - 0xe0]
    rax = v19306;

    // 0x140bd0e18: mov rdx, rcx
    rdx = v22298;

    // 0x140bd0e1b: mov r11, rcx
    r11 = v22298;

    // 0x140bd0e1e: xor rdx, rax
    rdx = v22302;

    // 0x140bd0e25: mov rcx, rdx
    rcx = v22315;

    // 0x140bd0e2c: mov rdi, rdx
    rdi = v22315;

    // 0x140bd0e3d: mov r10, rdi
    r10 = v22351;

    // 0x140bd0e4a: mov rdx, r11
    rdx = v22306;

    // 0x140bd0e4d: xor rdx, rax
    rdx = v22357;

    // 0x140bd0e54: mov rcx, rdx
    rcx = v22368;

    // 0x140bd0e5b: mov rdi, rdx
    rdi = v22368;

    // 0x140bd0e93: mov rdx, r11
    rdx = v22306;

    // 0x140bd0e9d: xor rdx, rax
    rdx = v22443;

    // 0x140bd0ea4: mov rcx, rdx
    rcx = v22465;

    // 0x140bd0eab: mov rdi, rdx
    rdi = v22465;

    // 0x140bd0ee6: mov r9, rcx
    r9 = v22553;

    // 0x140bd0efa: mov rdx, r11
    rdx = v22306;

    // 0x140bd0efd: xor rdx, rax
    rdx = v22568;

    // 0x140bd0f04: mov rcx, rdx
    rcx = v22579;

    // 0x140bd0f0b: mov rdi, rdx
    rdi = v22579;

    // 0x140bd0f46: or r14, r8
    r14 = v22658;

    // 0x140bd0f53: mov r15, qword ptr [rbp - 0x18]
    r15 = v18781;

    // 0x140bd0f57: add rax, r15
    rax = t457;

    // 0x140bd0f5a: add rax, rsi
    rax = t458;

    // 0x140bd0f5d: mov rdx, rax
    rdx = v22684;

    // 0x140bd0f6b: mov r12, qword ptr [rbp - 0x50]
    r12 = v19679;

    // 0x140bd0f6f: lea rcx, [r12 + r13]
    rcx = t459;

    // 0x140bd0f7a: mov rax, r14
    rax = v22665;

    // 0x140bd0f7d: imul rax, rcx
    rax = v22718;

    // 0x140bd0f81: mov rcx, qword ptr [rbp - 0x10]
    rcx = v19689;

    // 0x140bd0f85: add rcx, r13
    rcx = t460;

    // 0x140bd0f8c: sub rcx, rax
    rcx = t461;

    // 0x140bd0f8f: mov r13, qword ptr [rbp - 0x40]
    r13 = v18655;

    // 0x140bd0f93: imul rcx, r13
    rcx = v22758;

    // 0x140bd0f97: add rax, rdx
    rax = t462;

    // 0x140bd0f9a: mov r11d, dword ptr [rcx + rax]
    r11 = 0x6b943a8a;

    // 0x140bd0fa8: mov rsi, r11
    rsi = v22780;

    // 0x140bd0fb2: mov rcx, rsi
    rcx = v22793;

    // 0x140bd0fb9: mov rax, rsi
    rax = v22793;

    // 0x140bd0fd4: mov rsi, r11
    rsi = v22780;

    // 0x140bd0fde: mov rcx, rsi
    rcx = v22844;

    // 0x140bd0fe5: mov rdi, rsi
    rdi = v22844;

    // 0x140bd1010: mov r8, r11
    r8 = v22780;

    // 0x140bd101a: mov rcx, r8
    rcx = v22911;

    // 0x140bd1021: mov rsi, r8
    rsi = v22911;

    // 0x140bd103f: mov r8, r11
    r8 = v22780;

    // 0x140bd1049: mov rcx, r8
    rcx = v22969;

    // 0x140bd1050: mov r9, r8
    r9 = v22969;

    // 0x140bd10b1: mov r9, rdx
    r9 = v23089;

    // 0x140bd10f9: lea rcx, [rax + r12]
    rcx = t463;

    // 0x140bd10fd: add rax, qword ptr [rbp - 0x10]
    rax = t464;

    // 0x140bd1108: imul rcx, r14
    rcx = v23203;

    // 0x140bd110c: sub rax, rcx
    rax = t465;

    // 0x140bd110f: add r8, r15
    r8 = t466;

    // 0x140bd1112: add r8, rcx
    r8 = t467;

    // 0x140bd1115: imul rax, r13
    rax = v23235;

    // 0x140bd1119: add r8, rax
    r8 = t468;

    // 0x140bd113d: setne cl
    rcx = t469;

    // 0x140bd1142: sbb cl, 0
    rcx = t470;

    // 0x140bd1145: shl cl, 5
    rcx = t470;

    // 0x140bd1148: or cl, dl
    rcx = t471;

    // 0x140bd1166: mov r9, rcx
    r9 = v23367;

    // 0x140bd117a: mov r10, rcx
    r10 = v23411;

    // 0x140bd11b4: sub r8d, esi
    r8 = 0x35ca;

    // 0x140bd11cd: and ecx, eax
    rcx = 0xda2;

    // 0x140bd11cf: imul ebx, ecx, 0x8c3
    rbx = 0x777266;

    // 0x140bd11e3: add edx, eax
    rdx = 0xee73ad96;

    // 0x140bd11e5: shr esi, 0xd
    rsi = 0x1ca7;

    // 0x140bd11fb: add r15d, edx
    r15 = 0x288f4d96;

    // 0x140bd11fe: mov r13d, 0x124ad
    r13 = 0x124ad;

    // 0x140bd1204: lea r14d, [r15 + r13]
    r14 = 0x28907243;

    // 0x140bd120b: shl eax, 0xd
    rax = 0xe486000;

    // 0x140bd120e: mov edi, eax
    rdi = 0xe486000;

    // 0x14041e332: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x14041e337;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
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
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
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
    *(uint8_t*)0x7fff001fee97 = t486;
    *(uint8_t*)0x7fff001fee96 = t487;
    *(uint8_t*)0x7fff001fee95 = t488;
    *(uint8_t*)0x7fff001fee94 = t489;
    *(uint8_t*)0x7fff001fee93 = t490;
    *(uint8_t*)0x7fff001fee92 = t491;
    *(uint8_t*)0x7fff001fee91 = t492;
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
    *(uint8_t*)0x7fff001feecf = t493;
    *(uint8_t*)0x7fff001feece = t494;
    *(uint8_t*)0x7fff001feecd = t495;
    *(uint8_t*)0x7fff001feecc = t496;
    *(uint8_t*)0x7fff001feecb = t497;
    *(uint8_t*)0x7fff001feeca = t498;
    *(uint8_t*)0x7fff001feec9 = t499;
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
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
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
    *(uint8_t*)0x7fff001fef2f = t507;
    *(uint8_t*)0x7fff001fef2e = t508;
    *(uint8_t*)0x7fff001fef2d = t509;
    *(uint8_t*)0x7fff001fef2c = t510;
    *(uint8_t*)0x7fff001fef2b = t511;
    *(uint8_t*)0x7fff001fef2a = t512;
    *(uint8_t*)0x7fff001fef29 = t513;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t514;
    *(uint8_t*)0x7fff001fef3e = t515;
    *(uint8_t*)0x7fff001fef3d = t516;
    *(uint8_t*)0x7fff001fef3c = t517;
    *(uint8_t*)0x7fff001fef3b = t518;
    *(uint8_t*)0x7fff001fef3a = t519;
    *(uint8_t*)0x7fff001fef39 = t520;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t521;
    *(uint8_t*)0x7fff001fef46 = t522;
    *(uint8_t*)0x7fff001fef45 = t523;
    *(uint8_t*)0x7fff001fef44 = t524;
    *(uint8_t*)0x7fff001fef43 = t525;
    *(uint8_t*)0x7fff001fef42 = t526;
    *(uint8_t*)0x7fff001fef41 = t527;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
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
    *(uint8_t*)0x7fff001fef97 = t535;
    *(uint8_t*)0x7fff001fef96 = t536;
    *(uint8_t*)0x7fff001fef95 = t537;
    *(uint8_t*)0x7fff001fef94 = t538;
    *(uint8_t*)0x7fff001fef93 = t539;
    *(uint8_t*)0x7fff001fef92 = t540;
    *(uint8_t*)0x7fff001fef91 = t541;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t542;
    *(uint8_t*)0x7fff001fef9e = t543;
    *(uint8_t*)0x7fff001fef9d = t544;
    *(uint8_t*)0x7fff001fef9c = t545;
    *(uint8_t*)0x7fff001fef9b = t546;
    *(uint8_t*)0x7fff001fef9a = t547;
    *(uint8_t*)0x7fff001fef99 = t548;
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
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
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

    // 0x14041e341: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1418fc1b5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1418fc1c6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14193979b: push rbp
    *(uint8_t*)0x7fff001fee37 = t528;
    *(uint8_t*)0x7fff001fee36 = t529;
    *(uint8_t*)0x7fff001fee35 = t530;
    *(uint8_t*)0x7fff001fee34 = t531;
    *(uint8_t*)0x7fff001fee33 = t532;
    *(uint8_t*)0x7fff001fee32 = t533;
    *(uint8_t*)0x7fff001fee31 = t534;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419397aa: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1419397b6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t556;
    *(uint8_t*)0x7fff001fed1e = t557;
    *(uint8_t*)0x7fff001fed1d = t558;
    *(uint8_t*)0x7fff001fed1c = t559;
    *(uint8_t*)0x7fff001fed1b = t560;
    *(uint8_t*)0x7fff001fed1a = t561;
    *(uint8_t*)0x7fff001fed19 = t562;
    *(uint64_t*)0x7fff001fed18 = v2805;

    // 0x1419397dd: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2824;

    // 0x1419397ed: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd2e91cc07cdeb512;

    // 0x1419397f4: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2861;

    // 0x141939808: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t563;
    *(uint8_t*)0x7fff001fee26 = t564;
    *(uint8_t*)0x7fff001fee25 = t565;
    *(uint8_t*)0x7fff001fee24 = t566;
    *(uint8_t*)0x7fff001fee23 = t567;
    *(uint8_t*)0x7fff001fee22 = t568;
    *(uint8_t*)0x7fff001fee21 = t569;
    *(uint64_t*)0x7fff001fee20 = v2876;

    // 0x14193981c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t570;
    *(uint8_t*)0x7fff001fedce = t571;
    *(uint8_t*)0x7fff001fedcd = t572;
    *(uint8_t*)0x7fff001fedcc = t573;
    *(uint8_t*)0x7fff001fedcb = t574;
    *(uint8_t*)0x7fff001fedca = t575;
    *(uint8_t*)0x7fff001fedc9 = t576;
    *(uint64_t*)0x7fff001fedc8 = v2909;

    // 0x14193983a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t577;
    *(uint8_t*)0x7fff001fedde = t578;
    *(uint8_t*)0x7fff001feddd = t579;
    *(uint8_t*)0x7fff001feddc = t580;
    *(uint8_t*)0x7fff001feddb = t581;
    *(uint8_t*)0x7fff001fedda = t582;
    *(uint8_t*)0x7fff001fedd9 = t583;
    *(uint64_t*)0x7fff001fedd8 = v2944;

    // 0x141939843: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t584;
    *(uint8_t*)0x7fff001fecfe = t585;
    *(uint8_t*)0x7fff001fecfd = t586;
    *(uint8_t*)0x7fff001fecfc = t587;
    *(uint8_t*)0x7fff001fecfb = t588;
    *(uint8_t*)0x7fff001fecfa = t589;
    *(uint8_t*)0x7fff001fecf9 = t590;
    *(uint64_t*)0x7fff001fecf8 = v2965;

    // 0x14193984f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t591;
    *(uint8_t*)0x7fff001fecf6 = t592;
    *(uint8_t*)0x7fff001fecf5 = t593;
    *(uint8_t*)0x7fff001fecf4 = t594;
    *(uint8_t*)0x7fff001fecf3 = t595;
    *(uint8_t*)0x7fff001fecf2 = t596;
    *(uint8_t*)0x7fff001fecf1 = t597;
    *(uint64_t*)0x7fff001fecf0 = v2978;

    // 0x14193985e: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x40;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v2991;

    // 0x14193986d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t598;
    *(uint8_t*)0x7fff001fecee = t599;
    *(uint8_t*)0x7fff001feced = t600;
    *(uint8_t*)0x7fff001fecec = t601;
    *(uint8_t*)0x7fff001feceb = t602;
    *(uint8_t*)0x7fff001fecea = t603;
    *(uint8_t*)0x7fff001fece9 = t604;
    *(uint64_t*)0x7fff001fece8 = v3004;

    // 0x14193987c: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3017;

    // 0x14193988b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t605;
    *(uint8_t*)0x7fff001fed56 = t606;
    *(uint8_t*)0x7fff001fed55 = t607;
    *(uint8_t*)0x7fff001fed54 = t608;
    *(uint8_t*)0x7fff001fed53 = t609;
    *(uint8_t*)0x7fff001fed52 = t610;
    *(uint8_t*)0x7fff001fed51 = t611;
    *(uint64_t*)0x7fff001fed50 = v3030;

    // 0x14193989a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t612;
    *(uint8_t*)0x7fff001fece6 = t613;
    *(uint8_t*)0x7fff001fece5 = t614;
    *(uint8_t*)0x7fff001fece4 = t615;
    *(uint8_t*)0x7fff001fece3 = t616;
    *(uint8_t*)0x7fff001fece2 = t617;
    *(uint8_t*)0x7fff001fece1 = t618;
    *(uint64_t*)0x7fff001fece0 = v3043;

    // 0x1419398a9: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3056;

    // 0x1419398b8: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3069;

    // 0x1419398c7: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t619;
    *(uint8_t*)0x7fff001fecce = t620;
    *(uint8_t*)0x7fff001feccd = t621;
    *(uint8_t*)0x7fff001feccc = t622;
    *(uint8_t*)0x7fff001feccb = t623;
    *(uint8_t*)0x7fff001fecca = t624;
    *(uint8_t*)0x7fff001fecc9 = t625;
    *(uint64_t*)0x7fff001fecc8 = v3082;

    // 0x141939943: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v3101;

    // 0x14193997c: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3188;

    // 0x1419399a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t626;
    *(uint8_t*)0x7fff001fee1e = t627;
    *(uint8_t*)0x7fff001fee1d = t628;
    *(uint8_t*)0x7fff001fee1c = t629;
    *(uint8_t*)0x7fff001fee1b = t630;
    *(uint8_t*)0x7fff001fee1a = t631;
    *(uint8_t*)0x7fff001fee19 = t632;
    *(uint64_t*)0x7fff001fee18 = v3323;

    // 0x1419399c1: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t633;
    *(uint8_t*)0x7fff001fee16 = t634;
    *(uint8_t*)0x7fff001fee15 = t635;
    *(uint8_t*)0x7fff001fee14 = t636;
    *(uint8_t*)0x7fff001fee13 = t637;
    *(uint8_t*)0x7fff001fee12 = t638;
    *(uint8_t*)0x7fff001fee11 = t639;
    *(uint64_t*)0x7fff001fee10 = v3356;

    // 0x141939a06: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141939a19: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v3352;

    // 0x141939a26: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t640;
    *(uint8_t*)0x7fff001fede6 = t641;
    *(uint8_t*)0x7fff001fede5 = t642;
    *(uint8_t*)0x7fff001fede4 = t643;
    *(uint8_t*)0x7fff001fede3 = t644;
    *(uint8_t*)0x7fff001fede2 = t645;
    *(uint8_t*)0x7fff001fede1 = t646;
    *(uint64_t*)0x7fff001fede0 = v3493;

    // 0x141939a2d: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3465;

    // 0x141939a50: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t647;
    *(uint8_t*)0x7fff001fed86 = t648;
    *(uint8_t*)0x7fff001fed85 = t649;
    *(uint8_t*)0x7fff001fed84 = t650;
    *(uint8_t*)0x7fff001fed83 = t651;
    *(uint8_t*)0x7fff001fed82 = t652;
    *(uint8_t*)0x7fff001fed81 = t653;
    *(uint64_t*)0x7fff001fed80 = v2818;

    // 0x141939a5a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t654;
    *(uint8_t*)0x7fff001fed4e = t655;
    *(uint8_t*)0x7fff001fed4d = t656;
    *(uint8_t*)0x7fff001fed4c = t657;
    *(uint8_t*)0x7fff001fed4b = t658;
    *(uint8_t*)0x7fff001fed4a = t659;
    *(uint8_t*)0x7fff001fed49 = t660;
    *(uint64_t*)0x7fff001fed48 = v3566;

    // 0x141939a75: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v2820;

    // 0x141939a86: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3617;

    // 0x141939aab: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141939b1d: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3670;

    // 0x141939ba7: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3954;

    // 0x141939bae: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v3972;

    // 0x141939bba: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t661;
    *(uint8_t*)0x7fff001fed76 = t662;
    *(uint8_t*)0x7fff001fed75 = t663;
    *(uint8_t*)0x7fff001fed74 = t664;
    *(uint8_t*)0x7fff001fed73 = t665;
    *(uint8_t*)0x7fff001fed72 = t666;
    *(uint8_t*)0x7fff001fed71 = t667;
    *(uint64_t*)0x7fff001fed70 = v3992;

    // 0x141939bc8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t668;
    *(uint8_t*)0x7fff001fed8e = t669;
    *(uint8_t*)0x7fff001fed8d = t670;
    *(uint8_t*)0x7fff001fed8c = t671;
    *(uint8_t*)0x7fff001fed8b = t672;
    *(uint8_t*)0x7fff001fed8a = t673;
    *(uint8_t*)0x7fff001fed89 = t674;
    *(uint64_t*)0x7fff001fed88 = v4007;

    // 0x141939bd6: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t675;
    *(uint8_t*)0x7fff001fed9e = t676;
    *(uint8_t*)0x7fff001fed9d = t677;
    *(uint8_t*)0x7fff001fed9c = t678;
    *(uint8_t*)0x7fff001fed9b = t679;
    *(uint8_t*)0x7fff001fed9a = t680;
    *(uint8_t*)0x7fff001fed99 = t681;
    *(uint64_t*)0x7fff001fed98 = v4024;

    // 0x141939bee: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t682;
    *(uint8_t*)0x7fff001fed96 = t683;
    *(uint8_t*)0x7fff001fed95 = t684;
    *(uint8_t*)0x7fff001fed94 = t685;
    *(uint8_t*)0x7fff001fed93 = t686;
    *(uint8_t*)0x7fff001fed92 = t687;
    *(uint8_t*)0x7fff001fed91 = t688;
    *(uint64_t*)0x7fff001fed90 = v4052;

    // 0x141939c1e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t689;
    *(uint8_t*)0x7fff001fed7e = t690;
    *(uint8_t*)0x7fff001fed7d = t691;
    *(uint8_t*)0x7fff001fed7c = t692;
    *(uint8_t*)0x7fff001fed7b = t693;
    *(uint8_t*)0x7fff001fed7a = t694;
    *(uint8_t*)0x7fff001fed79 = t695;
    *(uint64_t*)0x7fff001fed78 = v4105;

    // 0x141939c40: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t696;
    *(uint8_t*)0x7fff001fee0e = t697;
    *(uint8_t*)0x7fff001fee0d = t698;
    *(uint8_t*)0x7fff001fee0c = t699;
    *(uint8_t*)0x7fff001fee0b = t700;
    *(uint8_t*)0x7fff001fee0a = t701;
    *(uint8_t*)0x7fff001fee09 = t702;
    *(uint64_t*)0x7fff001fee08 = v4142;

    // 0x141939c4b: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4163;

    // 0x141939c65: cmp dl, 0x1f
    *(bytes<0>*)<sym> = 0xec;

    // 0x141939c6b: cmp dl, sil
    *(bytes<0>*)<sym> = 0xff;

    // 0x141939c87: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v4250;

    // 0x141939c8e: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v4161;

    // 0x141939c97: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v4259;

    // 0x141939cbc: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141939cc3: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141939d39: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141939d72: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x24000;

    // 0x141939d78: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xfffda000;

    // 0x141939db4: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x141939dea: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x284ad;

    // 0x141939df0: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x5a;

    // 0x141939e09: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x8000;

    // 0x141939e45: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x10000;

    // 0x141939e4c: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x9a00;

    // 0x141939e93: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xfffb06d0;

    // 0x141939ee8: mov dword ptr [rbp - 0x90], edx
    *(uint32_t*)0x7fff001feda0 = 0x80d5a824;

    // 0x141939f22: cmp rdi, rcx
    *(bytes<0>*)<sym> = v5350;

    // 0x141939fa8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141939fe0: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v5517;

    // 0x141939ff1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14193a041: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14193a074: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5760;

    // 0x14193a07b: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5751;

    // 0x14193a0b3: mov qword ptr [rbp - 0x110], r13
    *(uint64_t*)0x7fff001fed20 = v5711;

    // 0x14193a0be: cmp r8b, r10b
    *(bytes<0>*)<sym> = 0x1;

    // 0x14193a0c8: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14193a172: cmp r8b, 1
    *(bytes<0>*)<sym> = 0x11;

    // 0x14193a17d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x2;

    // 0x14193a1fb: cmp edx, 1
    *(bytes<0>*)<sym> = 0x50a90;

    // 0x14193a207: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v6296;

    // 0x14193a21c: mov dword ptr [rax + r9], edx
    *(uint8_t*)0x7fff001fecbb = 0x7e;
    *(uint8_t*)0x7fff001fecba = 0x9d;
    *(uint8_t*)0x7fff001fecb9 = 0xa;
    *(uint8_t*)0x7fff001fecb8 = 0x91;
    *(uint32_t*)0x7fff001fecb8 = 0x7e9d0a91;

    // 0x14193a2ed: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xe1fd1449651df125;

    // 0x14193a32f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfbbd77537a42ba1f;

    // 0x14193a375: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3dbaa8e390e2bd97;

    // 0x14193a3f5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x709e37d822b5786f;

    // 0x14193a408: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v6756;

    // 0x14193a43e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfd79ff269997274c;

    // 0x14193a483: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x93352d835b8267ac;

    // 0x14193a48b: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7046;

    // 0x14193a49c: cmp al, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x14193a4a1: cmp cl, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x14193a54c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7313;

    // 0x14193a573: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7360;

    // 0x14193a58b: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v7136;

    // 0x14193a5cb: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7467;

    // 0x14193a611: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14193a617: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7562;

    // 0x14193a629: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7586;

    // 0x14193a71f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1049d22beea1ef70;

    // 0x14193a730: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7885;

    // 0x14193a769: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v7965;

    // 0x14193a7ca: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8090;

    // 0x14193a7d4: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v8103;

    // 0x14193a7f4: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8139;

    // 0x14193a7fb: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v7963;

    // 0x14193a857: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v8259;

    // 0x14193a883: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8320;

    // 0x14193a905: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8467;

    // 0x14193a913: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8489;

    // 0x14193a92b: cmp rbx, rax
    *(bytes<0>*)<sym> = t703;

    // 0x14193a970: cmp r10, rax
    *(bytes<0>*)<sym> = t704;

    // 0x14193a9af: cmp r10, rax
    *(bytes<0>*)<sym> = t705;

    // 0x14193a9ba: and eax, ebx
    *(bytes<0>*)<sym> = t706;

    // 0x14193aa35: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v8864;

    // 0x14193aa8a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v8949;

    // 0x14193abb2: mov qword ptr [rax], r12
    *(uint64_t*)0x7fff001fee40 = v8864;

    // 0x14193abb5: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t707;
    *(uint8_t*)0x7fff001fee4e = t708;
    *(uint8_t*)0x7fff001fee4d = t709;
    *(uint8_t*)0x7fff001fee4c = t710;
    *(uint8_t*)0x7fff001fee4b = t711;
    *(uint8_t*)0x7fff001fee4a = t712;
    *(uint8_t*)0x7fff001fee49 = t713;
    *(uint64_t*)0x7fff001fee48 = v9375;

    // 0x14193acb9: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v8862;

    // 0x14193acc7: mov qword ptr [r12 + 0x30], r9
    *(uint64_t*)0x7fff001fee70 = v9718;

    // 0x14193ad36: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14193ad3c: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t714;
    *(uint8_t*)0x7fff001fee96 = t715;
    *(uint8_t*)0x7fff001fee95 = t716;
    *(uint8_t*)0x7fff001fee94 = t717;
    *(uint8_t*)0x7fff001fee93 = t718;
    *(uint8_t*)0x7fff001fee92 = t719;
    *(uint8_t*)0x7fff001fee91 = t720;
    *(uint64_t*)0x7fff001fee90 = v9760;

    // 0x14193ad40: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1;

    // 0x14193ae01: cmp cl, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x14193af19: cmp r11, r10
    *(bytes<0>*)<sym> = v10336;

    // 0x14193af1f: cmp r10, rcx
    *(bytes<0>*)<sym> = v10358;

    // 0x14193afcd: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t721;
    *(uint8_t*)0x7fff001fef2e = t722;
    *(uint8_t*)0x7fff001fef2d = t723;
    *(uint8_t*)0x7fff001fef2c = t724;
    *(uint8_t*)0x7fff001fef2b = t725;
    *(uint8_t*)0x7fff001fef2a = t726;
    *(uint8_t*)0x7fff001fef29 = t727;
    *(uint64_t*)0x7fff001fef28 = v10770;

    // 0x14193b011: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v10857;

    // 0x14193b035: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t728;
    *(uint8_t*)0x7fff001fef46 = t729;
    *(uint8_t*)0x7fff001fef45 = t730;
    *(uint8_t*)0x7fff001fef44 = t731;
    *(uint8_t*)0x7fff001fef43 = t732;
    *(uint8_t*)0x7fff001fef42 = t733;
    *(uint8_t*)0x7fff001fef41 = t734;
    *(uint64_t*)0x7fff001fef40 = v10888;

    // 0x14193b0ca: mov qword ptr [r12 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v11054;

    // 0x14193b185: mov qword ptr [r12 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v11281;

    // 0x14193b2b1: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t735;
    *(uint8_t*)0x7fff001fefb6 = t736;
    *(uint8_t*)0x7fff001fefb5 = t737;
    *(uint8_t*)0x7fff001fefb4 = t738;
    *(uint8_t*)0x7fff001fefb3 = t739;
    *(uint8_t*)0x7fff001fefb2 = t740;
    *(uint8_t*)0x7fff001fefb1 = t741;
    *(uint64_t*)0x7fff001fefb0 = v11692;

    // 0x14193b395: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11939;

    // 0x142626f5c: push rbp
    *(uint8_t*)0x7fff001fee37 = t742;
    *(uint8_t*)0x7fff001fee36 = t743;
    *(uint8_t*)0x7fff001fee35 = t744;
    *(uint8_t*)0x7fff001fee34 = t745;
    *(uint8_t*)0x7fff001fee33 = t746;
    *(uint8_t*)0x7fff001fee32 = t747;
    *(uint8_t*)0x7fff001fee31 = t748;
    *(uint64_t*)0x7fff001fee30 = v12154;

    // 0x142626f6f: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v12181;

    // 0x142626fa0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb90ae9c8abb381a6;

    // 0x142626fa3: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v12196;

    // 0x142626fda: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v12235;

    // 0x142627012: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v12323;

    // 0x14262702e: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v12365;

    // 0x142627032: add r10d, r9d
    *(bytes<0>*)<sym> = t749;

    // 0x142627037: cmp r8, rdi
    *(bytes<0>*)<sym> = t750;

    // 0x142627042: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v12409;

    // 0x14262704e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t751;
    *(uint8_t*)0x7fff001fed76 = t752;
    *(uint8_t*)0x7fff001fed75 = t753;
    *(uint8_t*)0x7fff001fed74 = t754;
    *(uint8_t*)0x7fff001fed73 = t755;
    *(uint8_t*)0x7fff001fed72 = t756;
    *(uint8_t*)0x7fff001fed71 = t757;
    *(uint64_t*)0x7fff001fed70 = v12422;

    // 0x14262705a: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v12435;

    // 0x142627066: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v12448;

    // 0x142627075: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t758;
    *(uint8_t*)0x7fff001fed0e = t759;
    *(uint8_t*)0x7fff001fed0d = t760;
    *(uint8_t*)0x7fff001fed0c = t761;
    *(uint8_t*)0x7fff001fed0b = t762;
    *(uint8_t*)0x7fff001fed0a = t763;
    *(uint8_t*)0x7fff001fed09 = t764;
    *(uint64_t*)0x7fff001fed08 = v12461;

    // 0x142627084: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v12474;

    // 0x142627090: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v12487;

    // 0x14262709f: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t765;
    *(uint8_t*)0x7fff001fed06 = t766;
    *(uint8_t*)0x7fff001fed05 = t767;
    *(uint8_t*)0x7fff001fed04 = t768;
    *(uint8_t*)0x7fff001fed03 = t769;
    *(uint8_t*)0x7fff001fed02 = t770;
    *(uint8_t*)0x7fff001fed01 = t771;
    *(uint64_t*)0x7fff001fed00 = v12500;

    // 0x1426270b6: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t772;
    *(uint8_t*)0x7fff001fed6e = t773;
    *(uint8_t*)0x7fff001fed6d = t774;
    *(uint8_t*)0x7fff001fed6c = t775;
    *(uint8_t*)0x7fff001fed6b = t776;
    *(uint8_t*)0x7fff001fed6a = t777;
    *(uint8_t*)0x7fff001fed69 = t778;
    *(uint64_t*)0x7fff001fed68 = v12515;

    // 0x1426270cb: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v12530;

    // 0x1426270da: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v12363;

    // 0x1426270e4: cmp rdx, 0x18
    *(bytes<0>*)<sym> = t779;

    // 0x1426270eb: adc edi, esi
    *(bytes<0>*)<sym> = t780;

    // 0x1426270ed: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t781;
    *(uint8_t*)0x7fff001fed86 = t782;
    *(uint8_t*)0x7fff001fed85 = t783;
    *(uint8_t*)0x7fff001fed84 = t784;
    *(uint8_t*)0x7fff001fed83 = t785;
    *(uint8_t*)0x7fff001fed82 = t786;
    *(uint8_t*)0x7fff001fed81 = t787;
    *(uint64_t*)0x7fff001fed80 = v12237;

    // 0x142627133: cmp rax, 0x20
    *(bytes<0>*)<sym> = t788;

    // 0x142627137: adc r10d, esi
    *(bytes<0>*)<sym> = t789;

    // 0x142627152: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12742;

    // 0x142627163: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t790;
    *(uint8_t*)0x7fff001fecfe = t791;
    *(uint8_t*)0x7fff001fecfd = t792;
    *(uint8_t*)0x7fff001fecfc = t793;
    *(uint8_t*)0x7fff001fecfb = t794;
    *(uint8_t*)0x7fff001fecfa = t795;
    *(uint8_t*)0x7fff001fecf9 = t796;
    *(uint64_t*)0x7fff001fecf8 = v12513;

    // 0x142627175: add r9d, eax
    *(bytes<0>*)<sym> = t797;

    // 0x142627182: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v12664;

    // 0x142627189: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142627194: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v12836;

    // 0x14262719e: shr ecx, 0x1a
    *(bytes<0>*)<sym> = t798;

    // 0x1426271a1: and ecx, 1
    *(bytes<0>*)<sym> = t799;

    // 0x1426271bd: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t800;
    *(uint8_t*)0x7fff001fee2e = t801;
    *(uint8_t*)0x7fff001fee2d = t802;
    *(uint8_t*)0x7fff001fee2c = t803;
    *(uint8_t*)0x7fff001fee2b = t804;
    *(uint8_t*)0x7fff001fee2a = t805;
    *(uint8_t*)0x7fff001fee29 = t806;
    *(uint64_t*)0x7fff001fee28 = v12889;

    // 0x1426271c1: mov r14d, r11d
    *(bytes<0>*)<sym> = t807;

    // 0x1426271da: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v10778;

    // 0x1426272d6: movzx eax, dil
    *(bytes<0>*)<sym> = t808;
    *(bytes<0>*)<sym> = t809;

    // 0x1426272da: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t810;
    *(uint8_t*)0x7fff001fee06 = t811;
    *(uint8_t*)0x7fff001fee05 = t812;
    *(uint8_t*)0x7fff001fee04 = t813;
    *(uint8_t*)0x7fff001fee03 = t814;
    *(uint8_t*)0x7fff001fee02 = t815;
    *(uint8_t*)0x7fff001fee01 = t816;
    *(uint64_t*)0x7fff001fee00 = v13263;

    // 0x142627328: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t817;
    *(uint8_t*)0x7fff001fedbe = t818;
    *(uint8_t*)0x7fff001fedbd = t819;
    *(uint8_t*)0x7fff001fedbc = t820;
    *(uint8_t*)0x7fff001fedbb = t821;
    *(uint8_t*)0x7fff001fedba = t822;
    *(uint8_t*)0x7fff001fedb9 = t823;
    *(uint64_t*)0x7fff001fedb8 = v13337;

    // 0x142627346: cmp r8, rcx
    *(bytes<0>*)<sym> = v13383;

    // 0x142627349: adc r9d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t824;

    // 0x142627350: shr esi, 0x1a
    *(bytes<0>*)<sym> = t825;

    // 0x142627353: and esi, 1
    *(bytes<0>*)<sym> = t826;

    // 0x142627356: cmp rdx, rcx
    *(bytes<0>*)<sym> = v13376;

    // 0x14262748b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v13814;

    // 0x14262748f: mov eax, edx
    *(bytes<0>*)<sym> = t827;

    // 0x142627499: movzx r9d, cl
    *(bytes<0>*)<sym> = t828;
    *(bytes<0>*)<sym> = t829;

    // 0x14262749d: and r9d, 1
    *(bytes<0>*)<sym> = t830;

    // 0x1426274c1: add ecx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t831;

    // 0x1426274cf: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v13898;

    // 0x1426274f3: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t832;
    *(uint8_t*)0x7fff001fed26 = t833;
    *(uint8_t*)0x7fff001fed25 = t834;
    *(uint8_t*)0x7fff001fed24 = t835;
    *(uint8_t*)0x7fff001fed23 = t836;
    *(uint8_t*)0x7fff001fed22 = t837;
    *(uint8_t*)0x7fff001fed21 = t838;
    *(uint64_t*)0x7fff001fed20 = v13872;

    // 0x1426274ff: cmp qword ptr [rbp - 0x10], rcx
    *(bytes<0>*)<sym> = t839;

    // 0x142627506: cmp rdx, rcx
    *(bytes<0>*)<sym> = t840;

    // 0x14262750e: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t841;
    *(uint8_t*)0x7fff001fedb6 = t842;
    *(uint8_t*)0x7fff001fedb5 = t843;
    *(uint8_t*)0x7fff001fedb4 = t844;
    *(uint8_t*)0x7fff001fedb3 = t845;
    *(uint8_t*)0x7fff001fedb2 = t846;
    *(uint8_t*)0x7fff001fedb1 = t847;
    *(uint64_t*)0x7fff001fedb0 = v13894;

    // 0x142627512: adc esi, ebx
    *(bytes<0>*)<sym> = t848;

    // 0x142627514: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9c = t849;
    *(uint32_t*)0x7fff001fed9c = t850;

    // 0x142627578: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v14117;

    // 0x142627580: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v14132;

    // 0x14262759c: cmp rdx, rcx
    *(bytes<0>*)<sym> = t851;

    // 0x1426275a2: adc ecx, ebx
    *(bytes<0>*)<sym> = t852;

    // 0x142627663: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v14387;

    // 0x1426276e0: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v14339;

    // 0x142627721: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v14617;

    // 0x14262772b: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v14634;

    // 0x142627741: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x3e;
    *(uint8_t*)0x7fff001fed4e = 0xea;
    *(uint8_t*)0x7fff001fed4d = 0xcf;
    *(uint8_t*)0x7fff001fed4c = 0x95;
    *(uint8_t*)0x7fff001fed4b = 0xd4;
    *(uint8_t*)0x7fff001fed4a = 0x3f;
    *(uint8_t*)0x7fff001fed49 = 0x7f;
    *(uint64_t*)0x7fff001fed48 = v14669;

    // 0x142627788: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v14749;

    // 0x142627799: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v14771;

    // 0x1426277d5: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v14841;

    // 0x1426277f1: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426277fc: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142627824: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v14975;

    // 0x142627832: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142627847: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14262784e: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426278d9: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v15211;

    // 0x1426279aa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2d4625addf245ed;

    // 0x1426279b7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v15469;

    // 0x142627ab3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15762;

    // 0x142627b18: cmp rsi, rcx
    *(bytes<0>*)<sym> = v15837;

    // 0x142627b1b: adc edi, eax
    *(bytes<0>*)<sym> = t853;

    // 0x142627b8c: cmp r14, rcx
    *(bytes<0>*)<sym> = t854;

    // 0x142627b9e: mov qword ptr [rbx + rcx], rsi
    *(uint64_t*)0x7fff001feda0 = v16017;

    // 0x142627ba9: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v16034;

    // 0x142627bb1: mov qword ptr [r10 + rcx], rsi
    *(uint64_t*)0x7fff001feda0 = v16034;

    // 0x142627bba: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v16060;

    // 0x142627bf2: mov qword ptr [r12 + rbx], rcx
    *(uint64_t*)0x7fff001feda0 = v16117;

    // 0x142627c0c: cmp r14, rcx
    *(bytes<0>*)<sym> = t855;

    // 0x142627c52: cmp r14, rcx
    *(bytes<0>*)<sym> = t856;

    // 0x142627c8f: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = t857;
    *(uint8_t*)0x7fff001fedce = t858;
    *(uint8_t*)0x7fff001fedcd = t859;
    *(uint8_t*)0x7fff001fedcc = t860;
    *(uint8_t*)0x7fff001fedcb = t861;
    *(uint8_t*)0x7fff001fedca = t862;
    *(uint8_t*)0x7fff001fedc9 = t863;
    *(uint64_t*)0x7fff001fedc8 = v16313;

    // 0x142627cac: and r13d, r10d
    *(bytes<0>*)<sym> = t864;

    // 0x142627cb5: movzx ecx, byte ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t865;

    // 0x142627d02: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v16405;

    // 0x142627e06: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v16763;

    // 0x142627e11: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = 0x3c;
    *(uint8_t*)0x7fff001fee46 = 0x50;
    *(uint8_t*)0x7fff001fee45 = 0x6f;
    *(uint8_t*)0x7fff001fee44 = 0x3b;
    *(uint8_t*)0x7fff001fee43 = 0x38;
    *(uint8_t*)0x7fff001fee42 = 0xb9;
    *(uint8_t*)0x7fff001fee41 = 0x9e;
    *(uint64_t*)0x7fff001fee40 = v16763;

    // 0x142627e14: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t866;
    *(uint8_t*)0x7fff001fee4e = t867;
    *(uint8_t*)0x7fff001fee4d = t868;
    *(uint8_t*)0x7fff001fee4c = t869;
    *(uint8_t*)0x7fff001fee4b = t870;
    *(uint8_t*)0x7fff001fee4a = t871;
    *(uint8_t*)0x7fff001fee49 = t872;
    *(uint64_t*)0x7fff001fee48 = v16729;

    // 0x142627e9b: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v16459;

    // 0x142627eba: mov qword ptr [r11 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v16979;

    // 0x142627ec1: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v16880;

    // 0x142627f1e: mov qword ptr [r11 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v17113;

    // 0x142627f98: mov qword ptr [r11 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t873;
    *(uint8_t*)0x7fff001feece = t874;
    *(uint8_t*)0x7fff001feecd = t875;
    *(uint8_t*)0x7fff001feecc = t876;
    *(uint8_t*)0x7fff001feecb = t877;
    *(uint8_t*)0x7fff001feeca = t878;
    *(uint8_t*)0x7fff001feec9 = t879;
    *(uint64_t*)0x7fff001feec8 = v17270;

    // 0x142627fc8: mov qword ptr [r11 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t880;
    *(uint8_t*)0x7fff001fef2e = t881;
    *(uint8_t*)0x7fff001fef2d = t882;
    *(uint8_t*)0x7fff001fef2c = t883;
    *(uint8_t*)0x7fff001fef2b = t884;
    *(uint8_t*)0x7fff001fef2a = t885;
    *(uint8_t*)0x7fff001fef29 = t886;
    *(uint64_t*)0x7fff001fef28 = v17319;

    // 0x142627fe5: cmp edx, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x142627ffd: cmp esi, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426280ed: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v17107;

    // 0x1426280f8: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0xfc;
    *(uint8_t*)0x7fff001fef35 = 0x55;
    *(uint8_t*)0x7fff001fef34 = 0x86;
    *(uint8_t*)0x7fff001fef33 = 0x7f;
    *(uint8_t*)0x7fff001fef32 = 0xce;
    *(uint8_t*)0x7fff001fef31 = 0x9e;
    *(uint64_t*)0x7fff001fef30 = v17713;

    // 0x1426281c8: cmp rdx, 0x28
    *(bytes<0>*)<sym> = t887;

    // 0x1426281d0: adc eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t888;

    // 0x1426281d6: mov qword ptr [r12 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t889;
    *(uint8_t*)0x7fff001fef46 = t890;
    *(uint8_t*)0x7fff001fef45 = t891;
    *(uint8_t*)0x7fff001fef44 = t892;
    *(uint8_t*)0x7fff001fef43 = t893;
    *(uint8_t*)0x7fff001fef42 = t894;
    *(uint8_t*)0x7fff001fef41 = t895;
    *(uint64_t*)0x7fff001fef40 = v17834;

    // 0x142628220: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t896;
    *(uint8_t*)0x7fff001fefb6 = t897;
    *(uint8_t*)0x7fff001fefb5 = t898;
    *(uint8_t*)0x7fff001fefb4 = t899;
    *(uint8_t*)0x7fff001fefb3 = t900;
    *(uint8_t*)0x7fff001fefb2 = t901;
    *(uint8_t*)0x7fff001fefb1 = t902;
    *(uint64_t*)0x7fff001fefb0 = v18058;

    // 0x1426282ce: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0x98;
    *(uint8_t*)0x7fff001fefde = 0x61;
    *(uint8_t*)0x7fff001fefdd = 0xa3;
    *(uint8_t*)0x7fff001fefdc = 0x9e;
    *(uint8_t*)0x7fff001fefdb = 0x79;
    *(uint8_t*)0x7fff001fefda = 0x85;
    *(uint8_t*)0x7fff001fefd9 = 0x7c;
    *(uint64_t*)0x7fff001fefd8 = v18259;

    // 0x1426282e0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x9b;
    *(uint8_t*)0x7fff001fefe6 = 0xeb;
    *(uint8_t*)0x7fff001fefe5 = 0x54;
    *(uint8_t*)0x7fff001fefe4 = 0x68;
    *(uint8_t*)0x7fff001fefe3 = 0x21;
    *(uint8_t*)0x7fff001fefe2 = 0xa5;
    *(uint8_t*)0x7fff001fefe1 = 0xce;
    *(uint64_t*)0x7fff001fefe0 = v18278;

    // 0x1426282fc: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xe7;
    *(uint8_t*)0x7fff001fefee = 0xf2;
    *(uint8_t*)0x7fff001fefed = 0xc3;
    *(uint8_t*)0x7fff001fefec = 0xa2;
    *(uint8_t*)0x7fff001fefeb = 0x6f;
    *(uint8_t*)0x7fff001fefea = 0x26;
    *(uint8_t*)0x7fff001fefe9 = 0x5c;
    *(uint64_t*)0x7fff001fefe8 = v18301;

    // 0x140bd0263: push rbp
    *(uint8_t*)0x7fff001fee37 = t903;
    *(uint8_t*)0x7fff001fee36 = t904;
    *(uint8_t*)0x7fff001fee35 = t905;
    *(uint8_t*)0x7fff001fee34 = t906;
    *(uint8_t*)0x7fff001fee33 = t907;
    *(uint8_t*)0x7fff001fee32 = t908;
    *(uint8_t*)0x7fff001fee31 = t909;
    *(uint64_t*)0x7fff001fee30 = v18522;

    // 0x140bd0272: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = 0x3c;
    *(uint8_t*)0x7fff001febbe = 0x50;
    *(uint8_t*)0x7fff001febbd = 0x6f;
    *(uint8_t*)0x7fff001febbc = 0x3b;
    *(uint8_t*)0x7fff001febbb = 0x38;
    *(uint8_t*)0x7fff001febba = 0xb9;
    *(uint8_t*)0x7fff001febb9 = 0x9e;
    *(uint64_t*)0x7fff001febb8 = v18549;

    // 0x140bd027e: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t910;
    *(uint8_t*)0x7fff001fed16 = t911;
    *(uint8_t*)0x7fff001fed15 = t912;
    *(uint8_t*)0x7fff001fed14 = t913;
    *(uint8_t*)0x7fff001fed13 = t914;
    *(uint8_t*)0x7fff001fed12 = t915;
    *(uint8_t*)0x7fff001fed11 = t916;
    *(uint64_t*)0x7fff001fed10 = v18562;

    // 0x140bd028a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18575;

    // 0x140bd0293: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t917;
    *(uint8_t*)0x7fff001fecfe = t918;
    *(uint8_t*)0x7fff001fecfd = t919;
    *(uint8_t*)0x7fff001fecfc = t920;
    *(uint8_t*)0x7fff001fecfb = t921;
    *(uint8_t*)0x7fff001fecfa = t922;
    *(uint8_t*)0x7fff001fecf9 = t923;
    *(uint64_t*)0x7fff001fecf8 = v18588;

    // 0x140bd02a2: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v18601;

    // 0x140bd02ae: mov qword ptr [rbp - 0x240], rsi
    *(uint8_t*)0x7fff001febf7 = t924;
    *(uint8_t*)0x7fff001febf6 = t925;
    *(uint8_t*)0x7fff001febf5 = t926;
    *(uint8_t*)0x7fff001febf4 = t927;
    *(uint8_t*)0x7fff001febf3 = t928;
    *(uint8_t*)0x7fff001febf2 = t929;
    *(uint8_t*)0x7fff001febf1 = t930;
    *(uint64_t*)0x7fff001febf0 = v18614;

    // 0x140bd02d7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2f153628b8ab4520;

    // 0x140bd02fd: mov qword ptr [rbp - 0x280], rcx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint8_t*)0x7fff001febb3 = 0x40;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x3d;
    *(uint64_t*)0x7fff001febb0 = v18685;

    // 0x140bd030e: mov qword ptr [rbp - 0x2a8], r12
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x7f;
    *(uint8_t*)0x7fff001feb8c = 0xff;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x1f;
    *(uint8_t*)0x7fff001feb89 = 0xee;
    *(uint64_t*)0x7fff001feb88 = v17334;

    // 0x140bd031d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t931;
    *(uint8_t*)0x7fff001fecf6 = t932;
    *(uint8_t*)0x7fff001fecf5 = t933;
    *(uint8_t*)0x7fff001fecf4 = t934;
    *(uint8_t*)0x7fff001fecf3 = t935;
    *(uint8_t*)0x7fff001fecf2 = t936;
    *(uint8_t*)0x7fff001fecf1 = t937;
    *(uint64_t*)0x7fff001fecf0 = v18729;

    // 0x140bd032c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xb4;
    *(uint8_t*)0x7fff001fedd6 = 0xfc;
    *(uint8_t*)0x7fff001fedd5 = 0x55;
    *(uint8_t*)0x7fff001fedd4 = 0x86;
    *(uint8_t*)0x7fff001fedd3 = 0x7f;
    *(uint8_t*)0x7fff001fedd2 = 0xce;
    *(uint8_t*)0x7fff001fedd1 = 0x9e;
    *(uint64_t*)0x7fff001fedd0 = v18742;

    // 0x140bd0338: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t938;
    *(uint8_t*)0x7fff001fece6 = t939;
    *(uint8_t*)0x7fff001fece5 = t940;
    *(uint8_t*)0x7fff001fece4 = t941;
    *(uint8_t*)0x7fff001fece3 = t942;
    *(uint8_t*)0x7fff001fece2 = t943;
    *(uint8_t*)0x7fff001fece1 = t944;
    *(uint64_t*)0x7fff001fece0 = v18755;

    // 0x140bd0347: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t945;
    *(uint8_t*)0x7fff001fed6e = t946;
    *(uint8_t*)0x7fff001fed6d = t947;
    *(uint8_t*)0x7fff001fed6c = t948;
    *(uint8_t*)0x7fff001fed6b = t949;
    *(uint8_t*)0x7fff001fed6a = t950;
    *(uint8_t*)0x7fff001fed69 = t951;
    *(uint64_t*)0x7fff001fed68 = v18768;

    // 0x140bd035e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18783;

    // 0x140bd036d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t952;
    *(uint8_t*)0x7fff001fedbe = t953;
    *(uint8_t*)0x7fff001fedbd = t954;
    *(uint8_t*)0x7fff001fedbc = t955;
    *(uint8_t*)0x7fff001fedbb = t956;
    *(uint8_t*)0x7fff001fedba = t957;
    *(uint8_t*)0x7fff001fedb9 = t958;
    *(uint64_t*)0x7fff001fedb8 = v18796;

    // 0x140bd0379: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t959;
    *(uint8_t*)0x7fff001febc6 = t960;
    *(uint8_t*)0x7fff001febc5 = t961;
    *(uint8_t*)0x7fff001febc4 = t962;
    *(uint8_t*)0x7fff001febc3 = t963;
    *(uint8_t*)0x7fff001febc2 = t964;
    *(uint8_t*)0x7fff001febc1 = t965;
    *(uint64_t*)0x7fff001febc0 = v18809;

    // 0x140bd03af: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd03da: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v18908;

    // 0x140bd03e0: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd03e9: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd04b3: mov qword ptr [rbp - 0x208], r12
    *(uint8_t*)0x7fff001fec2f = 0xe7;
    *(uint8_t*)0x7fff001fec2e = 0xe6;
    *(uint8_t*)0x7fff001fec2d = 0xed;
    *(uint8_t*)0x7fff001fec2c = 0xc;
    *(uint8_t*)0x7fff001fec2b = 0xe4;
    *(uint8_t*)0x7fff001fec2a = 0x6c;
    *(uint8_t*)0x7fff001fec29 = 0x21;
    *(uint64_t*)0x7fff001fec28 = v19117;

    // 0x140bd04cc: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v19215;

    // 0x140bd04e3: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v19132;

    // 0x140bd0519: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v19306;

    // 0x140bd056c: mov qword ptr [rdx + rax], r8
    *(uint8_t*)0x7fff001feddf = t966;
    *(uint8_t*)0x7fff001fedde = t967;
    *(uint8_t*)0x7fff001feddd = t968;
    *(uint8_t*)0x7fff001feddc = t969;
    *(uint8_t*)0x7fff001feddb = t970;
    *(uint8_t*)0x7fff001fedda = t971;
    *(uint8_t*)0x7fff001fedd9 = t972;
    *(uint64_t*)0x7fff001fedd8 = v19402;

    // 0x140bd0586: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd05a6: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd05b3: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0601: mov qword ptr [rbp - 0x238], r11
    *(uint8_t*)0x7fff001febff = t973;
    *(uint8_t*)0x7fff001febfe = t974;
    *(uint8_t*)0x7fff001febfd = t975;
    *(uint8_t*)0x7fff001febfc = t976;
    *(uint8_t*)0x7fff001febfb = t977;
    *(uint8_t*)0x7fff001febfa = t978;
    *(uint8_t*)0x7fff001febf9 = t979;
    *(uint64_t*)0x7fff001febf8 = v19421;

    // 0x140bd0608: mov qword ptr [rdi + rax], r11
    *(uint8_t*)0x7fff001feddf = t973;
    *(uint8_t*)0x7fff001fedde = t974;
    *(uint8_t*)0x7fff001feddd = t975;
    *(uint8_t*)0x7fff001feddc = t976;
    *(uint8_t*)0x7fff001feddb = t977;
    *(uint8_t*)0x7fff001fedda = t978;
    *(uint8_t*)0x7fff001fedd9 = t979;
    *(uint64_t*)0x7fff001fedd8 = v19421;

    // 0x140bd0619: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x32;
    *(uint8_t*)0x7fff001feda6 = 0x74;
    *(uint8_t*)0x7fff001feda5 = 0x35;
    *(uint8_t*)0x7fff001feda4 = 0xd8;
    *(uint8_t*)0x7fff001feda3 = 0x2c;
    *(uint8_t*)0x7fff001feda2 = 0x6e;
    *(uint8_t*)0x7fff001feda1 = 0x6a;
    *(uint64_t*)0x7fff001feda0 = v19648;

    // 0x140bd0641: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t980;
    *(uint8_t*)0x7fff001fee26 = t981;
    *(uint8_t*)0x7fff001fee25 = t982;
    *(uint8_t*)0x7fff001fee24 = t983;
    *(uint8_t*)0x7fff001fee23 = t984;
    *(uint8_t*)0x7fff001fee22 = t985;
    *(uint8_t*)0x7fff001fee21 = t986;
    *(uint64_t*)0x7fff001fee20 = v19689;

    // 0x140bd064f: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fedd8 = v19041;

    // 0x140bd0663: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t987;
    *(uint8_t*)0x7fff001fede6 = t988;
    *(uint8_t*)0x7fff001fede5 = t989;
    *(uint8_t*)0x7fff001fede4 = t990;
    *(uint8_t*)0x7fff001fede3 = t991;
    *(uint8_t*)0x7fff001fede2 = t992;
    *(uint8_t*)0x7fff001fede1 = t993;
    *(uint64_t*)0x7fff001fede0 = v19679;

    // 0x140bd067b: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v19349;

    // 0x140bd06d8: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x11f = 0x0;
    *(uint8_t*)0x11e = 0x0;
    *(uint8_t*)0x11d = 0x0;
    *(uint8_t*)0x11c = 0x0;
    *(uint8_t*)0x11b = 0x0;
    *(uint8_t*)0x11a = 0x0;
    *(uint8_t*)0x119 = 0x0;
    *(uint64_t*)0x118 = v19883;

    // 0x140bd0700: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = t994;
    *(uint8_t*)0x7fff001fee1e = t995;
    *(uint8_t*)0x7fff001fee1d = t996;
    *(uint8_t*)0x7fff001fee1c = t997;
    *(uint8_t*)0x7fff001fee1b = t998;
    *(uint8_t*)0x7fff001fee1a = t999;
    *(uint8_t*)0x7fff001fee19 = t1000;
    *(uint64_t*)0x7fff001fee18 = v18781;

    // 0x140bd070d: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = t1001;
    *(uint8_t*)0x7fff001fec06 = t1002;
    *(uint8_t*)0x7fff001fec05 = t1003;
    *(uint8_t*)0x7fff001fec04 = t1004;
    *(uint8_t*)0x7fff001fec03 = t1005;
    *(uint8_t*)0x7fff001fec02 = t1006;
    *(uint8_t*)0x7fff001fec01 = t1007;
    *(uint64_t*)0x7fff001fec00 = v19944;

    // 0x140bd0717: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t1008;
    *(uint8_t*)0x7fff001fed5e = t1009;
    *(uint8_t*)0x7fff001fed5d = t1010;
    *(uint8_t*)0x7fff001fed5c = t1011;
    *(uint8_t*)0x7fff001fed5b = t1012;
    *(uint8_t*)0x7fff001fed5a = t1013;
    *(uint8_t*)0x7fff001fed59 = t1014;
    *(uint64_t*)0x7fff001fed58 = v19965;

    // 0x140bd0728: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x98;
    *(uint8_t*)0x7fff001fee16 = 0x61;
    *(uint8_t*)0x7fff001fee15 = 0xa3;
    *(uint8_t*)0x7fff001fee14 = 0x9e;
    *(uint8_t*)0x7fff001fee13 = 0x79;
    *(uint8_t*)0x7fff001fee12 = 0x85;
    *(uint8_t*)0x7fff001fee11 = 0x7c;
    *(uint64_t*)0x7fff001fee10 = v19390;

    // 0x140bd0742: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x32;
    *(uint8_t*)0x7fff001fec0e = 0x73;
    *(uint8_t*)0x7fff001fec0d = 0xe6;
    *(uint8_t*)0x7fff001fec0c = 0xb7;
    *(uint8_t*)0x7fff001fec0b = 0xc3;
    *(uint8_t*)0x7fff001fec0a = 0x8c;
    *(uint8_t*)0x7fff001fec09 = 0x99;
    *(uint64_t*)0x7fff001fec08 = v19915;

    // 0x140bd0757: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18655;

    // 0x140bd078a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v19869;

    // 0x140bd0799: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v20129;

    // 0x140bd07a3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v20149;

    // 0x140bd07f1: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v20251;

    // 0x140bd0807: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v20280;

    // 0x140bd0812: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20298;

    // 0x140bd0828: mov dword ptr [rbp - 0x28], r11d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140bd083e: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0843: mov dword ptr [r9 + rsi], r10d
    *(uint32_t*)0x7fff001fedd8 = 0x5b6f9928;

    // 0x140bd086d: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v20240;

    // 0x140bd0874: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0883: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v20467;

    // 0x140bd08bf: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd08cb: cmp edx, 0x48
    *(bytes<0>*)<sym> = 0x50;

    // 0x140bd08df: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd08e4: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd08fd: mov qword ptr [rbp - 0x290], rsi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v20661;

    // 0x140bd0907: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v20679;

    // 0x140bd0922: cmp dword ptr [rbp - 0x28], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd092a: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0949: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v20804;

    // 0x140bd0985: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd099b: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd09a6: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0a07: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v21077;

    // 0x140bd0a1b: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t1015;
    *(uint8_t*)0x7fff001fedee = t1016;
    *(uint8_t*)0x7fff001feded = t1017;
    *(uint8_t*)0x7fff001fedec = t1018;
    *(uint8_t*)0x7fff001fedeb = t1019;
    *(uint8_t*)0x7fff001fedea = t1020;
    *(uint8_t*)0x7fff001fede9 = t1021;
    *(uint64_t*)0x7fff001fede8 = v21105;

    // 0x140bd0a3c: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x140bd0a54: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21171;

    // 0x140bd0a5d: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x140bd0a68: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0a90: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0a99: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0ab2: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21255;

    // 0x140bd0b5a: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0xde;
    *(uint8_t*)0x7fff001fec4e = 0xd9;
    *(uint8_t*)0x7fff001fec4d = 0xce;
    *(uint8_t*)0x7fff001fec4c = 0xf7;
    *(uint8_t*)0x7fff001fec4b = 0xbb;
    *(uint8_t*)0x7fff001fec4a = 0x64;
    *(uint8_t*)0x7fff001fec49 = 0x4c;
    *(uint64_t*)0x7fff001fec48 = v21438;

    // 0x140bd0bb9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdb098219852afd27;

    // 0x140bd0bf8: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v21690;

    // 0x140bd0c12: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21709;

    // 0x140bd0c19: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21130;

    // 0x140bd0c32: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x4;
    *(uint8_t*)0x7fff001fec61 = 0x17;
    *(uint64_t*)0x7fff001fec60 = v21748;

    // 0x140bd0c43: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x417c3;

    // 0x140bd0c56: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x62;
    *(uint8_t*)0x7fff001fec81 = 0x37;
    *(uint64_t*)0x7fff001fec80 = v21784;

    // 0x140bd0c5d: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x412bb;

    // 0x140bd0c6e: cmp edi, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x6237f0;

    // 0x140bd0cc3: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v21670;

    // 0x140bd0ddf: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v22257;

    // 0x140bd0dea: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v22270;

    // 0x140bd0df5: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v22283;

    // 0x140bd0e7b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0e83: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x1;
    *(uint32_t*)0x7fff001fec78 = 0x1;

    // 0x140bd0e96: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22306;

    // 0x140bd0ebf: mov qword ptr [rcx + r9], r14
    *(uint8_t*)0x7fff001feddf = 0x2d;
    *(uint8_t*)0x7fff001fedde = 0x8b;
    *(uint8_t*)0x7fff001feddd = 0x99;
    *(uint8_t*)0x7fff001feddc = 0x29;
    *(uint8_t*)0x7fff001feddb = 0x6b;
    *(uint8_t*)0x7fff001fedda = 0x94;
    *(uint8_t*)0x7fff001fedd9 = 0x3a;
    *(uint64_t*)0x7fff001fedd8 = v22206;

    // 0x140bd0eca: mov qword ptr [rbp - 0x1f8], r10
    *(uint8_t*)0x7fff001fec3f = 0x92;
    *(uint8_t*)0x7fff001fec3e = 0x39;
    *(uint8_t*)0x7fff001fec3d = 0x3d;
    *(uint8_t*)0x7fff001fec3c = 0x21;
    *(uint8_t*)0x7fff001fec3b = 0xe8;
    *(uint8_t*)0x7fff001fec3a = 0x17;
    *(uint8_t*)0x7fff001fec39 = 0x52;
    *(uint64_t*)0x7fff001fec38 = v22355;

    // 0x140bd0ee0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0ee9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v22553;

    // 0x140bd0f2e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bd0f39: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x1;
    *(uint32_t*)0x7fff001fec40 = 0x1;

    // 0x140bd0f60: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1022;
    *(uint8_t*)0x7fff001fedee = t1023;
    *(uint8_t*)0x7fff001feded = t1024;
    *(uint8_t*)0x7fff001fedec = t1025;
    *(uint8_t*)0x7fff001fedeb = t1026;
    *(uint8_t*)0x7fff001fedea = t1027;
    *(uint8_t*)0x7fff001fede9 = t1028;
    *(uint64_t*)0x7fff001fede8 = v22684;

    // 0x140bd0f64: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0xcb;
    *(uint8_t*)0x7fff001fed46 = 0x8d;
    *(uint8_t*)0x7fff001fed45 = 0x25;
    *(uint8_t*)0x7fff001fed44 = 0xa8;
    *(uint8_t*)0x7fff001fed43 = 0xb4;
    *(uint8_t*)0x7fff001fed42 = 0x6f;
    *(uint8_t*)0x7fff001fed41 = 0x63;
    *(uint64_t*)0x7fff001fed40 = v22233;

    // 0x140bd0f73: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t1029;
    *(uint8_t*)0x7fff001fec8e = t1030;
    *(uint8_t*)0x7fff001fec8d = t1031;
    *(uint8_t*)0x7fff001fec8c = t1032;
    *(uint8_t*)0x7fff001fec8b = t1033;
    *(uint8_t*)0x7fff001fec8a = t1034;
    *(uint8_t*)0x7fff001fec89 = t1035;
    *(uint64_t*)0x7fff001fec88 = v22718;

    // 0x140bd0f88: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1036;
    *(uint8_t*)0x7fff001fedfe = t1037;
    *(uint8_t*)0x7fff001fedfd = t1038;
    *(uint8_t*)0x7fff001fedfc = t1039;
    *(uint8_t*)0x7fff001fedfb = t1040;
    *(uint8_t*)0x7fff001fedfa = t1041;
    *(uint8_t*)0x7fff001fedf9 = t1042;
    *(uint64_t*)0x7fff001fedf8 = v22739;

    // 0x140bd10a4: mov qword ptr [rbp - 0x268], r11
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x6b;
    *(uint8_t*)0x7fff001febca = 0x94;
    *(uint8_t*)0x7fff001febc9 = 0x3a;
    *(uint64_t*)0x7fff001febc8 = v22780;

    // 0x140bd10b4: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v23089;

    // 0x140bd10c5: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fec93 = 0x3;
    *(uint8_t*)0x7fff001fec92 = 0x94;
    *(uint8_t*)0x7fff001fec91 = 0x3a;
    *(uint8_t*)0x7fff001fec90 = 0x8a;
    *(uint32_t*)0x7fff001fec90 = 0x3943a8a;

    // 0x140bd10d8: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfb943a8a;

    // 0x140bd10f5: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23185;

    // 0x140bd1104: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23213;

    // 0x140bd111c: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t1043;
    *(uint8_t*)0x7fff001feca6 = t1044;
    *(uint8_t*)0x7fff001feca5 = t1045;
    *(uint8_t*)0x7fff001feca4 = t1046;
    *(uint8_t*)0x7fff001feca3 = t1047;
    *(uint8_t*)0x7fff001feca2 = t1048;
    *(uint8_t*)0x7fff001feca1 = t1049;
    *(uint64_t*)0x7fff001feca0 = v23263;

    // 0x140bd113b: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xef;

    // 0x140bd1140: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bd114e: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0xd7;
    *(uint64_t*)0x7fff001fec68 = v23347;

    // 0x140bd115c: mov qword ptr [rbp - 0x1d8], rsi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x6b;
    *(uint8_t*)0x7fff001fec5a = 0x94;
    *(uint8_t*)0x7fff001fec59 = 0x3a;
    *(uint64_t*)0x7fff001fec58 = v23284;

    // 0x140bd1169: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x12;
    *(uint64_t*)0x7fff001fec50 = v23367;

    // 0x140bd1170: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x6b;
    *(uint8_t*)0x7fff001fed7e = 0x95;
    *(uint8_t*)0x7fff001fed7d = 0x11;
    *(uint8_t*)0x7fff001fed7c = 0xb2;
    *(uint32_t*)0x7fff001fed7c = 0x6b9511b2;

    // 0x140bd117d: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x6b;
    *(uint8_t*)0x7fff001fec72 = 0x94;
    *(uint8_t*)0x7fff001fec71 = 0xed;
    *(uint64_t*)0x7fff001fec70 = v23411;

    // 0x140bd11a8: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x2410;

    // 0x140bd11ae: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x3a8a;

    // 0x140bd11e0: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x26;
    *(uint8_t*)0x7fff001fee05 = 0xed;
    *(uint8_t*)0x7fff001fee04 = 0x96;
    *(uint32_t*)0x7fff001fee04 = 0x26ed96;

    // 0x140bd11ee: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x51;
    *(uint8_t*)0x7fff001fed81 = 0xd0;
    *(uint32_t*)0x7fff001fed80 = 0x51d0dd;
```
