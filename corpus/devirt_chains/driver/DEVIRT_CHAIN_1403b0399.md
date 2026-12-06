# Devirtualized pseudocode — chain driver_1403b0399

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b0399` |
| seed | `0x5abe4ac9d0b32461` |
| insns_emulated | `4000` |
| expected_insns | `12115` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1413c7e94` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3629 |
| raw mem_writes | 2554 |
| stmts after lifting | 6183 |
| constant-only writes before fold | 4148 |
| constant-only writes after fold  | 4148 |
| byte-stores coalesced | 237 |
| stmts killed by DCE | 2802 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xd
   rdx = 0x1
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fe9c0
   rip = 0x1413c7e97
```

## CSE common sub-expressions

```
    t1 = (v2807 * v2792)
    t2 = zext<?>(v2815)
    t3 = zext<?>(v2818)
    t4 = zext<?>(v2828)
    t5 = zext<?>(v2831)
    t6 = (v2839 >> 0x1d)
    t7 = zext<?>(v2848)
    t8 = zext<?>(v2851)
    t9 = concat(0x0, (((~(v2868) & ~(v2872)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v2876)
   t11 = zext<?>(v2879)
   t12 = zext<?>(v2890)
   t13 = (v2880 << 0x1d)
   t14 = (v2832 | v2898)
   t15 = (v2912 >> 0x3a)
   t16 = concat(extract<63:8>(v2852), (((~(v2934) & ~(v2938)) == 1) ? 0x1 : 0x0))
   t17 = concat(0x0, ((((~(v2868) & ~(v2872)) == 1) ? 0x1 : 0x0) | (((~(v2934) & ~(v2938)) == 1) ? 0x1 : 0x0)))
   t18 = concat(0x0, (((((~(v2868) & ~(v2872)) == 1) ? 0x1 : 0x0) | (((~(v2934) & ~(v2938)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v2925)))
   t19 = concat(0x0, ((((((~(v2868) & ~(v2872)) == 1) ? 0x1 : 0x0) | (((~(v2934) & ~(v2938)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v2925)) - 0x1))
   t20 = zext<?>(v2967)
   t21 = (v2968 << 0x3a)
   t22 = (v2905 & v2977)
   t23 = (v2979 | v2970)
   t24 = (v3045 - v2986)
   t25 = (v3074 * v3059)
   t26 = (v3081 + v2048)
   t27 = (v3119 * v3104)
   t28 = (v3126 + v2051)
   t29 = zext<?>(v3570)
   t30 = zext<?>(v3579)
   t31 = concat(0x0, (((~(v3596) & ~(v3600)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v3612)
   t33 = zext<?>(v3661)
   t34 = (v3662 << 0x1d)
   t35 = (v3580 | v3666)
   t36 = zext<?>(v3680)
   t37 = concat(extract<63:8>(v3613), ((v3693 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, ((((~(v3596) & ~(v3600)) == 1) ? 0x1 : 0x0) & ((v3693 == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v3613), (((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0))
   t40 = concat(extract<63:8>(v3613), ((((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0) | ((((~(v3596) & ~(v3600)) == 1) ? 0x1 : 0x0) & ((v3693 == 1) ? 0x1 : 0x0))))
   t41 = concat(extract<63:8>(v3613), (((((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0) | ((((~(v3596) & ~(v3600)) == 1) ? 0x1 : 0x0) & ((v3693 == 1) ? 0x1 : 0x0))) + extract<7:0>(v2925)))
   t42 = zext<?>(v3730)
   t43 = (v3731 << 0x3a)
   t44 = (v3673 & v2977)
   t45 = (v3740 | v3733)
   t46 = (v4058 - v3787)
   t47 = (v4076 - v3787)
   t48 = (v3787 + v4068)
   t49 = (v4078 - v4068)
   t50 = (v5154 * v3279)
   t51 = zext<?>(v5195)
   t52 = zext<?>(v5198)
   t53 = zext<?>(v5206)
   t54 = zext<?>(v5209)
   t55 = (v5217 >> 0x1c)
   t56 = zext<?>(v5226)
   t57 = zext<?>(v5229)
   t58 = zext<?>(v5245)
   t59 = (v5246 << 0x1c)
   t60 = (v5210 | v5275)
   t61 = zext<?>(v5289)
   t62 = (v5297 >> 0x38)
   t63 = concat(extract<63:8>(v5299), (extract<7:0>(v5299) + zext<?>(v5308)))
   t64 = zext<?>(v5323)
   t65 = (v5324 << 0x38)
   t66 = (v5282 & v5333)
   t67 = (v5335 | v5326)
   t68 = (v5342 - v5105)
   t69 = (v4144 - v5342)
   t70 = (v13852 + v5765)
   t71 = (v13939 ^ v13935)
   t72 = (v13941 * v13935)
   t73 = (v13952 >> 0x3c)
   t74 = (v13961 >> 0x20)
   t75 = (v13963 >> (zext<64>(extract<7:0>(v13954)) & 0x3f))
   t76 = (v13979 ^ v13977)
   t77 = (v13983 * v13977)
   t78 = (v13994 >> 0x3c)
   t79 = (v14003 >> 0x20)
   t80 = (v14005 >> (zext<64>(extract<7:0>(v13996)) & 0x3f))
   t81 = (v13970 ^ v13948)
   t82 = (v14019 * v13935)
   t83 = (v14012 ^ v13990)
   t84 = (v14030 * v13977)
   t85 = (v14037 ^ v14026)
   t86 = (v14068 ^ v14061)
   t87 = concat(0x2baf23b360436a, ((v14075 == 1) ? 0x1 : 0x0))
   t88 = (v14096 ^ v14094)
   t89 = (v14098 * v14094)
   t90 = (v14109 >> 0x3c)
   t91 = (v14118 >> 0x20)
   t92 = (v14120 >> (zext<64>(extract<7:0>(v14111)) & 0x3f))
   t93 = (v14127 ^ v14105)
   t94 = (v14134 * v14094)
   t95 = (v14141 ^ v14026)
   t96 = (v14152 ^ v14145)
   t97 = concat(0x0, ((v14166 == 1) ? 0x1 : 0x0))
   t98 = (v14196 ^ v14194)
   t99 = (v14200 * v14194)
  t100 = (v14211 >> 0x3c)
  t101 = (v14220 >> 0x20)
  t102 = (v14222 >> (zext<64>(extract<7:0>(v14213)) & 0x3f))
  t103 = (v14229 ^ v14207)
  t104 = (v14236 * v14194)
  t105 = zext<?>(v14247)
  t106 = concat(extract<63:8>(v14248), (((v14166 == 1) ? 0x1 : 0x0) & ((v14075 == 1) ? 0x1 : 0x0)))
  t107 = (v14243 ^ v14026)
  t108 = (v14264 ^ v14257)
  t109 = concat(0x0, ((v14278 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v14293)
  t111 = (v14198 ^ v14303)
  t112 = (v14305 * v14303)
  t113 = (v14316 >> 0x3c)
  t114 = (v14325 >> 0x20)
  t115 = (v14327 >> (zext<64>(extract<7:0>(v14318)) & 0x3f))
  t116 = (v14334 ^ v14312)
  t117 = (v14345 * v14303)
  t118 = (v14352 ^ v14026)
  t119 = (v14374 - v14057)
  t120 = (v14384 + v14376)
  t121 = zext<?>(v14395)
  t122 = zext<?>(v14398)
  t123 = (v14386 * v14399)
  t124 = (v14417 + v14057)
  t125 = (v14451 - v14421)
  t126 = (v14461 + v14421)
  t127 = (v14495 - v14476)
  t128 = -(v14516)
  t129 = (v14526 >> 0x38)
  t130 = (v14535 >> 0x1c)
  t131 = zext<?>(v14544)
  t132 = zext<?>(v14549)
  t133 = zext<?>(v14566)
  t134 = zext<?>(v14569)
  t135 = zext<?>(v14577)
  t136 = zext<?>(v14580)
  t137 = zext<?>(v14613)
  t138 = zext<?>(v14624)
  t139 = concat(extract<63:8>(v14550), 0x0)
  t140 = zext<?>(v14642)
  t141 = zext<?>(v14651)
  t142 = zext<?>(v14682)
  t143 = concat(0x0, (((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v14707)
  t145 = zext<?>(v14710)
  t146 = zext<?>(v14718)
  t147 = concat(extract<63:8>(v14719), (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0)))
  t149 = concat(0xfffff, (0xff + extract<7:0>(v14528)))
  t150 = concat(0xfffff, ((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))))
  t151 = (v14614 << 0x1c)
  t152 = (v14581 | v14769)
  t153 = concat(0x0, extract<7:0>(v14528))
  t154 = zext<?>(v14792)
  t155 = (v14793 << 0x38)
  t156 = (v14776 & v14802)
  t157 = (v14804 | v14795)
  t158 = (v14829 ^ v14827)
  t159 = (v14831 * v14827)
  t160 = (v14842 >> 0x3c)
  t161 = (v14851 >> 0x20)
  t162 = (v14853 >> (zext<64>(extract<7:0>(v14844)) & 0x3f))
  t163 = (v14860 ^ v14838)
  t164 = (v14890 * v14827)
  t165 = (v14903 ^ v14901)
  t166 = (v14905 * v14901)
  t167 = (v14916 >> 0x3c)
  t168 = (v14925 >> 0x20)
  t169 = (v14927 >> (zext<64>(extract<7:0>(v14918)) & 0x3f))
  t170 = (v14934 ^ v14912)
  t171 = (v14941 * v14901)
  t172 = (v14948 ^ v14897)
  t173 = (v14961 ^ v14959)
  t174 = (v14963 * v14959)
  t175 = (v14974 >> 0x3c)
  t176 = (v14983 >> 0x20)
  t177 = (v14985 >> (zext<64>(extract<7:0>(v14976)) & 0x3f))
  t178 = (v14999 ^ v14952)
  t179 = (v14992 ^ v14970)
  t180 = (v15008 * v14959)
  t181 = (v15015 ^ v14897)
  t182 = (v14811 ^ v15026)
  t183 = (v15028 * v15026)
  t184 = (v15039 >> 0x3c)
  t185 = (v15048 >> 0x20)
  t186 = (v15050 >> (zext<64>(extract<7:0>(v15041)) & 0x3f))
  t187 = (v15064 ^ v15019)
  t188 = (v15066 | v15001)
  t189 = (v15057 ^ v15035)
  t190 = (v15080 * v15026)
  t191 = (v15087 ^ v14897)
  t192 = (v15098 ^ v15091)
  t193 = concat(0xfffff, (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7))
  t194 = (v15114 + v3292)
  t195 = (v15116 >> 0x3f)
  t196 = zext<?>(v15131)
  t197 = concat(extract<63:8>(v15132), (extract<7:0>(v15124) & (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)))
  t198 = concat(extract<63:8>(v15132), ((extract<7:0>(v15124) & (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)) ^ (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)))
  t199 = (v15100 | v15073)
  t200 = concat(extract<63:8>(v14970), ((v15153 == 0) ? 0x1 : 0x0))
  t201 = (v15161 ^ v15157)
  t202 = (v15163 * v15157)
  t203 = (v15174 >> 0x3c)
  t204 = (v15183 >> 0x20)
  t205 = (v15185 >> (zext<64>(extract<7:0>(v15176)) & 0x3f))
  t206 = (v15201 ^ v15199)
  t207 = (v15203 * v15199)
  t208 = (v15214 >> 0x3c)
  t209 = (v15223 >> 0x20)
  t210 = (v15225 >> (zext<64>(extract<7:0>(v15216)) & 0x3f))
  t211 = (v15192 ^ v15170)
  t212 = (v15239 * v15157)
  t213 = (v15232 ^ v15210)
  t214 = (v15250 * v15199)
  t215 = concat(extract<63:8>(v15132), ~(((extract<7:0>(v15124) & (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)) ^ (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7))))
  t216 = concat(extract<63:8>(v14970), (((v15153 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v15124) & (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)) ^ (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)))))
  t217 = concat(extract<63:8>(v15124), (extract<7:0>(v15124) & (((v15153 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v15124) & (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)) ^ (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7))))))
  t218 = concat(extract<63:8>(v15124), ((extract<7:0>(v15124) & (((v15153 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v15124) & (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)) ^ (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7))))) ^ (((v15153 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v15124) & (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)) ^ (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7))))))
  t219 = zext<?>(v15285)
  t220 = zext<?>(v15295)
  t221 = (v15314 * v15296)
  t222 = (v15246 ^ v15257)
  t223 = (v15327 ^ v15320)
  t224 = (v15353 ^ v15351)
  t225 = (v15355 * v15351)
  t226 = (v15366 >> 0x3c)
  t227 = (v15375 >> 0x20)
  t228 = (v15377 >> (zext<64>(extract<7:0>(v15368)) & 0x3f))
  t229 = (v15384 ^ v15362)
  t230 = (v15391 * v15351)
  t231 = (v15398 ^ v15257)
  t232 = (v15409 ^ v15402)
  t233 = (v15435 ^ v15433)
  t234 = (v15437 * v15433)
  t235 = (v15448 >> 0x3c)
  t236 = (v15457 >> 0x20)
  t237 = (v15459 >> (zext<64>(extract<7:0>(v15450)) & 0x3f))
  t238 = (v15466 ^ v15444)
  t239 = (v15473 * v15433)
  t240 = (v15480 ^ v15257)
  t241 = (v15491 ^ v15484)
  t242 = concat(0x3295d33a2274a5, ((v15498 == 1) ? 0x1 : 0x0))
  t243 = (v15159 ^ v15517)
  t244 = (v15519 * v15517)
  t245 = (v15530 >> 0x3c)
  t246 = (v15539 >> 0x20)
  t247 = (v15541 >> (zext<64>(extract<7:0>(v15532)) & 0x3f))
  t248 = (v15548 ^ v15526)
  t249 = (v15555 * v15517)
  t250 = (v15562 ^ v15257)
  t251 = (v15584 - v14421)
  t252 = (v15586 - v15594)
  t253 = (v15596 - v15316)
  t254 = (v15614 + v15604)
  t255 = (v15895 - v14421)
  t256 = (v15897 - v15594)
  t257 = concat(0x0, ((v15416 == 1) ? 0x1 : 0x0))
  t258 = concat(0x0, (((v15416 == 1) ? 0x1 : 0x0) & ((v15334 == 1) ? 0x1 : 0x0)))
  t259 = concat(0x0, ((((v15416 == 1) ? 0x1 : 0x0) & ((v15334 == 1) ? 0x1 : 0x0)) & ((v15498 == 1) ? 0x1 : 0x0)))
  t260 = zext<?>(v15930)
  t261 = zext<?>(v15935)
  t262 = (v15616 * v15936)
  t263 = (v15905 - v15612)
  t264 = (v15966 - v15943)
  t265 = (v15984 + v15974)
  t266 = (v16000 + v3149)
  t267 = (v16002 + v15612)
  t268 = (v16010 + v15943)
  t269 = (v16018 + v16044)
  t270 = (v16080 - v16073)
  t271 = (v16090 + v16082)
  t272 = (v16110 | v16112)
  t273 = (v16121 | v15947)
  t274 = (v16138 | v16145)
  t275 = (v16147 | v16048)
  t276 = (v16154 | v16161)
  t277 = (v16092 * v16163)
  t278 = (v16102 + v16170)
  t279 = (v16206 * v16219)
  t280 = (v16225 * v16227)
  t281 = (v16229 + v4478)
  t282 = (v16221 * v16241)
  t283 = (v16249 + v16243)
  t284 = (v16253 + v16243)
  t285 = (v16257 * v16161)
  t286 = (v16233 + v16273)
  t287 = (v16265 - v16273)
  t288 = (v16293 | v16125)
  t289 = (v16285 * v16308)
  t290 = (v16315 + v16277)
  t291 = (v16351 * v16353)
  t292 = (v16355 * v16359)
  t293 = (v16367 * v16353)
  t294 = (v16361 * v16391)
  t295 = (v16397 * v16353)
  t296 = (v16353 * v16391)
  t297 = (v16399 + v16363)
  t298 = (v16403 + v16363)
  t299 = (v16393 + v16378)
  t300 = (v16407 * v16161)
  t301 = (v16423 + v16431)
  t302 = (v16415 - v16431)
  t303 = (v16443 * v16319)
  t304 = (v16451 + v16435)
  t305 = (v16474 | v15329)
  t306 = (v16485 * v3059)
  t307 = (v16502 * v16174)
  t308 = (v16504 + v16487)
  t309 = (v16476 | v15493)
  t310 = concat(extract<63:8>(v16508), ((v16532 == 0) ? 0x1 : 0x0))
  t311 = (v16536 | v14070)
  t312 = concat(extract<63:8>(v16174), 0x0)
  t313 = (v16538 | v14273)
  t314 = concat(0x0, ((v16566 == 0) ? 0x1 : 0x0))
  t315 = zext<?>(v16583)
  t316 = zext<?>(v16591)
  t317 = zext<?>(v16600)
  t318 = zext<?>(v16603)
  t319 = concat(extract<63:8>(v16611), (v15284 ^ 0x1))
  t320 = zext<?>(v16628)
  t321 = zext<?>(v16631)
  t322 = zext<?>(v16639)
  t323 = (v16651 * v16640)
  t324 = (v16655 + v16649)
  t325 = zext<?>(v16721)
  t326 = concat(extract<63:8>(v16722), (((v14278 == 1) ? 0x1 : 0x0) & ((v14075 == 1) ? 0x1 : 0x0)))
  t327 = zext<?>(v16732)
  t328 = zext<?>(v16737)
  t329 = (v16738 | v16765)
  t330 = concat(0x0, ((v15498 == 1) ? 0x1 : 0x0))
  t331 = concat(0x0, (((v15498 == 1) ? 0x1 : 0x0) & ((v15416 == 1) ? 0x1 : 0x0)))
  t332 = concat(0x0, ((((v15498 == 1) ? 0x1 : 0x0) & ((v15416 == 1) ? 0x1 : 0x0)) & ((v15334 == 1) ? 0x1 : 0x0)))
  t333 = zext<?>(v17046)
  t334 = zext<?>(v17051)
  t335 = (v17187 | v17059)
  t336 = (v17242 * v16163)
  t337 = (v17244 + v16374)
  t338 = (v17506 | v15947)
  t339 = (v20416 * v20418)
  t340 = (v20426 * v20424)
  t341 = (v20428 + v5161)
  t342 = (v20420 * v20440)
  t343 = (v20446 * v20418)
  t344 = (v20418 * v20424)
  t345 = (v20448 + v20442)
  t346 = (v20452 + v20442)
  t347 = (v20456 * v20474)
  t348 = (v20432 + v20476)
  t349 = (v20472 - v20476)
  t350 = (v20488 * v20496)
  t351 = (v20498 + v20480)
  t352 = (v20523 * v20525)
  t353 = (v20531 * v20525)
  t354 = (v20539 * v20537)
  t355 = (v20541 + v20527)
  t356 = (v20533 * v20521)
  t357 = (v20557 * v20525)
  t358 = (v20563 + v20559)
  t359 = (v20573 * v20537)
  t360 = (v20565 + v20553)
  t361 = (v20575 + v20553)
  t362 = (v20579 * v20474)
  t363 = (v20545 + v20595)
  t364 = (v20587 - v20595)
  t365 = (v20607 * v20496)
  t366 = (v20615 + v20599)
  t367 = (v20638 * v20640)
  t368 = (v20648 * v20646)
  t369 = (v20650 + v2809)
  t370 = (v20642 * v20662)
  t371 = (v20668 * v20640)
  t372 = (v20674 + v20670)
  t373 = (v20684 * v20646)
  t374 = (v20676 + v20664)
  t375 = (v20686 + v20664)
  t376 = (v20690 * v20474)
  t377 = (v20654 + v20706)
  t378 = (v20698 - v20706)
  t379 = (v20718 * v20496)
  t380 = (v20726 + v20710)
  t381 = (v20751 * v20753)
  t382 = (v20759 * v20753)
  t383 = (v20767 * v20765)
  t384 = (v20769 + v20755)
  t385 = (v20761 * v20749)
  t386 = (v20785 * v20753)
  t387 = (v20753 * v20765)
  t388 = (v20787 + v20781)
  t389 = (v20791 + v20781)
  t390 = (v20795 * v20474)
  t391 = (v20773 + v20811)
  t392 = (v20803 - v20811)
  t393 = (v20823 * v20496)
  t394 = (v20831 + v20815)
  t395 = (v20856 * v20854)
  t396 = (v20862 * v20866)
  t397 = (v20868 + v16487)
  t398 = (v20864 * v20880)
  t399 = (v20886 * v20854)
  t400 = (v20854 * v20866)
  t401 = (v20888 + v20882)
  t402 = (v20892 + v20882)
  t403 = (v20896 * v20474)
  t404 = (v20872 + v20912)
  t405 = (v20904 - v20912)
  t406 = (v20924 * v20496)
  t407 = (v20932 + v20916)
  t408 = extract<63:56>(v2048)
  t409 = extract<55:48>(v2048)
  t410 = extract<47:40>(v2048)
  t411 = extract<39:32>(v2048)
  t412 = extract<31:24>(v2048)
  t413 = extract<23:16>(v2048)
  t414 = extract<15:8>(v2048)
  t415 = extract<63:56>(v2050)
  t416 = extract<55:48>(v2050)
  t417 = extract<47:40>(v2050)
  t418 = extract<39:32>(v2050)
  t419 = extract<31:24>(v2050)
  t420 = extract<23:16>(v2050)
  t421 = extract<15:8>(v2050)
  t422 = extract<63:56>(v2054)
  t423 = extract<55:48>(v2054)
  t424 = extract<47:40>(v2054)
  t425 = extract<39:32>(v2054)
  t426 = extract<31:24>(v2054)
  t427 = extract<23:16>(v2054)
  t428 = extract<15:8>(v2054)
  t429 = extract<63:56>(v2058)
  t430 = extract<55:48>(v2058)
  t431 = extract<47:40>(v2058)
  t432 = extract<39:32>(v2058)
  t433 = extract<31:24>(v2058)
  t434 = extract<23:16>(v2058)
  t435 = extract<15:8>(v2058)
  t436 = extract<63:56>(v2056)
  t437 = extract<55:48>(v2056)
  t438 = extract<47:40>(v2056)
  t439 = extract<39:32>(v2056)
  t440 = extract<31:24>(v2056)
  t441 = extract<23:16>(v2056)
  t442 = extract<15:8>(v2056)
  t443 = extract<63:56>(v2051)
  t444 = extract<55:48>(v2051)
  t445 = extract<47:40>(v2051)
  t446 = extract<39:32>(v2051)
  t447 = extract<31:24>(v2051)
  t448 = extract<23:16>(v2051)
  t449 = extract<15:8>(v2051)
  t450 = extract<63:56>(v2053)
  t451 = extract<55:48>(v2053)
  t452 = extract<47:40>(v2053)
  t453 = extract<39:32>(v2053)
  t454 = extract<31:24>(v2053)
  t455 = extract<23:16>(v2053)
  t456 = extract<15:8>(v2053)
  t457 = extract<63:56>(v2055)
  t458 = extract<55:48>(v2055)
  t459 = extract<47:40>(v2055)
  t460 = extract<39:32>(v2055)
  t461 = extract<31:24>(v2055)
  t462 = extract<23:16>(v2055)
  t463 = extract<15:8>(v2055)
  t464 = extract<63:56>(v2057)
  t465 = extract<55:48>(v2057)
  t466 = extract<47:40>(v2057)
  t467 = extract<39:32>(v2057)
  t468 = extract<31:24>(v2057)
  t469 = extract<23:16>(v2057)
  t470 = extract<15:8>(v2057)
  t471 = extract<63:56>(v2403)
  t472 = extract<55:48>(v2403)
  t473 = extract<47:40>(v2403)
  t474 = extract<39:32>(v2403)
  t475 = extract<31:24>(v2403)
  t476 = extract<23:16>(v2403)
  t477 = extract<15:8>(v2403)
  t478 = extract<63:56>(v2059)
  t479 = extract<55:48>(v2059)
  t480 = extract<47:40>(v2059)
  t481 = extract<39:32>(v2059)
  t482 = extract<31:24>(v2059)
  t483 = extract<23:16>(v2059)
  t484 = extract<15:8>(v2059)
  t485 = extract<63:56>(v2049)
  t486 = extract<55:48>(v2049)
  t487 = extract<47:40>(v2049)
  t488 = extract<39:32>(v2049)
  t489 = extract<31:24>(v2049)
  t490 = extract<23:16>(v2049)
  t491 = extract<15:8>(v2049)
  t492 = extract<63:56>(v2792)
  t493 = extract<55:48>(v2792)
  t494 = extract<47:40>(v2792)
  t495 = extract<39:32>(v2792)
  t496 = extract<31:24>(v2792)
  t497 = extract<23:16>(v2792)
  t498 = extract<15:8>(v2792)
  t499 = extract<31:0>(v2809)
  t500 = (v2815 & 0x1fffffff)
  t501 = extract<31:0>((v2809 + v2826))
  t502 = (v2828 & 0x1fffffff)
  t503 = extract<31:0>(v2841)
  t504 = (v2848 & 0x1fffffff)
  t505 = (v2818 - v2831)
  t506 = extract<31:0>((v2841 + v2813))
  t507 = (v2876 + extract<31:0>(v2874))
  t508 = (v2879 & 0x1fffffff)
  t509 = extract<63:56>(v2809)
  t510 = extract<55:48>(v2809)
  t511 = extract<47:40>(v2809)
  t512 = extract<39:32>(v2809)
  t513 = extract<31:24>(v2809)
  t514 = extract<23:16>(v2809)
  t515 = extract<15:8>(v2809)
  t516 = (v2851 - v2890)
  t517 = ((((((~(v2868) & ~(v2872)) == 1) ? 0x1 : 0x0) | (((~(v2934) & ~(v2938)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v2925)) - 0x1)
  t518 = zext<?>(v2966)
  t519 = extract<63:56>(v3059)
  t520 = extract<55:48>(v3059)
  t521 = extract<47:40>(v3059)
  t522 = extract<39:32>(v3059)
  t523 = extract<31:24>(v3059)
  t524 = extract<23:16>(v3059)
  t525 = extract<15:8>(v3059)
  t526 = extract<63:56>(v3085)
  t527 = extract<55:48>(v3085)
  t528 = extract<47:40>(v3085)
  t529 = extract<39:32>(v3085)
  t530 = extract<31:24>(v3085)
  t531 = extract<23:16>(v3085)
  t532 = extract<15:8>(v3085)
  t533 = extract<63:56>(v3104)
  t534 = extract<55:48>(v3104)
  t535 = extract<47:40>(v3104)
  t536 = extract<39:32>(v3104)
  t537 = extract<31:24>(v3104)
  t538 = extract<23:16>(v3104)
  t539 = extract<15:8>(v3104)
  t540 = extract<63:56>(v3130)
  t541 = extract<55:48>(v3130)
  t542 = extract<47:40>(v3130)
  t543 = extract<39:32>(v3130)
  t544 = extract<31:24>(v3130)
  t545 = extract<23:16>(v3130)
  t546 = extract<15:8>(v3130)
  t547 = extract<63:56>(v3162)
  t548 = extract<55:48>(v3162)
  t549 = extract<47:40>(v3162)
  t550 = extract<39:32>(v3162)
  t551 = extract<31:24>(v3162)
  t552 = extract<23:16>(v3162)
  t553 = extract<15:8>(v3162)
  t554 = extract<63:56>(v3214)
  t555 = extract<55:48>(v3214)
  t556 = extract<47:40>(v3214)
  t557 = extract<39:32>(v3214)
  t558 = extract<31:24>(v3214)
  t559 = extract<23:16>(v3214)
  t560 = extract<15:8>(v3214)
  t561 = extract<63:56>(v3279)
  t562 = extract<55:48>(v3279)
  t563 = extract<47:40>(v3279)
  t564 = extract<39:32>(v3279)
  t565 = extract<31:24>(v3279)
  t566 = extract<23:16>(v3279)
  t567 = extract<15:8>(v3279)
  t568 = extract<63:56>(v3292)
  t569 = extract<55:48>(v3292)
  t570 = extract<47:40>(v3292)
  t571 = extract<39:32>(v3292)
  t572 = extract<31:24>(v3292)
  t573 = extract<23:16>(v3292)
  t574 = extract<15:8>(v3292)
  t575 = extract<63:56>(v3305)
  t576 = extract<55:48>(v3305)
  t577 = extract<47:40>(v3305)
  t578 = extract<39:32>(v3305)
  t579 = extract<31:24>(v3305)
  t580 = extract<23:16>(v3305)
  t581 = extract<15:8>(v3305)
  t582 = extract<63:56>(v3344)
  t583 = extract<55:48>(v3344)
  t584 = extract<47:40>(v3344)
  t585 = extract<39:32>(v3344)
  t586 = extract<31:24>(v3344)
  t587 = extract<23:16>(v3344)
  t588 = extract<15:8>(v3344)
  t589 = (0xfffffff8 + extract<31:0>(v2809))
  t590 = (v3570 & 0x1fffffff)
  t591 = (0x1ffffff8 - v3579)
  t592 = (extract<31:0>(v2841) + extract<31:0>(v3602))
  t593 = extract<31:0>((v3613 + v3654))
  t594 = (v3661 & 0x1fffffff)
  t595 = (v3612 & 0x1fffffff)
  t596 = (0x3f - v3680)
  t597 = (((((~(v3706) & ~(v3710)) == 1) ? 0x1 : 0x0) | ((((~(v3596) & ~(v3600)) == 1) ? 0x1 : 0x0) & ((v3693 == 1) ? 0x1 : 0x0))) + extract<7:0>(v2925))
  t598 = zext<?>(v3729)
  t599 = extract<63:56>(v5161)
  t600 = extract<55:48>(v5161)
  t601 = extract<47:40>(v5161)
  t602 = extract<39:32>(v5161)
  t603 = extract<31:24>(v5161)
  t604 = extract<23:16>(v5161)
  t605 = extract<15:8>(v5161)
  t606 = extract<31:0>(v5193)
  t607 = (v5195 & 0xfffffff)
  t608 = extract<31:0>((0x4 + v5193))
  t609 = (v5206 & 0xfffffff)
  t610 = extract<31:0>(v5219)
  t611 = (v5226 & 0xfffffff)
  t612 = (v5209 - v5198)
  t613 = (extract<31:0>(v5219) + zext<?>(v5239))
  t614 = (v5245 & 0xfffffff)
  t615 = (v5289 - v5229)
  t616 = (extract<7:0>(v5299) + zext<?>(v5308))
  t617 = zext<?>(v5322)
  t618 = extract<63:56>((v4144 - v5342))
  t619 = extract<55:48>((v4144 - v5342))
  t620 = extract<47:40>((v4144 - v5342))
  t621 = extract<39:32>((v4144 - v5342))
  t622 = extract<31:24>((v4144 - v5342))
  t623 = extract<23:16>((v4144 - v5342))
  t624 = extract<15:8>((v4144 - v5342))
  t625 = extract<63:56>(v5765)
  t626 = extract<55:48>(v5765)
  t627 = extract<47:40>(v5765)
  t628 = extract<39:32>(v5765)
  t629 = extract<31:24>(v5765)
  t630 = extract<23:16>(v5765)
  t631 = extract<15:8>(v5765)
  t632 = extract<63:56>(v7717)
  t633 = extract<55:48>(v7717)
  t634 = extract<47:40>(v7717)
  t635 = extract<39:32>(v7717)
  t636 = extract<31:24>(v7717)
  t637 = extract<23:16>(v7717)
  t638 = extract<15:8>(v7717)
  t639 = extract<63:56>(v14070)
  t640 = extract<55:48>(v14070)
  t641 = extract<47:40>(v14070)
  t642 = extract<39:32>(v14070)
  t643 = extract<31:24>(v14070)
  t644 = extract<23:16>(v14070)
  t645 = extract<15:8>(v14070)
  t646 = ((v14075 == 1) ? 0x1 : 0x0)
  t647 = extract<63:56>(v14161)
  t648 = extract<55:48>(v14161)
  t649 = extract<47:40>(v14161)
  t650 = extract<39:32>(v14161)
  t651 = extract<31:24>(v14161)
  t652 = extract<23:16>(v14161)
  t653 = extract<15:8>(v14161)
  t654 = extract<31:0>(v14181)
  t655 = extract<63:56>(v14273)
  t656 = extract<55:48>(v14273)
  t657 = extract<47:40>(v14273)
  t658 = extract<39:32>(v14273)
  t659 = extract<31:24>(v14273)
  t660 = extract<23:16>(v14273)
  t661 = extract<15:8>(v14273)
  t662 = extract<31:0>(v14291)
  t663 = ((v14278 == 1) ? 0x1 : 0x0)
  t664 = extract<63:56>(v14356)
  t665 = extract<55:48>(v14356)
  t666 = extract<47:40>(v14356)
  t667 = extract<39:32>(v14356)
  t668 = extract<31:24>(v14356)
  t669 = extract<23:16>(v14356)
  t670 = extract<15:8>(v14356)
  t671 = (((v14166 == 1) ? 0x1 : 0x0) & ((v14075 == 1) ? 0x1 : 0x0))
  t672 = zext<?>(v14394)
  t673 = (v14395 & v14293)
  t674 = extract<63:56>(v14399)
  t675 = extract<55:48>(v14399)
  t676 = extract<47:40>(v14399)
  t677 = extract<39:32>(v14399)
  t678 = extract<31:24>(v14398)
  t679 = extract<23:16>(v14398)
  t680 = extract<15:8>(v14398)
  t681 = extract<63:56>(v14461)
  t682 = extract<55:48>(v14461)
  t683 = extract<47:40>(v14461)
  t684 = extract<39:32>(v14461)
  t685 = extract<31:24>(v14461)
  t686 = extract<23:16>(v14461)
  t687 = extract<15:8>(v14461)
  t688 = extract<63:56>(v14476)
  t689 = extract<55:48>(v14476)
  t690 = extract<47:40>(v14476)
  t691 = extract<39:32>(v14476)
  t692 = extract<31:24>(v14476)
  t693 = extract<23:16>(v14476)
  t694 = extract<15:8>(v14476)
  t695 = extract<63:56>(v14497)
  t696 = extract<55:48>(v14497)
  t697 = extract<47:40>(v14497)
  t698 = extract<39:32>(v14497)
  t699 = extract<31:24>(v14497)
  t700 = extract<23:16>(v14497)
  t701 = extract<15:8>(v14497)
  t702 = extract<31:0>(v14537)
  t703 = (v14544 & 0xfffffff)
  t704 = extract<31:0>(v14518)
  t705 = (v14566 & 0xfffffff)
  t706 = (v14577 & 0xfffffff)
  t707 = (v14613 & 0xfffffff)
  t708 = (v14642 - 0x1)
  t709 = (v14651 & 0xfffffff)
  t710 = (v14580 - v14682)
  t711 = extract<31:0>((v14705 + v14614))
  t712 = (v14707 - 0x1)
  t713 = (v14710 & 0xfffffff)
  t714 = (v14624 - v14718)
  t715 = extract<7:0>(v14528)
  t716 = zext<?>(v14791)
  t717 = extract<31:0>(v15124)
  t718 = ((extract<7:0>(v15124) & (((v15153 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v15124) & (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)) ^ (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7))))) ^ (((v15153 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v15124) & (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)) ^ (((0xff + extract<7:0>(v14528)) + ((((~(v14699) & ~(v14703)) == 1) ? 0x1 : 0x0) | (((~(v14728) & ~(v14732)) == 1) ? 0x1 : 0x0))) >> 0x7)))))
  t719 = zext<?>(v15284)
  t720 = extract<31:24>(v15285)
  t721 = extract<23:16>(v15285)
  t722 = extract<15:8>(v15285)
  t723 = (v15285 & 0x1)
  t724 = extract<63:56>(v15296)
  t725 = extract<55:48>(v15296)
  t726 = extract<47:40>(v15296)
  t727 = extract<39:32>(v15296)
  t728 = extract<31:24>(v15295)
  t729 = extract<23:16>(v15295)
  t730 = extract<15:8>(v15295)
  t731 = extract<63:56>(v15329)
  t732 = extract<55:48>(v15329)
  t733 = extract<47:40>(v15329)
  t734 = extract<39:32>(v15329)
  t735 = extract<31:24>(v15329)
  t736 = extract<23:16>(v15329)
  t737 = extract<15:8>(v15329)
  t738 = extract<63:56>(v15411)
  t739 = extract<55:48>(v15411)
  t740 = extract<47:40>(v15411)
  t741 = extract<39:32>(v15411)
  t742 = extract<31:24>(v15411)
  t743 = extract<23:16>(v15411)
  t744 = extract<15:8>(v15411)
  t745 = extract<63:56>(v15493)
  t746 = extract<55:48>(v15493)
  t747 = extract<47:40>(v15493)
  t748 = extract<39:32>(v15493)
  t749 = extract<31:24>(v15493)
  t750 = extract<23:16>(v15493)
  t751 = extract<15:8>(v15493)
  t752 = ((v15498 == 1) ? 0x1 : 0x0)
  t753 = extract<63:56>(v15566)
  t754 = extract<55:48>(v15566)
  t755 = extract<47:40>(v15566)
  t756 = extract<39:32>(v15566)
  t757 = extract<31:24>(v15566)
  t758 = extract<23:16>(v15566)
  t759 = extract<15:8>(v15566)
  t760 = ((((v15416 == 1) ? 0x1 : 0x0) & ((v15334 == 1) ? 0x1 : 0x0)) & ((v15498 == 1) ? 0x1 : 0x0))
  t761 = zext<?>(v15929)
  t762 = (v15930 & 0x1)
  t763 = extract<63:56>(v16050)
  t764 = extract<55:48>(v16050)
  t765 = extract<47:40>(v16050)
  t766 = extract<39:32>(v16050)
  t767 = extract<31:24>(v16050)
  t768 = extract<23:16>(v16050)
  t769 = extract<15:8>(v16050)
  t770 = extract<63:56>(v15947)
  t771 = extract<55:48>(v15947)
  t772 = extract<47:40>(v15947)
  t773 = extract<39:32>(v15947)
  t774 = extract<31:24>(v15935)
  t775 = extract<23:16>(v15935)
  t776 = extract<15:8>(v15935)
  t777 = extract<63:56>(v16163)
  t778 = extract<55:48>(v16163)
  t779 = extract<47:40>(v16163)
  t780 = extract<39:32>(v16163)
  t781 = extract<31:24>(v16163)
  t782 = extract<23:16>(v16163)
  t783 = extract<15:8>(v16163)
  t784 = extract<63:56>(v16187)
  t785 = extract<55:48>(v16187)
  t786 = extract<47:40>(v16187)
  t787 = extract<39:32>(v16187)
  t788 = extract<31:24>(v16187)
  t789 = extract<23:16>(v16187)
  t790 = extract<15:8>(v16187)
  t791 = extract<63:56>(v16123)
  t792 = extract<55:48>(v16123)
  t793 = extract<47:40>(v16123)
  t794 = extract<39:32>(v16123)
  t795 = extract<31:24>(v16123)
  t796 = extract<23:16>(v16123)
  t797 = extract<15:8>(v16123)
  t798 = extract<63:56>(v16308)
  t799 = extract<55:48>(v16308)
  t800 = extract<47:40>(v16308)
  t801 = extract<39:32>(v16308)
  t802 = extract<31:24>(v16308)
  t803 = extract<23:16>(v16308)
  t804 = extract<15:8>(v16308)
  t805 = extract<63:56>(v16332)
  t806 = extract<55:48>(v16332)
  t807 = extract<47:40>(v16332)
  t808 = extract<39:32>(v16332)
  t809 = extract<31:24>(v16332)
  t810 = extract<23:16>(v16332)
  t811 = extract<15:8>(v16332)
  t812 = extract<63:56>(v16374)
  t813 = extract<55:48>(v16374)
  t814 = extract<47:40>(v16374)
  t815 = extract<39:32>(v16374)
  t816 = extract<31:24>(v16374)
  t817 = extract<23:16>(v16374)
  t818 = extract<15:8>(v16374)
  t819 = extract<63:56>(v16455)
  t820 = extract<55:48>(v16455)
  t821 = extract<47:40>(v16455)
  t822 = extract<39:32>(v16455)
  t823 = extract<31:24>(v16455)
  t824 = extract<23:16>(v16455)
  t825 = extract<15:8>(v16455)
  t826 = extract<63:56>(v16487)
  t827 = extract<55:48>(v16487)
  t828 = extract<47:40>(v16487)
  t829 = extract<39:32>(v16487)
  t830 = extract<31:24>(v16487)
  t831 = extract<23:16>(v16487)
  t832 = extract<15:8>(v16487)
  t833 = extract<63:56>(v16508)
  t834 = extract<55:48>(v16508)
  t835 = extract<47:40>(v16508)
  t836 = extract<39:32>(v16508)
  t837 = extract<31:24>(v16508)
  t838 = extract<23:16>(v16508)
  t839 = extract<15:8>(v16508)
  t840 = (0x1 & extract<31:0>(v16568))
  t841 = (v16583 | 0x1)
  t842 = ((v16532 == 0) ? 0x1 : 0x0)
  t843 = zext<?>(v16599)
  t844 = (v16600 & v16591)
  t845 = (v15284 ^ 0x1)
  t846 = zext<?>(v16627)
  t847 = (v16628 & v16603)
  t848 = (v16631 | 0x1)
  t849 = extract<63:56>(v16659)
  t850 = extract<55:48>(v16659)
  t851 = extract<47:40>(v16659)
  t852 = extract<39:32>(v16659)
  t853 = extract<31:24>(v16659)
  t854 = extract<23:16>(v16659)
  t855 = extract<15:8>(v16659)
  t856 = (((v14278 == 1) ? 0x1 : 0x0) & ((v14075 == 1) ? 0x1 : 0x0))
  t857 = zext<?>(v16731)
  t858 = (extract<31:0>(v16735) & v16732)
  t859 = extract<63:56>(v16738)
  t860 = extract<55:48>(v16738)
  t861 = extract<47:40>(v16738)
  t862 = extract<39:32>(v16738)
  t863 = extract<31:24>(v16737)
  t864 = extract<23:16>(v16737)
  t865 = extract<15:8>(v16737)
  t866 = ((((v15498 == 1) ? 0x1 : 0x0) & ((v15416 == 1) ? 0x1 : 0x0)) & ((v15334 == 1) ? 0x1 : 0x0))
  t867 = zext<?>(v17045)
  t868 = (v17046 & 0x1)
  t869 = extract<63:56>(v17052)
  t870 = extract<55:48>(v17052)
  t871 = extract<47:40>(v17052)
  t872 = extract<39:32>(v17052)
  t873 = extract<31:24>(v17051)
  t874 = extract<23:16>(v17051)
  t875 = extract<15:8>(v17051)
  t876 = extract<63:56>(v17248)
  t877 = extract<55:48>(v17248)
  t878 = extract<47:40>(v17248)
  t879 = extract<39:32>(v17248)
  t880 = extract<31:24>(v17248)
  t881 = extract<23:16>(v17248)
  t882 = extract<15:8>(v17248)
  t883 = extract<63:56>(v20502)
  t884 = extract<55:48>(v20502)
  t885 = extract<47:40>(v20502)
  t886 = extract<39:32>(v20502)
  t887 = extract<31:24>(v20502)
  t888 = extract<23:16>(v20502)
  t889 = extract<15:8>(v20502)
  t890 = extract<63:56>(v20619)
  t891 = extract<55:48>(v20619)
  t892 = extract<47:40>(v20619)
  t893 = extract<39:32>(v20619)
  t894 = extract<31:24>(v20619)
  t895 = extract<23:16>(v20619)
  t896 = extract<15:8>(v20619)
  t897 = extract<63:56>(v20730)
  t898 = extract<55:48>(v20730)
  t899 = extract<47:40>(v20730)
  t900 = extract<39:32>(v20730)
  t901 = extract<31:24>(v20730)
  t902 = extract<23:16>(v20730)
  t903 = extract<15:8>(v20730)
  t904 = extract<63:56>(v20835)
  t905 = extract<55:48>(v20835)
  t906 = extract<47:40>(v20835)
  t907 = extract<39:32>(v20835)
  t908 = extract<31:24>(v20835)
  t909 = extract<23:16>(v20835)
  t910 = extract<15:8>(v20835)
  t911 = extract<63:56>(v20936)
  t912 = extract<55:48>(v20936)
  t913 = extract<47:40>(v20936)
  t914 = extract<39:32>(v20936)
  t915 = extract<31:24>(v20936)
  t916 = extract<23:16>(v20936)
  t917 = extract<15:8>(v20936)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400f85e5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413c4034: mov rbp, rsp
    rbp = v2770;

    // 0x1413c4037: sub rsp, 0x470
    rsp = 0x7fff001fe9c0;

    // 0x1413c403e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1413c405b: imul r11, rcx
    r11 = t1;

    // 0x1413c4065: mov ecx, r11d
    rcx = t2;

    // 0x1413c4068: and ecx, r14d
    rcx = t3;

    // 0x1413c4070: lea edx, [r11 + rsi]
    rdx = t4;

    // 0x1413c4074: and edx, r14d
    rdx = t5;

    // 0x1413c4077: mov rax, r11
    rax = v2809;

    // 0x1413c407a: shr rax, 0x1d
    rax = t6;

    // 0x1413c407e: mov ebx, eax
    rbx = t7;

    // 0x1413c4080: and ebx, r14d
    rbx = t8;

    // 0x1413c4087: seta dil
    rdi = t9;

    // 0x1413c408b: lea ecx, [rax + r14]
    rcx = t10;

    // 0x1413c408f: add ecx, edi
    rcx = t11;

    // 0x1413c4091: mov r8d, ecx
    r8 = t11;

    // 0x1413c4094: and r8d, r14d
    r8 = t12;

    // 0x1413c4097: shl rcx, 0x1d
    rcx = t13;

    // 0x1413c409b: or rdx, rcx
    rdx = t14;

    // 0x1413c409e: mov rcx, r11
    rcx = v2809;

    // 0x1413c40a8: shr rcx, 0x3a
    rcx = t15;

    // 0x1413c40af: seta bl
    rbx = t16;

    // 0x1413c40b2: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1413c40ba: or dil, bl
    rdi = t17;

    // 0x1413c40bd: add dil, cl
    rdi = t18;

    // 0x1413c40c0: dec dil
    rdi = t19;

    // 0x1413c40c3: movzx edi, dil
    rdi = t20;

    // 0x1413c40c7: shl rdi, 0x3a
    rdi = t21;

    // 0x1413c40d5: and rdx, r13
    rdx = t22;

    // 0x1413c40d8: or rdx, rdi
    rdx = t23;

    // 0x1413c4100: movups xmm0, xmmword ptr [r12 + 0xd8]
    zmm0 = 0x0;

    // 0x1413c411e: sub rdi, rdx
    rdi = t24;

    // 0x1413c4121: imul rdi, r9
    rdi = v3047;

    // 0x1413c4125: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1413c4141: imul r8, r9
    r8 = t25;

    // 0x1413c4145: add r8, qword ptr [r12 + 8]
    r8 = t26;

    // 0x1413c4151: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1413c416a: imul r8, r9
    r8 = t27;

    // 0x1413c416e: add r8, qword ptr [r12 + 0xe8]
    r8 = t28;

    // 0x1413c417d: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1413c4188: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1413c41b5: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1413c41c4: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1413c41e2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1413c41f1: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1413c4200: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1413c420f: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1413c421e: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1413c424b: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1413c42f7: add edx, r11d
    rdx = t29;

    // 0x1413c42fa: and edx, r14d
    rdx = t30;

    // 0x1413c4301: seta bl
    rbx = t31;

    // 0x1413c4307: add eax, ebx
    rax = t32;

    // 0x1413c431e: lea esi, [rax + rdi]
    rsi = t33;

    // 0x1413c4321: mov r8d, esi
    r8 = t33;

    // 0x1413c4324: shl rsi, 0x1d
    rsi = t34;

    // 0x1413c4328: or rdx, rsi
    rdx = t35;

    // 0x1413c432b: and r8d, r14d
    r8 = t36;

    // 0x1413c4333: sete al
    rax = t37;

    // 0x1413c4336: and bl, al
    rbx = t38;

    // 0x1413c433b: seta al
    rax = t39;

    // 0x1413c433e: or al, bl
    rax = t40;

    // 0x1413c4340: add al, cl
    rax = t41;

    // 0x1413c4342: movzx eax, al
    rax = t42;

    // 0x1413c4345: shl rax, 0x3a
    rax = t43;

    // 0x1413c4349: and rdx, r13
    rdx = t44;

    // 0x1413c4356: mov rdi, r15
    rdi = v3396;

    // 0x1413c4359: xor rdi, rsi
    rdi = v3747;

    // 0x1413c4360: mov rcx, rdi
    rcx = v3758;

    // 0x1413c4367: mov r8, rdi
    r8 = v3758;

    // 0x1413c4371: or rdx, rax
    rdx = t45;

    // 0x1413c4385: mov rsi, r15
    rsi = v3396;

    // 0x1413c4388: xor rsi, rax
    rsi = v3805;

    // 0x1413c438f: mov rcx, rsi
    rcx = v3816;

    // 0x1413c4396: mov rdi, rsi
    rdi = v3816;

    // 0x1413c43aa: mov r9, r8
    r9 = v3801;

    // 0x1413c43c4: mov rdi, r15
    rdi = v3396;

    // 0x1413c43ce: xor rdi, rax
    rdi = v3874;

    // 0x1413c43d5: mov rcx, rdi
    rcx = v3896;

    // 0x1413c43dc: mov r8, rdi
    r8 = v3896;

    // 0x1413c4403: or rcx, rsi
    rcx = v3867;

    // 0x1413c4413: xor r15, rsi
    r15 = v3979;

    // 0x1413c441a: mov rcx, r15
    rcx = v3988;

    // 0x1413c4421: mov r8, r15
    r8 = v3988;

    // 0x1413c4453: mov rax, rsi
    rax = v4056;

    // 0x1413c4456: sub rax, rdx
    rax = t46;

    // 0x1413c4459: imul rax, rcx
    rax = v4060;

    // 0x1413c445d: mov r14, rcx
    r14 = v4049;

    // 0x1413c4467: mov rcx, r9
    rcx = v4074;

    // 0x1413c446a: sub rcx, rdx
    rcx = t47;

    // 0x1413c446d: add rdx, rax
    rdx = t48;

    // 0x1413c4470: sub rcx, rax
    rcx = t49;

    // 0x1413c4473: mov r10, qword ptr [rbp - 0x30]
    r10 = v3032;

    // 0x1413c4477: imul rcx, r10
    rcx = v4094;

    // 0x1413c4490: mov r15, qword ptr [rbp - 0x20]
    r15 = v2942;

    // 0x1413c4497: mov rcx, qword ptr [rbp - 0x200]
    rcx = v3253;

    // 0x1413c44a1: mov rcx, rsi
    rcx = v4056;

    // 0x1413c44a4: mov rdi, rsi
    rdi = v4056;

    // 0x1413c44c4: mov r8, qword ptr [rbp - 0x90]
    r8 = v3227;

    // 0x1413c44cb: mov rsi, r8
    rsi = v4173;

    // 0x1413c44d4: imul rdx, r14
    rdx = v4156;

    // 0x1413c44eb: imul rcx, r10
    rcx = v4207;

    // 0x1413c450e: mov r13, rdi
    r13 = v4144;

    // 0x1413c4511: mov rbx, rdi
    rbx = v4144;

    // 0x1413c452f: imul rdi, r14
    rdi = v4281;

    // 0x1413c4533: mov rcx, r9
    rcx = v4074;

    // 0x1413c4536: mov r11, r9
    r11 = v4074;

    // 0x1413c454c: mov r9, r10
    r9 = v4102;

    // 0x1413c454f: imul rsi, r10
    rsi = v4318;

    // 0x1413c4583: imul rdi, r14
    rdi = v4396;

    // 0x1413c4593: imul rsi, r10
    rsi = v4410;

    // 0x1413c45c4: mov rax, qword ptr [rbp - 0x168]
    rax = v3175;

    // 0x1413c45e5: mov rax, r14
    rax = v4072;

    // 0x1413c45e8: imul rax, r8
    rax = v4490;

    // 0x1413c45ef: mov rsi, r10
    rsi = v4498;

    // 0x1413c45f8: imul rsi, r9
    rsi = v4508;

    // 0x1413c4621: imul rdi, r14
    rdi = v4566;

    // 0x1413c462e: imul rsi, r9
    rsi = v4580;

    // 0x1413c464d: mov rcx, r15
    rcx = v4123;

    // 0x1413c467a: mov rax, rcx
    rax = v4639;

    // 0x1413c46bf: mov rax, r14
    rax = v4072;

    // 0x1413c46c2: imul r12, r14
    r12 = v4729;

    // 0x1413c46cf: imul rbx, rax
    rbx = v4689;

    // 0x1413c46e3: mov rbx, qword ptr [rbp - 0x30]
    rbx = v3032;

    // 0x1413c46e7: imul r11, rbx
    r11 = v4789;

    // 0x1413c46f2: imul r8, rax
    r8 = v4731;

    // 0x1413c46ff: imul rdi, rbx
    rdi = v4853;

    // 0x1413c4711: imul rdi, rax
    rdi = v4900;

    // 0x1413c471c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4291;

    // 0x1413c4726: mov r8, r9
    r8 = v4927;

    // 0x1413c4729: mov r9, qword ptr [rbp - 0x90]
    r9 = v3227;

    // 0x1413c4744: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2942;

    // 0x1413c475e: imul r13, rax
    r13 = v4987;

    // 0x1413c4768: mov rdx, r9
    rdx = v4937;

    // 0x1413c476e: imul rdi, rbx
    rdi = v5007;

    // 0x1413c4783: mov rax, rsi
    rax = v4968;

    // 0x1413c47c8: imul r10, rbx
    r10 = v4761;

    // 0x1413c47cc: imul r8, rbx
    r8 = v4935;

    // 0x1413c47e1: imul rax, qword ptr [rbp - 0x158]
    rax = t50;

    // 0x1413c47f0: imul rsi, rbx
    rsi = v5125;

    // 0x1413c47fd: mov rax, qword ptr [rbp - 0xb0]
    rax = v3214;

    // 0x1413c4804: mov ecx, eax
    rcx = t51;

    // 0x1413c4806: and ecx, ebx
    rcx = t52;

    // 0x1413c4808: lea esi, [rax + 4]
    rsi = t53;

    // 0x1413c480b: and esi, ebx
    rsi = t54;

    // 0x1413c480d: mov rdx, rax
    rdx = v5193;

    // 0x1413c4810: shr rdx, 0x1c
    rdx = t55;

    // 0x1413c4814: mov edi, edx
    rdi = t56;

    // 0x1413c4816: and edi, ebx
    rdi = t57;

    // 0x1413c481a: adc edx, 0
    rdx = t58;

    // 0x1413c4822: mov ecx, edx
    rcx = t58;

    // 0x1413c4824: shl rdx, 0x1c
    rdx = t59;

    // 0x1413c4828: or rsi, rdx
    rsi = t60;

    // 0x1413c482b: and ecx, ebx
    rcx = t61;

    // 0x1413c482d: mov rdx, rax
    rdx = v5193;

    // 0x1413c4830: shr rdx, 0x38
    rdx = t62;

    // 0x1413c4836: adc dl, 0
    rdx = t63;

    // 0x1413c4839: movzx ecx, dl
    rcx = t64;

    // 0x1413c483c: shl rcx, 0x38
    rcx = t65;

    // 0x1413c484a: and rsi, r10
    rsi = t66;

    // 0x1413c484d: or rsi, rcx
    rsi = t67;

    // 0x1413c4850: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3240;

    // 0x1413c4857: mov rdx, r13
    rdx = v5349;

    // 0x1413c4865: mov rcx, r13
    rcx = v5349;

    // 0x1413c4887: mov rdx, r13
    rdx = v5349;

    // 0x1413c489f: mov rcx, r13
    rcx = v5349;

    // 0x1413c48c0: mov rcx, r13
    rcx = v5349;

    // 0x1413c48d2: or r8, rcx
    r8 = v5524;

    // 0x1413c48d5: mov rcx, r13
    rcx = v5349;

    // 0x1413c48e9: or r8, rcx
    r8 = v5540;

    // 0x1413c48ec: mov rax, qword ptr [rbp - 0x18]
    rax = v3383;

    // 0x1413c48f0: mov rcx, rax
    rcx = v5563;

    // 0x1413c490f: or r8, rcx
    r8 = v5585;

    // 0x1413c4912: mov rcx, rax
    rcx = v5563;

    // 0x1413c4915: mov r12, rax
    r12 = v5563;

    // 0x1413c491c: mov r9, rcx
    r9 = v5612;

    // 0x1413c4926: or r8, rcx
    r8 = v5621;

    // 0x1413c4933: mov rdi, r8
    rdi = v5635;

    // 0x1413c4936: mov rax, r8
    rax = v5635;

    // 0x1413c4939: xor rdi, r15
    rdi = v5642;

    // 0x1413c4940: mov rcx, rdi
    rcx = v5655;

    // 0x1413c4947: mov rdx, rdi
    rdx = v5655;

    // 0x1413c495b: mov r10, rax
    r10 = v5646;

    // 0x1413c495e: mov r14, rax
    r14 = v5646;

    // 0x1413c4961: xor r10, r8
    r10 = v5684;

    // 0x1413c4968: mov rcx, r10
    rcx = v5697;

    // 0x1413c496f: mov rax, r10
    rax = v5697;

    // 0x1413c498e: sub rsi, r11
    rsi = t68;

    // 0x1413c4995: mov rcx, r13
    rcx = v5349;

    // 0x1413c499c: mov r8, rcx
    r8 = v5786;

    // 0x1413c49b8: mov r10, rax
    r10 = v5744;

    // 0x1413c49e0: mov rsi, r14
    rsi = v5688;

    // 0x1413c49e3: mov rax, r14
    rax = v5688;

    // 0x1413c49ed: xor rsi, rdx
    rsi = v5863;

    // 0x1413c49f4: mov rcx, rsi
    rcx = v5887;

    // 0x1413c49fb: mov rdi, rsi
    rdi = v5887;

    // 0x1413c4a0f: mov r11, qword ptr [rbp - 0x10]
    r11 = v4830;

    // 0x1413c4a22: mov r14, r10
    r14 = v5833;

    // 0x1413c4a51: xor rax, rdi
    rax = v5998;

    // 0x1413c4a58: mov rcx, rax
    rcx = v6007;

    // 0x1413c4a5f: mov rsi, rax
    rsi = v6007;

    // 0x1413c4a88: mov rax, r13
    rax = v5349;

    // 0x1413c4a96: mov rcx, r12
    rcx = v5610;

    // 0x1413c4ac7: mov rax, r13
    rax = v5349;

    // 0x1413c4add: mov r15, rdx
    r15 = v6201;

    // 0x1413c4ae0: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3201;

    // 0x1413c4ae7: mov rax, rbx
    rax = v6210;

    // 0x1413c4af3: mov rsi, r8
    rsi = v6221;

    // 0x1413c4b02: mov rax, rcx
    rax = v6242;

    // 0x1413c4b05: mov rdi, rcx
    rdi = v6242;

    // 0x1413c4b0c: or r15, rax
    r15 = v6248;

    // 0x1413c4b0f: pshufd xmm1, xmm1, 0xee
    zmm1 = 0x0;

    // 0x1413c4b25: mov rax, r11
    rax = v6287;

    // 0x1413c4b33: mov rcx, rbx
    rcx = v6210;

    // 0x1413c4b36: mov r9, rbx
    r9 = v6210;

    // 0x1413c4b44: mov r14, r11
    r14 = v6287;

    // 0x1413c4b4b: mov rax, r8
    rax = v6221;

    // 0x1413c4b90: or r15, rsi
    r15 = v6431;

    // 0x1413c4b98: mov rsi, r9
    rsi = v6319;

    // 0x1413c4b9f: mov rdx, r11
    rdx = v6287;

    // 0x1413c4baa: mov rdx, r8
    rdx = v6221;

    // 0x1413c4bf1: or r15, rax
    r15 = v6602;

    // 0x1413c4bf4: mov rax, qword ptr [rbp - 0x28]
    rax = v3188;

    // 0x1413c4bfd: mov rax, qword ptr [rbp - 0x20]
    rax = v2942;

    // 0x1413c4c1e: mov rcx, rdx
    rcx = v6678;

    // 0x1413c4c32: or r15, rcx
    r15 = v6695;

    // 0x1413c4c7a: or r15, rdi
    r15 = v6807;

    // 0x1413c4cb9: or r15, rax
    r15 = v6915;

    // 0x1413c4cbc: mov rsi, r9
    rsi = v6319;

    // 0x1413c4cc7: mov rax, rcx
    rax = v6950;

    // 0x1413c4cca: mov rdx, rcx
    rdx = v6950;

    // 0x1413c4cde: or r15, rax
    r15 = v6956;

    // 0x1413c4cec: mov r13, r9
    r13 = v6319;

    // 0x1413c4d3f: or r15, rcx
    r15 = v7108;

    // 0x1413c4da8: or r15, rax
    r15 = v7290;

    // 0x1413c4dab: mov rcx, r9
    rcx = v6319;

    // 0x1413c4db7: mov rdx, r8
    rdx = v6221;

    // 0x1413c4dc3: mov rdi, rdx
    rdi = v7337;

    // 0x1413c4dd7: or r15, rcx
    r15 = v7349;

    // 0x1413c4dda: mov rcx, r11
    rcx = v6287;

    // 0x1413c4df5: mov r10, r11
    r10 = v6287;

    // 0x1413c4dfc: mov rcx, r8
    rcx = v6221;

    // 0x1413c4e3c: or r15, rdi
    r15 = v7505;

    // 0x1413c4e4d: mov rdi, r11
    rdi = v6287;

    // 0x1413c4e88: or r15, rax
    r15 = v7631;

    // 0x1413c4e95: mov rsi, r15
    rsi = v7647;

    // 0x1413c4e98: xor rsi, rdx
    rsi = v7654;

    // 0x1413c4e9f: mov rcx, rsi
    rcx = v7665;

    // 0x1413c4ea6: mov rax, rsi
    rax = v7665;

    // 0x1413c4eba: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4881;

    // 0x1413c4ec5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5161;

    // 0x1413c4ecc: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4947;

    // 0x1413c4ed0: mov r8, qword ptr [rbp - 0x78]
    r8 = v5137;

    // 0x1413c4ee9: mov rsi, r15
    rsi = v7647;

    // 0x1413c4eec: xor rsi, rdx
    rsi = v7745;

    // 0x1413c4ef3: mov rcx, rsi
    rcx = v7756;

    // 0x1413c4efa: mov rdi, rsi
    rdi = v7756;

    // 0x1413c4f0e: mov rbx, rdi
    rbx = v7792;

    // 0x1413c4f35: mov rdx, r15
    rdx = v7647;

    // 0x1413c4f3f: xor rdx, rax
    rdx = v7833;

    // 0x1413c4f46: mov rcx, rdx
    rcx = v7855;

    // 0x1413c4f4d: mov rsi, rdx
    rsi = v7855;

    // 0x1413c4f8f: mov rdx, r15
    rdx = v7647;

    // 0x1413c4f92: xor rdx, rax
    rdx = v7948;

    // 0x1413c4f99: mov rcx, rdx
    rcx = v7959;

    // 0x1413c4fa0: mov rsi, rdx
    rsi = v7959;

    // 0x1413c4fb4: mov r8, qword ptr [rbp - 0x48]
    r8 = v5037;

    // 0x1413c4fb8: mov r9, qword ptr [rbp - 0x38]
    r9 = v5077;

    // 0x1413c4ff9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5176;

    // 0x1413c5001: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3383;

    // 0x1413c5016: mov rsi, rcx
    rsi = v8070;

    // 0x1413c5019: mov r8, rcx
    r8 = v8070;

    // 0x1413c5093: mov r8, qword ptr [rbp - 0x28]
    r8 = v3188;

    // 0x1413c50b5: mov r15, rcx
    r15 = v8399;

    // 0x1413c517a: mov rax, r8
    rax = v8352;

    // 0x1413c5181: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6291;

    // 0x1413c519f: mov rax, rdi
    rax = v8728;

    // 0x1413c51a6: mov rsi, rax
    rsi = v8782;

    // 0x1413c51a9: mov rax, r8
    rax = v8352;

    // 0x1413c51ac: mov r15, r8
    r15 = v8352;

    // 0x1413c51e8: mov rdi, r8
    rdi = v8352;

    // 0x1413c5236: mov rcx, r8
    rcx = v8352;

    // 0x1413c5246: mov rcx, r11
    rcx = v6287;

    // 0x1413c5259: mov r8, rcx
    r8 = v9069;

    // 0x1413c527a: mov rcx, r11
    rcx = v6287;

    // 0x1413c52b3: mov r8, r11
    r8 = v6287;

    // 0x1413c52ea: mov rax, qword ptr [rbp - 0x18]
    rax = v3383;

    // 0x1413c5311: or rbx, rcx
    rbx = v9375;

    // 0x1413c5360: or rbx, r8
    rbx = v9487;

    // 0x1413c53a6: or rbx, rax
    rbx = v9595;

    // 0x1413c53a9: mov rax, r15
    rax = v8793;

    // 0x1413c53b0: mov rsi, r11
    rsi = v6287;

    // 0x1413c53bd: mov rax, rcx
    rax = v9644;

    // 0x1413c53c0: mov rdi, rcx
    rdi = v9644;

    // 0x1413c53db: or rbx, rax
    rbx = v9661;

    // 0x1413c53e5: mov rdx, r15
    rdx = v8793;

    // 0x1413c53ec: mov rax, r11
    rax = v6287;

    // 0x1413c542c: or rbx, rdi
    rbx = v9786;

    // 0x1413c5433: mov rdi, r15
    rdi = v8793;

    // 0x1413c543a: mov r9, r11
    r9 = v6287;

    // 0x1413c548b: or rbx, rax
    rbx = v9952;

    // 0x1413c548e: mov rax, r15
    rax = v8793;

    // 0x1413c5497: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7374;

    // 0x1413c54a1: mov rax, rdx
    rax = v9996;

    // 0x1413c54a4: mov rsi, rdx
    rsi = v9996;

    // 0x1413c54bf: or rbx, rax
    rbx = v10013;

    // 0x1413c54c8: mov rax, r15
    rax = v8793;

    // 0x1413c550e: or rbx, r8
    rbx = v10138;

    // 0x1413c5516: mov r8, r15
    r8 = v8793;

    // 0x1413c5567: or rbx, rax
    rbx = v10280;

    // 0x1413c558c: mov rcx, rsi
    rcx = v10337;

    // 0x1413c55a0: or rbx, rcx
    rbx = v10354;

    // 0x1413c55b1: mov rcx, r11
    rcx = v6287;

    // 0x1413c55ec: or rbx, r8
    rbx = v10464;

    // 0x1413c55ef: mov r8, r11
    r8 = v6287;

    // 0x1413c5632: or rbx, rax
    rbx = v10572;

    // 0x1413c563f: mov rdx, rbx
    rdx = v10588;

    // 0x1413c5642: xor rdx, rax
    rdx = v10595;

    // 0x1413c5649: mov rcx, rdx
    rcx = v10606;

    // 0x1413c5650: mov rsi, rdx
    rsi = v10606;

    // 0x1413c565d: mov r8, rsi
    r8 = v10635;

    // 0x1413c566a: mov rsi, rbx
    rsi = v10588;

    // 0x1413c566d: xor rsi, rdx
    rsi = v10644;

    // 0x1413c5674: mov rcx, rsi
    rcx = v10655;

    // 0x1413c567b: mov rdi, rsi
    rdi = v10655;

    // 0x1413c56b3: mov rdx, rbx
    rdx = v10588;

    // 0x1413c56b6: xor rdx, rax
    rdx = v10736;

    // 0x1413c56bd: mov rcx, rdx
    rcx = v10747;

    // 0x1413c56c4: mov rsi, rdx
    rsi = v10747;

    // 0x1413c5701: mov rdx, rbx
    rdx = v10588;

    // 0x1413c5704: xor rdx, rax
    rdx = v10831;

    // 0x1413c570b: mov rcx, rdx
    rcx = v10842;

    // 0x1413c5712: mov rsi, rdx
    rsi = v10842;

    // 0x1413c573b: mov r13, qword ptr [rbp - 0x98]
    r13 = v3201;

    // 0x1413c5742: mov rsi, r13
    rsi = v10915;

    // 0x1413c574e: mov r15, qword ptr [rbp - 0xb8]
    r15 = v6221;

    // 0x1413c5755: mov r8, r15
    r8 = v10935;

    // 0x1413c5762: mov rax, r13
    rax = v10915;

    // 0x1413c576e: mov rdi, r15
    rdi = v10935;

    // 0x1413c57a3: mov rsi, r13
    rsi = v10915;

    // 0x1413c57aa: mov r14, r15
    r14 = v10935;

    // 0x1413c57e9: mov r8, qword ptr [rbp - 0x28]
    r8 = v3188;

    // 0x1413c580c: mov r9, rcx
    r9 = v11237;

    // 0x1413c5819: mov r14, r8
    r14 = v11193;

    // 0x1413c58fe: mov rcx, r13
    rcx = v10915;

    // 0x1413c5905: mov rax, r15
    rax = v10935;

    // 0x1413c594a: mov rdx, r13
    rdx = v10915;

    // 0x1413c5951: mov r10, r15
    r10 = v10935;

    // 0x1413c59a0: mov rax, qword ptr [rbp - 0x18]
    rax = v3383;

    // 0x1413c59ae: mov r8, qword ptr [rbp - 0x38]
    r8 = v8068;

    // 0x1413c59e3: mov r10, r8
    r10 = v11901;

    // 0x1413c5a6e: mov rax, rsi
    rax = v12191;

    // 0x1413c5a75: or r11, rax
    r11 = v12195;

    // 0x1413c5acf: or r11, r10
    r11 = v12336;

    // 0x1413c5b2c: or r11, rax
    r11 = v12487;

    // 0x1413c5b2f: mov rax, r13
    rax = v10915;

    // 0x1413c5b36: mov rdx, r15
    rdx = v10935;

    // 0x1413c5b42: mov rax, rcx
    rax = v12527;

    // 0x1413c5b45: mov rsi, rcx
    rsi = v12527;

    // 0x1413c5b59: or r11, rax
    r11 = v12533;

    // 0x1413c5b5c: mov rcx, r15
    rcx = v10935;

    // 0x1413c5b63: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6287;

    // 0x1413c5b77: mov r14, qword ptr [rbp - 0x28]
    r14 = v3188;

    // 0x1413c5b7b: mov r8, r14
    r8 = v12598;

    // 0x1413c5bc1: or r11, r9
    r11 = v12694;

    // 0x1413c5bcd: mov r9, r15
    r9 = v10935;

    // 0x1413c5c25: or r11, rax
    r11 = v12860;

    // 0x1413c5c39: mov rax, rsi
    rax = v12900;

    // 0x1413c5c4d: or r11, rax
    r11 = v12904;

    // 0x1413c5c9e: or r11, rdi
    r11 = v13045;

    // 0x1413c5cf8: or r11, rax
    r11 = v13209;

    // 0x1413c5d01: mov r10, qword ptr [rbp - 0x38]
    r10 = v8068;

    // 0x1413c5d20: or r11, rcx
    r11 = v13237;

    // 0x1413c5d70: or r11, r9
    r11 = v13358;

    // 0x1413c5dae: or r11, rax
    r11 = v13464;

    // 0x1413c5dbb: mov rdi, r11
    rdi = v13471;

    // 0x1413c5dbe: xor rdi, rdx
    rdi = v13478;

    // 0x1413c5dc5: mov rcx, rdi
    rcx = v13489;

    // 0x1413c5dcc: mov rax, rdi
    rax = v13489;

    // 0x1413c5dd3: shr rax, cl
    rax = v13504;

    // 0x1413c5de3: mov r8, r11
    r8 = v13471;

    // 0x1413c5de6: xor r8, rdi
    r8 = v13525;

    // 0x1413c5ded: mov rcx, r8
    rcx = v13536;

    // 0x1413c5df4: mov rsi, r8
    rsi = v13536;

    // 0x1413c5e0c: mov r8, rsi
    r8 = v13576;

    // 0x1413c5e33: mov rdx, r11
    rdx = v13471;

    // 0x1413c5e36: xor rdx, rax
    rdx = v13617;

    // 0x1413c5e3d: mov rcx, rdx
    rcx = v13628;

    // 0x1413c5e44: mov rdi, rdx
    rdi = v13628;

    // 0x1413c5e58: mov r9, r8
    r9 = v13587;

    // 0x1413c5e87: mov rdx, r11
    rdx = v13471;

    // 0x1413c5e8a: xor rdx, rax
    rdx = v13716;

    // 0x1413c5e91: mov rcx, rdx
    rcx = v13727;

    // 0x1413c5e98: mov rdi, rdx
    rdi = v13727;

    // 0x1413c5ed7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10723;

    // 0x1413c5eef: imul rax, qword ptr [rbp - 0xa0]
    rax = t69;

    // 0x1413c5f01: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3396;

    // 0x1413c5f08: xor rdi, rdx
    rdi = v13856;

    // 0x1413c5f0f: mov rcx, rdi
    rcx = v13867;

    // 0x1413c5f16: mov r8, rdi
    r8 = v13867;

    // 0x1413c5f20: add rax, qword ptr [rbp - 0x58]
    rax = t70;

    // 0x1413c5f2f: mov r15, r8
    r15 = v13915;

    // 0x1413c5f43: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2809;

    // 0x1413c5f4a: mov r8, r14
    r8 = v13937;

    // 0x1413c5f4d: xor r8, rdx
    r8 = t71;

    // 0x1413c5f50: imul r8, rdx
    r8 = t72;

    // 0x1413c5f54: mov rcx, r8
    rcx = v13948;

    // 0x1413c5f57: shr rcx, 0x3c
    rcx = t73;

    // 0x1413c5f5b: mov rdi, r8
    rdi = v13948;

    // 0x1413c5f5e: shr rdi, 0x20
    rdi = t74;

    // 0x1413c5f62: shr rdi, cl
    rdi = t75;

    // 0x1413c5f6f: mov r10, r14
    r10 = v13937;

    // 0x1413c5f72: mov rsi, r14
    rsi = v13937;

    // 0x1413c5f75: xor r10, r9
    r10 = t76;

    // 0x1413c5f78: imul r10, r9
    r10 = t77;

    // 0x1413c5f7c: mov rcx, r10
    rcx = v13990;

    // 0x1413c5f7f: shr rcx, 0x3c
    rcx = t78;

    // 0x1413c5f83: mov r14, r10
    r14 = v13990;

    // 0x1413c5f86: shr r14, 0x20
    r14 = t79;

    // 0x1413c5f8a: shr r14, cl
    r14 = t80;

    // 0x1413c5f8d: xor rdi, r8
    rdi = t81;

    // 0x1413c5f90: imul rdi, rdx
    rdi = t82;

    // 0x1413c5f94: xor r14, r10
    r14 = t83;

    // 0x1413c5f97: imul r14, r9
    r14 = t84;

    // 0x1413c5f9b: mov r12, qword ptr [rbp - 0x30]
    r12 = v3032;

    // 0x1413c5f9f: imul rax, r12
    rax = v13896;

    // 0x1413c5fb0: imul r9, qword ptr [rbp - 0xa8]
    r9 = v14049;

    // 0x1413c5fb8: xor r14, rdi
    r14 = t85;

    // 0x1413c5fc5: xor rcx, r14
    rcx = t86;

    // 0x1413c5fcf: sete r15b
    r15 = t87;

    // 0x1413c5fe1: mov r8, rsi
    r8 = v13981;

    // 0x1413c5fe4: xor r8, rdx
    r8 = t88;

    // 0x1413c5fe7: imul r8, rdx
    r8 = t89;

    // 0x1413c5feb: mov rcx, r8
    rcx = v14105;

    // 0x1413c5fee: shr rcx, 0x3c
    rcx = t90;

    // 0x1413c5ff2: mov r10, r8
    r10 = v14105;

    // 0x1413c5ff5: shr r10, 0x20
    r10 = t91;

    // 0x1413c5ff9: shr r10, cl
    r10 = t92;

    // 0x1413c5ffc: xor r10, r8
    r10 = t93;

    // 0x1413c5fff: imul r10, rdx
    r10 = t94;

    // 0x1413c6003: xor r10, rdi
    r10 = t95;

    // 0x1413c6012: xor rdx, r10
    rdx = t96;

    // 0x1413c601c: sete cl
    rcx = t97;

    // 0x1413c601f: mov r13, rcx
    r13 = v14179;

    // 0x1413c6030: mov r8, rsi
    r8 = v13981;

    // 0x1413c6033: mov r14, rsi
    r14 = v13981;

    // 0x1413c6036: xor r8, rdx
    r8 = t98;

    // 0x1413c6039: imul r8, rdx
    r8 = t99;

    // 0x1413c603d: mov rcx, r8
    rcx = v14207;

    // 0x1413c6040: shr rcx, 0x3c
    rcx = t100;

    // 0x1413c6044: mov r10, r8
    r10 = v14207;

    // 0x1413c6047: shr r10, 0x20
    r10 = t101;

    // 0x1413c604b: shr r10, cl
    r10 = t102;

    // 0x1413c604e: xor r10, r8
    r10 = t103;

    // 0x1413c6051: imul r10, rdx
    r10 = t104;

    // 0x1413c6055: mov edx, r13d
    rdx = t105;

    // 0x1413c6058: and dl, r15b
    rdx = t106;

    // 0x1413c605b: xor r10, rdi
    r10 = t107;

    // 0x1413c606a: xor rsi, r10
    rsi = t108;

    // 0x1413c6074: sete cl
    rcx = t109;

    // 0x1413c6077: mov esi, ecx
    rsi = t110;

    // 0x1413c6089: xor r14, r8
    r14 = t111;

    // 0x1413c608c: imul r14, r8
    r14 = t112;

    // 0x1413c6090: mov rcx, r14
    rcx = v14312;

    // 0x1413c6093: shr rcx, 0x3c
    rcx = t113;

    // 0x1413c6097: mov r15, r14
    r15 = v14312;

    // 0x1413c609a: shr r15, 0x20
    r15 = t114;

    // 0x1413c609e: shr r15, cl
    r15 = t115;

    // 0x1413c60ac: xor r15, r14
    r15 = t116;

    // 0x1413c60af: imul r15, r8
    r15 = t117;

    // 0x1413c60b3: xor r15, rdi
    r15 = t118;

    // 0x1413c60bd: mov rax, r15
    rax = v14356;

    // 0x1413c60c0: sub rax, r9
    rax = t119;

    // 0x1413c60cd: add r13, rax
    r13 = t120;

    // 0x1413c60d0: movzx eax, dl
    rax = t121;

    // 0x1413c60d3: and eax, esi
    rax = t122;

    // 0x1413c60dc: imul r13, rax
    r13 = t123;

    // 0x1413c60e0: add r13, r9
    r13 = t124;

    // 0x1413c60e3: mov r8, qword ptr [rbp - 0x20]
    r8 = v2942;

    // 0x1413c60fe: sub rcx, r13
    rcx = t125;

    // 0x1413c6101: imul rcx, rax
    rcx = v14453;

    // 0x1413c610c: add rcx, r13
    rcx = t126;

    // 0x1413c611d: sub rax, rcx
    rax = t127;

    // 0x1413c6124: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3292;

    // 0x1413c612b: neg r15
    r15 = t128;

    // 0x1413c612e: mov rax, r15
    rax = v14518;

    // 0x1413c6131: shr rax, 0x38
    rax = t129;

    // 0x1413c6135: mov rcx, r15
    rcx = v14518;

    // 0x1413c6138: shr rcx, 0x1c
    rcx = t130;

    // 0x1413c613c: mov r12d, ecx
    r12 = t131;

    // 0x1413c6144: and r12d, esi
    r12 = t132;

    // 0x1413c614d: mov r14d, r15d
    r14 = t133;

    // 0x1413c6150: and r14d, esi
    r14 = t134;

    // 0x1413c6153: lea edi, [r10 + r15]
    rdi = t135;

    // 0x1413c6157: and edi, esi
    rdi = t136;

    // 0x1413c6166: add ecx, edx
    rcx = t137;

    // 0x1413c6168: mov r14d, ecx
    r14 = t137;

    // 0x1413c616b: and r14d, esi
    r14 = t138;

    // 0x1413c6171: seta r12b
    r12 = t139;

    // 0x1413c6175: add r10d, r15d
    r10 = t140;

    // 0x1413c6178: dec r10d
    r10 = t141;

    // 0x1413c6186: and r10d, esi
    r10 = t142;

    // 0x1413c618e: seta dl
    rdx = t143;

    // 0x1413c6191: lea r10d, [rdx + rcx]
    r10 = t144;

    // 0x1413c6195: dec r10d
    r10 = t145;

    // 0x1413c6198: and r10d, esi
    r10 = t146;

    // 0x1413c619e: seta r10b
    r10 = t147;

    // 0x1413c61a2: or dl, r10b
    rdx = t148;

    // 0x1413c61a9: add sil, al
    rsi = t149;

    // 0x1413c61ac: add sil, r9b
    rsi = t149;

    // 0x1413c61af: add sil, dl
    rsi = t150;

    // 0x1413c61b2: shl rcx, 0x1c
    rcx = t151;

    // 0x1413c61b6: or rdi, rcx
    rdi = t152;

    // 0x1413c61b9: add r9b, al
    r9 = t153;

    // 0x1413c61bc: movzx eax, r9b
    rax = t154;

    // 0x1413c61c0: shl rax, 0x38
    rax = t155;

    // 0x1413c61ce: and rdi, rcx
    rdi = t156;

    // 0x1413c61d1: or rdi, rax
    rdi = t157;

    // 0x1413c61eb: mov r10, rdi
    r10 = v14811;

    // 0x1413c61ee: xor r10, r9
    r10 = t158;

    // 0x1413c61f1: imul r10, r9
    r10 = t159;

    // 0x1413c61f5: mov rcx, r10
    rcx = v14838;

    // 0x1413c61f8: shr rcx, 0x3c
    rcx = t160;

    // 0x1413c61fc: mov rax, r10
    rax = v14838;

    // 0x1413c61ff: shr rax, 0x20
    rax = t161;

    // 0x1413c6203: shr rax, cl
    rax = t162;

    // 0x1413c6213: mov r8, rcx
    r8 = v14869;

    // 0x1413c621d: xor rax, r10
    rax = t163;

    // 0x1413c6220: imul rax, r9
    rax = t164;

    // 0x1413c622e: mov r10, rdi
    r10 = v14811;

    // 0x1413c6231: xor r10, rdx
    r10 = t165;

    // 0x1413c6234: imul r10, rdx
    r10 = t166;

    // 0x1413c6238: mov rcx, r10
    rcx = v14912;

    // 0x1413c623b: shr rcx, 0x3c
    rcx = t167;

    // 0x1413c623f: mov r9, r10
    r9 = v14912;

    // 0x1413c6242: shr r9, 0x20
    r9 = t168;

    // 0x1413c6246: shr r9, cl
    r9 = t169;

    // 0x1413c6249: xor r9, r10
    r9 = t170;

    // 0x1413c624c: imul r9, rdx
    r9 = t171;

    // 0x1413c6250: xor r9, rax
    r9 = t172;

    // 0x1413c625d: mov r15, rdi
    r15 = v14811;

    // 0x1413c6260: xor r15, r10
    r15 = t173;

    // 0x1413c6263: imul r15, r10
    r15 = t174;

    // 0x1413c6267: mov rcx, r15
    rcx = v14970;

    // 0x1413c626a: shr rcx, 0x3c
    rcx = t175;

    // 0x1413c626e: mov rdx, r15
    rdx = v14970;

    // 0x1413c6271: shr rdx, 0x20
    rdx = t176;

    // 0x1413c6275: shr rdx, cl
    rdx = t177;

    // 0x1413c6282: xor r12, r9
    r12 = t178;

    // 0x1413c6285: xor rdx, r15
    rdx = t179;

    // 0x1413c6288: imul rdx, r10
    rdx = t180;

    // 0x1413c628c: xor rdx, rax
    rdx = t181;

    // 0x1413c6299: xor rdi, r9
    rdi = t182;

    // 0x1413c629c: imul rdi, r9
    rdi = t183;

    // 0x1413c62a0: mov rcx, rdi
    rcx = v15035;

    // 0x1413c62a3: shr rcx, 0x3c
    rcx = t184;

    // 0x1413c62a7: mov r10, rdi
    r10 = v15035;

    // 0x1413c62aa: shr r10, 0x20
    r10 = t185;

    // 0x1413c62ae: shr r10, cl
    r10 = t186;

    // 0x1413c62bb: xor rcx, rdx
    rcx = t187;

    // 0x1413c62be: or rcx, r12
    rcx = t188;

    // 0x1413c62c1: xor r10, rdi
    r10 = t189;

    // 0x1413c62c4: imul r10, r9
    r10 = t190;

    // 0x1413c62c8: xor r10, rax
    r10 = t191;

    // 0x1413c62d5: xor rax, r10
    rax = t192;

    // 0x1413c62d8: shr sil, 7
    rsi = t193;

    // 0x1413c62dc: mov rdi, r8
    rdi = v14877;

    // 0x1413c62df: add rdi, qword ptr [rbp - 0xe0]
    rdi = t194;

    // 0x1413c62e6: shr rdi, 0x3f
    rdi = t195;

    // 0x1413c62ea: mov r10d, edi
    r10 = t196;

    // 0x1413c62ed: and r10b, sil
    r10 = t197;

    // 0x1413c62f0: xor r10b, sil
    r10 = t198;

    // 0x1413c62f3: or rax, rcx
    rax = t199;

    // 0x1413c62f6: setne r15b
    r15 = t200;

    // 0x1413c6304: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3214;

    // 0x1413c630b: mov r12, r9
    r12 = v15159;

    // 0x1413c630e: xor r12, r14
    r12 = t201;

    // 0x1413c6311: imul r12, r14
    r12 = t202;

    // 0x1413c6315: mov rcx, r12
    rcx = v15170;

    // 0x1413c6318: shr rcx, 0x3c
    rcx = t203;

    // 0x1413c631c: mov rax, r12
    rax = v15170;

    // 0x1413c631f: shr rax, 0x20
    rax = t204;

    // 0x1413c6323: shr rax, cl
    rax = t205;

    // 0x1413c6330: mov rdx, r9
    rdx = v15159;

    // 0x1413c6333: xor rdx, r8
    rdx = t206;

    // 0x1413c6336: imul rdx, r8
    rdx = t207;

    // 0x1413c633a: mov rcx, rdx
    rcx = v15210;

    // 0x1413c633d: shr rcx, 0x3c
    rcx = t208;

    // 0x1413c6341: mov rsi, rdx
    rsi = v15210;

    // 0x1413c6344: shr rsi, 0x20
    rsi = t209;

    // 0x1413c6348: shr rsi, cl
    rsi = t210;

    // 0x1413c634b: xor rax, r12
    rax = t211;

    // 0x1413c634e: imul rax, r14
    rax = t212;

    // 0x1413c6352: xor rsi, rdx
    rsi = t213;

    // 0x1413c6355: imul rsi, r8
    rsi = t214;

    // 0x1413c6359: not r10b
    r10 = t215;

    // 0x1413c635c: and r15b, r10b
    r15 = t216;

    // 0x1413c635f: and dil, r15b
    rdi = t217;

    // 0x1413c6362: xor dil, r15b
    rdi = t218;

    // 0x1413c6365: movzx ecx, dil
    rcx = t219;

    // 0x1413c636f: and ecx, dword ptr [rbp - 0x30]
    rcx = t220;

    // 0x1413c6376: mov r8, qword ptr [rbp - 0x40]
    r8 = v14497;

    // 0x1413c637a: imul r8, rcx
    r8 = t221;

    // 0x1413c637e: xor rax, rsi
    rax = t222;

    // 0x1413c638b: xor rcx, rax
    rcx = t223;

    // 0x1413c63a3: mov rdx, r9
    rdx = v15159;

    // 0x1413c63a6: xor rdx, rax
    rdx = t224;

    // 0x1413c63a9: imul rdx, rax
    rdx = t225;

    // 0x1413c63ad: mov rcx, rdx
    rcx = v15362;

    // 0x1413c63b0: shr rcx, 0x3c
    rcx = t226;

    // 0x1413c63b4: mov rdi, rdx
    rdi = v15362;

    // 0x1413c63b7: shr rdi, 0x20
    rdi = t227;

    // 0x1413c63bb: shr rdi, cl
    rdi = t228;

    // 0x1413c63be: xor rdi, rdx
    rdi = t229;

    // 0x1413c63c1: imul rdi, rax
    rdi = t230;

    // 0x1413c63c5: xor rdi, rsi
    rdi = t231;

    // 0x1413c63d2: xor rax, rdi
    rax = t232;

    // 0x1413c63ea: mov rdx, r9
    rdx = v15159;

    // 0x1413c63ed: xor rdx, rax
    rdx = t233;

    // 0x1413c63f0: imul rdx, rax
    rdx = t234;

    // 0x1413c63f4: mov rcx, rdx
    rcx = v15444;

    // 0x1413c63f7: shr rcx, 0x3c
    rcx = t235;

    // 0x1413c63fb: mov rdi, rdx
    rdi = v15444;

    // 0x1413c63fe: shr rdi, 0x20
    rdi = t236;

    // 0x1413c6402: shr rdi, cl
    rdi = t237;

    // 0x1413c6405: xor rdi, rdx
    rdi = t238;

    // 0x1413c6408: imul rdi, rax
    rdi = t239;

    // 0x1413c640c: xor rdi, rsi
    rdi = t240;

    // 0x1413c6419: xor rax, rdi
    rax = t241;

    // 0x1413c6423: sete r14b
    r14 = t242;

    // 0x1413c6435: xor r9, rax
    r9 = t243;

    // 0x1413c6438: imul r9, rax
    r9 = t244;

    // 0x1413c643c: mov rcx, r9
    rcx = v15526;

    // 0x1413c643f: shr rcx, 0x3c
    rcx = t245;

    // 0x1413c6443: mov rdx, r9
    rdx = v15526;

    // 0x1413c6446: shr rdx, 0x20
    rdx = t246;

    // 0x1413c644a: shr rdx, cl
    rdx = t247;

    // 0x1413c644d: xor rdx, r9
    rdx = t248;

    // 0x1413c6450: imul rdx, rax
    rdx = t249;

    // 0x1413c6454: xor rdx, rsi
    rdx = t250;

    // 0x1413c645e: mov rcx, rdx
    rcx = v15566;

    // 0x1413c6461: sub rcx, r13
    rcx = t251;

    // 0x1413c6464: mov r10, qword ptr [rbp - 0x170]
    r10 = v14461;

    // 0x1413c646b: sub rcx, r10
    rcx = t252;

    // 0x1413c646e: sub rcx, r8
    rcx = t253;

    // 0x1413c6471: mov r15, r8
    r15 = v15316;

    // 0x1413c647e: add rax, rcx
    rax = t254;

    // 0x1413c648b: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v5688;

    // 0x1413c6492: xor rdi, rdx
    rdi = v15624;

    // 0x1413c6499: mov rcx, rdi
    rcx = v15635;

    // 0x1413c64a0: mov rsi, rdi
    rsi = v15635;

    // 0x1413c64bb: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v7647;

    // 0x1413c64c2: xor rdx, rdi
    rdx = v15675;

    // 0x1413c64c9: mov rcx, rdx
    rcx = v15686;

    // 0x1413c64d0: mov r12, rdx
    r12 = v15686;

    // 0x1413c64d3: mov r9, rdx
    r9 = v15686;

    // 0x1413c64e4: mov r8, rsi
    r8 = v15717;

    // 0x1413c64f8: xor r11, rsi
    r11 = v15737;

    // 0x1413c64ff: mov rcx, r11
    rcx = v15746;

    // 0x1413c6506: mov rdx, r11
    rdx = v15746;

    // 0x1413c652f: xor rbx, rsi
    rbx = v15804;

    // 0x1413c6536: mov rcx, rbx
    rcx = v15813;

    // 0x1413c653d: mov rdi, rbx
    rdi = v15813;

    // 0x1413c6555: mov r9, qword ptr [rbp - 0x2e0]
    r9 = v14869;

    // 0x1413c6572: mov rdx, r8
    rdx = v15724;

    // 0x1413c6575: sub rdx, r13
    rdx = t255;

    // 0x1413c6578: sub rdx, r10
    rdx = t256;

    // 0x1413c657b: mov cl, byte ptr [rbp - 0x58]
    rcx = t257;

    // 0x1413c657e: and cl, byte ptr [rbp - 0x40]
    rcx = t258;

    // 0x1413c6581: and cl, r14b
    rcx = t259;

    // 0x1413c6584: movzx ecx, cl
    rcx = t260;

    // 0x1413c6587: mov r8, qword ptr [rbp - 0x30]
    r8 = v3032;

    // 0x1413c658b: and ecx, r8d
    rcx = t261;

    // 0x1413c658e: imul rax, rcx
    rax = t262;

    // 0x1413c6592: mov rsi, rcx
    rsi = v15936;

    // 0x1413c65a2: sub rdx, r15
    rdx = t263;

    // 0x1413c65a5: sub rdx, rax
    rdx = t264;

    // 0x1413c65b5: add rcx, rdx
    rcx = t265;

    // 0x1413c65b8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14476;

    // 0x1413c65bc: add rdx, qword ptr [rbp - 0x2b8]
    rdx = t266;

    // 0x1413c65c3: add rdx, r15
    rdx = t267;

    // 0x1413c65c6: add rdx, rax
    rdx = t268;

    // 0x1413c65d8: imul rcx, rax
    rcx = v15992;

    // 0x1413c65dc: mov r11, rax
    r11 = v16037;

    // 0x1413c65df: add rdx, rcx
    rdx = t269;

    // 0x1413c65f0: mov r13, qword ptr [rbp - 0x20]
    r13 = v2942;

    // 0x1413c65f7: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3162;

    // 0x1413c65fe: sub rdx, rax
    rdx = t270;

    // 0x1413c660b: add rcx, rdx
    rcx = t271;

    // 0x1413c661b: mov r8, qword ptr [rbp - 0xa0]
    r8 = v14399;

    // 0x1413c6622: mov r15, qword ptr [rbp - 0x98]
    r15 = v14433;

    // 0x1413c6629: or r8, r15
    r8 = t272;

    // 0x1413c662c: mov rax, r8
    rax = v16114;

    // 0x1413c662f: mov r9, r8
    r9 = v16114;

    // 0x1413c6632: mov r8, rsi
    r8 = v15947;

    // 0x1413c663c: or rax, rsi
    rax = t273;

    // 0x1413c663f: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4755;

    // 0x1413c6646: or rax, r12
    rax = t274;

    // 0x1413c6649: or rax, r11
    rax = t275;

    // 0x1413c664c: mov r10, qword ptr [rbp - 0x10]
    r10 = v15296;

    // 0x1413c6650: or rax, r10
    rax = t276;

    // 0x1413c6653: imul rcx, rax
    rcx = t277;

    // 0x1413c6657: mov rbx, rax
    rbx = v16163;

    // 0x1413c6661: add rdx, rcx
    rdx = t278;

    // 0x1413c666b: mov rcx, r9
    rcx = v16123;

    // 0x1413c6675: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3175;

    // 0x1413c667c: imul rcx, rsi
    rcx = t279;

    // 0x1413c6680: mov rax, rcx
    rax = v16221;

    // 0x1413c668d: imul rax, r14
    rax = t280;

    // 0x1413c6691: add rax, qword ptr [rbp - 0x198]
    rax = t281;

    // 0x1413c66a2: imul rcx, rdx
    rcx = t282;

    // 0x1413c66b8: add rdx, rcx
    rdx = t283;

    // 0x1413c66bb: add rsi, rcx
    rsi = t284;

    // 0x1413c66be: imul rdx, r10
    rdx = t285;

    // 0x1413c66c2: add rax, rdx
    rax = t286;

    // 0x1413c66c5: sub rsi, rdx
    rsi = t287;

    // 0x1413c66c8: mov rcx, r11
    rcx = v16048;

    // 0x1413c66cb: mov r14, r11
    r14 = v16048;

    // 0x1413c66d5: or rcx, r8
    rcx = t288;

    // 0x1413c66d8: imul rsi, rcx
    rsi = t289;

    // 0x1413c66dc: mov r11, rcx
    r11 = v16308;

    // 0x1413c66e6: add rsi, rax
    rsi = t290;

    // 0x1413c66f0: mov rcx, r9
    rcx = v16123;

    // 0x1413c66f3: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3104;

    // 0x1413c66fa: imul rcx, rsi
    rcx = t291;

    // 0x1413c6708: mov rax, rcx
    rax = v16355;

    // 0x1413c670b: imul rcx, rdx
    rcx = t292;

    // 0x1413c6712: imul rdx, rsi
    rdx = t293;

    // 0x1413c6716: mov rdi, rdx
    rdi = v16374;

    // 0x1413c672a: imul rax, r8
    rax = t294;

    // 0x1413c6738: imul rdx, rsi
    rdx = t295;

    // 0x1413c673c: imul rsi, r8
    rsi = t296;

    // 0x1413c6740: add rdx, rcx
    rdx = t297;

    // 0x1413c6743: add rsi, rcx
    rsi = t298;

    // 0x1413c6746: add rax, rdi
    rax = t299;

    // 0x1413c6749: imul rdx, r10
    rdx = t300;

    // 0x1413c674d: add rax, rdx
    rax = t301;

    // 0x1413c6750: sub rsi, rdx
    rsi = t302;

    // 0x1413c6753: imul rsi, r11
    rsi = t303;

    // 0x1413c6757: add rsi, rax
    rsi = t304;

    // 0x1413c6761: mov rdx, qword ptr [rbp - 0x2d8]
    rdx = v15411;

    // 0x1413c6768: or rdx, qword ptr [rbp - 0x2f0]
    rdx = t305;

    // 0x1413c677d: imul rcx, qword ptr [rbp - 0x160]
    rcx = t306;

    // 0x1413c678c: mov rax, qword ptr [rbp - 0x1e0]
    rax = v3085;

    // 0x1413c6793: imul rax, rbx
    rax = t307;

    // 0x1413c6797: add rax, rcx
    rax = t308;

    // 0x1413c67a1: or rdx, qword ptr [rbp - 0x2e8]
    rdx = t309;

    // 0x1413c67a8: setne al
    rax = t310;

    // 0x1413c67ab: mov rcx, qword ptr [rbp - 0x300]
    rcx = v14161;

    // 0x1413c67b2: or rcx, qword ptr [rbp - 0x308]
    rcx = t311;

    // 0x1413c67b9: mov bl, byte ptr [rbp - 0x188]
    rbx = t312;

    // 0x1413c67bf: or al, bl
    rax = t310;

    // 0x1413c67c3: or rcx, qword ptr [rbp - 0x2f8]
    rcx = t313;

    // 0x1413c67ca: setne dl
    rdx = t314;

    // 0x1413c67d7: and ecx, edx
    rcx = t315;

    // 0x1413c67d9: or ecx, r15d
    rcx = t316;

    // 0x1413c67dc: movzx eax, al
    rax = t317;

    // 0x1413c67df: and eax, ecx
    rax = t318;

    // 0x1413c67e1: mov ecx, dword ptr [rbp - 0x204]
    rcx = t219;

    // 0x1413c67e7: xor cl, 1
    rcx = t319;

    // 0x1413c67ea: or cl, bl
    rcx = t319;

    // 0x1413c67ec: movzx ecx, cl
    rcx = t320;

    // 0x1413c67ef: and ecx, eax
    rcx = t321;

    // 0x1413c67f1: or ecx, r14d
    rcx = t322;

    // 0x1413c67fe: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3227;

    // 0x1413c6809: imul rax, rcx
    rax = t323;

    // 0x1413c680d: add rax, rdx
    rax = t324;

    // 0x1413c6821: mov rax, qword ptr [rbp - 0x18]
    rax = v3383;

    // 0x1413c6825: mov rsi, rax
    rsi = v16680;

    // 0x1413c6836: mov r11, rax
    r11 = v16680;

    // 0x1413c683c: mov r9, rax
    r9 = v16692;

    // 0x1413c683f: add rdx, rsi
    rdx = v16684;

    // 0x1413c6842: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3240;

    // 0x1413c684d: add rcx, rdx
    rcx = v16699;

    // 0x1413c6850: mov eax, dword ptr [rbp - 0x208]
    rax = t325;

    // 0x1413c6856: and al, byte ptr [rbp - 2]
    rax = t326;

    // 0x1413c6859: movzx eax, al
    rax = t327;

    // 0x1413c685c: mov r10, qword ptr [rbp - 0x28]
    r10 = v14179;

    // 0x1413c6860: and r10d, eax
    r10 = t328;

    // 0x1413c6867: mov rax, qword ptr [rbp - 0x30]
    rax = v3032;

    // 0x1413c6878: or r10, rax
    r10 = t329;

    // 0x1413c687b: mov r14, r10
    r14 = v16778;

    // 0x1413c688c: mov rax, r10
    rax = v16787;

    // 0x1413c6892: mov r15, rax
    r15 = v16795;

    // 0x1413c689f: mov rax, r10
    rax = v16787;

    // 0x1413c68a6: add rdx, rax
    rdx = v16806;

    // 0x1413c68ad: mov rdi, r14
    rdi = v16818;

    // 0x1413c68b4: add rdi, rdx
    rdi = v16810;

    // 0x1413c68b7: add r15, r9
    r15 = v16697;

    // 0x1413c68c7: mov rax, r11
    rax = v16690;

    // 0x1413c68cd: mov r9, rax
    r9 = v16856;

    // 0x1413c68de: add rdx, rax
    rdx = v16865;

    // 0x1413c68e5: add rcx, rdx
    rcx = v16869;

    // 0x1413c68f6: mov rax, r10
    rax = v16787;

    // 0x1413c68fc: mov r10, rax
    r10 = v16897;

    // 0x1413c68ff: add rdx, r12
    rdx = v16889;

    // 0x1413c6906: add r14, rdx
    r14 = v16904;

    // 0x1413c6909: add r9, rax
    r9 = v16897;

    // 0x1413c690f: mov r12, qword ptr [rbp - 0x10]
    r12 = v15296;

    // 0x1413c691b: add r15, r9
    r15 = v16946;

    // 0x1413c6925: mov rax, r11
    rax = v16690;

    // 0x1413c692b: add rdx, r13
    rdx = v16966;

    // 0x1413c6932: add rsi, rdx
    rsi = v16977;

    // 0x1413c6935: add rax, r10
    rax = v16902;

    // 0x1413c693b: sub rax, r9
    rax = v16997;

    // 0x1413c693e: sbb rsi, rcx
    rsi = v17005;

    // 0x1413c6941: mov cl, byte ptr [rbp - 1]
    rcx = t330;

    // 0x1413c6944: and cl, byte ptr [rbp - 0x58]
    rcx = t331;

    // 0x1413c6947: and cl, byte ptr [rbp - 0x40]
    rcx = t332;

    // 0x1413c694a: movzx edx, cl
    rdx = t333;

    // 0x1413c694d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3032;

    // 0x1413c6951: and edx, ecx
    rdx = t334;

    // 0x1413c6953: mov r9, rdx
    r9 = v17052;

    // 0x1413c69a7: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10723;

    // 0x1413c69b3: mov rdx, rcx
    rdx = v17169;

    // 0x1413c69b6: or rdx, r9
    rdx = t335;

    // 0x1413c69c1: add rdx, r15
    rdx = v16950;

    // 0x1413c69d2: mov rax, qword ptr [rbp - 0x1d8]
    rax = v3130;

    // 0x1413c69d9: imul rax, qword ptr [rbp - 0xf8]
    rax = t336;

    // 0x1413c69e1: add rax, qword ptr [rbp - 0x170]
    rax = t337;

    // 0x1413c69f9: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3396;

    // 0x1413c6a00: mov rdx, rdi
    rdx = v17269;

    // 0x1413c6a03: xor rdx, rax
    rdx = v17267;

    // 0x1413c6a0a: mov rcx, rdx
    rcx = v17280;

    // 0x1413c6a11: mov rsi, rdx
    rsi = v17280;

    // 0x1413c6a2c: mov rdx, rdi
    rdx = v17269;

    // 0x1413c6a2f: xor rdx, rax
    rdx = v17320;

    // 0x1413c6a36: mov rcx, rdx
    rcx = v17331;

    // 0x1413c6a39: mov rdi, rdx
    rdi = v17331;

    // 0x1413c6a6c: mov rax, qword ptr [rbp - 0x398]
    rax = v3460;

    // 0x1413c6a83: imul r10, qword ptr [rbp - 0xa8]
    r10 = v17405;

    // 0x1413c6a8e: mov rax, qword ptr [rbp - 0x3a0]
    rax = v3266;

    // 0x1413c6a95: sub rax, r10
    rax = v17425;

    // 0x1413c6a98: mov rcx, rax
    rcx = v17427;

    // 0x1413c6aa3: add r10, rcx
    r10 = v17437;

    // 0x1413c6ab0: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2942;

    // 0x1413c6ab7: sub rdx, r10
    rdx = v17453;

    // 0x1413c6acf: add r10, rsi
    r10 = v17478;

    // 0x1413c6ad2: add rsi, rcx
    rsi = v17437;

    // 0x1413c6ad5: sub rax, rsi
    rax = v17427;

    // 0x1413c6ad8: mov r13, r12
    r13 = v16940;

    // 0x1413c6adb: or r13, qword ptr [rbp - 0xb0]
    r13 = t338;

    // 0x1413c6b27: mov r8, rdi
    r8 = v17574;

    // 0x1413c6b2a: xor r8, rsi
    r8 = v17581;

    // 0x1413c6b31: mov rcx, r8
    rcx = v17592;

    // 0x1413c6b38: mov r9, r8
    r9 = v17592;

    // 0x1413c6b3f: shr r9, cl
    r9 = v17607;

    // 0x1413c6b42: add r13, r10
    r13 = v17482;

    // 0x1413c6b56: mov r8, rdi
    r8 = v17574;

    // 0x1413c6b59: xor r8, rsi
    r8 = v17640;

    // 0x1413c6b60: mov rcx, r8
    rcx = v17651;

    // 0x1413c6b67: mov r10, r8
    r10 = v17651;

    // 0x1413c6b92: mov r10, rdi
    r10 = v17574;

    // 0x1413c6b95: xor r10, r8
    r10 = v17707;

    // 0x1413c6b9c: mov rcx, r10
    rcx = v17718;

    // 0x1413c6ba3: mov r11, r10
    r11 = v17718;

    // 0x1413c6bce: xor rdi, r8
    rdi = v17774;

    // 0x1413c6bd5: mov rcx, rdi
    rcx = v17783;

    // 0x1413c6bdc: mov r11, rdi
    r11 = v17783;

    // 0x1413c6be6: or r10, rsi
    r10 = v17700;

    // 0x1413c6c00: mov rdx, rbx
    rdx = v17451;

    // 0x1413c6c0d: or rcx, r10
    rcx = v17812;

    // 0x1413c6c14: mov rcx, qword ptr [rbp - 0x368]
    rcx = v6678;

    // 0x1413c6c1e: mov r9, qword ptr [rbp - 0x140]
    r9 = v5425;

    // 0x1413c6c2b: mov rcx, qword ptr [rbp - 0x128]
    rcx = v6794;

    // 0x1413c6c40: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6902;

    // 0x1413c6c68: mov r8, r9
    r8 = v17958;

    // 0x1413c6c6b: xor r8, rsi
    r8 = v17967;

    // 0x1413c6c72: mov rcx, r8
    rcx = v17978;

    // 0x1413c6c79: mov r10, r8
    r10 = v17978;

    // 0x1413c6c90: mov r14, r9
    r14 = v17958;

    // 0x1413c6c93: xor r14, r8
    r14 = v18014;

    // 0x1413c6c9a: mov rcx, r14
    rcx = v18025;

    // 0x1413c6ca1: mov r11, r14
    r11 = v18025;

    // 0x1413c6cc3: mov r8, r9
    r8 = v17958;

    // 0x1413c6cc6: xor r8, rsi
    r8 = v18076;

    // 0x1413c6ccd: mov rcx, r8
    rcx = v18087;

    // 0x1413c6cd4: mov r14, r8
    r14 = v18087;

    // 0x1413c6d02: or rsi, rcx
    rsi = v18118;

    // 0x1413c6d0f: xor r9, r8
    r9 = v18159;

    // 0x1413c6d16: mov rcx, r9
    rcx = v18168;

    // 0x1413c6d1d: mov r11, r9
    r11 = v18168;

    // 0x1413c6d3e: or rcx, rsi
    rcx = v18152;

    // 0x1413c6d45: mov rax, qword ptr [rbp - 0x348]
    rax = v8399;

    // 0x1413c6d6f: mov r8, rax
    r8 = v18273;

    // 0x1413c6d72: xor r8, rsi
    r8 = v18280;

    // 0x1413c6d79: mov rcx, r8
    rcx = v18291;

    // 0x1413c6d80: mov r10, r8
    r10 = v18291;

    // 0x1413c6d9b: mov r8, rax
    r8 = v18273;

    // 0x1413c6d9e: xor r8, rsi
    r8 = v18331;

    // 0x1413c6da5: mov rcx, r8
    rcx = v18342;

    // 0x1413c6dac: mov r11, r8
    r11 = v18342;

    // 0x1413c6dca: mov r14, rax
    r14 = v18273;

    // 0x1413c6dcd: xor r14, r8
    r14 = v18389;

    // 0x1413c6dd4: mov rcx, r14
    rcx = v18400;

    // 0x1413c6ddb: mov rsi, r14
    rsi = v18400;

    // 0x1413c6de2: shr rsi, cl
    rsi = v18415;

    // 0x1413c6e06: xor rax, r8
    rax = v18456;

    // 0x1413c6e0d: mov rcx, rax
    rcx = v18465;

    // 0x1413c6e14: mov r11, rax
    r11 = v18465;

    // 0x1413c6e2b: or rcx, r15
    rcx = v18431;

    // 0x1413c6e4b: or rsi, rcx
    rsi = v18503;

    // 0x1413c6e52: mov rax, qword ptr [rbp - 0x318]
    rax = v10337;

    // 0x1413c6e5c: mov r10, qword ptr [rbp - 0x148]
    r10 = v5461;

    // 0x1413c6e6e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10451;

    // 0x1413c6e7e: mov rcx, qword ptr [rbp - 0x290]
    rcx = v10559;

    // 0x1413c6e9b: mov r14, r10
    r14 = v18634;

    // 0x1413c6e9e: xor r14, rsi
    r14 = v18641;

    // 0x1413c6ea5: mov rcx, r14
    rcx = v18652;

    // 0x1413c6eac: mov r11, r14
    r11 = v18652;

    // 0x1413c6ec0: mov r15, r10
    r15 = v18634;

    // 0x1413c6ec3: xor r15, r8
    r15 = v18681;

    // 0x1413c6eca: mov rcx, r15
    rcx = v18692;

    // 0x1413c6ed1: mov r12, r15
    r12 = v18692;

    // 0x1413c6f03: mov r14, r10
    r14 = v18634;

    // 0x1413c6f06: xor r14, rsi
    r14 = v18759;

    // 0x1413c6f0d: mov rcx, r14
    rcx = v18770;

    // 0x1413c6f14: mov r15, r14
    r15 = v18770;

    // 0x1413c6f35: or rsi, r8
    rsi = v18752;

    // 0x1413c6f42: xor r10, r8
    r10 = v18833;

    // 0x1413c6f49: mov rcx, r10
    rcx = v18842;

    // 0x1413c6f50: mov r14, r10
    r14 = v18842;

    // 0x1413c6f78: or rcx, rsi
    rcx = v18826;

    // 0x1413c6f7f: mov rax, qword ptr [rbp - 0x320]
    rax = v9996;

    // 0x1413c6f8f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10125;

    // 0x1413c6f9a: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10267;

    // 0x1413c6fbb: mov r8, rax
    r8 = v18986;

    // 0x1413c6fbe: xor r8, rsi
    r8 = v18993;

    // 0x1413c6fc5: mov rcx, r8
    rcx = v19004;

    // 0x1413c6fcc: mov r9, r8
    r9 = v19004;

    // 0x1413c6fe7: mov r11, rax
    r11 = v18986;

    // 0x1413c6fea: xor r11, r8
    r11 = v19044;

    // 0x1413c6ff1: mov rcx, r11
    rcx = v19055;

    // 0x1413c6ff8: mov rsi, r11
    rsi = v19055;

    // 0x1413c7016: mov r14, rax
    r14 = v18986;

    // 0x1413c7019: xor r14, r8
    r14 = v19102;

    // 0x1413c7020: mov rcx, r14
    rcx = v19113;

    // 0x1413c7027: mov r11, r14
    r11 = v19113;

    // 0x1413c7052: xor rax, r8
    rax = v19169;

    // 0x1413c7059: mov rcx, rax
    rcx = v19178;

    // 0x1413c7060: mov r9, rax
    r9 = v19178;

    // 0x1413c7077: or rcx, r15
    rcx = v19144;

    // 0x1413c7098: or rsi, rcx
    rsi = v19216;

    // 0x1413c709f: mov rax, qword ptr [rbp - 0x358]
    rax = v9644;

    // 0x1413c70a9: mov rdi, qword ptr [rbp - 0x150]
    rdi = v5786;

    // 0x1413c70b9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9773;

    // 0x1413c70c4: mov rcx, qword ptr [rbp - 0x298]
    rcx = v9939;

    // 0x1413c70e4: mov r8, rdi
    r8 = v19348;

    // 0x1413c70e7: xor r8, rsi
    r8 = v19355;

    // 0x1413c70ee: mov rcx, r8
    rcx = v19366;

    // 0x1413c70f5: mov r14, r8
    r14 = v19366;

    // 0x1413c7110: mov r11, rdi
    r11 = v19348;

    // 0x1413c7113: xor r11, r8
    r11 = v19406;

    // 0x1413c711a: mov rcx, r11
    rcx = v19417;

    // 0x1413c7121: mov rsi, r11
    rsi = v19417;

    // 0x1413c7128: shr rsi, cl
    rsi = v19432;

    // 0x1413c714c: mov r14, rdi
    r14 = v19348;

    // 0x1413c714f: xor r14, r8
    r14 = v19473;

    // 0x1413c7156: mov rcx, r14
    rcx = v19484;

    // 0x1413c715d: mov r15, r14
    r15 = v19484;

    // 0x1413c7188: xor rdi, r8
    rdi = v19540;

    // 0x1413c718f: mov rcx, rdi
    rcx = v19549;

    // 0x1413c7196: mov r15, rdi
    r15 = v19549;

    // 0x1413c71a0: or r14, r11
    r14 = v19466;

    // 0x1413c71c1: or rcx, r14
    rcx = v19578;

    // 0x1413c71d1: mov r10, qword ptr [rbp - 0x2a0]
    r10 = v5506;

    // 0x1413c7203: mov rsi, r10
    rsi = v19706;

    // 0x1413c7206: xor rsi, r14
    rsi = v19713;

    // 0x1413c720d: mov rcx, rsi
    rcx = v19724;

    // 0x1413c7214: mov r11, rsi
    r11 = v19724;

    // 0x1413c722b: mov r15, r10
    r15 = v19706;

    // 0x1413c722e: xor r15, r8
    r15 = v19760;

    // 0x1413c7235: mov rcx, r15
    rcx = v19771;

    // 0x1413c723c: mov rsi, r15
    rsi = v19771;

    // 0x1413c725e: mov r14, r10
    r14 = v19706;

    // 0x1413c7261: xor r14, r8
    r14 = v19822;

    // 0x1413c7268: mov rcx, r14
    rcx = v19833;

    // 0x1413c726f: mov r15, r14
    r15 = v19833;

    // 0x1413c729d: or r11, rcx
    r11 = v19864;

    // 0x1413c72aa: xor r10, r8
    r10 = v19905;

    // 0x1413c72b1: mov rcx, r10
    rcx = v19914;

    // 0x1413c72b8: mov r14, r10
    r14 = v19914;

    // 0x1413c72e0: or rcx, r11
    rcx = v19898;

    // 0x1413c72e7: mov r8, qword ptr [rbp - 0x370]
    r8 = v9077;

    // 0x1413c7321: mov rsi, r8
    rsi = v20056;

    // 0x1413c7324: mov rax, r8
    rax = v20056;

    // 0x1413c7327: xor rsi, r11
    rsi = v20063;

    // 0x1413c732e: mov rcx, rsi
    rcx = v20076;

    // 0x1413c7335: mov r10, rsi
    r10 = v20076;

    // 0x1413c734c: mov r14, rax
    r14 = v20067;

    // 0x1413c734f: xor r14, r8
    r14 = v20112;

    // 0x1413c7356: mov rcx, r14
    rcx = v20123;

    // 0x1413c735d: mov rsi, r14
    rsi = v20123;

    // 0x1413c737f: mov r11, rax
    r11 = v20067;

    // 0x1413c7382: xor r11, r8
    r11 = v20174;

    // 0x1413c7389: mov rcx, r11
    rcx = v20185;

    // 0x1413c7390: mov r14, r11
    r14 = v20185;

    // 0x1413c73be: or r10, rcx
    r10 = v20216;

    // 0x1413c73cb: xor rax, r8
    rax = v20257;

    // 0x1413c73d2: mov rcx, rax
    rcx = v20266;

    // 0x1413c73d9: mov r11, rax
    r11 = v20266;

    // 0x1413c73fe: or rcx, r10
    rcx = v20250;

    // 0x1413c7428: sub rax, r13
    rax = v20379;

    // 0x1413c742b: imul rax, qword ptr [rbp - 0x138]
    rax = v20383;

    // 0x1413c7433: add rax, r13
    rax = v20391;

    // 0x1413c743d: mov r10, qword ptr [rbp - 0x178]
    r10 = v16123;

    // 0x1413c7444: mov rcx, r10
    rcx = v20414;

    // 0x1413c7447: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3279;

    // 0x1413c744e: imul rcx, rdi
    rcx = t339;

    // 0x1413c745c: mov rax, rcx
    rax = v20420;

    // 0x1413c745f: imul rax, rdx
    rax = t340;

    // 0x1413c7463: add rax, qword ptr [rbp - 0x110]
    rax = t341;

    // 0x1413c7474: imul rcx, rsi
    rcx = t342;

    // 0x1413c7482: imul rsi, rdi
    rsi = t343;

    // 0x1413c7486: imul rdi, rdx
    rdi = t344;

    // 0x1413c748a: add rsi, rcx
    rsi = t345;

    // 0x1413c748d: add rdi, rcx
    rdi = t346;

    // 0x1413c7490: mov rcx, rdi
    rcx = v20464;

    // 0x1413c7493: mov r9, qword ptr [rbp - 0x10]
    r9 = v15296;

    // 0x1413c7497: imul rsi, r9
    rsi = t347;

    // 0x1413c749b: add rax, rsi
    rax = t348;

    // 0x1413c749e: sub rcx, rsi
    rcx = t349;

    // 0x1413c74a1: mov r11, qword ptr [rbp - 0x108]
    r11 = v16308;

    // 0x1413c74a8: imul rcx, r11
    rcx = t350;

    // 0x1413c74ac: add rcx, rax
    rcx = t351;

    // 0x1413c74c4: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3292;

    // 0x1413c74cb: imul rdx, r8
    rdx = t352;

    // 0x1413c74cf: mov rsi, r10
    rsi = v20414;

    // 0x1413c74d2: imul rsi, r8
    rsi = t353;

    // 0x1413c74e0: mov rax, rsi
    rax = v20533;

    // 0x1413c74e3: imul rax, rdi
    rax = t354;

    // 0x1413c74e7: add rax, rdx
    rax = t355;

    // 0x1413c74ea: imul rsi, rcx
    rsi = t356;

    // 0x1413c74f8: imul rcx, r8
    rcx = t357;

    // 0x1413c7506: add rdx, rcx
    rdx = t358;

    // 0x1413c7509: mov rcx, r8
    rcx = v20525;

    // 0x1413c750c: imul rcx, rdi
    rcx = t359;

    // 0x1413c7510: add rdx, rsi
    rdx = t360;

    // 0x1413c7513: add rcx, rsi
    rcx = t361;

    // 0x1413c7516: imul rdx, r9
    rdx = t362;

    // 0x1413c751a: add rax, rdx
    rax = t363;

    // 0x1413c751d: sub rcx, rdx
    rcx = t364;

    // 0x1413c7520: imul rcx, r11
    rcx = t365;

    // 0x1413c7524: add rcx, rax
    rcx = t366;

    // 0x1413c752e: mov rcx, r10
    rcx = v20414;

    // 0x1413c7531: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v2792;

    // 0x1413c7538: imul rcx, r8
    rcx = t367;

    // 0x1413c7546: mov rax, rcx
    rax = v20642;

    // 0x1413c7549: imul rax, rdx
    rax = t368;

    // 0x1413c754d: add rax, qword ptr [rbp - 0xf0]
    rax = t369;

    // 0x1413c755e: imul rcx, rsi
    rcx = t370;

    // 0x1413c756c: imul rsi, r8
    rsi = t371;

    // 0x1413c757a: add rdi, rsi
    rdi = t372;

    // 0x1413c757d: mov rsi, r8
    rsi = v20640;

    // 0x1413c7580: imul rsi, rdx
    rsi = t373;

    // 0x1413c7584: add rdi, rcx
    rdi = t374;

    // 0x1413c7587: add rsi, rcx
    rsi = t375;

    // 0x1413c758a: imul rdi, r9
    rdi = t376;

    // 0x1413c758e: add rax, rdi
    rax = t377;

    // 0x1413c7591: sub rsi, rdi
    rsi = t378;

    // 0x1413c7594: imul rsi, r11
    rsi = t379;

    // 0x1413c7598: add rsi, rax
    rsi = t380;

    // 0x1413c75b0: mov r8, qword ptr [rbp - 0x1c8]
    r8 = v3305;

    // 0x1413c75b7: imul rdx, r8
    rdx = t381;

    // 0x1413c75bb: mov rsi, r10
    rsi = v20414;

    // 0x1413c75be: imul rsi, r8
    rsi = t382;

    // 0x1413c75cc: mov rax, rsi
    rax = v20761;

    // 0x1413c75cf: imul rax, rdi
    rax = t383;

    // 0x1413c75d3: add rax, rdx
    rax = t384;

    // 0x1413c75d6: imul rsi, rcx
    rsi = t385;

    // 0x1413c75e4: imul rcx, r8
    rcx = t386;

    // 0x1413c75e8: imul r8, rdi
    r8 = t387;

    // 0x1413c75ec: add rcx, rsi
    rcx = t388;

    // 0x1413c75ef: add r8, rsi
    r8 = t389;

    // 0x1413c75f2: imul rcx, r9
    rcx = t390;

    // 0x1413c75f6: add rax, rcx
    rax = t391;

    // 0x1413c75f9: sub r8, rcx
    r8 = t392;

    // 0x1413c75fc: imul r8, r11
    r8 = t393;

    // 0x1413c7600: add r8, rax
    r8 = t394;

    // 0x1413c760a: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3059;

    // 0x1413c7611: mov rcx, r10
    rcx = v20414;

    // 0x1413c7614: imul rcx, rdx
    rcx = t395;

    // 0x1413c7618: mov rax, rcx
    rax = v20858;

    // 0x1413c761b: mov r8, rcx
    r8 = v20858;

    // 0x1413c7628: imul rax, rdi
    rax = t396;

    // 0x1413c762c: add rax, qword ptr [rbp - 0x180]
    rax = t397;

    // 0x1413c763d: imul r8, rcx
    r8 = t398;

    // 0x1413c764b: imul rcx, rdx
    rcx = t399;

    // 0x1413c764f: imul rdx, rdi
    rdx = t400;

    // 0x1413c7653: add rcx, r8
    rcx = t401;

    // 0x1413c7656: add rdx, r8
    rdx = t402;

    // 0x1413c7659: imul rcx, r9
    rcx = t403;

    // 0x1413c765d: add rax, rcx
    rax = t404;

    // 0x1413c7660: sub rdx, rcx
    rdx = t405;

    // 0x1413c7663: imul rdx, r11
    rdx = t406;

    // 0x1413c7667: add rdx, rax
    rdx = t407;

    // 0x1413c767b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3331;

    // 0x1413c7682: mov rax, rcx
    rax = v20957;

    // 0x1413c7696: mov r9, rcx
    r9 = v20957;

    // 0x1413c7699: add rdx, rdi
    rdx = v20968;

    // 0x1413c769c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3318;

    // 0x1413c76a7: add rsi, rdx
    rsi = v20974;

    // 0x1413c76aa: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6221;

    // 0x1413c76b1: mov r8, rdi
    r8 = v20996;

    // 0x1413c76bd: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6287;

    // 0x1413c76c4: sbb r10, rdx
    r10 = v21008;

    // 0x1413c76c7: sub rax, rdi
    rax = v20961;

    // 0x1413c76ca: sbb rsi, rdx
    rsi = v20988;

    // 0x1413c76cd: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4755;

    // 0x1413c76e4: sub r8, rax
    r8 = v21000;

    // 0x1413c76e7: sbb r10, rsi
    r10 = v21012;

    // 0x1413c76ea: add r9, r8
    r9 = v21068;

    // 0x1413c76f4: mov rax, rcx
    rax = v20982;

    // 0x1413c7701: mov rcx, rax
    rcx = v21105;

    // 0x1413c7704: mov rax, qword ptr [rbp - 0x28]
    rax = v16738;

    // 0x1413c7710: mov rdx, r9
    rdx = v21084;

    // 0x1413c771b: sub r8, rdx
    r8 = v21068;

    // 0x1413c771e: sbb r10, rcx
    r10 = v21076;

    // 0x1413c7721: mov rax, qword ptr [rbp - 0x3b0]
    rax = v7095;

    // 0x1413c7731: mov rcx, qword ptr [rbp - 0x3a8]
    rcx = v7277;

    // 0x1413c774c: mov rdx, rax
    rdx = v21216;

    // 0x1413c774f: xor rdx, r11
    rdx = v21218;

    // 0x1413c7756: mov rcx, rdx
    rcx = v21229;

    // 0x1413c775d: mov r9, rdx
    r9 = v21229;

    // 0x1413c7774: mov r14, rax
    r14 = v21216;

    // 0x1413c7777: xor r14, rbx
    r14 = v21265;

    // 0x1413c777e: mov rcx, r14
    rcx = v21276;

    // 0x1413c7785: mov rdx, r14
    rdx = v21276;

    // 0x1413c77a7: mov rbx, rax
    rbx = v21216;

    // 0x1413c77aa: xor rbx, r11
    rbx = v21327;

    // 0x1413c77b1: mov rcx, rbx
    rcx = v21338;

    // 0x1413c77b8: mov r14, rbx
    r14 = v21338;

    // 0x1413c77e6: or r9, rcx
    r9 = v21369;

    // 0x1413c77f3: xor rax, r11
    rax = v21410;

    // 0x1413c77fa: mov rcx, rax
    rcx = v21419;

    // 0x1413c7801: mov rbx, rax
    rbx = v21419;

    // 0x1413c7822: or rax, r9
    rax = v21403;

    // 0x1413c7828: mov rcx, qword ptr [rbp - 0x350]
    rcx = v12323;

    // 0x1413c7838: mov rdx, qword ptr [rbp - 0x340]
    rdx = v12474;

    // 0x1413c7854: mov rbx, rdx
    rbx = v21524;

    // 0x1413c7857: xor rbx, r11
    rbx = v21526;

    // 0x1413c785e: mov rcx, rbx
    rcx = v21537;

    // 0x1413c7865: mov r9, rbx
    r9 = v21537;

    // 0x1413c7880: mov r14, rdx
    r14 = v21524;

    // 0x1413c7883: xor r14, r11
    r14 = v21577;

    // 0x1413c788a: mov rcx, r14
    rcx = v21588;

    // 0x1413c7891: mov rbx, r14
    rbx = v21588;

    // 0x1413c78af: mov r15, rdx
    r15 = v21524;

    // 0x1413c78b2: xor r15, r14
    r15 = v21635;

    // 0x1413c78b9: mov rcx, r15
    rcx = v21646;

    // 0x1413c78c0: mov r11, r15
    r11 = v21646;

    // 0x1413c78eb: xor rdx, rbx
    rdx = v21702;

    // 0x1413c78f2: mov rcx, rdx
    rcx = v21711;

    // 0x1413c78f9: mov r14, rdx
    r14 = v21711;

    // 0x1413c7910: or rcx, r12
    rcx = v21677;

    // 0x1413c792e: or rdx, rcx
    rdx = v21749;

    // 0x1413c793e: mov rax, qword ptr [rbp - 0x330]
    rax = v13032;

    // 0x1413c794e: mov rcx, qword ptr [rbp - 0x328]
    rcx = v13196;

    // 0x1413c7969: mov r14, rax
    r14 = v21864;

    // 0x1413c796c: xor r14, rbx
    r14 = v21866;

    // 0x1413c7973: mov rcx, r14
    rcx = v21877;

    // 0x1413c797a: mov r9, r14
    r9 = v21877;

    // 0x1413c798e: mov r12, rax
    r12 = v21864;

    // 0x1413c7991: xor r12, r15
    r12 = v21906;

    // 0x1413c7998: mov rcx, r12
    rcx = v21917;

    // 0x1413c799f: mov rdx, r12
    rdx = v21917;

    // 0x1413c79d1: mov r14, rax
    r14 = v21864;

    // 0x1413c79d4: xor r14, r9
    r14 = v21984;

    // 0x1413c79db: mov rcx, r14
    rcx = v21995;

    // 0x1413c79e2: mov r15, r14
    r15 = v21995;

    // 0x1413c7a03: or r9, rbx
    r9 = v21977;

    // 0x1413c7a10: xor rax, rbx
    rax = v22058;

    // 0x1413c7a17: mov rcx, rax
    rcx = v22067;

    // 0x1413c7a1e: mov r14, rax
    r14 = v22067;

    // 0x1413c7a41: or rax, r9
    rax = v22051;

    // 0x1413c7a63: mov edi, 0xffff
    rdi = 0xffff;

    // 0x1413c7a7b: mov r14, rax
    r14 = v22195;

    // 0x1413c7a7e: xor r14, r9
    r14 = v22197;

    // 0x1413c7a85: mov rcx, r14
    rcx = v22208;

    // 0x1413c7a8c: mov rdx, r14
    rdx = v22208;

    // 0x1413c7a93: shr rdx, cl
    rdx = v22223;

    // 0x1413c7aaa: mov rbx, rax
    rbx = v22195;

    // 0x1413c7aad: xor rbx, r9
    rbx = v22256;

    // 0x1413c7ab4: mov rcx, rbx
    rcx = v22267;

    // 0x1413c7abb: mov r14, rbx
    r14 = v22267;

    // 0x1413c7ae6: mov r14, rax
    r14 = v22195;

    // 0x1413c7ae9: xor r14, rbx
    r14 = v22323;

    // 0x1413c7af0: mov rcx, r14
    rcx = v22334;

    // 0x1413c7af7: mov r15, r14
    r15 = v22334;

    // 0x1413c7b22: xor rax, rbx
    rax = v22390;

    // 0x1413c7b29: mov rcx, rax
    rcx = v22399;

    // 0x1413c7b30: mov r15, rax
    r15 = v22399;

    // 0x1413c7b3a: or r14, r9
    r14 = v22316;

    // 0x1413c7b56: or rax, r14
    rax = v22428;

    // 0x1413c7b5c: mov rax, qword ptr [rbp - 0x3c8]
    rax = v7492;

    // 0x1413c7b6c: mov rcx, qword ptr [rbp - 0x3c0]
    rcx = v7618;

    // 0x1413c7b7a: mov rcx, rax
    rcx = v22511;

    // 0x1413c7b92: mov r14, rax
    r14 = v22529;

    // 0x1413c7b95: xor r14, r9
    r14 = v22531;

    // 0x1413c7b9c: mov rcx, r14
    rcx = v22542;

    // 0x1413c7ba3: mov rdx, r14
    rdx = v22542;

    // 0x1413c7bc4: mov r14, rax
    r14 = v22529;

    // 0x1413c7bc7: xor r14, r9
    r14 = v22597;

    // 0x1413c7bce: mov rcx, r14
    rcx = v22608;

    // 0x1413c7bd5: mov rbx, r14
    rbx = v22608;

    // 0x1413c7bf3: mov r15, rax
    r15 = v22529;

    // 0x1413c7bf6: xor r15, r14
    r15 = v22655;

    // 0x1413c7bfd: mov rcx, r15
    rcx = v22666;

    // 0x1413c7c04: mov r9, r15
    r9 = v22666;

    // 0x1413c7c18: xor r12, rbx
    r12 = 0x0;

    // 0x1413c7c2f: xor rax, rbx
    rax = v22722;

    // 0x1413c7c36: mov rcx, rax
    rcx = v22731;

    // 0x1413c7c3d: mov r14, rax
    r14 = v22731;

    // 0x1413c7c54: or rcx, r12
    rcx = v22697;

    // 0x1413c7c70: or rax, rcx
    rax = v22769;

    // 0x1413c7c86: mov rsi, qword ptr [rbp - 0x390]
    rsi = v11299;

    // 0x1413c7c8d: mov rbx, rsi
    rbx = v22836;

    // 0x1413c7c90: xor rbx, r9
    rbx = v22834;

    // 0x1413c7c97: mov rcx, rbx
    rcx = v22847;

    // 0x1413c7c9e: mov rax, rbx
    rax = v22847;

    // 0x1413c7cbc: mov r9, rsi
    r9 = v22836;

    // 0x1413c7cbf: xor r9, rdx
    r9 = v22894;

    // 0x1413c7cc6: mov rcx, r9
    rcx = v22905;

    // 0x1413c7ccd: mov rbx, r9
    rbx = v22905;

    // 0x1413c7cf8: mov rbx, rsi
    rbx = v22836;

    // 0x1413c7cfb: xor rbx, r9
    rbx = v22961;

    // 0x1413c7d02: mov rcx, rbx
    rcx = v22972;

    // 0x1413c7d09: mov r14, rbx
    r14 = v22972;

    // 0x1413c7d34: xor rsi, rbx
    rsi = v23028;

    // 0x1413c7d37: imul rsi, rbx
    rsi = 0x28cf1bb3fe2dedf9;

    // 0x1413c7d3b: mov rcx, rsi
    rcx = v23037;

    // 0x1413c7d42: mov r14, rsi
    r14 = v23037;

    // 0x1413c7d4c: or r9, rdx
    r9 = v22954;

    // 0x1413c7d68: or rax, r9
    rax = v23066;

    // 0x1413c7d7e: and r11, rax
    r11 = v23131;

    // 0x1413c7d81: or r11, rcx
    r11 = 0xffffffffffffffff;

    // 0x1413c7d84: mov rax, qword ptr [rbp - 0x3f0]
    rax = v6418;

    // 0x1413c7d94: mov rcx, qword ptr [rbp - 0x3e8]
    rcx = v6589;

    // 0x1413c7daf: mov rdx, rax
    rdx = v23187;

    // 0x1413c7db2: xor rdx, rbx
    rdx = v23189;

    // 0x1413c7db9: mov rcx, rdx
    rcx = v23200;

    // 0x1413c7dc0: mov r9, rdx
    r9 = v23200;

    // 0x1413c7dd7: mov r15, rax
    r15 = v23187;

    // 0x1413c7dda: xor r15, r14
    r15 = v23236;

    // 0x1413c7de1: mov rcx, r15
    rcx = v23247;

    // 0x1413c7de8: mov rdx, r15
    rdx = v23247;

    // 0x1413c7e0a: mov r14, rax
    r14 = v23187;

    // 0x1413c7e0d: xor r14, rbx
    r14 = v23298;

    // 0x1413c7e14: mov rcx, r14
    rcx = v23309;

    // 0x1413c7e1b: mov r15, r14
    r15 = v23309;

    // 0x1413c7e39: xor r15, rdx
    r15 = 0xc834509805a91f27;

    // 0x1413c7e49: or r9, rcx
    r9 = v23340;

    // 0x1413c7e4c: movabs rbx, 0x688cdcc49ddcb591
    rbx = 0x688cdcc49ddcb591;

    // 0x1413c7e56: xor rax, rbx
    rax = v23381;

    // 0x1413c7e5d: mov rcx, rax
    rcx = v23390;

    // 0x1413c7e60: shr rcx, 0x3c
    rcx = 0xd;

    // 0x1413c7e64: mov r14, rax
    r14 = v23390;

    // 0x1413c7e75: xor r14, rdx
    r14 = 0x906a120b741c007a;

    // 0x1413c7e87: or rax, r9
    rax = v23374;

    // 0x1413c7e8a: sete dl
    rdx = 0x1;

    // 0x1413c7e8d: mov rax, qword ptr [rbp - 0x380]
    rax = v12681;

    // 0x1413c7e94: shl al, 3
    rax = 0x0;

    // 0x1403b03a1: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x3;
    *(uint64_t*)0x7fff001fee38 = 0x1403b03a6;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t408;
    *(uint8_t*)0x7fff001fee4e = t409;
    *(uint8_t*)0x7fff001fee4d = t410;
    *(uint8_t*)0x7fff001fee4c = t411;
    *(uint8_t*)0x7fff001fee4b = t412;
    *(uint8_t*)0x7fff001fee4a = t413;
    *(uint8_t*)0x7fff001fee49 = t414;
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
    *(uint8_t*)0x7fff001fee77 = t415;
    *(uint8_t*)0x7fff001fee76 = t416;
    *(uint8_t*)0x7fff001fee75 = t417;
    *(uint8_t*)0x7fff001fee74 = t418;
    *(uint8_t*)0x7fff001fee73 = t419;
    *(uint8_t*)0x7fff001fee72 = t420;
    *(uint8_t*)0x7fff001fee71 = t421;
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
    *(uint8_t*)0x7fff001fee97 = t422;
    *(uint8_t*)0x7fff001fee96 = t423;
    *(uint8_t*)0x7fff001fee95 = t424;
    *(uint8_t*)0x7fff001fee94 = t425;
    *(uint8_t*)0x7fff001fee93 = t426;
    *(uint8_t*)0x7fff001fee92 = t427;
    *(uint8_t*)0x7fff001fee91 = t428;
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
    *(uint8_t*)0x7fff001feecf = t429;
    *(uint8_t*)0x7fff001feece = t430;
    *(uint8_t*)0x7fff001feecd = t431;
    *(uint8_t*)0x7fff001feecc = t432;
    *(uint8_t*)0x7fff001feecb = t433;
    *(uint8_t*)0x7fff001feeca = t434;
    *(uint8_t*)0x7fff001feec9 = t435;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t436;
    *(uint8_t*)0x7fff001fee26 = t437;
    *(uint8_t*)0x7fff001fee25 = t438;
    *(uint8_t*)0x7fff001fee24 = t439;
    *(uint8_t*)0x7fff001fee23 = t440;
    *(uint8_t*)0x7fff001fee22 = t441;
    *(uint8_t*)0x7fff001fee21 = t442;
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
    *(uint8_t*)0x7fff001fef2f = t443;
    *(uint8_t*)0x7fff001fef2e = t444;
    *(uint8_t*)0x7fff001fef2d = t445;
    *(uint8_t*)0x7fff001fef2c = t446;
    *(uint8_t*)0x7fff001fef2b = t447;
    *(uint8_t*)0x7fff001fef2a = t448;
    *(uint8_t*)0x7fff001fef29 = t449;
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
    *(uint8_t*)0x7fff001fef3f = t450;
    *(uint8_t*)0x7fff001fef3e = t451;
    *(uint8_t*)0x7fff001fef3d = t452;
    *(uint8_t*)0x7fff001fef3c = t453;
    *(uint8_t*)0x7fff001fef3b = t454;
    *(uint8_t*)0x7fff001fef3a = t455;
    *(uint8_t*)0x7fff001fef39 = t456;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t457;
    *(uint8_t*)0x7fff001fef46 = t458;
    *(uint8_t*)0x7fff001fef45 = t459;
    *(uint8_t*)0x7fff001fef44 = t460;
    *(uint8_t*)0x7fff001fef43 = t461;
    *(uint8_t*)0x7fff001fef42 = t462;
    *(uint8_t*)0x7fff001fef41 = t463;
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
    *(uint8_t*)0x7fff001fef67 = t464;
    *(uint8_t*)0x7fff001fef66 = t465;
    *(uint8_t*)0x7fff001fef65 = t466;
    *(uint8_t*)0x7fff001fef64 = t467;
    *(uint8_t*)0x7fff001fef63 = t468;
    *(uint8_t*)0x7fff001fef62 = t469;
    *(uint8_t*)0x7fff001fef61 = t470;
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
    *(uint8_t*)0x7fff001fef97 = t471;
    *(uint8_t*)0x7fff001fef96 = t472;
    *(uint8_t*)0x7fff001fef95 = t473;
    *(uint8_t*)0x7fff001fef94 = t474;
    *(uint8_t*)0x7fff001fef93 = t475;
    *(uint8_t*)0x7fff001fef92 = t476;
    *(uint8_t*)0x7fff001fef91 = t477;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t478;
    *(uint8_t*)0x7fff001fef9e = t479;
    *(uint8_t*)0x7fff001fef9d = t480;
    *(uint8_t*)0x7fff001fef9c = t481;
    *(uint8_t*)0x7fff001fef9b = t482;
    *(uint8_t*)0x7fff001fef9a = t483;
    *(uint8_t*)0x7fff001fef99 = t484;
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
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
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

    // 0x1403b03b0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400f85f6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x8e;
    *(uint8_t*)0x7fff001fee46 = 0x65;
    *(uint8_t*)0x7fff001fee45 = 0xbe;
    *(uint8_t*)0x7fff001fee44 = 0x4;
    *(uint8_t*)0x7fff001fee43 = 0xa2;
    *(uint8_t*)0x7fff001fee42 = 0x52;
    *(uint8_t*)0x7fff001fee41 = 0x58;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400f8607: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xa6;
    *(uint8_t*)0x7fff001fefde = 0xf9;
    *(uint8_t*)0x7fff001fefdd = 0x41;
    *(uint8_t*)0x7fff001fefdc = 0x64;
    *(uint8_t*)0x7fff001fefdb = 0x11;
    *(uint8_t*)0x7fff001fefda = 0x72;
    *(uint8_t*)0x7fff001fefd9 = 0x92;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413c4033: push rbp
    *(uint8_t*)0x7fff001fee37 = t464;
    *(uint8_t*)0x7fff001fee36 = t465;
    *(uint8_t*)0x7fff001fee35 = t466;
    *(uint8_t*)0x7fff001fee34 = t467;
    *(uint8_t*)0x7fff001fee33 = t468;
    *(uint8_t*)0x7fff001fee32 = t469;
    *(uint8_t*)0x7fff001fee31 = t470;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413c4046: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t492;
    *(uint8_t*)0x7fff001fec66 = t493;
    *(uint8_t*)0x7fff001fec65 = t494;
    *(uint8_t*)0x7fff001fec64 = t495;
    *(uint8_t*)0x7fff001fec63 = t496;
    *(uint8_t*)0x7fff001fec62 = t497;
    *(uint8_t*)0x7fff001fec61 = t498;
    *(uint64_t*)0x7fff001fec60 = v2792;

    // 0x1413c4065: mov ecx, r11d
    *(bytes<0>*)<sym> = t499;

    // 0x1413c4068: and ecx, r14d
    *(bytes<0>*)<sym> = t500;

    // 0x1413c4070: lea edx, [r11 + rsi]
    *(bytes<0>*)<sym> = t501;

    // 0x1413c4074: and edx, r14d
    *(bytes<0>*)<sym> = t502;

    // 0x1413c407e: mov ebx, eax
    *(bytes<0>*)<sym> = t503;

    // 0x1413c4080: and ebx, r14d
    *(bytes<0>*)<sym> = t504;

    // 0x1413c4085: cmp ecx, edx
    *(bytes<0>*)<sym> = t505;

    // 0x1413c408b: lea ecx, [rax + r14]
    *(bytes<0>*)<sym> = t506;

    // 0x1413c408f: add ecx, edi
    *(bytes<0>*)<sym> = t507;

    // 0x1413c4094: and r8d, r14d
    *(bytes<0>*)<sym> = t508;

    // 0x1413c40a1: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t509;
    *(uint8_t*)0x7fff001fed46 = t510;
    *(uint8_t*)0x7fff001fed45 = t511;
    *(uint8_t*)0x7fff001fed44 = t512;
    *(uint8_t*)0x7fff001fed43 = t513;
    *(uint8_t*)0x7fff001fed42 = t514;
    *(uint8_t*)0x7fff001fed41 = t515;
    *(uint64_t*)0x7fff001fed40 = v2809;

    // 0x1413c40ac: cmp ebx, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x1413c40c3: movzx edi, dil
    *(bytes<0>*)<sym> = t517;
    *(bytes<0>*)<sym> = t518;

    // 0x1413c40e5: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2942;

    // 0x1413c40e9: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x2d7ec72819bd5b03;

    // 0x1413c40fd: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x2d7ec72819bd5b04;

    // 0x1413c4113: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3032;

    // 0x1413c412d: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t519;
    *(uint8_t*)0x7fff001fecd6 = t520;
    *(uint8_t*)0x7fff001fecd5 = t521;
    *(uint8_t*)0x7fff001fecd4 = t522;
    *(uint8_t*)0x7fff001fecd3 = t523;
    *(uint8_t*)0x7fff001fecd2 = t524;
    *(uint8_t*)0x7fff001fecd1 = t525;
    *(uint64_t*)0x7fff001fecd0 = v3059;

    // 0x1413c414a: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = t526;
    *(uint8_t*)0x7fff001fec56 = t527;
    *(uint8_t*)0x7fff001fec55 = t528;
    *(uint8_t*)0x7fff001fec54 = t529;
    *(uint8_t*)0x7fff001fec53 = t530;
    *(uint8_t*)0x7fff001fec52 = t531;
    *(uint8_t*)0x7fff001fec51 = t532;
    *(uint64_t*)0x7fff001fec50 = v3085;

    // 0x1413c4156: mov qword ptr [rbp - 0x1e8], r9
    *(uint8_t*)0x7fff001fec4f = t533;
    *(uint8_t*)0x7fff001fec4e = t534;
    *(uint8_t*)0x7fff001fec4d = t535;
    *(uint8_t*)0x7fff001fec4c = t536;
    *(uint8_t*)0x7fff001fec4b = t537;
    *(uint8_t*)0x7fff001fec4a = t538;
    *(uint8_t*)0x7fff001fec49 = t539;
    *(uint64_t*)0x7fff001fec48 = v3104;

    // 0x1413c4176: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = t540;
    *(uint8_t*)0x7fff001fec5e = t541;
    *(uint8_t*)0x7fff001fec5d = t542;
    *(uint8_t*)0x7fff001fec5c = t543;
    *(uint8_t*)0x7fff001fec5b = t544;
    *(uint8_t*)0x7fff001fec5a = t545;
    *(uint8_t*)0x7fff001fec59 = t546;
    *(uint64_t*)0x7fff001fec58 = v3130;

    // 0x1413c4181: mov qword ptr [rbp - 0x2b8], r8
    *(uint8_t*)0x7fff001feb7f = 0x8e;
    *(uint8_t*)0x7fff001feb7e = 0x65;
    *(uint8_t*)0x7fff001feb7d = 0xbe;
    *(uint8_t*)0x7fff001feb7c = 0x4;
    *(uint8_t*)0x7fff001feb7b = 0xa2;
    *(uint8_t*)0x7fff001feb7a = 0x52;
    *(uint8_t*)0x7fff001feb79 = 0x58;
    *(uint64_t*)0x7fff001feb78 = v3149;

    // 0x1413c418d: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t547;
    *(uint8_t*)0x7fff001fed2e = t548;
    *(uint8_t*)0x7fff001fed2d = t549;
    *(uint8_t*)0x7fff001fed2c = t550;
    *(uint8_t*)0x7fff001fed2b = t551;
    *(uint8_t*)0x7fff001fed2a = t552;
    *(uint8_t*)0x7fff001fed29 = t553;
    *(uint64_t*)0x7fff001fed28 = v3162;

    // 0x1413c4199: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v3175;

    // 0x1413c41a5: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3188;

    // 0x1413c41ae: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3201;

    // 0x1413c41bd: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t554;
    *(uint8_t*)0x7fff001fed86 = t555;
    *(uint8_t*)0x7fff001fed85 = t556;
    *(uint8_t*)0x7fff001fed84 = t557;
    *(uint8_t*)0x7fff001fed83 = t558;
    *(uint8_t*)0x7fff001fed82 = t559;
    *(uint8_t*)0x7fff001fed81 = t560;
    *(uint64_t*)0x7fff001fed80 = v3214;

    // 0x1413c41cc: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3227;

    // 0x1413c41db: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3240;

    // 0x1413c41ea: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x40;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x3d;
    *(uint64_t*)0x7fff001fec30 = v3253;

    // 0x1413c41f9: mov qword ptr [rbp - 0x3a0], r8
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v3266;

    // 0x1413c4208: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t561;
    *(uint8_t*)0x7fff001fecde = t562;
    *(uint8_t*)0x7fff001fecdd = t563;
    *(uint8_t*)0x7fff001fecdc = t564;
    *(uint8_t*)0x7fff001fecdb = t565;
    *(uint8_t*)0x7fff001fecda = t566;
    *(uint8_t*)0x7fff001fecd9 = t567;
    *(uint64_t*)0x7fff001fecd8 = v3279;

    // 0x1413c4217: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t568;
    *(uint8_t*)0x7fff001fed56 = t569;
    *(uint8_t*)0x7fff001fed55 = t570;
    *(uint8_t*)0x7fff001fed54 = t571;
    *(uint8_t*)0x7fff001fed53 = t572;
    *(uint8_t*)0x7fff001fed52 = t573;
    *(uint8_t*)0x7fff001fed51 = t574;
    *(uint64_t*)0x7fff001fed50 = v3292;

    // 0x1413c4226: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = t575;
    *(uint8_t*)0x7fff001fec6e = t576;
    *(uint8_t*)0x7fff001fec6d = t577;
    *(uint8_t*)0x7fff001fec6c = t578;
    *(uint8_t*)0x7fff001fec6b = t579;
    *(uint8_t*)0x7fff001fec6a = t580;
    *(uint8_t*)0x7fff001fec69 = t581;
    *(uint64_t*)0x7fff001fec68 = v3305;

    // 0x1413c4235: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v3318;

    // 0x1413c4244: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3331;

    // 0x1413c4253: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = t582;
    *(uint8_t*)0x7fff001fec46 = t583;
    *(uint8_t*)0x7fff001fec45 = t584;
    *(uint8_t*)0x7fff001fec44 = t585;
    *(uint8_t*)0x7fff001fec43 = t586;
    *(uint8_t*)0x7fff001fec42 = t587;
    *(uint8_t*)0x7fff001fec41 = t588;
    *(uint64_t*)0x7fff001fec40 = v3344;

    // 0x1413c4262: mov qword ptr [rbp - 0x1f8], r8
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3357;

    // 0x1413c4271: mov qword ptr [rbp - 0x430], r8
    *(uint8_t*)0x7fff001fea07 = 0x0;
    *(uint8_t*)0x7fff001fea06 = 0x0;
    *(uint8_t*)0x7fff001fea05 = 0x0;
    *(uint8_t*)0x7fff001fea04 = 0x0;
    *(uint8_t*)0x7fff001fea03 = 0x0;
    *(uint8_t*)0x7fff001fea02 = 0x0;
    *(uint8_t*)0x7fff001fea01 = 0x0;
    *(uint64_t*)0x7fff001fea00 = v3370;

    // 0x1413c4280: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3383;

    // 0x1413c429e: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x7ffff;

    // 0x1413c42b4: mov qword ptr [rbp - 0x398], r8
    *(uint8_t*)0x7fff001fea9f = 0x0;
    *(uint8_t*)0x7fff001fea9e = 0x0;
    *(uint8_t*)0x7fff001fea9d = 0x0;
    *(uint8_t*)0x7fff001fea9c = 0x0;
    *(uint8_t*)0x7fff001fea9b = 0xff;
    *(uint8_t*)0x7fff001fea9a = 0xff;
    *(uint8_t*)0x7fff001fea99 = 0xff;
    *(uint64_t*)0x7fff001fea98 = v3460;

    // 0x1413c42e3: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xf0020000;

    // 0x1413c42f7: add edx, r11d
    *(bytes<0>*)<sym> = t589;

    // 0x1413c42fa: and edx, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x1413c42ff: cmp esi, edx
    *(bytes<0>*)<sym> = t591;

    // 0x1413c4307: add eax, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x1413c430e: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xfffffff9;

    // 0x1413c431e: lea esi, [rax + rdi]
    *(bytes<0>*)<sym> = t593;

    // 0x1413c432b: and r8d, r14d
    *(bytes<0>*)<sym> = t594;

    // 0x1413c432e: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t595;

    // 0x1413c4338: cmp edi, r8d
    *(bytes<0>*)<sym> = t596;

    // 0x1413c4342: movzx eax, al
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x1413c43c7: mov qword ptr [rbp - 0x100], r15
    *(uint64_t*)0x7fff001fed30 = v3396;

    // 0x1413c43f0: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3863;

    // 0x1413c443f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c447f: mov qword ptr [rbp - 0x420], rax
    *(uint8_t*)0x7fff001fea17 = 0x0;
    *(uint8_t*)0x7fff001fea16 = 0x0;
    *(uint8_t*)0x7fff001fea15 = 0x0;
    *(uint8_t*)0x7fff001fea14 = 0x0;
    *(uint8_t*)0x7fff001fea13 = 0x0;
    *(uint8_t*)0x7fff001fea12 = 0x0;
    *(uint8_t*)0x7fff001fea11 = 0x0;
    *(uint64_t*)0x7fff001fea10 = v4108;

    // 0x1413c4514: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4144;

    // 0x1413c453f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4291;

    // 0x1413c45b3: mov dword ptr [rdi + rax], esi
    *(uint32_t*)0x7fff001feb60 = 0x564ea3fa;

    // 0x1413c4691: mov qword ptr [rbp - 0x2b0], r12
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x7f;
    *(uint8_t*)0x7fff001feb84 = 0xff;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x1f;
    *(uint8_t*)0x7fff001feb81 = 0xee;
    *(uint64_t*)0x7fff001feb80 = v2673;

    // 0x1413c46d9: mov qword ptr [rbp - 0x198], rdx
    *(uint64_t*)0x7fff001fec98 = v4478;

    // 0x1413c46ee: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4830;

    // 0x1413c4706: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x8d;
    *(uint8_t*)0x7fff001fedae = 0x7b;
    *(uint8_t*)0x7fff001fedad = 0xc2;
    *(uint8_t*)0x7fff001fedac = 0xd5;
    *(uint64_t*)0x7fff001feda8 = v4881;

    // 0x1413c4715: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4755;

    // 0x1413c4736: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v4947;

    // 0x1413c4775: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5037;

    // 0x1413c479d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5077;

    // 0x1413c47d0: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5137;

    // 0x1413c47e9: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t599;
    *(uint8_t*)0x7fff001fed26 = t600;
    *(uint8_t*)0x7fff001fed25 = t601;
    *(uint8_t*)0x7fff001fed24 = t602;
    *(uint8_t*)0x7fff001fed23 = t603;
    *(uint8_t*)0x7fff001fed22 = t604;
    *(uint8_t*)0x7fff001fed21 = t605;
    *(uint64_t*)0x7fff001fed20 = v5161;

    // 0x1413c47f4: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v5176;

    // 0x1413c4804: mov ecx, eax
    *(bytes<0>*)<sym> = t606;

    // 0x1413c4806: and ecx, ebx
    *(bytes<0>*)<sym> = t607;

    // 0x1413c4808: lea esi, [rax + 4]
    *(bytes<0>*)<sym> = t608;

    // 0x1413c480b: and esi, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x1413c4814: mov edi, edx
    *(bytes<0>*)<sym> = t610;

    // 0x1413c4816: and edi, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x1413c4818: cmp esi, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1413c481a: adc edx, 0
    *(bytes<0>*)<sym> = t613;

    // 0x1413c482b: and ecx, ebx
    *(bytes<0>*)<sym> = t614;

    // 0x1413c4834: cmp ecx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x1413c4839: movzx ecx, dl
    *(bytes<0>*)<sym> = t616;
    *(bytes<0>*)<sym> = t617;

    // 0x1413c485e: mov qword ptr [rbp - 0x450], rdx
    *(uint8_t*)0x7fff001fe9e7 = 0x0;
    *(uint8_t*)0x7fff001fe9e6 = 0x0;
    *(uint8_t*)0x7fff001fe9e5 = 0x0;
    *(uint8_t*)0x7fff001fe9e4 = 0x0;
    *(uint8_t*)0x7fff001fe9e3 = 0x0;
    *(uint8_t*)0x7fff001fe9e2 = 0x0;
    *(uint8_t*)0x7fff001fe9e1 = 0x0;
    *(uint64_t*)0x7fff001fe9e0 = v5353;

    // 0x1413c486c: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v5373;

    // 0x1413c487f: mov dword ptr [rbp - 0x24c], eax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint32_t*)0x7fff001febe4 = 0x0;

    // 0x1413c488e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5425;

    // 0x1413c48a6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5461;

    // 0x1413c48c7: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v5506;

    // 0x1413c48f7: mov qword ptr [rbp - 0x440], rcx
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0x0;
    *(uint8_t*)0x7fff001fe9f2 = 0x0;
    *(uint8_t*)0x7fff001fe9f1 = 0x0;
    *(uint64_t*)0x7fff001fe9f0 = v5567;

    // 0x1413c4987: sub qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t618;
    *(uint8_t*)0x7fff001fed96 = t619;
    *(uint8_t*)0x7fff001fed95 = t620;
    *(uint8_t*)0x7fff001fed94 = t621;
    *(uint8_t*)0x7fff001fed93 = t622;
    *(uint8_t*)0x7fff001fed92 = t623;
    *(uint8_t*)0x7fff001fed91 = t624;
    *(uint64_t*)0x7fff001fed90 = t69;

    // 0x1413c4991: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t625;
    *(uint8_t*)0x7fff001fedde = t626;
    *(uint8_t*)0x7fff001feddd = t627;
    *(uint8_t*)0x7fff001feddc = t628;
    *(uint8_t*)0x7fff001feddb = t629;
    *(uint8_t*)0x7fff001fedda = t630;
    *(uint8_t*)0x7fff001fedd9 = t631;
    *(uint64_t*)0x7fff001fedd8 = v5765;

    // 0x1413c499f: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5786;

    // 0x1413c49ae: mov qword ptr [rbp - 0x428], r9
    *(uint8_t*)0x7fff001fea0f = 0x0;
    *(uint8_t*)0x7fff001fea0e = 0x0;
    *(uint8_t*)0x7fff001fea0d = 0x0;
    *(uint8_t*)0x7fff001fea0c = 0x0;
    *(uint8_t*)0x7fff001fea0b = 0x0;
    *(uint8_t*)0x7fff001fea0a = 0x0;
    *(uint8_t*)0x7fff001fea09 = 0x0;
    *(uint64_t*)0x7fff001fea08 = v5808;

    // 0x1413c49c7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c49d0: mov dword ptr [rbp - 0x238], eax
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x1;
    *(uint32_t*)0x7fff001febf8 = 0x1;

    // 0x1413c49e6: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v5688;

    // 0x1413c4a25: mov qword ptr [rbp - 0x138], r10
    *(uint64_t*)0x7fff001fecf8 = v5833;

    // 0x1413c4a38: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4a41: mov dword ptr [rbp - 0x234], ecx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint32_t*)0x7fff001febfc = 0x1;

    // 0x1413c4a7d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4a84: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1413c4a8f: mov qword ptr [rbp - 0x458], rax
    *(uint8_t*)0x7fff001fe9df = 0x0;
    *(uint8_t*)0x7fff001fe9de = 0x0;
    *(uint8_t*)0x7fff001fe9dd = 0x0;
    *(uint8_t*)0x7fff001fe9dc = 0x0;
    *(uint8_t*)0x7fff001fe9db = 0x0;
    *(uint8_t*)0x7fff001fe9da = 0x0;
    *(uint8_t*)0x7fff001fe9d9 = 0x0;
    *(uint64_t*)0x7fff001fe9d8 = v6072;

    // 0x1413c4a9d: mov qword ptr [rbp - 0x438], rcx
    *(uint8_t*)0x7fff001fe9ff = 0x0;
    *(uint8_t*)0x7fff001fe9fe = 0x0;
    *(uint8_t*)0x7fff001fe9fd = 0x0;
    *(uint8_t*)0x7fff001fe9fc = 0x0;
    *(uint8_t*)0x7fff001fe9fb = 0x0;
    *(uint8_t*)0x7fff001fe9fa = 0x0;
    *(uint8_t*)0x7fff001fe9f9 = 0x0;
    *(uint64_t*)0x7fff001fe9f8 = v6092;

    // 0x1413c4ab0: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint8_t*)0x7fff001febe0 = 0x0;
    *(uint32_t*)0x7fff001febe0 = 0x0;

    // 0x1413c4acf: mov qword ptr [rbp - 0x448], rax
    *(uint8_t*)0x7fff001fe9ef = 0x0;
    *(uint8_t*)0x7fff001fe9ee = 0x0;
    *(uint8_t*)0x7fff001fe9ed = 0x0;
    *(uint8_t*)0x7fff001fe9ec = 0x0;
    *(uint8_t*)0x7fff001fe9eb = 0x0;
    *(uint8_t*)0x7fff001fe9ea = 0x0;
    *(uint8_t*)0x7fff001fe9e9 = 0x0;
    *(uint64_t*)0x7fff001fe9e8 = v6169;

    // 0x1413c4b2c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6291;

    // 0x1413c4b56: mov qword ptr [rbp - 0x3f8], rdi
    *(uint8_t*)0x7fff001fea3f = 0x0;
    *(uint8_t*)0x7fff001fea3e = 0x0;
    *(uint8_t*)0x7fff001fea3d = 0x0;
    *(uint8_t*)0x7fff001fea3c = 0x0;
    *(uint8_t*)0x7fff001fea3b = 0x0;
    *(uint8_t*)0x7fff001fea3a = 0x0;
    *(uint8_t*)0x7fff001fea39 = 0x0;
    *(uint64_t*)0x7fff001fea38 = v6355;

    // 0x1413c4b5d: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4b64: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4b78: mov qword ptr [rbp - 0x3f0], rsi
    *(uint8_t*)0x7fff001fea47 = 0x0;
    *(uint8_t*)0x7fff001fea46 = 0x0;
    *(uint8_t*)0x7fff001fea45 = 0x0;
    *(uint8_t*)0x7fff001fea44 = 0x0;
    *(uint8_t*)0x7fff001fea43 = 0x0;
    *(uint8_t*)0x7fff001fea42 = 0x0;
    *(uint8_t*)0x7fff001fea41 = 0x0;
    *(uint64_t*)0x7fff001fea40 = v6418;

    // 0x1413c4ba6: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6480;

    // 0x1413c4bb1: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4bb7: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4bc2: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4bd9: mov qword ptr [rbp - 0x3e8], rax
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v6589;

    // 0x1413c4c15: mov qword ptr [rbp - 0x368], rdx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v6678;

    // 0x1413c4c3e: mov dword ptr [rbp - 0x280], edi
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x1413c4c55: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4c62: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6794;

    // 0x1413c4c8c: cmp sil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4c92: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4ca1: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6902;

    // 0x1413c4cf9: mov dword ptr [rbp - 0x1b0], eax
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1413c4d08: mov qword ptr [rbp - 0x3b8], rdx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v7032;

    // 0x1413c4d0f: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4d15: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4d27: mov qword ptr [rbp - 0x3b0], rcx
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v7095;

    // 0x1413c4d51: mov dword ptr [rbp - 0x1b8], edi
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x1413c4d5d: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4d6e: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4d76: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4d90: mov qword ptr [rbp - 0x3a8], rax
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v7277;

    // 0x1413c4de1: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7374;

    // 0x1413c4dee: mov qword ptr [rbp - 0x3d0], rdi
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v7401;

    // 0x1413c4dff: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6221;

    // 0x1413c4e15: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4e24: mov qword ptr [rbp - 0x3c8], rdi
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v7492;

    // 0x1413c4e54: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v7559;

    // 0x1413c4e5b: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4e61: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4e70: mov qword ptr [rbp - 0x3c0], rax
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x0;
    *(uint8_t*)0x7fff001fea74 = 0x0;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x0;
    *(uint8_t*)0x7fff001fea71 = 0x0;
    *(uint64_t*)0x7fff001fea70 = v7618;

    // 0x1413c4ec1: movups xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint8_t*)0x7fff001feb68 = 0x0;
    *(uint128_t*)0x7fff001feb60 = 0x0;

    // 0x1413c4ed4: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001feb67 = t632;
    *(uint8_t*)0x7fff001feb66 = t633;
    *(uint8_t*)0x7fff001feb65 = t634;
    *(uint8_t*)0x7fff001feb64 = t635;
    *(uint8_t*)0x7fff001feb63 = t636;
    *(uint8_t*)0x7fff001feb62 = t637;
    *(uint8_t*)0x7fff001feb61 = t638;
    *(uint64_t*)0x7fff001feb60 = v7717;

    // 0x1413c4f1d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4f25: mov dword ptr [rbp - 0x228], edx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x1;
    *(uint32_t*)0x7fff001fec08 = 0x1;

    // 0x1413c4f38: mov qword ptr [rbp - 0x1a8], r15
    *(uint64_t*)0x7fff001fec88 = v7647;

    // 0x1413c4f64: mov qword ptr [rbp - 0x1a0], rbx
    *(uint64_t*)0x7fff001fec90 = v7803;

    // 0x1413c4f77: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4f7f: mov dword ptr [rbp - 0x224], ecx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x1;
    *(uint32_t*)0x7fff001fec0c = 0x1;

    // 0x1413c4fbc: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001feb67 = 0x7b;
    *(uint8_t*)0x7fff001feb66 = 0x13;
    *(uint8_t*)0x7fff001feb65 = 0x5e;
    *(uint8_t*)0x7fff001feb64 = 0x73;
    *(uint8_t*)0x7fff001feb63 = 0xa1;
    *(uint8_t*)0x7fff001feb62 = 0x90;
    *(uint8_t*)0x7fff001feb61 = 0x62;
    *(uint64_t*)0x7fff001feb60 = v7992;

    // 0x1413c4fd4: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c4fdf: mov dword ptr [rbp - 0x220], eax
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x1;
    *(uint32_t*)0x7fff001fec10 = 0x1;

    // 0x1413c5029: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c502f: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5056: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5068: cmp cl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5072: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c50b8: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x0;
    *(uint8_t*)0x7fff001feae9 = 0x0;
    *(uint64_t*)0x7fff001feae8 = v8399;

    // 0x1413c50cb: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c50d6: mov dword ptr [rbp - 0x270], edi
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x1413c50dc: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c50f2: mov dword ptr [rbp - 0x26c], r12d
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x1413c5101: mov dword ptr [rbp - 0x230], r12d
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1413c510b: mov qword ptr [rbp - 0x418], rax
    *(uint8_t*)0x7fff001fea1f = 0x0;
    *(uint8_t*)0x7fff001fea1e = 0x0;
    *(uint8_t*)0x7fff001fea1d = 0x0;
    *(uint8_t*)0x7fff001fea1c = 0x0;
    *(uint8_t*)0x7fff001fea1b = 0x0;
    *(uint8_t*)0x7fff001fea1a = 0x0;
    *(uint8_t*)0x7fff001fea19 = 0x0;
    *(uint64_t*)0x7fff001fea18 = v8526;

    // 0x1413c512d: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c513e: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5148: test cl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5162: mov dword ptr [rbp - 0x268], eax
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x1413c516b: mov dword ptr [rbp - 0x22c], eax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint32_t*)0x7fff001fec04 = 0x0;

    // 0x1413c518d: mov dword ptr [rbp - 0x23c], ecx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint32_t*)0x7fff001febf4 = 0x0;

    // 0x1413c51b6: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1413c51b9: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c51bf: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c51d3: mov dword ptr [rbp - 0x78], edi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1413c51f9: cmp r14b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5200: test al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c520a: test r14b, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5227: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1413c5252: mov qword ptr [rbp - 0x370], rdx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v9077;

    // 0x1413c5273: mov qword ptr [rbp - 0x400], r8
    *(uint8_t*)0x7fff001fea37 = 0x0;
    *(uint8_t*)0x7fff001fea36 = 0x0;
    *(uint8_t*)0x7fff001fea35 = 0x0;
    *(uint8_t*)0x7fff001fea34 = 0x0;
    *(uint8_t*)0x7fff001fea33 = 0x0;
    *(uint8_t*)0x7fff001fea32 = 0x0;
    *(uint8_t*)0x7fff001fea31 = 0x0;
    *(uint64_t*)0x7fff001fea30 = v9126;

    // 0x1413c528d: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c529c: mov dword ptr [rbp - 0x88], r8d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1413c52c4: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c52cb: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c52db: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1413c531b: mov dword ptr [rbp - 0x284], r8d
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x1413c5325: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v8068;

    // 0x1413c5338: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5348: mov qword ptr [rbp - 0x410], r8
    *(uint8_t*)0x7fff001fea27 = 0x0;
    *(uint8_t*)0x7fff001fea26 = 0x0;
    *(uint8_t*)0x7fff001fea25 = 0x0;
    *(uint8_t*)0x7fff001fea24 = 0x0;
    *(uint8_t*)0x7fff001fea23 = 0x0;
    *(uint8_t*)0x7fff001fea22 = 0x0;
    *(uint8_t*)0x7fff001fea21 = 0x0;
    *(uint64_t*)0x7fff001fea20 = v9474;

    // 0x1413c5373: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5379: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c538e: mov qword ptr [rbp - 0x408], rax
    *(uint8_t*)0x7fff001fea2f = 0x0;
    *(uint8_t*)0x7fff001fea2e = 0x0;
    *(uint8_t*)0x7fff001fea2d = 0x0;
    *(uint8_t*)0x7fff001fea2c = 0x0;
    *(uint8_t*)0x7fff001fea2b = 0x0;
    *(uint8_t*)0x7fff001fea2a = 0x0;
    *(uint8_t*)0x7fff001fea29 = 0x0;
    *(uint64_t*)0x7fff001fea28 = v9582;

    // 0x1413c53c3: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v9644;

    // 0x1413c53f3: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c53fd: mov byte ptr [rbp - 5], dil
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x1413c5401: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5417: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9773;

    // 0x1413c5441: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5450: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c545a: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5473: mov qword ptr [rbp - 0x298], rax
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v9939;

    // 0x1413c54a7: mov qword ptr [rbp - 0x320], rdx
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v9996;

    // 0x1413c54d8: mov byte ptr [rbp - 4], sil
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x1413c54dc: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c54e2: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c54f9: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10125;

    // 0x1413c551d: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c552f: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5534: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c554f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10267;

    // 0x1413c5582: mov qword ptr [rbp - 0x318], rsi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v10337;

    // 0x1413c55aa: mov dword ptr [rbp - 0x260], r8d
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x1413c55c4: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c55d4: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10451;

    // 0x1413c55ff: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5605: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c561a: mov qword ptr [rbp - 0x290], rax
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v10559;

    // 0x1413c569f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c56a5: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10723;

    // 0x1413c56d5: mov qword ptr [rbp - 0x190], r8
    *(uint64_t*)0x7fff001feca0 = v10684;

    // 0x1413c56eb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c56f1: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x1413c5732: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5738: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1413c5779: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c577f: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c57b1: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c57c3: cmp dl, r10b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c57c9: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c57f0: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6287;

    // 0x1413c580f: mov qword ptr [rbp - 0x310], rcx
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v11237;

    // 0x1413c581f: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5829: mov dword ptr [rbp - 0x25c], edi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x1413c582f: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5836: mov qword ptr [rbp - 0x390], r8
    *(uint8_t*)0x7fff001feaa7 = 0x0;
    *(uint8_t*)0x7fff001feaa6 = 0x0;
    *(uint8_t*)0x7fff001feaa5 = 0x0;
    *(uint8_t*)0x7fff001feaa4 = 0x0;
    *(uint8_t*)0x7fff001feaa3 = 0x0;
    *(uint8_t*)0x7fff001feaa2 = 0x0;
    *(uint8_t*)0x7fff001feaa1 = 0x0;
    *(uint64_t*)0x7fff001feaa0 = v11299;

    // 0x1413c5855: mov dword ptr [rbp - 0x258], esi
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x1413c5862: mov dword ptr [rbp - 0x21c], esi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1413c588c: cmp sil, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5893: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c589e: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c58be: mov dword ptr [rbp - 0x254], ecx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x1413c58c7: mov dword ptr [rbp - 0x218], ecx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x1413c5910: mov dword ptr [rbp - 0x248], esi
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x1413c5916: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c591d: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c593a: mov dword ptr [rbp - 0x244], edx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x1413c595f: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5966: test cl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5972: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5994: mov dword ptr [rbp - 0x240], eax
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x0;
    *(uint32_t*)0x7fff001febf0 = 0x0;

    // 0x1413c59da: mov dword ptr [rbp - 0x27c], esi
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint32_t*)0x7fff001febb4 = 0x0;

    // 0x1413c59f6: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5a0e: mov dword ptr [rbp - 0x278], r9d
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x1413c5a2c: cmp dil, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5a32: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5a4f: mov dword ptr [rbp - 0x274], eax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x1413c5a95: mov qword ptr [rbp - 0x360], rsi
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v12251;

    // 0x1413c5a9c: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5aa2: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5ac4: mov qword ptr [rbp - 0x350], r10
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v12323;

    // 0x1413c5ae5: test r9b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5af7: cmp r8b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5afd: test dil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5b21: mov qword ptr [rbp - 0x340], rax
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v12474;

    // 0x1413c5b83: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5b8c: mov qword ptr [rbp - 0x388], rsi
    *(uint8_t*)0x7fff001feaaf = 0x0;
    *(uint8_t*)0x7fff001feaae = 0x0;
    *(uint8_t*)0x7fff001feaad = 0x0;
    *(uint8_t*)0x7fff001feaac = 0x0;
    *(uint8_t*)0x7fff001feaab = 0x0;
    *(uint8_t*)0x7fff001feaaa = 0x0;
    *(uint8_t*)0x7fff001feaa9 = 0x0;
    *(uint64_t*)0x7fff001feaa8 = v12618;

    // 0x1413c5b93: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5bb6: mov qword ptr [rbp - 0x380], r9
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v12681;

    // 0x1413c5bd4: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5be5: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5bee: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5c1a: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v12847;

    // 0x1413c5c62: test dl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5c6b: mov qword ptr [rbp - 0x338], rsi
    *(uint8_t*)0x7fff001feaff = 0x0;
    *(uint8_t*)0x7fff001feafe = 0x0;
    *(uint8_t*)0x7fff001feafd = 0x0;
    *(uint8_t*)0x7fff001feafc = 0x0;
    *(uint8_t*)0x7fff001feafb = 0x0;
    *(uint8_t*)0x7fff001feafa = 0x0;
    *(uint8_t*)0x7fff001feaf9 = 0x0;
    *(uint64_t*)0x7fff001feaf8 = v12969;

    // 0x1413c5c72: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5c93: mov qword ptr [rbp - 0x330], rdi
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v13032;

    // 0x1413c5cb4: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5cb9: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5cc7: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5ced: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v13196;

    // 0x1413c5d2e: mov dword ptr [rbp - 0x264], r9d
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x1413c5d47: cmp dil, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5d65: mov qword ptr [rbp - 0x3e0], r9
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v13345;

    // 0x1413c5d80: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5d85: test r8b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5da3: mov qword ptr [rbp - 0x3d8], rax
    *(uint8_t*)0x7fff001fea5f = 0x0;
    *(uint8_t*)0x7fff001fea5e = 0x0;
    *(uint8_t*)0x7fff001fea5d = 0x0;
    *(uint8_t*)0x7fff001fea5c = 0x0;
    *(uint8_t*)0x7fff001fea5b = 0x0;
    *(uint8_t*)0x7fff001fea5a = 0x0;
    *(uint8_t*)0x7fff001fea59 = 0x0;
    *(uint64_t*)0x7fff001fea58 = v13451;

    // 0x1413c5e1b: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5e23: mov dword ptr [rbp - 0x20c], edx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x1;
    *(uint32_t*)0x7fff001fec24 = 0x1;

    // 0x1413c5e5b: mov qword ptr [rbp - 0x178], r8
    *(uint64_t*)0x7fff001fecb8 = v13587;

    // 0x1413c5e6e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5e77: mov dword ptr [rbp - 0x214], ecx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x1;
    *(uint32_t*)0x7fff001fec1c = 0x1;

    // 0x1413c5eb6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c5ec1: mov dword ptr [rbp - 0x210], edx
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x1;
    *(uint32_t*)0x7fff001fec20 = 0x1;

    // 0x1413c5ee6: mov dword ptr [rbp - 0x180], eax
    *(uint32_t*)0x7fff001fecb0 = 0x1;

    // 0x1413c5f32: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x2b;
    *(uint8_t*)0x7fff001fec76 = 0xaf;
    *(uint8_t*)0x7fff001fec75 = 0x23;
    *(uint8_t*)0x7fff001fec74 = 0xb3;
    *(uint8_t*)0x7fff001fec73 = 0x60;
    *(uint8_t*)0x7fff001fec72 = 0x43;
    *(uint8_t*)0x7fff001fec71 = 0x6a;
    *(uint64_t*)0x7fff001fec70 = v13915;

    // 0x1413c5fc8: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t639;
    *(uint8_t*)0x7fff001feb2e = t640;
    *(uint8_t*)0x7fff001feb2d = t641;
    *(uint8_t*)0x7fff001feb2c = t642;
    *(uint8_t*)0x7fff001feb2b = t643;
    *(uint8_t*)0x7fff001feb2a = t644;
    *(uint8_t*)0x7fff001feb29 = t645;
    *(uint64_t*)0x7fff001feb28 = v14070;

    // 0x1413c5fd3: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t646;
    *(uint8_t*)0x7fff001fee2e = t646;

    // 0x1413c6015: mov qword ptr [rbp - 0x300], rdx
    *(uint8_t*)0x7fff001feb37 = t647;
    *(uint8_t*)0x7fff001feb36 = t648;
    *(uint8_t*)0x7fff001feb35 = t649;
    *(uint8_t*)0x7fff001feb34 = t650;
    *(uint8_t*)0x7fff001feb33 = t651;
    *(uint8_t*)0x7fff001feb32 = t652;
    *(uint8_t*)0x7fff001feb31 = t653;
    *(uint64_t*)0x7fff001feb30 = v14161;

    // 0x1413c6022: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v14179;

    // 0x1413c6055: mov edx, r13d
    *(bytes<0>*)<sym> = t654;

    // 0x1413c606d: mov qword ptr [rbp - 0x2f8], rsi
    *(uint8_t*)0x7fff001feb3f = t655;
    *(uint8_t*)0x7fff001feb3e = t656;
    *(uint8_t*)0x7fff001feb3d = t657;
    *(uint8_t*)0x7fff001feb3c = t658;
    *(uint8_t*)0x7fff001feb3b = t659;
    *(uint8_t*)0x7fff001feb3a = t660;
    *(uint8_t*)0x7fff001feb39 = t661;
    *(uint64_t*)0x7fff001feb38 = v14273;

    // 0x1413c6077: mov esi, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x1413c6079: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint8_t*)0x7fff001fec28 = t663;
    *(uint32_t*)0x7fff001fec28 = t662;

    // 0x1413c60b6: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = t664;
    *(uint8_t*)0x7fff001fec7e = t665;
    *(uint8_t*)0x7fff001fec7d = t666;
    *(uint8_t*)0x7fff001fec7c = t667;
    *(uint8_t*)0x7fff001fec7b = t668;
    *(uint8_t*)0x7fff001fec7a = t669;
    *(uint8_t*)0x7fff001fec79 = t670;
    *(uint64_t*)0x7fff001fec78 = v14356;

    // 0x1413c60d0: movzx eax, dl
    *(bytes<0>*)<sym> = t671;
    *(bytes<0>*)<sym> = t672;

    // 0x1413c60d3: and eax, esi
    *(bytes<0>*)<sym> = t673;

    // 0x1413c60d5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t674;
    *(uint8_t*)0x7fff001fed96 = t675;
    *(uint8_t*)0x7fff001fed95 = t676;
    *(uint8_t*)0x7fff001fed94 = t677;
    *(uint8_t*)0x7fff001fed93 = t678;
    *(uint8_t*)0x7fff001fed92 = t679;
    *(uint8_t*)0x7fff001fed91 = t680;
    *(uint64_t*)0x7fff001fed90 = v14399;

    // 0x1413c60ed: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14433;

    // 0x1413c6105: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t681;
    *(uint8_t*)0x7fff001fecc6 = t682;
    *(uint8_t*)0x7fff001fecc5 = t683;
    *(uint8_t*)0x7fff001fecc4 = t684;
    *(uint8_t*)0x7fff001fecc3 = t685;
    *(uint8_t*)0x7fff001fecc2 = t686;
    *(uint8_t*)0x7fff001fecc1 = t687;
    *(uint64_t*)0x7fff001fecc0 = v14461;

    // 0x1413c610f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t688;
    *(uint8_t*)0x7fff001fedfe = t689;
    *(uint8_t*)0x7fff001fedfd = t690;
    *(uint8_t*)0x7fff001fedfc = t691;
    *(uint8_t*)0x7fff001fedfb = t692;
    *(uint8_t*)0x7fff001fedfa = t693;
    *(uint8_t*)0x7fff001fedf9 = t694;
    *(uint64_t*)0x7fff001fedf8 = v14476;

    // 0x1413c6120: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t695;
    *(uint8_t*)0x7fff001fedf6 = t696;
    *(uint8_t*)0x7fff001fedf5 = t697;
    *(uint8_t*)0x7fff001fedf4 = t698;
    *(uint8_t*)0x7fff001fedf3 = t699;
    *(uint8_t*)0x7fff001fedf2 = t700;
    *(uint8_t*)0x7fff001fedf1 = t701;
    *(uint64_t*)0x7fff001fedf0 = v14497;

    // 0x1413c613c: mov r12d, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x1413c6144: and r12d, esi
    *(bytes<0>*)<sym> = t703;

    // 0x1413c614d: mov r14d, r15d
    *(bytes<0>*)<sym> = t704;

    // 0x1413c6150: and r14d, esi
    *(bytes<0>*)<sym> = t705;

    // 0x1413c6153: lea edi, [r10 + r15]
    *(bytes<0>*)<sym> = t704;

    // 0x1413c6157: and edi, esi
    *(bytes<0>*)<sym> = t706;

    // 0x1413c615c: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c6166: add ecx, edx
    *(bytes<0>*)<sym> = t702;

    // 0x1413c616b: and r14d, esi
    *(bytes<0>*)<sym> = t707;

    // 0x1413c616e: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c6175: add r10d, r15d
    *(bytes<0>*)<sym> = t704;

    // 0x1413c6178: dec r10d
    *(bytes<0>*)<sym> = t708;

    // 0x1413c617b: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413c6186: and r10d, esi
    *(bytes<0>*)<sym> = t709;

    // 0x1413c618b: cmp edi, r10d
    *(bytes<0>*)<sym> = t710;

    // 0x1413c6191: lea r10d, [rdx + rcx]
    *(bytes<0>*)<sym> = t711;

    // 0x1413c6195: dec r10d
    *(bytes<0>*)<sym> = t712;

    // 0x1413c6198: and r10d, esi
    *(bytes<0>*)<sym> = t713;

    // 0x1413c619b: cmp r14d, r10d
    *(bytes<0>*)<sym> = t714;

    // 0x1413c61bc: movzx eax, r9b
    *(bytes<0>*)<sym> = t715;
    *(bytes<0>*)<sym> = t716;

    // 0x1413c6216: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v14869;

    // 0x1413c62ea: mov r10d, edi
    *(bytes<0>*)<sym> = t717;

    // 0x1413c6365: movzx ecx, dil
    *(bytes<0>*)<sym> = t718;
    *(bytes<0>*)<sym> = t719;

    // 0x1413c6369: mov dword ptr [rbp - 0x204], ecx
    *(uint8_t*)0x7fff001fec2f = t720;
    *(uint8_t*)0x7fff001fec2e = t721;
    *(uint8_t*)0x7fff001fec2d = t722;
    *(uint8_t*)0x7fff001fec2c = v15284;
    *(uint32_t*)0x7fff001fec2c = v15285;

    // 0x1413c636f: and ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t723;

    // 0x1413c6372: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t724;
    *(uint8_t*)0x7fff001fee26 = t725;
    *(uint8_t*)0x7fff001fee25 = t726;
    *(uint8_t*)0x7fff001fee24 = t727;
    *(uint8_t*)0x7fff001fee23 = t728;
    *(uint8_t*)0x7fff001fee22 = t729;
    *(uint8_t*)0x7fff001fee21 = t730;
    *(uint64_t*)0x7fff001fee20 = v15296;

    // 0x1413c638e: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = t731;
    *(uint8_t*)0x7fff001feb46 = t732;
    *(uint8_t*)0x7fff001feb45 = t733;
    *(uint8_t*)0x7fff001feb44 = t734;
    *(uint8_t*)0x7fff001feb43 = t735;
    *(uint8_t*)0x7fff001feb42 = t736;
    *(uint8_t*)0x7fff001feb41 = t737;
    *(uint64_t*)0x7fff001feb40 = v15329;

    // 0x1413c63d5: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = t738;
    *(uint8_t*)0x7fff001feb5e = t739;
    *(uint8_t*)0x7fff001feb5d = t740;
    *(uint8_t*)0x7fff001feb5c = t741;
    *(uint8_t*)0x7fff001feb5b = t742;
    *(uint8_t*)0x7fff001feb5a = t743;
    *(uint8_t*)0x7fff001feb59 = t744;
    *(uint64_t*)0x7fff001feb58 = v15411;

    // 0x1413c641c: mov qword ptr [rbp - 0x2e8], rax
    *(uint8_t*)0x7fff001feb4f = t745;
    *(uint8_t*)0x7fff001feb4e = t746;
    *(uint8_t*)0x7fff001feb4d = t747;
    *(uint8_t*)0x7fff001feb4c = t748;
    *(uint8_t*)0x7fff001feb4b = t749;
    *(uint8_t*)0x7fff001feb4a = t750;
    *(uint8_t*)0x7fff001feb49 = t751;
    *(uint64_t*)0x7fff001feb48 = v15493;

    // 0x1413c6427: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t752;
    *(uint8_t*)0x7fff001fee2f = t752;

    // 0x1413c6457: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t753;
    *(uint8_t*)0x7fff001fec86 = t754;
    *(uint8_t*)0x7fff001fec85 = t755;
    *(uint8_t*)0x7fff001fec84 = t756;
    *(uint8_t*)0x7fff001fec83 = t757;
    *(uint8_t*)0x7fff001fec82 = t758;
    *(uint8_t*)0x7fff001fec81 = t759;
    *(uint64_t*)0x7fff001fec80 = v15566;

    // 0x1413c64e7: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0xfd;
    *(uint8_t*)0x7fff001fec8e = 0x5;
    *(uint8_t*)0x7fff001fec8d = 0x28;
    *(uint8_t*)0x7fff001fec8c = 0xee;
    *(uint8_t*)0x7fff001fec8b = 0x16;
    *(uint8_t*)0x7fff001fec8a = 0xe9;
    *(uint8_t*)0x7fff001fec89 = 0x9f;
    *(uint64_t*)0x7fff001fec88 = v15717;

    // 0x1413c6584: movzx ecx, cl
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x1413c658b: and ecx, r8d
    *(bytes<0>*)<sym> = t762;

    // 0x1413c659b: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xfe;
    *(uint8_t*)0x7fff001fec96 = 0xba;
    *(uint8_t*)0x7fff001fec95 = 0xa3;
    *(uint8_t*)0x7fff001fec94 = 0x5f;
    *(uint8_t*)0x7fff001fec93 = 0xd9;
    *(uint8_t*)0x7fff001fec92 = 0x11;
    *(uint8_t*)0x7fff001fec91 = 0xcf;
    *(uint64_t*)0x7fff001fec90 = v15951;

    // 0x1413c65e2: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t763;
    *(uint8_t*)0x7fff001fedfe = t764;
    *(uint8_t*)0x7fff001fedfd = t765;
    *(uint8_t*)0x7fff001fedfc = t766;
    *(uint8_t*)0x7fff001fedfb = t767;
    *(uint8_t*)0x7fff001fedfa = t768;
    *(uint8_t*)0x7fff001fedf9 = t769;
    *(uint64_t*)0x7fff001fedf8 = v16050;

    // 0x1413c6635: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t770;
    *(uint8_t*)0x7fff001fed86 = t771;
    *(uint8_t*)0x7fff001fed85 = t772;
    *(uint8_t*)0x7fff001fed84 = t773;
    *(uint8_t*)0x7fff001fed83 = t774;
    *(uint8_t*)0x7fff001fed82 = t775;
    *(uint8_t*)0x7fff001fed81 = t776;
    *(uint64_t*)0x7fff001fed80 = v15947;

    // 0x1413c665a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t777;
    *(uint8_t*)0x7fff001fed3e = t778;
    *(uint8_t*)0x7fff001fed3d = t779;
    *(uint8_t*)0x7fff001fed3c = t780;
    *(uint8_t*)0x7fff001fed3b = t781;
    *(uint8_t*)0x7fff001fed3a = t782;
    *(uint8_t*)0x7fff001fed39 = t783;
    *(uint64_t*)0x7fff001fed38 = v16163;

    // 0x1413c6664: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t784;
    *(uint8_t*)0x7fff001feca6 = t785;
    *(uint8_t*)0x7fff001feca5 = t786;
    *(uint8_t*)0x7fff001feca4 = t787;
    *(uint8_t*)0x7fff001feca3 = t788;
    *(uint8_t*)0x7fff001feca2 = t789;
    *(uint8_t*)0x7fff001feca1 = t790;
    *(uint64_t*)0x7fff001feca0 = v16187;

    // 0x1413c666e: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t791;
    *(uint8_t*)0x7fff001fecbe = t792;
    *(uint8_t*)0x7fff001fecbd = t793;
    *(uint8_t*)0x7fff001fecbc = t794;
    *(uint8_t*)0x7fff001fecbb = t795;
    *(uint8_t*)0x7fff001fecba = t796;
    *(uint8_t*)0x7fff001fecb9 = t797;
    *(uint64_t*)0x7fff001fecb8 = v16123;

    // 0x1413c66ce: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v16048;

    // 0x1413c66df: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t798;
    *(uint8_t*)0x7fff001fed2e = t799;
    *(uint8_t*)0x7fff001fed2d = t800;
    *(uint8_t*)0x7fff001fed2c = t801;
    *(uint8_t*)0x7fff001fed2b = t802;
    *(uint8_t*)0x7fff001fed2a = t803;
    *(uint8_t*)0x7fff001fed29 = t804;
    *(uint64_t*)0x7fff001fed28 = v16308;

    // 0x1413c66e9: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t805;
    *(uint8_t*)0x7fff001fecce = t806;
    *(uint8_t*)0x7fff001feccd = t807;
    *(uint8_t*)0x7fff001feccc = t808;
    *(uint8_t*)0x7fff001feccb = t809;
    *(uint8_t*)0x7fff001fecca = t810;
    *(uint8_t*)0x7fff001fecc9 = t811;
    *(uint64_t*)0x7fff001fecc8 = v16332;

    // 0x1413c6719: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t812;
    *(uint8_t*)0x7fff001fecc6 = t813;
    *(uint8_t*)0x7fff001fecc5 = t814;
    *(uint8_t*)0x7fff001fecc4 = t815;
    *(uint8_t*)0x7fff001fecc3 = t816;
    *(uint8_t*)0x7fff001fecc2 = t817;
    *(uint8_t*)0x7fff001fecc1 = t818;
    *(uint64_t*)0x7fff001fecc0 = v16374;

    // 0x1413c675a: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t819;
    *(uint8_t*)0x7fff001fec4e = t820;
    *(uint8_t*)0x7fff001fec4d = t821;
    *(uint8_t*)0x7fff001fec4c = t822;
    *(uint8_t*)0x7fff001fec4b = t823;
    *(uint8_t*)0x7fff001fec4a = t824;
    *(uint8_t*)0x7fff001fec49 = t825;
    *(uint64_t*)0x7fff001fec48 = v16455;

    // 0x1413c6785: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t826;
    *(uint8_t*)0x7fff001fecb6 = t827;
    *(uint8_t*)0x7fff001fecb5 = t828;
    *(uint8_t*)0x7fff001fecb4 = t829;
    *(uint8_t*)0x7fff001fecb3 = t830;
    *(uint8_t*)0x7fff001fecb2 = t831;
    *(uint8_t*)0x7fff001fecb1 = t832;
    *(uint64_t*)0x7fff001fecb0 = v16487;

    // 0x1413c679a: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t833;
    *(uint8_t*)0x7fff001fec56 = t834;
    *(uint8_t*)0x7fff001fec55 = t835;
    *(uint8_t*)0x7fff001fec54 = t836;
    *(uint8_t*)0x7fff001fec53 = t837;
    *(uint8_t*)0x7fff001fec52 = t838;
    *(uint8_t*)0x7fff001fec51 = t839;
    *(uint64_t*)0x7fff001fec50 = v16508;

    // 0x1413c67cd: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v16568;

    // 0x1413c67d7: and ecx, edx
    *(bytes<0>*)<sym> = t840;

    // 0x1413c67d9: or ecx, r15d
    *(bytes<0>*)<sym> = t841;

    // 0x1413c67dc: movzx eax, al
    *(bytes<0>*)<sym> = t842;
    *(bytes<0>*)<sym> = t843;

    // 0x1413c67df: and eax, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x1413c67ec: movzx ecx, cl
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x1413c67ef: and ecx, eax
    *(bytes<0>*)<sym> = t847;

    // 0x1413c67f1: or ecx, r14d
    *(bytes<0>*)<sym> = t848;

    // 0x1413c6810: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t849;
    *(uint8_t*)0x7fff001fecae = t850;
    *(uint8_t*)0x7fff001fecad = t851;
    *(uint8_t*)0x7fff001fecac = t852;
    *(uint8_t*)0x7fff001fecab = t853;
    *(uint8_t*)0x7fff001fecaa = t854;
    *(uint8_t*)0x7fff001feca9 = t855;
    *(uint64_t*)0x7fff001feca8 = v16659;

    // 0x1413c6850: mov eax, dword ptr [rbp - 0x208]
    *(bytes<0>*)<sym> = t662;

    // 0x1413c6859: movzx eax, al
    *(bytes<0>*)<sym> = t856;
    *(bytes<0>*)<sym> = t857;

    // 0x1413c6860: and r10d, eax
    *(bytes<0>*)<sym> = t858;

    // 0x1413c6863: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t859;
    *(uint8_t*)0x7fff001fee0e = t860;
    *(uint8_t*)0x7fff001fee0d = t861;
    *(uint8_t*)0x7fff001fee0c = t862;
    *(uint8_t*)0x7fff001fee0b = t863;
    *(uint8_t*)0x7fff001fee0a = t864;
    *(uint8_t*)0x7fff001fee09 = t865;
    *(uint64_t*)0x7fff001fee08 = v16738;

    // 0x1413c6871: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v16765;

    // 0x1413c694a: movzx edx, cl
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x1413c6951: and edx, ecx
    *(bytes<0>*)<sym> = t868;

    // 0x1413c6956: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t869;
    *(uint8_t*)0x7fff001fedf6 = t870;
    *(uint8_t*)0x7fff001fedf5 = t871;
    *(uint8_t*)0x7fff001fedf4 = t872;
    *(uint8_t*)0x7fff001fedf3 = t873;
    *(uint8_t*)0x7fff001fedf2 = t874;
    *(uint8_t*)0x7fff001fedf1 = t875;
    *(uint64_t*)0x7fff001fedf0 = v17052;

    // 0x1413c69af: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v17169;

    // 0x1413c69c4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17204;

    // 0x1413c69cb: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17223;

    // 0x1413c69e8: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t876;
    *(uint8_t*)0x7fff001fec5e = t877;
    *(uint8_t*)0x7fff001fec5d = t878;
    *(uint8_t*)0x7fff001fec5c = t879;
    *(uint8_t*)0x7fff001fec5b = t880;
    *(uint8_t*)0x7fff001fec5a = t881;
    *(uint8_t*)0x7fff001fec59 = t882;
    *(uint64_t*)0x7fff001fec58 = v17248;

    // 0x1413c6c09: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v17855;

    // 0x1413c7436: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x64;
    *(uint8_t*)0x7fff001fed36 = 0x2b;
    *(uint8_t*)0x7fff001fed35 = 0xc2;
    *(uint8_t*)0x7fff001fed34 = 0x68;
    *(uint8_t*)0x7fff001fed33 = 0xa3;
    *(uint8_t*)0x7fff001fed32 = 0x9e;
    *(uint8_t*)0x7fff001fed31 = 0x54;
    *(uint64_t*)0x7fff001fed30 = v20395;

    // 0x1413c74af: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t883;
    *(uint8_t*)0x7fff001fecde = t884;
    *(uint8_t*)0x7fff001fecdd = t885;
    *(uint8_t*)0x7fff001fecdc = t886;
    *(uint8_t*)0x7fff001fecdb = t887;
    *(uint8_t*)0x7fff001fecda = t888;
    *(uint8_t*)0x7fff001fecd9 = t889;
    *(uint64_t*)0x7fff001fecd8 = v20502;

    // 0x1413c7527: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t890;
    *(uint8_t*)0x7fff001fed56 = t891;
    *(uint8_t*)0x7fff001fed55 = t892;
    *(uint8_t*)0x7fff001fed54 = t893;
    *(uint8_t*)0x7fff001fed53 = t894;
    *(uint8_t*)0x7fff001fed52 = t895;
    *(uint8_t*)0x7fff001fed51 = t896;
    *(uint64_t*)0x7fff001fed50 = v20619;

    // 0x1413c759b: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = t897;
    *(uint8_t*)0x7fff001fec66 = t898;
    *(uint8_t*)0x7fff001fec65 = t899;
    *(uint8_t*)0x7fff001fec64 = t900;
    *(uint8_t*)0x7fff001fec63 = t901;
    *(uint8_t*)0x7fff001fec62 = t902;
    *(uint8_t*)0x7fff001fec61 = t903;
    *(uint64_t*)0x7fff001fec60 = v20730;

    // 0x1413c7603: mov qword ptr [rbp - 0x1c8], r8
    *(uint8_t*)0x7fff001fec6f = t904;
    *(uint8_t*)0x7fff001fec6e = t905;
    *(uint8_t*)0x7fff001fec6d = t906;
    *(uint8_t*)0x7fff001fec6c = t907;
    *(uint8_t*)0x7fff001fec6b = t908;
    *(uint8_t*)0x7fff001fec6a = t909;
    *(uint8_t*)0x7fff001fec69 = t910;
    *(uint64_t*)0x7fff001fec68 = v20835;

    // 0x1413c766a: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t911;
    *(uint8_t*)0x7fff001fecd6 = t912;
    *(uint8_t*)0x7fff001fecd5 = t913;
    *(uint8_t*)0x7fff001fecd4 = t914;
    *(uint8_t*)0x7fff001fecd3 = t915;
    *(uint8_t*)0x7fff001fecd2 = t916;
    *(uint8_t*)0x7fff001fecd1 = t917;
    *(uint64_t*)0x7fff001fecd0 = v20936;

    // 0x1413c76d8: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21038;

    // 0x1413c76e0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21053;

    // 0x1413c76ed: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21084;

    // 0x1413c76fa: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21105;

    // 0x1413c770c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21128;

    // 0x1413c7717: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21145;
```
