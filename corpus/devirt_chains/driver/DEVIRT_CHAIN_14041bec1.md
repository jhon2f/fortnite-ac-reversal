# Devirtualized pseudocode — chain driver_14041bec1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041bec1` |
| seed | `0xfee42557327f6f64` |
| insns_emulated | `4000` |
| expected_insns | `7598` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1411dc0ad` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3567 |
| raw mem_writes | 2863 |
| stmts after lifting | 6430 |
| constant-only writes before fold | 4260 |
| constant-only writes after fold  | 4260 |
| byte-stores coalesced | 275 |
| stmts killed by DCE | 2779 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x8ca91973a6962925
   r12 = 0xffff
   r13 = 0x3fff
   rsp = 0x7fff001fe950
   rip = 0x1411dc0b3
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3023)
    t2 = zext<?>(v3026)
    t3 = zext<?>(v3034)
    t4 = zext<?>(v3043)
    t5 = (v3051 >> 0x1c)
    t6 = zext<?>(v3084)
    t7 = zext<?>(v3087)
    t8 = zext<?>(v3105)
    t9 = zext<?>(v3108)
   t10 = (v3109 << 0x1c)
   t11 = (v3044 | v3119)
   t12 = (v3133 >> 0x38)
   t13 = zext<?>(v3159)
   t14 = zext<?>(v3175)
   t15 = zext<?>(v3192)
   t16 = concat(extract<63:8>(v3221), (extract<7:0>(v3192) & extract<7:0>(v3142)))
   t17 = concat(0x8ba3, (0xff * zext<16>((extract<7:0>(v3192) & extract<7:0>(v3142)))))
   t18 = zext<?>(v3249)
   t19 = zext<?>(v3259)
   t20 = zext<?>(v3262)
   t21 = zext<?>(v3270)
   t22 = zext<?>(v3293)
   t23 = zext<?>(v3296)
   t24 = concat(extract<63:8>(v3245), ((extract<7:0>((0xff * zext<16>((extract<7:0>(v3192) & extract<7:0>(v3142))))) + extract<7:0>((v3223 + v3142))) + zext<?>(v3287)))
   t25 = zext<?>(v3308)
   t26 = (v3309 << 0x38)
   t27 = (v3126 & v3318)
   t28 = (v3320 | v3311)
   t29 = (v3931 - v3327)
   t30 = (v3960 - v3327)
   t31 = (v3941 + v3327)
   t32 = (v3962 - v3941)
   t33 = zext<?>(v3981)
   t34 = (v3982 << 0x38)
   t35 = (v3991 & v3993)
   t36 = (v3995 | v3984)
   t37 = (v4107 - v4002)
   t38 = (v4121 - v4002)
   t39 = (v4123 - v4117)
   t40 = (v3750 - v4047)
   t41 = (v4225 + v4218)
   t42 = (v4241 + v4233)
   t43 = (v4117 + v4002)
   t44 = (v13106 + v13110)
   t45 = (v13317 + v13313)
   t46 = (v13289 - v13317)
   t47 = (v13345 + v13319)
   t48 = (v13321 - v13386)
   t49 = (v13398 + v13390)
   t50 = (v13386 + v13762)
   t51 = (v13934 * v3763)
   t52 = zext<?>(v14058)
   t53 = zext<?>(v14063)
   t54 = zext<?>(v14071)
   t55 = zext<?>(v14074)
   t56 = (v14082 >> 0x1c)
   t57 = zext<?>(v14104)
   t58 = zext<?>(v14107)
   t59 = (v14117 >> 0x1c)
   t60 = concat(0x0, (((~(v14135) & ~(v14139)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v14143)
   t62 = zext<?>(v14152)
   t63 = (v14153 << 0x1c)
   t64 = (v14075 | v14163)
   t65 = (v14177 >> 0x38)
   t66 = (v13942 >> 0x38)
   t67 = concat(extract<63:8>(v14186), (extract<7:0>(v14186) + extract<7:0>(v14179)))
   t68 = zext<?>(v14201)
   t69 = concat(extract<63:8>(v14108), (((~(v14211) & ~(v14215)) == 1) ? 0x1 : 0x0))
   t70 = concat(extract<63:8>(v14202), ((v14224 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, ((((~(v14135) & ~(v14139)) == 1) ? 0x1 : 0x0) & ((v14224 == 1) ? 0x1 : 0x0)))
   t72 = concat(0x0, (((((~(v14135) & ~(v14139)) == 1) ? 0x1 : 0x0) & ((v14224 == 1) ? 0x1 : 0x0)) | (((~(v14211) & ~(v14215)) == 1) ? 0x1 : 0x0)))
   t73 = concat(0x0, ((((((~(v14135) & ~(v14139)) == 1) ? 0x1 : 0x0) & ((v14224 == 1) ? 0x1 : 0x0)) | (((~(v14211) & ~(v14215)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v14186) + extract<7:0>(v14179))))
   t74 = zext<?>(v14251)
   t75 = (v14252 << 0x38)
   t76 = (v14170 & v14261)
   t77 = (v14263 | v14254)
   t78 = (v14279 ^ v14277)
   t79 = (v14281 * v14277)
   t80 = (v14292 >> 0x3c)
   t81 = (v14301 >> 0x20)
   t82 = (v14303 >> (zext<64>(extract<7:0>(v14294)) & 0x3f))
   t83 = (v14319 ^ v14317)
   t84 = (v14321 * v14317)
   t85 = (v14332 >> 0x3c)
   t86 = (v14341 >> 0x20)
   t87 = (v14343 >> (zext<64>(extract<7:0>(v14334)) & 0x3f))
   t88 = (v14310 ^ v14288)
   t89 = (v14357 * v14277)
   t90 = (v14350 ^ v14328)
   t91 = (v14368 * v14317)
   t92 = (v14364 ^ v14375)
   t93 = (v14397 - v14043)
   t94 = (v14409 ^ v14407)
   t95 = (v14411 * v14407)
   t96 = (v14422 >> 0x3c)
   t97 = (v14431 >> 0x20)
   t98 = (v14433 >> (zext<64>(extract<7:0>(v14424)) & 0x3f))
   t99 = (v14447 + v14399)
  t100 = (v14440 ^ v14418)
  t101 = (v14457 * v14407)
  t102 = (v14464 ^ v14375)
  t103 = (v14475 ^ v14468)
  t104 = concat(0x0, ((v14489 == 1) ? 0x1 : 0x0))
  t105 = (v14506 ^ v14504)
  t106 = (v14508 * v14504)
  t107 = (v14519 >> 0x3c)
  t108 = (v14528 >> 0x20)
  t109 = (v14530 >> (zext<64>(extract<7:0>(v14521)) & 0x3f))
  t110 = (v14537 ^ v14515)
  t111 = (v14544 * v14504)
  t112 = zext<?>(v14555)
  t113 = (v14551 ^ v14375)
  t114 = (v14570 ^ v14563)
  t115 = concat(0x0, ((v14584 == 1) ? 0x1 : 0x0))
  t116 = (v14601 ^ v14599)
  t117 = (v14603 * v14599)
  t118 = (v14614 >> 0x3c)
  t119 = (v14623 >> 0x20)
  t120 = (v14625 >> (zext<64>(extract<7:0>(v14616)) & 0x3f))
  t121 = (v14632 ^ v14610)
  t122 = (v14639 * v14599)
  t123 = (v14646 ^ v14375)
  t124 = (v14657 ^ v14650)
  t125 = concat(0x0, ((v14664 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v14681)
  t127 = zext<?>(v14733)
  t128 = (v14449 * v14741)
  t129 = (v15108 - v14975)
  t130 = (v15164 + v15116)
  t131 = (v15174 + v14975)
  t132 = (v15178 + v15106)
  t133 = (v15199 - v15191)
  t134 = (v15465 - v14975)
  t135 = (v15473 - v15174)
  t136 = (v15493 ^ v15489)
  t137 = (v15495 * v15489)
  t138 = (v15506 >> 0x3c)
  t139 = (v15515 >> 0x20)
  t140 = (v15517 >> (zext<64>(extract<7:0>(v15508)) & 0x3f))
  t141 = (v15429 + v15531)
  t142 = (v15524 ^ v15502)
  t143 = (v15547 * v15489)
  t144 = (v15560 ^ v15558)
  t145 = (v15562 * v15558)
  t146 = (v15573 >> 0x3c)
  t147 = (v15582 >> 0x20)
  t148 = (v15584 >> (zext<64>(extract<7:0>(v15575)) & 0x3f))
  t149 = (v15591 ^ v15569)
  t150 = (v15598 * v15558)
  t151 = (v15554 ^ v15605)
  t152 = (v15618 ^ v15616)
  t153 = (v15620 * v15616)
  t154 = (v15631 >> 0x3c)
  t155 = (v15640 >> 0x20)
  t156 = (v15642 >> (zext<64>(extract<7:0>(v15633)) & 0x3f))
  t157 = (v15656 ^ v15609)
  t158 = (v15649 ^ v15627)
  t159 = (v15665 * v15616)
  t160 = (v15672 ^ v15605)
  t161 = (v15683 ^ v15676)
  t162 = (v15685 | v15658)
  t163 = concat(extract<63:8>(v15609), ((v15730 == 1) ? 0x1 : 0x0))
  t164 = (v15736 ^ v15734)
  t165 = (v15738 * v15734)
  t166 = (v15749 >> 0x3c)
  t167 = (v15758 >> 0x20)
  t168 = (v15760 >> (zext<64>(extract<7:0>(v15751)) & 0x3f))
  t169 = (v15767 ^ v15745)
  t170 = (v15774 * v15734)
  t171 = concat(extract<63:8>(v15609), 0x0)
  t172 = (v15781 ^ v15605)
  t173 = concat(0x0, ((v15814 == 1) ? 0x1 : 0x0))
  t174 = (v15822 ^ v15820)
  t175 = (v15824 * v15820)
  t176 = (v15835 >> 0x3c)
  t177 = (v15844 >> 0x20)
  t178 = (v15846 >> (zext<64>(extract<7:0>(v15837)) & 0x3f))
  t179 = (v15853 ^ v15831)
  t180 = (v15860 * v15820)
  t181 = (v15867 ^ v15605)
  t182 = (v15889 - v15106)
  t183 = (v15891 - v14975)
  t184 = (v15899 - v15174)
  t185 = (v15931 + v15923)
  t186 = (v15952 + v15178)
  t187 = (v15976 + v15999)
  t188 = (v16187 ^ v16185)
  t189 = (v16189 * v16185)
  t190 = (v16200 >> 0x3c)
  t191 = (v16209 >> 0x20)
  t192 = (v16211 >> (zext<64>(extract<7:0>(v16202)) & 0x3f))
  t193 = zext<?>(v16225)
  t194 = (v14270 ^ v16233)
  t195 = (v16235 * v16233)
  t196 = (v16246 >> 0x3c)
  t197 = (v16255 >> 0x20)
  t198 = (v16257 >> (zext<64>(extract<7:0>(v16248)) & 0x3f))
  t199 = zext<?>(v16271)
  t200 = zext<?>(v16276)
  t201 = zext<?>(v16284)
  t202 = zext<?>(v16289)
  t203 = concat(extract<63:8>(v16290), (extract<7:0>(v16289) ^ 0xf9))
  t204 = concat(extract<63:8>(v16290), ((extract<7:0>(v16289) ^ 0xf9) + 0xf6))
  t205 = zext<?>(v16314)
  t206 = (v16312 << (zext<64>(((extract<7:0>(v16289) ^ 0xf9) + 0xf6)) & 0x3f))
  t207 = (v16324 * v4002)
  t208 = zext<?>(v16330)
  t209 = zext<?>(v16335)
  t210 = zext<?>(v16343)
  t211 = zext<?>(v16348)
  t212 = zext<?>(v16362)
  t213 = zext<?>(v16376)
  t214 = zext<?>(v16393)
  t215 = zext<?>(v16411)
  t216 = zext<?>(v16425)
  t217 = zext<?>(v16432)
  t218 = zext<?>(v16440)
  t219 = zext<?>(v16451)
  t220 = zext<?>(v16462)
  t221 = zext<?>(v16467)
  t222 = zext<?>(v16477)
  t223 = (v16488 - v16490)
  t224 = (v16500 + v16490)
  t225 = (v16326 - v16460)
  t226 = (v16460 + v16531)
  t227 = zext<?>(v16567)
  t228 = zext<?>(v16575)
  t229 = zext<?>(v16590)
  t230 = zext<?>(v16605)
  t231 = (v16624 >> 0x1c)
  t232 = zext<?>(v16633)
  t233 = zext<?>(v16638)
  t234 = zext<?>(v16648)
  t235 = zext<?>(v16665)
  t236 = (v16692 >> 0x1c)
  t237 = zext<?>(v16701)
  t238 = zext<?>(v16709)
  t239 = zext<?>(v16734)
  t240 = zext<?>(v16758)
  t241 = zext<?>(v16774)
  t242 = zext<?>(v16791)
  t243 = zext<?>(v16805)
  t244 = zext<?>(v16826)
  t245 = zext<?>(v16838)
  t246 = zext<?>(v16853)
  t247 = zext<?>(v16863)
  t248 = zext<?>(v16882)
  t249 = zext<?>(v16897)
  t250 = zext<?>(v16911)
  t251 = zext<?>(v16932)
  t252 = zext<?>(v16946)
  t253 = concat(0x0, (((~(v16976) & ~(v16980)) == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, (((~(v17002) & ~(v17006)) == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, (((~(v17021) & ~(v17025)) == 1) ? 0x1 : 0x0))
  t256 = zext<?>(v17033)
  t257 = zext<?>(v17038)
  t258 = zext<?>(v17047)
  t259 = zext<?>(v17063)
  t260 = zext<?>(v17072)
  t261 = zext<?>(v17075)
  t262 = zext<?>(v17084)
  t263 = zext<?>(v17087)
  t264 = zext<?>(v17098)
  t265 = zext<?>(v17107)
  t266 = zext<?>(v17110)
  t267 = zext<?>(v17119)
  t268 = zext<?>(v17135)
  t269 = zext<?>(v17148)
  t270 = concat(0x0, (((~(v17174) & ~(v17178)) == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v17182)
  t272 = zext<?>(v17193)
  t273 = zext<?>(v17202)
  t274 = zext<?>(v17211)
  t275 = zext<?>(v17220)
  t276 = zext<?>(v17229)
  t277 = zext<?>(v17238)
  t278 = zext<?>(v17251)
  t279 = zext<?>(v17259)
  t280 = zext<?>(v17268)
  t281 = (v17269 << 0x1c)
  t282 = (v17170 | v17279)
  t283 = zext<?>(v17306)
  t284 = zext<?>(v17321)
  t285 = zext<?>(v17331)
  t286 = concat(extract<63:8>(v17332), ((v17345 == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, ((((~(v17021) & ~(v17025)) == 1) ? 0x1 : 0x0) & ((v17345 == 1) ? 0x1 : 0x0)))
  t288 = concat(extract<63:8>(v17332), (((~(v17360) & ~(v17364)) == 1) ? 0x1 : 0x0))
  t289 = concat(extract<63:8>(v17332), ((((~(v17360) & ~(v17364)) == 1) ? 0x1 : 0x0) | ((((~(v17021) & ~(v17025)) == 1) ? 0x1 : 0x0) & ((v17345 == 1) ? 0x1 : 0x0))))
  t290 = concat(extract<63:8>(v17260), ((v17380 == 1) ? 0x1 : 0x0))
  t291 = concat(0x0, ((((~(v17174) & ~(v17178)) == 1) ? 0x1 : 0x0) & ((v17380 == 1) ? 0x1 : 0x0)))
  t292 = concat(extract<63:8>(v17260), (((~(v17393) & ~(v17397)) == 1) ? 0x1 : 0x0))
  t293 = concat(extract<63:8>(v17260), ((((~(v17393) & ~(v17397)) == 1) ? 0x1 : 0x0) | ((((~(v17174) & ~(v17178)) == 1) ? 0x1 : 0x0) & ((v17380 == 1) ? 0x1 : 0x0))))
  t294 = zext<?>(v17414)
  t295 = (v17426 >> 0x38)
  t296 = zext<?>(v17435)
  t297 = zext<?>(v17442)
  t298 = zext<?>(v17449)
  t299 = (v16317 >> 0x38)
  t300 = zext<?>(v17472)
  t301 = zext<?>(v17491)
  t302 = zext<?>(v17527)
  t303 = zext<?>(v17540)
  t304 = concat(0x0, (((~(v17557) & ~(v17561)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v17574)
  t306 = zext<?>(v17585)
  t307 = zext<?>(v17595)
  t308 = zext<?>(v17598)
  t309 = concat(0x0, (((~(v17615) & ~(v17619)) == 1) ? 0x1 : 0x0))
  t310 = zext<?>(v17623)
  t311 = zext<?>(v17632)
  t312 = concat(0x0, (((~(v17651) & ~(v17655)) == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v17659)
  t314 = zext<?>(v17668)
  t315 = zext<?>(v17677)
  t316 = zext<?>(v17686)
  t317 = zext<?>(v17695)
  t318 = zext<?>(v17704)
  t319 = zext<?>(v17713)
  t320 = concat(0x0, (((~(v17730) & ~(v17734)) == 1) ? 0x1 : 0x0))
  t321 = concat(0x0, (((~(v17747) & ~(v17751)) == 1) ? 0x1 : 0x0))
  t322 = zext<?>(v17755)
  t323 = zext<?>(v17764)
  t324 = zext<?>(v17773)
  t325 = zext<?>(v17782)
  t326 = zext<?>(v17791)
  t327 = zext<?>(v17800)
  t328 = zext<?>(v17809)
  t329 = zext<?>(v17818)
  t330 = zext<?>(v17835)
  t331 = zext<?>(v17844)
  t332 = zext<?>(v17853)
  t333 = zext<?>(v17862)
  t334 = zext<?>(v17871)
  t335 = concat(extract<63:8>(v17880), (extract<7:0>(v17871) & extract<7:0>(v17882)))
  t336 = concat(extract<63:8>(v17880), ((extract<7:0>(v17871) & extract<7:0>(v17882)) + ((((~(v17393) & ~(v17397)) == 1) ? 0x1 : 0x0) | ((((~(v17174) & ~(v17178)) == 1) ? 0x1 : 0x0) & ((v17380 == 1) ? 0x1 : 0x0)))))
  t337 = concat(extract<63:16>(v17880), (zext<16>(((extract<7:0>(v17871) & extract<7:0>(v17882)) + ((((~(v17393) & ~(v17397)) == 1) ? 0x1 : 0x0) | ((((~(v17174) & ~(v17178)) == 1) ? 0x1 : 0x0) & ((v17380 == 1) ? 0x1 : 0x0))))) * 0xff))
  t338 = concat(extract<63:8>(v17332), (((((~(v17360) & ~(v17364)) == 1) ? 0x1 : 0x0) | ((((~(v17021) & ~(v17025)) == 1) ? 0x1 : 0x0) & ((v17345 == 1) ? 0x1 : 0x0))) + extract<7:0>(v17882)))
  t339 = concat(extract<63:8>(v17332), ((((((~(v17360) & ~(v17364)) == 1) ? 0x1 : 0x0) | ((((~(v17021) & ~(v17025)) == 1) ? 0x1 : 0x0) & ((v17345 == 1) ? 0x1 : 0x0))) + extract<7:0>(v17882)) + extract<7:0>(v17871)))
  t340 = concat(extract<63:8>(v17332), (((((((~(v17360) & ~(v17364)) == 1) ? 0x1 : 0x0) | ((((~(v17021) & ~(v17025)) == 1) ? 0x1 : 0x0) & ((v17345 == 1) ? 0x1 : 0x0))) + extract<7:0>(v17882)) + extract<7:0>(v17871)) + extract<7:0>((zext<16>(((extract<7:0>(v17871) & extract<7:0>(v17882)) + ((((~(v17393) & ~(v17397)) == 1) ? 0x1 : 0x0) | ((((~(v17174) & ~(v17178)) == 1) ? 0x1 : 0x0) & ((v17380 == 1) ? 0x1 : 0x0))))) * 0xff))))
  t341 = zext<?>(v17928)
  t342 = (v17929 << 0x38)
  t343 = (v17940 & v17938)
  t344 = (v17942 | v17931)
  t345 = (v17956 * v17949)
  t346 = (v17958 - v17962)
  t347 = (v17964 * v17972)
  t348 = (v17962 + v17974)
  t349 = (v17974 + v16531)
  t350 = -(v17994)
  t351 = (v18087 + v17978)
  t352 = (v18110 * v18112)
  t353 = (v18118 * v18112)
  t354 = (v18120 + v3155)
  t355 = (v18132 | v17972)
  t356 = (v18139 * v18124)
  t357 = (v18146 + v18114)
  t358 = (v18191 | v17972)
  t359 = (v18178 * v18198)
  t360 = (v18205 + v13762)
  t361 = (v18237 - v18230)
  t362 = (v18247 + v18239)
  t363 = (v18259 + v18267)
  t364 = (v18300 | v17972)
  t365 = extract<63:56>(v2048)
  t366 = extract<55:48>(v2048)
  t367 = extract<47:40>(v2048)
  t368 = extract<39:32>(v2048)
  t369 = extract<31:24>(v2048)
  t370 = extract<23:16>(v2048)
  t371 = extract<15:8>(v2048)
  t372 = extract<63:56>(v2050)
  t373 = extract<55:48>(v2050)
  t374 = extract<47:40>(v2050)
  t375 = extract<39:32>(v2050)
  t376 = extract<31:24>(v2050)
  t377 = extract<23:16>(v2050)
  t378 = extract<15:8>(v2050)
  t379 = extract<63:56>(v2054)
  t380 = extract<55:48>(v2054)
  t381 = extract<47:40>(v2054)
  t382 = extract<39:32>(v2054)
  t383 = extract<31:24>(v2054)
  t384 = extract<23:16>(v2054)
  t385 = extract<15:8>(v2054)
  t386 = extract<63:56>(v2058)
  t387 = extract<55:48>(v2058)
  t388 = extract<47:40>(v2058)
  t389 = extract<39:32>(v2058)
  t390 = extract<31:24>(v2058)
  t391 = extract<23:16>(v2058)
  t392 = extract<15:8>(v2058)
  t393 = extract<63:56>(v2056)
  t394 = extract<55:48>(v2056)
  t395 = extract<47:40>(v2056)
  t396 = extract<39:32>(v2056)
  t397 = extract<31:24>(v2056)
  t398 = extract<23:16>(v2056)
  t399 = extract<15:8>(v2056)
  t400 = extract<63:56>(v2051)
  t401 = extract<55:48>(v2051)
  t402 = extract<47:40>(v2051)
  t403 = extract<39:32>(v2051)
  t404 = extract<31:24>(v2051)
  t405 = extract<23:16>(v2051)
  t406 = extract<15:8>(v2051)
  t407 = extract<63:56>(v2053)
  t408 = extract<55:48>(v2053)
  t409 = extract<47:40>(v2053)
  t410 = extract<39:32>(v2053)
  t411 = extract<31:24>(v2053)
  t412 = extract<23:16>(v2053)
  t413 = extract<15:8>(v2053)
  t414 = extract<63:56>(v2055)
  t415 = extract<55:48>(v2055)
  t416 = extract<47:40>(v2055)
  t417 = extract<39:32>(v2055)
  t418 = extract<31:24>(v2055)
  t419 = extract<23:16>(v2055)
  t420 = extract<15:8>(v2055)
  t421 = extract<63:56>(v2057)
  t422 = extract<55:48>(v2057)
  t423 = extract<47:40>(v2057)
  t424 = extract<39:32>(v2057)
  t425 = extract<31:24>(v2057)
  t426 = extract<23:16>(v2057)
  t427 = extract<15:8>(v2057)
  t428 = extract<63:56>(v2403)
  t429 = extract<55:48>(v2403)
  t430 = extract<47:40>(v2403)
  t431 = extract<39:32>(v2403)
  t432 = extract<31:24>(v2403)
  t433 = extract<23:16>(v2403)
  t434 = extract<15:8>(v2403)
  t435 = extract<63:56>(v2059)
  t436 = extract<55:48>(v2059)
  t437 = extract<47:40>(v2059)
  t438 = extract<39:32>(v2059)
  t439 = extract<31:24>(v2059)
  t440 = extract<23:16>(v2059)
  t441 = extract<15:8>(v2059)
  t442 = extract<63:56>(v2049)
  t443 = extract<55:48>(v2049)
  t444 = extract<47:40>(v2049)
  t445 = extract<39:32>(v2049)
  t446 = extract<31:24>(v2049)
  t447 = extract<23:16>(v2049)
  t448 = extract<15:8>(v2049)
  t449 = extract<31:0>(v3021)
  t450 = (v3023 & 0xfffffff)
  t451 = (extract<31:0>(v2949) + 0x8)
  t452 = (v3034 & 0xfffffff)
  t453 = extract<63:56>(v3021)
  t454 = extract<55:48>(v3021)
  t455 = extract<47:40>(v3021)
  t456 = extract<39:32>(v3021)
  t457 = extract<31:24>(v3021)
  t458 = extract<23:16>(v3021)
  t459 = extract<15:8>(v3021)
  t460 = extract<63:56>(v3066)
  t461 = extract<55:48>(v3066)
  t462 = extract<47:40>(v3066)
  t463 = extract<39:32>(v3066)
  t464 = extract<31:24>(v3066)
  t465 = extract<23:16>(v3066)
  t466 = extract<15:8>(v3066)
  t467 = extract<31:0>(v3066)
  t468 = (v3084 & 0xfffffff)
  t469 = (v3043 - v3026)
  t470 = (v3105 + zext<?>(v3099))
  t471 = extract<63:56>(v3135)
  t472 = extract<55:48>(v3135)
  t473 = extract<47:40>(v3135)
  t474 = extract<39:32>(v3135)
  t475 = extract<31:24>(v3135)
  t476 = extract<23:16>(v3135)
  t477 = extract<15:8>(v3135)
  t478 = extract<31:0>(v3155)
  t479 = extract<63:56>(v3155)
  t480 = extract<55:48>(v3155)
  t481 = extract<47:40>(v3155)
  t482 = extract<39:32>(v3155)
  t483 = extract<31:24>(v3155)
  t484 = extract<23:16>(v3155)
  t485 = extract<15:8>(v3155)
  t486 = (v3159 & 0x3fff)
  t487 = extract<31:24>(v3175)
  t488 = extract<23:16>(v3175)
  t489 = extract<15:8>(v3175)
  t490 = (v3175 << 0x7)
  t491 = extract<63:56>(v3193)
  t492 = extract<55:48>(v3193)
  t493 = extract<47:40>(v3193)
  t494 = extract<39:32>(v3193)
  t495 = extract<31:24>(v3192)
  t496 = extract<23:16>(v3192)
  t497 = extract<15:8>(v3192)
  t498 = (v3108 & 0xfffffff)
  t499 = extract<31:0>(v3162)
  t500 = (v3259 & 0xfffc000)
  t501 = (v3262 >> 0xe)
  t502 = extract<31:24>(v3270)
  t503 = extract<23:16>(v3270)
  t504 = extract<15:8>(v3270)
  t505 = (v3249 - v3087)
  t506 = extract<31:0>((v3223 + v3142))
  t507 = extract<31:0>((v3245 + v3294))
  t508 = ((extract<7:0>((0xff * zext<16>((extract<7:0>(v3192) & extract<7:0>(v3142))))) + extract<7:0>((v3223 + v3142))) + zext<?>(v3287))
  t509 = zext<?>(v3307)
  t510 = extract<63:56>(v3633)
  t511 = extract<55:48>(v3633)
  t512 = extract<47:40>(v3633)
  t513 = extract<39:32>(v3633)
  t514 = extract<31:24>(v3633)
  t515 = extract<23:16>(v3633)
  t516 = extract<15:8>(v3633)
  t517 = extract<63:56>(v3646)
  t518 = extract<55:48>(v3646)
  t519 = extract<47:40>(v3646)
  t520 = extract<39:32>(v3646)
  t521 = extract<31:24>(v3646)
  t522 = extract<23:16>(v3646)
  t523 = extract<15:8>(v3646)
  t524 = extract<63:56>(v3737)
  t525 = extract<55:48>(v3737)
  t526 = extract<47:40>(v3737)
  t527 = extract<39:32>(v3737)
  t528 = extract<31:24>(v3737)
  t529 = extract<23:16>(v3737)
  t530 = extract<15:8>(v3737)
  t531 = extract<63:56>(v3750)
  t532 = extract<55:48>(v3750)
  t533 = extract<47:40>(v3750)
  t534 = extract<39:32>(v3750)
  t535 = extract<31:24>(v3750)
  t536 = extract<23:16>(v3750)
  t537 = extract<15:8>(v3750)
  t538 = extract<63:56>(v3763)
  t539 = extract<55:48>(v3763)
  t540 = extract<47:40>(v3763)
  t541 = extract<39:32>(v3763)
  t542 = extract<31:24>(v3763)
  t543 = extract<23:16>(v3763)
  t544 = extract<15:8>(v3763)
  t545 = extract<63:56>(v3776)
  t546 = extract<55:48>(v3776)
  t547 = extract<47:40>(v3776)
  t548 = extract<39:32>(v3776)
  t549 = extract<31:24>(v3776)
  t550 = extract<23:16>(v3776)
  t551 = extract<15:8>(v3776)
  t552 = extract<63:56>(v3815)
  t553 = extract<55:48>(v3815)
  t554 = extract<47:40>(v3815)
  t555 = extract<39:32>(v3815)
  t556 = extract<31:24>(v3815)
  t557 = extract<23:16>(v3815)
  t558 = extract<15:8>(v3815)
  t559 = extract<7:0>((v3245 + v3294))
  t560 = zext<?>(v3980)
  t561 = extract<63:56>(v4002)
  t562 = extract<55:48>(v4002)
  t563 = extract<47:40>(v4002)
  t564 = extract<39:32>(v4002)
  t565 = extract<31:24>(v4002)
  t566 = extract<23:16>(v4002)
  t567 = extract<15:8>(v4002)
  t568 = extract<63:56>(v4243)
  t569 = extract<55:48>(v4243)
  t570 = extract<47:40>(v4243)
  t571 = extract<39:32>(v4243)
  t572 = extract<31:24>(v4243)
  t573 = extract<23:16>(v4243)
  t574 = extract<15:8>(v4243)
  t575 = extract<31:0>(v14056)
  t576 = (v14058 & 0xfffffff)
  t577 = extract<31:0>((v13942 + v14056))
  t578 = (v14071 & 0xfffffff)
  t579 = extract<63:56>(v14056)
  t580 = extract<55:48>(v14056)
  t581 = extract<47:40>(v14056)
  t582 = extract<39:32>(v14056)
  t583 = extract<31:24>(v14056)
  t584 = extract<23:16>(v14056)
  t585 = extract<15:8>(v14056)
  t586 = extract<31:0>(v14097)
  t587 = (v14104 & 0xfffffff)
  t588 = (v14063 - v14074)
  t589 = (extract<31:0>(v14119) + extract<31:0>(v14141))
  t590 = (extract<31:0>(v14097) + v14143)
  t591 = (v14152 & 0xfffffff)
  t592 = (v14107 - v14201)
  t593 = (v14143 & 0xfffffff)
  t594 = ((((((~(v14135) & ~(v14139)) == 1) ? 0x1 : 0x0) & ((v14224 == 1) ? 0x1 : 0x0)) | (((~(v14211) & ~(v14215)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v14186) + extract<7:0>(v14179)))
  t595 = zext<?>(v14250)
  t596 = extract<63:56>(v14379)
  t597 = extract<55:48>(v14379)
  t598 = extract<47:40>(v14379)
  t599 = extract<39:32>(v14379)
  t600 = extract<31:24>(v14379)
  t601 = extract<23:16>(v14379)
  t602 = extract<15:8>(v14379)
  t603 = extract<63:56>(v14484)
  t604 = extract<55:48>(v14484)
  t605 = extract<47:40>(v14484)
  t606 = extract<39:32>(v14484)
  t607 = extract<31:24>(v14484)
  t608 = extract<23:16>(v14484)
  t609 = extract<15:8>(v14484)
  t610 = (extract<31:0>(v14502) & 0x1)
  t611 = extract<63:56>(v14579)
  t612 = extract<55:48>(v14579)
  t613 = extract<47:40>(v14579)
  t614 = extract<39:32>(v14579)
  t615 = extract<31:24>(v14579)
  t616 = extract<23:16>(v14579)
  t617 = extract<15:8>(v14579)
  t618 = extract<63:56>(v14659)
  t619 = extract<55:48>(v14659)
  t620 = extract<47:40>(v14659)
  t621 = extract<39:32>(v14659)
  t622 = extract<31:24>(v14659)
  t623 = extract<23:16>(v14659)
  t624 = extract<15:8>(v14659)
  t625 = (extract<31:0>(v14679) & extract<31:0>(v14597))
  t626 = (v14681 & v14555)
  t627 = extract<63:56>(v14734)
  t628 = extract<55:48>(v14734)
  t629 = extract<47:40>(v14734)
  t630 = extract<39:32>(v14734)
  t631 = extract<31:24>(v14733)
  t632 = extract<23:16>(v14733)
  t633 = extract<15:8>(v14733)
  t634 = extract<63:56>(v15178)
  t635 = extract<55:48>(v15178)
  t636 = extract<47:40>(v15178)
  t637 = extract<39:32>(v15178)
  t638 = extract<31:24>(v15178)
  t639 = extract<23:16>(v15178)
  t640 = extract<15:8>(v15178)
  t641 = (v15792 - v15799)
  t642 = extract<63:56>(v15871)
  t643 = extract<55:48>(v15871)
  t644 = extract<47:40>(v15871)
  t645 = extract<39:32>(v15871)
  t646 = extract<31:24>(v15871)
  t647 = extract<23:16>(v15871)
  t648 = extract<15:8>(v15871)
  t649 = extract<63:56>(v16009)
  t650 = extract<55:48>(v16009)
  t651 = extract<47:40>(v16009)
  t652 = extract<39:32>(v16009)
  t653 = extract<31:24>(v16009)
  t654 = extract<23:16>(v16009)
  t655 = extract<15:8>(v16009)
  t656 = extract<63:56>(v16166)
  t657 = extract<55:48>(v16166)
  t658 = extract<47:40>(v16166)
  t659 = extract<39:32>(v16166)
  t660 = extract<31:24>(v16166)
  t661 = extract<23:16>(v16166)
  t662 = extract<15:8>(v16166)
  t663 = (extract<31:0>(v16196) ^ extract<31:0>(v16218))
  t664 = (0x56b55b1b * v16225)
  t665 = (extract<31:0>(v16242) ^ extract<31:0>(v16264))
  t666 = (0x2e655c97 * v16276)
  t667 = (v16284 ^ v16271)
  t668 = extract<31:0>(v16304)
  t669 = extract<31:0>(v16317)
  t670 = (v16330 & 0xfffc000)
  t671 = (v16343 & 0x3fff)
  t672 = (v16348 * v3175)
  t673 = extract<31:24>(v16362)
  t674 = extract<23:16>(v16362)
  t675 = extract<15:8>(v16362)
  t676 = (v16335 >> 0xe)
  t677 = extract<31:24>(v16376)
  t678 = extract<23:16>(v16376)
  t679 = extract<15:8>(v16376)
  t680 = extract<7:0>(v16376)
  t681 = (v16376 * v3175)
  t682 = extract<63:56>(v16394)
  t683 = extract<55:48>(v16394)
  t684 = extract<47:40>(v16394)
  t685 = extract<39:32>(v16394)
  t686 = extract<31:24>(v16393)
  t687 = extract<23:16>(v16393)
  t688 = extract<15:8>(v16393)
  t689 = (v16393 << 0xe)
  t690 = (v16348 * v3270)
  t691 = (v16425 << 0xe)
  t692 = (v16411 + v16362)
  t693 = (v16440 + v16432)
  t694 = extract<31:0>((v16452 + v16460))
  t695 = (v16451 & extract<31:0>(v16460))
  t696 = (v16462 - v16467)
  t697 = extract<63:56>(v16504)
  t698 = extract<55:48>(v16504)
  t699 = extract<47:40>(v16504)
  t700 = extract<39:32>(v16504)
  t701 = extract<31:24>(v16504)
  t702 = extract<23:16>(v16504)
  t703 = extract<15:8>(v16504)
  t704 = extract<63:56>(v16531)
  t705 = extract<55:48>(v16531)
  t706 = extract<47:40>(v16531)
  t707 = extract<39:32>(v16531)
  t708 = extract<31:24>(v16531)
  t709 = extract<23:16>(v16531)
  t710 = extract<15:8>(v16531)
  t711 = extract<63:56>(v16546)
  t712 = extract<55:48>(v16546)
  t713 = extract<47:40>(v16546)
  t714 = extract<39:32>(v16546)
  t715 = extract<31:24>(v16546)
  t716 = extract<23:16>(v16546)
  t717 = extract<15:8>(v16546)
  t718 = (v16440 & 0xfffffff)
  t719 = (v16462 & 0xfffffff)
  t720 = extract<31:24>(v16575)
  t721 = extract<23:16>(v16575)
  t722 = extract<15:8>(v16575)
  t723 = (v16451 & 0xfffffff)
  t724 = extract<31:24>(v16590)
  t725 = extract<23:16>(v16590)
  t726 = extract<15:8>(v16590)
  t727 = (v16477 & 0xfffffff)
  t728 = extract<63:56>(v16606)
  t729 = extract<55:48>(v16606)
  t730 = extract<47:40>(v16606)
  t731 = extract<39:32>(v16606)
  t732 = extract<31:24>(v16605)
  t733 = extract<23:16>(v16605)
  t734 = extract<15:8>(v16605)
  t735 = extract<31:0>(v16626)
  t736 = (v16633 & 0xfffc000)
  t737 = (extract<31:0>(v16626) & 0x3fff)
  t738 = extract<31:24>(v16348)
  t739 = extract<23:16>(v16348)
  t740 = extract<15:8>(v16348)
  t741 = (v16348 * v16648)
  t742 = extract<63:56>(v16666)
  t743 = extract<55:48>(v16666)
  t744 = extract<47:40>(v16666)
  t745 = extract<39:32>(v16666)
  t746 = extract<31:24>(v16665)
  t747 = extract<23:16>(v16665)
  t748 = extract<15:8>(v16665)
  t749 = extract<63:56>(v16649)
  t750 = extract<55:48>(v16649)
  t751 = extract<47:40>(v16649)
  t752 = extract<39:32>(v16649)
  t753 = extract<31:24>(v16648)
  t754 = extract<23:16>(v16648)
  t755 = extract<15:8>(v16648)
  t756 = (0xfffc000 & extract<31:0>(v16694))
  t757 = (extract<31:0>(v16694) & 0x3fff)
  t758 = extract<63:56>(v16710)
  t759 = extract<55:48>(v16710)
  t760 = extract<47:40>(v16710)
  t761 = extract<39:32>(v16710)
  t762 = extract<31:24>(v16709)
  t763 = extract<23:16>(v16709)
  t764 = extract<15:8>(v16709)
  t765 = (v16709 * v3175)
  t766 = extract<63:56>(v16735)
  t767 = extract<55:48>(v16735)
  t768 = extract<47:40>(v16735)
  t769 = extract<39:32>(v16735)
  t770 = extract<31:24>(v16734)
  t771 = extract<23:16>(v16734)
  t772 = extract<15:8>(v16734)
  t773 = (v16376 * v3270)
  t774 = extract<63:56>(v16759)
  t775 = extract<55:48>(v16759)
  t776 = extract<47:40>(v16759)
  t777 = extract<39:32>(v16759)
  t778 = extract<31:24>(v16758)
  t779 = extract<23:16>(v16758)
  t780 = extract<15:8>(v16758)
  t781 = (v16701 >> 0xe)
  t782 = extract<31:24>(v16774)
  t783 = extract<23:16>(v16774)
  t784 = extract<15:8>(v16774)
  t785 = (v16774 * v3175)
  t786 = extract<31:24>(v16791)
  t787 = extract<23:16>(v16791)
  t788 = extract<15:8>(v16791)
  t789 = (v16791 << 0xe)
  t790 = extract<63:56>(v16806)
  t791 = extract<55:48>(v16806)
  t792 = extract<47:40>(v16806)
  t793 = extract<39:32>(v16806)
  t794 = extract<31:24>(v16805)
  t795 = extract<23:16>(v16805)
  t796 = extract<15:8>(v16805)
  t797 = (v16709 * v3270)
  t798 = extract<31:24>(v16826)
  t799 = extract<23:16>(v16826)
  t800 = extract<15:8>(v16826)
  t801 = (v16826 << 0xe)
  t802 = extract<31:24>(v16838)
  t803 = extract<23:16>(v16838)
  t804 = extract<15:8>(v16838)
  t805 = (v16425 >> 0xe)
  t806 = (v16393 >> 0xe)
  t807 = extract<63:56>(v16864)
  t808 = extract<55:48>(v16864)
  t809 = extract<47:40>(v16864)
  t810 = extract<39:32>(v16864)
  t811 = extract<31:24>(v16863)
  t812 = extract<23:16>(v16863)
  t813 = extract<15:8>(v16863)
  t814 = (v16638 >> 0xe)
  t815 = extract<31:24>(v16882)
  t816 = extract<23:16>(v16882)
  t817 = extract<15:8>(v16882)
  t818 = (v16348 * v16882)
  t819 = extract<31:24>(v16897)
  t820 = extract<23:16>(v16897)
  t821 = extract<15:8>(v16897)
  t822 = (v16897 << 0xe)
  t823 = extract<63:56>(v16912)
  t824 = extract<55:48>(v16912)
  t825 = extract<47:40>(v16912)
  t826 = extract<39:32>(v16912)
  t827 = extract<31:24>(v16911)
  t828 = extract<23:16>(v16911)
  t829 = extract<15:8>(v16911)
  t830 = (v16376 * v16648)
  t831 = extract<31:24>(v16932)
  t832 = extract<23:16>(v16932)
  t833 = extract<15:8>(v16932)
  t834 = (v16932 << 0xe)
  t835 = extract<63:56>(v16947)
  t836 = extract<55:48>(v16947)
  t837 = extract<47:40>(v16947)
  t838 = extract<39:32>(v16947)
  t839 = extract<31:24>(v16946)
  t840 = extract<23:16>(v16946)
  t841 = extract<15:8>(v16946)
  t842 = (v16362 - v16567)
  t843 = extract<31:0>(v16982)
  t844 = (v16567 - v16590)
  t845 = (v16590 - v16575)
  t846 = extract<31:0>((v17031 + v17029))
  t847 = (v17033 + v16758)
  t848 = (v16734 + v16853)
  t849 = extract<31:24>(v17047)
  t850 = extract<23:16>(v17047)
  t851 = extract<15:8>(v17047)
  t852 = extract<7:0>(v17047)
  t853 = (v17038 + v17047)
  t854 = extract<31:0>((v16864 + v16919))
  t855 = (v17063 + v17072)
  t856 = extract<31:0>((v16954 + v16806))
  t857 = (v17075 + v17084)
  t858 = (v17087 + v16838)
  t859 = (v17098 + v17107)
  t860 = (v17110 + extract<31:0>(v17008))
  t861 = extract<31:0>(v17008)
  t862 = (v17119 + extract<31:0>(v17027))
  t863 = (v17135 & 0xfffffff)
  t864 = extract<31:24>(v17148)
  t865 = extract<23:16>(v17148)
  t866 = extract<15:8>(v17148)
  t867 = (v16605 - v16575)
  t868 = (v16758 + v16665)
  t869 = (v17182 + v17047)
  t870 = (v17193 + v17072)
  t871 = (v17202 + v17084)
  t872 = (v17211 + v16838)
  t873 = (v17220 + v17107)
  t874 = (v17229 + extract<31:0>(v17008))
  t875 = (v17238 & extract<31:0>(v17249))
  t876 = (v17251 + extract<31:0>(v17180))
  t877 = (v17135 - v17259)
  t878 = extract<63:56>(v17286)
  t879 = extract<55:48>(v17286)
  t880 = extract<47:40>(v17286)
  t881 = extract<39:32>(v17286)
  t882 = extract<31:24>(v17286)
  t883 = extract<23:16>(v17286)
  t884 = extract<15:8>(v17286)
  t885 = (v17238 & 0xfffffff)
  t886 = extract<31:24>(v17306)
  t887 = extract<23:16>(v17306)
  t888 = extract<15:8>(v17306)
  t889 = (v17268 & 0xfffffff)
  t890 = (extract<31:0>(v17329) + extract<31:0>(v17027))
  t891 = (v17331 & 0xfffffff)
  t892 = (v17306 - v17148)
  t893 = (v17259 & 0xfffffff)
  t894 = (v17321 - v17148)
  t895 = (v16774 * v3270)
  t896 = extract<31:24>(v17414)
  t897 = extract<23:16>(v17414)
  t898 = extract<15:8>(v17414)
  t899 = (extract<31:0>(v17428) * v16348)
  t900 = (v16882 * v16376)
  t901 = (v16709 * v16648)
  t902 = extract<63:56>(v17450)
  t903 = extract<55:48>(v17450)
  t904 = extract<47:40>(v17450)
  t905 = extract<39:32>(v17450)
  t906 = extract<31:24>(v17449)
  t907 = extract<23:16>(v17449)
  t908 = extract<15:8>(v17449)
  t909 = (extract<31:0>(v17465) * v3175)
  t910 = extract<31:24>((v16826 >> 0xe))
  t911 = extract<23:16>((v16826 >> 0xe))
  t912 = extract<15:8>((v16826 >> 0xe))
  t913 = (v16826 >> 0xe)
  t914 = (v16897 >> 0xe)
  t915 = extract<31:24>((v16932 >> 0xe))
  t916 = extract<23:16>((v16932 >> 0xe))
  t917 = extract<15:8>((v16932 >> 0xe))
  t918 = (v16932 >> 0xe)
  t919 = extract<31:24>((v16791 >> 0xe))
  t920 = extract<23:16>((v16791 >> 0xe))
  t921 = extract<15:8>((v16791 >> 0xe))
  t922 = (v16791 >> 0xe)
  t923 = (v16946 + v16665)
  t924 = (v17527 & 0xfffffff)
  t925 = (v16665 - v17540)
  t926 = extract<31:0>(v17563)
  t927 = (v16805 + v16734)
  t928 = (v17574 & 0xfffffff)
  t929 = extract<31:0>((v17528 + v17593))
  t930 = (v17595 & 0xfffffff)
  t931 = (v17540 - v17598)
  t932 = (v17574 + v16838)
  t933 = (v17623 & 0xfffffff)
  t934 = (v17585 - v17632)
  t935 = (v16853 + v16758)
  t936 = (v17659 + v16863)
  t937 = (v17668 + v17527)
  t938 = (v17677 + v16911)
  t939 = (v17686 + extract<31:0>(v16982))
  t940 = (v17695 + extract<31:0>(v17008))
  t941 = (v17704 & 0xfffffff)
  t942 = (v17598 - v17713)
  t943 = (v17632 - v17306)
  t944 = (v17442 + v17435)
  t945 = (v17755 + v17414)
  t946 = (v17491 + v17449)
  t947 = (v17773 + (v16932 >> 0xe))
  t948 = (v17782 + v17764)
  t949 = (v17472 + (v16826 >> 0xe))
  t950 = (v17800 + (v16791 >> 0xe))
  t951 = (v17809 + v17791)
  t952 = (v17585 - v16734)
  t953 = ((v17818 + extract<31:0>(v17563)) + zext<?>(v17829))
  t954 = (v17835 + extract<31:0>(v17621))
  t955 = (v17844 + extract<31:0>(v17657))
  t956 = (v17853 + extract<31:0>(v17736))
  t957 = (v17862 + extract<31:0>(v17753))
  t958 = (((((((~(v17360) & ~(v17364)) == 1) ? 0x1 : 0x0) | ((((~(v17021) & ~(v17025)) == 1) ? 0x1 : 0x0) & ((v17345 == 1) ? 0x1 : 0x0))) + extract<7:0>(v17882)) + extract<7:0>(v17871)) + extract<7:0>((zext<16>(((extract<7:0>(v17871) & extract<7:0>(v17882)) + ((((~(v17393) & ~(v17397)) == 1) ? 0x1 : 0x0) | ((((~(v17174) & ~(v17178)) == 1) ? 0x1 : 0x0) & ((v17380 == 1) ? 0x1 : 0x0))))) * 0xff)))
  t959 = zext<?>(v17927)
  t960 = extract<63:56>(v18091)
  t961 = extract<55:48>(v18091)
  t962 = extract<47:40>(v18091)
  t963 = extract<39:32>(v18091)
  t964 = extract<31:24>(v18091)
  t965 = extract<23:16>(v18091)
  t966 = extract<15:8>(v18091)
  t967 = extract<63:56>(v18150)
  t968 = extract<55:48>(v18150)
  t969 = extract<47:40>(v18150)
  t970 = extract<39:32>(v18150)
  t971 = extract<31:24>(v18150)
  t972 = extract<23:16>(v18150)
  t973 = extract<15:8>(v18150)
  t974 = extract<63:56>(v18209)
  t975 = extract<55:48>(v18209)
  t976 = extract<47:40>(v18209)
  t977 = extract<39:32>(v18209)
  t978 = extract<31:24>(v18209)
  t979 = extract<23:16>(v18209)
  t980 = extract<15:8>(v18209)
  t981 = extract<63:56>(v18271)
  t982 = extract<55:48>(v18271)
  t983 = extract<47:40>(v18271)
  t984 = extract<39:32>(v18271)
  t985 = extract<31:24>(v18271)
  t986 = extract<23:16>(v18271)
  t987 = extract<15:8>(v18271)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14264c3f9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411d8280: mov rbp, rsp
    rbp = v2770;

    // 0x1411d8283: sub rsp, 0x4e0
    rsp = 0x7fff001fe950;

    // 0x1411d828a: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1411d8292: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1411d82bc: mov rcx, rsi
    rcx = v2807;

    // 0x1411d82f9: mov r9, rsi
    r9 = v2904;

    // 0x1411d831a: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1411d8340: or rsi, r9
    rsi = v2906;

    // 0x1411d834a: add rdi, rax
    rdi = v3003;

    // 0x1411d8352: mov rcx, r8
    rcx = v2949;

    // 0x1411d8355: mov eax, ecx
    rax = t1;

    // 0x1411d8357: and eax, ebx
    rax = t2;

    // 0x1411d8359: add r8d, 8
    r8 = t3;

    // 0x1411d835d: and r8d, ebx
    r8 = t4;

    // 0x1411d8360: mov r9, rcx
    r9 = v3021;

    // 0x1411d8363: mov r10, rcx
    r10 = v3021;

    // 0x1411d836a: shr r9, 0x1c
    r9 = t5;

    // 0x1411d8375: mov ecx, r9d
    rcx = t6;

    // 0x1411d8378: and ecx, ebx
    rcx = t7;

    // 0x1411d8383: mov eax, r9d
    rax = t8;

    // 0x1411d8386: adc eax, 0
    rax = t9;

    // 0x1411d8389: mov ebx, eax
    rbx = t9;

    // 0x1411d838b: shl rax, 0x1c
    rax = t10;

    // 0x1411d838f: or r8, rax
    r8 = t11;

    // 0x1411d8392: mov rax, r10
    rax = v3053;

    // 0x1411d8395: shr rax, 0x38
    rax = t12;

    // 0x1411d8399: mov r14, rax
    r14 = v3135;

    // 0x1411d83a3: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1411d83b0: mov r11d, r9d
    r11 = t13;

    // 0x1411d83b3: mov r10, r9
    r10 = v3155;

    // 0x1411d83bd: and r11d, eax
    r11 = t14;

    // 0x1411d83c7: mov eax, r11d
    rax = t14;

    // 0x1411d83ca: shl eax, 7
    rax = t15;

    // 0x1411d83dc: mov r9d, eax
    r9 = t15;

    // 0x1411d83df: mov r11, rax
    r11 = v3193;

    // 0x1411d83e9: and r9b, r14b
    r9 = t16;

    // 0x1411d83ef: mul r9b
    rax = t17;

    // 0x1411d83f2: and ebx, r13d
    rbx = t18;

    // 0x1411d83fb: mov r9d, r10d
    r9 = t19;

    // 0x1411d83fe: and r9d, r15d
    r9 = t20;

    // 0x1411d8401: shr r9d, 0xe
    r9 = t21;

    // 0x1411d840e: lea ecx, [r11 + r14]
    rcx = t22;

    // 0x1411d8412: lea r13d, [rax + rcx]
    r13 = t23;

    // 0x1411d8416: adc al, cl
    rax = t24;

    // 0x1411d8418: movzx eax, al
    rax = t25;

    // 0x1411d841b: shl rax, 0x38
    rax = t26;

    // 0x1411d8429: and r8, rcx
    r8 = t27;

    // 0x1411d842c: or r8, rax
    r8 = t28;

    // 0x1411d842f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1411d8441: mov r10, rcx
    r10 = v3334;

    // 0x1411d8444: mov rbx, rcx
    rbx = v3334;

    // 0x1411d8447: xor r10, rax
    r10 = v3336;

    // 0x1411d844e: mov rcx, r10
    rcx = v3349;

    // 0x1411d8455: mov r9, r10
    r9 = v3349;

    // 0x1411d846c: mov r11, rbx
    r11 = v3340;

    // 0x1411d846f: mov r14, rbx
    r14 = v3340;

    // 0x1411d8472: xor r11, r10
    r11 = v3385;

    // 0x1411d8479: mov rcx, r11
    rcx = v3398;

    // 0x1411d8480: mov rbx, r11
    rbx = v3398;

    // 0x1411d84b4: mov r10, r14
    r10 = v3389;

    // 0x1411d84b7: mov rax, r14
    rax = v3389;

    // 0x1411d84ba: xor r10, r9
    r10 = v3468;

    // 0x1411d84c1: mov rcx, r10
    rcx = v3481;

    // 0x1411d84c8: mov r11, r10
    r11 = v3481;

    // 0x1411d84fe: mov r15, r14
    r15 = v3389;

    // 0x1411d8508: xor r15, r10
    r15 = v3558;

    // 0x1411d850f: mov rcx, r15
    rcx = v3580;

    // 0x1411d8516: mov r14, r15
    r14 = v3580;

    // 0x1411d8527: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1411d8532: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1411d853e: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1411d8583: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1411d8592: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1411d85a1: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1411d85b0: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1411d85bf: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1411d85e9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1411d865c: mov rax, rdx
    rax = v3929;

    // 0x1411d865f: sub rax, r8
    rax = t29;

    // 0x1411d8662: imul rax, rcx
    rax = v3933;

    // 0x1411d8666: mov r9, rcx
    r9 = v3922;

    // 0x1411d8677: mov rcx, r14
    rcx = v3958;

    // 0x1411d867a: sub rcx, r8
    rcx = t30;

    // 0x1411d867d: lea rdi, [rax + r8]
    rdi = t31;

    // 0x1411d8681: sub rcx, rax
    rcx = t32;

    // 0x1411d8684: movzx eax, r13b
    rax = t33;

    // 0x1411d8688: shl rax, 0x38
    rax = t34;

    // 0x1411d868c: mov r13, qword ptr [rbp - 0x58]
    r13 = v3021;

    // 0x1411d869a: and r13, r8
    r13 = t35;

    // 0x1411d869d: or r13, rax
    r13 = t36;

    // 0x1411d86b2: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2794;

    // 0x1411d86cd: mov rbx, rdx
    rbx = v3929;

    // 0x1411d86d4: mov r8, qword ptr [rbp - 0xc0]
    r8 = v2792;

    // 0x1411d86de: imul rdi, r9
    rdi = v4059;

    // 0x1411d86ef: add rax, rcx
    rax = v4087;

    // 0x1411d86f2: mov rdi, rdx
    rdi = v3929;

    // 0x1411d86f5: sub rdi, r13
    rdi = t37;

    // 0x1411d86f8: imul rdi, r9
    rdi = v4109;

    // 0x1411d86fc: mov r15, r14
    r15 = v3958;

    // 0x1411d86ff: sub r15, r13
    r15 = t38;

    // 0x1411d8702: sub r15, rdi
    r15 = t39;

    // 0x1411d8757: sub r11, rbx
    r11 = t40;

    // 0x1411d875a: add r11, rcx
    r11 = t41;

    // 0x1411d8767: add rcx, r11
    rcx = t42;

    // 0x1411d8771: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3711;

    // 0x1411d8778: mov rcx, r10
    rcx = v4262;

    // 0x1411d8789: mov r9, r10
    r9 = v4262;

    // 0x1411d87a9: mov r9, r10
    r9 = v4262;

    // 0x1411d87be: mov rcx, r10
    rcx = v4262;

    // 0x1411d87da: mov rcx, r10
    rcx = v4262;

    // 0x1411d87ec: or r9, rcx
    r9 = v4431;

    // 0x1411d87fc: mov r11, r10
    r11 = v4262;

    // 0x1411d8803: or r11, r9
    r11 = v4447;

    // 0x1411d8806: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3698;

    // 0x1411d880a: mov rcx, rdx
    rcx = v4470;

    // 0x1411d8829: or r11, rcx
    r11 = v4492;

    // 0x1411d882c: mov rcx, r10
    rcx = v4262;

    // 0x1411d8834: mov r14, rcx
    r14 = v4517;

    // 0x1411d8848: or r11, rcx
    r11 = v4526;

    // 0x1411d8855: mov r9, r11
    r9 = v4542;

    // 0x1411d8858: xor r9, r12
    r9 = v4549;

    // 0x1411d885f: mov rcx, r9
    rcx = v4560;

    // 0x1411d8866: mov rsi, r9
    rsi = v4560;

    // 0x1411d886d: shr rsi, cl
    rsi = v4575;

    // 0x1411d887d: mov r10, r11
    r10 = v4542;

    // 0x1411d8880: xor r10, r9
    r10 = v4596;

    // 0x1411d8887: mov rcx, r10
    rcx = v4607;

    // 0x1411d888e: mov rbx, r10
    rbx = v4607;

    // 0x1411d889f: add rdi, r13
    rdi = t43;

    // 0x1411d88a2: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2904;

    // 0x1411d88a6: mov r9, qword ptr [rbp - 8]
    r9 = v4170;

    // 0x1411d88ef: mov r12, rsi
    r12 = v4739;

    // 0x1411d8925: mov rsi, r11
    rsi = v4542;

    // 0x1411d892c: mov r10, r11
    r10 = v4542;

    // 0x1411d892f: xor r10, r9
    r10 = v4798;

    // 0x1411d8936: mov rcx, r10
    rcx = v4822;

    // 0x1411d893d: mov rbx, r10
    rbx = v4822;

    // 0x1411d8985: mov r10, rsi
    r10 = v4800;

    // 0x1411d8988: xor r10, r9
    r10 = v4916;

    // 0x1411d898f: mov rcx, r10
    rcx = v4927;

    // 0x1411d8996: mov rbx, r10
    rbx = v4927;

    // 0x1411d89d8: mov rsi, qword ptr [rbp - 8]
    rsi = v4659;

    // 0x1411d89f7: mov r15, qword ptr [rbp - 0xc8]
    r15 = v3711;

    // 0x1411d89fe: mov rax, r15
    rax = v5065;

    // 0x1411d8a0c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3698;

    // 0x1411d8a10: mov r13, rdi
    r13 = v5087;

    // 0x1411d8a32: mov rax, r15
    rax = v5065;

    // 0x1411d8a4e: mov rcx, rdi
    rcx = v5087;

    // 0x1411d8a6e: mov rax, qword ptr [rbp - 0xd0]
    rax = v2794;

    // 0x1411d8a7e: mov r9, rcx
    r9 = v5182;

    // 0x1411d8a81: mov rdi, rsi
    rdi = v5037;

    // 0x1411d8a91: or r13, rcx
    r13 = v5266;

    // 0x1411d8a9f: mov rcx, r9
    rcx = v5250;

    // 0x1411d8abf: mov r10, rdi
    r10 = v5252;

    // 0x1411d8aff: or r13, r8
    r13 = v5422;

    // 0x1411d8b42: or r13, rax
    r13 = v5530;

    // 0x1411d8b45: mov r11, qword ptr [rbp - 0x20]
    r11 = v3685;

    // 0x1411d8b49: mov rax, r11
    rax = v5553;

    // 0x1411d8b55: mov rdi, r14
    rdi = v5564;

    // 0x1411d8b62: mov rax, rcx
    rax = v5583;

    // 0x1411d8b65: mov rdx, rcx
    rdx = v5583;

    // 0x1411d8b80: or r13, rax
    r13 = v5600;

    // 0x1411d8b83: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x1411d8b88: mov rcx, r14
    rcx = v5564;

    // 0x1411d8b9c: mov rcx, r15
    rcx = v5634;

    // 0x1411d8bb1: mov r10, qword ptr [rbp - 0x28]
    r10 = v3672;

    // 0x1411d8bb5: mov rsi, r10
    rsi = v5687;

    // 0x1411d8bbd: mov rcx, r15
    rcx = v5634;

    // 0x1411d8c03: or r13, r8
    r13 = v5787;

    // 0x1411d8c09: mov rcx, r10
    rcx = v5687;

    // 0x1411d8c11: mov r8, r14
    r8 = v5564;

    // 0x1411d8c18: mov r9, r15
    r9 = v5634;

    // 0x1411d8c73: or r13, rax
    r13 = v5975;

    // 0x1411d8c9a: mov rcx, rdx
    rcx = v6034;

    // 0x1411d8cae: or r13, rcx
    r13 = v6051;

    // 0x1411d8cc1: mov rcx, r15
    rcx = v5634;

    // 0x1411d8cfb: or r13, r8
    r13 = v6163;

    // 0x1411d8cfe: mov r8, r15
    r8 = v5634;

    // 0x1411d8d3e: or r13, rax
    r13 = v6271;

    // 0x1411d8d41: mov rax, qword ptr [rbp - 0x30]
    rax = v3698;

    // 0x1411d8d4f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5252;

    // 0x1411d8d75: or r13, rcx
    r13 = v6334;

    // 0x1411d8dc1: or r13, r8
    r13 = v6446;

    // 0x1411d8e04: or r13, rax
    r13 = v6554;

    // 0x1411d8e11: mov rdx, r13
    rdx = v6570;

    // 0x1411d8e14: xor rdx, rax
    rdx = v6577;

    // 0x1411d8e1b: mov rcx, rdx
    rcx = v6588;

    // 0x1411d8e22: mov rsi, rdx
    rsi = v6588;

    // 0x1411d8e33: mov rdi, rsi
    rdi = v6624;

    // 0x1411d8e40: mov rdx, r13
    rdx = v6570;

    // 0x1411d8e43: xor rdx, rax
    rdx = v6630;

    // 0x1411d8e4a: mov rcx, rdx
    rcx = v6641;

    // 0x1411d8e51: mov rsi, rdx
    rsi = v6641;

    // 0x1411d8e65: mov r8, rdi
    r8 = v6628;

    // 0x1411d8e98: mov rdx, r13
    rdx = v6570;

    // 0x1411d8ea2: xor rdx, rax
    rdx = v6738;

    // 0x1411d8ea9: mov rcx, rdx
    rcx = v6760;

    // 0x1411d8eb0: mov rsi, rdx
    rsi = v6760;

    // 0x1411d8f01: mov rdx, r13
    rdx = v6570;

    // 0x1411d8f04: xor rdx, rax
    rdx = v6875;

    // 0x1411d8f0b: mov rcx, rdx
    rcx = v6886;

    // 0x1411d8f12: mov rsi, rdx
    rsi = v6886;

    // 0x1411d8f59: mov rdi, r11
    rdi = v5553;

    // 0x1411d8f5c: mov rcx, r11
    rcx = v5553;

    // 0x1411d8f63: mov r11, r15
    r11 = v5634;

    // 0x1411d8f66: mov rax, r15
    rax = v5634;

    // 0x1411d8f74: mov rax, r14
    rax = v5564;

    // 0x1411d8f7d: mov rdx, rcx
    rdx = v7036;

    // 0x1411d8f8b: mov rsi, rdi
    rsi = v6994;

    // 0x1411d8f8e: mov r9, rdi
    r9 = v6994;

    // 0x1411d8f95: mov rcx, r15
    rcx = v5634;

    // 0x1411d8fa3: mov rcx, r14
    rcx = v5564;

    // 0x1411d8fe0: mov rdx, r9
    rdx = v7074;

    // 0x1411d8fe7: mov r9, r15
    r9 = v5634;

    // 0x1411d903b: mov r15, qword ptr [rbp - 0x30]
    r15 = v3698;

    // 0x1411d904a: mov r9, r10
    r9 = v6311;

    // 0x1411d9113: mov r13, qword ptr [rbp - 0x28]
    r13 = v3672;

    // 0x1411d91db: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3685;

    // 0x1411d91e4: mov r13, qword ptr [rbp - 0x150]
    r13 = v5564;

    // 0x1411d92d5: mov rax, rsi
    rax = v8461;

    // 0x1411d92e3: or r10, rax
    r10 = v8476;

    // 0x1411d9351: or r10, rsi
    r10 = v8635;

    // 0x1411d93b2: or r10, rax
    r10 = v8802;

    // 0x1411d93b5: mov rax, qword ptr [rbp - 0x28]
    rax = v3672;

    // 0x1411d93e9: or r10, rdx
    r10 = v8867;

    // 0x1411d942c: or r10, rsi
    r10 = v8968;

    // 0x1411d9466: or r10, rax
    r10 = v9067;

    // 0x1411d9469: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3698;

    // 0x1411d9472: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5252;

    // 0x1411d9488: mov rax, r8
    rax = v9122;

    // 0x1411d949c: or r10, rax
    r10 = v9126;

    // 0x1411d94a5: mov rax, rdi
    rax = v9090;

    // 0x1411d94a8: mov r9, rdi
    r9 = v9090;

    // 0x1411d94f8: or r10, rsi
    r10 = v9269;

    // 0x1411d954d: or r10, rax
    r10 = v9416;

    // 0x1411d9550: mov r14, qword ptr [rbp - 0x20]
    r14 = v3685;

    // 0x1411d9554: mov rax, r14
    rax = v9439;

    // 0x1411d955b: mov rcx, r13
    rcx = v8059;

    // 0x1411d956a: mov rax, rdx
    rax = v9469;

    // 0x1411d956d: mov rsi, rdx
    rsi = v9469;

    // 0x1411d9588: or r10, rax
    r10 = v9486;

    // 0x1411d958f: mov rax, r11
    rax = v7005;

    // 0x1411d959c: mov rdx, r14
    rdx = v9439;

    // 0x1411d95a8: mov rax, r11
    rax = v7005;

    // 0x1411d95ab: mov r15, r11
    r15 = v7005;

    // 0x1411d95b9: mov rax, r13
    rax = v8059;

    // 0x1411d95fc: or r10, r8
    r10 = v9662;

    // 0x1411d9604: mov r8, r14
    r8 = v9439;

    // 0x1411d960b: mov rdi, r11
    rdi = v7005;

    // 0x1411d9619: mov r11, r13
    r11 = v8059;

    // 0x1411d965d: mov rsi, r10
    rsi = v9678;

    // 0x1411d9663: or rsi, rax
    rsi = v9833;

    // 0x1411d9670: mov rdx, rsi
    rdx = v9851;

    // 0x1411d9673: mov r10, rsi
    r10 = v9851;

    // 0x1411d9676: xor rdx, rax
    rdx = v9858;

    // 0x1411d967d: mov rcx, rdx
    rcx = v9871;

    // 0x1411d9684: mov rdi, rdx
    rdi = v9871;

    // 0x1411d9698: mov r8, r10
    r8 = v9862;

    // 0x1411d969b: xor r8, rsi
    r8 = v9900;

    // 0x1411d96a2: mov rcx, r8
    rcx = v9911;

    // 0x1411d96a9: mov r9, r8
    r9 = v9911;

    // 0x1411d96f9: mov rdx, r10
    rdx = v9862;

    // 0x1411d96fc: xor rdx, rax
    rdx = v10015;

    // 0x1411d9703: mov rcx, rdx
    rcx = v10037;

    // 0x1411d970a: mov rsi, rdx
    rsi = v10037;

    // 0x1411d9751: mov rdx, r10
    rdx = v9862;

    // 0x1411d9754: xor rdx, rax
    rdx = v10145;

    // 0x1411d975b: mov rcx, rdx
    rcx = v10156;

    // 0x1411d9762: mov rsi, rdx
    rsi = v10156;

    // 0x1411d97a5: mov r10, r13
    r10 = v8059;

    // 0x1411d9816: mov rax, r14
    rax = v9439;

    // 0x1411d9824: mov rdi, r15
    rdi = v9564;

    // 0x1411d9827: mov rcx, r15
    rcx = v9564;

    // 0x1411d9835: mov r9, r13
    r9 = v8059;

    // 0x1411d9853: mov rcx, r14
    rcx = v9439;

    // 0x1411d9856: mov r12, r14
    r12 = v9439;

    // 0x1411d9862: mov r13, rdi
    r13 = v10476;

    // 0x1411d9869: mov r14, r10
    r14 = v10264;

    // 0x1411d98c1: mov rsi, r12
    rsi = v10547;

    // 0x1411d98cc: mov r15, rdi
    r15 = v10726;

    // 0x1411d98cf: mov r12, r10
    r12 = v10264;

    // 0x1411d991b: mov r12, qword ptr [rbp - 0x28]
    r12 = v3672;

    // 0x1411d991f: mov rax, r12
    rax = v10865;

    // 0x1411d9928: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v7009;

    // 0x1411d9950: mov r11, r12
    r11 = v10865;

    // 0x1411d997a: mov r8, qword ptr [rbp - 0x1b0]
    r8 = v7085;

    // 0x1411d99a3: mov rsi, r12
    rsi = v10865;

    // 0x1411d99ee: mov rcx, r12
    rcx = v10865;

    // 0x1411d99fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10480;

    // 0x1411d9a95: mov rcx, r12
    rcx = v10865;

    // 0x1411d9aa1: mov rcx, qword ptr [rbp - 0x250]
    rcx = v5654;

    // 0x1411d9ab4: mov rsi, rcx
    rsi = v11461;

    // 0x1411d9ab7: mov rcx, rdi
    rcx = v11469;

    // 0x1411d9abe: or rdx, rcx
    rdx = v11486;

    // 0x1411d9af0: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v5700;

    // 0x1411d9afd: mov rdi, rsi
    rdi = v11566;

    // 0x1411d9b0e: or rdx, rsi
    rdx = v11597;

    // 0x1411d9b50: or rdx, rax
    rdx = v11696;

    // 0x1411d9b53: mov rcx, r12
    rcx = v10865;

    // 0x1411d9b5f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9518;

    // 0x1411d9b73: mov rdi, rsi
    rdi = v11729;

    // 0x1411d9b76: mov rsi, r8
    rsi = v11737;

    // 0x1411d9b8a: or rdx, rsi
    rdx = v11754;

    // 0x1411d9b98: mov r9, qword ptr [rbp - 0x198]
    r9 = v9566;

    // 0x1411d9bc2: mov rdi, r9
    rdi = v11802;

    // 0x1411d9bd7: or rdx, rsi
    rdx = v11872;

    // 0x1411d9c1a: or rdx, rax
    rdx = v11971;

    // 0x1411d9c1d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3685;

    // 0x1411d9c32: mov rax, rcx
    rax = v12013;

    // 0x1411d9c35: mov rsi, rcx
    rsi = v12013;

    // 0x1411d9c50: or rdx, rax
    rdx = v12030;

    // 0x1411d9c58: mov rdi, r8
    rdi = v11985;

    // 0x1411d9c5b: mov r9, r8
    r9 = v11985;

    // 0x1411d9c62: mov rax, r10
    rax = v10264;

    // 0x1411d9ca3: or rdx, r8
    rdx = v12166;

    // 0x1411d9cff: or rdx, rax
    rdx = v12328;

    // 0x1411d9d15: mov rax, rsi
    rax = v12363;

    // 0x1411d9d18: mov rdi, rsi
    rdi = v12363;

    // 0x1411d9d33: or rdx, rax
    rdx = v12380;

    // 0x1411d9d8f: or rdx, r8
    rdx = v12520;

    // 0x1411d9de5: or rdx, rax
    rdx = v12660;

    // 0x1411d9df2: mov r8, rdx
    r8 = v12667;

    // 0x1411d9df5: xor r8, rdi
    r8 = v12674;

    // 0x1411d9dfc: mov rcx, r8
    rcx = v12685;

    // 0x1411d9e03: mov rax, r8
    rax = v12685;

    // 0x1411d9e17: mov r9, rdx
    r9 = v12667;

    // 0x1411d9e1a: xor r9, rsi
    r9 = v12714;

    // 0x1411d9e21: mov rcx, r9
    rcx = v12725;

    // 0x1411d9e28: mov r11, r9
    r11 = v12725;

    // 0x1411d9e75: mov rsi, rdx
    rsi = v12667;

    // 0x1411d9e78: xor rsi, rax
    rsi = v12831;

    // 0x1411d9e7f: mov rcx, rsi
    rcx = v12842;

    // 0x1411d9e86: mov rdi, rsi
    rdi = v12842;

    // 0x1411d9ed0: mov rsi, rdx
    rsi = v12667;

    // 0x1411d9ed3: xor rsi, rax
    rsi = v12948;

    // 0x1411d9eda: mov rcx, rsi
    rcx = v12959;

    // 0x1411d9ee1: mov rdi, rsi
    rdi = v12959;

    // 0x1411d9ee8: shr rdi, cl
    rdi = v12974;

    // 0x1411d9f42: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4243;

    // 0x1411d9f49: imul rsi, rcx
    rsi = v13104;

    // 0x1411d9f4d: mov r14, qword ptr [rbp - 0x140]
    r14 = v4682;

    // 0x1411d9f54: add rsi, r14
    rsi = t44;

    // 0x1411d9f75: mov r8, rdi
    r8 = v13126;

    // 0x1411d9f78: mov r9, rdi
    r9 = v13126;

    // 0x1411d9fa6: or rax, rsi
    rax = v13141;

    // 0x1411d9fac: mov rsi, r9
    rsi = v13150;

    // 0x1411d9fdf: add rax, rsi
    rax = v13291;

    // 0x1411d9fec: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v2792;

    // 0x1411d9ff3: mov r9, rbx
    r9 = v13309;

    // 0x1411d9ffa: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3763;

    // 0x1411da001: lea rsi, [r8 + r9]
    rsi = t45;

    // 0x1411da00b: sub rdi, r8
    rdi = t46;

    // 0x1411da00e: imul rdi, qword ptr [rbp - 0xe8]
    rdi = v13337;

    // 0x1411da016: add rdi, rsi
    rdi = t47;

    // 0x1411da023: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2794;

    // 0x1411da03d: imul rdi, qword ptr [rbp - 0xa8]
    rdi = v13349;

    // 0x1411da045: sub r9, rdi
    r9 = t48;

    // 0x1411da048: imul r8, rcx
    r8 = v13378;

    // 0x1411da04c: add r8, r9
    r8 = t49;

    // 0x1411da06c: imul rax, rcx
    rax = v13299;

    // 0x1411da070: imul r13, rcx
    r13 = v13429;

    // 0x1411da0ac: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3659;

    // 0x1411da0b3: mov rbx, r11
    rbx = v13501;

    // 0x1411da0bd: mov rcx, rbx
    rcx = v13512;

    // 0x1411da0c4: mov r9, rbx
    r9 = v13512;

    // 0x1411da0db: mov r15, r11
    r15 = v13501;

    // 0x1411da0e5: mov rcx, r15
    rcx = v13559;

    // 0x1411da0ec: mov rbx, r15
    rbx = v13559;

    // 0x1411da10e: mov r15, r11
    r15 = v13501;

    // 0x1411da118: mov rcx, r15
    rcx = v13621;

    // 0x1411da11f: mov r12, r15
    r12 = v13621;

    // 0x1411da157: mov r15, r11
    r15 = v13501;

    // 0x1411da161: mov rcx, r15
    rcx = v13698;

    // 0x1411da168: mov r12, r15
    r12 = v13698;

    // 0x1411da189: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2904;

    // 0x1411da1aa: add rdi, r15
    rdi = t50;

    // 0x1411da1d5: mov rcx, r11
    rcx = v13829;

    // 0x1411da1dc: mov r15, r11
    r15 = v13829;

    // 0x1411da1e3: shr r15, cl
    r15 = v13844;

    // 0x1411da212: mov r8, qword ptr [r8 + rdi]
    r8 = v4002;

    // 0x1411da23b: imul rax, qword ptr [rbp - 0xb0]
    rax = t51;

    // 0x1411da24f: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2936;

    // 0x1411da26a: sub rdi, r9
    rdi = v13981;

    // 0x1411da274: imul rdi, rsi
    rdi = v13991;

    // 0x1411da27f: mov rcx, qword ptr [rbp - 0x340]
    rcx = v3620;

    // 0x1411da286: add rcx, r9
    rcx = v14014;

    // 0x1411da290: add r9, rdi
    r9 = v13999;

    // 0x1411da293: mov r12, r9
    r12 = v14035;

    // 0x1411da29d: mov rcx, r8
    rcx = v13908;

    // 0x1411da2a0: mov esi, ecx
    rsi = t52;

    // 0x1411da2a8: and esi, r8d
    rsi = t53;

    // 0x1411da2ab: lea edi, [rax + rcx]
    rdi = t54;

    // 0x1411da2ae: and edi, r8d
    rdi = t55;

    // 0x1411da2b1: mov r9, rcx
    r9 = v14056;

    // 0x1411da2b4: mov r11, rcx
    r11 = v14056;

    // 0x1411da2be: shr r9, 0x1c
    r9 = t56;

    // 0x1411da2c2: mov ebx, r9d
    rbx = t57;

    // 0x1411da2c5: and ebx, r8d
    rbx = t58;

    // 0x1411da2ce: mov r8, rax
    r8 = v13942;

    // 0x1411da2d1: shr r8, 0x1c
    r8 = t59;

    // 0x1411da2d9: seta cl
    rcx = t60;

    // 0x1411da2dc: add r8d, ecx
    r8 = t61;

    // 0x1411da2df: add r9d, r8d
    r9 = t62;

    // 0x1411da2e2: mov esi, r9d
    rsi = t62;

    // 0x1411da2e5: shl r9, 0x1c
    r9 = t63;

    // 0x1411da2e9: or rdi, r9
    rdi = t64;

    // 0x1411da2ec: mov r9, r11
    r9 = v14084;

    // 0x1411da2ef: shr r9, 0x38
    r9 = t65;

    // 0x1411da2f3: shr rax, 0x38
    rax = t66;

    // 0x1411da2f7: add al, r9b
    rax = t67;

    // 0x1411da2fa: and esi, r14d
    rsi = t68;

    // 0x1411da2ff: seta bl
    rbx = t69;

    // 0x1411da309: sete sil
    rsi = t70;

    // 0x1411da30d: and cl, sil
    rcx = t71;

    // 0x1411da310: or cl, bl
    rcx = t72;

    // 0x1411da312: add cl, al
    rcx = t73;

    // 0x1411da314: movzx eax, cl
    rax = t74;

    // 0x1411da317: shl rax, 0x38
    rax = t75;

    // 0x1411da325: and rdi, rcx
    rdi = t76;

    // 0x1411da328: or rdi, rax
    rdi = t77;

    // 0x1411da335: mov r9, rdi
    r9 = v14270;

    // 0x1411da338: xor r9, r8
    r9 = t78;

    // 0x1411da33b: imul r9, r8
    r9 = t79;

    // 0x1411da33f: mov rcx, r9
    rcx = v14288;

    // 0x1411da342: shr rcx, 0x3c
    rcx = t80;

    // 0x1411da346: mov r14, r9
    r14 = v14288;

    // 0x1411da349: shr r14, 0x20
    r14 = t81;

    // 0x1411da34d: shr r14, cl
    r14 = t82;

    // 0x1411da35a: mov rbx, rdi
    rbx = v14270;

    // 0x1411da35d: xor rbx, rsi
    rbx = t83;

    // 0x1411da360: imul rbx, rsi
    rbx = t84;

    // 0x1411da364: mov rcx, rbx
    rcx = v14328;

    // 0x1411da367: shr rcx, 0x3c
    rcx = t85;

    // 0x1411da36b: mov rax, rbx
    rax = v14328;

    // 0x1411da36e: shr rax, 0x20
    rax = t86;

    // 0x1411da372: shr rax, cl
    rax = t87;

    // 0x1411da375: xor r14, r9
    r14 = t88;

    // 0x1411da378: imul r14, r8
    r14 = t89;

    // 0x1411da37c: xor rax, rbx
    rax = t90;

    // 0x1411da37f: imul rax, rsi
    rax = t91;

    // 0x1411da383: xor r14, rax
    r14 = t92;

    // 0x1411da38d: mov rsi, r14
    rsi = v14379;

    // 0x1411da390: sub rsi, r12
    rsi = t93;

    // 0x1411da39d: mov r9, rdi
    r9 = v14270;

    // 0x1411da3a0: xor r9, r8
    r9 = t94;

    // 0x1411da3a3: imul r9, r8
    r9 = t95;

    // 0x1411da3a7: mov rcx, r9
    rcx = v14418;

    // 0x1411da3aa: shr rcx, 0x3c
    rcx = t96;

    // 0x1411da3ae: mov r14, r9
    r14 = v14418;

    // 0x1411da3b1: shr r14, 0x20
    r14 = t97;

    // 0x1411da3b5: shr r14, cl
    r14 = t98;

    // 0x1411da3c2: add r13, rsi
    r13 = t99;

    // 0x1411da3c5: xor r14, r9
    r14 = t100;

    // 0x1411da3c8: imul r14, r8
    r14 = t101;

    // 0x1411da3cc: xor r14, rax
    r14 = t102;

    // 0x1411da3db: xor rcx, r14
    rcx = t103;

    // 0x1411da3e5: sete bl
    rbx = t104;

    // 0x1411da3f2: mov r8, rdi
    r8 = v14270;

    // 0x1411da3f5: xor r8, rsi
    r8 = t105;

    // 0x1411da3f8: imul r8, rsi
    r8 = t106;

    // 0x1411da3fc: mov rcx, r8
    rcx = v14515;

    // 0x1411da3ff: shr rcx, 0x3c
    rcx = t107;

    // 0x1411da403: mov r9, r8
    r9 = v14515;

    // 0x1411da406: shr r9, 0x20
    r9 = t108;

    // 0x1411da40a: shr r9, cl
    r9 = t109;

    // 0x1411da40d: xor r9, r8
    r9 = t110;

    // 0x1411da410: imul r9, rsi
    r9 = t111;

    // 0x1411da414: and ebx, r15d
    rbx = t112;

    // 0x1411da417: xor r9, rax
    r9 = t113;

    // 0x1411da427: xor rcx, r9
    rcx = t114;

    // 0x1411da431: sete r8b
    r8 = t115;

    // 0x1411da43f: mov r9, rdi
    r9 = v14270;

    // 0x1411da442: xor r9, rsi
    r9 = t116;

    // 0x1411da445: imul r9, rsi
    r9 = t117;

    // 0x1411da449: mov rcx, r9
    rcx = v14610;

    // 0x1411da44c: shr rcx, 0x3c
    rcx = t118;

    // 0x1411da450: mov r14, r9
    r14 = v14610;

    // 0x1411da453: shr r14, 0x20
    r14 = t119;

    // 0x1411da457: shr r14, cl
    r14 = t120;

    // 0x1411da45a: xor r14, r9
    r14 = t121;

    // 0x1411da45d: imul r14, rsi
    r14 = t122;

    // 0x1411da461: xor r14, rax
    r14 = t123;

    // 0x1411da46e: xor rax, r14
    rax = t124;

    // 0x1411da47d: sete al
    rax = t125;

    // 0x1411da480: and eax, r8d
    rax = t126;

    // 0x1411da483: mov r9, rax
    r9 = v14682;

    // 0x1411da490: mov r14, qword ptr [rbp - 0x108]
    r14 = v3389;

    // 0x1411da497: mov r8, r14
    r8 = v14693;

    // 0x1411da49a: xor r8, rsi
    r8 = v14691;

    // 0x1411da4a1: mov rcx, r8
    rcx = v14704;

    // 0x1411da4a8: mov rax, r8
    rax = v14704;

    // 0x1411da4b2: and r9d, ebx
    r9 = t127;

    // 0x1411da4b5: mov r12, r9
    r12 = v14734;

    // 0x1411da4d0: mov r8, r14
    r8 = v14693;

    // 0x1411da4d3: xor r8, rsi
    r8 = v14765;

    // 0x1411da4da: mov rcx, r8
    rcx = v14776;

    // 0x1411da4e1: mov r9, r8
    r9 = v14776;

    // 0x1411da50c: mov rbx, r14
    rbx = v14693;

    // 0x1411da50f: xor rbx, rsi
    rbx = v14832;

    // 0x1411da516: mov rcx, rbx
    rcx = v14843;

    // 0x1411da51d: mov r9, rbx
    r9 = v14843;

    // 0x1411da53b: mov rbx, r14
    rbx = v14693;

    // 0x1411da53e: mov r11, r14
    r11 = v14693;

    // 0x1411da541: xor rbx, rsi
    rbx = v14890;

    // 0x1411da548: mov rcx, rbx
    rcx = v14903;

    // 0x1411da54f: mov r14, rbx
    r14 = v14903;

    // 0x1411da580: imul r13, r12
    r13 = t128;

    // 0x1411da58d: mov r8, rsi
    r8 = v14993;

    // 0x1411da590: mov rbx, r15
    rbx = v13961;

    // 0x1411da5a0: mov rsi, r11
    rsi = v14894;

    // 0x1411da5a3: xor rsi, rax
    rsi = v15006;

    // 0x1411da5aa: mov rcx, rsi
    rcx = v15017;

    // 0x1411da5b1: mov r9, rsi
    r9 = v15017;

    // 0x1411da5bb: mov rcx, rbx
    rcx = v14999;

    // 0x1411da5c7: mov r11, r8
    r11 = v15055;

    // 0x1411da5e3: mov r8, r9
    r8 = v15086;

    // 0x1411da5e6: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v14035;

    // 0x1411da5f0: sub r8, r13
    r8 = t129;

    // 0x1411da5fd: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4542;

    // 0x1411da601: xor rsi, rax
    rsi = v15124;

    // 0x1411da608: mov rcx, rsi
    rcx = v15135;

    // 0x1411da60f: mov r14, rsi
    r14 = v15135;

    // 0x1411da623: add r9, r8
    r9 = t130;

    // 0x1411da626: imul r9, r11
    r9 = v15166;

    // 0x1411da62a: lea rcx, [r9 + r13]
    rcx = t131;

    // 0x1411da632: add rcx, rbx
    rcx = t132;

    // 0x1411da63f: sub r8, rcx
    r8 = t133;

    // 0x1411da65a: mov rsi, qword ptr [rbp - 0x210]
    rsi = v6570;

    // 0x1411da661: xor rsi, rax
    rsi = v15227;

    // 0x1411da668: mov rcx, rsi
    rcx = v15238;

    // 0x1411da66f: mov r15, rsi
    r15 = v15238;

    // 0x1411da686: mov r10, qword ptr [rbp - 0xd8]
    r10 = v9862;

    // 0x1411da68d: xor r10, rsi
    r10 = v15274;

    // 0x1411da694: mov rcx, r10
    rcx = v15285;

    // 0x1411da69b: mov r12, r10
    r12 = v15285;

    // 0x1411da6c1: xor rdx, rax
    rdx = v15336;

    // 0x1411da6c8: mov rcx, rdx
    rcx = v15345;

    // 0x1411da6cf: mov rsi, rdx
    rsi = v15345;

    // 0x1411da707: mov r15, qword ptr [rbp - 0x70]
    r15 = v2904;

    // 0x1411da722: sub r14, r13
    r14 = t134;

    // 0x1411da725: sub r14, r9
    r14 = t135;

    // 0x1411da732: mov r12, qword ptr [rbp - 0x38]
    r12 = v3776;

    // 0x1411da736: mov rsi, r12
    rsi = v15491;

    // 0x1411da739: xor rsi, rax
    rsi = t136;

    // 0x1411da73c: imul rsi, rax
    rsi = t137;

    // 0x1411da740: mov rcx, rsi
    rcx = v15502;

    // 0x1411da743: shr rcx, 0x3c
    rcx = t138;

    // 0x1411da747: mov r11, rsi
    r11 = v15502;

    // 0x1411da74a: shr r11, 0x20
    r11 = t139;

    // 0x1411da74e: shr r11, cl
    r11 = t140;

    // 0x1411da751: sub r14, r8
    r14 = v15481;

    // 0x1411da754: add rdx, r14
    rdx = t141;

    // 0x1411da757: xor r11, rsi
    r11 = t142;

    // 0x1411da75a: imul r11, rax
    r11 = t143;

    // 0x1411da768: mov r10, r12
    r10 = v15491;

    // 0x1411da76b: xor r10, rax
    r10 = t144;

    // 0x1411da76e: imul r10, rax
    r10 = t145;

    // 0x1411da772: mov rcx, r10
    rcx = v15569;

    // 0x1411da775: shr rcx, 0x3c
    rcx = t146;

    // 0x1411da779: mov rsi, r10
    rsi = v15569;

    // 0x1411da77c: shr rsi, 0x20
    rsi = t147;

    // 0x1411da780: shr rsi, cl
    rsi = t148;

    // 0x1411da783: xor rsi, r10
    rsi = t149;

    // 0x1411da786: imul rsi, rax
    rsi = t150;

    // 0x1411da78a: xor r11, rsi
    r11 = t151;

    // 0x1411da797: mov r10, r12
    r10 = v15491;

    // 0x1411da79a: xor r10, rax
    r10 = t152;

    // 0x1411da79d: imul r10, rax
    r10 = t153;

    // 0x1411da7a1: mov rcx, r10
    rcx = v15627;

    // 0x1411da7a4: shr rcx, 0x3c
    rcx = t154;

    // 0x1411da7a8: mov r14, r10
    r14 = v15627;

    // 0x1411da7ab: shr r14, 0x20
    r14 = t155;

    // 0x1411da7af: shr r14, cl
    r14 = t156;

    // 0x1411da7bc: xor rcx, r11
    rcx = t157;

    // 0x1411da7bf: xor r14, r10
    r14 = t158;

    // 0x1411da7c2: imul r14, rax
    r14 = t159;

    // 0x1411da7c6: xor r14, rsi
    r14 = t160;

    // 0x1411da7d3: xor rax, r14
    rax = t161;

    // 0x1411da7f3: or rax, rcx
    rax = t162;

    // 0x1411da7f6: sete r11b
    r11 = t163;

    // 0x1411da804: mov r10, r12
    r10 = v15491;

    // 0x1411da807: xor r10, rax
    r10 = t164;

    // 0x1411da80a: imul r10, rax
    r10 = t165;

    // 0x1411da80e: mov rcx, r10
    rcx = v15745;

    // 0x1411da811: shr rcx, 0x3c
    rcx = t166;

    // 0x1411da815: mov r14, r10
    r14 = v15745;

    // 0x1411da818: shr r14, 0x20
    r14 = t167;

    // 0x1411da81c: shr r14, cl
    r14 = t168;

    // 0x1411da81f: xor r14, r10
    r14 = t169;

    // 0x1411da822: imul r14, rax
    r14 = t170;

    // 0x1411da826: and r11b, r15b
    r11 = t171;

    // 0x1411da829: xor r14, rsi
    r14 = t172;

    // 0x1411da83b: sete cl
    rcx = t173;

    // 0x1411da83e: mov r15, rcx
    r15 = v15816;

    // 0x1411da84b: mov r14, r12
    r14 = v15491;

    // 0x1411da84e: xor r14, rax
    r14 = t174;

    // 0x1411da851: imul r14, rax
    r14 = t175;

    // 0x1411da855: mov rcx, r14
    rcx = v15831;

    // 0x1411da858: shr rcx, 0x3c
    rcx = t176;

    // 0x1411da85c: mov r10, r14
    r10 = v15831;

    // 0x1411da85f: shr r10, 0x20
    r10 = t177;

    // 0x1411da863: shr r10, cl
    r10 = t178;

    // 0x1411da866: xor r10, r14
    r10 = t179;

    // 0x1411da869: imul r10, rax
    r10 = t180;

    // 0x1411da86d: xor r10, rsi
    r10 = t181;

    // 0x1411da877: mov rax, r10
    rax = v15871;

    // 0x1411da87a: sub rax, rbx
    rax = t182;

    // 0x1411da87d: sub rax, r13
    rax = t183;

    // 0x1411da880: sub rax, r9
    rax = t184;

    // 0x1411da883: sub rax, r8
    rax = v15907;

    // 0x1411da886: sub rax, rdx
    rax = v15915;

    // 0x1411da893: add rcx, rax
    rcx = t185;

    // 0x1411da89d: mov rax, qword ptr [rbp - 0xb0]
    rax = v13999;

    // 0x1411da8ab: add rax, qword ptr [rbp - 0x50]
    rax = t186;

    // 0x1411da8af: add rax, r8
    rax = v15960;

    // 0x1411da8b2: add rax, rdx
    rax = v15968;

    // 0x1411da8c7: add rax, rdx
    rax = t187;

    // 0x1411da8ca: add rax, rcx
    rax = v16001;

    // 0x1411da8d4: mov rax, qword ptr [rbp - 0x60]
    rax = v2874;

    // 0x1411da8d8: or rax, r15
    rax = v16028;

    // 0x1411da8db: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4897;

    // 0x1411da8e2: or rcx, rax
    rcx = v16030;

    // 0x1411da8e5: mov rax, qword ptr [rbp - 0x80]
    rax = v5041;

    // 0x1411da8e9: or rax, qword ptr [rbp - 0x90]
    rax = v4776;

    // 0x1411da8f0: or rax, rcx
    rax = v16039;

    // 0x1411da8f3: mov rcx, qword ptr [rbp - 0x218]
    rcx = v6950;

    // 0x1411da8fa: or rcx, rax
    rcx = v16055;

    // 0x1411da8fd: mov rax, qword ptr [rbp - 0x128]
    rax = v6714;

    // 0x1411da904: or rax, qword ptr [rbp - 0x220]
    rax = v6851;

    // 0x1411da90b: or rax, rcx
    rax = v16064;

    // 0x1411da90e: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v10227;

    // 0x1411da915: or rcx, qword ptr [rbp - 0x208]
    rcx = v9993;

    // 0x1411da91c: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v12924;

    // 0x1411da923: or rdx, rax
    rdx = v16080;

    // 0x1411da926: mov rax, qword ptr [rbp - 0x20]
    rax = v13023;

    // 0x1411da92a: or rax, qword ptr [rbp - 0x1e8]
    rax = v12807;

    // 0x1411da931: or rax, rdx
    rax = v16098;

    // 0x1411da934: or rax, qword ptr [rbp - 0x200]
    rax = v16114;

    // 0x1411da93b: or rax, rcx
    rax = v16121;

    // 0x1411da93e: mov rcx, rax
    rcx = v16128;

    // 0x1411da941: mov rax, qword ptr [rbp - 0x248]
    rax = v3646;

    // 0x1411da948: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v13895;

    // 0x1411da94f: sub rax, rdx
    rax = v16137;

    // 0x1411da952: imul rax, rcx
    rax = v16141;

    // 0x1411da956: mov r13, rcx
    r13 = v16135;

    // 0x1411da95d: add rax, rdx
    rax = v16149;

    // 0x1411da971: mov rsi, rdi
    rsi = v14270;

    // 0x1411da974: xor rsi, rdx
    rsi = t188;

    // 0x1411da977: imul rsi, rdx
    rsi = t189;

    // 0x1411da97b: mov rcx, rsi
    rcx = v16196;

    // 0x1411da97e: shr rcx, 0x3c
    rcx = t190;

    // 0x1411da982: mov rax, rsi
    rax = v16196;

    // 0x1411da985: shr rax, 0x20
    rax = t191;

    // 0x1411da989: shr rax, cl
    rax = t192;

    // 0x1411da98c: xor esi, eax
    rsi = t193;

    // 0x1411da998: xor rdi, rax
    rdi = t194;

    // 0x1411da99b: imul rdi, rax
    rdi = t195;

    // 0x1411da99f: mov rcx, rdi
    rcx = v16242;

    // 0x1411da9a2: shr rcx, 0x3c
    rcx = t196;

    // 0x1411da9a6: mov r8, rdi
    r8 = v16242;

    // 0x1411da9a9: shr r8, 0x20
    r8 = t197;

    // 0x1411da9ad: shr r8, cl
    r8 = t198;

    // 0x1411da9b0: imul edx, esi
    rdx = t199;

    // 0x1411da9b3: xor edi, r8d
    rdi = t200;

    // 0x1411da9b6: imul eax, edi
    rax = t201;

    // 0x1411da9b9: xor eax, edx
    rax = t202;

    // 0x1411da9bb: xor al, 0xf9
    rax = t203;

    // 0x1411da9bd: add al, 0xf6
    rax = t204;

    // 0x1411da9c4: mov ecx, eax
    rcx = t205;

    // 0x1411da9c6: shl rsi, cl
    rsi = t206;

    // 0x1411da9d3: imul r11, qword ptr [rbp - 0x40]
    r11 = t207;

    // 0x1411da9d8: mov edx, esi
    rdx = t208;

    // 0x1411da9df: and edx, eax
    rdx = t209;

    // 0x1411da9e1: mov ecx, esi
    rcx = t210;

    // 0x1411da9e8: and ecx, eax
    rcx = t211;

    // 0x1411da9ea: mov ebx, ecx
    rbx = t211;

    // 0x1411da9ec: mov edi, ecx
    rdi = t211;

    // 0x1411da9ee: mov r12d, dword ptr [rbp - 0x98]
    r12 = t14;

    // 0x1411da9f5: imul ebx, r12d
    rbx = t212;

    // 0x1411da9f9: mov r8d, ebx
    r8 = t212;

    // 0x1411da9ff: shr edx, 0xe
    rdx = t213;

    // 0x1411daa05: mov ecx, edx
    rcx = t213;

    // 0x1411daa07: imul ecx, r12d
    rcx = t214;

    // 0x1411daa0f: mov eax, ecx
    rax = t214;

    // 0x1411daa11: shl eax, 0xe
    rax = t215;

    // 0x1411daa14: mov r9d, edi
    r9 = t211;

    // 0x1411daa17: mov edx, edi
    rdx = t211;

    // 0x1411daa19: mov ebx, dword ptr [rbp - 0x138]
    rbx = t21;

    // 0x1411daa1f: imul r9d, ebx
    r9 = t216;

    // 0x1411daa23: mov ecx, r9d
    rcx = t216;

    // 0x1411daa26: shl ecx, 0xe
    rcx = t217;

    // 0x1411daa29: add eax, r8d
    rax = t218;

    // 0x1411daa2c: mov r15d, eax
    r15 = t218;

    // 0x1411daa2f: add eax, ecx
    rax = t219;

    // 0x1411daa31: mov r8, qword ptr [rbp - 0x58]
    r8 = v3021;

    // 0x1411daa35: lea edi, [rax + r8]
    rdi = t220;

    // 0x1411daa39: mov r14d, eax
    r14 = t219;

    // 0x1411daa3c: and eax, r8d
    rax = t221;

    // 0x1411daa3f: mov ecx, edi
    rcx = t220;

    // 0x1411daa41: sub edi, eax
    rdi = t222;

    // 0x1411daa43: mov r10, rdi
    r10 = v16478;

    // 0x1411daa46: mov rax, qword ptr [rbp - 0x240]
    rax = v3633;

    // 0x1411daa4d: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v14056;

    // 0x1411daa54: sub rax, rdi
    rax = t223;

    // 0x1411daa57: imul rax, r13
    rax = v16492;

    // 0x1411daa5b: add rax, rdi
    rax = t224;

    // 0x1411daa65: sub r11, r8
    r11 = t225;

    // 0x1411daa68: imul r11, qword ptr [rbp - 0xf8]
    r11 = v16523;

    // 0x1411daa77: add r8, r11
    r8 = t226;

    // 0x1411daa86: and r15d, eax
    r15 = t227;

    // 0x1411daa89: and ecx, eax
    rcx = t228;

    // 0x1411daa91: and r14d, eax
    r14 = t229;

    // 0x1411daa9b: and r10d, eax
    r10 = t230;

    // 0x1411daaa2: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3155;

    // 0x1411daaa9: shr r10, 0x1c
    r10 = t231;

    // 0x1411daaad: mov ecx, r10d
    rcx = t232;

    // 0x1411daab5: and ecx, edi
    rcx = t233;

    // 0x1411daabc: and r10d, eax
    r10 = t234;

    // 0x1411daabf: mov r13d, edx
    r13 = t211;

    // 0x1411daac8: imul edx, r10d
    rdx = t235;

    // 0x1411daada: mov r8, rsi
    r8 = v16317;

    // 0x1411daadd: shr r8, 0x1c
    r8 = t236;

    // 0x1411daae1: and edi, r8d
    rdi = t237;

    // 0x1411daae4: and r8d, eax
    r8 = t238;

    // 0x1411daae7: mov eax, r8d
    rax = t238;

    // 0x1411daaea: mov r14, r8
    r14 = v16710;

    // 0x1411daaf1: mov edx, r12d
    rdx = t14;

    // 0x1411daaf4: imul eax, r12d
    rax = t239;

    // 0x1411daaf8: mov r8, rax
    r8 = v16735;

    // 0x1411daaff: mov r12d, dword ptr [rbp - 0x44]
    r12 = t213;

    // 0x1411dab03: mov r11d, r12d
    r11 = t213;

    // 0x1411dab06: mov eax, ebx
    rax = t21;

    // 0x1411dab08: imul r11d, ebx
    r11 = t240;

    // 0x1411dab13: shr edi, 0xe
    rdi = t241;

    // 0x1411dab19: mov ebx, edi
    rbx = t241;

    // 0x1411dab1b: imul ebx, edx
    rbx = t242;

    // 0x1411dab24: mov r11d, ebx
    r11 = t242;

    // 0x1411dab27: shl r11d, 0xe
    r11 = t243;

    // 0x1411dab32: mov edx, r14d
    rdx = t238;

    // 0x1411dab35: imul edx, eax
    rdx = t244;

    // 0x1411dab3e: shl edx, 0xe
    rdx = t245;

    // 0x1411dab47: shr r9d, 0xe
    r9 = t246;

    // 0x1411dab4b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v16394;

    // 0x1411dab4f: shr edx, 0xe
    rdx = t247;

    // 0x1411dab56: shr ecx, 0xe
    rcx = t248;

    // 0x1411dab5f: imul r13d, ecx
    r13 = t249;

    // 0x1411dab6a: mov eax, r13d
    rax = t249;

    // 0x1411dab6d: shl eax, 0xe
    rax = t250;

    // 0x1411dab70: mov rbx, rax
    rbx = v16912;

    // 0x1411dab7a: imul r12d, r10d
    r12 = t251;

    // 0x1411dab82: mov eax, r12d
    rax = t251;

    // 0x1411dab85: shl eax, 0xe
    rax = t252;

    // 0x1411dab88: mov r10, rax
    r10 = v16947;

    // 0x1411dab98: seta al
    rax = t253;

    // 0x1411daba1: mov ecx, dword ptr [rbp - 0xd8]
    rcx = t229;

    // 0x1411dabaa: seta r14b
    r14 = t254;

    // 0x1411dabb1: mov r12d, dword ptr [rbp - 0xe0]
    r12 = t228;

    // 0x1411dabbb: seta r15b
    r15 = t255;

    // 0x1411dabbf: mov rax, qword ptr [rbp - 0xa0]
    rax = v3066;

    // 0x1411dabc6: mov rdi, qword ptr [rbp - 0x358]
    rdi = v16666;

    // 0x1411dabcd: lea ecx, [rdi + rax]
    rcx = t256;

    // 0x1411dabd0: mov rax, qword ptr [rbp - 0x130]
    rax = v16759;

    // 0x1411dabd7: add ecx, eax
    rcx = t257;

    // 0x1411dabd9: add r8d, r9d
    r8 = t258;

    // 0x1411dabe3: add ecx, r8d
    rcx = t259;

    // 0x1411dabe6: lea r8d, [rdx + rbx]
    r8 = t260;

    // 0x1411dabea: add ecx, r8d
    rcx = t261;

    // 0x1411dabed: lea ebx, [r10 + r11]
    rbx = t262;

    // 0x1411dabf1: add ecx, ebx
    rcx = t263;

    // 0x1411dabf3: mov r13d, dword ptr [rbp - 0x128]
    r13 = t245;

    // 0x1411dabfa: add ecx, r13d
    rcx = t264;

    // 0x1411dabfd: mov r11d, dword ptr [rbp - 0x78]
    r11 = t265;

    // 0x1411dac01: add ecx, r11d
    rcx = t266;

    // 0x1411dac04: add ecx, r14d
    rcx = t267;

    // 0x1411dac0e: add ecx, r15d
    rcx = t268;

    // 0x1411dac11: mov r10d, ecx
    r10 = t268;

    // 0x1411dac19: and r10d, edx
    r10 = t269;

    // 0x1411dac26: mov rdx, qword ptr [rbp - 0x40]
    rdx = v16606;

    // 0x1411dac2d: seta r10b
    r10 = t270;

    // 0x1411dac31: add eax, edi
    rax = t271;

    // 0x1411dac33: mov r12, rdi
    r12 = v17031;

    // 0x1411dac36: add eax, dword ptr [rbp - 0x25c]
    rax = t272;

    // 0x1411dac3c: add eax, r8d
    rax = t273;

    // 0x1411dac3f: add eax, ebx
    rax = t274;

    // 0x1411dac41: add eax, r13d
    rax = t275;

    // 0x1411dac44: add eax, r11d
    rax = t276;

    // 0x1411dac47: add eax, r14d
    rax = t277;

    // 0x1411dac4a: mov edi, eax
    rdi = t277;

    // 0x1411dac4c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3066;

    // 0x1411dac53: and eax, r8d
    rax = t278;

    // 0x1411dac56: add eax, r10d
    rax = t279;

    // 0x1411dac59: sub ecx, eax
    rcx = t280;

    // 0x1411dac5b: mov ebx, ecx
    rbx = t280;

    // 0x1411dac5d: shl rcx, 0x1c
    rcx = t281;

    // 0x1411dac61: or rdx, rcx
    rdx = t282;

    // 0x1411dac6d: and edi, ecx
    rdi = t283;

    // 0x1411dac75: and ebx, ecx
    rbx = t284;

    // 0x1411dac77: mov rcx, r8
    rcx = v17249;

    // 0x1411dac7a: add ecx, r15d
    rcx = t285;

    // 0x1411dac83: sete cl
    rcx = t286;

    // 0x1411dac86: and r15b, cl
    r15 = t287;

    // 0x1411dac89: mov edx, dword ptr [rbp - 0xd8]
    rdx = t269;

    // 0x1411dac91: seta cl
    rcx = t288;

    // 0x1411dac94: or cl, r15b
    rcx = t289;

    // 0x1411dac9c: sete al
    rax = t290;

    // 0x1411dac9f: and r10b, al
    r10 = t291;

    // 0x1411daca4: seta al
    rax = t292;

    // 0x1411daca7: or al, r10b
    rax = t293;

    // 0x1411dacb0: mov eax, dword ptr [rbp - 0x58]
    rax = t241;

    // 0x1411dacb3: imul eax, dword ptr [rbp - 0x138]
    rax = t294;

    // 0x1411dacbd: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3155;

    // 0x1411dacc4: shr r15, 0x38
    r15 = t295;

    // 0x1411dacc8: imul r15d, dword ptr [rbp - 0x1f8]
    r15 = t296;

    // 0x1411dacd0: mov r13d, dword ptr [rbp - 0x200]
    r13 = t248;

    // 0x1411dacd7: imul r13d, dword ptr [rbp - 0x44]
    r13 = t297;

    // 0x1411dacdc: mov rax, qword ptr [rbp - 0x60]
    rax = v16710;

    // 0x1411dace0: imul eax, dword ptr [rbp - 0x1f0]
    rax = t298;

    // 0x1411daceb: shr rsi, 0x38
    rsi = t299;

    // 0x1411dacef: imul esi, dword ptr [rbp - 0x98]
    rsi = t300;

    // 0x1411dacfd: mov ebx, dword ptr [rbp - 0x210]
    rbx = t249;

    // 0x1411dad03: shr ebx, 0xe
    rbx = t301;

    // 0x1411dad11: mov r8, r12
    r8 = v17191;

    // 0x1411dad14: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v16947;

    // 0x1411dad1b: add edx, r8d
    rdx = t302;

    // 0x1411dad1e: mov edi, edx
    rdi = t302;

    // 0x1411dad26: and edi, r10d
    rdi = t303;

    // 0x1411dad2e: seta al
    rax = t304;

    // 0x1411dad37: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v16806;

    // 0x1411dad3e: add r11d, dword ptr [rbp - 0x80]
    r11 = t305;

    // 0x1411dad42: mov r8d, r11d
    r8 = t305;

    // 0x1411dad45: and r8d, r10d
    r8 = t306;

    // 0x1411dad48: mov rax, qword ptr [rbp - 0x208]
    rax = v16912;

    // 0x1411dad4f: lea r14d, [rdx + rax]
    r14 = t307;

    // 0x1411dad53: and r14d, r10d
    r14 = t308;

    // 0x1411dad5c: seta r12b
    r12 = t309;

    // 0x1411dad60: add r11d, dword ptr [rbp - 0x128]
    r11 = t310;

    // 0x1411dad67: and r11d, r10d
    r11 = t311;

    // 0x1411dad75: seta r10b
    r10 = t312;

    // 0x1411dad79: add r9d, dword ptr [rbp - 0x130]
    r9 = t313;

    // 0x1411dad80: add r9d, dword ptr [rbp - 0x38]
    r9 = t314;

    // 0x1411dad84: add r9d, edx
    r9 = t315;

    // 0x1411dad87: add r9d, eax
    r9 = t316;

    // 0x1411dad8a: add r9d, dword ptr [rbp - 0x78]
    r9 = t317;

    // 0x1411dad8e: add r9d, dword ptr [rbp - 0x1e0]
    r9 = t318;

    // 0x1411dad95: and r9d, edi
    r9 = t319;

    // 0x1411dad9d: seta dil
    rdi = t320;

    // 0x1411dadaa: seta dl
    rdx = t321;

    // 0x1411dadad: add r13d, r15d
    r13 = t322;

    // 0x1411dadb0: add r13d, dword ptr [rbp - 0x58]
    r13 = t323;

    // 0x1411dadb4: add ebx, dword ptr [rbp - 0x60]
    rbx = t324;

    // 0x1411dadb7: add ebx, dword ptr [rbp - 0x50]
    rbx = t325;

    // 0x1411dadba: add ebx, r13d
    rbx = t326;

    // 0x1411dadbd: add esi, dword ptr [rbp - 0x88]
    rsi = t327;

    // 0x1411dadc3: add esi, dword ptr [rbp - 0x90]
    rsi = t328;

    // 0x1411dadc9: add esi, ebx
    rsi = t329;

    // 0x1411dadcf: adc esi, dword ptr [rbp - 0x98]
    rsi = t330;

    // 0x1411dadd5: add esi, r12d
    rsi = t331;

    // 0x1411dadd8: add esi, r10d
    rsi = t332;

    // 0x1411daddb: add esi, edi
    rsi = t333;

    // 0x1411daddd: add esi, edx
    rsi = t334;

    // 0x1411daddf: mov eax, esi
    rax = t334;

    // 0x1411dade1: mov rdx, qword ptr [rbp - 0x420]
    rdx = v3135;

    // 0x1411dade8: and al, dl
    rax = t335;

    // 0x1411dadea: add al, byte ptr [rbp - 0xa0]
    rax = t336;

    // 0x1411dadf0: mul byte ptr [rbp - 0xc]
    rax = t337;

    // 0x1411dadf3: add cl, dl
    rcx = t338;

    // 0x1411dadf5: add cl, sil
    rcx = t339;

    // 0x1411dadf8: add cl, al
    rcx = t340;

    // 0x1411dadfa: movzx eax, cl
    rax = t341;

    // 0x1411dadfd: shl rax, 0x38
    rax = t342;

    // 0x1411dae0b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17286;

    // 0x1411dae0f: and rdx, rcx
    rdx = t343;

    // 0x1411dae12: or rdx, rax
    rdx = t344;

    // 0x1411dae1f: imul rax, rdx
    rax = t345;

    // 0x1411dae23: mov r9, qword ptr [rbp - 0x218]
    r9 = v16546;

    // 0x1411dae2a: sub rax, r9
    rax = t346;

    // 0x1411dae2d: mov rsi, qword ptr [rbp - 0x140]
    rsi = v14734;

    // 0x1411dae34: imul rax, rsi
    rax = t347;

    // 0x1411dae38: add r9, rax
    r9 = t348;

    // 0x1411dae3b: add rax, qword ptr [rbp - 0x220]
    rax = t349;

    // 0x1411dae42: mov rcx, rax
    rcx = v17986;

    // 0x1411dae45: mov r13, qword ptr [rbp - 0x148]
    r13 = v15055;

    // 0x1411dae4c: mov rax, r13
    rax = v17996;

    // 0x1411dae4f: or rax, qword ptr [rbp - 0x28]
    rax = v17998;

    // 0x1411dae5e: or rdi, qword ptr [rbp - 0x2e0]
    rdi = v2979;

    // 0x1411dae65: mov rdx, qword ptr [rbp - 8]
    rdx = v15943;

    // 0x1411dae69: or rdi, rdx
    rdi = v18034;

    // 0x1411dae6c: or rdi, rax
    rdi = v18000;

    // 0x1411dae6f: or rax, rdx
    rax = v18000;

    // 0x1411dae72: mov r8, qword ptr [rbp - 0xa8]
    r8 = v15703;

    // 0x1411dae79: mov rdx, r8
    rdx = v18057;

    // 0x1411dae7c: or rdx, rax
    rdx = v18050;

    // 0x1411dae83: neg rcx
    rcx = t350;

    // 0x1411dae86: imul rcx, rdx
    rcx = v18079;

    // 0x1411dae8a: add rcx, r9
    rcx = t351;

    // 0x1411dae9b: mov r9, qword ptr [rbp - 0x430]
    r9 = v3193;

    // 0x1411daea2: imul rcx, r9
    rcx = t352;

    // 0x1411daeb0: imul rdx, r9
    rdx = t353;

    // 0x1411daeb4: add rdx, qword ptr [rbp - 0xf0]
    rdx = t354;

    // 0x1411daebb: or rdi, r8
    rdi = v18043;

    // 0x1411daebe: or rdi, rsi
    rdi = t355;

    // 0x1411daec1: imul rdi, rdx
    rdi = t356;

    // 0x1411daec5: add rdi, rcx
    rdi = t357;

    // 0x1411daee4: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v13963;

    // 0x1411daeee: or rax, r8
    rax = v18184;

    // 0x1411daef1: or rax, rsi
    rax = t358;

    // 0x1411daef4: imul rcx, rax
    rcx = t359;

    // 0x1411daef8: add rcx, qword ptr [rbp - 0x360]
    rcx = t360;

    // 0x1411daf17: mov rdi, qword ptr [rbp - 0x428]
    rdi = v3737;

    // 0x1411daf1e: sub rdi, rax
    rdi = t361;

    // 0x1411daf2b: add rcx, rdi
    rcx = t362;

    // 0x1411daf3b: imul rcx, qword ptr [rbp - 0x20]
    rcx = v18249;

    // 0x1411daf40: add rdi, rcx
    rdi = t363;

    // 0x1411daf55: mov r11, qword ptr [rbp - 0x108]
    r11 = v3389;

    // 0x1411daf60: or r13, rdx
    r13 = v17996;

    // 0x1411daf63: or r13, rsi
    r13 = t364;

    // 0x1411daf74: mov rcx, r13
    rcx = v18314;

    // 0x1411daf7b: add rcx, rax
    rcx = v18296;

    // 0x1411daf85: mov rax, qword ptr [rbp - 0x3f0]
    rax = v5409;

    // 0x1411daf95: mov rcx, qword ptr [rbp - 0x3e8]
    rcx = v5517;

    // 0x1411dafa3: mov rdx, rax
    rdx = v18378;

    // 0x1411daff2: mov r9, rax
    r9 = v18468;

    // 0x1411daff5: xor r9, rdx
    r9 = v18475;

    // 0x1411daffc: mov rcx, r9
    rcx = v18486;

    // 0x1411db003: mov rdi, r9
    rdi = v18486;

    // 0x1411db026: mov r8, rax
    r8 = v18468;

    // 0x1411db029: xor r8, rdx
    r8 = v18541;

    // 0x1411db030: mov rcx, r8
    rcx = v18552;

    // 0x1411db037: mov r9, r8
    r9 = v18552;

    // 0x1411db062: mov r9, rax
    r9 = v18468;

    // 0x1411db065: xor r9, rdx
    r9 = v18608;

    // 0x1411db06c: mov rcx, r9
    rcx = v18619;

    // 0x1411db073: mov r10, r9
    r10 = v18619;

    // 0x1411db09e: xor rax, rdx
    rax = v18675;

    // 0x1411db0a5: mov rcx, rax
    rcx = v18684;

    // 0x1411db0ac: mov r10, rax
    r10 = v18684;

    // 0x1411db0b6: or r9, r8
    r9 = v18601;

    // 0x1411db0d8: add r8, r13
    r8 = v18515;

    // 0x1411db0db: or rax, r9
    rax = v18713;

    // 0x1411db0fd: mov rcx, qword ptr [rbp - 0x380]
    rcx = v8461;

    // 0x1411db110: mov rax, qword ptr [rbp - 0x300]
    rax = v8622;

    // 0x1411db124: mov rax, qword ptr [rbp - 0x2f8]
    rax = v8789;

    // 0x1411db145: mov r10, rcx
    r10 = v18887;

    // 0x1411db148: mov rsi, rcx
    rsi = v18887;

    // 0x1411db14b: xor r10, rax
    r10 = v18896;

    // 0x1411db152: mov rcx, r10
    rcx = v18909;

    // 0x1411db159: mov rdi, r10
    rdi = v18909;

    // 0x1411db16d: mov rbx, rsi
    rbx = v18900;

    // 0x1411db170: xor rbx, r11
    rbx = v18938;

    // 0x1411db177: mov rcx, rbx
    rcx = v18949;

    // 0x1411db17e: mov r14, rbx
    r14 = v18949;

    // 0x1411db1b0: mov r11, rsi
    r11 = v18900;

    // 0x1411db1b3: xor r11, r10
    r11 = v19016;

    // 0x1411db1ba: mov rcx, r11
    rcx = v19027;

    // 0x1411db1c1: mov rbx, r11
    rbx = v19027;

    // 0x1411db1e2: or r10, rax
    r10 = v19009;

    // 0x1411db1ef: xor rsi, rax
    rsi = v19090;

    // 0x1411db1f6: mov rcx, rsi
    rcx = v19099;

    // 0x1411db1fd: mov r11, rsi
    r11 = v19099;

    // 0x1411db21e: or rax, r10
    rax = v19083;

    // 0x1411db224: mov rax, qword ptr [rbp - 0x3e0]
    rax = v6433;

    // 0x1411db234: mov rcx, qword ptr [rbp - 0x3d8]
    rcx = v6541;

    // 0x1411db242: mov rsi, qword ptr [rbp - 0x3c0]
    rsi = v8078;

    // 0x1411db28b: mov r10, rsi
    r10 = v19283;

    // 0x1411db28e: xor r10, rax
    r10 = v19290;

    // 0x1411db295: mov rcx, r10
    rcx = v19301;

    // 0x1411db29c: mov r11, r10
    r11 = v19301;

    // 0x1411db2b7: mov r14, rsi
    r14 = v19283;

    // 0x1411db2ba: xor r14, rax
    r14 = v19341;

    // 0x1411db2c1: mov rcx, r14
    rcx = v19352;

    // 0x1411db2c8: mov r10, r14
    r10 = v19352;

    // 0x1411db2e6: mov r15, rsi
    r15 = v19283;

    // 0x1411db2e9: xor r15, rax
    r15 = v19399;

    // 0x1411db2f0: mov rcx, r15
    rcx = v19410;

    // 0x1411db2f7: mov r14, r15
    r14 = v19410;

    // 0x1411db322: xor rsi, rax
    rsi = v19466;

    // 0x1411db329: mov rcx, rsi
    rcx = v19475;

    // 0x1411db330: mov r11, rsi
    r11 = v19475;

    // 0x1411db347: or rcx, r12
    rcx = v19441;

    // 0x1411db365: or rax, rcx
    rax = v19513;

    // 0x1411db36c: mov rax, qword ptr [rbp - 0x390]
    rax = v9256;

    // 0x1411db37c: mov rcx, qword ptr [rbp - 0x388]
    rcx = v9403;

    // 0x1411db38a: mov rsi, qword ptr [rbp - 0x368]
    rsi = v12013;

    // 0x1411db3a0: mov rax, qword ptr [rbp - 0x2d8]
    rax = v12153;

    // 0x1411db3af: mov rax, qword ptr [rbp - 0x150]
    rax = v12315;

    // 0x1411db3d4: mov r14, rsi
    r14 = v19688;

    // 0x1411db3d7: xor r14, rax
    r14 = v19697;

    // 0x1411db3de: mov rcx, r14
    rcx = v19708;

    // 0x1411db3e5: mov r10, r14
    r10 = v19708;

    // 0x1411db400: mov r15, rsi
    r15 = v19688;

    // 0x1411db403: xor r15, r14
    r15 = v19748;

    // 0x1411db40a: mov rcx, r15
    rcx = v19759;

    // 0x1411db411: mov rax, r15
    rax = v19759;

    // 0x1411db42f: mov r12, rsi
    r12 = v19688;

    // 0x1411db432: xor r12, r15
    r12 = v19806;

    // 0x1411db439: mov rcx, r12
    rcx = v19817;

    // 0x1411db440: mov r14, r12
    r14 = v19817;

    // 0x1411db46b: xor rsi, rax
    rsi = v19873;

    // 0x1411db472: mov rcx, rsi
    rcx = v19882;

    // 0x1411db479: mov r15, rsi
    r15 = v19882;

    // 0x1411db490: or rcx, rdx
    rcx = v19848;

    // 0x1411db4b1: or rax, rcx
    rax = v19920;

    // 0x1411db4c6: mov rcx, qword ptr [rbp - 0x438]
    rcx = v4701;

    // 0x1411db503: mov rdx, rcx
    rdx = v20054;

    // 0x1411db506: mov rax, rcx
    rax = v20054;

    // 0x1411db509: xor rdx, r10
    rdx = v20061;

    // 0x1411db510: mov rcx, rdx
    rcx = v20074;

    // 0x1411db517: mov r14, rdx
    r14 = v20074;

    // 0x1411db532: mov rdx, rax
    rdx = v20065;

    // 0x1411db535: xor rdx, r15
    rdx = v20114;

    // 0x1411db53c: mov rcx, rdx
    rcx = v20125;

    // 0x1411db543: mov r10, rdx
    r10 = v20125;

    // 0x1411db561: mov rdx, rax
    rdx = v20065;

    // 0x1411db564: xor rdx, rsi
    rdx = v20172;

    // 0x1411db56b: mov rcx, rdx
    rcx = v20183;

    // 0x1411db572: mov r15, rdx
    r15 = v20183;

    // 0x1411db59d: xor rax, rsi
    rax = v20239;

    // 0x1411db5a4: mov rcx, rax
    rcx = v20248;

    // 0x1411db5ab: mov rdx, rax
    rdx = v20248;

    // 0x1411db5c2: or rcx, r12
    rcx = v20214;

    // 0x1411db5e2: or rax, rcx
    rax = v20286;

    // 0x1411db5e9: mov rax, qword ptr [rbp - 0x3c8]
    rax = v9469;

    // 0x1411db5f3: mov r11, qword ptr [rbp - 0x2f0]
    r11 = v4474;

    // 0x1411db600: mov rax, qword ptr [rbp - 0x310]
    rax = v9649;

    // 0x1411db615: mov rax, qword ptr [rbp - 0x308]
    rax = v9820;

    // 0x1411db632: mov rdx, r11
    rdx = v20416;

    // 0x1411db635: xor rdx, rax
    rdx = v20423;

    // 0x1411db63c: mov rcx, rdx
    rcx = v20434;

    // 0x1411db643: mov r15, rdx
    r15 = v20434;

    // 0x1411db65e: mov rdx, r11
    rdx = v20416;

    // 0x1411db661: xor rdx, rax
    rdx = v20474;

    // 0x1411db668: mov rcx, rdx
    rcx = v20485;

    // 0x1411db66f: mov r14, rdx
    r14 = v20485;

    // 0x1411db68d: mov rdx, r11
    rdx = v20416;

    // 0x1411db690: xor rdx, rsi
    rdx = v20532;

    // 0x1411db697: mov rcx, rdx
    rcx = v20543;

    // 0x1411db69e: mov r12, rdx
    r12 = v20543;

    // 0x1411db6c9: xor r11, rdx
    r11 = v20599;

    // 0x1411db6d0: mov rcx, r11
    rcx = v20608;

    // 0x1411db6d7: mov rsi, r11
    rsi = v20608;

    // 0x1411db6ee: or rcx, rax
    rcx = v20574;

    // 0x1411db70f: or rax, rcx
    rax = v20646;

    // 0x1411db715: mov r11, qword ptr [rbp - 0x2e8]
    r11 = v5091;

    // 0x1411db752: mov rdx, r11
    rdx = v20754;

    // 0x1411db755: xor rdx, rax
    rdx = v20761;

    // 0x1411db75c: mov rcx, rdx
    rcx = v20772;

    // 0x1411db763: mov r15, rdx
    r15 = v20772;

    // 0x1411db77a: mov rsi, r11
    rsi = v20754;

    // 0x1411db77d: xor rsi, rdx
    rsi = v20808;

    // 0x1411db784: mov rcx, rsi
    rcx = v20819;

    // 0x1411db78b: mov r14, rsi
    r14 = v20819;

    // 0x1411db7ad: mov rdx, r11
    rdx = v20754;

    // 0x1411db7b0: xor rdx, rax
    rdx = v20870;

    // 0x1411db7b7: mov rcx, rdx
    rcx = v20881;

    // 0x1411db7be: mov rsi, rdx
    rsi = v20881;

    // 0x1411db7ec: or rax, rcx
    rax = v20912;

    // 0x1411db7f9: xor r11, rdx
    r11 = v20953;

    // 0x1411db800: mov rcx, r11
    rcx = v20962;

    // 0x1411db807: mov rsi, r11
    rsi = v20962;

    // 0x1411db82e: or rcx, rax
    rcx = v20946;

    // 0x1411db835: mov rax, qword ptr [rbp - 0x440]
    rax = v5583;

    // 0x1411db83f: mov r15, qword ptr [rbp - 0x448]
    r15 = v5302;

    // 0x1411db849: mov rax, qword ptr [rbp - 0x1d0]
    rax = v5774;

    // 0x1411db85f: mov rax, qword ptr [rbp - 0x328]
    rax = v5962;

    // 0x1411db882: mov rdx, r15
    rdx = v21107;

    // 0x1411db885: xor rdx, rax
    rdx = v21116;

    // 0x1411db88c: mov rcx, rdx
    rcx = v21127;

    // 0x1411db893: mov r11, rdx
    r11 = v21127;

    // 0x1411db89a: shr r11, cl
    r11 = v21142;

    // 0x1411db8aa: mov rsi, r15
    rsi = v21107;

    // 0x1411db8ad: xor rsi, rdx
    rsi = v21163;

    // 0x1411db8b4: mov rcx, rsi
    rcx = v21174;

    // 0x1411db8bb: mov r14, rsi
    r14 = v21174;

    // 0x1411db8dd: mov rdx, r15
    rdx = v21107;

    // 0x1411db8e0: xor rdx, rax
    rdx = v21225;

    // 0x1411db8e7: mov rcx, rdx
    rcx = v21236;

    // 0x1411db8ee: mov rsi, rdx
    rsi = v21236;

    // 0x1411db91c: or rax, rcx
    rax = v21267;

    // 0x1411db929: xor r15, rdx
    r15 = v21308;

    // 0x1411db930: mov rcx, r15
    rcx = v21317;

    // 0x1411db937: mov rsi, r15
    rsi = v21317;

    // 0x1411db95c: or rcx, rax
    rcx = v21301;

    // 0x1411db96c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3711;

    // 0x1411db9ae: mov rsi, r14
    rsi = v21464;

    // 0x1411db9b1: xor rsi, rdx
    rsi = v21471;

    // 0x1411db9b8: mov rcx, rsi
    rcx = v21482;

    // 0x1411db9bf: mov rax, rsi
    rax = v21482;

    // 0x1411db9da: mov rsi, r14
    rsi = v21464;

    // 0x1411db9dd: xor rsi, rdx
    rsi = v21522;

    // 0x1411db9e4: mov rcx, rsi
    rcx = v21533;

    // 0x1411db9eb: mov r15, rsi
    r15 = v21533;

    // 0x1411dba16: mov rdx, r14
    rdx = v21464;

    // 0x1411dba19: xor rdx, rax
    rdx = v21589;

    // 0x1411dba20: mov rcx, rdx
    rcx = v21600;

    // 0x1411dba27: mov rsi, rdx
    rsi = v21600;

    // 0x1411dba52: xor r14, rdx
    r14 = v21656;

    // 0x1411dba59: mov rcx, r14
    rcx = v21665;

    // 0x1411dba60: mov rsi, r14
    rsi = v21665;

    // 0x1411dba6a: or rax, r12
    rax = v21582;

    // 0x1411dba90: or rcx, rax
    rcx = v21694;

    // 0x1411dbaa5: mov rax, qword ptr [rbp - 0x378]
    rax = v12363;

    // 0x1411dbaaf: mov r10, qword ptr [rbp - 0x168]
    r10 = v4336;

    // 0x1411dbabc: mov rax, qword ptr [rbp - 0x160]
    rax = v12507;

    // 0x1411dbacc: mov rax, qword ptr [rbp - 0x158]
    rax = v12647;

    // 0x1411dbae1: mov r12d, 0xffff
    r12 = 0xffff;

    // 0x1411dbaf4: mov r15, r10
    r15 = v21863;

    // 0x1411dbaf7: xor r15, r14
    r15 = v21870;

    // 0x1411dbafe: mov rcx, r15
    rcx = v21881;

    // 0x1411dbb05: mov rax, r15
    rax = v21881;

    // 0x1411dbb19: mov rsi, r10
    rsi = v21863;

    // 0x1411dbb1c: xor rsi, rdx
    rsi = v21910;

    // 0x1411dbb23: mov rcx, rsi
    rcx = v21921;

    // 0x1411dbb2a: mov r11, rsi
    r11 = v21921;

    // 0x1411dbb5c: mov rsi, r10
    rsi = v21863;

    // 0x1411dbb5f: xor rsi, rax
    rsi = v21988;

    // 0x1411dbb66: mov rcx, rsi
    rcx = v21999;

    // 0x1411dbb6d: mov r14, rsi
    r14 = v21999;

    // 0x1411dbb8e: or rax, rdx
    rax = v21981;

    // 0x1411dbb9b: xor r10, rdx
    r10 = v22062;

    // 0x1411dbba2: mov rcx, r10
    rcx = v22071;

    // 0x1411dbba9: mov rsi, r10
    rsi = v22071;

    // 0x1411dbbcd: or rcx, rax
    rcx = v22055;

    // 0x1411dbbd4: mov rdi, qword ptr [rbp - 0x418]
    rdi = v8854;

    // 0x1411dbbe4: mov rax, qword ptr [rbp - 0x320]
    rax = v8955;

    // 0x1411dbbf9: mov rax, qword ptr [rbp - 0x318]
    rax = v9054;

    // 0x1411dbc14: mov rdx, rdi
    rdx = v22208;

    // 0x1411dbc17: xor rdx, rax
    rdx = v22215;

    // 0x1411dbc1e: mov rcx, rdx
    rcx = v22226;

    // 0x1411dbc25: mov r14, rdx
    r14 = v22226;

    // 0x1411dbc3c: mov rdx, rdi
    rdx = v22208;

    // 0x1411dbc3f: xor rdx, rsi
    rdx = v22262;

    // 0x1411dbc46: mov rcx, rdx
    rcx = v22273;

    // 0x1411dbc4d: mov r10, rdx
    r10 = v22273;

    // 0x1411dbc6f: mov rdx, rdi
    rdx = v22208;

    // 0x1411dbc72: xor rdx, rax
    rdx = v22324;

    // 0x1411dbc79: mov rcx, rdx
    rcx = v22335;

    // 0x1411dbc80: mov rsi, rdx
    rsi = v22335;

    // 0x1411dbcae: or rax, rcx
    rax = v22366;

    // 0x1411dbcbb: xor rdi, rdx
    rdi = v22407;

    // 0x1411dbcc2: mov rcx, rdi
    rcx = v22416;

    // 0x1411dbcc9: mov rsi, rdi
    rsi = v22416;

    // 0x1411dbcf1: or rcx, rax
    rcx = v22400;

    // 0x1411dbcff: mov rax, qword ptr [rbp - 0x450]
    rax = v6034;

    // 0x1411dbd09: mov r11, qword ptr [rbp - 0x170]
    r11 = v4370;

    // 0x1411dbd10: mov ebx, 0xff
    rbx = 0xff;

    // 0x1411dbd1b: mov rax, qword ptr [rbp - 0x338]
    rax = v6150;

    // 0x1411dbd28: mov r9d, 0x7ff
    r9 = 0x7ff;

    // 0x1411dbd31: mov rax, qword ptr [rbp - 0x330]
    rax = v6258;

    // 0x1411dbd53: mov rdx, r11
    rdx = v22586;

    // 0x1411dbd56: xor rdx, rax
    rdx = v22593;

    // 0x1411dbd5d: mov rcx, rdx
    rcx = v22604;

    // 0x1411dbd64: mov r14, rdx
    r14 = v22604;

    // 0x1411dbd7b: mov rsi, r11
    rsi = v22586;

    // 0x1411dbd7e: xor rsi, rdx
    rsi = v22640;

    // 0x1411dbd85: mov rcx, rsi
    rcx = v22651;

    // 0x1411dbd8c: mov r15, rsi
    r15 = v22651;

    // 0x1411dbdae: mov rdx, r11
    rdx = v22586;

    // 0x1411dbdb1: xor rdx, rax
    rdx = v22702;

    // 0x1411dbdb8: mov rcx, rdx
    rcx = v22713;

    // 0x1411dbdbf: mov rsi, rdx
    rsi = v22713;

    // 0x1411dbded: or rax, rcx
    rax = v22744;

    // 0x1411dbdfa: xor r11, rdx
    r11 = v22785;

    // 0x1411dbe01: mov rcx, r11
    rcx = v22794;

    // 0x1411dbe08: mov rsi, r11
    rsi = v22794;

    // 0x1411dbe2c: or rcx, rax
    rcx = v22778;

    // 0x1411dbe3a: mov rdx, qword ptr [rbp - 0x3f8]
    rdx = v10888;

    // 0x1411dbe63: mov r13d, 0x3fff
    r13 = 0x3fff;

    // 0x1411dbe78: mov r15, rdx
    r15 = v22945;

    // 0x1411dbe7b: xor r15, r14
    r15 = v22952;

    // 0x1411dbe82: mov rcx, r15
    rcx = v22963;

    // 0x1411dbe89: mov rax, r15
    rax = v22963;

    // 0x1411dbe9d: mov rsi, rdx
    rsi = v22945;

    // 0x1411dbea0: xor rsi, rdi
    rsi = v22992;

    // 0x1411dbea7: mov rcx, rsi
    rcx = v23003;

    // 0x1411dbeae: mov r10, rsi
    r10 = v23003;

    // 0x1411dbee0: mov rsi, rdx
    rsi = v22945;

    // 0x1411dbee3: xor rsi, rax
    rsi = v23070;

    // 0x1411dbeea: mov rcx, rsi
    rcx = v23081;

    // 0x1411dbef1: mov r14, rsi
    r14 = v23081;

    // 0x1411dbf12: or rax, rdi
    rax = v23063;

    // 0x1411dbf1f: xor rdx, rdi
    rdx = v23144;

    // 0x1411dbf26: mov rcx, rdx
    rcx = v23153;

    // 0x1411dbf2d: mov rsi, rdx
    rsi = v23153;

    // 0x1411dbf51: or rcx, rax
    rcx = v23137;

    // 0x1411dbf5c: or r10d, r11d
    r10 = 0x1e00;

    // 0x1411dbf5f: mov rax, qword ptr [rbp - 0x3d0]
    rax = v11737;

    // 0x1411dbf69: mov r11, qword ptr [rbp - 0x178]
    r11 = v5141;

    // 0x1411dbf73: mov edi, 0xff
    rdi = 0xff;

    // 0x1411dbf7b: mov rax, qword ptr [rbp - 0x198]
    rax = v11859;

    // 0x1411dbf8b: mov rax, qword ptr [rbp - 0x188]
    rax = v11958;

    // 0x1411dbfa8: mov rdx, r11
    rdx = v23312;

    // 0x1411dbfab: xor rdx, rax
    rdx = v23319;

    // 0x1411dbfb2: mov rcx, rdx
    rcx = v23330;

    // 0x1411dbfb9: mov r15, rdx
    r15 = v23330;

    // 0x1411dbfd0: mov rsi, r11
    rsi = v23312;

    // 0x1411dbfd3: xor rsi, rdx
    rsi = v23366;

    // 0x1411dbfda: mov rcx, rsi
    rcx = v23377;

    // 0x1411dbfe1: mov r14, rsi
    r14 = v23377;

    // 0x1411dbff6: xor r15, r14
    r15 = 0x8c0f17a78608cca9;

    // 0x1411dc003: mov rdx, r11
    rdx = v23312;

    // 0x1411dc006: xor rdx, rax
    rdx = v23428;

    // 0x1411dc00d: mov rcx, rdx
    rcx = v23439;

    // 0x1411dc014: mov rsi, rdx
    rsi = v23439;

    // 0x1411dc042: or rax, rcx
    rax = v23470;

    // 0x1411dc045: movabs rdx, 0x8ca91973a6962925
    rdx = 0x8ca91973a6962925;

    // 0x1411dc04f: xor r11, rdx
    r11 = v23511;

    // 0x1411dc056: mov rcx, r11
    rcx = v23520;

    // 0x1411dc05d: mov rsi, r11
    rsi = v23520;

    // 0x1411dc06e: xor rsi, r14
    rsi = 0x178625281141b7b2;

    // 0x1411dc081: or rcx, rax
    rcx = v23504;

    // 0x1411dc084: sete r11b
    r11 = 0x1;

    // 0x1411dc091: mov r14, qword ptr [rbp - 0x190]
    r14 = v4413;

    // 0x1411dc0aa: or r14d, eax
    r14 = 0x0;

    // 0x1411dc0ad: mov eax, dword ptr [rbp - 0x1b0]
    rax = 0x0;

    // 0x14041bec9: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x14041bece;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t365;
    *(uint8_t*)0x7fff001fee4e = t366;
    *(uint8_t*)0x7fff001fee4d = t367;
    *(uint8_t*)0x7fff001fee4c = t368;
    *(uint8_t*)0x7fff001fee4b = t369;
    *(uint8_t*)0x7fff001fee4a = t370;
    *(uint8_t*)0x7fff001fee49 = t371;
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
    *(uint8_t*)0x7fff001fee77 = t372;
    *(uint8_t*)0x7fff001fee76 = t373;
    *(uint8_t*)0x7fff001fee75 = t374;
    *(uint8_t*)0x7fff001fee74 = t375;
    *(uint8_t*)0x7fff001fee73 = t376;
    *(uint8_t*)0x7fff001fee72 = t377;
    *(uint8_t*)0x7fff001fee71 = t378;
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
    *(uint8_t*)0x7fff001fee97 = t379;
    *(uint8_t*)0x7fff001fee96 = t380;
    *(uint8_t*)0x7fff001fee95 = t381;
    *(uint8_t*)0x7fff001fee94 = t382;
    *(uint8_t*)0x7fff001fee93 = t383;
    *(uint8_t*)0x7fff001fee92 = t384;
    *(uint8_t*)0x7fff001fee91 = t385;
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
    *(uint8_t*)0x7fff001feecf = t386;
    *(uint8_t*)0x7fff001feece = t387;
    *(uint8_t*)0x7fff001feecd = t388;
    *(uint8_t*)0x7fff001feecc = t389;
    *(uint8_t*)0x7fff001feecb = t390;
    *(uint8_t*)0x7fff001feeca = t391;
    *(uint8_t*)0x7fff001feec9 = t392;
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
    *(uint8_t*)0x7fff001fee27 = t393;
    *(uint8_t*)0x7fff001fee26 = t394;
    *(uint8_t*)0x7fff001fee25 = t395;
    *(uint8_t*)0x7fff001fee24 = t396;
    *(uint8_t*)0x7fff001fee23 = t397;
    *(uint8_t*)0x7fff001fee22 = t398;
    *(uint8_t*)0x7fff001fee21 = t399;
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
    *(uint8_t*)0x7fff001fef2f = t400;
    *(uint8_t*)0x7fff001fef2e = t401;
    *(uint8_t*)0x7fff001fef2d = t402;
    *(uint8_t*)0x7fff001fef2c = t403;
    *(uint8_t*)0x7fff001fef2b = t404;
    *(uint8_t*)0x7fff001fef2a = t405;
    *(uint8_t*)0x7fff001fef29 = t406;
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
    *(uint8_t*)0x7fff001fef3f = t407;
    *(uint8_t*)0x7fff001fef3e = t408;
    *(uint8_t*)0x7fff001fef3d = t409;
    *(uint8_t*)0x7fff001fef3c = t410;
    *(uint8_t*)0x7fff001fef3b = t411;
    *(uint8_t*)0x7fff001fef3a = t412;
    *(uint8_t*)0x7fff001fef39 = t413;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t414;
    *(uint8_t*)0x7fff001fef46 = t415;
    *(uint8_t*)0x7fff001fef45 = t416;
    *(uint8_t*)0x7fff001fef44 = t417;
    *(uint8_t*)0x7fff001fef43 = t418;
    *(uint8_t*)0x7fff001fef42 = t419;
    *(uint8_t*)0x7fff001fef41 = t420;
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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef97 = t428;
    *(uint8_t*)0x7fff001fef96 = t429;
    *(uint8_t*)0x7fff001fef95 = t430;
    *(uint8_t*)0x7fff001fef94 = t431;
    *(uint8_t*)0x7fff001fef93 = t432;
    *(uint8_t*)0x7fff001fef92 = t433;
    *(uint8_t*)0x7fff001fef91 = t434;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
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
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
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

    // 0x14041bed8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14264c40a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xad;
    *(uint8_t*)0x7fff001fee46 = 0xa6;
    *(uint8_t*)0x7fff001fee45 = 0xb7;
    *(uint8_t*)0x7fff001fee44 = 0x4d;
    *(uint8_t*)0x7fff001fee43 = 0xde;
    *(uint8_t*)0x7fff001fee42 = 0x70;
    *(uint8_t*)0x7fff001fee41 = 0xb4;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14264c41b: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x31;
    *(uint8_t*)0x7fff001fefde = 0x7;
    *(uint8_t*)0x7fff001fefdd = 0x3e;
    *(uint8_t*)0x7fff001fefdc = 0xb1;
    *(uint8_t*)0x7fff001fefdb = 0x8b;
    *(uint8_t*)0x7fff001fefda = 0xa3;
    *(uint8_t*)0x7fff001fefd9 = 0xd6;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411d827f: push rbp
    *(uint8_t*)0x7fff001fee37 = t421;
    *(uint8_t*)0x7fff001fee36 = t422;
    *(uint8_t*)0x7fff001fee35 = t423;
    *(uint8_t*)0x7fff001fee34 = t424;
    *(uint8_t*)0x7fff001fee33 = t425;
    *(uint8_t*)0x7fff001fee32 = t426;
    *(uint8_t*)0x7fff001fee31 = t427;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411d82b1: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x1411d82b5: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x1411d82db: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf03d814ee78821dd;

    // 0x1411d82e2: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2874;

    // 0x1411d82f2: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf03d814ee78821de;

    // 0x1411d82fc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2904;

    // 0x1411d830c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc8138f3cdbd03da;

    // 0x1411d8313: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v2936;

    // 0x1411d832b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc8138f3cdbd03d9;

    // 0x1411d832e: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x31;
    *(uint8_t*)0x7fff001fed66 = 0x7;
    *(uint8_t*)0x7fff001fed65 = 0x3e;
    *(uint8_t*)0x7fff001fed64 = 0xb1;
    *(uint8_t*)0x7fff001fed63 = 0x8b;
    *(uint8_t*)0x7fff001fed62 = 0xa3;
    *(uint8_t*)0x7fff001fed61 = 0xd6;
    *(uint64_t*)0x7fff001fed60 = v2794;

    // 0x1411d8339: mov qword ptr [rbp - 0x2e0], rsi
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v2979;

    // 0x1411d8355: mov eax, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x1411d8357: and eax, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x1411d8359: add r8d, 8
    *(bytes<0>*)<sym> = t451;

    // 0x1411d835d: and r8d, ebx
    *(bytes<0>*)<sym> = t452;

    // 0x1411d8366: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t453;
    *(uint8_t*)0x7fff001fedde = t454;
    *(uint8_t*)0x7fff001feddd = t455;
    *(uint8_t*)0x7fff001feddc = t456;
    *(uint8_t*)0x7fff001feddb = t457;
    *(uint8_t*)0x7fff001fedda = t458;
    *(uint8_t*)0x7fff001fedd9 = t459;
    *(uint64_t*)0x7fff001fedd8 = v3021;

    // 0x1411d836e: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t460;
    *(uint8_t*)0x7fff001fed96 = t461;
    *(uint8_t*)0x7fff001fed95 = t462;
    *(uint8_t*)0x7fff001fed94 = t463;
    *(uint8_t*)0x7fff001fed93 = t464;
    *(uint8_t*)0x7fff001fed92 = t465;
    *(uint8_t*)0x7fff001fed91 = t466;
    *(uint64_t*)0x7fff001fed90 = v3066;

    // 0x1411d8375: mov ecx, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x1411d8378: and ecx, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x1411d8380: cmp r8d, eax
    *(bytes<0>*)<sym> = t469;

    // 0x1411d8383: mov eax, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x1411d8386: adc eax, 0
    *(bytes<0>*)<sym> = t470;

    // 0x1411d839c: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = t471;
    *(uint8_t*)0x7fff001fea16 = t472;
    *(uint8_t*)0x7fff001fea15 = t473;
    *(uint8_t*)0x7fff001fea14 = t474;
    *(uint8_t*)0x7fff001fea13 = t475;
    *(uint8_t*)0x7fff001fea12 = t476;
    *(uint8_t*)0x7fff001fea11 = t477;
    *(uint64_t*)0x7fff001fea10 = v3135;

    // 0x1411d83b0: mov r11d, r9d
    *(bytes<0>*)<sym> = t478;

    // 0x1411d83b6: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t479;
    *(uint8_t*)0x7fff001fed46 = t480;
    *(uint8_t*)0x7fff001fed45 = t481;
    *(uint8_t*)0x7fff001fed44 = t482;
    *(uint8_t*)0x7fff001fed43 = t483;
    *(uint8_t*)0x7fff001fed42 = t484;
    *(uint8_t*)0x7fff001fed41 = t485;
    *(uint64_t*)0x7fff001fed40 = v3155;

    // 0x1411d83bd: and r11d, eax
    *(bytes<0>*)<sym> = t486;

    // 0x1411d83c0: mov dword ptr [rbp - 0x98], r11d
    *(uint8_t*)0x7fff001fed9b = t487;
    *(uint8_t*)0x7fff001fed9a = t488;
    *(uint8_t*)0x7fff001fed99 = t489;
    *(uint32_t*)0x7fff001fed98 = v3175;

    // 0x1411d83ca: shl eax, 7
    *(bytes<0>*)<sym> = t490;

    // 0x1411d83d8: mov byte ptr [rbp - 0xc], r15b
    *(uint8_t*)0x7fff001fee24 = 0xff;

    // 0x1411d83e2: mov qword ptr [rbp - 0x430], rax
    *(uint8_t*)0x7fff001fea07 = t491;
    *(uint8_t*)0x7fff001fea06 = t492;
    *(uint8_t*)0x7fff001fea05 = t493;
    *(uint8_t*)0x7fff001fea04 = t494;
    *(uint8_t*)0x7fff001fea03 = t495;
    *(uint8_t*)0x7fff001fea02 = t496;
    *(uint8_t*)0x7fff001fea01 = t497;
    *(uint64_t*)0x7fff001fea00 = v3193;

    // 0x1411d83f2: and ebx, r13d
    *(bytes<0>*)<sym> = t498;

    // 0x1411d83fb: mov r9d, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x1411d83fe: and r9d, r15d
    *(bytes<0>*)<sym> = t500;

    // 0x1411d8401: shr r9d, 0xe
    *(bytes<0>*)<sym> = t501;

    // 0x1411d8405: mov dword ptr [rbp - 0x138], r9d
    *(uint8_t*)0x7fff001fecfb = t502;
    *(uint8_t*)0x7fff001fecfa = t503;
    *(uint8_t*)0x7fff001fecf9 = t504;
    *(uint32_t*)0x7fff001fecf8 = v3270;

    // 0x1411d840c: cmp ebx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x1411d840e: lea ecx, [r11 + r14]
    *(bytes<0>*)<sym> = t506;

    // 0x1411d8412: lea r13d, [rax + rcx]
    *(bytes<0>*)<sym> = t507;

    // 0x1411d8418: movzx eax, al
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x1411d84a4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d84dc: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3438;

    // 0x1411d84ed: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8501: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3389;

    // 0x1411d8520: mov qword ptr [rbp - 0x4c8], r12
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x7f;
    *(uint8_t*)0x7fff001fe96c = 0xff;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x1f;
    *(uint8_t*)0x7fff001fe969 = 0xee;
    *(uint64_t*)0x7fff001fe968 = v2673;

    // 0x1411d852b: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = 0xad;
    *(uint8_t*)0x7fff001feaf6 = 0xa6;
    *(uint8_t*)0x7fff001feaf5 = 0xb7;
    *(uint8_t*)0x7fff001feaf4 = 0x4d;
    *(uint8_t*)0x7fff001feaf3 = 0xde;
    *(uint8_t*)0x7fff001feaf2 = 0x70;
    *(uint8_t*)0x7fff001feaf1 = 0xb4;
    *(uint64_t*)0x7fff001feaf0 = v3620;

    // 0x1411d8537: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t510;
    *(uint8_t*)0x7fff001febf6 = t511;
    *(uint8_t*)0x7fff001febf5 = t512;
    *(uint8_t*)0x7fff001febf4 = t513;
    *(uint8_t*)0x7fff001febf3 = t514;
    *(uint8_t*)0x7fff001febf2 = t515;
    *(uint8_t*)0x7fff001febf1 = t516;
    *(uint64_t*)0x7fff001febf0 = v3633;

    // 0x1411d8543: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = t517;
    *(uint8_t*)0x7fff001febee = t518;
    *(uint8_t*)0x7fff001febed = t519;
    *(uint8_t*)0x7fff001febec = t520;
    *(uint8_t*)0x7fff001febeb = t521;
    *(uint8_t*)0x7fff001febea = t522;
    *(uint8_t*)0x7fff001febe9 = t523;
    *(uint64_t*)0x7fff001febe8 = v3646;

    // 0x1411d854f: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3659;

    // 0x1411d855b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3672;

    // 0x1411d8564: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3685;

    // 0x1411d8570: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3698;

    // 0x1411d857c: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3711;

    // 0x1411d858b: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x1;
    *(uint8_t*)0x7fff001feaeb = 0x40;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x3d;
    *(uint64_t*)0x7fff001feae8 = v3724;

    // 0x1411d859a: mov qword ptr [rbp - 0x428], rcx
    *(uint8_t*)0x7fff001fea0f = t524;
    *(uint8_t*)0x7fff001fea0e = t525;
    *(uint8_t*)0x7fff001fea0d = t526;
    *(uint8_t*)0x7fff001fea0c = t527;
    *(uint8_t*)0x7fff001fea0b = t528;
    *(uint8_t*)0x7fff001fea0a = t529;
    *(uint8_t*)0x7fff001fea09 = t530;
    *(uint64_t*)0x7fff001fea08 = v3737;

    // 0x1411d85a9: mov qword ptr [rbp - 0x480], r11
    *(uint8_t*)0x7fff001fe9b7 = t531;
    *(uint8_t*)0x7fff001fe9b6 = t532;
    *(uint8_t*)0x7fff001fe9b5 = t533;
    *(uint8_t*)0x7fff001fe9b4 = t534;
    *(uint8_t*)0x7fff001fe9b3 = t535;
    *(uint8_t*)0x7fff001fe9b2 = t536;
    *(uint8_t*)0x7fff001fe9b1 = t537;
    *(uint64_t*)0x7fff001fe9b0 = v3750;

    // 0x1411d85b8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t538;
    *(uint8_t*)0x7fff001fed86 = t539;
    *(uint8_t*)0x7fff001fed85 = t540;
    *(uint8_t*)0x7fff001fed84 = t541;
    *(uint8_t*)0x7fff001fed83 = t542;
    *(uint8_t*)0x7fff001fed82 = t543;
    *(uint8_t*)0x7fff001fed81 = t544;
    *(uint64_t*)0x7fff001fed80 = v3763;

    // 0x1411d85c7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t545;
    *(uint8_t*)0x7fff001fedfe = t546;
    *(uint8_t*)0x7fff001fedfd = t547;
    *(uint8_t*)0x7fff001fedfc = t548;
    *(uint8_t*)0x7fff001fedfb = t549;
    *(uint8_t*)0x7fff001fedfa = t550;
    *(uint8_t*)0x7fff001fedf9 = t551;
    *(uint64_t*)0x7fff001fedf8 = v3776;

    // 0x1411d85d3: mov qword ptr [rbp - 0x4c0], rcx
    *(uint8_t*)0x7fff001fe977 = 0x0;
    *(uint8_t*)0x7fff001fe976 = 0x0;
    *(uint8_t*)0x7fff001fe975 = 0x0;
    *(uint8_t*)0x7fff001fe974 = 0x0;
    *(uint8_t*)0x7fff001fe973 = 0x0;
    *(uint8_t*)0x7fff001fe972 = 0x0;
    *(uint8_t*)0x7fff001fe971 = 0x0;
    *(uint64_t*)0x7fff001fe970 = v3789;

    // 0x1411d85e2: mov qword ptr [rbp - 0x4b8], rcx
    *(uint8_t*)0x7fff001fe97f = 0x0;
    *(uint8_t*)0x7fff001fe97e = 0x0;
    *(uint8_t*)0x7fff001fe97d = 0x0;
    *(uint8_t*)0x7fff001fe97c = 0x0;
    *(uint8_t*)0x7fff001fe97b = 0x0;
    *(uint8_t*)0x7fff001fe97a = 0x0;
    *(uint8_t*)0x7fff001fe979 = 0x0;
    *(uint64_t*)0x7fff001fe978 = v3802;

    // 0x1411d85f1: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t552;
    *(uint8_t*)0x7fff001febde = t553;
    *(uint8_t*)0x7fff001febdd = t554;
    *(uint8_t*)0x7fff001febdc = t555;
    *(uint8_t*)0x7fff001febdb = t556;
    *(uint8_t*)0x7fff001febda = t557;
    *(uint8_t*)0x7fff001febd9 = t558;
    *(uint64_t*)0x7fff001febd8 = v3815;

    // 0x1411d8600: mov qword ptr [rbp - 0x4d8], rcx
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v3828;

    // 0x1411d860f: mov qword ptr [rbp - 0x4d0], rcx
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v3841;

    // 0x1411d8620: mov qword ptr [rcx + rdi], rax
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v3472;

    // 0x1411d8627: mov dword ptr [rbp - 0x148], r9d
    *(uint32_t*)0x7fff001fece8 = 0x1;

    // 0x1411d8642: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8669: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3922;

    // 0x1411d8684: movzx eax, r13b
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x1411d86a4: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001feae7 = t561;
    *(uint8_t*)0x7fff001feae6 = t562;
    *(uint8_t*)0x7fff001feae5 = t563;
    *(uint8_t*)0x7fff001feae4 = t564;
    *(uint8_t*)0x7fff001feae3 = t565;
    *(uint8_t*)0x7fff001feae2 = t566;
    *(uint8_t*)0x7fff001feae1 = t567;
    *(uint64_t*)0x7fff001feae0 = v4002;

    // 0x1411d8729: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4170;

    // 0x1411d876a: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t568;
    *(uint8_t*)0x7fff001fecb6 = t569;
    *(uint8_t*)0x7fff001fecb5 = t570;
    *(uint8_t*)0x7fff001fecb4 = t571;
    *(uint8_t*)0x7fff001fecb3 = t572;
    *(uint8_t*)0x7fff001fecb2 = t573;
    *(uint8_t*)0x7fff001fecb1 = t574;
    *(uint64_t*)0x7fff001fecb0 = v4243;

    // 0x1411d877f: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4266;

    // 0x1411d8790: mov qword ptr [rbp - 0x4a0], r9
    *(uint8_t*)0x7fff001fe997 = 0x0;
    *(uint8_t*)0x7fff001fe996 = 0x0;
    *(uint8_t*)0x7fff001fe995 = 0x0;
    *(uint8_t*)0x7fff001fe994 = 0x0;
    *(uint8_t*)0x7fff001fe993 = 0x0;
    *(uint8_t*)0x7fff001fe992 = 0x0;
    *(uint8_t*)0x7fff001fe991 = 0x0;
    *(uint64_t*)0x7fff001fe990 = v4293;

    // 0x1411d879f: mov dword ptr [rbp - 0x288], r9d
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x1411d87b0: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4336;

    // 0x1411d87c5: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4370;

    // 0x1411d87e1: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4413;

    // 0x1411d8811: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v4474;

    // 0x1411d88ae: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v4659;

    // 0x1411d88c7: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4682;

    // 0x1411d88d2: mov qword ptr [rbp - 0x438], rdx
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v4701;

    // 0x1411d88e1: mov qword ptr [rbp - 0x490], r14
    *(uint8_t*)0x7fff001fe9a7 = 0x0;
    *(uint8_t*)0x7fff001fe9a6 = 0x0;
    *(uint8_t*)0x7fff001fe9a5 = 0x0;
    *(uint8_t*)0x7fff001fe9a4 = 0x0;
    *(uint8_t*)0x7fff001fe9a3 = 0x0;
    *(uint8_t*)0x7fff001fe9a2 = 0x0;
    *(uint8_t*)0x7fff001fe9a1 = 0x0;
    *(uint64_t*)0x7fff001fe9a0 = v4721;

    // 0x1411d8902: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8909: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v4776;

    // 0x1411d8914: mov dword ptr [rbp - 0x2b8], r14d
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x1;
    *(uint32_t*)0x7fff001feb78 = 0x1;

    // 0x1411d8928: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4542;

    // 0x1411d8951: mov qword ptr [rbp - 0x130], r12
    *(uint64_t*)0x7fff001fed00 = v4750;

    // 0x1411d8965: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d896c: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4897;

    // 0x1411d8977: mov byte ptr [rbp - 0x12], r11b
    *(uint8_t*)0x7fff001fee1e = 0x1;

    // 0x1411d89aa: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t561;
    *(uint8_t*)0x7fff001fedf6 = t562;
    *(uint8_t*)0x7fff001fedf5 = t563;
    *(uint8_t*)0x7fff001fedf4 = t564;
    *(uint8_t*)0x7fff001fedf3 = t565;
    *(uint8_t*)0x7fff001fedf2 = t566;
    *(uint8_t*)0x7fff001fedf1 = t567;
    *(uint64_t*)0x7fff001fedf0 = v4002;

    // 0x1411d89ae: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001feae7 = t561;
    *(uint8_t*)0x7fff001feae6 = t562;
    *(uint8_t*)0x7fff001feae5 = t563;
    *(uint8_t*)0x7fff001feae4 = t564;
    *(uint8_t*)0x7fff001feae3 = t565;
    *(uint8_t*)0x7fff001feae2 = t566;
    *(uint8_t*)0x7fff001feae1 = t567;
    *(uint64_t*)0x7fff001feae0 = v4002;

    // 0x1411d89b2: mov qword ptr [r15 + rdi], r13
    *(uint8_t*)0x7fff001feae7 = t561;
    *(uint8_t*)0x7fff001feae6 = t562;
    *(uint8_t*)0x7fff001feae5 = t563;
    *(uint8_t*)0x7fff001feae4 = t564;
    *(uint8_t*)0x7fff001feae3 = t565;
    *(uint8_t*)0x7fff001feae2 = t566;
    *(uint8_t*)0x7fff001feae1 = t567;
    *(uint64_t*)0x7fff001feae0 = v4002;

    // 0x1411d89ce: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d89e8: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5041;

    // 0x1411d89f1: mov dword ptr [rbp - 0x2b4], ecx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x1;
    *(uint32_t*)0x7fff001feb7c = 0x1;

    // 0x1411d8a05: mov qword ptr [rbp - 0x4a8], rax
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x0;
    *(uint8_t*)0x7fff001fe98b = 0x0;
    *(uint8_t*)0x7fff001fe98a = 0x0;
    *(uint8_t*)0x7fff001fe989 = 0x0;
    *(uint64_t*)0x7fff001fe988 = v5069;

    // 0x1411d8a17: mov qword ptr [rbp - 0x2e8], r13
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v5091;

    // 0x1411d8a29: mov dword ptr [rbp - 0x28c], eax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x1411d8a39: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5141;

    // 0x1411d8a56: mov qword ptr [rbp - 0x498], r15
    *(uint8_t*)0x7fff001fe99f = 0x0;
    *(uint8_t*)0x7fff001fe99e = 0x0;
    *(uint8_t*)0x7fff001fe99d = 0x0;
    *(uint8_t*)0x7fff001fe99c = 0x0;
    *(uint8_t*)0x7fff001fe99b = 0x0;
    *(uint8_t*)0x7fff001fe99a = 0x0;
    *(uint8_t*)0x7fff001fe999 = 0x0;
    *(uint64_t*)0x7fff001fe998 = v5184;

    // 0x1411d8aa6: mov qword ptr [rbp - 0x448], rcx
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v5302;

    // 0x1411d8ab6: mov dword ptr [rbp - 0x27c], r8d
    *(uint8_t*)0x7fff001febb7 = 0x8b;
    *(uint8_t*)0x7fff001febb6 = 0xa3;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x8ba30000;

    // 0x1411d8ac2: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5252;

    // 0x1411d8ad8: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8ae7: mov qword ptr [rbp - 0x3f0], r8
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v5409;

    // 0x1411d8b13: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8b1a: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8b2a: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v5517;

    // 0x1411d8b68: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v5583;

    // 0x1411d8ba3: mov qword ptr [rbp - 0x250], rcx
    *(uint64_t*)0x7fff001febe0 = v5654;

    // 0x1411d8bc4: mov qword ptr [rbp - 0x1c8], rcx
    *(uint64_t*)0x7fff001fec68 = v5700;

    // 0x1411d8bcb: test dil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8bd4: mov byte ptr [rbp - 0x15], dl
    *(uint8_t*)0x7fff001fee1b = 0x0;

    // 0x1411d8bd7: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8beb: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5774;

    // 0x1411d8c1f: mov qword ptr [rbp - 0x1c0], r9
    *(uint64_t*)0x7fff001fec70 = v5837;

    // 0x1411d8c2c: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8c31: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8c3f: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8c5b: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v5962;

    // 0x1411d8c90: mov qword ptr [rbp - 0x450], rdx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v6034;

    // 0x1411d8cba: mov dword ptr [rbp - 0x2c0], r8d
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint8_t*)0x7fff001feb70 = 0x0;
    *(uint32_t*)0x7fff001feb70 = 0x0;

    // 0x1411d8cd4: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8ce3: mov qword ptr [rbp - 0x338], r8
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v6150;

    // 0x1411d8d0f: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8d16: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8d26: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v6258;

    // 0x1411d8d81: mov dword ptr [rbp - 0x278], r8d
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x1411d8d9a: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8da9: mov qword ptr [rbp - 0x3e0], r8
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v6433;

    // 0x1411d8dd5: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8ddc: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8dec: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v6541;

    // 0x1411d8e76: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8e7c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6714;

    // 0x1411d8e88: mov dword ptr [rbp - 0x2b0], ecx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x1;
    *(uint32_t*)0x7fff001feb80 = 0x1;

    // 0x1411d8e9b: mov qword ptr [rbp - 0x210], r13
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v6570;

    // 0x1411d8eca: mov qword ptr [rbp - 0x228], r8
    *(uint64_t*)0x7fff001fec08 = v6688;

    // 0x1411d8edf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8ee5: mov qword ptr [rbp - 0x220], rdx
    *(uint64_t*)0x7fff001fec10 = v6851;

    // 0x1411d8ef1: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x1;
    *(uint32_t*)0x7fff001feb84 = 0x1;

    // 0x1411d8f32: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8f38: mov qword ptr [rbp - 0x218], rcx
    *(uint64_t*)0x7fff001fec18 = v6950;

    // 0x1411d8f47: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x1;
    *(uint32_t*)0x7fff001feb88 = 0x1;

    // 0x1411d8f6d: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v7009;

    // 0x1411d8f80: mov qword ptr [rbp - 0x408], rcx
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v7036;

    // 0x1411d8f9c: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v7085;

    // 0x1411d8fa6: mov qword ptr [rbp - 0x150], r14
    *(uint64_t*)0x7fff001fece0 = v5564;

    // 0x1411d8fb4: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8fba: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d8fcb: mov qword ptr [rbp - 0x400], r8
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v7167;

    // 0x1411d8fee: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint64_t*)0x7fff001fec78 = v7213;

    // 0x1411d9000: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9007: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9015: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d902d: mov byte ptr [rbp - 0xb], r9b
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x1411d9067: mov qword ptr [rbp - 0x4b0], rax
    *(uint8_t*)0x7fff001fe987 = 0x0;
    *(uint8_t*)0x7fff001fe986 = 0x0;
    *(uint8_t*)0x7fff001fe985 = 0x0;
    *(uint8_t*)0x7fff001fe984 = 0x0;
    *(uint8_t*)0x7fff001fe983 = 0x0;
    *(uint8_t*)0x7fff001fe982 = 0x0;
    *(uint8_t*)0x7fff001fe981 = 0x0;
    *(uint64_t*)0x7fff001fe980 = v7428;

    // 0x1411d9082: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d908d: mov dword ptr [rbp - 0x274], esi
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x1411d9093: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d90a8: mov dword ptr [rbp - 0x270], r14d
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x1411d90d2: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d90d8: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d90e6: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d90ff: mov dword ptr [rbp - 0x26c], eax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x1411d9124: mov dword ptr [rbp - 0x284], ecx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x1411d914c: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9156: mov byte ptr [rbp - 0x14], bl
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x1411d9159: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d916e: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1411d9199: cmp al, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d91a0: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d91ae: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d91c7: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1411d91f8: mov qword ptr [rbp - 0x3c0], rdx
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v8078;

    // 0x1411d9230: mov byte ptr [rbp - 0x11], dl
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x1411d9233: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9239: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d924c: mov dword ptr [rbp - 0x114], r8d
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x1411d9272: mov dword ptr [rbp - 0x68], edx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1411d927b: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d928c: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9294: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d92af: mov dword ptr [rbp - 0x110], eax
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x1411d92d8: mov qword ptr [rbp - 0x380], rsi
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v8461;

    // 0x1411d92ef: mov dword ptr [rbp - 0x230], eax
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1411d930b: mov dword ptr [rbp - 0x160], eax
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1411d9317: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9323: mov byte ptr [rbp - 0xf], dl
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x1411d9326: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9339: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v8622;

    // 0x1411d9365: mov dword ptr [rbp - 0x158], ecx
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1411d9371: cmp r12b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9378: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9383: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d939a: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v8789;

    // 0x1411d93d1: mov qword ptr [rbp - 0x418], rdx
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v8854;

    // 0x1411d93f3: mov dword ptr [rbp - 0x2bc], r15d
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint32_t*)0x7fff001feb74 = 0x0;

    // 0x1411d9405: cmp cl, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9414: mov qword ptr [rbp - 0x320], rsi
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v8955;

    // 0x1411d9439: cmp dl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d943f: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d944e: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v9054;

    // 0x1411d94ba: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d94c6: mov qword ptr [rbp - 0x398], r8
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0x0;
    *(uint8_t*)0x7fff001fea9a = 0x0;
    *(uint8_t*)0x7fff001fea99 = 0x0;
    *(uint64_t*)0x7fff001fea98 = v9202;

    // 0x1411d94cd: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d94e0: mov qword ptr [rbp - 0x390], rsi
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v9256;

    // 0x1411d9508: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d951a: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d951f: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9535: mov qword ptr [rbp - 0x388], rax
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v9403;

    // 0x1411d9570: mov qword ptr [rbp - 0x3c8], rdx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v9469;

    // 0x1411d9596: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9518;

    // 0x1411d95b2: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v9566;

    // 0x1411d95c0: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d95ce: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d95e4: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v9649;

    // 0x1411d9612: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v9711;

    // 0x1411d9620: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9625: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9631: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9648: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v9820;

    // 0x1411d96d2: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d96d8: mov qword ptr [rbp - 0x208], rdx
    *(uint64_t*)0x7fff001fec28 = v9993;

    // 0x1411d96e2: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint32_t*)0x7fff001fed24 = 0x1;

    // 0x1411d96f2: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9862;

    // 0x1411d971b: mov qword ptr [rbp - 0x1f0], rdi
    *(uint64_t*)0x7fff001fec40 = v9947;

    // 0x1411d9733: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9739: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v10119;

    // 0x1411d9743: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10132;

    // 0x1411d9784: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d978a: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10227;

    // 0x1411d9794: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint8_t*)0x7fff001fed30 = 0x1;
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x1411d97ac: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x1411d97ca: cmp dl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d97e1: mov qword ptr [rbp - 0x370], rsi
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v10353;

    // 0x1411d97f6: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d97fc: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9809: mov byte ptr [rbp - 0xa], cl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x1411d982e: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v10480;

    // 0x1411d984c: mov qword ptr [rbp - 0x3a0], r15
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v10527;

    // 0x1411d9872: mov dword ptr [rbp - 0x2a4], eax
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x1411d9878: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d987f: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9886: mov qword ptr [rbp - 0x488], rdx
    *(uint8_t*)0x7fff001fe9af = 0x0;
    *(uint8_t*)0x7fff001fe9ae = 0x0;
    *(uint8_t*)0x7fff001fe9ad = 0x0;
    *(uint8_t*)0x7fff001fe9ac = 0x0;
    *(uint8_t*)0x7fff001fe9ab = 0x0;
    *(uint8_t*)0x7fff001fe9aa = 0x0;
    *(uint8_t*)0x7fff001fe9a9 = 0x0;
    *(uint64_t*)0x7fff001fe9a8 = v10614;

    // 0x1411d98a3: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x1411d98af: mov dword ptr [rbp - 0x268], eax
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x1411d98d6: test r14b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d98e7: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d98ec: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9903: mov dword ptr [rbp - 0x29c], ecx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x1411d990c: mov dword ptr [rbp - 0x264], ecx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x1411d9937: mov qword ptr [rbp - 0x3f8], rsi
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v10888;

    // 0x1411d995d: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9968: mov byte ptr [rbp - 0x13], sil
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x1411d996c: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9991: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1411d99aa: cmp bl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d99b0: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d99bb: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d99e3: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1411d9a0c: mov dword ptr [rbp - 0x280], ecx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x1411d9a27: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v11255;

    // 0x1411d9a3c: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9a53: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1411d9a68: cmp sil, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9a6e: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9a83: mov dword ptr [rbp - 0x1b0], eax
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1411d9aad: mov qword ptr [rbp - 0x410], rdi
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v11469;

    // 0x1411d9aca: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v11509;

    // 0x1411d9add: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9b03: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v11584;

    // 0x1411d9b1d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9b23: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9b45: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v11683;

    // 0x1411d9b6c: mov qword ptr [rbp - 0x3d0], r8
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v11737;

    // 0x1411d9b94: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11784;

    // 0x1411d9bac: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9bcc: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v11859;

    // 0x1411d9be7: cmp bl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9bed: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9c0f: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v11958;

    // 0x1411d9c38: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v12013;

    // 0x1411d9c69: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9c72: mov byte ptr [rbp - 0xd], sil
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x1411d9c76: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9c98: mov qword ptr [rbp - 0x2d8], r8
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v12153;

    // 0x1411d9cb2: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9cc3: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9ccc: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9cf4: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12315;

    // 0x1411d9d1b: mov qword ptr [rbp - 0x378], rsi
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v12363;

    // 0x1411d9d4f: mov byte ptr [rbp - 0xe], sil
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x1411d9d53: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9d5a: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9d84: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12507;

    // 0x1411d9d9b: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9da0: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9dac: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9dda: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12647;

    // 0x1411d9e51: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9e58: mov qword ptr [rbp - 0x1e8], rdi
    *(uint64_t*)0x7fff001fec48 = v12807;

    // 0x1411d9e65: mov dword ptr [rbp - 0x290], esi
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x1;
    *(uint32_t*)0x7fff001feba0 = 0x1;

    // 0x1411d9e9a: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v12772;

    // 0x1411d9eac: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9eb3: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v12924;

    // 0x1411d9ec0: mov dword ptr [rbp - 0x298], ecx
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x1;
    *(uint32_t*)0x7fff001feb98 = 0x1;

    // 0x1411d9f01: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411d9f07: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13023;

    // 0x1411d9f13: mov dword ptr [rbp - 0x294], ecx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x1;
    *(uint32_t*)0x7fff001feb9c = 0x1;

    // 0x1411d9f37: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x1411d9f7b: mov qword ptr [rbp - 0x460], rdi
    *(uint8_t*)0x7fff001fe9d7 = 0x0;
    *(uint8_t*)0x7fff001fe9d6 = 0x0;
    *(uint8_t*)0x7fff001fe9d5 = 0x0;
    *(uint8_t*)0x7fff001fe9d4 = 0x0;
    *(uint8_t*)0x7fff001fe9d3 = 0x0;
    *(uint8_t*)0x7fff001fe9d2 = 0x0;
    *(uint8_t*)0x7fff001fe9d1 = 0x0;
    *(uint64_t*)0x7fff001fe9d0 = v13126;

    // 0x1411d9f86: mov qword ptr [rbp - 0x470], r8
    *(uint8_t*)0x7fff001fe9c7 = 0x0;
    *(uint8_t*)0x7fff001fe9c6 = 0x0;
    *(uint8_t*)0x7fff001fe9c5 = 0x0;
    *(uint8_t*)0x7fff001fe9c4 = 0x0;
    *(uint8_t*)0x7fff001fe9c3 = 0x0;
    *(uint8_t*)0x7fff001fe9c2 = 0x0;
    *(uint8_t*)0x7fff001fe9c1 = 0x0;
    *(uint64_t*)0x7fff001fe9c0 = v13163;

    // 0x1411d9f98: cmp eax, esi
    *(bytes<0>*)<sym> = 0x46;

    // 0x1411d9fb3: mov qword ptr [rbp - 0x468], rsi
    *(uint8_t*)0x7fff001fe9cf = 0x0;
    *(uint8_t*)0x7fff001fe9ce = 0x0;
    *(uint8_t*)0x7fff001fe9cd = 0x0;
    *(uint8_t*)0x7fff001fe9cc = 0x0;
    *(uint8_t*)0x7fff001fe9cb = 0x0;
    *(uint8_t*)0x7fff001fe9ca = 0x0;
    *(uint8_t*)0x7fff001fe9c9 = 0x0;
    *(uint64_t*)0x7fff001fe9c8 = v13235;

    // 0x1411d9fba: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411da09b: mov qword ptr [rbp - 0x478], rsi
    *(uint8_t*)0x7fff001fe9bf = 0x1d;
    *(uint8_t*)0x7fff001fe9be = 0xbc;
    *(uint8_t*)0x7fff001fe9bd = 0x9;
    *(uint8_t*)0x7fff001fe9bc = 0x5b;
    *(uint8_t*)0x7fff001fe9bb = 0x29;
    *(uint8_t*)0x7fff001fe9ba = 0xd6;
    *(uint8_t*)0x7fff001fe9b9 = 0xc6;
    *(uint64_t*)0x7fff001fe9b8 = v13480;

    // 0x1411da1a3: mov qword ptr [rbp - 0x360], r15
    *(uint8_t*)0x7fff001fead7 = 0x79;
    *(uint8_t*)0x7fff001fead6 = 0xb6;
    *(uint8_t*)0x7fff001fead5 = 0xae;
    *(uint8_t*)0x7fff001fead4 = 0x1f;
    *(uint8_t*)0x7fff001fead3 = 0x1c;
    *(uint8_t*)0x7fff001fead2 = 0x6d;
    *(uint8_t*)0x7fff001fead1 = 0x90;
    *(uint64_t*)0x7fff001fead0 = v13762;

    // 0x1411da1b5: mov qword ptr [rbp - 0x458], r13
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v13789;

    // 0x1411da1fd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1aa86223f458cabb;

    // 0x1411da20b: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v13895;

    // 0x1411da249: mov byte ptr [rbp - 9], cl
    *(uint8_t*)0x7fff001fee27 = 0x42;

    // 0x1411da259: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13963;

    // 0x1411da278: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v13999;

    // 0x1411da289: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xad;
    *(uint8_t*)0x7fff001fecb6 = 0xa6;
    *(uint8_t*)0x7fff001fecb5 = 0xb7;
    *(uint8_t*)0x7fff001fecb4 = 0x4d;
    *(uint8_t*)0x7fff001fecb3 = 0xde;
    *(uint8_t*)0x7fff001fecb2 = 0x70;
    *(uint8_t*)0x7fff001fecb1 = 0xb4;
    *(uint64_t*)0x7fff001fecb0 = v14016;

    // 0x1411da296: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x35;
    *(uint8_t*)0x7fff001fed56 = 0x64;
    *(uint8_t*)0x7fff001fed55 = 0xce;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14035;

    // 0x1411da2a0: mov esi, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x1411da2a8: and esi, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x1411da2ab: lea edi, [rax + rcx]
    *(bytes<0>*)<sym> = t577;

    // 0x1411da2ae: and edi, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x1411da2b7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t579;
    *(uint8_t*)0x7fff001fed4e = t580;
    *(uint8_t*)0x7fff001fed4d = t581;
    *(uint8_t*)0x7fff001fed4c = t582;
    *(uint8_t*)0x7fff001fed4b = t583;
    *(uint8_t*)0x7fff001fed4a = t584;
    *(uint8_t*)0x7fff001fed49 = t585;
    *(uint64_t*)0x7fff001fed48 = v14056;

    // 0x1411da2c2: mov ebx, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x1411da2c5: and ebx, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x1411da2d7: cmp esi, edi
    *(bytes<0>*)<sym> = t588;

    // 0x1411da2dc: add r8d, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x1411da2df: add r9d, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x1411da2fa: and esi, r14d
    *(bytes<0>*)<sym> = t591;

    // 0x1411da2fd: cmp ebx, esi
    *(bytes<0>*)<sym> = t592;

    // 0x1411da302: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t593;

    // 0x1411da314: movzx eax, cl
    *(bytes<0>*)<sym> = t594;
    *(bytes<0>*)<sym> = t595;

    // 0x1411da386: mov qword ptr [rbp - 0x238], r14
    *(uint8_t*)0x7fff001febff = t596;
    *(uint8_t*)0x7fff001febfe = t597;
    *(uint8_t*)0x7fff001febfd = t598;
    *(uint8_t*)0x7fff001febfc = t599;
    *(uint8_t*)0x7fff001febfb = t600;
    *(uint8_t*)0x7fff001febfa = t601;
    *(uint8_t*)0x7fff001febf9 = t602;
    *(uint64_t*)0x7fff001febf8 = v14379;

    // 0x1411da3de: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = t603;
    *(uint8_t*)0x7fff001fea7e = t604;
    *(uint8_t*)0x7fff001fea7d = t605;
    *(uint8_t*)0x7fff001fea7c = t606;
    *(uint8_t*)0x7fff001fea7b = t607;
    *(uint8_t*)0x7fff001fea7a = t608;
    *(uint8_t*)0x7fff001fea79 = t609;
    *(uint64_t*)0x7fff001fea78 = v14484;

    // 0x1411da414: and ebx, r15d
    *(bytes<0>*)<sym> = t610;

    // 0x1411da42a: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = t611;
    *(uint8_t*)0x7fff001fea86 = t612;
    *(uint8_t*)0x7fff001fea85 = t613;
    *(uint8_t*)0x7fff001fea84 = t614;
    *(uint8_t*)0x7fff001fea83 = t615;
    *(uint8_t*)0x7fff001fea82 = t616;
    *(uint8_t*)0x7fff001fea81 = t617;
    *(uint64_t*)0x7fff001fea80 = v14579;

    // 0x1411da471: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = t618;
    *(uint8_t*)0x7fff001fea8e = t619;
    *(uint8_t*)0x7fff001fea8d = t620;
    *(uint8_t*)0x7fff001fea8c = t621;
    *(uint8_t*)0x7fff001fea8b = t622;
    *(uint8_t*)0x7fff001fea8a = t623;
    *(uint8_t*)0x7fff001fea89 = t624;
    *(uint64_t*)0x7fff001fea88 = v14659;

    // 0x1411da480: and eax, r8d
    *(bytes<0>*)<sym> = t625;

    // 0x1411da4b2: and r9d, ebx
    *(bytes<0>*)<sym> = t626;

    // 0x1411da4b8: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t627;
    *(uint8_t*)0x7fff001fecf6 = t628;
    *(uint8_t*)0x7fff001fecf5 = t629;
    *(uint8_t*)0x7fff001fecf4 = t630;
    *(uint8_t*)0x7fff001fecf3 = t631;
    *(uint8_t*)0x7fff001fecf2 = t632;
    *(uint8_t*)0x7fff001fecf1 = t633;
    *(uint64_t*)0x7fff001fecf0 = v14734;

    // 0x1411da5ca: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v15055;

    // 0x1411da5dc: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x72;
    *(uint8_t*)0x7fff001fec06 = 0x9f;
    *(uint8_t*)0x7fff001fec05 = 0x85;
    *(uint8_t*)0x7fff001fec04 = 0x16;
    *(uint8_t*)0x7fff001fec03 = 0xb6;
    *(uint8_t*)0x7fff001fec02 = 0xb;
    *(uint8_t*)0x7fff001fec01 = 0x46;
    *(uint64_t*)0x7fff001fec00 = v15086;

    // 0x1411da62e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t634;
    *(uint8_t*)0x7fff001fede6 = t635;
    *(uint8_t*)0x7fff001fede5 = t636;
    *(uint8_t*)0x7fff001fede4 = t637;
    *(uint8_t*)0x7fff001fede3 = t638;
    *(uint8_t*)0x7fff001fede2 = t639;
    *(uint8_t*)0x7fff001fede1 = t640;
    *(uint64_t*)0x7fff001fede0 = v15178;

    // 0x1411da717: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15448;

    // 0x1411da7e8: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15703;

    // 0x1411da838: cmp r14, rax
    *(bytes<0>*)<sym> = t641;

    // 0x1411da870: mov qword ptr [rbp - 0x228], r10
    *(uint8_t*)0x7fff001fec0f = t642;
    *(uint8_t*)0x7fff001fec0e = t643;
    *(uint8_t*)0x7fff001fec0d = t644;
    *(uint8_t*)0x7fff001fec0c = t645;
    *(uint8_t*)0x7fff001fec0b = t646;
    *(uint8_t*)0x7fff001fec0a = t647;
    *(uint8_t*)0x7fff001fec09 = t648;
    *(uint64_t*)0x7fff001fec08 = v15871;

    // 0x1411da8b9: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15943;

    // 0x1411da8cd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t649;
    *(uint8_t*)0x7fff001fed86 = t650;
    *(uint8_t*)0x7fff001fed85 = t651;
    *(uint8_t*)0x7fff001fed84 = t652;
    *(uint8_t*)0x7fff001fed83 = t653;
    *(uint8_t*)0x7fff001fed82 = t654;
    *(uint8_t*)0x7fff001fed81 = t655;
    *(uint64_t*)0x7fff001fed80 = v16009;

    // 0x1411da959: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16135;

    // 0x1411da960: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = t656;
    *(uint8_t*)0x7fff001febee = t657;
    *(uint8_t*)0x7fff001febed = t658;
    *(uint8_t*)0x7fff001febec = t659;
    *(uint8_t*)0x7fff001febeb = t660;
    *(uint8_t*)0x7fff001febea = t661;
    *(uint8_t*)0x7fff001febe9 = t662;
    *(uint64_t*)0x7fff001febe8 = v16166;

    // 0x1411da98c: xor esi, eax
    *(bytes<0>*)<sym> = t663;

    // 0x1411da9b0: imul edx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x1411da9b3: xor edi, r8d
    *(bytes<0>*)<sym> = t665;

    // 0x1411da9b6: imul eax, edi
    *(bytes<0>*)<sym> = t666;

    // 0x1411da9b9: xor eax, edx
    *(bytes<0>*)<sym> = t667;

    // 0x1411da9c4: mov ecx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x1411da9d8: mov edx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x1411da9df: and edx, eax
    *(bytes<0>*)<sym> = t670;

    // 0x1411da9e1: mov ecx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x1411da9e8: and ecx, eax
    *(bytes<0>*)<sym> = t671;

    // 0x1411da9f5: imul ebx, r12d
    *(bytes<0>*)<sym> = t672;

    // 0x1411da9fc: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = t673;
    *(uint8_t*)0x7fff001fedba = t674;
    *(uint8_t*)0x7fff001fedb9 = t675;
    *(uint32_t*)0x7fff001fedb8 = v16362;

    // 0x1411da9ff: shr edx, 0xe
    *(bytes<0>*)<sym> = t676;

    // 0x1411daa02: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = t677;
    *(uint8_t*)0x7fff001fedee = t678;
    *(uint8_t*)0x7fff001feded = t679;
    *(uint8_t*)0x7fff001fedec = t680;
    *(uint32_t*)0x7fff001fedec = v16376;

    // 0x1411daa07: imul ecx, r12d
    *(bytes<0>*)<sym> = t681;

    // 0x1411daa0b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t682;
    *(uint8_t*)0x7fff001fedfe = t683;
    *(uint8_t*)0x7fff001fedfd = t684;
    *(uint8_t*)0x7fff001fedfc = t685;
    *(uint8_t*)0x7fff001fedfb = t686;
    *(uint8_t*)0x7fff001fedfa = t687;
    *(uint8_t*)0x7fff001fedf9 = t688;
    *(uint64_t*)0x7fff001fedf8 = v16394;

    // 0x1411daa11: shl eax, 0xe
    *(bytes<0>*)<sym> = t689;

    // 0x1411daa1f: imul r9d, ebx
    *(bytes<0>*)<sym> = t690;

    // 0x1411daa26: shl ecx, 0xe
    *(bytes<0>*)<sym> = t691;

    // 0x1411daa29: add eax, r8d
    *(bytes<0>*)<sym> = t692;

    // 0x1411daa2f: add eax, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x1411daa35: lea edi, [rax + r8]
    *(bytes<0>*)<sym> = t694;

    // 0x1411daa3c: and eax, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x1411daa41: sub edi, eax
    *(bytes<0>*)<sym> = t696;

    // 0x1411daa5e: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = t697;
    *(uint8_t*)0x7fff001febf6 = t698;
    *(uint8_t*)0x7fff001febf5 = t699;
    *(uint8_t*)0x7fff001febf4 = t700;
    *(uint8_t*)0x7fff001febf3 = t701;
    *(uint8_t*)0x7fff001febf2 = t702;
    *(uint8_t*)0x7fff001febf1 = t703;
    *(uint64_t*)0x7fff001febf0 = v16504;

    // 0x1411daa70: mov qword ptr [rbp - 0x220], r11
    *(uint8_t*)0x7fff001fec17 = t704;
    *(uint8_t*)0x7fff001fec16 = t705;
    *(uint8_t*)0x7fff001fec15 = t706;
    *(uint8_t*)0x7fff001fec14 = t707;
    *(uint8_t*)0x7fff001fec13 = t708;
    *(uint8_t*)0x7fff001fec12 = t709;
    *(uint8_t*)0x7fff001fec11 = t710;
    *(uint64_t*)0x7fff001fec10 = v16531;

    // 0x1411daa7a: mov qword ptr [rbp - 0x218], r8
    *(uint8_t*)0x7fff001fec1f = t711;
    *(uint8_t*)0x7fff001fec1e = t712;
    *(uint8_t*)0x7fff001fec1d = t713;
    *(uint8_t*)0x7fff001fec1c = t714;
    *(uint8_t*)0x7fff001fec1b = t715;
    *(uint8_t*)0x7fff001fec1a = t716;
    *(uint8_t*)0x7fff001fec19 = t717;
    *(uint64_t*)0x7fff001fec18 = v16546;

    // 0x1411daa86: and r15d, eax
    *(bytes<0>*)<sym> = t718;

    // 0x1411daa89: and ecx, eax
    *(bytes<0>*)<sym> = t719;

    // 0x1411daa8b: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = t720;
    *(uint8_t*)0x7fff001fed52 = t721;
    *(uint8_t*)0x7fff001fed51 = t722;
    *(uint32_t*)0x7fff001fed50 = v16575;

    // 0x1411daa91: and r14d, eax
    *(bytes<0>*)<sym> = t723;

    // 0x1411daa94: mov dword ptr [rbp - 0xd8], r14d
    *(uint8_t*)0x7fff001fed5b = t724;
    *(uint8_t*)0x7fff001fed5a = t725;
    *(uint8_t*)0x7fff001fed59 = t726;
    *(uint32_t*)0x7fff001fed58 = v16590;

    // 0x1411daa9b: and r10d, eax
    *(bytes<0>*)<sym> = t727;

    // 0x1411daa9e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t728;
    *(uint8_t*)0x7fff001fedf6 = t729;
    *(uint8_t*)0x7fff001fedf5 = t730;
    *(uint8_t*)0x7fff001fedf4 = t731;
    *(uint8_t*)0x7fff001fedf3 = t732;
    *(uint8_t*)0x7fff001fedf2 = t733;
    *(uint8_t*)0x7fff001fedf1 = t734;
    *(uint64_t*)0x7fff001fedf0 = v16606;

    // 0x1411daaad: mov ecx, r10d
    *(bytes<0>*)<sym> = t735;

    // 0x1411daab5: and ecx, edi
    *(bytes<0>*)<sym> = t736;

    // 0x1411daabc: and r10d, eax
    *(bytes<0>*)<sym> = t737;

    // 0x1411daac2: mov dword ptr [rbp - 0x1f8], edx
    *(uint8_t*)0x7fff001fec3b = t738;
    *(uint8_t*)0x7fff001fec3a = t739;
    *(uint8_t*)0x7fff001fec39 = t740;
    *(uint32_t*)0x7fff001fec38 = v16348;

    // 0x1411daac8: imul edx, r10d
    *(bytes<0>*)<sym> = t741;

    // 0x1411daacc: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = t742;
    *(uint8_t*)0x7fff001feade = t743;
    *(uint8_t*)0x7fff001feadd = t744;
    *(uint8_t*)0x7fff001feadc = t745;
    *(uint8_t*)0x7fff001feadb = t746;
    *(uint8_t*)0x7fff001feada = t747;
    *(uint8_t*)0x7fff001fead9 = t748;
    *(uint64_t*)0x7fff001fead8 = v16666;

    // 0x1411daad3: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = t749;
    *(uint8_t*)0x7fff001fec46 = t750;
    *(uint8_t*)0x7fff001fec45 = t751;
    *(uint8_t*)0x7fff001fec44 = t752;
    *(uint8_t*)0x7fff001fec43 = t753;
    *(uint8_t*)0x7fff001fec42 = t754;
    *(uint8_t*)0x7fff001fec41 = t755;
    *(uint64_t*)0x7fff001fec40 = v16649;

    // 0x1411daae1: and edi, r8d
    *(bytes<0>*)<sym> = t756;

    // 0x1411daae4: and r8d, eax
    *(bytes<0>*)<sym> = t757;

    // 0x1411daaed: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t758;
    *(uint8_t*)0x7fff001fedd6 = t759;
    *(uint8_t*)0x7fff001fedd5 = t760;
    *(uint8_t*)0x7fff001fedd4 = t761;
    *(uint8_t*)0x7fff001fedd3 = t762;
    *(uint8_t*)0x7fff001fedd2 = t763;
    *(uint8_t*)0x7fff001fedd1 = t764;
    *(uint64_t*)0x7fff001fedd0 = v16710;

    // 0x1411daaf4: imul eax, r12d
    *(bytes<0>*)<sym> = t765;

    // 0x1411daafb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t766;
    *(uint8_t*)0x7fff001fedb6 = t767;
    *(uint8_t*)0x7fff001fedb5 = t768;
    *(uint8_t*)0x7fff001fedb4 = t769;
    *(uint8_t*)0x7fff001fedb3 = t770;
    *(uint8_t*)0x7fff001fedb2 = t771;
    *(uint8_t*)0x7fff001fedb1 = t772;
    *(uint64_t*)0x7fff001fedb0 = v16735;

    // 0x1411dab08: imul r11d, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x1411dab0c: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t774;
    *(uint8_t*)0x7fff001fed06 = t775;
    *(uint8_t*)0x7fff001fed05 = t776;
    *(uint8_t*)0x7fff001fed04 = t777;
    *(uint8_t*)0x7fff001fed03 = t778;
    *(uint8_t*)0x7fff001fed02 = t779;
    *(uint8_t*)0x7fff001fed01 = t780;
    *(uint64_t*)0x7fff001fed00 = v16759;

    // 0x1411dab13: shr edi, 0xe
    *(bytes<0>*)<sym> = t781;

    // 0x1411dab16: mov dword ptr [rbp - 0x58], edi
    *(uint8_t*)0x7fff001feddb = t782;
    *(uint8_t*)0x7fff001fedda = t783;
    *(uint8_t*)0x7fff001fedd9 = t784;
    *(uint32_t*)0x7fff001fedd8 = v16774;

    // 0x1411dab1b: imul ebx, edx
    *(bytes<0>*)<sym> = t785;

    // 0x1411dab1e: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = t786;
    *(uint8_t*)0x7fff001feda2 = t787;
    *(uint8_t*)0x7fff001feda1 = t788;
    *(uint32_t*)0x7fff001feda0 = v16791;

    // 0x1411dab27: shl r11d, 0xe
    *(bytes<0>*)<sym> = t789;

    // 0x1411dab2b: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = t790;
    *(uint8_t*)0x7fff001fec4e = t791;
    *(uint8_t*)0x7fff001fec4d = t792;
    *(uint8_t*)0x7fff001fec4c = t793;
    *(uint8_t*)0x7fff001fec4b = t794;
    *(uint8_t*)0x7fff001fec4a = t795;
    *(uint8_t*)0x7fff001fec49 = t796;
    *(uint64_t*)0x7fff001fec48 = v16806;

    // 0x1411dab35: imul edx, eax
    *(bytes<0>*)<sym> = t797;

    // 0x1411dab38: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = t798;
    *(uint8_t*)0x7fff001fedaa = t799;
    *(uint8_t*)0x7fff001feda9 = t800;
    *(uint32_t*)0x7fff001feda8 = v16826;

    // 0x1411dab3e: shl edx, 0xe
    *(bytes<0>*)<sym> = t801;

    // 0x1411dab41: mov dword ptr [rbp - 0x128], edx
    *(uint8_t*)0x7fff001fed0b = t802;
    *(uint8_t*)0x7fff001fed0a = t803;
    *(uint8_t*)0x7fff001fed09 = t804;
    *(uint32_t*)0x7fff001fed08 = v16838;

    // 0x1411dab47: shr r9d, 0xe
    *(bytes<0>*)<sym> = t805;

    // 0x1411dab4f: shr edx, 0xe
    *(bytes<0>*)<sym> = t806;

    // 0x1411dab52: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t807;
    *(uint8_t*)0x7fff001fedfe = t808;
    *(uint8_t*)0x7fff001fedfd = t809;
    *(uint8_t*)0x7fff001fedfc = t810;
    *(uint8_t*)0x7fff001fedfb = t811;
    *(uint8_t*)0x7fff001fedfa = t812;
    *(uint8_t*)0x7fff001fedf9 = t813;
    *(uint64_t*)0x7fff001fedf8 = v16864;

    // 0x1411dab56: shr ecx, 0xe
    *(bytes<0>*)<sym> = t814;

    // 0x1411dab59: mov dword ptr [rbp - 0x200], ecx
    *(uint8_t*)0x7fff001fec33 = t815;
    *(uint8_t*)0x7fff001fec32 = t816;
    *(uint8_t*)0x7fff001fec31 = t817;
    *(uint32_t*)0x7fff001fec30 = v16882;

    // 0x1411dab5f: imul r13d, ecx
    *(bytes<0>*)<sym> = t818;

    // 0x1411dab63: mov dword ptr [rbp - 0x210], r13d
    *(uint8_t*)0x7fff001fec23 = t819;
    *(uint8_t*)0x7fff001fec22 = t820;
    *(uint8_t*)0x7fff001fec21 = t821;
    *(uint32_t*)0x7fff001fec20 = v16897;

    // 0x1411dab6d: shl eax, 0xe
    *(bytes<0>*)<sym> = t822;

    // 0x1411dab73: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t823;
    *(uint8_t*)0x7fff001fec2e = t824;
    *(uint8_t*)0x7fff001fec2d = t825;
    *(uint8_t*)0x7fff001fec2c = t826;
    *(uint8_t*)0x7fff001fec2b = t827;
    *(uint8_t*)0x7fff001fec2a = t828;
    *(uint8_t*)0x7fff001fec29 = t829;
    *(uint64_t*)0x7fff001fec28 = v16912;

    // 0x1411dab7a: imul r12d, r10d
    *(bytes<0>*)<sym> = t830;

    // 0x1411dab7e: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = t831;
    *(uint8_t*)0x7fff001fede2 = t832;
    *(uint8_t*)0x7fff001fede1 = t833;
    *(uint32_t*)0x7fff001fede0 = v16932;

    // 0x1411dab85: shl eax, 0xe
    *(bytes<0>*)<sym> = t834;

    // 0x1411dab8b: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t835;
    *(uint8_t*)0x7fff001fec5e = t836;
    *(uint8_t*)0x7fff001fec5d = t837;
    *(uint8_t*)0x7fff001fec5c = t838;
    *(uint8_t*)0x7fff001fec5b = t839;
    *(uint8_t*)0x7fff001fec5a = t840;
    *(uint8_t*)0x7fff001fec59 = t841;
    *(uint64_t*)0x7fff001fec58 = v16947;

    // 0x1411dab94: cmp dword ptr [rbp - 0x78], r15d
    *(bytes<0>*)<sym> = t842;

    // 0x1411dab9b: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t843;

    // 0x1411daba7: cmp r15d, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x1411dabb8: cmp ecx, r12d
    *(bytes<0>*)<sym> = t845;

    // 0x1411dabcd: lea ecx, [rdi + rax]
    *(bytes<0>*)<sym> = t846;

    // 0x1411dabd7: add ecx, eax
    *(bytes<0>*)<sym> = t847;

    // 0x1411dabd9: add r8d, r9d
    *(bytes<0>*)<sym> = t848;

    // 0x1411dabdc: mov dword ptr [rbp - 0x25c], r8d
    *(uint8_t*)0x7fff001febd7 = t849;
    *(uint8_t*)0x7fff001febd6 = t850;
    *(uint8_t*)0x7fff001febd5 = t851;
    *(uint8_t*)0x7fff001febd4 = t852;
    *(uint32_t*)0x7fff001febd4 = v17047;

    // 0x1411dabe3: add ecx, r8d
    *(bytes<0>*)<sym> = t853;

    // 0x1411dabe6: lea r8d, [rdx + rbx]
    *(bytes<0>*)<sym> = t854;

    // 0x1411dabea: add ecx, r8d
    *(bytes<0>*)<sym> = t855;

    // 0x1411dabed: lea ebx, [r10 + r11]
    *(bytes<0>*)<sym> = t856;

    // 0x1411dabf1: add ecx, ebx
    *(bytes<0>*)<sym> = t857;

    // 0x1411dabfa: add ecx, r13d
    *(bytes<0>*)<sym> = t858;

    // 0x1411dabfd: mov r11d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t843;

    // 0x1411dac01: add ecx, r11d
    *(bytes<0>*)<sym> = t859;

    // 0x1411dac04: add ecx, r14d
    *(bytes<0>*)<sym> = t860;

    // 0x1411dac07: mov dword ptr [rbp - 0x1e0], r14d
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = t861;

    // 0x1411dac0e: add ecx, r15d
    *(bytes<0>*)<sym> = t862;

    // 0x1411dac19: and r10d, edx
    *(bytes<0>*)<sym> = t863;

    // 0x1411dac1c: mov dword ptr [rbp - 0xd8], r10d
    *(uint8_t*)0x7fff001fed5b = t864;
    *(uint8_t*)0x7fff001fed5a = t865;
    *(uint8_t*)0x7fff001fed59 = t866;
    *(uint32_t*)0x7fff001fed58 = v17148;

    // 0x1411dac2a: cmp edx, r12d
    *(bytes<0>*)<sym> = t867;

    // 0x1411dac31: add eax, edi
    *(bytes<0>*)<sym> = t868;

    // 0x1411dac36: add eax, dword ptr [rbp - 0x25c]
    *(bytes<0>*)<sym> = t869;

    // 0x1411dac3c: add eax, r8d
    *(bytes<0>*)<sym> = t870;

    // 0x1411dac3f: add eax, ebx
    *(bytes<0>*)<sym> = t871;

    // 0x1411dac41: add eax, r13d
    *(bytes<0>*)<sym> = t872;

    // 0x1411dac44: add eax, r11d
    *(bytes<0>*)<sym> = t873;

    // 0x1411dac47: add eax, r14d
    *(bytes<0>*)<sym> = t874;

    // 0x1411dac53: and eax, r8d
    *(bytes<0>*)<sym> = t875;

    // 0x1411dac56: add eax, r10d
    *(bytes<0>*)<sym> = t876;

    // 0x1411dac59: sub ecx, eax
    *(bytes<0>*)<sym> = t877;

    // 0x1411dac64: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t878;
    *(uint8_t*)0x7fff001fedf6 = t879;
    *(uint8_t*)0x7fff001fedf5 = t880;
    *(uint8_t*)0x7fff001fedf4 = t881;
    *(uint8_t*)0x7fff001fedf3 = t882;
    *(uint8_t*)0x7fff001fedf2 = t883;
    *(uint8_t*)0x7fff001fedf1 = t884;
    *(uint64_t*)0x7fff001fedf0 = v17286;

    // 0x1411dac6d: and edi, ecx
    *(bytes<0>*)<sym> = t885;

    // 0x1411dac6f: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = t886;
    *(uint8_t*)0x7fff001fed52 = t887;
    *(uint8_t*)0x7fff001fed51 = t888;
    *(uint32_t*)0x7fff001fed50 = v17306;

    // 0x1411dac75: and ebx, ecx
    *(bytes<0>*)<sym> = t889;

    // 0x1411dac7a: add ecx, r15d
    *(bytes<0>*)<sym> = t890;

    // 0x1411dac7d: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = t891;

    // 0x1411dac8f: cmp edi, edx
    *(bytes<0>*)<sym> = t892;

    // 0x1411dac97: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t893;

    // 0x1411daca2: cmp ebx, edx
    *(bytes<0>*)<sym> = t894;

    // 0x1411dacb3: imul eax, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t895;

    // 0x1411dacba: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = t896;
    *(uint8_t*)0x7fff001fedda = t897;
    *(uint8_t*)0x7fff001fedd9 = t898;
    *(uint32_t*)0x7fff001fedd8 = v17414;

    // 0x1411dacc8: imul r15d, dword ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = t899;

    // 0x1411dacd7: imul r13d, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t900;

    // 0x1411dace0: imul eax, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t901;

    // 0x1411dace7: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t902;
    *(uint8_t*)0x7fff001fedd6 = t903;
    *(uint8_t*)0x7fff001fedd5 = t904;
    *(uint8_t*)0x7fff001fedd4 = t905;
    *(uint8_t*)0x7fff001fedd3 = t906;
    *(uint8_t*)0x7fff001fedd2 = t907;
    *(uint8_t*)0x7fff001fedd1 = t908;
    *(uint64_t*)0x7fff001fedd0 = v17450;

    // 0x1411dacef: imul esi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t909;

    // 0x1411dacf6: shr dword ptr [rbp - 0x88], 0xe
    *(uint8_t*)0x7fff001fedab = t910;
    *(uint8_t*)0x7fff001fedaa = t911;
    *(uint8_t*)0x7fff001feda9 = t912;
    *(uint32_t*)0x7fff001feda8 = t913;

    // 0x1411dad03: shr ebx, 0xe
    *(bytes<0>*)<sym> = t914;

    // 0x1411dad06: shr dword ptr [rbp - 0x50], 0xe
    *(uint8_t*)0x7fff001fede3 = t915;
    *(uint8_t*)0x7fff001fede2 = t916;
    *(uint8_t*)0x7fff001fede1 = t917;
    *(uint32_t*)0x7fff001fede0 = t918;

    // 0x1411dad0a: shr dword ptr [rbp - 0x90], 0xe
    *(uint8_t*)0x7fff001feda3 = t919;
    *(uint8_t*)0x7fff001feda2 = t920;
    *(uint8_t*)0x7fff001feda1 = t921;
    *(uint32_t*)0x7fff001feda0 = t922;

    // 0x1411dad1b: add edx, r8d
    *(bytes<0>*)<sym> = t923;

    // 0x1411dad26: and edi, r10d
    *(bytes<0>*)<sym> = t924;

    // 0x1411dad2b: cmp r8d, edi
    *(bytes<0>*)<sym> = t925;

    // 0x1411dad31: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = t926;

    // 0x1411dad3e: add r11d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t927;

    // 0x1411dad45: and r8d, r10d
    *(bytes<0>*)<sym> = t928;

    // 0x1411dad4f: lea r14d, [rdx + rax]
    *(bytes<0>*)<sym> = t929;

    // 0x1411dad53: and r14d, r10d
    *(bytes<0>*)<sym> = t930;

    // 0x1411dad59: cmp edi, r14d
    *(bytes<0>*)<sym> = t931;

    // 0x1411dad60: add r11d, dword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = t932;

    // 0x1411dad67: and r11d, r10d
    *(bytes<0>*)<sym> = t933;

    // 0x1411dad72: cmp r8d, r11d
    *(bytes<0>*)<sym> = t934;

    // 0x1411dad79: add r9d, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t935;

    // 0x1411dad80: add r9d, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t936;

    // 0x1411dad84: add r9d, edx
    *(bytes<0>*)<sym> = t937;

    // 0x1411dad87: add r9d, eax
    *(bytes<0>*)<sym> = t938;

    // 0x1411dad8a: add r9d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t939;

    // 0x1411dad8e: add r9d, dword ptr [rbp - 0x1e0]
    *(bytes<0>*)<sym> = t940;

    // 0x1411dad95: and r9d, edi
    *(bytes<0>*)<sym> = t941;

    // 0x1411dad9a: cmp r14d, r9d
    *(bytes<0>*)<sym> = t942;

    // 0x1411dada3: cmp r11d, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t943;

    // 0x1411dadad: add r13d, r15d
    *(bytes<0>*)<sym> = t944;

    // 0x1411dadb0: add r13d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t945;

    // 0x1411dadb4: add ebx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t946;

    // 0x1411dadb7: add ebx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t947;

    // 0x1411dadba: add ebx, r13d
    *(bytes<0>*)<sym> = t948;

    // 0x1411dadbd: add esi, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t949;

    // 0x1411dadc3: add esi, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t950;

    // 0x1411dadc9: add esi, ebx
    *(bytes<0>*)<sym> = t951;

    // 0x1411dadcb: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t952;

    // 0x1411dadcf: adc esi, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t953;

    // 0x1411dadd5: add esi, r12d
    *(bytes<0>*)<sym> = t954;

    // 0x1411dadd8: add esi, r10d
    *(bytes<0>*)<sym> = t955;

    // 0x1411daddb: add esi, edi
    *(bytes<0>*)<sym> = t956;

    // 0x1411daddd: add esi, edx
    *(bytes<0>*)<sym> = t957;

    // 0x1411dadfa: movzx eax, cl
    *(bytes<0>*)<sym> = t958;
    *(bytes<0>*)<sym> = t959;

    // 0x1411dae57: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18007;

    // 0x1411dae7f: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18061;

    // 0x1411dae8d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t960;
    *(uint8_t*)0x7fff001fedde = t961;
    *(uint8_t*)0x7fff001feddd = t962;
    *(uint8_t*)0x7fff001feddc = t963;
    *(uint8_t*)0x7fff001feddb = t964;
    *(uint8_t*)0x7fff001fedda = t965;
    *(uint8_t*)0x7fff001fedd9 = t966;
    *(uint64_t*)0x7fff001fedd8 = v18091;

    // 0x1411daec8: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t967;
    *(uint8_t*)0x7fff001fed46 = t968;
    *(uint8_t*)0x7fff001fed45 = t969;
    *(uint8_t*)0x7fff001fed44 = t970;
    *(uint8_t*)0x7fff001fed43 = t971;
    *(uint8_t*)0x7fff001fed42 = t972;
    *(uint8_t*)0x7fff001fed41 = t973;
    *(uint64_t*)0x7fff001fed40 = v18150;

    // 0x1411daeff: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t974;
    *(uint8_t*)0x7fff001fed76 = t975;
    *(uint8_t*)0x7fff001fed75 = t976;
    *(uint8_t*)0x7fff001fed74 = t977;
    *(uint8_t*)0x7fff001fed73 = t978;
    *(uint8_t*)0x7fff001fed72 = t979;
    *(uint8_t*)0x7fff001fed71 = t980;
    *(uint64_t*)0x7fff001fed70 = v18209;

    // 0x1411daf43: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t981;
    *(uint8_t*)0x7fff001fedd6 = t982;
    *(uint8_t*)0x7fff001fedd5 = t983;
    *(uint8_t*)0x7fff001fedd4 = t984;
    *(uint8_t*)0x7fff001fedd3 = t985;
    *(uint8_t*)0x7fff001fedd2 = t986;
    *(uint8_t*)0x7fff001fedd1 = t987;
    *(uint64_t*)0x7fff001fedd0 = v18271;

    // 0x1411daf7e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v18326;

    // 0x1411dafba: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18398;

    // 0x1411db011: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v18515;

    // 0x1411db10a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v18819;

    // 0x1411db24f: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v19213;

    // 0x1411db397: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19620;

    // 0x1411dba9f: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x1;
    *(uint32_t*)0x7fff001feda8 = 0x1ff;
```
