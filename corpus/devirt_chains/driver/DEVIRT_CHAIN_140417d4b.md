# Devirtualized pseudocode — chain driver_140417d4b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140417d4b` |
| seed | `0xdc2056285373070b` |
| insns_emulated | `4000` |
| expected_insns | `5508` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x141573115` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3372 |
| raw mem_writes | 4145 |
| stmts after lifting | 7515 |
| constant-only writes before fold | 5035 |
| constant-only writes after fold  | 5035 |
| byte-stores coalesced | 386 |
| stmts killed by DCE | 3144 |
| CSE duplicate RHS avoided | 155 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x17
   rcx = 0x3c7
   rdx = 0x0
   r12 = 0x11e
   r13 = 0x1
   rsp = 0x7fff001ff098
   rip = 0x14157311b
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = zext<?>(v3062)
    t4 = concat(extract<63:8>(v3063), 0x1)
    t5 = (v3916 - v3918)
    t6 = (v3889 - v3918)
    t7 = (v3932 - v3928)
    t8 = (v3948 + v3940)
    t9 = (v3950 + v3958)
   t10 = (v3920 - v3928)
   t11 = (v3928 + v3918)
   t12 = zext<?>(v7886)
   t13 = zext<?>(v7889)
   t14 = zext<?>(v7899)
   t15 = zext<?>(v7914)
   t16 = zext<?>(v7917)
   t17 = zext<?>(v7925)
   t18 = zext<?>(v7940)
   t19 = zext<?>(v7952)
   t20 = zext<?>(v7960)
   t21 = zext<?>(v7972)
   t22 = zext<?>(v7981)
   t23 = zext<?>(v7997)
   t24 = zext<?>(v8005)
   t25 = zext<?>(v8133)
   t26 = zext<?>(v8161)
   t27 = zext<?>(v8184)
   t28 = zext<?>(v8199)
   t29 = zext<?>(v8211)
   t30 = zext<?>(v8219)
   t31 = zext<?>(v8228)
   t32 = zext<?>(v8237)
   t33 = zext<?>(v8246)
   t34 = zext<?>(v8249)
   t35 = zext<?>(v8262)
   t36 = zext<?>(v8270)
   t37 = zext<?>(v8278)
   t38 = zext<?>(v8319)
   t39 = zext<?>(v8340)
   t40 = zext<?>(v8375)
   t41 = concat(0x0, (((~(v8408) & ~(v8412)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v8424)
   t43 = zext<?>(v8435)
   t44 = zext<?>(v8494)
   t45 = concat(extract<63:16>(v8517), (extract<15:0>(v8424) + zext<?>(v8511)))
   t46 = zext<?>(v8527)
   t47 = zext<?>(v8536)
   t48 = concat(0x0, (((~(v8553) & ~(v8557)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v8561)
   t50 = zext<?>(v8572)
   t51 = zext<?>(v8581)
   t52 = zext<?>(v8592)
   t53 = zext<?>(v8600)
   t54 = zext<?>(v8608)
   t55 = zext<?>(v8616)
   t56 = concat(0x0, (((~(v8660) & ~(v8664)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v8670)
   t58 = concat(0x0, ((v8685 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v8689)
   t60 = zext<?>(v8697)
   t61 = zext<?>(v8705)
   t62 = zext<?>(v8710)
   t63 = zext<?>(v8715)
   t64 = (v8724 >> 0x1a)
   t65 = zext<?>(v8735)
   t66 = zext<?>(v8747)
   t67 = zext<?>(v8757)
   t68 = zext<?>(v8767)
   t69 = zext<?>(v8775)
   t70 = concat(0x0, (((~(v8791) & ~(v8795)) == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v8799)
   t72 = zext<?>(v8808)
   t73 = zext<?>(v8817)
   t74 = zext<?>(v8834)
   t75 = zext<?>(v8843)
   t76 = zext<?>(v8857)
   t77 = zext<?>(v8865)
   t78 = zext<?>(v8916)
   t79 = zext<?>(v9015)
   t80 = concat(0x0, (((~(v9032) & ~(v9036)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v9047)
   t82 = concat(extract<63:16>(v9048), (extract<15:0>(v8559) | extract<15:0>(v8536)))
   t83 = concat(0x0, ((v9055 == 1) ? 0x1 : 0x0))
   t84 = zext<?>(v9059)
   t85 = zext<?>(v9067)
   t86 = zext<?>(v9089)
   t87 = concat(extract<63:16>(v9005), (extract<15:0>(v8916) + zext<?>(v9077)))
   t88 = zext<?>(v9100)
   t89 = zext<?>(v9109)
   t90 = zext<?>(v9119)
   t91 = zext<?>(v9127)
   t92 = zext<?>(v9130)
   t93 = (v10958 & v10954)
   t94 = (v10960 | v10967)
   t95 = (v11006 * v10969)
   t96 = zext<?>(v11039)
   t97 = zext<?>(v11042)
   t98 = zext<?>(v11050)
   t99 = (v11086 * v11051)
  t100 = zext<?>(v11353)
  t101 = zext<?>(v11358)
  t102 = zext<?>(v11366)
  t103 = zext<?>(v11369)
  t104 = (v11377 >> 0x18)
  t105 = zext<?>(v11399)
  t106 = zext<?>(v11402)
  t107 = zext<?>(v11418)
  t108 = (v11419 << 0x18)
  t109 = (v11429 | v11370)
  t110 = zext<?>(v11443)
  t111 = (v11379 >> 0x30)
  t112 = zext<?>(v11477)
  t113 = concat(extract<63:16>(v11478), (extract<15:0>(v11451) + zext<?>(v11471)))
  t114 = zext<?>(v11489)
  t115 = (v11490 << 0x30)
  t116 = (v11436 & v11499)
  t117 = (v11501 | v11492)
  t118 = (v11526 - v11508)
  t119 = (v11551 - v11508)
  t120 = (v11553 - v11536)
  t121 = zext<?>(v11910)
  t122 = zext<?>(v11918)
  t123 = zext<?>(v11929)
  t124 = zext<?>(v11940)
  t125 = zext<?>(v12079)
  t126 = zext<?>(v12094)
  t127 = zext<?>(v12109)
  t128 = zext<?>(v12128)
  t129 = zext<?>(v12143)
  t130 = zext<?>(v12158)
  t131 = concat(0x0, (((~(v13051) & ~(v13055)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v13446)
  t133 = zext<?>(v13479)
  t134 = concat(0x0, ((v13539 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v13664)
  t136 = zext<?>(v13701)
  t137 = zext<?>(v13720)
  t138 = zext<?>(v13752)
  t139 = zext<?>(v13781)
  t140 = concat(0x0, (((~(v13811) & ~(v13815)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v13819)
  t142 = zext<?>(v13829)
  t143 = zext<?>(v13843)
  t144 = zext<?>(v13852)
  t145 = zext<?>(v13875)
  t146 = zext<?>(v13888)
  t147 = zext<?>(v13903)
  t148 = zext<?>(v13912)
  t149 = zext<?>(v13921)
  t150 = zext<?>(v13936)
  t151 = zext<?>(v13944)
  t152 = concat(0x0, (((~(v14952) & ~(v14956)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v14960)
  t154 = zext<?>(v14965)
  t155 = concat(0x0, ((v14986 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v14990)
  t157 = zext<?>(v14998)
  t158 = zext<?>(v15354)
  t159 = concat(0x0, ((v15399 == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v15403)
  t161 = concat(0x0, ((v15422 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v15430)
  t163 = zext<?>(v15562)
  t164 = zext<?>(v15570)
  t165 = zext<?>(v15590)
  t166 = zext<?>(v15598)
  t167 = zext<?>(v15601)
  t168 = zext<?>(v15611)
  t169 = zext<?>(v15614)
  t170 = zext<?>(v15622)
  t171 = concat(0x0, ((v15645 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v15649)
  t173 = (v15744 + v15742)
  t174 = concat(0x0, (((~(v15668) & ~(v15672)) == 1) ? 0x1 : 0x0))
  t175 = zext<?>(v15750)
  t176 = zext<?>(v15758)
  t177 = zext<?>(v15767)
  t178 = zext<?>(v15776)
  t179 = zext<?>(v15789)
  t180 = zext<?>(v15797)
  t181 = zext<?>(v15805)
  t182 = zext<?>(v15808)
  t183 = zext<?>(v15828)
  t184 = zext<?>(v15839)
  t185 = concat(0x0, ((v15856 == 1) ? 0x1 : 0x0))
  t186 = zext<?>(v15866)
  t187 = (v15875 << 0x18)
  t188 = (v15877 | v15840)
  t189 = concat(0x0, ((v15903 == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v15907)
  t191 = zext<?>(v15915)
  t192 = (v15916 << 0x30)
  t193 = (v15884 & v15931)
  t194 = (v15933 | v15924)
  t195 = (v15947 - v15940)
  t196 = (v15940 - v15957)
  t197 = (v15967 + v15959)
  t198 = (v17649 * v17651)
  t199 = (v17685 * v17683)
  t200 = (v17687 + v17653)
  t201 = (v17679 * v17647)
  t202 = (v17703 * v17651)
  t203 = (v17705 * v17683)
  t204 = (v17707 + v17699)
  t205 = (v17711 + v17699)
  t206 = -(v18021)
  t207 = (v18037 * v18021)
  t208 = (v18039 - v18033)
  t209 = (v18021 + v18055)
  t210 = -(v18055)
  t211 = (v18102 * v10969)
  t212 = (v18122 + v18124)
  t213 = (v18136 + v18124)
  t214 = (v18114 + v18153)
  t215 = (v18126 - v18153)
  t216 = (v18143 - v18153)
  t217 = (v18217 + v18209)
  t218 = concat(extract<63:8>(v18209), 0x1)
  t219 = concat(extract<63:8>(v18209), 0x0)
  t220 = (v19481 * v11051)
  t221 = (v19501 + v3375)
  t222 = (v19493 + v19513)
  t223 = (v19503 - v19513)
  t224 = (v19558 * v19560)
  t225 = (v19574 * v19572)
  t226 = (v19576 + v19562)
  t227 = (v19568 * v19556)
  t228 = (v19716 * v19560)
  t229 = (v19722 + v19718)
  t230 = (v19724 + v19588)
  t231 = (v19712 + v19718)
  t232 = (v19770 + v19762)
  t233 = (v19572 * v19560)
  t234 = (v19784 * v19560)
  t235 = (v19772 + v19754)
  t236 = (v19780 + v19754)
  t237 = (v19786 + v19754)
  t238 = zext<?>(v20449)
  t239 = zext<?>(v20510)
  t240 = zext<?>(v20661)
  t241 = zext<?>(v20722)
  t242 = zext<?>(v20903)
  t243 = zext<?>(v20994)
  t244 = zext<?>(v21055)
  t245 = zext<?>(v21146)
  t246 = (v21311 - v21283)
  t247 = zext<?>(v21750)
  t248 = zext<?>(v21755)
  t249 = (v21763 >> 0x1f)
  t250 = concat(0x0, ((v21803 == 1) ? 0x1 : 0x0))
  t251 = zext<?>(v21811)
  t252 = (v21820 << 0x1f)
  t253 = (v21756 | v21822)
  t254 = (v21836 >> 0x3e)
  t255 = concat(0x1404876, ((v21861 == 1) ? 0x1 : 0x0))
  t256 = concat(0x0, (((v21803 == 1) ? 0x1 : 0x0) & ((v21861 == 1) ? 0x1 : 0x0)))
  t257 = concat(0x0, ((((v21803 == 1) ? 0x1 : 0x0) & ((v21861 == 1) ? 0x1 : 0x0)) + extract<7:0>(v21838)))
  t258 = zext<?>(v21881)
  t259 = (v21882 << 0x3e)
  t260 = (v21829 & v21891)
  t261 = (v21913 * v21900)
  t262 = zext<?>(v21919)
  t263 = (v21924 ^ v21922)
  t264 = (v21926 * v21922)
  t265 = (v21937 >> 0x3c)
  t266 = (v21946 >> 0x20)
  t267 = (v21948 >> (zext<64>(extract<7:0>(v21939)) & 0x3f))
  t268 = (v21893 | v21884)
  t269 = (v21955 ^ v21933)
  t270 = (v21969 * v21922)
  t271 = (v21982 ^ v21980)
  t272 = (v21984 * v21980)
  t273 = (v21995 >> 0x3c)
  t274 = (v22004 >> 0x20)
  t275 = (v22006 >> (zext<64>(extract<7:0>(v21997)) & 0x3f))
  t276 = (v22013 ^ v21991)
  t277 = (v22020 * v21980)
  t278 = (v22027 ^ v21976)
  t279 = (v22038 ^ v22031)
  t280 = (v22049 ^ v22047)
  t281 = (v22051 * v22047)
  t282 = (v22062 >> 0x3c)
  t283 = (v22071 >> 0x20)
  t284 = (v22073 >> (zext<64>(extract<7:0>(v22064)) & 0x3f))
  t285 = (v22080 ^ v22058)
  t286 = (v22087 * v22047)
  t287 = (v22094 ^ v21976)
  t288 = (v22105 ^ v22098)
  t289 = (v21920 ^ v22114)
  t290 = (v22116 * v22114)
  t291 = (v22127 >> 0x3c)
  t292 = (v22136 >> 0x20)
  t293 = (v22138 >> (zext<64>(extract<7:0>(v22129)) & 0x3f))
  t294 = (v22107 | v22040)
  t295 = (v22145 ^ v22123)
  t296 = (v22159 * v22114)
  t297 = (v22166 ^ v21976)
  t298 = (v22177 ^ v22170)
  t299 = (v22186 - v21962)
  t300 = (v22179 | v22152)
  t301 = concat(0x1404876, ((v22201 == 0) ? 0x1 : 0x0))
  t302 = zext<?>(v22205)
  t303 = zext<?>(v22208)
  t304 = zext<?>(v22216)
  t305 = zext<?>(v22219)
  t306 = zext<?>(v22227)
  t307 = zext<?>(v22230)
  t308 = zext<?>(v22238)
  t309 = zext<?>(v22252)
  t310 = zext<?>(v22264)
  t311 = concat(0x0, ((v22270 == 1) ? 0x1 : 0x0))
  t312 = zext<?>(v22274)
  t313 = zext<?>(v22285)
  t314 = zext<?>(v22295)
  t315 = zext<?>(v22304)
  t316 = concat(0x0, ((v22321 == 1) ? 0x1 : 0x0))
  t317 = concat(0x0, ((v22341 == 1) ? 0x1 : 0x0))
  t318 = zext<?>(v22345)
  t319 = zext<?>(v22353)
  t320 = zext<?>(v22361)
  t321 = concat(extract<63:16>(v22265), (extract<15:0>(v22264) | extract<15:0>(v22285)))
  t322 = concat(extract<63:8>(v22220), ((v22375 == 1) ? 0x1 : 0x0))
  t323 = concat(0x0, (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0)))
  t324 = concat(extract<63:8>(v22220), ((v22391 == 0) ? 0x1 : 0x0))
  t325 = concat(extract<63:8>(v22370), ((v22391 == 1) ? 0x1 : 0x0))
  t326 = concat(extract<63:8>(v22370), (((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))))
  t327 = concat(extract<63:8>(v22370), ((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)))
  t328 = concat(extract<63:8>(v22370), (((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)))
  t329 = concat(extract<63:8>(v22370), ((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1))
  t330 = concat(extract<63:8>(v22370), (((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2))
  t331 = concat(extract<63:8>(v22370), ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1))
  t332 = zext<?>(v22440)
  t333 = concat(extract<63:8>(v22455), (extract<7:0>(v22440) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)))
  t334 = concat(extract<63:8>(v22455), ((extract<7:0>(v22440) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v22440)))
  t335 = concat(extract<63:8>(v22455), (((extract<7:0>(v22440) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v22440)) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)))
  t336 = concat(extract<63:8>(v22455), ((((extract<7:0>(v22440) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v22440)) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) ^ 0x1))
  t337 = concat(extract<63:8>(v22455), (((((extract<7:0>(v22440) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v22440)) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v22201 == 0) ? 0x1 : 0x0)))
  t338 = concat(extract<63:8>(v22492), (extract<7:0>(v22440) ^ (((((extract<7:0>(v22440) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v22440)) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v22201 == 0) ? 0x1 : 0x0))))
  t339 = concat(extract<63:8>(v22492), ((extract<7:0>(v22440) ^ (((((extract<7:0>(v22440) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) & extract<7:0>(v22440)) ^ ((((((((v22391 == 1) ? 0x1 : 0x0) & (((v22321 == 1) ? 0x1 : 0x0) | ((v22375 == 1) ? 0x1 : 0x0))) | ((v22391 == 0) ? 0x1 : 0x0)) + extract<7:0>(v22208)) - 0x1) & 0x2) >> 0x1)) ^ 0x1) & ((v22201 == 0) ? 0x1 : 0x0))) & extract<7:0>(v22440)))
  t340 = zext<?>(v22516)
  t341 = (v22188 * v22517)
  t342 = (v22534 - v21962)
  t343 = (v21962 + v22530)
  t344 = (v22536 - v22530)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2050)
  t353 = extract<55:48>(v2050)
  t354 = extract<47:40>(v2050)
  t355 = extract<39:32>(v2050)
  t356 = extract<31:24>(v2050)
  t357 = extract<23:16>(v2050)
  t358 = extract<15:8>(v2050)
  t359 = extract<63:56>(v2054)
  t360 = extract<55:48>(v2054)
  t361 = extract<47:40>(v2054)
  t362 = extract<39:32>(v2054)
  t363 = extract<31:24>(v2054)
  t364 = extract<23:16>(v2054)
  t365 = extract<15:8>(v2054)
  t366 = extract<63:56>(v2058)
  t367 = extract<55:48>(v2058)
  t368 = extract<47:40>(v2058)
  t369 = extract<39:32>(v2058)
  t370 = extract<31:24>(v2058)
  t371 = extract<23:16>(v2058)
  t372 = extract<15:8>(v2058)
  t373 = extract<63:56>(v2056)
  t374 = extract<55:48>(v2056)
  t375 = extract<47:40>(v2056)
  t376 = extract<39:32>(v2056)
  t377 = extract<31:24>(v2056)
  t378 = extract<23:16>(v2056)
  t379 = extract<15:8>(v2056)
  t380 = extract<63:56>(v2051)
  t381 = extract<55:48>(v2051)
  t382 = extract<47:40>(v2051)
  t383 = extract<39:32>(v2051)
  t384 = extract<31:24>(v2051)
  t385 = extract<23:16>(v2051)
  t386 = extract<15:8>(v2051)
  t387 = extract<63:56>(v2053)
  t388 = extract<55:48>(v2053)
  t389 = extract<47:40>(v2053)
  t390 = extract<39:32>(v2053)
  t391 = extract<31:24>(v2053)
  t392 = extract<23:16>(v2053)
  t393 = extract<15:8>(v2053)
  t394 = extract<63:56>(v2055)
  t395 = extract<55:48>(v2055)
  t396 = extract<47:40>(v2055)
  t397 = extract<39:32>(v2055)
  t398 = extract<31:24>(v2055)
  t399 = extract<23:16>(v2055)
  t400 = extract<15:8>(v2055)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v2403)
  t409 = extract<55:48>(v2403)
  t410 = extract<47:40>(v2403)
  t411 = extract<39:32>(v2403)
  t412 = extract<31:24>(v2403)
  t413 = extract<23:16>(v2403)
  t414 = extract<15:8>(v2403)
  t415 = extract<63:56>(v2059)
  t416 = extract<55:48>(v2059)
  t417 = extract<47:40>(v2059)
  t418 = extract<39:32>(v2059)
  t419 = extract<31:24>(v2059)
  t420 = extract<23:16>(v2059)
  t421 = extract<15:8>(v2059)
  t422 = extract<63:56>(v2049)
  t423 = extract<55:48>(v2049)
  t424 = extract<47:40>(v2049)
  t425 = extract<39:32>(v2049)
  t426 = extract<31:24>(v2049)
  t427 = extract<23:16>(v2049)
  t428 = extract<15:8>(v2049)
  t429 = extract<63:56>(v2792)
  t430 = extract<55:48>(v2792)
  t431 = extract<47:40>(v2792)
  t432 = extract<39:32>(v2792)
  t433 = extract<31:24>(v2792)
  t434 = extract<23:16>(v2792)
  t435 = extract<15:8>(v2792)
  t436 = extract<31:0>(v2891)
  t437 = extract<63:56>(v3232)
  t438 = extract<55:48>(v3232)
  t439 = extract<47:40>(v3232)
  t440 = extract<39:32>(v3232)
  t441 = extract<31:24>(v3232)
  t442 = extract<23:16>(v3232)
  t443 = extract<15:8>(v3232)
  t444 = extract<63:56>(v3245)
  t445 = extract<55:48>(v3245)
  t446 = extract<47:40>(v3245)
  t447 = extract<39:32>(v3245)
  t448 = extract<31:24>(v3245)
  t449 = extract<23:16>(v3245)
  t450 = extract<15:8>(v3245)
  t451 = extract<63:56>(v3271)
  t452 = extract<55:48>(v3271)
  t453 = extract<47:40>(v3271)
  t454 = extract<39:32>(v3271)
  t455 = extract<31:24>(v3271)
  t456 = extract<23:16>(v3271)
  t457 = extract<15:8>(v3271)
  t458 = extract<63:56>(v3310)
  t459 = extract<55:48>(v3310)
  t460 = extract<47:40>(v3310)
  t461 = extract<39:32>(v3310)
  t462 = extract<31:24>(v3310)
  t463 = extract<23:16>(v3310)
  t464 = extract<15:8>(v3310)
  t465 = extract<63:56>(v3323)
  t466 = extract<55:48>(v3323)
  t467 = extract<47:40>(v3323)
  t468 = extract<39:32>(v3323)
  t469 = extract<31:24>(v3323)
  t470 = extract<23:16>(v3323)
  t471 = extract<15:8>(v3323)
  t472 = extract<63:56>(v3336)
  t473 = extract<55:48>(v3336)
  t474 = extract<47:40>(v3336)
  t475 = extract<39:32>(v3336)
  t476 = extract<31:24>(v3336)
  t477 = extract<23:16>(v3336)
  t478 = extract<15:8>(v3336)
  t479 = extract<63:56>(v3362)
  t480 = extract<55:48>(v3362)
  t481 = extract<47:40>(v3362)
  t482 = extract<39:32>(v3362)
  t483 = extract<31:24>(v3362)
  t484 = extract<23:16>(v3362)
  t485 = extract<15:8>(v3362)
  t486 = extract<63:56>(v3375)
  t487 = extract<55:48>(v3375)
  t488 = extract<47:40>(v3375)
  t489 = extract<39:32>(v3375)
  t490 = extract<31:24>(v3375)
  t491 = extract<23:16>(v3375)
  t492 = extract<15:8>(v3375)
  t493 = extract<63:56>(v3388)
  t494 = extract<55:48>(v3388)
  t495 = extract<47:40>(v3388)
  t496 = extract<39:32>(v3388)
  t497 = extract<31:24>(v3388)
  t498 = extract<23:16>(v3388)
  t499 = extract<15:8>(v3388)
  t500 = extract<31:0>(v7884)
  t501 = (v7886 >> 0x2)
  t502 = (v7889 & 0xfff)
  t503 = extract<31:24>(v7899)
  t504 = extract<23:16>(v7899)
  t505 = extract<15:8>(v7899)
  t506 = (v7914 >> 0xe)
  t507 = (v7917 & 0xfff)
  t508 = extract<31:24>(v7925)
  t509 = extract<23:16>(v7925)
  t510 = extract<15:8>(v7925)
  t511 = (v7899 * 0x54)
  t512 = extract<31:24>(v7940)
  t513 = extract<23:16>(v7940)
  t514 = extract<15:8>(v7940)
  t515 = (v7940 << 0xc)
  t516 = (v7899 * 0xb01)
  t517 = extract<31:24>(v7960)
  t518 = extract<23:16>(v7960)
  t519 = extract<15:8>(v7960)
  t520 = (v7952 + v7960)
  t521 = (v7925 * 0xb01)
  t522 = extract<63:56>(v7982)
  t523 = extract<55:48>(v7982)
  t524 = extract<47:40>(v7982)
  t525 = extract<39:32>(v7982)
  t526 = extract<31:24>(v7981)
  t527 = extract<23:16>(v7981)
  t528 = extract<15:8>(v7981)
  t529 = (v7981 << 0xc)
  t530 = (v7997 + v7972)
  t531 = (v7972 & 0xffffff)
  t532 = extract<31:24>(v8133)
  t533 = extract<23:16>(v8133)
  t534 = extract<15:8>(v8133)
  t535 = extract<63:56>(v8014)
  t536 = extract<55:48>(v8014)
  t537 = extract<47:40>(v8014)
  t538 = extract<39:32>(v8014)
  t539 = extract<31:24>(v8005)
  t540 = extract<23:16>(v8005)
  t541 = extract<15:8>(v8005)
  t542 = (v8005 & 0xffffff)
  t543 = extract<63:56>(v8162)
  t544 = extract<55:48>(v8162)
  t545 = extract<47:40>(v8162)
  t546 = extract<39:32>(v8162)
  t547 = extract<31:24>(v8161)
  t548 = extract<23:16>(v8161)
  t549 = extract<15:8>(v8161)
  t550 = (v8005 & 0x7ff)
  t551 = extract<31:24>(v8184)
  t552 = extract<23:16>(v8184)
  t553 = extract<15:8>(v8184)
  t554 = extract<7:0>(v8184)
  t555 = (v8005 & 0x147)
  t556 = (v8211 + v8211)
  t557 = (0x147 + v8005)
  t558 = -(v8219)
  t559 = extract<31:0>((v8041 + v8238))
  t560 = (v8246 + 0x147)
  t561 = (v8228 & 0x7ff)
  t562 = (v8249 & 0x7ff)
  t563 = (v8161 >> 0xb)
  t564 = extract<63:56>(v8320)
  t565 = extract<55:48>(v8320)
  t566 = extract<47:40>(v8320)
  t567 = extract<39:32>(v8320)
  t568 = extract<31:24>(v8319)
  t569 = extract<23:16>(v8319)
  t570 = extract<15:8>(v8319)
  t571 = (v8319 & 0x7ff)
  t572 = extract<31:24>(v8340)
  t573 = extract<23:16>(v8340)
  t574 = extract<15:8>(v8340)
  t575 = extract<7:0>(v8340)
  t576 = (v8161 >> 0xa)
  t577 = extract<31:24>(v8375)
  t578 = extract<23:16>(v8375)
  t579 = extract<15:8>(v8375)
  t580 = -(extract<15:0>(v8199))
  t581 = (v8319 + extract<31:0>(v8414))
  t582 = (v8424 & 0x7ff)
  t583 = extract<31:24>(v8435)
  t584 = extract<23:16>(v8435)
  t585 = extract<15:8>(v8435)
  t586 = extract<31:24>(v8494)
  t587 = extract<23:16>(v8494)
  t588 = extract<15:8>(v8494)
  t589 = (extract<15:0>(v8270) - extract<15:0>(v8262))
  t590 = (v8424 + v8424)
  t591 = (v8527 & 0x1f0)
  t592 = (extract<15:0>(v8278) - extract<15:0>(v8270))
  t593 = (extract<31:0>(v8519) + 0xf8)
  t594 = (v8561 - extract<31:0>(v8559))
  t595 = (v8572 - v8536)
  t596 = (v8581 << 0xb)
  t597 = (v8592 | v8278)
  t598 = (v8561 & 0x7ff)
  t599 = (v8581 & 0x7ff)
  t600 = extract<31:24>(v8616)
  t601 = extract<23:16>(v8616)
  t602 = extract<15:8>(v8616)
  t603 = -(extract<15:0>(v8435))
  t604 = extract<31:0>((v8414 + v8668))
  t605 = (v8670 & 0x7ff)
  t606 = (extract<31:0>(v8687) & extract<31:0>(v8414))
  t607 = (v8689 | extract<31:0>(v8666))
  t608 = (v7899 * 0xfd6)
  t609 = (v7925 * 0x54)
  t610 = (v8710 + v8705)
  t611 = (extract<31:0>(v8726) & 0xff)
  t612 = (v8161 >> 0x16)
  t613 = (v7940 >> 0xc)
  t614 = (v7981 >> 0xc)
  t615 = (v8735 * 0xb01)
  t616 = (v7960 - v8133)
  t617 = (v8775 + v8715)
  t618 = (v8767 + v8757)
  t619 = (v8808 + v8799)
  t620 = (v8161 - v8133)
  t621 = ((v8817 + extract<31:0>(v8797)) + zext<?>(v8828))
  t622 = extract<31:0>((v8748 + (v8835 * 0x4)))
  t623 = extract<63:56>(v8844)
  t624 = extract<55:48>(v8844)
  t625 = extract<47:40>(v8844)
  t626 = extract<39:32>(v8844)
  t627 = extract<31:24>((v8748 + (v8835 * 0x4)))
  t628 = extract<23:16>((v8748 + (v8835 * 0x4)))
  t629 = extract<15:8>((v8748 + (v8835 * 0x4)))
  t630 = (v8161 >> 0x15)
  t631 = extract<31:0>((v8858 + (v8835 * 0x8)))
  t632 = extract<31:24>((v8858 + (v8835 * 0x8)))
  t633 = extract<23:16>((v8858 + (v8835 * 0x8)))
  t634 = extract<15:8>((v8858 + (v8835 * 0x8)))
  t635 = (v8843 + v8697)
  t636 = (v8916 & 0x1a9)
  t637 = (extract<15:0>(v8616) - extract<15:0>(v8608))
  t638 = extract<31:0>(v8559)
  t639 = (extract<31:0>(v9057) & extract<31:0>(v8559))
  t640 = (v9059 | extract<31:0>(v9038))
  t641 = (extract<15:0>(v8608) - extract<15:0>(v8494))
  t642 = extract<31:0>((v9068 + (v9016 * 0x2)))
  t643 = (extract<31:0>(v9092) - v9089)
  t644 = (v9100 << 0x16)
  t645 = (v8600 & 0x3fffff)
  t646 = extract<31:0>((v9110 + v9120))
  t647 = (v9127 + 0x6a400000)
  t648 = extract<31:24>(v9130)
  t649 = extract<23:16>(v9130)
  t650 = extract<15:8>(v9130)
  t651 = extract<63:56>(v10969)
  t652 = extract<55:48>(v10969)
  t653 = extract<47:40>(v10969)
  t654 = extract<39:32>(v10969)
  t655 = extract<31:24>(v10969)
  t656 = extract<23:16>(v10969)
  t657 = extract<15:8>(v10969)
  t658 = extract<63:56>(v11018)
  t659 = extract<55:48>(v11018)
  t660 = extract<47:40>(v11018)
  t661 = extract<39:32>(v11018)
  t662 = extract<31:24>(v11018)
  t663 = extract<23:16>(v11018)
  t664 = extract<15:8>(v11018)
  t665 = extract<31:0>(v10956)
  t666 = (v11039 & 0xffffff00)
  t667 = (v11042 | 0x1)
  t668 = extract<63:56>(v11051)
  t669 = extract<55:48>(v11051)
  t670 = extract<47:40>(v11051)
  t671 = extract<39:32>(v11051)
  t672 = extract<31:24>(v11050)
  t673 = extract<23:16>(v11050)
  t674 = extract<15:8>(v11050)
  t675 = extract<63:56>(v11098)
  t676 = extract<55:48>(v11098)
  t677 = extract<47:40>(v11098)
  t678 = extract<39:32>(v11098)
  t679 = extract<31:24>(v11098)
  t680 = extract<23:16>(v11098)
  t681 = extract<15:8>(v11098)
  t682 = extract<63:56>(v11313)
  t683 = extract<55:48>(v11313)
  t684 = extract<47:40>(v11313)
  t685 = extract<39:32>(v11313)
  t686 = extract<31:24>(v11313)
  t687 = extract<23:16>(v11313)
  t688 = extract<15:8>(v11313)
  t689 = extract<63:56>(v11332)
  t690 = extract<55:48>(v11332)
  t691 = extract<47:40>(v11332)
  t692 = extract<39:32>(v11332)
  t693 = extract<31:24>(v11332)
  t694 = extract<23:16>(v11332)
  t695 = extract<15:8>(v11332)
  t696 = extract<31:0>(v11351)
  t697 = (v11353 & 0xffffff)
  t698 = extract<31:0>((0xc + v11351))
  t699 = (v11366 & 0xffffff)
  t700 = extract<63:56>(v11381)
  t701 = extract<55:48>(v11381)
  t702 = extract<47:40>(v11381)
  t703 = extract<39:32>(v11381)
  t704 = extract<31:24>(v11381)
  t705 = extract<23:16>(v11381)
  t706 = extract<15:8>(v11381)
  t707 = extract<31:0>(v11381)
  t708 = (v11399 & 0xffffff)
  t709 = (v11369 - v11358)
  t710 = (extract<31:0>(v11381) + zext<?>(v11412))
  t711 = (v11418 & 0xffffff)
  t712 = extract<63:56>(v11451)
  t713 = extract<55:48>(v11451)
  t714 = extract<47:40>(v11451)
  t715 = extract<39:32>(v11451)
  t716 = extract<31:24>(v11451)
  t717 = extract<23:16>(v11451)
  t718 = extract<15:8>(v11451)
  t719 = (v11443 - v11402)
  t720 = extract<31:0>(v11451)
  t721 = (extract<15:0>(v11451) + zext<?>(v11471))
  t722 = zext<?>(v11488)
  t723 = extract<63:56>(v11508)
  t724 = extract<55:48>(v11508)
  t725 = extract<47:40>(v11508)
  t726 = extract<39:32>(v11508)
  t727 = extract<31:24>(v11508)
  t728 = extract<23:16>(v11508)
  t729 = extract<15:8>(v11508)
  t730 = extract<63:56>(v11536)
  t731 = extract<55:48>(v11536)
  t732 = extract<47:40>(v11536)
  t733 = extract<39:32>(v11536)
  t734 = extract<31:24>(v11536)
  t735 = extract<23:16>(v11536)
  t736 = extract<15:8>(v11536)
  t737 = extract<63:56>(v11569)
  t738 = extract<55:48>(v11569)
  t739 = extract<47:40>(v11569)
  t740 = extract<39:32>(v11569)
  t741 = extract<31:24>(v11569)
  t742 = extract<23:16>(v11569)
  t743 = extract<15:8>(v11569)
  t744 = (v8005 & 0x129)
  t745 = (v11910 + v11910)
  t746 = (v8005 + 0x129)
  t747 = (v11929 - v11918)
  t748 = extract<31:24>(v12079)
  t749 = extract<23:16>(v12079)
  t750 = extract<15:8>(v12079)
  t751 = extract<31:24>(v12094)
  t752 = extract<23:16>(v12094)
  t753 = extract<15:8>(v12094)
  t754 = extract<7:0>(v12094)
  t755 = extract<63:56>(v12110)
  t756 = extract<55:48>(v12110)
  t757 = extract<47:40>(v12110)
  t758 = extract<39:32>(v12110)
  t759 = extract<31:24>(v12109)
  t760 = extract<23:16>(v12109)
  t761 = extract<15:8>(v12109)
  t762 = extract<31:24>(v12128)
  t763 = extract<23:16>(v12128)
  t764 = extract<15:8>(v12128)
  t765 = extract<7:0>(v12128)
  t766 = (v11929 & 0x7ff)
  t767 = extract<31:24>(v12143)
  t768 = extract<23:16>(v12143)
  t769 = extract<15:8>(v12143)
  t770 = (v11940 & 0x7ff)
  t771 = extract<31:24>(v12158)
  t772 = extract<23:16>(v12158)
  t773 = extract<15:8>(v12158)
  t774 = extract<7:0>(v12158)
  t775 = extract<63:56>(v12234)
  t776 = extract<55:48>(v12234)
  t777 = extract<47:40>(v12234)
  t778 = extract<39:32>(v12234)
  t779 = -(extract<15:0>(v12079))
  t780 = extract<31:0>(v13057)
  t781 = (v8319 + extract<31:0>(v13057))
  t782 = (v13446 & 0x7ff)
  t783 = extract<31:24>(v13479)
  t784 = extract<23:16>(v13479)
  t785 = extract<15:8>(v13479)
  t786 = (v12143 - 0x129)
  t787 = (v12109 >> 0xa)
  t788 = extract<63:56>(v13682)
  t789 = extract<55:48>(v13682)
  t790 = extract<47:40>(v13682)
  t791 = extract<39:32>(v13682)
  t792 = extract<31:0>((v13665 + (v13682 * 0x2)))
  t793 = extract<31:24>(v13720)
  t794 = extract<23:16>(v13720)
  t795 = extract<15:8>(v13720)
  t796 = extract<63:56>(v13753)
  t797 = extract<55:48>(v13753)
  t798 = extract<47:40>(v13753)
  t799 = extract<39:32>(v13753)
  t800 = extract<31:24>(v13752)
  t801 = extract<23:16>(v13752)
  t802 = extract<15:8>(v13752)
  t803 = extract<63:56>(v13782)
  t804 = extract<55:48>(v13782)
  t805 = extract<47:40>(v13782)
  t806 = extract<39:32>(v13782)
  t807 = extract<31:24>(v13781)
  t808 = extract<23:16>(v13781)
  t809 = extract<15:8>(v13781)
  t810 = (extract<15:0>(v12158) - extract<15:0>(v12143))
  t811 = extract<31:0>(v13817)
  t812 = extract<31:0>((v13771 + v13545))
  t813 = extract<63:56>(v13830)
  t814 = extract<55:48>(v13830)
  t815 = extract<47:40>(v13830)
  t816 = extract<39:32>(v13830)
  t817 = extract<31:24>((v13771 + v13545))
  t818 = extract<23:16>((v13771 + v13545))
  t819 = extract<15:8>((v13771 + v13545))
  t820 = (v13446 + v13446)
  t821 = (v13843 & 0x28c)
  t822 = extract<63:56>(v13853)
  t823 = extract<55:48>(v13853)
  t824 = extract<47:40>(v13853)
  t825 = extract<39:32>(v13853)
  t826 = extract<31:24>(v13852)
  t827 = extract<23:16>(v13852)
  t828 = extract<15:8>(v13852)
  t829 = (0x546 + v13829)
  t830 = (v13875 & 0x7ff)
  t831 = extract<31:24>(v13888)
  t832 = extract<23:16>(v13888)
  t833 = extract<15:8>(v13888)
  t834 = (v13875 - v13819)
  t835 = (v13903 - v13852)
  t836 = (0x7ff & v13912)
  t837 = extract<31:24>(v13921)
  t838 = extract<23:16>(v13921)
  t839 = extract<15:8>(v13921)
  t840 = (v13912 << 0xb)
  t841 = (v13936 | v12158)
  t842 = extract<63:56>(v13945)
  t843 = extract<55:48>(v13945)
  t844 = extract<47:40>(v13945)
  t845 = extract<39:32>(v13945)
  t846 = extract<31:24>(v13944)
  t847 = extract<23:16>(v13944)
  t848 = extract<15:8>(v13944)
  t849 = -(extract<15:0>(v13479))
  t850 = (v8319 + v14960)
  t851 = (v14965 & 0x7ff)
  t852 = (extract<31:0>(v14988) & v14960)
  t853 = (v14990 | extract<31:0>(v14958))
  t854 = (v8843 + v14998)
  t855 = (extract<31:0>((v13771 + v13545)) & 0x7ff)
  t856 = (extract<31:0>(v15401) & concat(v13552, v13553, v13554, v13555))
  t857 = (v13888 - 0x546)
  t858 = (extract<31:0>(v15428) | v15403)
  t859 = (v13752 >> 0xa)
  t860 = extract<31:0>((v15563 + (v15552 * 0x2)))
  t861 = (v13781 >> 0xa)
  t862 = extract<31:0>((v15591 + (v15580 * 0x2)))
  t863 = (v15598 & 0x273)
  t864 = (v13852 | v15611)
  t865 = -(v15614)
  t866 = (v15622 & 0x7ff)
  t867 = (extract<31:0>(v15647) & v15611)
  t868 = (extract<15:0>(v13921) - extract<15:0>(v13888))
  t869 = (extract<31:0>(v15748) | v15649)
  t870 = (v15750 + v15601)
  t871 = (v15354 + v15430)
  t872 = (v15767 - v15758)
  t873 = (v13944 & 0x3fffff)
  t874 = (v15776 << 0x16)
  t875 = extract<31:0>((v15798 + v15790))
  t876 = (v15805 + 0x4e400000)
  t877 = extract<31:24>(v15808)
  t878 = extract<23:16>(v15808)
  t879 = extract<15:8>(v15808)
  t880 = (extract<31:0>(v15826) + 0x8)
  t881 = (v15828 & 0xffffff)
  t882 = (v15839 - 0x8)
  t883 = (extract<31:0>(v15864) + extract<31:0>(v15862))
  t884 = (v15866 & 0xffffff)
  t885 = (extract<31:0>(v15905) & extract<31:0>(v15862))
  t886 = (v15907 + extract<31:0>(v11451))
  t887 = extract<63:56>(v17779)
  t888 = extract<55:48>(v17779)
  t889 = extract<47:40>(v17779)
  t890 = extract<39:32>(v17779)
  t891 = extract<31:24>(v17779)
  t892 = extract<23:16>(v17779)
  t893 = extract<15:8>(v17779)
  t894 = extract<63:56>(v17881)
  t895 = extract<55:48>(v17881)
  t896 = extract<47:40>(v17881)
  t897 = extract<39:32>(v17881)
  t898 = extract<31:24>(v17881)
  t899 = extract<23:16>(v17881)
  t900 = extract<15:8>(v17881)
  t901 = extract<63:56>(v18083)
  t902 = extract<55:48>(v18083)
  t903 = extract<47:40>(v18083)
  t904 = extract<39:32>(v18083)
  t905 = extract<31:24>(v18083)
  t906 = extract<23:16>(v18083)
  t907 = extract<15:8>(v18083)
  t908 = extract<63:56>(v18267)
  t909 = extract<55:48>(v18267)
  t910 = extract<47:40>(v18267)
  t911 = extract<39:32>(v18267)
  t912 = extract<31:24>(v18267)
  t913 = extract<23:16>(v18267)
  t914 = extract<15:8>(v18267)
  t915 = extract<63:56>(v18370)
  t916 = extract<55:48>(v18370)
  t917 = extract<47:40>(v18370)
  t918 = extract<39:32>(v18370)
  t919 = extract<31:24>(v18370)
  t920 = extract<23:16>(v18370)
  t921 = extract<15:8>(v18370)
  t922 = extract<63:56>(v19141)
  t923 = extract<55:48>(v19141)
  t924 = extract<47:40>(v19141)
  t925 = extract<39:32>(v19141)
  t926 = extract<31:24>(v19141)
  t927 = extract<23:16>(v19141)
  t928 = extract<15:8>(v19141)
  t929 = extract<63:56>(v19154)
  t930 = extract<55:48>(v19154)
  t931 = extract<47:40>(v19154)
  t932 = extract<39:32>(v19154)
  t933 = extract<31:24>(v19154)
  t934 = extract<23:16>(v19154)
  t935 = extract<15:8>(v19154)
  t936 = extract<63:56>(v19180)
  t937 = extract<55:48>(v19180)
  t938 = extract<47:40>(v19180)
  t939 = extract<39:32>(v19180)
  t940 = extract<31:24>(v19180)
  t941 = extract<23:16>(v19180)
  t942 = extract<15:8>(v19180)
  t943 = extract<63:56>(v19193)
  t944 = extract<55:48>(v19193)
  t945 = extract<47:40>(v19193)
  t946 = extract<39:32>(v19193)
  t947 = extract<31:24>(v19193)
  t948 = extract<23:16>(v19193)
  t949 = extract<15:8>(v19193)
  t950 = extract<63:56>(v19206)
  t951 = extract<55:48>(v19206)
  t952 = extract<47:40>(v19206)
  t953 = extract<39:32>(v19206)
  t954 = extract<31:24>(v19206)
  t955 = extract<23:16>(v19206)
  t956 = extract<15:8>(v19206)
  t957 = extract<63:56>(v19537)
  t958 = extract<55:48>(v19537)
  t959 = extract<47:40>(v19537)
  t960 = extract<39:32>(v19537)
  t961 = extract<31:24>(v19537)
  t962 = extract<23:16>(v19537)
  t963 = extract<15:8>(v19537)
  t964 = extract<63:56>(v19870)
  t965 = extract<55:48>(v19870)
  t966 = extract<47:40>(v19870)
  t967 = extract<39:32>(v19870)
  t968 = extract<31:24>(v19870)
  t969 = extract<23:16>(v19870)
  t970 = extract<15:8>(v19870)
  t971 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v19879, v19880, v19881, v19882, v19883, v19884, v19885, v19886)
  t972 = concat(v19546, v19547, v19548, v19549, v19550, v19551, v19552, v19553, v19471, v19472, v19473, v19474, v19475, v19476, v19477, v19478)
  t973 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t974 = concat(v19209, v19210, v19211, v19212, v19213, v19214, v19215, v19216, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t975 = concat(v19196, v19197, v19198, v19199, v19200, v19201, v19202, v19203, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t976 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v19183, v19184, v19185, v19186, v19187, v19188, v19189, v19190)
  t977 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v19157, v19158, v19159, v19160, v19161, v19162, v19163, v19164)
  t978 = concat(v19144, v19145, v19146, v19147, v19148, v19149, v19150, v19151, v19131, v19132, v19133, v19134, v19135, v19136, v19137, v19138)
  t979 = extract<63:56>(v20359)
  t980 = extract<55:48>(v20359)
  t981 = extract<47:40>(v20359)
  t982 = extract<39:32>(v20359)
  t983 = extract<31:24>(v20359)
  t984 = extract<23:16>(v20359)
  t985 = extract<15:8>(v20359)
  t986 = extract<63:56>(v21313)
  t987 = extract<55:48>(v21313)
  t988 = extract<47:40>(v21313)
  t989 = extract<39:32>(v21313)
  t990 = extract<31:24>(v21313)
  t991 = extract<23:16>(v21313)
  t992 = extract<15:8>(v21313)
  t993 = extract<31:0>((0xc + v21283))
  t994 = (v21750 & 0x7fffffff)
  t995 = extract<63:56>(v21283)
  t996 = extract<55:48>(v21283)
  t997 = extract<47:40>(v21283)
  t998 = extract<39:32>(v21283)
  t999 = extract<31:24>(v21283)
  t1000 = extract<23:16>(v21283)
  t1001 = extract<15:8>(v21283)
  t1002 = extract<63:56>(v21776)
  t1003 = extract<55:48>(v21776)
  t1004 = extract<47:40>(v21776)
  t1005 = extract<39:32>(v21776)
  t1006 = extract<31:24>(v21776)
  t1007 = extract<23:16>(v21776)
  t1008 = extract<15:8>(v21776)
  t1009 = (v21755 - 0xc)
  t1010 = (extract<31:0>(v21776) + extract<31:0>(v21809))
  t1011 = extract<63:56>(v21838)
  t1012 = extract<55:48>(v21838)
  t1013 = extract<47:40>(v21838)
  t1014 = extract<39:32>(v21838)
  t1015 = extract<31:24>(v21838)
  t1016 = extract<23:16>(v21838)
  t1017 = extract<15:8>(v21838)
  t1018 = (v21811 & 0x7fffffff)
  t1019 = ((((v21803 == 1) ? 0x1 : 0x0) & ((v21861 == 1) ? 0x1 : 0x0)) + extract<7:0>(v21838))
  t1020 = zext<?>(v21880)
  t1021 = extract<63:56>(v21900)
  t1022 = extract<55:48>(v21900)
  t1023 = extract<47:40>(v21900)
  t1024 = extract<39:32>(v21900)
  t1025 = extract<31:24>(v21900)
  t1026 = extract<23:16>(v21900)
  t1027 = extract<15:8>(v21900)
  t1028 = extract<31:0>(v21915)
  t1029 = (v22205 >> 0x1e)
  t1030 = (v22216 >> 0x14)
  t1031 = (v22227 >> 0xa)
  t1032 = extract<63:56>(v21915)
  t1033 = extract<55:48>(v21915)
  t1034 = extract<47:40>(v21915)
  t1035 = extract<39:32>(v21915)
  t1036 = extract<31:24>(v21915)
  t1037 = extract<23:16>(v21915)
  t1038 = extract<15:8>(v21915)
  t1039 = ~(v22238)
  t1040 = (v22252 & 0x3ff)
  t1041 = (v22230 + extract<31:0>(v22272))
  t1042 = (v22274 & 0x3ff)
  t1043 = (v22274 + 0x3e0)
  t1044 = (v22295 & 0x3ff)
  t1045 = (v22304 - 0x3e0)
  t1046 = (extract<31:0>(v22343) & extract<31:0>(v22272))
  t1047 = (v22345 | extract<31:0>(v22327))
  t1048 = (v22353 + v22219)
  t1049 = (v22361 & 0x3ff)
  t1050 = (extract<31:0>(v21915) >> 0x1f)
  t1051 = extract<31:24>(v22440)
  t1052 = extract<23:16>(v22440)
  t1053 = extract<15:8>(v22440)
  t1054 = extract<7:0>(v22440)
  t1055 = zext<?>(v22515)
  t1056 = extract<63:56>(v22517)
  t1057 = extract<55:48>(v22517)
  t1058 = extract<47:40>(v22517)
  t1059 = extract<39:32>(v22517)
  t1060 = extract<31:24>(v22516)
  t1061 = extract<23:16>(v22516)
  t1062 = extract<15:8>(v22516)
  t1063 = extract<63:56>(v22544)
  t1064 = extract<55:48>(v22544)
  t1065 = extract<47:40>(v22544)
  t1066 = extract<39:32>(v22544)
  t1067 = extract<31:24>(v22544)
  t1068 = extract<23:16>(v22544)
  t1069 = extract<15:8>(v22544)
  t1070 = extract<63:56>(v22584)
  t1071 = extract<55:48>(v22584)
  t1072 = extract<47:40>(v22584)
  t1073 = extract<39:32>(v22584)
  t1074 = extract<31:24>(v22584)
  t1075 = extract<23:16>(v22584)
  t1076 = extract<15:8>(v22584)
  t1077 = extract<63:56>(v22597)
  t1078 = extract<55:48>(v22597)
  t1079 = extract<47:40>(v22597)
  t1080 = extract<39:32>(v22597)
  t1081 = extract<31:24>(v22597)
  t1082 = extract<23:16>(v22597)
  t1083 = extract<15:8>(v22597)
  t1084 = extract<63:56>(v22623)
  t1085 = extract<55:48>(v22623)
  t1086 = extract<47:40>(v22623)
  t1087 = extract<39:32>(v22623)
  t1088 = extract<31:24>(v22623)
  t1089 = extract<23:16>(v22623)
  t1090 = extract<15:8>(v22623)
  t1091 = extract<63:56>(v22636)
  t1092 = extract<55:48>(v22636)
  t1093 = extract<47:40>(v22636)
  t1094 = extract<39:32>(v22636)
  t1095 = extract<31:24>(v22636)
  t1096 = extract<23:16>(v22636)
  t1097 = extract<15:8>(v22636)
  t1098 = extract<63:56>(v22703)
  t1099 = extract<55:48>(v22703)
  t1100 = extract<47:40>(v22703)
  t1101 = extract<39:32>(v22703)
  t1102 = extract<31:24>(v22703)
  t1103 = extract<23:16>(v22703)
  t1104 = extract<15:8>(v22703)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412aaf8f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140aa65fb: mov rbp, rsp
    rbp = v2770;

    // 0x140aa6605: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x140aa660a: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140aa6619: sub rax, r13
    rax = t1;

    // 0x140aa6635: mov r15, rdx
    r15 = v2834;

    // 0x140aa6658: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140aa666d: setb bl
    rbx = t2;

    // 0x140aa667d: mov rsi, r11
    rsi = v2879;

    // 0x140aa6680: xor rsi, rdx
    rsi = v2897;

    // 0x140aa6687: mov rcx, rsi
    rcx = v2908;

    // 0x140aa668e: mov r10, rsi
    r10 = v2908;

    // 0x140aa66a2: mov r8, r11
    r8 = v2879;

    // 0x140aa66a5: xor r8, rdi
    r8 = v2937;

    // 0x140aa66ac: mov rcx, r8
    rcx = v2948;

    // 0x140aa66b3: mov r9, r8
    r9 = v2948;

    // 0x140aa66e5: mov rsi, r11
    rsi = v2879;

    // 0x140aa66e8: xor rsi, rdx
    rsi = v3015;

    // 0x140aa66ef: mov rcx, rsi
    rcx = v3026;

    // 0x140aa66f6: mov rdi, rsi
    rdi = v3026;

    // 0x140aa6703: mov ecx, ebx
    rcx = t3;

    // 0x140aa6705: or cl, r15b
    rcx = t4;

    // 0x140aa670f: mov r15, r10
    r15 = v2984;

    // 0x140aa6729: imul rax, rbx
    rax = v2798;

    // 0x140aa6749: or r9, r8
    r9 = v3008;

    // 0x140aa6768: mov r10, r11
    r10 = v2879;

    // 0x140aa676b: xor r10, r8
    r10 = v3157;

    // 0x140aa6772: mov rcx, r10
    rcx = v3179;

    // 0x140aa6779: mov r9, r10
    r9 = v3179;

    // 0x140aa678a: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140aa6795: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140aa67a1: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140aa67b9: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140aa67c8: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x140aa67d4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140aa67e3: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140aa67f2: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140aa6801: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140aa681f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140aa682e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140aa683d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140aa6886: imul rax, r10
    rax = v3463;

    // 0x140aa689a: mov r9, rbx
    r9 = v3105;

    // 0x140aa689d: imul rdx, rbx
    rdx = v3479;

    // 0x140aa68d3: imul rdx, r10
    rdx = v3543;

    // 0x140aa68e0: imul rcx, rbx
    rcx = v3557;

    // 0x140aa6919: imul rdx, r10
    rdx = v3619;

    // 0x140aa6926: imul rcx, rbx
    rcx = v3633;

    // 0x140aa695f: imul rdx, r10
    rdx = v3695;

    // 0x140aa696c: imul rcx, rbx
    rcx = v3709;

    // 0x140aa69a5: mov r15, r8
    r15 = v3461;

    // 0x140aa69a8: imul rdx, r10
    rdx = v3771;

    // 0x140aa69b5: imul rcx, rbx
    rcx = v3787;

    // 0x140aa69f7: mov rsi, rcx
    rsi = v3872;

    // 0x140aa6a0e: mov rax, r8
    rax = v3461;

    // 0x140aa6a21: mov rax, r13
    rax = v3469;

    // 0x140aa6a24: mov rbx, qword ptr [rbp - 0x1a8]
    rbx = v3271;

    // 0x140aa6a2b: sub rax, rbx
    rax = t5;

    // 0x140aa6a2e: imul rsi, rax
    rsi = v3920;

    // 0x140aa6a32: sub rcx, rbx
    rcx = t6;

    // 0x140aa6a35: sub rcx, rsi
    rcx = t7;

    // 0x140aa6a42: add rdi, rcx
    rdi = t8;

    // 0x140aa6a45: imul rdx, r10
    rdx = v3908;

    // 0x140aa6a49: add rdi, rdx
    rdi = t9;

    // 0x140aa6a4c: sub rax, rsi
    rax = t10;

    // 0x140aa6a4f: lea rcx, [rsi + rbx]
    rcx = t11;

    // 0x140aa6a5b: add rcx, rdi
    rcx = v3978;

    // 0x140aa6a5e: sub rax, rdi
    rax = v3970;

    // 0x140aa6a91: mov rdx, r8
    rdx = v3461;

    // 0x140aa6a94: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2879;

    // 0x140aa6a9b: sub rdx, r11
    rdx = v4047;

    // 0x140aa6a9e: imul rdx, r10
    rdx = v4051;

    // 0x140aa6aa2: mov rsi, r13
    rsi = v3469;

    // 0x140aa6aa5: sub rsi, r11
    rsi = v4063;

    // 0x140aa6aab: add rdx, r11
    rdx = v4059;

    // 0x140aa6aae: imul rsi, r9
    rsi = v4073;

    // 0x140aa6aca: mov r8, r11
    r8 = v4049;

    // 0x140aa6acd: mov r9, r11
    r9 = v4049;

    // 0x140aa6af8: or rax, rdi
    rax = v4113;

    // 0x140aa6b03: mov rdx, r8
    rdx = v4122;

    // 0x140aa6b0f: mov r11, rdx
    r11 = v4218;

    // 0x140aa6b31: or rax, rcx
    rax = v4267;

    // 0x140aa6b34: mov rcx, r15
    rcx = v3773;

    // 0x140aa6b41: imul rcx, r10
    rcx = v4283;

    // 0x140aa6b45: mov rdx, r13
    rdx = v3469;

    // 0x140aa6b48: mov rbx, r13
    rbx = v3469;

    // 0x140aa6b54: mov r13, qword ptr [rbp - 0x18]
    r13 = v3105;

    // 0x140aa6b58: imul rdx, r13
    rdx = v4326;

    // 0x140aa6b82: mov rdx, rcx
    rdx = v4396;

    // 0x140aa6b89: or r8, rdx
    r8 = v4372;

    // 0x140aa6ba3: or r8, rdx
    r8 = v4452;

    // 0x140aa6ba9: imul r15, r10
    r15 = v4466;

    // 0x140aa6bb7: imul rbx, r13
    rbx = v4497;

    // 0x140aa6bc5: mov r9, qword ptr [rbp - 0x160]
    r9 = v3587;

    // 0x140aa6bd2: mov r10, qword ptr [rbp - 0x168]
    r10 = v3663;

    // 0x140aa6beb: mov r14, r10
    r14 = v4533;

    // 0x140aa6bf1: mov r15, r9
    r15 = v4522;

    // 0x140aa6bfd: mov r11, rax
    r11 = v4557;

    // 0x140aa6c13: mov rdx, rdi
    rdx = v4590;

    // 0x140aa6c54: mov r15, rdx
    r15 = v4693;

    // 0x140aa6cf9: mov rax, qword ptr [rbp - 0x160]
    rax = v3587;

    // 0x140aa6d07: mov rax, qword ptr [rbp - 0x168]
    rax = v3663;

    // 0x140aa6d30: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4557;

    // 0x140aa6d46: mov r13, qword ptr [rbp - 0x188]
    r13 = v4764;

    // 0x140aa6d60: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4673;

    // 0x140aa6dab: mov r15, qword ptr [rbp - 0x78]
    r15 = v4813;

    // 0x140aa6daf: mov rcx, qword ptr [rbp - 0x190]
    rcx = v4731;

    // 0x140aa6e04: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4474;

    // 0x140aa6e33: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2879;

    // 0x140aa6e47: mov rax, qword ptr [rbp - 0xe0]
    rax = v4126;

    // 0x140aa6e57: or rsi, rax
    rsi = v5411;

    // 0x140aa6e5f: mov rax, qword ptr [rbp - 0xb8]
    rax = v4218;

    // 0x140aa6e7e: or rsi, rax
    rsi = v5488;

    // 0x140aa6e81: mov r8, rsi
    r8 = v5495;

    // 0x140aa6e84: mov rax, rdi
    rax = v5405;

    // 0x140aa6ece: mov rsi, rcx
    rsi = v5597;

    // 0x140aa6ed8: mov rax, qword ptr [rbp - 0x150]
    rax = v3739;

    // 0x140aa6ee7: mov rdi, rax
    rdi = v5618;

    // 0x140aa6eff: imul r9, qword ptr [rbp - 0x88]
    r9 = v5670;

    // 0x140aa6f1b: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5703;

    // 0x140aa6f26: mov r8, rdi
    r8 = v5645;

    // 0x140aa6fa2: mov r15, rdi
    r15 = v5904;

    // 0x140aa7054: mov r11, qword ptr [rbp - 0x150]
    r11 = v3739;

    // 0x140aa7074: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v5904;

    // 0x140aa709c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2879;

    // 0x140aa70de: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4505;

    // 0x140aa70e2: mov r14, qword ptr [rbp - 0x80]
    r14 = v5322;

    // 0x140aa711a: mov rdx, qword ptr [rbp - 0x2c0]
    rdx = v6208;

    // 0x140aa718e: mov rax, qword ptr [rbp - 0x110]
    rax = v5502;

    // 0x140aa7195: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5678;

    // 0x140aa71bf: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5711;

    // 0x140aa71c6: mov rax, qword ptr [rbp - 0xa8]
    rax = v2879;

    // 0x140aa71dd: mov rax, qword ptr [rbp - 0xe0]
    rax = v4126;

    // 0x140aa71ed: or r12, rax
    r12 = v6717;

    // 0x140aa71f5: mov rax, qword ptr [rbp - 0xb8]
    rax = v4218;

    // 0x140aa7214: or r12, rax
    r12 = v6794;

    // 0x140aa7217: mov r8, qword ptr [rbp - 0x108]
    r8 = v3828;

    // 0x140aa7221: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3511;

    // 0x140aa723b: imul rdi, qword ptr [rbp - 0x88]
    rdi = v6843;

    // 0x140aa7254: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6876;

    // 0x140aa7262: mov r10, rdx
    r10 = v6812;

    // 0x140aa72b9: mov r9, rdx
    r9 = v7010;

    // 0x140aa737f: mov rdx, r8
    rdx = v6808;

    // 0x140aa738d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3511;

    // 0x140aa73e4: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7010;

    // 0x140aa7456: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6851;

    // 0x140aa74a8: mov rax, qword ptr [rbp - 0xa8]
    rax = v2879;

    // 0x140aa74be: mov r11, rcx
    r11 = v7778;

    // 0x140aa74c4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4126;

    // 0x140aa74cd: mov rdx, rcx
    rdx = v7806;

    // 0x140aa74d4: or r11, rdx
    r11 = v7800;

    // 0x140aa74fb: or r11, rdx
    r11 = v7870;

    // 0x140aa74fe: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x140aa7505: mov edx, eax
    rdx = t12;

    // 0x140aa7507: shr edx, 2
    rdx = t13;

    // 0x140aa750f: and edx, ecx
    rdx = t14;

    // 0x140aa7517: mov edi, eax
    rdi = t15;

    // 0x140aa7519: shr edi, 0xe
    rdi = t16;

    // 0x140aa751c: and edi, ecx
    rdi = t17;

    // 0x140aa7524: imul esi, edx, 0x54
    rsi = t18;

    // 0x140aa752d: shl esi, 0xc
    rsi = t19;

    // 0x140aa7530: imul eax, edx, 0xb01
    rax = t20;

    // 0x140aa753c: add esi, eax
    rsi = t21;

    // 0x140aa753e: imul eax, edi, 0xb01
    rax = t22;

    // 0x140aa754b: shl eax, 0xc
    rax = t23;

    // 0x140aa754e: add eax, esi
    rax = t24;

    // 0x140aa7550: mov r9, rax
    r9 = v8006;

    // 0x140aa7553: mov rax, qword ptr [rbp - 0x40]
    rax = v4004;

    // 0x140aa755e: lea edx, [rax + r9]
    rdx = t24;

    // 0x140aa7562: mov r10, rax
    r10 = v8016;

    // 0x140aa7565: mov edi, edx
    rdi = t24;

    // 0x140aa7567: sub edx, ecx
    rdx = t24;

    // 0x140aa757a: imul rcx, qword ptr [rbp - 0x88]
    rcx = v8062;

    // 0x140aa7596: imul rax, qword ptr [rbp - 0x18]
    rax = v8095;

    // 0x140aa75a5: mov r11, r10
    r11 = v8037;

    // 0x140aa75b4: and esi, eax
    rsi = t25;

    // 0x140aa75c3: mov esi, r9d
    rsi = t24;

    // 0x140aa75c6: and esi, eax
    rsi = t26;

    // 0x140aa75c8: mov r13, rsi
    r13 = v8162;

    // 0x140aa75d2: mov eax, r9d
    rax = t24;

    // 0x140aa75d5: and eax, ebx
    rax = t27;

    // 0x140aa75dd: and edi, ebx
    rdi = t28;

    // 0x140aa75e5: mov esi, edx
    rsi = t24;

    // 0x140aa75e7: and esi, r15d
    rsi = t29;

    // 0x140aa75ea: add esi, esi
    rsi = t30;

    // 0x140aa75ec: add r15d, edx
    r15 = t31;

    // 0x140aa75ef: neg esi
    rsi = t32;

    // 0x140aa75f1: lea r10d, [rdx + rsi]
    r10 = t33;

    // 0x140aa75f5: add r10d, 0x147
    r10 = t34;

    // 0x140aa75fc: mov r9d, edx
    r9 = t24;

    // 0x140aa7604: and r9d, eax
    r9 = t35;

    // 0x140aa7607: and r15d, eax
    r15 = t36;

    // 0x140aa760a: and r10d, eax
    r10 = t37;

    // 0x140aa7616: mov r12, rdx
    r12 = v8288;

    // 0x140aa7623: mov esi, r13d
    rsi = t26;

    // 0x140aa7626: shr esi, 0xb
    rsi = t38;

    // 0x140aa7629: mov edx, esi
    rdx = t38;

    // 0x140aa762f: and edx, eax
    rdx = t39;

    // 0x140aa7649: mov eax, r13d
    rax = t26;

    // 0x140aa764c: shr eax, 0xa
    rax = t40;

    // 0x140aa7660: seta dl
    rdx = t41;

    // 0x140aa7663: add esi, r12d
    rsi = t38;

    // 0x140aa7666: add esi, edx
    rsi = t42;

    // 0x140aa7668: mov eax, esi
    rax = t42;

    // 0x140aa766a: and eax, r8d
    rax = t43;

    // 0x140aa766d: mov ebx, eax
    rbx = t43;

    // 0x140aa7675: sub esi, r13d
    rsi = t42;

    // 0x140aa7687: sub esi, eax
    rsi = t42;

    // 0x140aa7689: mov eax, esi
    rax = t42;

    // 0x140aa768b: and eax, r8d
    rax = t44;

    // 0x140aa7698: mov r9d, esi
    r9 = t42;

    // 0x140aa769b: adc r9w, 0
    r9 = t45;

    // 0x140aa76a0: add esi, esi
    rsi = t46;

    // 0x140aa76a2: and esi, 0x1f0
    rsi = t47;

    // 0x140aa76af: seta r12b
    r12 = t48;

    // 0x140aa76b3: add r9d, 0xf8
    r9 = t49;

    // 0x140aa76ba: mov r15d, r9d
    r15 = t49;

    // 0x140aa76bd: sub r9d, r12d
    r9 = t50;

    // 0x140aa76c0: sub r9d, esi
    r9 = t51;

    // 0x140aa76c3: mov eax, r9d
    rax = t51;

    // 0x140aa76c6: shl r9d, 0xb
    r9 = t52;

    // 0x140aa76ca: or r9d, r10d
    r9 = t53;

    // 0x140aa76cd: and r15d, r8d
    r15 = t54;

    // 0x140aa76d0: and eax, r8d
    rax = t55;

    // 0x140aa76e9: seta cl
    rcx = t56;

    // 0x140aa76ec: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8320;

    // 0x140aa76f0: lea r10d, [rdx + rdi]
    r10 = t57;

    // 0x140aa76fd: sete dil
    rdi = t58;

    // 0x140aa7701: and edi, edx
    rdi = t59;

    // 0x140aa7703: or edi, ecx
    rdi = t60;

    // 0x140aa7705: imul ecx, dword ptr [rbp - 0x238], 0xfd6
    rcx = t61;

    // 0x140aa770f: imul ebx, dword ptr [rbp - 0x230], 0x54
    rbx = t62;

    // 0x140aa7716: add ebx, ecx
    rbx = t63;

    // 0x140aa7718: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2792;

    // 0x140aa771f: shr rcx, 0x1a
    rcx = t64;

    // 0x140aa7729: and ecx, r10d
    rcx = t65;

    // 0x140aa772c: mov r8, qword ptr [rbp - 0x200]
    r8 = v8162;

    // 0x140aa7733: mov r10d, r8d
    r10 = t26;

    // 0x140aa7736: shr r10d, 0x16
    r10 = t66;

    // 0x140aa773a: mov r14d, dword ptr [rbp - 0x240]
    r14 = t18;

    // 0x140aa7741: shr r14d, 0xc
    r14 = t67;

    // 0x140aa7745: mov rax, qword ptr [rbp - 0x220]
    rax = v7982;

    // 0x140aa774c: shr eax, 0xc
    rax = t68;

    // 0x140aa774f: imul ecx, ecx, 0xb01
    rcx = t69;

    // 0x140aa7758: mov edx, dword ptr [rbp - 0x228]
    rdx = t25;

    // 0x140aa7764: seta r11b
    r11 = t70;

    // 0x140aa7768: add ecx, ebx
    rcx = t71;

    // 0x140aa776a: add eax, r14d
    rax = t72;

    // 0x140aa776d: add eax, ecx
    rax = t73;

    // 0x140aa7772: adc eax, r11d
    rax = t74;

    // 0x140aa7775: lea edx, [r10 + rax*4]
    rdx = t75;

    // 0x140aa7780: shr r8d, 0x15
    r8 = t76;

    // 0x140aa7784: lea r8d, [r8 + rax*8]
    r8 = t77;

    // 0x140aa778f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4004;

    // 0x140aa779f: mov r8, qword ptr [rbp - 0x58]
    r8 = v8633;

    // 0x140aa77a3: add edx, r8d
    rdx = t75;

    // 0x140aa77a6: sub edx, ecx
    rdx = t75;

    // 0x140aa77a8: add edx, edi
    rdx = t78;

    // 0x140aa77ac: mov r11d, dword ptr [rbp - 0x210]
    r11 = t44;

    // 0x140aa77be: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v6884;

    // 0x140aa77c5: mov r8, qword ptr [rbp - 0x90]
    r8 = v7658;

    // 0x140aa77f4: sub edx, edi
    rdx = t78;

    // 0x140aa77f6: mov ecx, edx
    rcx = t78;

    // 0x140aa77f8: and ecx, 0x1a9
    rcx = t79;

    // 0x140aa7808: seta dil
    rdi = t80;

    // 0x140aa780f: mov ebx, r12d
    rbx = t81;

    // 0x140aa7812: or bx, si
    rbx = t82;

    // 0x140aa7815: sete r8b
    r8 = t83;

    // 0x140aa7819: and r8d, r12d
    r8 = t84;

    // 0x140aa781c: or r8d, edi
    r8 = t85;

    // 0x140aa7823: mov rsi, qword ptr [rbp - 0x178]
    rsi = v7877;

    // 0x140aa782a: mov rdi, qword ptr [rbp - 0x258]
    rdi = v8070;

    // 0x140aa7835: lea ecx, [r8 + rcx*2]
    rcx = t86;

    // 0x140aa7839: adc dx, 0
    rdx = t87;

    // 0x140aa783d: sub edx, ecx
    rdx = t88;

    // 0x140aa783f: shl edx, 0x16
    rdx = t89;

    // 0x140aa7847: and r9d, ecx
    r9 = t90;

    // 0x140aa784a: lea eax, [rdx + r9]
    rax = t91;

    // 0x140aa784e: add eax, 0x6a400000
    rax = t92;

    // 0x140aa7853: mov rcx, qword ptr [rbp - 0x180]
    rcx = v8103;

    // 0x140aa785d: mov r11, qword ptr [rbp - 0x38]
    r11 = v3284;

    // 0x140aa7861: mov rax, r11
    rax = v9148;

    // 0x140aa787f: mov rbx, qword ptr [rbp - 0x198]
    rbx = v2794;

    // 0x140aa7899: imul rax, qword ptr [rbp - 0x1d0]
    rax = v9194;

    // 0x140aa78a1: mov r15, qword ptr [rbp - 0xa8]
    r15 = v2879;

    // 0x140aa78bb: mov r8, qword ptr [rbp - 0xe0]
    r8 = v4126;

    // 0x140aa78c5: mov rsi, r8
    rsi = v9238;

    // 0x140aa78cc: or rcx, rsi
    rcx = v9212;

    // 0x140aa78f5: or rcx, rsi
    rcx = v9302;

    // 0x140aa7909: imul rdx, qword ptr [rbp - 0x88]
    rdx = v9318;

    // 0x140aa7914: mov r8, qword ptr [rbp - 0x158]
    r8 = v2866;

    // 0x140aa791f: add rsi, rdx
    rsi = v9326;

    // 0x140aa7922: add rdx, rax
    rdx = v9202;

    // 0x140aa795c: mov rax, r8
    rax = v9348;

    // 0x140aa7963: add rcx, rdi
    rcx = v9418;

    // 0x140aa7982: mov rsi, r10
    rsi = v9152;

    // 0x140aa7988: mov rcx, rsi
    rcx = v9464;

    // 0x140aa79a7: mov r10, rax
    r10 = v9501;

    // 0x140aa79aa: mov rax, r8
    rax = v9455;

    // 0x140aa79b0: mov r8, r11
    r8 = v9148;

    // 0x140aa79b3: add rax, rdx
    rax = v9511;

    // 0x140aa79ca: mov rcx, rsi
    rcx = v9464;

    // 0x140aa79e4: add r9, rdx
    r9 = v9573;

    // 0x140aa79f4: mov rcx, rsi
    rcx = v9464;

    // 0x140aa7a0b: mov rdx, r8
    rdx = v9519;

    // 0x140aa7a11: add r11, rdi
    r11 = v9624;

    // 0x140aa7a28: mov rcx, rsi
    rcx = v9464;

    // 0x140aa7a49: add rdi, r8
    rdi = v9695;

    // 0x140aa7a59: mov rcx, rsi
    rcx = v9464;

    // 0x140aa7a73: mov rbx, rax
    rbx = v9744;

    // 0x140aa7a80: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3258;

    // 0x140aa7a87: mov r11, rax
    r11 = v9756;

    // 0x140aa7a91: mov rcx, r11
    rcx = v9767;

    // 0x140aa7a98: mov rdx, r11
    rdx = v9767;

    // 0x140aa7aa2: add rbx, r8
    rbx = v9752;

    // 0x140aa7abd: mov r10, rax
    r10 = v9756;

    // 0x140aa7ac7: mov rcx, r10
    rcx = v9837;

    // 0x140aa7ace: mov r8, r10
    r8 = v9837;

    // 0x140aa7ae5: mov r14, rax
    r14 = v9756;

    // 0x140aa7aef: mov rcx, r14
    rcx = v9884;

    // 0x140aa7af6: mov r10, r14
    r10 = v9884;

    // 0x140aa7afd: shr r10, cl
    r10 = v9899;

    // 0x140aa7b15: mov rbx, rax
    rbx = v9756;

    // 0x140aa7b1f: mov rcx, rbx
    rcx = v9939;

    // 0x140aa7b26: mov r14, rbx
    r14 = v9939;

    // 0x140aa7b65: mov rdx, rax
    rdx = v10048;

    // 0x140aa7bb9: mov rbx, r8
    rbx = v10144;

    // 0x140aa7bbc: xor rbx, r11
    rbx = v10146;

    // 0x140aa7bc3: mov rcx, rbx
    rcx = v10157;

    // 0x140aa7bca: mov r10, rbx
    r10 = v10157;

    // 0x140aa7be1: mov r14, r8
    r14 = v10144;

    // 0x140aa7be4: xor r14, rbx
    r14 = v10193;

    // 0x140aa7beb: mov rcx, r14
    rcx = v10204;

    // 0x140aa7bf2: mov r15, r14
    r15 = v10204;

    // 0x140aa7c24: mov r14, r8
    r14 = v10144;

    // 0x140aa7c27: xor r14, r11
    r14 = v10267;

    // 0x140aa7c2e: mov rcx, r14
    rcx = v10278;

    // 0x140aa7c35: mov r15, r14
    r15 = v10278;

    // 0x140aa7c64: xor r8, r14
    r8 = v10337;

    // 0x140aa7c6b: mov rcx, r8
    rcx = v10346;

    // 0x140aa7c72: mov r15, r8
    r15 = v10346;

    // 0x140aa7c96: mov r13, qword ptr [rbp - 0x40]
    r13 = v4004;

    // 0x140aa7cfa: mov r15, r13
    r15 = v10405;

    // 0x140aa7cfd: xor r15, r11
    r15 = v10547;

    // 0x140aa7d04: mov rcx, r15
    rcx = v10558;

    // 0x140aa7d0b: mov r14, r15
    r14 = v10558;

    // 0x140aa7d1f: mov r10, r13
    r10 = v10405;

    // 0x140aa7d22: xor r10, r12
    r10 = v10587;

    // 0x140aa7d29: mov rcx, r10
    rcx = v10598;

    // 0x140aa7d30: mov rax, r10
    rax = v10598;

    // 0x140aa7d62: mov r14, r13
    r14 = v10405;

    // 0x140aa7d65: xor r14, r10
    r14 = v10665;

    // 0x140aa7d6c: mov rcx, r14
    rcx = v10676;

    // 0x140aa7d73: mov r15, r14
    r15 = v10676;

    // 0x140aa7d9e: mov r15, r13
    r15 = v10405;

    // 0x140aa7da1: xor r15, r10
    r15 = v10732;

    // 0x140aa7da8: mov rcx, r15
    rcx = v10743;

    // 0x140aa7daf: mov r12, r15
    r12 = v10743;

    // 0x140aa7de3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9521;

    // 0x140aa7e42: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v3271;

    // 0x140aa7e49: mov rdx, r8
    rdx = v10956;

    // 0x140aa7e4c: and rdx, rax
    rdx = t93;

    // 0x140aa7e52: or rdx, rax
    rdx = t94;

    // 0x140aa7e5c: mov r10, rdx
    r10 = v10969;

    // 0x140aa7e5f: mov r9, qword ptr [rbp - 0xb8]
    r9 = v10126;

    // 0x140aa7e7b: imul rcx, rdx
    rcx = t95;

    // 0x140aa7e8d: add rdx, rcx
    rdx = v11008;

    // 0x140aa7e90: mov r10, rdx
    r10 = v11018;

    // 0x140aa7e9a: mov ecx, r8d
    rcx = t96;

    // 0x140aa7e9d: and ecx, 0xffffff00
    rcx = t97;

    // 0x140aa7ea3: or ecx, eax
    rcx = t98;

    // 0x140aa7eac: mov r8, rcx
    r8 = v11051;

    // 0x140aa7ec4: imul rax, rcx
    rax = t99;

    // 0x140aa7ed6: add rcx, rax
    rcx = v11088;

    // 0x140aa7ed9: mov r8, rcx
    r8 = v11098;

    // 0x140aa7eed: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9632;

    // 0x140aa7f10: mov rdx, qword ptr [rbp - 0x198]
    rdx = v2794;

    // 0x140aa7f1a: mov rax, rsi
    rax = v9464;

    // 0x140aa7f2d: mov rbx, qword ptr [rbp - 0x178]
    rbx = v9507;

    // 0x140aa7f38: mov r14, qword ptr [rbp - 0x38]
    r14 = v3284;

    // 0x140aa7f3f: add r11, rcx
    r11 = v11168;

    // 0x140aa7f56: mov rax, rsi
    rax = v9464;

    // 0x140aa7f70: add r11, rcx
    r11 = v11228;

    // 0x140aa7f9e: add rcx, rax
    rcx = v11286;

    // 0x140aa7fa8: add r9, r8
    r9 = v11106;

    // 0x140aa7fb2: add rdi, r10
    rdi = v11026;

    // 0x140aa7fbc: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2792;

    // 0x140aa7fc3: mov eax, edx
    rax = t100;

    // 0x140aa7fca: and eax, esi
    rax = t101;

    // 0x140aa7fcc: lea ecx, [rdx + 0xc]
    rcx = t102;

    // 0x140aa7fcf: and ecx, esi
    rcx = t103;

    // 0x140aa7fd1: mov r8, rdx
    r8 = v11351;

    // 0x140aa7fd4: mov rdi, rdx
    rdi = v11351;

    // 0x140aa7fd7: shr r8, 0x18
    r8 = t104;

    // 0x140aa7fe2: mov edx, r8d
    rdx = t105;

    // 0x140aa7fe5: and edx, esi
    rdx = t106;

    // 0x140aa7fe9: adc r8d, 0
    r8 = t107;

    // 0x140aa7fed: mov eax, r8d
    rax = t107;

    // 0x140aa7ff0: shl r8, 0x18
    r8 = t108;

    // 0x140aa7ff4: or r8, rcx
    r8 = t109;

    // 0x140aa7ff7: and eax, esi
    rax = t110;

    // 0x140aa7ff9: shr rdi, 0x30
    rdi = t111;

    // 0x140aa8006: mov eax, edi
    rax = t112;

    // 0x140aa8008: adc ax, 0
    rax = t113;

    // 0x140aa800c: movzx eax, ax
    rax = t114;

    // 0x140aa800f: shl rax, 0x30
    rax = t115;

    // 0x140aa801d: and r8, rcx
    r8 = t116;

    // 0x140aa8020: or r8, rax
    r8 = t117;

    // 0x140aa8031: sub rcx, r8
    rcx = t118;

    // 0x140aa8034: imul rcx, qword ptr [rbp - 0x88]
    rcx = v11528;

    // 0x140aa804a: sub rax, r8
    rax = t119;

    // 0x140aa804d: sub rax, rcx
    rax = t120;

    // 0x140aa8050: imul rax, qword ptr [rbp - 0x18]
    rax = v11561;

    // 0x140aa805c: mov rax, qword ptr [rbp - 0x168]
    rax = v3663;

    // 0x140aa806b: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3739;

    // 0x140aa8072: mov r10, qword ptr [rbp - 0x108]
    r10 = v3828;

    // 0x140aa807f: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3587;

    // 0x140aa808f: mov rdi, qword ptr [rbp - 0x2d0]
    rdi = v4590;

    // 0x140aa80a5: mov rcx, r10
    rcx = v11598;

    // 0x140aa80c3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3511;

    // 0x140aa80f1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8014;

    // 0x140aa80fe: add r10d, edi
    r10 = t24;

    // 0x140aa8101: sub r10d, eax
    r10 = t24;

    // 0x140aa8106: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5597;

    // 0x140aa810d: lea eax, [r10 + rdi]
    rax = t24;

    // 0x140aa8111: sub eax, ebx
    rax = t24;

    // 0x140aa8113: mov r13d, r10d
    r13 = t24;

    // 0x140aa8116: sub r10d, ebx
    r10 = t24;

    // 0x140aa8119: mov r8d, r10d
    r8 = t24;

    // 0x140aa8122: mov r15d, eax
    r15 = t24;

    // 0x140aa8125: sub eax, r10d
    rax = t24;

    // 0x140aa812d: mov ebx, eax
    rbx = t24;

    // 0x140aa812f: and ebx, edi
    rbx = t121;

    // 0x140aa8131: add ebx, ebx
    rbx = t122;

    // 0x140aa8133: mov r10d, eax
    r10 = t24;

    // 0x140aa8136: add eax, edi
    rax = t123;

    // 0x140aa8138: mov edi, eax
    rdi = t123;

    // 0x140aa813a: sub eax, ebx
    rax = t124;

    // 0x140aa813c: mov r11, qword ptr [rbp - 0x10]
    r11 = v7010;

    // 0x140aa815e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11712;

    // 0x140aa8185: and r15d, ebx
    r15 = t125;

    // 0x140aa818f: and r13d, ebx
    r13 = t126;

    // 0x140aa8199: and r8d, ebx
    r8 = t127;

    // 0x140aa81a3: and r10d, ebx
    r10 = t128;

    // 0x140aa81ad: and edi, ebx
    rdi = t129;

    // 0x140aa81b5: and eax, ebx
    rax = t130;

    // 0x140aa81bd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7048;

    // 0x140aa81c4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v5868;

    // 0x140aa81d1: mov rax, qword ptr [rbp - 0xb0]
    rax = v8288;

    // 0x140aa81da: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v4779;

    // 0x140aa81e8: mov r11, qword ptr [rbp - 0x28]
    r11 = v8320;

    // 0x140aa81ec: add r11d, edi
    r11 = t38;

    // 0x140aa8216: mov rdx, qword ptr [rbp - 0x1e8]
    rdx = v11986;

    // 0x140aa8223: mov rdi, rax
    rdi = v12315;

    // 0x140aa8226: mov r13, qword ptr [rbp - 0x60]
    r13 = v5942;

    // 0x140aa8242: mov rbx, rsi
    rbx = v12013;

    // 0x140aa824f: mov rsi, qword ptr [rbp - 0x2c8]
    rsi = v4828;

    // 0x140aa825f: mov r8, qword ptr [rbp - 0x78]
    r8 = v4813;

    // 0x140aa8268: mov r11, rsi
    r11 = v12411;

    // 0x140aa82b4: mov rax, qword ptr [rbp - 0x1e0]
    rax = v12027;

    // 0x140aa82c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11951;

    // 0x140aa82d1: mov r9, r12
    r9 = v12211;

    // 0x140aa82dd: mov rsi, r9
    rsi = v12589;

    // 0x140aa82f7: mov r11, r13
    r11 = v12321;

    // 0x140aa8304: mov r14, qword ptr [rbp - 0x20]
    r14 = v12369;

    // 0x140aa8344: mov ebx, dword ptr [rbp - 0x12c]
    rbx = t126;

    // 0x140aa835c: mov r13, qword ptr [rbp - 0x108]
    r13 = v12061;

    // 0x140aa8372: mov r12, qword ptr [rbp - 0xa0]
    r12 = v5868;

    // 0x140aa8392: mov r9, rax
    r9 = v12535;

    // 0x140aa839c: mov r10, qword ptr [rbp - 0x78]
    r10 = v4813;

    // 0x140aa83c2: mov r14, qword ptr [rbp - 0x18]
    r14 = v12545;

    // 0x140aa83c6: mov r11, qword ptr [rbp - 0x70]
    r11 = v12697;

    // 0x140aa8409: mov edx, dword ptr [rbp - 0x98]
    rdx = t125;

    // 0x140aa8416: seta cl
    rcx = t131;

    // 0x140aa8431: mov rcx, r13
    rcx = v12797;

    // 0x140aa843f: mov r15, r10
    r15 = v12871;

    // 0x140aa844b: mov r12, qword ptr [rbp - 0x68]
    r12 = v12213;

    // 0x140aa8458: mov r13, qword ptr [rbp - 0x60]
    r13 = v12321;

    // 0x140aa8462: mov r8, qword ptr [rbp - 0x20]
    r8 = v12369;

    // 0x140aa8469: mov r9, qword ptr [rbp - 0xd0]
    r9 = v12446;

    // 0x140aa8482: mov rdi, r12
    rdi = v13202;

    // 0x140aa8485: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v12807;

    // 0x140aa848c: mov r10, qword ptr [rbp - 0x38]
    r10 = v12971;

    // 0x140aa849a: mov rcx, rdi
    rcx = v13220;

    // 0x140aa84aa: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5904;

    // 0x140aa84d8: mov r12, qword ptr [rbp - 0x28]
    r12 = v12234;

    // 0x140aa84dc: add edi, r12d
    rdi = t38;

    // 0x140aa84e2: add edi, ecx
    rdi = t38;

    // 0x140aa84e4: mov rdx, qword ptr [rbp - 0x140]
    rdx = v12317;

    // 0x140aa84eb: sub edi, edx
    rdi = t38;

    // 0x140aa84ed: sub edi, r13d
    rdi = t38;

    // 0x140aa84f4: add edi, r11d
    rdi = t38;

    // 0x140aa84f7: mov r15, r8
    r15 = v13164;

    // 0x140aa84fa: sub edi, r15d
    rdi = t38;

    // 0x140aa84fd: sub edi, r9d
    rdi = t38;

    // 0x140aa8500: add edi, esi
    rdi = t38;

    // 0x140aa8505: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12545;

    // 0x140aa8509: sub edi, esi
    rdi = t38;

    // 0x140aa850b: sub edi, dword ptr [rbp - 0x70]
    rdi = t38;

    // 0x140aa8514: add edi, ebx
    rdi = t38;

    // 0x140aa8516: sub edi, r14d
    rdi = t38;

    // 0x140aa8519: sub edi, r10d
    rdi = t38;

    // 0x140aa851c: add edi, dword ptr [rbp - 0x188]
    rdi = t132;

    // 0x140aa8529: sub edi, r9d
    rdi = t132;

    // 0x140aa8530: sub edi, r10d
    rdi = t132;

    // 0x140aa8533: mov eax, edi
    rax = t132;

    // 0x140aa853b: and eax, r8d
    rax = t133;

    // 0x140aa8546: mov r8d, dword ptr [rbp - 0x27c]
    r8 = t128;

    // 0x140aa855e: sub edi, eax
    rdi = t132;

    // 0x140aa856e: setb r8b
    r8 = t134;

    // 0x140aa8579: add r12d, dword ptr [rbp - 0xbc]
    r12 = t38;

    // 0x140aa8580: add r12d, ecx
    r12 = t38;

    // 0x140aa8583: sub r12d, edx
    r12 = t38;

    // 0x140aa8586: sub r12d, dword ptr [rbp - 0x60]
    r12 = t38;

    // 0x140aa858a: add r12d, r11d
    r12 = t38;

    // 0x140aa858d: sub r12d, r15d
    r12 = t38;

    // 0x140aa8590: sub r12d, dword ptr [rbp - 0xd0]
    r12 = t38;

    // 0x140aa8597: add r12d, r13d
    r12 = t38;

    // 0x140aa859a: sub r12d, esi
    r12 = t38;

    // 0x140aa859d: sub r12d, dword ptr [rbp - 0x70]
    r12 = t38;

    // 0x140aa85a1: add r12d, ebx
    r12 = t38;

    // 0x140aa85a4: sub r12d, r14d
    r12 = t38;

    // 0x140aa85a7: sub r12d, dword ptr [rbp - 0x38]
    r12 = t38;

    // 0x140aa85ab: mov rax, qword ptr [rbp - 0x100]
    rax = v12110;

    // 0x140aa85b2: shr eax, 0xa
    rax = t135;

    // 0x140aa85b8: mov esi, r12d
    rsi = t38;

    // 0x140aa85bb: sub r12d, r10d
    r12 = t38;

    // 0x140aa85c2: lea eax, [rax + r12*2]
    rax = t136;

    // 0x140aa85d7: and esi, edx
    rsi = t137;

    // 0x140aa85e6: mov esi, r12d
    rsi = t38;

    // 0x140aa85e9: and esi, edx
    rsi = t138;

    // 0x140aa85f2: sub edi, eax
    rdi = t132;

    // 0x140aa85f4: mov esi, edi
    rsi = t132;

    // 0x140aa85f6: and esi, edx
    rsi = t139;

    // 0x140aa85fe: mov ecx, dword ptr [rbp - 0x288]
    rcx = t130;

    // 0x140aa860b: seta dl
    rdx = t140;

    // 0x140aa860e: mov eax, edx
    rax = t141;

    // 0x140aa8616: lea esi, [rdi + r8]
    rsi = t142;

    // 0x140aa8621: add edi, edi
    rdi = t143;

    // 0x140aa8623: and edi, 0x28c
    rdi = t144;

    // 0x140aa8629: mov r8, rdi
    r8 = v13853;

    // 0x140aa8638: add edx, esi
    rdx = t145;

    // 0x140aa863a: mov edi, edx
    rdi = t145;

    // 0x140aa8641: and edi, esi
    rdi = t146;

    // 0x140aa8646: sub edx, eax
    rdx = t147;

    // 0x140aa8648: sub edx, r8d
    rdx = t148;

    // 0x140aa864b: and esi, edx
    rsi = t149;

    // 0x140aa8653: shl edx, 0xb
    rdx = t150;

    // 0x140aa8656: or edx, ecx
    rdx = t151;

    // 0x140aa865f: mov rdi, qword ptr [rbp - 0x2c0]
    rdi = v6208;

    // 0x140aa866c: mov rax, qword ptr [rbp - 0x110]
    rax = v7336;

    // 0x140aa867c: mov r14, rdi
    r14 = v13965;

    // 0x140aa867f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8633;

    // 0x140aa86cc: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v7358;

    // 0x140aa8701: mov r10, qword ptr [rbp - 0x2e8]
    r10 = v12425;

    // 0x140aa8737: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v12486;

    // 0x140aa8756: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8288;

    // 0x140aa8774: mov rbx, qword ptr [rbp - 0x300]
    rbx = v12746;

    // 0x140aa8797: mov r8, rbx
    r8 = v14316;

    // 0x140aa87b8: mov r13, r11
    r13 = v14400;

    // 0x140aa87bb: mov rcx, r14
    rcx = v13994;

    // 0x140aa87f7: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v12950;

    // 0x140aa881a: mov r15, qword ptr [rbp - 0x2f8]
    r15 = v13022;

    // 0x140aa8844: mov rcx, qword ptr [rbp - 0x110]
    rcx = v13975;

    // 0x140aa8880: mov esi, dword ptr [rbp - 0x100]
    rsi = t137;

    // 0x140aa8896: mov r8, qword ptr [rbp - 0x68]
    r8 = v13220;

    // 0x140aa88b6: mov rsi, qword ptr [rbp - 0x2f0]
    rsi = v13308;

    // 0x140aa88df: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13998;

    // 0x140aa88f8: mov r9, qword ptr [rbp - 0x78]
    r9 = v14191;

    // 0x140aa8930: mov ecx, dword ptr [rbp - 0x108]
    rcx = t133;

    // 0x140aa893d: seta al
    rax = t152;

    // 0x140aa8940: mov ecx, dword ptr [rbp - 0x188]
    rcx = t153;

    // 0x140aa8946: mov r15, qword ptr [rbp - 0x28]
    r15 = v13682;

    // 0x140aa894a: add r15d, ecx
    r15 = t154;

    // 0x140aa8956: sete dl
    rdx = t155;

    // 0x140aa8959: and edx, ecx
    rdx = t156;

    // 0x140aa895b: or edx, eax
    rdx = t157;

    // 0x140aa895f: mov ecx, dword ptr [rbp - 0x100]
    rcx = t137;

    // 0x140aa8987: mov rcx, rsi
    rcx = v14768;

    // 0x140aa898d: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v14118;

    // 0x140aa89ca: mov eax, dword ptr [rbp - 0x108]
    rax = t133;

    // 0x140aa89fd: mov r8, qword ptr [rbp - 0x358]
    r8 = v6418;

    // 0x140aa8a04: mov r9, qword ptr [rbp - 0x350]
    r9 = v8844;

    // 0x140aa8a0b: add r8d, r9d
    r8 = t75;

    // 0x140aa8a0e: add r8d, esi
    r8 = t75;

    // 0x140aa8a11: mov rsi, qword ptr [rbp - 0x78]
    rsi = v14191;

    // 0x140aa8a15: add r8d, esi
    r8 = t75;

    // 0x140aa8a18: sub r8d, dword ptr [rbp - 0x50]
    r8 = t75;

    // 0x140aa8a1c: sub r8d, edi
    r8 = t75;

    // 0x140aa8a1f: add r8d, dword ptr [rbp - 0x60]
    r8 = t75;

    // 0x140aa8a23: sub r8d, ebx
    r8 = t75;

    // 0x140aa8a26: sub r8d, dword ptr [rbp - 0x20]
    r8 = t75;

    // 0x140aa8a2a: add r8d, r10d
    r8 = t75;

    // 0x140aa8a2d: sub r8d, r13d
    r8 = t75;

    // 0x140aa8a33: sub r8d, ebx
    r8 = t75;

    // 0x140aa8a39: add r8d, edi
    r8 = t75;

    // 0x140aa8a3c: sub r8d, r14d
    r8 = t75;

    // 0x140aa8a3f: sub r8d, r11d
    r8 = t75;

    // 0x140aa8a42: add r8d, edx
    r8 = t158;

    // 0x140aa8a45: sub r8d, r15d
    r8 = t158;

    // 0x140aa8a48: sub r8d, r12d
    r8 = t158;

    // 0x140aa8a4b: sub r8d, eax
    r8 = t158;

    // 0x140aa8a5a: sete cl
    rcx = t159;

    // 0x140aa8a5d: and ecx, dword ptr [rbp - 0x1f0]
    rcx = t160;

    // 0x140aa8a6d: setb al
    rax = t161;

    // 0x140aa8a70: or eax, ecx
    rax = t162;

    // 0x140aa8a72: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v14118;

    // 0x140aa8a79: add ecx, r9d
    rcx = t75;

    // 0x140aa8a7c: add ecx, esi
    rcx = t75;

    // 0x140aa8a7e: sub ecx, dword ptr [rbp - 0x50]
    rcx = t75;

    // 0x140aa8a81: sub ecx, dword ptr [rbp - 0x80]
    rcx = t75;

    // 0x140aa8a84: add ecx, dword ptr [rbp - 0x60]
    rcx = t75;

    // 0x140aa8a87: sub ecx, dword ptr [rbp - 0x40]
    rcx = t75;

    // 0x140aa8a8a: sub ecx, dword ptr [rbp - 0x20]
    rcx = t75;

    // 0x140aa8a8d: add ecx, r10d
    rcx = t75;

    // 0x140aa8a90: sub ecx, r13d
    rcx = t75;

    // 0x140aa8a93: sub ecx, ebx
    rcx = t75;

    // 0x140aa8a95: add ecx, edi
    rcx = t75;

    // 0x140aa8a97: sub ecx, r14d
    rcx = t75;

    // 0x140aa8a9a: sub ecx, r11d
    rcx = t75;

    // 0x140aa8a9d: sub ecx, r15d
    rcx = t75;

    // 0x140aa8aa0: sub ecx, r12d
    rcx = t75;

    // 0x140aa8aa3: mov rdx, qword ptr [rbp - 0x190]
    rdx = v13753;

    // 0x140aa8aaa: shr edx, 0xa
    rdx = t163;

    // 0x140aa8aad: lea ecx, [rdx + rcx*2]
    rcx = t164;

    // 0x140aa8ab6: sub r8d, ecx
    r8 = t158;

    // 0x140aa8ab9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v13782;

    // 0x140aa8abd: shr ecx, 0xa
    rcx = t165;

    // 0x140aa8ac0: lea ecx, [rcx + r8*2]
    rcx = t166;

    // 0x140aa8ac4: and ecx, 0x273
    rcx = t167;

    // 0x140aa8aca: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v13853;

    // 0x140aa8ad1: mov edi, dword ptr [rbp - 0xd0]
    rdi = t168;

    // 0x140aa8ad7: or edx, edi
    rdx = t169;

    // 0x140aa8ad9: neg edx
    rdx = t170;

    // 0x140aa8adb: mov rsi, rdx
    rsi = v15623;

    // 0x140aa8ae6: sete dl
    rdx = t171;

    // 0x140aa8ae9: and edx, edi
    rdx = t172;

    // 0x140aa8aed: mov edi, dword ptr [rbp - 0x98]
    rdi = t149;

    // 0x140aa8b01: mov r9, qword ptr [rbp - 0x348]
    r9 = v9796;

    // 0x140aa8b1a: mov r9, qword ptr [rbp - 0x340]
    r9 = v11176;

    // 0x140aa8b36: mov r9, qword ptr [rbp - 0x330]
    r9 = v11236;

    // 0x140aa8b4f: mov r9, qword ptr [rbp - 0x320]
    r9 = v11294;

    // 0x140aa8b61: mov rdi, qword ptr [rbp - 0x310]
    rdi = v11508;

    // 0x140aa8b68: mov r9, qword ptr [rbp - 0x308]
    r9 = v11536;

    // 0x140aa8b6f: lea rdi, [r9 + rdi]
    rdi = t173;

    // 0x140aa8b73: seta sil
    rsi = t174;

    // 0x140aa8b77: or esi, edx
    rsi = t175;

    // 0x140aa8b79: add esi, ecx
    rsi = t176;

    // 0x140aa8b7b: add r8d, eax
    r8 = t177;

    // 0x140aa8b7e: sub r8d, esi
    r8 = t178;

    // 0x140aa8b86: mov rcx, qword ptr [rbp - 0x148]
    rcx = v13945;

    // 0x140aa8b8d: and ecx, eax
    rcx = t179;

    // 0x140aa8b8f: shl r8d, 0x16
    r8 = t180;

    // 0x140aa8b93: lea eax, [r8 + rcx]
    rax = t181;

    // 0x140aa8b97: add eax, 0x4e400000
    rax = t182;

    // 0x140aa8b9c: mov rcx, qword ptr [rbp - 0x318]
    rcx = v11569;

    // 0x140aa8ba6: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x140aa8bad: add eax, 8
    rax = t183;

    // 0x140aa8bb5: and eax, ecx
    rax = t184;

    // 0x140aa8bbc: setb cl
    rcx = t185;

    // 0x140aa8bbf: mov rsi, qword ptr [rbp - 0x338]
    rsi = v11381;

    // 0x140aa8bc6: add esi, ecx
    rsi = t186;

    // 0x140aa8bc8: mov rdx, rsi
    rdx = v15867;

    // 0x140aa8bcb: shl rdx, 0x18
    rdx = t187;

    // 0x140aa8bcf: or rdx, rax
    rdx = t188;

    // 0x140aa8bda: sete al
    rax = t189;

    // 0x140aa8bdd: and eax, ecx
    rax = t190;

    // 0x140aa8bdf: add eax, dword ptr [rbp - 0x328]
    rax = t191;

    // 0x140aa8be5: shl rax, 0x30
    rax = t192;

    // 0x140aa8bf3: and rdx, rcx
    rdx = t193;

    // 0x140aa8bf6: or rdx, rax
    rdx = t194;

    // 0x140aa8c00: sub rax, rdx
    rax = t195;

    // 0x140aa8c0a: sub rdx, rsi
    rdx = t196;

    // 0x140aa8c0d: imul rax, qword ptr [rbp - 0x88]
    rax = v15949;

    // 0x140aa8c15: add rax, rdx
    rax = t197;

    // 0x140aa8c22: mov r15, qword ptr [rbp - 0x198]
    r15 = v2794;

    // 0x140aa8c3b: add rsi, rax
    rsi = v15957;

    // 0x140aa8c42: sub rcx, rax
    rcx = v15990;

    // 0x140aa8c5b: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2879;

    // 0x140aa8c6a: mov r11, qword ptr [rbp - 0x118]
    r11 = v2834;

    // 0x140aa8c8a: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3258;

    // 0x140aa8c98: mov rcx, rdi
    rcx = v16093;

    // 0x140aa8c9f: mov r8, rdi
    r8 = v16093;

    // 0x140aa8cb7: mov r14, r8
    r14 = v16133;

    // 0x140aa8ccb: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v10824;

    // 0x140aa8cd2: mov r8, rdx
    r8 = v16155;

    // 0x140aa8cd5: xor r8, rdi
    r8 = v16153;

    // 0x140aa8cdc: mov rcx, r8
    rcx = v16166;

    // 0x140aa8ce3: mov rsi, r8
    rsi = v16166;

    // 0x140aa8cfa: mov r10, rdx
    r10 = v16155;

    // 0x140aa8cfd: xor r10, r9
    r10 = v16202;

    // 0x140aa8d04: mov rcx, r10
    rcx = v16213;

    // 0x140aa8d0b: mov r8, r10
    r8 = v16213;

    // 0x140aa8d2d: mov r9, rdx
    r9 = v16155;

    // 0x140aa8d30: xor r9, rdi
    r9 = v16264;

    // 0x140aa8d37: mov rcx, r9
    rcx = v16275;

    // 0x140aa8d3e: mov r10, r9
    r10 = v16275;

    // 0x140aa8d55: mov r8, rcx
    r8 = v16306;

    // 0x140aa8d73: mov r10, rcx
    r10 = v16346;

    // 0x140aa8d93: mov r13, qword ptr [rbp - 0x1d0]
    r13 = v3872;

    // 0x140aa8daa: sub rdi, r9
    rdi = v16395;

    // 0x140aa8db4: imul rdi, rcx
    rdi = v16397;

    // 0x140aa8db8: mov rcx, r8
    rcx = v16313;

    // 0x140aa8dcb: mov r11, rdx
    r11 = v16155;

    // 0x140aa8dce: xor r11, r10
    r11 = v16433;

    // 0x140aa8dd5: mov rcx, r11
    rcx = v16444;

    // 0x140aa8ddc: mov r14, r11
    r14 = v16444;

    // 0x140aa8de6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16002;

    // 0x140aa8e1c: mov r11, rcx
    r11 = v16533;

    // 0x140aa8e2d: xor rdx, rax
    rdx = v16553;

    // 0x140aa8e34: mov rcx, rdx
    rcx = v16562;

    // 0x140aa8e3b: mov rbx, rdx
    rbx = v16562;

    // 0x140aa8e53: add rdi, r9
    rdi = v16418;

    // 0x140aa8e56: mov rax, rbx
    rax = v16602;

    // 0x140aa8e77: mov r11, qword ptr [rbp - 0x150]
    r11 = v3739;

    // 0x140aa8e7e: mov r10, r11
    r10 = v16654;

    // 0x140aa8e81: xor r10, r9
    r10 = v16652;

    // 0x140aa8e88: mov rcx, r10
    rcx = v16665;

    // 0x140aa8e8f: mov rax, r10
    rax = v16665;

    // 0x140aa8e96: shr rax, cl
    rax = v16680;

    // 0x140aa8e99: add rsi, rdi
    rsi = v16620;

    // 0x140aa8ead: mov r9, r11
    r9 = v16654;

    // 0x140aa8eb0: xor r9, rdi
    r9 = v16713;

    // 0x140aa8eb7: mov rcx, r9
    rcx = v16724;

    // 0x140aa8ebe: mov r10, r9
    r10 = v16724;

    // 0x140aa8edf: mov rdx, rcx
    rdx = v16773;

    // 0x140aa8ef0: mov r9, r11
    r9 = v16654;

    // 0x140aa8ef3: xor r9, rdi
    r9 = v16793;

    // 0x140aa8efa: mov rcx, r9
    rcx = v16804;

    // 0x140aa8f01: mov r10, r9
    r10 = v16804;

    // 0x140aa8f22: mov r8, rcx
    r8 = v16853;

    // 0x140aa8f33: mov r10, r11
    r10 = v16654;

    // 0x140aa8f36: xor r10, rdi
    r10 = v16873;

    // 0x140aa8f3d: mov rcx, r10
    rcx = v16884;

    // 0x140aa8f44: mov r9, r10
    r9 = v16884;

    // 0x140aa8f65: mov rcx, rax
    rcx = v16933;

    // 0x140aa8f6c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v2866;

    // 0x140aa8f75: mov r11, r15
    r11 = v15981;

    // 0x140aa8f93: mov rax, r8
    rax = v16860;

    // 0x140aa8fab: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2879;

    // 0x140aa8fb2: xor r9, rax
    r9 = v17018;

    // 0x140aa8fb9: mov rcx, r9
    rcx = v17029;

    // 0x140aa8fc0: mov r10, r9
    r10 = v17029;

    // 0x140aa8fea: sub r10, r14
    r10 = v17101;

    // 0x140aa8ff7: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3258;

    // 0x140aa8ffe: mov r15, rdi
    r15 = v17119;

    // 0x140aa9008: mov rcx, r15
    rcx = v17130;

    // 0x140aa900f: mov rax, r15
    rax = v17130;

    // 0x140aa9037: mov r15, rdi
    r15 = v17119;

    // 0x140aa9041: mov rcx, r15
    rcx = v17191;

    // 0x140aa9048: mov r10, r15
    r10 = v17191;

    // 0x140aa9066: mov r15, rdi
    r15 = v17119;

    // 0x140aa9070: mov rcx, r15
    rcx = v17249;

    // 0x140aa9077: mov r13, r15
    r13 = v17249;

    // 0x140aa90b2: mov rbx, rdi
    rbx = v17119;

    // 0x140aa90bc: mov rcx, rbx
    rcx = v17332;

    // 0x140aa90c3: mov r15, rbx
    r15 = v17332;

    // 0x140aa90e8: mov rax, r11
    rax = v16957;

    // 0x140aa90f2: mov rax, qword ptr [rbp - 0x118]
    rax = v2834;

    // 0x140aa9100: add rbx, rsi
    rbx = v16694;

    // 0x140aa9139: mov r13, rdi
    r13 = v17119;

    // 0x140aa9143: mov rcx, r13
    rcx = v17478;

    // 0x140aa914a: mov rax, r13
    rax = v17478;

    // 0x140aa9165: mov rcx, rax
    rcx = v17518;

    // 0x140aa916b: sub rcx, r14
    rcx = v17538;

    // 0x140aa916e: sub rcx, r9
    rcx = v17546;

    // 0x140aa9171: sub rcx, r15
    rcx = v17554;

    // 0x140aa9188: add rbx, r15
    rbx = v17580;

    // 0x140aa919c: add rax, rsi
    rax = v17598;

    // 0x140aa91a3: mov rax, qword ptr [rbp - 0x238]
    rax = v10068;

    // 0x140aa91b1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10097;

    // 0x140aa91c9: mov rax, qword ptr [rbp - 0x260]
    rax = v3232;

    // 0x140aa91d0: imul r9, rax
    r9 = t198;

    // 0x140aa91d4: mov r10, qword ptr [rbp - 0x10]
    r10 = v16405;

    // 0x140aa91d8: or r10, qword ptr [rbp - 0x28]
    r10 = v17657;

    // 0x140aa91df: mov r15, r10
    r15 = v17659;

    // 0x140aa91e2: mov r10, rcx
    r10 = v17666;

    // 0x140aa91e5: mov r12, rcx
    r12 = v17666;

    // 0x140aa91e8: imul r10, rax
    r10 = v17651;

    // 0x140aa91f6: mov rcx, r10
    rcx = v17679;

    // 0x140aa91f9: imul rcx, rbx
    rcx = t199;

    // 0x140aa91fd: add rcx, r9
    rcx = t200;

    // 0x140aa9200: imul r10, rsi
    r10 = t201;

    // 0x140aa920e: mov r9, rax
    r9 = v17651;

    // 0x140aa9211: imul rsi, rax
    rsi = t202;

    // 0x140aa9215: imul r9, rbx
    r9 = t203;

    // 0x140aa9219: add rsi, r10
    rsi = t204;

    // 0x140aa921c: add r9, r10
    r9 = t205;

    // 0x140aa921f: mov r10, rdx
    r10 = v17065;

    // 0x140aa9222: mov rax, qword ptr [rbp - 0x80]
    rax = v16976;

    // 0x140aa9226: or r10, rax
    r10 = v17733;

    // 0x140aa922d: add rcx, rsi
    rcx = v17691;

    // 0x140aa9230: sub r9, rsi
    r9 = v17723;

    // 0x140aa9233: mov rsi, r8
    rsi = v17460;

    // 0x140aa9236: mov r14, r8
    r14 = v17460;

    // 0x140aa9239: mov r8, qword ptr [rbp - 0x88]
    r8 = v17432;

    // 0x140aa9240: or r14, r8
    r14 = v17766;

    // 0x140aa9247: add r9, rcx
    r9 = v17746;

    // 0x140aa9251: mov rcx, rax
    rcx = v17733;

    // 0x140aa9254: or rcx, r8
    rcx = v17766;

    // 0x140aa9257: mov r9, r8
    r9 = v17766;

    // 0x140aa925a: or rcx, rsi
    rcx = v17762;

    // 0x140aa925d: mov r13, rsi
    r13 = v17762;

    // 0x140aa9267: or rcx, r12
    rcx = v17677;

    // 0x140aa9271: or rcx, rdx
    rcx = v17829;

    // 0x140aa9282: imul rsi, rcx
    rsi = v17865;

    // 0x140aa9293: imul rcx, qword ptr [rbp - 0x370]
    rcx = v3245;

    // 0x140aa92a2: mov r8, qword ptr [rbp - 0xb0]
    r8 = v16509;

    // 0x140aa92ad: mov rsi, qword ptr [rbp - 0x78]
    rsi = v15678;

    // 0x140aa92b1: sub rdi, rsi
    rdi = v17119;

    // 0x140aa92b4: mov rcx, r14
    rcx = v17768;

    // 0x140aa92b7: or rcx, rax
    rcx = v17733;

    // 0x140aa92ba: or rcx, rdx
    rcx = v17065;

    // 0x140aa92bd: mov rbx, rcx
    rbx = v17924;

    // 0x140aa92da: or rax, rbx
    rax = v17931;

    // 0x140aa92e8: add rdi, rsi
    rdi = v17905;

    // 0x140aa92f2: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x140aa92f9: mov rcx, qword ptr [rbp - 0x58]
    rcx = v15712;

    // 0x140aa92fd: sub rcx, rax
    rcx = t206;

    // 0x140aa9300: imul rcx, r15
    rcx = v18025;

    // 0x140aa930e: imul rdx, rax
    rdx = t207;

    // 0x140aa9312: sub rdx, rcx
    rdx = t208;

    // 0x140aa9319: add rdx, rcx
    rdx = v18033;

    // 0x140aa931c: add rax, rdx
    rax = t209;

    // 0x140aa931f: neg rdx
    rdx = t210;

    // 0x140aa9326: add rdx, rax
    rdx = v18063;

    // 0x140aa933a: imul rdx, qword ptr [rbp - 0x228]
    rdx = t211;

    // 0x140aa9354: add rcx, rdx
    rcx = v18104;

    // 0x140aa9357: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3271;

    // 0x140aa935e: mov rsi, qword ptr [rbp - 0x210]
    rsi = v11018;

    // 0x140aa9365: add rax, rsi
    rax = t212;

    // 0x140aa9379: add rdx, rsi
    rdx = t213;

    // 0x140aa937c: mov rsi, qword ptr [rbp - 0x218]
    rsi = v11332;

    // 0x140aa9383: imul rsi, r15
    rsi = v18151;

    // 0x140aa938b: add rcx, rsi
    rcx = t214;

    // 0x140aa938e: sub rax, rsi
    rax = t215;

    // 0x140aa9391: sub rdx, rsi
    rdx = t216;

    // 0x140aa9394: mov rsi, rax
    rsi = v18176;

    // 0x140aa93a2: sub rdx, rsi
    rdx = v18184;

    // 0x140aa93af: add r8, rdx
    r8 = t217;

    // 0x140aa93b2: add rcx, rsi
    rcx = v18168;

    // 0x140aa93b5: sub rax, rsi
    rax = v18176;

    // 0x140aa93bc: add rcx, r8
    rcx = v18227;

    // 0x140aa93bf: sub rax, r8
    rax = v18235;

    // 0x140aa93c6: add rax, rcx
    rax = v18247;

    // 0x140aa93d6: mov rcx, qword ptr [rbp - 0x378]
    rcx = v3432;

    // 0x140aa93dd: or rcx, qword ptr [rbp - 0x380]
    rcx = v3137;

    // 0x140aa93e7: mov rax, qword ptr [rbp - 0x38]
    rax = v16933;

    // 0x140aa93f3: setne dl
    rdx = t218;

    // 0x140aa93f6: and dl, cl
    rdx = t219;

    // 0x140aa93f8: or dl, bl
    rdx = t218;

    // 0x140aa93fa: and dl, r11b
    rdx = t218;

    // 0x140aa9400: or rax, r14
    rax = v18345;

    // 0x140aa940d: imul rcx, rax
    rcx = v18354;

    // 0x140aa941e: imul rax, qword ptr [rbp - 0x388]
    rax = v3310;

    // 0x140aa942a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2879;

    // 0x140aa9442: or rcx, rax
    rcx = v18396;

    // 0x140aa944f: imul rax, rcx
    rax = v18405;

    // 0x140aa945d: imul rdx, rcx
    rdx = v18411;

    // 0x140aa9461: mov rcx, r15
    rcx = v17673;

    // 0x140aa9464: or rcx, qword ptr [rbp - 0xb8]
    rcx = v18417;

    // 0x140aa9479: add rsi, rdx
    rsi = v18413;

    // 0x140aa947c: lea r13, [rdx + rdi]
    r13 = v18413;

    // 0x140aa9480: imul rcx, r13
    rcx = v18440;

    // 0x140aa9491: add rax, rsi
    rax = v18470;

    // 0x140aa9494: sub r13, rsi
    r13 = v18462;

    // 0x140aa949b: add r13, rax
    r13 = v18474;

    // 0x140aa949e: mov rax, qword ptr [rbp - 0x268]
    rax = v3323;

    // 0x140aa94a5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v15695;

    // 0x140aa94ac: sub rax, rcx
    rax = v18502;

    // 0x140aa94af: mov rdx, qword ptr [rbp - 0x118]
    rdx = v17980;

    // 0x140aa94ba: add rax, rcx
    rax = v18504;

    // 0x140aa94c4: mov rax, qword ptr [rbp - 0x270]
    rax = v3336;

    // 0x140aa94cb: mov rcx, qword ptr [rbp - 0x250]
    rcx = v10839;

    // 0x140aa94d2: sub rax, rcx
    rax = v18539;

    // 0x140aa94d9: add rax, rcx
    rax = v18541;

    // 0x140aa94f1: mov rdi, qword ptr [rbp - 0x2d8]
    rdi = v3349;

    // 0x140aa94fc: mov r15, r12
    r15 = v17677;

    // 0x140aa950d: mov rdx, r15
    rdx = v18586;

    // 0x140aa9514: add rdx, rcx
    rdx = v18580;

    // 0x140aa9527: mov rsi, qword ptr [rbp - 0x2d0]
    rsi = v4590;

    // 0x140aa9534: mov r10, rsi
    r10 = v18623;

    // 0x140aa9541: add rcx, r15
    rcx = v18617;

    // 0x140aa9548: mov r9, qword ptr [rbp - 0x168]
    r9 = v3663;

    // 0x140aa957a: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3587;

    // 0x140aa9588: mov rsi, r9
    rsi = v18751;

    // 0x140aa959e: mov rdi, rdx
    rdi = v18788;

    // 0x140aa95a8: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v4557;

    // 0x140aa9659: mov r12, qword ptr [rbp - 0x368]
    r12 = v2673;

    // 0x140aa9660: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17610;

    // 0x140aa9668: mov rcx, qword ptr [rbp - 0x260]
    rcx = v17779;

    // 0x140aa9674: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v17881;

    // 0x140aa9680: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v18002;

    // 0x140aa968c: mov rcx, qword ptr [rbp - 0x120]
    rcx = v18083;

    // 0x140aa9698: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v18267;

    // 0x140aa96a7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v18370;

    // 0x140aa96bb: mov rcx, qword ptr [rbp - 0x268]
    rcx = v18520;

    // 0x140aa96ca: mov rcx, qword ptr [rbp - 0x270]
    rcx = v18555;

    // 0x140aa96f0: or r8, rax
    r8 = v19274;

    // 0x140aa9701: add rax, qword ptr [rbp - 0x78]
    rax = v19297;

    // 0x140aa970f: mov rsi, qword ptr [rbp - 0x2d8]
    rsi = v3349;

    // 0x140aa972c: mov r13, qword ptr [rbp - 0x80]
    r13 = v16976;

    // 0x140aa9734: sub r15, rax
    r15 = v18617;

    // 0x140aa9737: add rcx, r15
    rcx = v19333;

    // 0x140aa973a: add r14, r15
    r14 = v19333;

    // 0x140aa973d: add rdx, r15
    rdx = v19333;

    // 0x140aa9740: add rax, qword ptr [rbp - 0xa0]
    rax = v18598;

    // 0x140aa974c: sub r14, rcx
    r14 = v19349;

    // 0x140aa974f: sub rdx, rcx
    rdx = v19357;

    // 0x140aa9752: add rax, rcx
    rax = v19373;

    // 0x140aa975d: sub rdx, r14
    rdx = v19385;

    // 0x140aa9760: add rax, r14
    rax = v19401;

    // 0x140aa9763: mov r15, qword ptr [rbp - 0x1c8]
    r15 = v17762;

    // 0x140aa976e: add rax, rdx
    rax = v19423;

    // 0x140aa9779: mov rax, qword ptr [rbp - 0x390]
    rax = v3362;

    // 0x140aa9780: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v10824;

    // 0x140aa9787: sub rax, rcx
    rax = v19446;

    // 0x140aa9792: add rax, rcx
    rax = v19448;

    // 0x140aa97a7: imul rax, qword ptr [rbp - 0xf8]
    rax = t220;

    // 0x140aa97c1: add rcx, rax
    rcx = v19483;

    // 0x140aa97c4: mov rax, qword ptr [rbp - 0x258]
    rax = v11098;

    // 0x140aa97cb: add rax, qword ptr [rbp - 0x398]
    rax = t221;

    // 0x140aa97d2: mov rdx, qword ptr [rbp - 0x178]
    rdx = v11313;

    // 0x140aa97d9: imul rdx, qword ptr [rbp - 0x10]
    rdx = v19511;

    // 0x140aa97de: add rcx, rdx
    rcx = t222;

    // 0x140aa97e1: sub rax, rdx
    rax = t223;

    // 0x140aa97e9: add rax, rcx
    rax = v19517;

    // 0x140aa9802: mov r10, qword ptr [rbp - 0x3a0]
    r10 = v3388;

    // 0x140aa9809: imul rsi, r10
    rsi = t224;

    // 0x140aa980d: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v17677;

    // 0x140aa9814: imul rbx, r10
    rbx = v19560;

    // 0x140aa9822: mov rax, rbx
    rax = v19568;

    // 0x140aa9825: imul rax, rdx
    rax = t225;

    // 0x140aa9829: add rax, rsi
    rax = t226;

    // 0x140aa982c: imul rbx, rcx
    rbx = t227;

    // 0x140aa983a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2879;

    // 0x140aa9841: mov r8, r11
    r8 = v19594;

    // 0x140aa9844: xor r8, rsi
    r8 = v19592;

    // 0x140aa984b: mov rcx, r8
    rcx = v19605;

    // 0x140aa9852: mov rdi, r8
    rdi = v19605;

    // 0x140aa9869: xor r11, r8
    r11 = v19641;

    // 0x140aa9870: mov rcx, r11
    rcx = v19650;

    // 0x140aa9877: mov r9, r11
    r9 = v19650;

    // 0x140aa98ae: imul rcx, r10
    rcx = t228;

    // 0x140aa98bc: add rdi, rcx
    rdi = t229;

    // 0x140aa98bf: add rdi, rbx
    rdi = t230;

    // 0x140aa98c2: mov r8, r13
    r8 = v19327;

    // 0x140aa98c9: add rax, rdi
    rax = v19580;

    // 0x140aa98cc: sub rbx, rdi
    rbx = v19588;

    // 0x140aa98cf: add rsi, rcx
    rsi = t231;

    // 0x140aa98dc: add rcx, rsi
    rcx = t232;

    // 0x140aa98df: imul rdx, r10
    rdx = t233;

    // 0x140aa98ed: imul rsi, r10
    rsi = t234;

    // 0x140aa98f1: add rcx, rbx
    rcx = t235;

    // 0x140aa98f4: add rdx, rbx
    rdx = t236;

    // 0x140aa98f7: add rsi, rbx
    rsi = t237;

    // 0x140aa98fa: mov r9, qword ptr [rbp - 0x68]
    r9 = v17065;

    // 0x140aa9902: add rax, rcx
    rax = v19746;

    // 0x140aa9905: sub rdx, rcx
    rdx = v19798;

    // 0x140aa9908: sub rsi, rcx
    rsi = v19806;

    // 0x140aa990b: mov r14, qword ptr [rbp - 0x88]
    r14 = v17432;

    // 0x140aa9916: add rax, rdx
    rax = v19820;

    // 0x140aa9919: sub rsi, rdx
    rsi = v19836;

    // 0x140aa9920: add rsi, rax
    rsi = v19850;

    // 0x140aa993c: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v10126;

    // 0x140aa9947: mov r11, qword ptr [rbp - 0x2e0]
    r11 = v3219;

    // 0x140aa994e: lea rcx, [r11 + rdx]
    rcx = v19905;

    // 0x140aa9952: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v15729;

    // 0x140aa9969: mov r13, qword ptr [rbp - 0x10]
    r13 = v17673;

    // 0x140aa996d: imul rax, r13
    rax = v19921;

    // 0x140aa9971: add rdx, rax
    rdx = v19931;

    // 0x140aa9985: mov rdi, qword ptr [rbp - 0x158]
    rdi = v17083;

    // 0x140aa998f: sub rdi, rsi
    rdi = v19959;

    // 0x140aa9992: mov r8, rdi
    r8 = v19967;

    // 0x140aa99b4: sub r10, r8
    r10 = v19993;

    // 0x140aa99ba: mov r9, qword ptr [rbp - 0x150]
    r9 = v17518;

    // 0x140aa99c4: sub r9, rsi
    r9 = v20013;

    // 0x140aa99c7: sub r9, rdi
    r9 = v20021;

    // 0x140aa99ce: sub r9, r10
    r9 = v20029;

    // 0x140aa99e1: add rax, r8
    rax = v20059;

    // 0x140aa99e4: add rax, r10
    rax = v20067;

    // 0x140aa99f8: add rcx, rdx
    rcx = v20093;

    // 0x140aa9a3c: mov r9, qword ptr [rbp - 0x3a8]
    r9 = v3297;

    // 0x140aa9a43: mov rdx, r11
    rdx = v19905;

    // 0x140aa9a56: add rcx, rax
    rcx = v20174;

    // 0x140aa9a87: add rcx, rdx
    rcx = v20213;

    // 0x140aa9a8a: imul rcx, r13
    rcx = v20215;

    // 0x140aa9aa6: sub rdx, rsi
    rdx = v20227;

    // 0x140aa9aba: sub rdx, rdi
    rdx = v20249;

    // 0x140aa9ace: add rax, r9
    rax = v20160;

    // 0x140aa9ad4: add rax, rsi
    rax = v20301;

    // 0x140aa9ad7: add rax, rdi
    rax = v20309;

    // 0x140aa9ada: add rax, r8
    rax = v20317;

    // 0x140aa9af5: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v20127;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v20182;

    // 0x14038d65a: mov rsp, r12
    rsp = v19126;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t238;
    zmm0 = t239;
    zmm0 = t240;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t244;
    zmm0 = t245;

    // 0x14038d691: mov r12, rsp
    r12 = v21169;

    // 0x1415727f1: mov rbp, rsp
    rbp = v21261;

    // 0x1415727f4: sub rsp, 0x1c8
    rsp = 0x7fff001ff098;

    // 0x1415727fb: mov r9, qword ptr [r12 + 0x50]
    r9 = v19180;

    // 0x14157280f: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v21222;

    // 0x141572822: sub rax, r9
    rax = t246;

    // 0x141572825: mov r10, rax
    r10 = v21313;

    // 0x141572863: mov rdx, rsi
    rdx = v21368;

    // 0x141572866: mov r8, rsi
    r8 = v21368;

    // 0x141572869: xor rdx, rax
    rdx = v21372;

    // 0x141572870: mov rcx, rdx
    rcx = v21385;

    // 0x141572877: mov rsi, rdx
    rsi = v21385;

    // 0x141572884: mov r11, rsi
    r11 = v21414;

    // 0x141572891: mov rdi, r8
    rdi = v21376;

    // 0x141572894: xor rdi, rsi
    rdi = v21423;

    // 0x14157289b: mov rcx, rdi
    rcx = v21434;

    // 0x1415728a2: mov rdx, rdi
    rdx = v21434;

    // 0x1415728c4: mov rsi, r8
    rsi = v21376;

    // 0x1415728ce: xor rsi, rax
    rsi = v21485;

    // 0x1415728d5: mov rcx, rsi
    rcx = v21507;

    // 0x1415728dc: mov rdi, rsi
    rdi = v21507;

    // 0x141572914: mov rdi, rax
    rdi = v21583;

    // 0x141572928: mov rdx, r8
    rdx = v21376;

    // 0x14157292b: xor rdx, rax
    rdx = v21603;

    // 0x141572932: mov rcx, rdx
    rcx = v21614;

    // 0x141572939: mov rsi, rdx
    rsi = v21614;

    // 0x14157294a: imul r13, r10
    r13 = v21321;

    // 0x141572989: mov rcx, rsi
    rcx = v21705;

    // 0x14157299f: lea edx, [r9 + 0xc]
    rdx = t247;

    // 0x1415729a8: and edx, ecx
    rdx = t248;

    // 0x1415729aa: mov rsi, r9
    rsi = v21283;

    // 0x1415729b1: shr rsi, 0x1f
    rsi = t249;

    // 0x1415729c1: setb cl
    rcx = t250;

    // 0x1415729c4: add esi, ecx
    rsi = t251;

    // 0x1415729c6: mov rdi, rsi
    rdi = v21812;

    // 0x1415729c9: shl rdi, 0x1f
    rdi = t252;

    // 0x1415729cd: or rdx, rdi
    rdx = t253;

    // 0x1415729d0: mov rdi, r9
    rdi = v21283;

    // 0x1415729d3: shr rdi, 0x3e
    rdi = t254;

    // 0x1415729e4: sete bl
    rbx = t255;

    // 0x1415729e7: and cl, bl
    rcx = t256;

    // 0x1415729e9: add cl, dil
    rcx = t257;

    // 0x1415729ec: movzx r8d, cl
    r8 = t258;

    // 0x1415729f0: shl r8, 0x3e
    r8 = t259;

    // 0x1415729fe: and rdx, rcx
    rdx = t260;

    // 0x141572a01: mov rcx, qword ptr [r12 + 0x170]
    rcx = v19870;

    // 0x141572a1a: imul rax, rcx
    rax = t261;

    // 0x141572a1e: mov esi, eax
    rsi = t262;

    // 0x141572a2a: mov r10, rsi
    r10 = v21920;

    // 0x141572a2d: xor r10, r9
    r10 = t263;

    // 0x141572a30: imul r10, r9
    r10 = t264;

    // 0x141572a34: mov rcx, r10
    rcx = v21933;

    // 0x141572a37: shr rcx, 0x3c
    rcx = t265;

    // 0x141572a3b: mov rdi, r10
    rdi = v21933;

    // 0x141572a3e: shr rdi, 0x20
    rdi = t266;

    // 0x141572a42: shr rdi, cl
    rdi = t267;

    // 0x141572a45: or rdx, r8
    rdx = t268;

    // 0x141572a48: xor rdi, r10
    rdi = t269;

    // 0x141572a4b: imul rdi, r9
    rdi = t270;

    // 0x141572a59: mov r9, rsi
    r9 = v21920;

    // 0x141572a5c: xor r9, r8
    r9 = t271;

    // 0x141572a5f: imul r9, r8
    r9 = t272;

    // 0x141572a63: mov rcx, r9
    rcx = v21991;

    // 0x141572a66: shr rcx, 0x3c
    rcx = t273;

    // 0x141572a6a: mov r10, r9
    r10 = v21991;

    // 0x141572a6d: shr r10, 0x20
    r10 = t274;

    // 0x141572a71: shr r10, cl
    r10 = t275;

    // 0x141572a74: xor r10, r9
    r10 = t276;

    // 0x141572a77: imul r10, r8
    r10 = t277;

    // 0x141572a7b: xor r10, rdi
    r10 = t278;

    // 0x141572a88: xor r8, r10
    r8 = t279;

    // 0x141572a95: mov r10, rsi
    r10 = v21920;

    // 0x141572a98: xor r10, r9
    r10 = t280;

    // 0x141572a9b: imul r10, r9
    r10 = t281;

    // 0x141572a9f: mov rcx, r10
    rcx = v22058;

    // 0x141572aa2: shr rcx, 0x3c
    rcx = t282;

    // 0x141572aa6: mov r11, r10
    r11 = v22058;

    // 0x141572aa9: shr r11, 0x20
    r11 = t283;

    // 0x141572aad: shr r11, cl
    r11 = t284;

    // 0x141572ab0: xor r11, r10
    r11 = t285;

    // 0x141572ab3: imul r11, r9
    r11 = t286;

    // 0x141572ab7: xor r11, rdi
    r11 = t287;

    // 0x141572ac4: xor r9, r11
    r9 = t288;

    // 0x141572ad1: xor rsi, r10
    rsi = t289;

    // 0x141572ad4: imul rsi, r10
    rsi = t290;

    // 0x141572ad8: mov rcx, rsi
    rcx = v22123;

    // 0x141572adb: shr rcx, 0x3c
    rcx = t291;

    // 0x141572adf: mov r11, rsi
    r11 = v22123;

    // 0x141572ae2: shr r11, 0x20
    r11 = t292;

    // 0x141572ae6: shr r11, cl
    r11 = t293;

    // 0x141572ae9: or r9, r8
    r9 = t294;

    // 0x141572aec: xor r11, rsi
    r11 = t295;

    // 0x141572aef: imul r11, r10
    r11 = t296;

    // 0x141572af3: xor r11, rdi
    r11 = t297;

    // 0x141572b00: xor rsi, r11
    rsi = t298;

    // 0x141572b0a: sub rcx, rdx
    rcx = t299;

    // 0x141572b0d: or rsi, r9
    rsi = t300;

    // 0x141572b10: setne bl
    rbx = t301;

    // 0x141572b13: mov esi, eax
    rsi = t302;

    // 0x141572b15: shr esi, 0x1e
    rsi = t303;

    // 0x141572b18: mov edi, eax
    rdi = t304;

    // 0x141572b1a: shr edi, 0x14
    rdi = t305;

    // 0x141572b1d: mov r9d, eax
    r9 = t306;

    // 0x141572b20: shr r9d, 0xa
    r9 = t307;

    // 0x141572b24: mov r8d, eax
    r8 = t308;

    // 0x141572b2e: not r8d
    r8 = t309;

    // 0x141572b3a: and r8d, r15d
    r8 = t310;

    // 0x141572b3d: sete r10b
    r10 = t311;

    // 0x141572b41: add r9d, r10d
    r9 = t312;

    // 0x141572b44: mov r11d, r9d
    r11 = t312;

    // 0x141572b47: and r11d, r15d
    r11 = t313;

    // 0x141572b50: add r9d, r14d
    r9 = t314;

    // 0x141572b53: and r9d, r15d
    r9 = t315;

    // 0x141572b5c: setb r15b
    r15 = t316;

    // 0x141572b66: sete r9b
    r9 = t317;

    // 0x141572b6a: and r9d, r10d
    r9 = t318;

    // 0x141572b6d: or r9d, r15d
    r9 = t319;

    // 0x141572b70: add r9d, edi
    r9 = t320;

    // 0x141572b73: or r8w, r11w
    r8 = t321;

    // 0x141572b77: sete dil
    rdi = t322;

    // 0x141572b7b: or r15b, dil
    r15 = t323;

    // 0x141572b85: setne dil
    rdi = t324;

    // 0x141572b89: sete r8b
    r8 = t325;

    // 0x141572b8d: and r8b, r15b
    r8 = t326;

    // 0x141572b90: or r8b, dil
    r8 = t327;

    // 0x141572b93: add r8b, sil
    r8 = t328;

    // 0x141572b96: dec r8b
    r8 = t329;

    // 0x141572b99: and r8b, 2
    r8 = t330;

    // 0x141572b9d: shr r8b, 1
    r8 = t331;

    // 0x141572ba0: shr eax, 0x1f
    rax = t332;

    // 0x141572ba6: mov esi, eax
    rsi = t332;

    // 0x141572ba8: xor sil, r8b
    rsi = t333;

    // 0x141572bab: and sil, al
    rsi = t334;

    // 0x141572bae: xor sil, r8b
    rsi = t335;

    // 0x141572bb1: xor sil, 1
    rsi = t336;

    // 0x141572bb5: and sil, bl
    rsi = t337;

    // 0x141572bb8: mov ebx, eax
    rbx = t332;

    // 0x141572bba: xor bl, sil
    rbx = t338;

    // 0x141572bbd: and bl, al
    rbx = t339;

    // 0x141572bc2: movzx eax, bl
    rax = t340;

    // 0x141572bc9: imul rcx, rax
    rcx = t341;

    // 0x141572bd4: sub rsi, rdx
    rsi = t342;

    // 0x141572bd7: add rdx, rcx
    rdx = t343;

    // 0x141572be1: sub rsi, rcx
    rsi = t344;

    // 0x141572be4: mov rcx, qword ptr [r12]
    rcx = v21201;

    // 0x141572bef: mov rcx, qword ptr [r12 + 0x30]
    rcx = v19154;

    // 0x141572bfb: mov rcx, qword ptr [r12 + 0x88]
    rcx = v19193;

    // 0x141572c16: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v19206;

    // 0x141572c25: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141572c61: mov rax, qword ptr [rbp - 0x70]
    rax = v21283;

    // 0x141572c71: imul rsi, qword ptr [rbp - 0x58]
    rsi = v22563;

    // 0x141572c9b: mov rdi, rdx
    rdi = v22750;

    // 0x141572c9e: mov r10, rax
    r10 = v22718;

    // 0x141572ca1: mov r15, rsi
    r15 = v22759;

    // 0x141572cd4: mov r11, r10
    r11 = v22770;

    // 0x141572ce3: mov r10, rdi
    r10 = v22768;

    // 0x141572f30: mov rdx, qword ptr [rbp - 0x140]
    rdx = v22770;

    // 0x141572f45: mov rdx, qword ptr [rbp - 0x178]
    rdx = v22768;

    // 0x141572f5a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v22772;

    // 0x141572ff9: mov r9, qword ptr [rbp - 0x20]
    r9 = v23614;

    // 0x141573041: sub r9d, ecx
    r9 = 0x0;

    // 0x141573052: shl r10d, 5
    r10 = 0x373220;

    // 0x141573056: and r8d, ecx
    r8 = 0x1e5;

    // 0x141573062: mov rcx, qword ptr [rbp - 0x90]
    rcx = v23445;

    // 0x141573075: movzx r15d, al
    r15 = 0x1;

    // 0x141573095: sete bl
    rbx = 0x0;

    // 0x141573098: mov rdx, qword ptr [rbp - 0x48]
    rdx = v23475;

    // 0x1415730b5: and eax, r13d
    rax = 0x17;

    // 0x1415730c2: seta r11b
    r11 = 0x1;

    // 0x1415730e7: or r13d, r14d
    r13 = 0x1;

    // 0x1415730f1: seta r14b
    r14 = 0x0;

    // 0x1415730f5: add esi, r14d
    rsi = 0x50;

    // 0x1415730f8: sub r12d, esi
    r12 = 0x11e;

    // 0x141573108: and ecx, edx
    rcx = 0x3c7;

    // 0x14157310f: seta dil
    rdi = 0x1;

    // 0x141573113: xor edx, edx
    rdx = 0x0;

    // 0x140417d53: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x7d;
    *(uint64_t*)0x7fff001fee38 = 0x140417d58;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t345;
    *(uint8_t*)0x7fff001fee4e = t346;
    *(uint8_t*)0x7fff001fee4d = t347;
    *(uint8_t*)0x7fff001fee4c = t348;
    *(uint8_t*)0x7fff001fee4b = t349;
    *(uint8_t*)0x7fff001fee4a = t350;
    *(uint8_t*)0x7fff001fee49 = t351;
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
    *(uint8_t*)0x7fff001fee77 = t352;
    *(uint8_t*)0x7fff001fee76 = t353;
    *(uint8_t*)0x7fff001fee75 = t354;
    *(uint8_t*)0x7fff001fee74 = t355;
    *(uint8_t*)0x7fff001fee73 = t356;
    *(uint8_t*)0x7fff001fee72 = t357;
    *(uint8_t*)0x7fff001fee71 = t358;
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
    *(uint8_t*)0x7fff001fee97 = t359;
    *(uint8_t*)0x7fff001fee96 = t360;
    *(uint8_t*)0x7fff001fee95 = t361;
    *(uint8_t*)0x7fff001fee94 = t362;
    *(uint8_t*)0x7fff001fee93 = t363;
    *(uint8_t*)0x7fff001fee92 = t364;
    *(uint8_t*)0x7fff001fee91 = t365;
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
    *(uint8_t*)0x7fff001feecf = t366;
    *(uint8_t*)0x7fff001feece = t367;
    *(uint8_t*)0x7fff001feecd = t368;
    *(uint8_t*)0x7fff001feecc = t369;
    *(uint8_t*)0x7fff001feecb = t370;
    *(uint8_t*)0x7fff001feeca = t371;
    *(uint8_t*)0x7fff001feec9 = t372;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t373;
    *(uint8_t*)0x7fff001fee26 = t374;
    *(uint8_t*)0x7fff001fee25 = t375;
    *(uint8_t*)0x7fff001fee24 = t376;
    *(uint8_t*)0x7fff001fee23 = t377;
    *(uint8_t*)0x7fff001fee22 = t378;
    *(uint8_t*)0x7fff001fee21 = t379;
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
    *(uint8_t*)0x7fff001fef2f = t380;
    *(uint8_t*)0x7fff001fef2e = t381;
    *(uint8_t*)0x7fff001fef2d = t382;
    *(uint8_t*)0x7fff001fef2c = t383;
    *(uint8_t*)0x7fff001fef2b = t384;
    *(uint8_t*)0x7fff001fef2a = t385;
    *(uint8_t*)0x7fff001fef29 = t386;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t387;
    *(uint8_t*)0x7fff001fef3e = t388;
    *(uint8_t*)0x7fff001fef3d = t389;
    *(uint8_t*)0x7fff001fef3c = t390;
    *(uint8_t*)0x7fff001fef3b = t391;
    *(uint8_t*)0x7fff001fef3a = t392;
    *(uint8_t*)0x7fff001fef39 = t393;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t394;
    *(uint8_t*)0x7fff001fef46 = t395;
    *(uint8_t*)0x7fff001fef45 = t396;
    *(uint8_t*)0x7fff001fef44 = t397;
    *(uint8_t*)0x7fff001fef43 = t398;
    *(uint8_t*)0x7fff001fef42 = t399;
    *(uint8_t*)0x7fff001fef41 = t400;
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
    *(uint8_t*)0x7fff001fef67 = t401;
    *(uint8_t*)0x7fff001fef66 = t402;
    *(uint8_t*)0x7fff001fef65 = t403;
    *(uint8_t*)0x7fff001fef64 = t404;
    *(uint8_t*)0x7fff001fef63 = t405;
    *(uint8_t*)0x7fff001fef62 = t406;
    *(uint8_t*)0x7fff001fef61 = t407;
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
    *(uint8_t*)0x7fff001fef97 = t408;
    *(uint8_t*)0x7fff001fef96 = t409;
    *(uint8_t*)0x7fff001fef95 = t410;
    *(uint8_t*)0x7fff001fef94 = t411;
    *(uint8_t*)0x7fff001fef93 = t412;
    *(uint8_t*)0x7fff001fef92 = t413;
    *(uint8_t*)0x7fff001fef91 = t414;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t415;
    *(uint8_t*)0x7fff001fef9e = t416;
    *(uint8_t*)0x7fff001fef9d = t417;
    *(uint8_t*)0x7fff001fef9c = t418;
    *(uint8_t*)0x7fff001fef9b = t419;
    *(uint8_t*)0x7fff001fef9a = t420;
    *(uint8_t*)0x7fff001fef99 = t421;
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
    *(uint8_t*)0x7fff001fefb7 = t422;
    *(uint8_t*)0x7fff001fefb6 = t423;
    *(uint8_t*)0x7fff001fefb5 = t424;
    *(uint8_t*)0x7fff001fefb4 = t425;
    *(uint8_t*)0x7fff001fefb3 = t426;
    *(uint8_t*)0x7fff001fefb2 = t427;
    *(uint8_t*)0x7fff001fefb1 = t428;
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

    // 0x140417d62: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412aafa0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412aafb1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140aa65fa: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140aa661c: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t429;
    *(uint8_t*)0x7fff001fed16 = t430;
    *(uint8_t*)0x7fff001fed15 = t431;
    *(uint8_t*)0x7fff001fed14 = t432;
    *(uint8_t*)0x7fff001fed13 = t433;
    *(uint8_t*)0x7fff001fed12 = t434;
    *(uint8_t*)0x7fff001fed11 = t435;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x140aa662f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x949391ca56757762;

    // 0x140aa6638: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v2834;

    // 0x140aa664b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf48a9a73aea2730;

    // 0x140aa6651: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v2866;

    // 0x140aa666a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf48a9a73aea272f;

    // 0x140aa6670: mov byte ptr [rbp - 0x29], bl
    *(uint8_t*)0x7fff001fee07 = 0x1;

    // 0x140aa6703: mov ecx, ebx
    *(bytes<0>*)<sym> = t436;

    // 0x140aa6712: mov qword ptr [rbp - 0x360], r10
    *(uint8_t*)0x7fff001fead7 = 0xa3;
    *(uint8_t*)0x7fff001fead6 = 0xa3;
    *(uint8_t*)0x7fff001fead5 = 0xc3;
    *(uint8_t*)0x7fff001fead4 = 0x98;
    *(uint8_t*)0x7fff001fead3 = 0x86;
    *(uint8_t*)0x7fff001fead2 = 0xd0;
    *(uint8_t*)0x7fff001fead1 = 0xa5;
    *(uint64_t*)0x7fff001fead0 = v2984;

    // 0x140aa674c: mov qword ptr [rbp - 0x380], r9
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v3137;

    // 0x140aa6761: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2879;

    // 0x140aa6783: mov qword ptr [rbp - 0x368], r12
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x7f;
    *(uint8_t*)0x7fff001feacc = 0xff;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x1f;
    *(uint8_t*)0x7fff001feac9 = 0xee;
    *(uint64_t*)0x7fff001feac8 = v2673;

    // 0x140aa678e: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x63;
    *(uint8_t*)0x7fff001feb56 = 0xa4;
    *(uint8_t*)0x7fff001feb55 = 0xa3;
    *(uint8_t*)0x7fff001feb54 = 0x7e;
    *(uint8_t*)0x7fff001feb53 = 0x71;
    *(uint8_t*)0x7fff001feb52 = 0xf5;
    *(uint8_t*)0x7fff001feb51 = 0xf6;
    *(uint64_t*)0x7fff001feb50 = v3219;

    // 0x140aa679a: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = t437;
    *(uint8_t*)0x7fff001febd6 = t438;
    *(uint8_t*)0x7fff001febd5 = t439;
    *(uint8_t*)0x7fff001febd4 = t440;
    *(uint8_t*)0x7fff001febd3 = t441;
    *(uint8_t*)0x7fff001febd2 = t442;
    *(uint8_t*)0x7fff001febd1 = t443;
    *(uint64_t*)0x7fff001febd0 = v3232;

    // 0x140aa67a6: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = t444;
    *(uint8_t*)0x7fff001feac6 = t445;
    *(uint8_t*)0x7fff001feac5 = t446;
    *(uint8_t*)0x7fff001feac4 = t447;
    *(uint8_t*)0x7fff001feac3 = t448;
    *(uint8_t*)0x7fff001feac2 = t449;
    *(uint8_t*)0x7fff001feac1 = t450;
    *(uint64_t*)0x7fff001feac0 = v3245;

    // 0x140aa67b2: mov qword ptr [rbp - 0x1a0], rcx
    *(uint64_t*)0x7fff001fec90 = v3258;

    // 0x140aa67c1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t451;
    *(uint8_t*)0x7fff001fec8e = t452;
    *(uint8_t*)0x7fff001fec8d = t453;
    *(uint8_t*)0x7fff001fec8c = t454;
    *(uint8_t*)0x7fff001fec8b = t455;
    *(uint8_t*)0x7fff001fec8a = t456;
    *(uint8_t*)0x7fff001fec89 = t457;
    *(uint64_t*)0x7fff001fec88 = v3271;

    // 0x140aa67d0: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3284;

    // 0x140aa67dc: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x1;
    *(uint8_t*)0x7fff001fea8b = 0x40;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x3d;
    *(uint64_t*)0x7fff001fea88 = v3297;

    // 0x140aa67eb: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = t458;
    *(uint8_t*)0x7fff001feaae = t459;
    *(uint8_t*)0x7fff001feaad = t460;
    *(uint8_t*)0x7fff001feaac = t461;
    *(uint8_t*)0x7fff001feaab = t462;
    *(uint8_t*)0x7fff001feaaa = t463;
    *(uint8_t*)0x7fff001feaa9 = t464;
    *(uint64_t*)0x7fff001feaa8 = v3310;

    // 0x140aa67fa: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = t465;
    *(uint8_t*)0x7fff001febce = t466;
    *(uint8_t*)0x7fff001febcd = t467;
    *(uint8_t*)0x7fff001febcc = t468;
    *(uint8_t*)0x7fff001febcb = t469;
    *(uint8_t*)0x7fff001febca = t470;
    *(uint8_t*)0x7fff001febc9 = t471;
    *(uint64_t*)0x7fff001febc8 = v3323;

    // 0x140aa6809: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = t472;
    *(uint8_t*)0x7fff001febc6 = t473;
    *(uint8_t*)0x7fff001febc5 = t474;
    *(uint8_t*)0x7fff001febc4 = t475;
    *(uint8_t*)0x7fff001febc3 = t476;
    *(uint8_t*)0x7fff001febc2 = t477;
    *(uint8_t*)0x7fff001febc1 = t478;
    *(uint64_t*)0x7fff001febc0 = v3336;

    // 0x140aa6818: mov qword ptr [rbp - 0x2d8], rcx
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v3349;

    // 0x140aa6827: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = t479;
    *(uint8_t*)0x7fff001feaa6 = t480;
    *(uint8_t*)0x7fff001feaa5 = t481;
    *(uint8_t*)0x7fff001feaa4 = t482;
    *(uint8_t*)0x7fff001feaa3 = t483;
    *(uint8_t*)0x7fff001feaa2 = t484;
    *(uint8_t*)0x7fff001feaa1 = t485;
    *(uint64_t*)0x7fff001feaa0 = v3362;

    // 0x140aa6836: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = t486;
    *(uint8_t*)0x7fff001fea9e = t487;
    *(uint8_t*)0x7fff001fea9d = t488;
    *(uint8_t*)0x7fff001fea9c = t489;
    *(uint8_t*)0x7fff001fea9b = t490;
    *(uint8_t*)0x7fff001fea9a = t491;
    *(uint8_t*)0x7fff001fea99 = t492;
    *(uint64_t*)0x7fff001fea98 = v3375;

    // 0x140aa6845: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = t493;
    *(uint8_t*)0x7fff001fea96 = t494;
    *(uint8_t*)0x7fff001fea95 = t495;
    *(uint8_t*)0x7fff001fea94 = t496;
    *(uint8_t*)0x7fff001fea93 = t497;
    *(uint8_t*)0x7fff001fea92 = t498;
    *(uint8_t*)0x7fff001fea91 = t499;
    *(uint64_t*)0x7fff001fea90 = v3388;

    // 0x140aa684c: mov qword ptr [rax + r13], r11
    *(uint64_t*)0x7fff001fed08 = v2879;

    // 0x140aa6867: mov qword ptr [rbp - 0x378], rax
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v3432;

    // 0x140aa68b1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3511;

    // 0x140aa68f4: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3587;

    // 0x140aa693a: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v3663;

    // 0x140aa6980: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v3739;

    // 0x140aa69b9: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3105;

    // 0x140aa69cd: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v3828;

    // 0x140aa69de: cmp r14, rax
    *(bytes<0>*)<sym> = 0x95b8cd01bee1ab5;

    // 0x140aa69e1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140aa69f1: cmp r14, rax
    *(bytes<0>*)<sym> = 0x95b8cd01bee1ab6;

    // 0x140aa69fa: mov qword ptr [rbp - 0x1d0], rcx
    *(uint64_t*)0x7fff001fec60 = v3872;

    // 0x140aa6a6c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4004;

    // 0x140aa6a7a: mov qword ptr [rbp - 0x198], r14
    *(uint8_t*)0x7fff001fec9f = 0x53;
    *(uint8_t*)0x7fff001fec9e = 0xe;
    *(uint8_t*)0x7fff001fec9d = 0xc;
    *(uint8_t*)0x7fff001fec9c = 0xbe;
    *(uint8_t*)0x7fff001fec9b = 0x8f;
    *(uint8_t*)0x7fff001fec9a = 0xa7;
    *(uint8_t*)0x7fff001fec99 = 0x26;
    *(uint64_t*)0x7fff001fec98 = v2794;

    // 0x140aa6adc: mov dword ptr [rbp - 0x28], edi
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140aa6adf: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x140aa6ae4: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4126;

    // 0x140aa6aee: mov qword ptr [rsi + rdx], r12
    *(uint8_t*)0x7fff001fed0f = 0xb1;
    *(uint8_t*)0x7fff001fed0e = 0x31;
    *(uint8_t*)0x7fff001fed0d = 0x4f;
    *(uint8_t*)0x7fff001fed0c = 0x26;
    *(uint64_t*)0x7fff001fed08 = v4039;

    // 0x140aa6b0a: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6b12: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4218;

    // 0x140aa6b3a: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3454;

    // 0x140aa6b77: cmp r8d, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6b8e: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6bad: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4474;

    // 0x140aa6bbb: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v4505;

    // 0x140aa6bdd: mov dword ptr [rbp - 0x2b8], edx
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint8_t*)0x7fff001feb78 = 0x0;
    *(uint32_t*)0x7fff001feb78 = 0x0;

    // 0x140aa6c00: mov qword ptr [rbp - 0x1d8], rax
    *(uint64_t*)0x7fff001fec58 = v4557;

    // 0x140aa6c16: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v4590;

    // 0x140aa6c47: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4673;

    // 0x140aa6c57: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4693;

    // 0x140aa6c5e: mov dword ptr [rbp - 0xf0], r9d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140aa6c6c: mov qword ptr [rbp - 0x190], r9
    *(uint64_t*)0x7fff001feca0 = v4731;

    // 0x140aa6c75: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6c7b: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4764;

    // 0x140aa6c87: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v4779;

    // 0x140aa6c90: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6c96: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4813;

    // 0x140aa6ca2: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v4828;

    // 0x140aa6cb8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6cc5: mov dword ptr [rbp - 0x1b8], r11d
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x140aa6cd8: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d16: mov dword ptr [rbp - 0x2ac], ecx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint32_t*)0x7fff001feb84 = 0x0;

    // 0x140aa6d3a: mov dword ptr [rbp - 0x1c8], eax
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x140aa6d55: cmp word ptr [rbp - 0xf0], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d6a: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d79: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x0;
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x140aa6d89: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6d91: test r12d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6da4: cmp dx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6dbd: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6dd1: mov dword ptr [rbp - 0x2a4], ecx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint32_t*)0x7fff001feb8c = 0x0;

    // 0x140aa6de1: mov dword ptr [rbp - 0x2a8], eax
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint8_t*)0x7fff001feb88 = 0x0;
    *(uint32_t*)0x7fff001feb88 = 0x0;

    // 0x140aa6dfc: cmp word ptr [rbp - 0x60], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6e0b: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5322;

    // 0x140aa6e2d: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0xb3670f57;

    // 0x140aa6e44: cmp esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x10;

    // 0x140aa6e5c: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6eb2: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140aa6ed1: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v5597;

    // 0x140aa6ef5: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v5502;

    // 0x140aa6f07: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v5678;

    // 0x140aa6f20: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5711;

    // 0x140aa6f8a: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v5868;

    // 0x140aa6f94: mov dword ptr [rbp - 0x1ac], edx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint32_t*)0x7fff001fec84 = 0x0;

    // 0x140aa6fa5: mov qword ptr [rbp - 0xf0], rdi
    *(uint64_t*)0x7fff001fed40 = v5904;

    // 0x140aa6faf: mov dword ptr [rbp - 0x2b0], edx
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint8_t*)0x7fff001feb80 = 0x0;
    *(uint32_t*)0x7fff001feb80 = 0x0;

    // 0x140aa6fbb: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5942;

    // 0x140aa6fc5: mov dword ptr [rbp - 0x248], edx
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x140aa6fd3: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6fdd: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa6ff4: mov dword ptr [rbp - 0x180], esi
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140aa700a: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x204;

    // 0x140aa7020: cmp bx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7061: mov qword ptr [rbp - 0x2c0], rdx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v6208;

    // 0x140aa706a: cmp word ptr [rbp - 0x1ac], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa707f: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa70d4: cmp dword ptr [rbp - 0xc4], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa70f1: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa70fa: mov qword ptr [rbp - 0x358], rdi
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v6418;

    // 0x140aa7109: mov dword ptr [rbp - 0x2b4], esi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint32_t*)0x7fff001feb7c = 0x0;

    // 0x140aa712f: cmp cx, word ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7148: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7169: cmp word ptr [rbp - 0xf8], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa717c: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa718b: cmp bx, cx
    *(bytes<0>*)<sym> = 0x149;

    // 0x140aa71d9: cmp r12d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x14;

    // 0x140aa71f2: cmp ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7243: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6851;

    // 0x140aa7259: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v6884;

    // 0x140aa7276: mov dword ptr [rbp - 0x140], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x140aa72bc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7010;

    // 0x140aa72c3: mov dword ptr [rbp - 0x29c], ecx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint32_t*)0x7fff001feb94 = 0x0;

    // 0x140aa72d1: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7048;

    // 0x140aa72d8: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x140aa72ff: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7308: cmp ax, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa730e: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140aa732d: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140aa733b: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7356: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7386: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v7336;

    // 0x140aa7396: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v7358;

    // 0x140aa73a4: mov dword ptr [rbp - 0x298], r14d
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint8_t*)0x7fff001feb98 = 0x0;
    *(uint32_t*)0x7fff001feb98 = 0x0;

    // 0x140aa73b0: mov dword ptr [rbp - 0x2a0], eax
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint8_t*)0x7fff001feb90 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x140aa73da: cmp word ptr [rbp - 0xc4], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa73ee: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7403: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7417: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7421: cmp word ptr [rbp - 0xb0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7436: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7452: cmp r8w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa745e: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7658;

    // 0x140aa7476: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa74a2: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x579ec539;

    // 0x140aa74bb: cmp ecx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa74d9: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7505: mov edx, eax
    *(bytes<0>*)<sym> = t500;

    // 0x140aa7507: shr edx, 2
    *(bytes<0>*)<sym> = t501;

    // 0x140aa750f: and edx, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x140aa7511: mov dword ptr [rbp - 0x238], edx
    *(uint8_t*)0x7fff001febfb = t503;
    *(uint8_t*)0x7fff001febfa = t504;
    *(uint8_t*)0x7fff001febf9 = t505;
    *(uint32_t*)0x7fff001febf8 = v7899;

    // 0x140aa7517: mov edi, eax
    *(bytes<0>*)<sym> = t500;

    // 0x140aa7519: shr edi, 0xe
    *(bytes<0>*)<sym> = t506;

    // 0x140aa751c: and edi, ecx
    *(bytes<0>*)<sym> = t507;

    // 0x140aa751e: mov dword ptr [rbp - 0x230], edi
    *(uint8_t*)0x7fff001fec03 = t508;
    *(uint8_t*)0x7fff001fec02 = t509;
    *(uint8_t*)0x7fff001fec01 = t510;
    *(uint32_t*)0x7fff001fec00 = v7925;

    // 0x140aa7524: imul esi, edx, 0x54
    *(bytes<0>*)<sym> = t511;

    // 0x140aa7527: mov dword ptr [rbp - 0x240], esi
    *(uint8_t*)0x7fff001febf3 = t512;
    *(uint8_t*)0x7fff001febf2 = t513;
    *(uint8_t*)0x7fff001febf1 = t514;
    *(uint32_t*)0x7fff001febf0 = v7940;

    // 0x140aa752d: shl esi, 0xc
    *(bytes<0>*)<sym> = t515;

    // 0x140aa7530: imul eax, edx, 0xb01
    *(bytes<0>*)<sym> = t516;

    // 0x140aa7536: mov dword ptr [rbp - 0x250], eax
    *(uint8_t*)0x7fff001febe3 = t517;
    *(uint8_t*)0x7fff001febe2 = t518;
    *(uint8_t*)0x7fff001febe1 = t519;
    *(uint32_t*)0x7fff001febe0 = v7960;

    // 0x140aa753c: add esi, eax
    *(bytes<0>*)<sym> = t520;

    // 0x140aa753e: imul eax, edi, 0xb01
    *(bytes<0>*)<sym> = t521;

    // 0x140aa7544: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t522;
    *(uint8_t*)0x7fff001fec16 = t523;
    *(uint8_t*)0x7fff001fec15 = t524;
    *(uint8_t*)0x7fff001fec14 = t525;
    *(uint8_t*)0x7fff001fec13 = t526;
    *(uint8_t*)0x7fff001fec12 = t527;
    *(uint8_t*)0x7fff001fec11 = t528;
    *(uint64_t*)0x7fff001fec10 = v7982;

    // 0x140aa754b: shl eax, 0xc
    *(bytes<0>*)<sym> = t529;

    // 0x140aa754e: add eax, esi
    *(bytes<0>*)<sym> = t530;

    // 0x140aa7570: mov qword ptr [rbp - 0x178], r11
    *(uint64_t*)0x7fff001fecb8 = v7877;

    // 0x140aa7582: mov qword ptr [rbp - 0x258], rcx
    *(uint64_t*)0x7fff001febd8 = v8070;

    // 0x140aa759b: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v8103;

    // 0x140aa75b4: and esi, eax
    *(bytes<0>*)<sym> = t531;

    // 0x140aa75b6: mov dword ptr [rbp - 0x228], esi
    *(uint8_t*)0x7fff001fec0b = t532;
    *(uint8_t*)0x7fff001fec0a = t533;
    *(uint8_t*)0x7fff001fec09 = t534;
    *(uint32_t*)0x7fff001fec08 = v8133;

    // 0x140aa75bc: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t535;
    *(uint8_t*)0x7fff001fed9e = t536;
    *(uint8_t*)0x7fff001fed9d = t537;
    *(uint8_t*)0x7fff001fed9c = t538;
    *(uint8_t*)0x7fff001fed9b = t539;
    *(uint8_t*)0x7fff001fed9a = t540;
    *(uint8_t*)0x7fff001fed99 = t541;
    *(uint64_t*)0x7fff001fed98 = v8014;

    // 0x140aa75c6: and esi, eax
    *(bytes<0>*)<sym> = t542;

    // 0x140aa75cb: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = t543;
    *(uint8_t*)0x7fff001fec36 = t544;
    *(uint8_t*)0x7fff001fec35 = t545;
    *(uint8_t*)0x7fff001fec34 = t546;
    *(uint8_t*)0x7fff001fec33 = t547;
    *(uint8_t*)0x7fff001fec32 = t548;
    *(uint8_t*)0x7fff001fec31 = t549;
    *(uint64_t*)0x7fff001fec30 = v8162;

    // 0x140aa75d5: and eax, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x140aa75d7: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = t551;
    *(uint8_t*)0x7fff001fecfe = t552;
    *(uint8_t*)0x7fff001fecfd = t553;
    *(uint8_t*)0x7fff001fecfc = t554;
    *(uint32_t*)0x7fff001fecfc = v8184;

    // 0x140aa75dd: and edi, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x140aa75e7: and esi, r15d
    *(bytes<0>*)<sym> = t555;

    // 0x140aa75ea: add esi, esi
    *(bytes<0>*)<sym> = t556;

    // 0x140aa75ec: add r15d, edx
    *(bytes<0>*)<sym> = t557;

    // 0x140aa75ef: neg esi
    *(bytes<0>*)<sym> = t558;

    // 0x140aa75f1: lea r10d, [rdx + rsi]
    *(bytes<0>*)<sym> = t559;

    // 0x140aa75f5: add r10d, 0x147
    *(bytes<0>*)<sym> = t560;

    // 0x140aa7604: and r9d, eax
    *(bytes<0>*)<sym> = t550;

    // 0x140aa7607: and r15d, eax
    *(bytes<0>*)<sym> = t561;

    // 0x140aa760a: and r10d, eax
    *(bytes<0>*)<sym> = t562;

    // 0x140aa7619: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v8288;

    // 0x140aa7626: shr esi, 0xb
    *(bytes<0>*)<sym> = t563;

    // 0x140aa762b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t564;
    *(uint8_t*)0x7fff001fee0e = t565;
    *(uint8_t*)0x7fff001fee0d = t566;
    *(uint8_t*)0x7fff001fee0c = t567;
    *(uint8_t*)0x7fff001fee0b = t568;
    *(uint8_t*)0x7fff001fee0a = t569;
    *(uint8_t*)0x7fff001fee09 = t570;
    *(uint64_t*)0x7fff001fee08 = v8320;

    // 0x140aa762f: and edx, eax
    *(bytes<0>*)<sym> = t571;

    // 0x140aa7637: mov dword ptr [rbp - 0x294], edx
    *(uint8_t*)0x7fff001feb9f = t572;
    *(uint8_t*)0x7fff001feb9e = t573;
    *(uint8_t*)0x7fff001feb9d = t574;
    *(uint8_t*)0x7fff001feb9c = t575;
    *(uint32_t*)0x7fff001feb9c = v8340;

    // 0x140aa764c: shr eax, 0xa
    *(bytes<0>*)<sym> = t576;

    // 0x140aa764f: mov dword ptr [rbp - 0x1f0], eax
    *(uint8_t*)0x7fff001fec43 = t577;
    *(uint8_t*)0x7fff001fec42 = t578;
    *(uint8_t*)0x7fff001fec41 = t579;
    *(uint32_t*)0x7fff001fec40 = v8375;

    // 0x140aa765d: cmp cx, di
    *(bytes<0>*)<sym> = t580;

    // 0x140aa7666: add esi, edx
    *(bytes<0>*)<sym> = t581;

    // 0x140aa766a: and eax, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x140aa766f: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = t583;
    *(uint8_t*)0x7fff001fec3a = t584;
    *(uint8_t*)0x7fff001fec39 = t585;
    *(uint32_t*)0x7fff001fec38 = v8435;

    // 0x140aa767a: cmp r9w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7681: mov dword ptr [rbp - 0x218], eax
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x140aa768b: and eax, r8d
    *(bytes<0>*)<sym> = t582;

    // 0x140aa768e: mov dword ptr [rbp - 0x210], eax
    *(uint8_t*)0x7fff001fec23 = t586;
    *(uint8_t*)0x7fff001fec22 = t587;
    *(uint8_t*)0x7fff001fec21 = t588;
    *(uint32_t*)0x7fff001fec20 = v8494;

    // 0x140aa7694: cmp r15w, r9w
    *(bytes<0>*)<sym> = t589;

    // 0x140aa76a0: add esi, esi
    *(bytes<0>*)<sym> = t590;

    // 0x140aa76a2: and esi, 0x1f0
    *(bytes<0>*)<sym> = t591;

    // 0x140aa76ab: cmp r10w, r15w
    *(bytes<0>*)<sym> = t592;

    // 0x140aa76b3: add r9d, 0xf8
    *(bytes<0>*)<sym> = t593;

    // 0x140aa76bd: sub r9d, r12d
    *(bytes<0>*)<sym> = t594;

    // 0x140aa76c0: sub r9d, esi
    *(bytes<0>*)<sym> = t595;

    // 0x140aa76c6: shl r9d, 0xb
    *(bytes<0>*)<sym> = t596;

    // 0x140aa76ca: or r9d, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x140aa76cd: and r15d, r8d
    *(bytes<0>*)<sym> = t598;

    // 0x140aa76d0: and eax, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140aa76d3: mov dword ptr [rbp - 0x208], eax
    *(uint8_t*)0x7fff001fec2b = t600;
    *(uint8_t*)0x7fff001fec2a = t601;
    *(uint8_t*)0x7fff001fec29 = t602;
    *(uint32_t*)0x7fff001fec28 = v8616;

    // 0x140aa76df: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8633;

    // 0x140aa76e5: cmp r14w, bx
    *(bytes<0>*)<sym> = t603;

    // 0x140aa76f0: lea r10d, [rdx + rdi]
    *(bytes<0>*)<sym> = t604;

    // 0x140aa76f6: test r10d, 0x7ff
    *(bytes<0>*)<sym> = t605;

    // 0x140aa7701: and edi, edx
    *(bytes<0>*)<sym> = t606;

    // 0x140aa7703: or edi, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x140aa7705: imul ecx, dword ptr [rbp - 0x238], 0xfd6
    *(bytes<0>*)<sym> = t608;

    // 0x140aa770f: imul ebx, dword ptr [rbp - 0x230], 0x54
    *(bytes<0>*)<sym> = t609;

    // 0x140aa7716: add ebx, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x140aa7729: and ecx, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x140aa7736: shr r10d, 0x16
    *(bytes<0>*)<sym> = t612;

    // 0x140aa7741: shr r14d, 0xc
    *(bytes<0>*)<sym> = t613;

    // 0x140aa774c: shr eax, 0xc
    *(bytes<0>*)<sym> = t614;

    // 0x140aa774f: imul ecx, ecx, 0xb01
    *(bytes<0>*)<sym> = t615;

    // 0x140aa775e: cmp dword ptr [rbp - 0x250], edx
    *(bytes<0>*)<sym> = t616;

    // 0x140aa7768: add ecx, ebx
    *(bytes<0>*)<sym> = t617;

    // 0x140aa776a: add eax, r14d
    *(bytes<0>*)<sym> = t618;

    // 0x140aa776d: add eax, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x140aa776f: cmp r8d, edx
    *(bytes<0>*)<sym> = t620;

    // 0x140aa7772: adc eax, r11d
    *(bytes<0>*)<sym> = t621;

    // 0x140aa7775: lea edx, [r10 + rax*4]
    *(bytes<0>*)<sym> = t622;

    // 0x140aa7779: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = t623;
    *(uint8_t*)0x7fff001feae6 = t624;
    *(uint8_t*)0x7fff001feae5 = t625;
    *(uint8_t*)0x7fff001feae4 = t626;
    *(uint8_t*)0x7fff001feae3 = t627;
    *(uint8_t*)0x7fff001feae2 = t628;
    *(uint8_t*)0x7fff001feae1 = t629;
    *(uint64_t*)0x7fff001feae0 = v8844;

    // 0x140aa7780: shr r8d, 0x15
    *(bytes<0>*)<sym> = t630;

    // 0x140aa7784: lea r8d, [r8 + rax*8]
    *(bytes<0>*)<sym> = t631;

    // 0x140aa7788: mov dword ptr [rbp - 0x200], r8d
    *(uint8_t*)0x7fff001fec33 = t632;
    *(uint8_t*)0x7fff001fec32 = t633;
    *(uint8_t*)0x7fff001fec31 = t634;
    *(uint32_t*)0x7fff001fec30 = v8865;

    // 0x140aa7796: mov dword ptr [rbp - 0x290], ecx
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x140aa77a8: add edx, edi
    *(bytes<0>*)<sym> = t635;

    // 0x140aa77b3: cmp r11w, word ptr [rbp - 0x1f8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa77e5: test r13d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa77f8: and ecx, 0x1a9
    *(bytes<0>*)<sym> = t636;

    // 0x140aa7800: cmp word ptr [rbp - 0x208], r15w
    *(bytes<0>*)<sym> = t637;

    // 0x140aa780f: mov ebx, r12d
    *(bytes<0>*)<sym> = t638;

    // 0x140aa7819: and r8d, r12d
    *(bytes<0>*)<sym> = t639;

    // 0x140aa781c: or r8d, edi
    *(bytes<0>*)<sym> = t640;

    // 0x140aa781f: cmp r15w, r11w
    *(bytes<0>*)<sym> = t641;

    // 0x140aa7835: lea ecx, [r8 + rcx*2]
    *(bytes<0>*)<sym> = t642;

    // 0x140aa783d: sub edx, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x140aa783f: shl edx, 0x16
    *(bytes<0>*)<sym> = t644;

    // 0x140aa7847: and r9d, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x140aa784a: lea eax, [rdx + r9]
    *(bytes<0>*)<sym> = t646;

    // 0x140aa784e: add eax, 0x6a400000
    *(bytes<0>*)<sym> = t647;

    // 0x140aa785a: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001fed0b = t648;
    *(uint8_t*)0x7fff001fed0a = t649;
    *(uint8_t*)0x7fff001fed09 = t650;
    *(uint32_t*)0x7fff001fed08 = v9130;

    // 0x140aa786e: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x2;
    *(uint64_t*)0x7fff001fec28 = v9154;

    // 0x140aa78b5: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa78d1: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7971: mov qword ptr [rdx + rsi], rcx
    *(uint64_t*)0x7fff001ff0a8 = v9422;

    // 0x140aa79b6: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v9521;

    // 0x140aa7a14: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0x86;
    *(uint8_t*)0x7fff001feda5 = 0x5a;
    *(uint8_t*)0x7fff001feda4 = 0x47;
    *(uint64_t*)0x7fff001feda0 = v9632;

    // 0x140aa7a3b: mov qword ptr [rbp - 0x178], r10
    *(uint64_t*)0x7fff001fecb8 = v9507;

    // 0x140aa7aa5: mov qword ptr [rbp - 0x348], rbx
    *(uint8_t*)0x7fff001feaef = 0xf1;
    *(uint8_t*)0x7fff001feaee = 0xef;
    *(uint8_t*)0x7fff001feaed = 0x35;
    *(uint8_t*)0x7fff001feaec = 0x18;
    *(uint8_t*)0x7fff001feaeb = 0x18;
    *(uint8_t*)0x7fff001feaea = 0x74;
    *(uint8_t*)0x7fff001feae9 = 0x9e;
    *(uint64_t*)0x7fff001feae8 = v9796;

    // 0x140aa7b37: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0xb8;
    *(uint8_t*)0x7fff001fec3e = 0x7b;
    *(uint8_t*)0x7fff001fec3d = 0xba;
    *(uint8_t*)0x7fff001fec3c = 0xda;
    *(uint8_t*)0x7fff001fec3b = 0xe8;
    *(uint8_t*)0x7fff001fec3a = 0x6a;
    *(uint8_t*)0x7fff001fec39 = 0x35;
    *(uint64_t*)0x7fff001fec38 = v9822;

    // 0x140aa7b55: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x575d46c9ab9c8185;

    // 0x140aa7b5b: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v10035;

    // 0x140aa7b7a: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v10068;

    // 0x140aa7b93: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v10097;

    // 0x140aa7ba4: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10126;

    // 0x140aa7c14: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7c53: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7c90: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7cc0: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x140aa7ccd: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa7dee: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10824;

    // 0x140aa7e03: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10839;

    // 0x140aa7e18: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v10450;

    // 0x140aa7e29: cmp r8b, cl
    *(bytes<0>*)<sym> = 0xff;

    // 0x140aa7e2f: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x140aa7e55: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = t651;
    *(uint8_t*)0x7fff001fec0e = t652;
    *(uint8_t*)0x7fff001fec0d = t653;
    *(uint8_t*)0x7fff001fec0c = t654;
    *(uint8_t*)0x7fff001fec0b = t655;
    *(uint8_t*)0x7fff001fec0a = t656;
    *(uint8_t*)0x7fff001fec09 = t657;
    *(uint64_t*)0x7fff001fec08 = v10969;

    // 0x140aa7e6a: mov qword ptr [rbp - 0x220], r10
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v10991;

    // 0x140aa7e93: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t658;
    *(uint8_t*)0x7fff001fec26 = t659;
    *(uint8_t*)0x7fff001fec25 = t660;
    *(uint8_t*)0x7fff001fec24 = t661;
    *(uint8_t*)0x7fff001fec23 = t662;
    *(uint8_t*)0x7fff001fec22 = t663;
    *(uint8_t*)0x7fff001fec21 = t664;
    *(uint64_t*)0x7fff001fec20 = v11018;

    // 0x140aa7e9a: mov ecx, r8d
    *(bytes<0>*)<sym> = t665;

    // 0x140aa7e9d: and ecx, 0xffffff00
    *(bytes<0>*)<sym> = t666;

    // 0x140aa7ea3: or ecx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x140aa7ea5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t668;
    *(uint8_t*)0x7fff001fed3e = t669;
    *(uint8_t*)0x7fff001fed3d = t670;
    *(uint8_t*)0x7fff001fed3c = t671;
    *(uint8_t*)0x7fff001fed3b = t672;
    *(uint8_t*)0x7fff001fed3a = t673;
    *(uint8_t*)0x7fff001fed39 = t674;
    *(uint64_t*)0x7fff001fed38 = v11051;

    // 0x140aa7eb3: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v11071;

    // 0x140aa7edc: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t675;
    *(uint8_t*)0x7fff001febde = t676;
    *(uint8_t*)0x7fff001febdd = t677;
    *(uint8_t*)0x7fff001febdc = t678;
    *(uint8_t*)0x7fff001febdb = t679;
    *(uint8_t*)0x7fff001febda = t680;
    *(uint8_t*)0x7fff001febd9 = t681;
    *(uint64_t*)0x7fff001febd8 = v11098;

    // 0x140aa7f42: mov qword ptr [rbp - 0x340], r11
    *(uint8_t*)0x7fff001feaf7 = 0xef;
    *(uint8_t*)0x7fff001feaf6 = 0x72;
    *(uint8_t*)0x7fff001feaf5 = 0x59;
    *(uint8_t*)0x7fff001feaf4 = 0xa1;
    *(uint8_t*)0x7fff001feaf3 = 0x4e;
    *(uint8_t*)0x7fff001feaf2 = 0x2e;
    *(uint8_t*)0x7fff001feaf1 = 0xa3;
    *(uint64_t*)0x7fff001feaf0 = v11176;

    // 0x140aa7f73: mov qword ptr [rbp - 0x330], r11
    *(uint8_t*)0x7fff001feb07 = 0xff;
    *(uint8_t*)0x7fff001feb06 = 0xb6;
    *(uint8_t*)0x7fff001feb05 = 0x94;
    *(uint8_t*)0x7fff001feb04 = 0x58;
    *(uint8_t*)0x7fff001feb03 = 0xc7;
    *(uint8_t*)0x7fff001feb02 = 0x82;
    *(uint8_t*)0x7fff001feb01 = 0x63;
    *(uint64_t*)0x7fff001feb00 = v11236;

    // 0x140aa7fa1: mov qword ptr [rbp - 0x320], rcx
    *(uint8_t*)0x7fff001feb17 = 0x34;
    *(uint8_t*)0x7fff001feb16 = 0xe8;
    *(uint8_t*)0x7fff001feb15 = 0x48;
    *(uint8_t*)0x7fff001feb14 = 0x40;
    *(uint8_t*)0x7fff001feb13 = 0x9a;
    *(uint8_t*)0x7fff001feb12 = 0x3b;
    *(uint8_t*)0x7fff001feb11 = 0xff;
    *(uint64_t*)0x7fff001feb10 = v11294;

    // 0x140aa7fab: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t682;
    *(uint8_t*)0x7fff001fecbe = t683;
    *(uint8_t*)0x7fff001fecbd = t684;
    *(uint8_t*)0x7fff001fecbc = t685;
    *(uint8_t*)0x7fff001fecbb = t686;
    *(uint8_t*)0x7fff001fecba = t687;
    *(uint8_t*)0x7fff001fecb9 = t688;
    *(uint64_t*)0x7fff001fecb8 = v11313;

    // 0x140aa7fb5: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = t689;
    *(uint8_t*)0x7fff001fec1e = t690;
    *(uint8_t*)0x7fff001fec1d = t691;
    *(uint8_t*)0x7fff001fec1c = t692;
    *(uint8_t*)0x7fff001fec1b = t693;
    *(uint8_t*)0x7fff001fec1a = t694;
    *(uint8_t*)0x7fff001fec19 = t695;
    *(uint64_t*)0x7fff001fec18 = v11332;

    // 0x140aa7fc3: mov eax, edx
    *(bytes<0>*)<sym> = t696;

    // 0x140aa7fca: and eax, esi
    *(bytes<0>*)<sym> = t697;

    // 0x140aa7fcc: lea ecx, [rdx + 0xc]
    *(bytes<0>*)<sym> = t698;

    // 0x140aa7fcf: and ecx, esi
    *(bytes<0>*)<sym> = t699;

    // 0x140aa7fdb: mov qword ptr [rbp - 0x338], r8
    *(uint8_t*)0x7fff001feaff = t700;
    *(uint8_t*)0x7fff001feafe = t701;
    *(uint8_t*)0x7fff001feafd = t702;
    *(uint8_t*)0x7fff001feafc = t703;
    *(uint8_t*)0x7fff001feafb = t704;
    *(uint8_t*)0x7fff001feafa = t705;
    *(uint8_t*)0x7fff001feaf9 = t706;
    *(uint64_t*)0x7fff001feaf8 = v11381;

    // 0x140aa7fe2: mov edx, r8d
    *(bytes<0>*)<sym> = t707;

    // 0x140aa7fe5: and edx, esi
    *(bytes<0>*)<sym> = t708;

    // 0x140aa7fe7: cmp ecx, eax
    *(bytes<0>*)<sym> = t709;

    // 0x140aa7fe9: adc r8d, 0
    *(bytes<0>*)<sym> = t710;

    // 0x140aa7ff7: and eax, esi
    *(bytes<0>*)<sym> = t711;

    // 0x140aa7ffd: mov qword ptr [rbp - 0x328], rdi
    *(uint8_t*)0x7fff001feb0f = t712;
    *(uint8_t*)0x7fff001feb0e = t713;
    *(uint8_t*)0x7fff001feb0d = t714;
    *(uint8_t*)0x7fff001feb0c = t715;
    *(uint8_t*)0x7fff001feb0b = t716;
    *(uint8_t*)0x7fff001feb0a = t717;
    *(uint8_t*)0x7fff001feb09 = t718;
    *(uint64_t*)0x7fff001feb08 = v11451;

    // 0x140aa8004: cmp eax, edx
    *(bytes<0>*)<sym> = t719;

    // 0x140aa8006: mov eax, edi
    *(bytes<0>*)<sym> = t720;

    // 0x140aa800c: movzx eax, ax
    *(bytes<0>*)<sym> = t721;
    *(bytes<0>*)<sym> = t722;

    // 0x140aa8023: mov qword ptr [rbp - 0x310], r8
    *(uint8_t*)0x7fff001feb27 = t723;
    *(uint8_t*)0x7fff001feb26 = t724;
    *(uint8_t*)0x7fff001feb25 = t725;
    *(uint8_t*)0x7fff001feb24 = t726;
    *(uint8_t*)0x7fff001feb23 = t727;
    *(uint8_t*)0x7fff001feb22 = t728;
    *(uint8_t*)0x7fff001feb21 = t729;
    *(uint64_t*)0x7fff001feb20 = v11508;

    // 0x140aa803c: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t730;
    *(uint8_t*)0x7fff001feb2e = t731;
    *(uint8_t*)0x7fff001feb2d = t732;
    *(uint8_t*)0x7fff001feb2c = t733;
    *(uint8_t*)0x7fff001feb2b = t734;
    *(uint8_t*)0x7fff001feb2a = t735;
    *(uint8_t*)0x7fff001feb29 = t736;
    *(uint64_t*)0x7fff001feb28 = v11536;

    // 0x140aa8055: mov qword ptr [rbp - 0x318], rax
    *(uint8_t*)0x7fff001feb1f = t737;
    *(uint8_t*)0x7fff001feb1e = t738;
    *(uint8_t*)0x7fff001feb1d = t739;
    *(uint8_t*)0x7fff001feb1c = t740;
    *(uint8_t*)0x7fff001feb1b = t741;
    *(uint8_t*)0x7fff001feb1a = t742;
    *(uint8_t*)0x7fff001feb19 = t743;
    *(uint64_t*)0x7fff001feb18 = v11569;

    // 0x140aa80bc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11712;

    // 0x140aa812f: and ebx, edi
    *(bytes<0>*)<sym> = t744;

    // 0x140aa8131: add ebx, ebx
    *(bytes<0>*)<sym> = t745;

    // 0x140aa8136: add eax, edi
    *(bytes<0>*)<sym> = t746;

    // 0x140aa813a: sub eax, ebx
    *(bytes<0>*)<sym> = t747;

    // 0x140aa8144: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v11951;

    // 0x140aa8155: mov qword ptr [rbp - 0x1e8], r14
    *(uint64_t*)0x7fff001fec48 = v11986;

    // 0x140aa8169: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v12027;

    // 0x140aa817e: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v12061;

    // 0x140aa8185: and r15d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x140aa8188: mov dword ptr [rbp - 0x98], r15d
    *(uint8_t*)0x7fff001fed9b = t748;
    *(uint8_t*)0x7fff001fed9a = t749;
    *(uint8_t*)0x7fff001fed99 = t750;
    *(uint32_t*)0x7fff001fed98 = v12079;

    // 0x140aa818f: and r13d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x140aa8192: mov dword ptr [rbp - 0x12c], r13d
    *(uint8_t*)0x7fff001fed07 = t751;
    *(uint8_t*)0x7fff001fed06 = t752;
    *(uint8_t*)0x7fff001fed05 = t753;
    *(uint8_t*)0x7fff001fed04 = t754;
    *(uint32_t*)0x7fff001fed04 = v12094;

    // 0x140aa8199: and r8d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x140aa819c: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t755;
    *(uint8_t*)0x7fff001fed36 = t756;
    *(uint8_t*)0x7fff001fed35 = t757;
    *(uint8_t*)0x7fff001fed34 = t758;
    *(uint8_t*)0x7fff001fed33 = t759;
    *(uint8_t*)0x7fff001fed32 = t760;
    *(uint8_t*)0x7fff001fed31 = t761;
    *(uint64_t*)0x7fff001fed30 = v12110;

    // 0x140aa81a3: and r10d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x140aa81a6: mov dword ptr [rbp - 0x27c], r10d
    *(uint8_t*)0x7fff001febb7 = t762;
    *(uint8_t*)0x7fff001febb6 = t763;
    *(uint8_t*)0x7fff001febb5 = t764;
    *(uint8_t*)0x7fff001febb4 = t765;
    *(uint32_t*)0x7fff001febb4 = v12128;

    // 0x140aa81ad: and edi, ebx
    *(bytes<0>*)<sym> = t766;

    // 0x140aa81af: mov dword ptr [rbp - 0x148], edi
    *(uint8_t*)0x7fff001feceb = t767;
    *(uint8_t*)0x7fff001fecea = t768;
    *(uint8_t*)0x7fff001fece9 = t769;
    *(uint32_t*)0x7fff001fece8 = v12143;

    // 0x140aa81b5: and eax, ebx
    *(bytes<0>*)<sym> = t770;

    // 0x140aa81b7: mov dword ptr [rbp - 0x288], eax
    *(uint8_t*)0x7fff001febab = t771;
    *(uint8_t*)0x7fff001febaa = t772;
    *(uint8_t*)0x7fff001feba9 = t773;
    *(uint8_t*)0x7fff001feba8 = t774;
    *(uint32_t*)0x7fff001feba8 = v12158;

    // 0x140aa81e4: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v12213;

    // 0x140aa81ef: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t775;
    *(uint8_t*)0x7fff001fee0e = t776;
    *(uint8_t*)0x7fff001fee0d = t777;
    *(uint8_t*)0x7fff001fee0c = t778;
    *(uint8_t*)0x7fff001fee0b = t568;
    *(uint8_t*)0x7fff001fee0a = t569;
    *(uint8_t*)0x7fff001fee09 = t570;
    *(uint64_t*)0x7fff001fee08 = v12234;

    // 0x140aa81f8: cmp word ptr [rbp - 0xc0], di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8207: cmp word ptr [rbp - 0x140], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa821d: cmp dx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8233: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa823f: cmp si, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8248: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12369;

    // 0x140aa8272: mov qword ptr [rbp - 0x2e8], r11
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v12425;

    // 0x140aa828b: mov dword ptr [rbp - 0x284], eax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x140aa8293: mov dword ptr [rbp - 0x28c], esi
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x140aa829e: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v12486;

    // 0x140aa82a7: cmp word ptr [rbp - 0x44], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa82af: mov dword ptr [rbp - 0x44], eax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x140aa82bb: cmp ax, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa82c2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12545;

    // 0x140aa82cd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12560;

    // 0x140aa82e5: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x140aa82fa: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v12321;

    // 0x140aa8308: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12446;

    // 0x140aa831e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v12697;

    // 0x140aa832a: mov dword ptr [rbp - 0x280], r9d
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x0;
    *(uint32_t*)0x7fff001febb0 = 0x0;

    // 0x140aa8333: mov dword ptr [rbp - 0x130], edx
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint8_t*)0x7fff001fed00 = 0x0;
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x140aa833b: mov qword ptr [rbp - 0x300], rsi
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v12746;

    // 0x140aa834a: cmp word ptr [rbp - 0x134], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8354: mov dword ptr [rbp - 0xc0], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140aa8363: cmp r13w, word ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa836b: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v12807;

    // 0x140aa83a9: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12317;

    // 0x140aa83d1: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v12950;

    // 0x140aa83e2: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v12971;

    // 0x140aa83ed: mov dword ptr [rbp - 0x278], ecx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x140aa83f5: mov dword ptr [rbp - 0x1e0], edx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x140aa8400: mov qword ptr [rbp - 0x2f8], rcx
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v13022;

    // 0x140aa840f: cmp word ptr [rbp - 0xbc], dx
    *(bytes<0>*)<sym> = t779;

    // 0x140aa8419: mov dword ptr [rbp - 0x188], ecx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = t780;

    // 0x140aa8421: cmp word ptr [rbp - 0x100], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa842b: mov dword ptr [rbp - 0x1c0], ecx
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint32_t*)0x7fff001fec70 = 0x0;

    // 0x140aa8445: mov dword ptr [rbp - 0xbc], edx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140aa849d: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v13220;

    // 0x140aa84bd: mov dword ptr [rbp - 0x274], eax
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint32_t*)0x7fff001febbc = 0x0;

    // 0x140aa84c6: mov dword ptr [rbp - 0x12c], r12d
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x140aa84d1: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v13308;

    // 0x140aa851c: add edi, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t781;

    // 0x140aa853b: and eax, r8d
    *(bytes<0>*)<sym> = t782;

    // 0x140aa853e: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = t783;
    *(uint8_t*)0x7fff001fed2a = t784;
    *(uint8_t*)0x7fff001fed29 = t785;
    *(uint32_t*)0x7fff001fed28 = v13479;

    // 0x140aa854d: cmp r8w, word ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8558: mov dword ptr [rbp - 0x138], eax
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140aa8568: cmp dword ptr [rbp - 0x148], eax
    *(bytes<0>*)<sym> = t786;

    // 0x140aa8572: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v13545;

    // 0x140aa85b2: shr eax, 0xa
    *(bytes<0>*)<sym> = t787;

    // 0x140aa85be: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t788;
    *(uint8_t*)0x7fff001fee0e = t789;
    *(uint8_t*)0x7fff001fee0d = t790;
    *(uint8_t*)0x7fff001fee0c = t791;
    *(uint8_t*)0x7fff001fee0b = t568;
    *(uint8_t*)0x7fff001fee0a = t569;
    *(uint8_t*)0x7fff001fee09 = t570;
    *(uint64_t*)0x7fff001fee08 = v13682;

    // 0x140aa85c2: lea eax, [rax + r12*2]
    *(bytes<0>*)<sym> = t792;

    // 0x140aa85cc: mov dword ptr [rbp - 0x134], eax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x140aa85d7: and esi, edx
    *(bytes<0>*)<sym> = t571;

    // 0x140aa85d9: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = t793;
    *(uint8_t*)0x7fff001fed32 = t794;
    *(uint8_t*)0x7fff001fed31 = t795;
    *(uint32_t*)0x7fff001fed30 = v13720;

    // 0x140aa85e2: mov dword ptr [rbp - 0x10], r10d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x140aa85e9: and esi, edx
    *(bytes<0>*)<sym> = t571;

    // 0x140aa85eb: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t796;
    *(uint8_t*)0x7fff001feca6 = t797;
    *(uint8_t*)0x7fff001feca5 = t798;
    *(uint8_t*)0x7fff001feca4 = t799;
    *(uint8_t*)0x7fff001feca3 = t800;
    *(uint8_t*)0x7fff001feca2 = t801;
    *(uint8_t*)0x7fff001feca1 = t802;
    *(uint64_t*)0x7fff001feca0 = v13753;

    // 0x140aa85f6: and esi, edx
    *(bytes<0>*)<sym> = t782;

    // 0x140aa85f8: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t803;
    *(uint8_t*)0x7fff001fedc6 = t804;
    *(uint8_t*)0x7fff001fedc5 = t805;
    *(uint8_t*)0x7fff001fedc4 = t806;
    *(uint8_t*)0x7fff001fedc3 = t807;
    *(uint8_t*)0x7fff001fedc2 = t808;
    *(uint8_t*)0x7fff001fedc1 = t809;
    *(uint64_t*)0x7fff001fedc0 = v13782;

    // 0x140aa8604: cmp cx, word ptr [rbp - 0x148]
    *(bytes<0>*)<sym> = t810;

    // 0x140aa860e: mov eax, edx
    *(bytes<0>*)<sym> = t811;

    // 0x140aa8610: mov dword ptr [rbp - 0xd0], edx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = t811;

    // 0x140aa8616: lea esi, [rdi + r8]
    *(bytes<0>*)<sym> = t812;

    // 0x140aa861a: mov qword ptr [rbp - 0x248], rsi
    *(uint8_t*)0x7fff001febef = t813;
    *(uint8_t*)0x7fff001febee = t814;
    *(uint8_t*)0x7fff001febed = t815;
    *(uint8_t*)0x7fff001febec = t816;
    *(uint8_t*)0x7fff001febeb = t817;
    *(uint8_t*)0x7fff001febea = t818;
    *(uint8_t*)0x7fff001febe9 = t819;
    *(uint64_t*)0x7fff001febe8 = v13830;

    // 0x140aa8621: add edi, edi
    *(bytes<0>*)<sym> = t820;

    // 0x140aa8623: and edi, 0x28c
    *(bytes<0>*)<sym> = t821;

    // 0x140aa862c: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t822;
    *(uint8_t*)0x7fff001fed46 = t823;
    *(uint8_t*)0x7fff001fed45 = t824;
    *(uint8_t*)0x7fff001fed44 = t825;
    *(uint8_t*)0x7fff001fed43 = t826;
    *(uint8_t*)0x7fff001fed42 = t827;
    *(uint8_t*)0x7fff001fed41 = t828;
    *(uint64_t*)0x7fff001fed40 = v13853;

    // 0x140aa8638: add edx, esi
    *(bytes<0>*)<sym> = t829;

    // 0x140aa8641: and edi, esi
    *(bytes<0>*)<sym> = t830;

    // 0x140aa8643: mov dword ptr [rbp - 0x38], edi
    *(uint8_t*)0x7fff001fedfb = t831;
    *(uint8_t*)0x7fff001fedfa = t832;
    *(uint8_t*)0x7fff001fedf9 = t833;
    *(uint32_t*)0x7fff001fedf8 = v13888;

    // 0x140aa8646: sub edx, eax
    *(bytes<0>*)<sym> = t834;

    // 0x140aa8648: sub edx, r8d
    *(bytes<0>*)<sym> = t835;

    // 0x140aa864b: and esi, edx
    *(bytes<0>*)<sym> = t836;

    // 0x140aa864d: mov dword ptr [rbp - 0x98], esi
    *(uint8_t*)0x7fff001fed9b = t837;
    *(uint8_t*)0x7fff001fed9a = t838;
    *(uint8_t*)0x7fff001fed99 = t839;
    *(uint32_t*)0x7fff001fed98 = v13921;

    // 0x140aa8653: shl edx, 0xb
    *(bytes<0>*)<sym> = t840;

    // 0x140aa8656: or edx, ecx
    *(bytes<0>*)<sym> = t841;

    // 0x140aa8658: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t842;
    *(uint8_t*)0x7fff001fecee = t843;
    *(uint8_t*)0x7fff001feced = t844;
    *(uint8_t*)0x7fff001fecec = t845;
    *(uint8_t*)0x7fff001feceb = t846;
    *(uint8_t*)0x7fff001fecea = t847;
    *(uint8_t*)0x7fff001fece9 = t848;
    *(uint64_t*)0x7fff001fece8 = v13945;

    // 0x140aa8675: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v13975;

    // 0x140aa8685: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v13998;

    // 0x140aa8691: cmp word ptr [rbp - 0x1ac], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa86a9: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa86e3: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v14118;

    // 0x140aa86f3: cmp word ptr [rbp - 0x29c], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa870d: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa871c: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v14191;

    // 0x140aa8722: test dword ptr [rbp - 0x28c], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa873e: cmp r11w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8748: mov dword ptr [rbp - 0x50], edi
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x140aa8765: test r10d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8782: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa878d: mov dword ptr [rbp - 0x60], r8d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140aa8793: cmp bx, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa879f: test dword ptr [rbp - 0x130], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa87b1: mov dword ptr [rbp - 0x40], ebx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x140aa87e9: cmp word ptr [rbp - 0xc4], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8800: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8812: mov dword ptr [rbp - 0xa0], ebx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140aa8821: cmp r15w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa882b: test dword ptr [rbp - 0x1e0], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8860: mov dword ptr [rbp - 0x80], r12d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140aa887b: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140aa8886: cmp word ptr [rbp - 0x294], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa889d: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa88b1: mov dword ptr [rbp - 0x68], edi
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140aa88bd: cmp si, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa88c7: test dword ptr [rbp - 0x12c], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8936: cmp word ptr [rbp - 0x2b0], cx
    *(bytes<0>*)<sym> = t849;

    // 0x140aa8940: mov ecx, dword ptr [rbp - 0x188]
    *(bytes<0>*)<sym> = t780;

    // 0x140aa894a: add r15d, ecx
    *(bytes<0>*)<sym> = t850;

    // 0x140aa894f: test r15d, 0x7ff
    *(bytes<0>*)<sym> = t851;

    // 0x140aa8959: and edx, ecx
    *(bytes<0>*)<sym> = t852;

    // 0x140aa895b: or edx, eax
    *(bytes<0>*)<sym> = t853;

    // 0x140aa8965: cmp word ptr [rbp - 0x190], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8972: test dword ptr [rbp - 0x10], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa89d0: cmp word ptr [rbp - 0x70], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa89ee: test r9d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa8a42: add r8d, edx
    *(bytes<0>*)<sym> = t854;

    // 0x140aa8a50: test dword ptr [rbp - 0x248], 0x7ff
    *(bytes<0>*)<sym> = t855;

    // 0x140aa8a5d: and ecx, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t856;

    // 0x140aa8a6a: cmp dword ptr [rbp - 0x38], edx
    *(bytes<0>*)<sym> = t857;

    // 0x140aa8a70: or eax, ecx
    *(bytes<0>*)<sym> = t858;

    // 0x140aa8aaa: shr edx, 0xa
    *(bytes<0>*)<sym> = t859;

    // 0x140aa8aad: lea ecx, [rdx + rcx*2]
    *(bytes<0>*)<sym> = t860;

    // 0x140aa8abd: shr ecx, 0xa
    *(bytes<0>*)<sym> = t861;

    // 0x140aa8ac0: lea ecx, [rcx + r8*2]
    *(bytes<0>*)<sym> = t862;

    // 0x140aa8ac4: and ecx, 0x273
    *(bytes<0>*)<sym> = t863;

    // 0x140aa8ad1: mov edi, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t811;

    // 0x140aa8ad7: or edx, edi
    *(bytes<0>*)<sym> = t864;

    // 0x140aa8ad9: neg edx
    *(bytes<0>*)<sym> = t865;

    // 0x140aa8ae0: test esi, 0x7ff
    *(bytes<0>*)<sym> = t866;

    // 0x140aa8ae9: and edx, edi
    *(bytes<0>*)<sym> = t867;

    // 0x140aa8af3: cmp di, word ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t868;

    // 0x140aa8b0c: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v15678;

    // 0x140aa8b25: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v15695;

    // 0x140aa8b41: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v15712;

    // 0x140aa8b5a: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v15729;

    // 0x140aa8b77: or esi, edx
    *(bytes<0>*)<sym> = t869;

    // 0x140aa8b79: add esi, ecx
    *(bytes<0>*)<sym> = t870;

    // 0x140aa8b7b: add r8d, eax
    *(bytes<0>*)<sym> = t871;

    // 0x140aa8b7e: sub r8d, esi
    *(bytes<0>*)<sym> = t872;

    // 0x140aa8b8d: and ecx, eax
    *(bytes<0>*)<sym> = t873;

    // 0x140aa8b8f: shl r8d, 0x16
    *(bytes<0>*)<sym> = t874;

    // 0x140aa8b93: lea eax, [r8 + rcx]
    *(bytes<0>*)<sym> = t875;

    // 0x140aa8b97: add eax, 0x4e400000
    *(bytes<0>*)<sym> = t876;

    // 0x140aa8ba3: mov dword ptr [rcx + rdi], eax
    *(uint8_t*)0x7fff001fed0b = t877;
    *(uint8_t*)0x7fff001fed0a = t878;
    *(uint8_t*)0x7fff001fed09 = t879;
    *(uint32_t*)0x7fff001fed08 = v15808;

    // 0x140aa8bad: add eax, 8
    *(bytes<0>*)<sym> = t880;

    // 0x140aa8bb5: and eax, ecx
    *(bytes<0>*)<sym> = t881;

    // 0x140aa8bb9: cmp eax, 8
    *(bytes<0>*)<sym> = t882;

    // 0x140aa8bc6: add esi, ecx
    *(bytes<0>*)<sym> = t883;

    // 0x140aa8bd4: test esi, 0xffffff
    *(bytes<0>*)<sym> = t884;

    // 0x140aa8bdd: and eax, ecx
    *(bytes<0>*)<sym> = t885;

    // 0x140aa8bdf: add eax, dword ptr [rbp - 0x328]
    *(bytes<0>*)<sym> = t886;

    // 0x140aa8c3e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v16002;

    // 0x140aa8cba: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0xcd;
    *(uint8_t*)0x7fff001fed4e = 0x9a;
    *(uint8_t*)0x7fff001fed4d = 0x84;
    *(uint8_t*)0x7fff001fed4c = 0xd7;
    *(uint8_t*)0x7fff001fed4b = 0x45;
    *(uint8_t*)0x7fff001fed4a = 0x56;
    *(uint8_t*)0x7fff001fed49 = 0x52;
    *(uint64_t*)0x7fff001fed48 = v16133;

    // 0x140aa8d58: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0x7f;
    *(uint8_t*)0x7fff001fee15 = 0x9d;
    *(uint8_t*)0x7fff001fee14 = 0x23;
    *(uint64_t*)0x7fff001fee10 = v16306;

    // 0x140aa8d76: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16346;

    // 0x140aa8db0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16405;

    // 0x140aa8dea: mov dword ptr [rax + rcx], r12d
    *(uint8_t*)0x7fff001fed0b = 0xdf;
    *(uint8_t*)0x7fff001fed0a = 0x2e;
    *(uint8_t*)0x7fff001fed09 = 0x76;
    *(uint32_t*)0x7fff001fed08 = 0xdf2e7676;

    // 0x140aa8e08: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xf3;
    *(uint8_t*)0x7fff001fed86 = 0x16;
    *(uint8_t*)0x7fff001fed85 = 0xd7;
    *(uint8_t*)0x7fff001fed84 = 0xfb;
    *(uint8_t*)0x7fff001fed83 = 0xea;
    *(uint8_t*)0x7fff001fed82 = 0x78;
    *(uint8_t*)0x7fff001fed81 = 0x79;
    *(uint64_t*)0x7fff001fed80 = v16509;

    // 0x140aa8e1f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16533;

    // 0x140aa8e4f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x5d;
    *(uint8_t*)0x7fff001fedd6 = 0x4f;
    *(uint8_t*)0x7fff001fedd5 = 0x67;
    *(uint8_t*)0x7fff001fedd4 = 0x67;
    *(uint8_t*)0x7fff001fedd3 = 0x96;
    *(uint8_t*)0x7fff001fedd2 = 0xe7;
    *(uint8_t*)0x7fff001fedd1 = 0x3a;
    *(uint64_t*)0x7fff001fedd0 = v16602;

    // 0x140aa8ee2: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x89;
    *(uint8_t*)0x7fff001fede6 = 0x98;
    *(uint8_t*)0x7fff001fede5 = 0x21;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x69;
    *(uint8_t*)0x7fff001fede2 = 0x72;
    *(uint8_t*)0x7fff001fede1 = 0x4a;
    *(uint64_t*)0x7fff001fede0 = v16773;

    // 0x140aa8f25: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xf5;
    *(uint8_t*)0x7fff001fedc6 = 0xe4;
    *(uint8_t*)0x7fff001fedc5 = 0xe9;
    *(uint8_t*)0x7fff001fedc4 = 0x87;
    *(uint8_t*)0x7fff001fedc3 = 0xdf;
    *(uint8_t*)0x7fff001fedc2 = 0x18;
    *(uint8_t*)0x7fff001fedc1 = 0x9b;
    *(uint64_t*)0x7fff001fedc0 = v16853;

    // 0x140aa8f68: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0xe5;
    *(uint8_t*)0x7fff001fedfe = 0xe2;
    *(uint8_t*)0x7fff001fedfd = 0xe7;
    *(uint8_t*)0x7fff001fedfc = 0x5;
    *(uint8_t*)0x7fff001fedfb = 0x12;
    *(uint8_t*)0x7fff001fedfa = 0x95;
    *(uint8_t*)0x7fff001fedf9 = 0x62;
    *(uint64_t*)0x7fff001fedf8 = v16933;

    // 0x140aa8f8b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16976;

    // 0x140aa8fe0: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x36;
    *(uint8_t*)0x7fff001fecde = 0xfe;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x61;
    *(uint8_t*)0x7fff001fecdb = 0xd4;
    *(uint8_t*)0x7fff001fecda = 0x14;
    *(uint8_t*)0x7fff001fecd9 = 0x7f;
    *(uint64_t*)0x7fff001fecd8 = v17083;

    // 0x140aa9114: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v17432;

    // 0x140aa915e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xf4;
    *(uint8_t*)0x7fff001fece6 = 0xe1;
    *(uint8_t*)0x7fff001fece5 = 0xdf;
    *(uint8_t*)0x7fff001fece4 = 0x14;
    *(uint8_t*)0x7fff001fece3 = 0xdc;
    *(uint8_t*)0x7fff001fece2 = 0xaa;
    *(uint8_t*)0x7fff001fece1 = 0x22;
    *(uint64_t*)0x7fff001fece0 = v17518;

    // 0x140aa919f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xcf;
    *(uint8_t*)0x7fff001fee1e = 0x43;
    *(uint8_t*)0x7fff001fee1d = 0x12;
    *(uint8_t*)0x7fff001fee1c = 0xa9;
    *(uint8_t*)0x7fff001fee1b = 0x79;
    *(uint8_t*)0x7fff001fee1a = 0x8e;
    *(uint8_t*)0x7fff001fee19 = 0x68;
    *(uint64_t*)0x7fff001fee18 = v17610;

    // 0x140aa924a: mov qword ptr [rbp - 0x260], r9
    *(uint8_t*)0x7fff001febd7 = t887;
    *(uint8_t*)0x7fff001febd6 = t888;
    *(uint8_t*)0x7fff001febd5 = t889;
    *(uint8_t*)0x7fff001febd4 = t890;
    *(uint8_t*)0x7fff001febd3 = t891;
    *(uint8_t*)0x7fff001febd2 = t892;
    *(uint8_t*)0x7fff001febd1 = t893;
    *(uint64_t*)0x7fff001febd0 = v17779;

    // 0x140aa9260: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v17762;

    // 0x140aa926a: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v17677;

    // 0x140aa9274: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17065;

    // 0x140aa929b: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t894;
    *(uint8_t*)0x7fff001fec66 = t895;
    *(uint8_t*)0x7fff001fec65 = t896;
    *(uint8_t*)0x7fff001fec64 = t897;
    *(uint8_t*)0x7fff001fec63 = t898;
    *(uint8_t*)0x7fff001fec62 = t899;
    *(uint8_t*)0x7fff001fec61 = t900;
    *(uint64_t*)0x7fff001fec60 = v17881;

    // 0x140aa92c0: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v17924;

    // 0x140aa92dd: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v17980;

    // 0x140aa92eb: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v18002;

    // 0x140aa9329: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t901;
    *(uint8_t*)0x7fff001fed16 = t902;
    *(uint8_t*)0x7fff001fed15 = t903;
    *(uint8_t*)0x7fff001fed14 = t904;
    *(uint8_t*)0x7fff001fed13 = t905;
    *(uint8_t*)0x7fff001fed12 = t906;
    *(uint8_t*)0x7fff001fed11 = t907;
    *(uint64_t*)0x7fff001fed10 = v18083;

    // 0x140aa9387: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17673;

    // 0x140aa939b: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17735;

    // 0x140aa93c9: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = t908;
    *(uint8_t*)0x7fff001fec8e = t909;
    *(uint8_t*)0x7fff001fec8d = t910;
    *(uint8_t*)0x7fff001fec8c = t911;
    *(uint8_t*)0x7fff001fec8b = t912;
    *(uint8_t*)0x7fff001fec8a = t913;
    *(uint8_t*)0x7fff001fec89 = t914;
    *(uint64_t*)0x7fff001fec88 = v18267;

    // 0x140aa9426: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t915;
    *(uint8_t*)0x7fff001fedde = t916;
    *(uint8_t*)0x7fff001feddd = t917;
    *(uint8_t*)0x7fff001feddc = t918;
    *(uint8_t*)0x7fff001feddb = t919;
    *(uint8_t*)0x7fff001fedda = t920;
    *(uint8_t*)0x7fff001fedd9 = t921;
    *(uint64_t*)0x7fff001fedd8 = v18370;

    // 0x140aa94bd: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v18520;

    // 0x140aa94dc: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v18555;

    // 0x140aa9517: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v18598;

    // 0x140aa9544: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v18652;

    // 0x140aa958b: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v18751;

    // 0x140aa9595: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa95a1: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18788;

    // 0x140aa95b5: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa95be: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v18835;

    // 0x140aa95ce: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x670f57;

    // 0x140aa95e3: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa95fd: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0xb3;

    // 0x140aa9609: cmp dword ptr [rbp - 0x168], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa9615: cmp dword ptr [rbp - 0x160], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa9626: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa962f: cmp dword ptr [rbp - 0x1d8], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa964b: cmp dword ptr [rbp - 0x20], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140aa9657: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xb3;

    // 0x140aa9664: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0xcf;
    *(uint8_t*)0x7fff001fee46 = 0x43;
    *(uint8_t*)0x7fff001fee45 = 0x12;
    *(uint8_t*)0x7fff001fee44 = 0xa9;
    *(uint8_t*)0x7fff001fee43 = 0x79;
    *(uint8_t*)0x7fff001fee42 = 0x8e;
    *(uint8_t*)0x7fff001fee41 = 0x68;
    *(uint64_t*)0x7fff001fee40 = v19128;

    // 0x140aa966f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t922;
    *(uint8_t*)0x7fff001fee4e = t923;
    *(uint8_t*)0x7fff001fee4d = t924;
    *(uint8_t*)0x7fff001fee4c = t925;
    *(uint8_t*)0x7fff001fee4b = t926;
    *(uint8_t*)0x7fff001fee4a = t927;
    *(uint8_t*)0x7fff001fee49 = t928;
    *(uint64_t*)0x7fff001fee48 = v19141;

    // 0x140aa967b: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t929;
    *(uint8_t*)0x7fff001fee76 = t930;
    *(uint8_t*)0x7fff001fee75 = t931;
    *(uint8_t*)0x7fff001fee74 = t932;
    *(uint8_t*)0x7fff001fee73 = t933;
    *(uint8_t*)0x7fff001fee72 = t934;
    *(uint8_t*)0x7fff001fee71 = t935;
    *(uint64_t*)0x7fff001fee70 = v19154;

    // 0x140aa9687: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v19167;

    // 0x140aa9693: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t936;
    *(uint8_t*)0x7fff001fee96 = t937;
    *(uint8_t*)0x7fff001fee95 = t938;
    *(uint8_t*)0x7fff001fee94 = t939;
    *(uint8_t*)0x7fff001fee93 = t940;
    *(uint8_t*)0x7fff001fee92 = t941;
    *(uint8_t*)0x7fff001fee91 = t942;
    *(uint64_t*)0x7fff001fee90 = v19180;

    // 0x140aa969f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t943;
    *(uint8_t*)0x7fff001feece = t944;
    *(uint8_t*)0x7fff001feecd = t945;
    *(uint8_t*)0x7fff001feecc = t946;
    *(uint8_t*)0x7fff001feecb = t947;
    *(uint8_t*)0x7fff001feeca = t948;
    *(uint8_t*)0x7fff001feec9 = t949;
    *(uint64_t*)0x7fff001feec8 = v19193;

    // 0x140aa96ab: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t950;
    *(uint8_t*)0x7fff001fef2e = t951;
    *(uint8_t*)0x7fff001fef2d = t952;
    *(uint8_t*)0x7fff001fef2c = t953;
    *(uint8_t*)0x7fff001fef2b = t954;
    *(uint8_t*)0x7fff001fef2a = t955;
    *(uint8_t*)0x7fff001fef29 = t956;
    *(uint64_t*)0x7fff001fef28 = v19206;

    // 0x140aa96b3: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18494;

    // 0x140aa96c2: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v19230;

    // 0x140aa96d1: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v19243;

    // 0x140aa9771: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v19427;

    // 0x140aa9795: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v19462;

    // 0x140aa97ec: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t957;
    *(uint8_t*)0x7fff001fef9e = t958;
    *(uint8_t*)0x7fff001fef9d = t959;
    *(uint8_t*)0x7fff001fef9c = t960;
    *(uint8_t*)0x7fff001fef9b = t961;
    *(uint8_t*)0x7fff001fef9a = t962;
    *(uint8_t*)0x7fff001fef99 = t963;
    *(uint64_t*)0x7fff001fef98 = v19537;

    // 0x140aa9923: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t964;
    *(uint8_t*)0x7fff001fefb6 = t965;
    *(uint8_t*)0x7fff001fefb5 = t966;
    *(uint8_t*)0x7fff001fefb4 = t967;
    *(uint8_t*)0x7fff001fefb3 = t968;
    *(uint8_t*)0x7fff001fefb2 = t969;
    *(uint8_t*)0x7fff001fefb1 = t970;
    *(uint64_t*)0x7fff001fefb0 = v19870;

    // 0x140aa99fb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v20097;

    // 0x140aa9a21: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v20127;

    // 0x140aa9a59: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x48;
    *(uint8_t*)0x7fff001fefe9 = 0x76;
    *(uint64_t*)0x7fff001fefe8 = v20182;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v20363;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff417 = 0x0;
    *(uint8_t*)0x7fff001ff416 = 0x0;
    *(uint8_t*)0x7fff001ff415 = 0x0;
    *(uint8_t*)0x7fff001ff414 = 0x0;
    *(uint8_t*)0x7fff001ff413 = 0x0;
    *(uint8_t*)0x7fff001ff412 = 0x0;
    *(uint8_t*)0x7fff001ff411 = 0x0;
    *(uint8_t*)0x7fff001ff410 = 0x0;
    *(uint8_t*)0x7fff001ff40f = 0x0;
    *(uint8_t*)0x7fff001ff40e = 0x0;
    *(uint8_t*)0x7fff001ff40d = 0x0;
    *(uint8_t*)0x7fff001ff40c = 0x0;
    *(uint8_t*)0x7fff001ff40b = 0x0;
    *(uint8_t*)0x7fff001ff40a = 0x0;
    *(uint8_t*)0x7fff001ff409 = 0x0;
    *(uint128_t*)0x7fff001ff408 = 0x0;
    *(uint8_t*)0x7fff001ff407 = 0x0;
    *(uint8_t*)0x7fff001ff406 = 0x0;
    *(uint8_t*)0x7fff001ff405 = 0x0;
    *(uint8_t*)0x7fff001ff404 = 0x0;
    *(uint8_t*)0x7fff001ff403 = 0x0;
    *(uint8_t*)0x7fff001ff402 = 0x0;
    *(uint8_t*)0x7fff001ff401 = 0x0;
    *(uint8_t*)0x7fff001ff400 = 0x0;
    *(uint8_t*)0x7fff001ff3ff = 0x0;
    *(uint8_t*)0x7fff001ff3fe = 0x0;
    *(uint8_t*)0x7fff001ff3fd = 0x0;
    *(uint8_t*)0x7fff001ff3fc = 0x0;
    *(uint8_t*)0x7fff001ff3fb = 0x0;
    *(uint8_t*)0x7fff001ff3fa = 0x0;
    *(uint8_t*)0x7fff001ff3f9 = 0x0;
    *(uint128_t*)0x7fff001ff3f8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t971;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff3f7 = v2644;
    *(uint8_t*)0x7fff001ff3f6 = v2645;
    *(uint8_t*)0x7fff001ff3f5 = v2646;
    *(uint8_t*)0x7fff001ff3f4 = v2647;
    *(uint8_t*)0x7fff001ff3f3 = v2648;
    *(uint8_t*)0x7fff001ff3f2 = v2649;
    *(uint8_t*)0x7fff001ff3f1 = v2650;
    *(uint8_t*)0x7fff001ff3f0 = v2651;
    *(uint8_t*)0x7fff001ff3ef = v19879;
    *(uint8_t*)0x7fff001ff3ee = v19880;
    *(uint8_t*)0x7fff001ff3ed = v19881;
    *(uint8_t*)0x7fff001ff3ec = v19882;
    *(uint8_t*)0x7fff001ff3eb = v19883;
    *(uint8_t*)0x7fff001ff3ea = v19884;
    *(uint8_t*)0x7fff001ff3e9 = v19885;
    *(uint128_t*)0x7fff001ff3e8 = v20449;
    *(uint8_t*)0x7fff001ff3e7 = 0x0;
    *(uint8_t*)0x7fff001ff3e6 = 0x0;
    *(uint8_t*)0x7fff001ff3e5 = 0x0;
    *(uint8_t*)0x7fff001ff3e4 = 0x0;
    *(uint8_t*)0x7fff001ff3e3 = 0x0;
    *(uint8_t*)0x7fff001ff3e2 = 0x0;
    *(uint8_t*)0x7fff001ff3e1 = 0x0;
    *(uint8_t*)0x7fff001ff3e0 = 0x0;
    *(uint8_t*)0x7fff001ff3df = 0x0;
    *(uint8_t*)0x7fff001ff3de = 0x0;
    *(uint8_t*)0x7fff001ff3dd = 0x0;
    *(uint8_t*)0x7fff001ff3dc = 0x0;
    *(uint8_t*)0x7fff001ff3db = 0x0;
    *(uint8_t*)0x7fff001ff3da = 0x0;
    *(uint8_t*)0x7fff001ff3d9 = 0x0;
    *(uint128_t*)0x7fff001ff3d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t972;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff3d7 = v19546;
    *(uint8_t*)0x7fff001ff3d6 = v19547;
    *(uint8_t*)0x7fff001ff3d5 = v19548;
    *(uint8_t*)0x7fff001ff3d4 = v19549;
    *(uint8_t*)0x7fff001ff3d3 = v19550;
    *(uint8_t*)0x7fff001ff3d2 = v19551;
    *(uint8_t*)0x7fff001ff3d1 = v19552;
    *(uint8_t*)0x7fff001ff3d0 = v19553;
    *(uint8_t*)0x7fff001ff3cf = v19471;
    *(uint8_t*)0x7fff001ff3ce = v19472;
    *(uint8_t*)0x7fff001ff3cd = v19473;
    *(uint8_t*)0x7fff001ff3cc = v19474;
    *(uint8_t*)0x7fff001ff3cb = v19475;
    *(uint8_t*)0x7fff001ff3ca = v19476;
    *(uint8_t*)0x7fff001ff3c9 = v19477;
    *(uint128_t*)0x7fff001ff3c8 = v20510;
    *(uint8_t*)0x7fff001ff3c7 = 0x0;
    *(uint8_t*)0x7fff001ff3c6 = 0x0;
    *(uint8_t*)0x7fff001ff3c5 = 0x0;
    *(uint8_t*)0x7fff001ff3c4 = 0x0;
    *(uint8_t*)0x7fff001ff3c3 = 0x0;
    *(uint8_t*)0x7fff001ff3c2 = 0x0;
    *(uint8_t*)0x7fff001ff3c1 = 0x0;
    *(uint8_t*)0x7fff001ff3c0 = 0x0;
    *(uint8_t*)0x7fff001ff3bf = 0x0;
    *(uint8_t*)0x7fff001ff3be = 0x0;
    *(uint8_t*)0x7fff001ff3bd = 0x0;
    *(uint8_t*)0x7fff001ff3bc = 0x0;
    *(uint8_t*)0x7fff001ff3bb = 0x0;
    *(uint8_t*)0x7fff001ff3ba = 0x0;
    *(uint8_t*)0x7fff001ff3b9 = 0x0;
    *(uint128_t*)0x7fff001ff3b8 = 0x0;
    *(uint8_t*)0x7fff001ff3b7 = 0x0;
    *(uint8_t*)0x7fff001ff3b6 = 0x0;
    *(uint8_t*)0x7fff001ff3b5 = 0x0;
    *(uint8_t*)0x7fff001ff3b4 = 0x0;
    *(uint8_t*)0x7fff001ff3b3 = 0x0;
    *(uint8_t*)0x7fff001ff3b2 = 0x0;
    *(uint8_t*)0x7fff001ff3b1 = 0x0;
    *(uint8_t*)0x7fff001ff3b0 = 0x0;
    *(uint8_t*)0x7fff001ff3af = 0x0;
    *(uint8_t*)0x7fff001ff3ae = 0x0;
    *(uint8_t*)0x7fff001ff3ad = 0x0;
    *(uint8_t*)0x7fff001ff3ac = 0x0;
    *(uint8_t*)0x7fff001ff3ab = 0x0;
    *(uint8_t*)0x7fff001ff3aa = 0x0;
    *(uint8_t*)0x7fff001ff3a9 = 0x0;
    *(uint128_t*)0x7fff001ff3a8 = 0x0;
    *(uint8_t*)0x7fff001ff3a7 = 0x0;
    *(uint8_t*)0x7fff001ff3a6 = 0x0;
    *(uint8_t*)0x7fff001ff3a5 = 0x0;
    *(uint8_t*)0x7fff001ff3a4 = 0x0;
    *(uint8_t*)0x7fff001ff3a3 = 0x0;
    *(uint8_t*)0x7fff001ff3a2 = 0x0;
    *(uint8_t*)0x7fff001ff3a1 = 0x0;
    *(uint8_t*)0x7fff001ff3a0 = 0x0;
    *(uint8_t*)0x7fff001ff39f = 0x0;
    *(uint8_t*)0x7fff001ff39e = 0x0;
    *(uint8_t*)0x7fff001ff39d = 0x0;
    *(uint8_t*)0x7fff001ff39c = 0x0;
    *(uint8_t*)0x7fff001ff39b = 0x0;
    *(uint8_t*)0x7fff001ff39a = 0x0;
    *(uint8_t*)0x7fff001ff399 = 0x0;
    *(uint128_t*)0x7fff001ff398 = 0x0;
    *(uint8_t*)0x7fff001ff397 = 0x0;
    *(uint8_t*)0x7fff001ff396 = 0x0;
    *(uint8_t*)0x7fff001ff395 = 0x0;
    *(uint8_t*)0x7fff001ff394 = 0x0;
    *(uint8_t*)0x7fff001ff393 = 0x0;
    *(uint8_t*)0x7fff001ff392 = 0x0;
    *(uint8_t*)0x7fff001ff391 = 0x0;
    *(uint8_t*)0x7fff001ff390 = 0x0;
    *(uint8_t*)0x7fff001ff38f = 0x0;
    *(uint8_t*)0x7fff001ff38e = 0x0;
    *(uint8_t*)0x7fff001ff38d = 0x0;
    *(uint8_t*)0x7fff001ff38c = 0x0;
    *(uint8_t*)0x7fff001ff38b = 0x0;
    *(uint8_t*)0x7fff001ff38a = 0x0;
    *(uint8_t*)0x7fff001ff389 = 0x0;
    *(uint128_t*)0x7fff001ff388 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t973;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff387 = v2494;
    *(uint8_t*)0x7fff001ff386 = v2495;
    *(uint8_t*)0x7fff001ff385 = v2496;
    *(uint8_t*)0x7fff001ff384 = v2497;
    *(uint8_t*)0x7fff001ff383 = v2498;
    *(uint8_t*)0x7fff001ff382 = v2499;
    *(uint8_t*)0x7fff001ff381 = v2500;
    *(uint8_t*)0x7fff001ff380 = v2501;
    *(uint8_t*)0x7fff001ff37f = v2483;
    *(uint8_t*)0x7fff001ff37e = v2484;
    *(uint8_t*)0x7fff001ff37d = v2485;
    *(uint8_t*)0x7fff001ff37c = v2486;
    *(uint8_t*)0x7fff001ff37b = v2487;
    *(uint8_t*)0x7fff001ff37a = v2488;
    *(uint8_t*)0x7fff001ff379 = v2489;
    *(uint128_t*)0x7fff001ff378 = v20661;
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x0;
    *(uint8_t*)0x7fff001ff373 = 0x0;
    *(uint8_t*)0x7fff001ff372 = 0x0;
    *(uint8_t*)0x7fff001ff371 = 0x0;
    *(uint8_t*)0x7fff001ff370 = 0x0;
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint128_t*)0x7fff001ff368 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t974;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff367 = v19209;
    *(uint8_t*)0x7fff001ff366 = v19210;
    *(uint8_t*)0x7fff001ff365 = v19211;
    *(uint8_t*)0x7fff001ff364 = v19212;
    *(uint8_t*)0x7fff001ff363 = v19213;
    *(uint8_t*)0x7fff001ff362 = v19214;
    *(uint8_t*)0x7fff001ff361 = v19215;
    *(uint8_t*)0x7fff001ff360 = v19216;
    *(uint8_t*)0x7fff001ff35f = v2431;
    *(uint8_t*)0x7fff001ff35e = v2432;
    *(uint8_t*)0x7fff001ff35d = v2433;
    *(uint8_t*)0x7fff001ff35c = v2434;
    *(uint8_t*)0x7fff001ff35b = v2435;
    *(uint8_t*)0x7fff001ff35a = v2436;
    *(uint8_t*)0x7fff001ff359 = v2437;
    *(uint128_t*)0x7fff001ff358 = v20722;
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
    *(uint8_t*)0x7fff001ff347 = 0x0;
    *(uint8_t*)0x7fff001ff346 = 0x0;
    *(uint8_t*)0x7fff001ff345 = 0x0;
    *(uint8_t*)0x7fff001ff344 = 0x0;
    *(uint8_t*)0x7fff001ff343 = 0x0;
    *(uint8_t*)0x7fff001ff342 = 0x0;
    *(uint8_t*)0x7fff001ff341 = 0x0;
    *(uint8_t*)0x7fff001ff340 = 0x0;
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x1;
    *(uint8_t*)0x7fff001ff33b = 0x40;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x3d;
    *(uint128_t*)0x7fff001ff338 = 0x140003dc3;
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
    *(uint8_t*)0x7fff001ff325 = 0x7f;
    *(uint8_t*)0x7fff001ff324 = 0xff;
    *(uint8_t*)0x7fff001ff323 = 0x0;
    *(uint8_t*)0x7fff001ff322 = 0x1f;
    *(uint8_t*)0x7fff001ff321 = 0xf0;
    *(uint8_t*)0x7fff001ff320 = 0x0;
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001ff308 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t975;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff307 = v19196;
    *(uint8_t*)0x7fff001ff306 = v19197;
    *(uint8_t*)0x7fff001ff305 = v19198;
    *(uint8_t*)0x7fff001ff304 = v19199;
    *(uint8_t*)0x7fff001ff303 = v19200;
    *(uint8_t*)0x7fff001ff302 = v19201;
    *(uint8_t*)0x7fff001ff301 = v19202;
    *(uint8_t*)0x7fff001ff300 = v19203;
    *(uint8_t*)0x7fff001ff2ff = v2214;
    *(uint8_t*)0x7fff001ff2fe = v2215;
    *(uint8_t*)0x7fff001ff2fd = v2216;
    *(uint8_t*)0x7fff001ff2fc = v2217;
    *(uint8_t*)0x7fff001ff2fb = v2218;
    *(uint8_t*)0x7fff001ff2fa = v2219;
    *(uint8_t*)0x7fff001ff2f9 = v2220;
    *(uint128_t*)0x7fff001ff2f8 = v20903;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t976;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2d7 = v2184;
    *(uint8_t*)0x7fff001ff2d6 = v2185;
    *(uint8_t*)0x7fff001ff2d5 = v2186;
    *(uint8_t*)0x7fff001ff2d4 = v2187;
    *(uint8_t*)0x7fff001ff2d3 = v2188;
    *(uint8_t*)0x7fff001ff2d2 = v2189;
    *(uint8_t*)0x7fff001ff2d1 = v2190;
    *(uint8_t*)0x7fff001ff2d0 = v2191;
    *(uint8_t*)0x7fff001ff2cf = v19183;
    *(uint8_t*)0x7fff001ff2ce = v19184;
    *(uint8_t*)0x7fff001ff2cd = v19185;
    *(uint8_t*)0x7fff001ff2cc = v19186;
    *(uint8_t*)0x7fff001ff2cb = v19187;
    *(uint8_t*)0x7fff001ff2ca = v19188;
    *(uint8_t*)0x7fff001ff2c9 = v19189;
    *(uint128_t*)0x7fff001ff2c8 = v20994;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t977;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2b7 = v2143;
    *(uint8_t*)0x7fff001ff2b6 = v2144;
    *(uint8_t*)0x7fff001ff2b5 = v2145;
    *(uint8_t*)0x7fff001ff2b4 = v2146;
    *(uint8_t*)0x7fff001ff2b3 = v2147;
    *(uint8_t*)0x7fff001ff2b2 = v2148;
    *(uint8_t*)0x7fff001ff2b1 = v2149;
    *(uint8_t*)0x7fff001ff2b0 = v2150;
    *(uint8_t*)0x7fff001ff2af = v19157;
    *(uint8_t*)0x7fff001ff2ae = v19158;
    *(uint8_t*)0x7fff001ff2ad = v19159;
    *(uint8_t*)0x7fff001ff2ac = v19160;
    *(uint8_t*)0x7fff001ff2ab = v19161;
    *(uint8_t*)0x7fff001ff2aa = v19162;
    *(uint8_t*)0x7fff001ff2a9 = v19163;
    *(uint128_t*)0x7fff001ff2a8 = v21055;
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
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t978;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff287 = v19144;
    *(uint8_t*)0x7fff001ff286 = v19145;
    *(uint8_t*)0x7fff001ff285 = v19146;
    *(uint8_t*)0x7fff001ff284 = v19147;
    *(uint8_t*)0x7fff001ff283 = v19148;
    *(uint8_t*)0x7fff001ff282 = v19149;
    *(uint8_t*)0x7fff001ff281 = v19150;
    *(uint8_t*)0x7fff001ff280 = v19151;
    *(uint8_t*)0x7fff001ff27f = v19131;
    *(uint8_t*)0x7fff001ff27e = v19132;
    *(uint8_t*)0x7fff001ff27d = v19133;
    *(uint8_t*)0x7fff001ff27c = v19134;
    *(uint8_t*)0x7fff001ff27b = v19135;
    *(uint8_t*)0x7fff001ff27a = v19136;
    *(uint8_t*)0x7fff001ff279 = v19137;
    *(uint128_t*)0x7fff001ff278 = v21146;

    // 0x142844300: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001ff27f = 0xeb;
    *(uint8_t*)0x7fff001ff27e = 0xc8;
    *(uint8_t*)0x7fff001ff27d = 0xb3;
    *(uint8_t*)0x7fff001ff27c = 0xce;
    *(uint8_t*)0x7fff001ff27b = 0x9d;
    *(uint8_t*)0x7fff001ff27a = 0xea;
    *(uint8_t*)0x7fff001ff279 = 0xb0;
    *(uint64_t*)0x7fff001ff278 = v21201;

    // 0x142844311: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff41f = 0xb1;
    *(uint8_t*)0x7fff001ff41e = 0x9b;
    *(uint8_t*)0x7fff001ff41d = 0x18;
    *(uint8_t*)0x7fff001ff41c = 0xc;
    *(uint8_t*)0x7fff001ff41b = 0xf7;
    *(uint8_t*)0x7fff001ff41a = 0xc0;
    *(uint8_t*)0x7fff001ff419 = 0xfb;
    *(uint64_t*)0x7fff001ff418 = v21222;

    // 0x1415727f0: push rbp
    *(uint8_t*)0x7fff001ff267 = t979;
    *(uint8_t*)0x7fff001ff266 = t980;
    *(uint8_t*)0x7fff001ff265 = t981;
    *(uint8_t*)0x7fff001ff264 = t982;
    *(uint8_t*)0x7fff001ff263 = t983;
    *(uint8_t*)0x7fff001ff262 = t984;
    *(uint8_t*)0x7fff001ff261 = t985;
    *(uint64_t*)0x7fff001ff260 = v20359;

    // 0x141572808: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v21285;

    // 0x141572817: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001ff207 = 0xb1;
    *(uint8_t*)0x7fff001ff206 = 0x9b;
    *(uint8_t*)0x7fff001ff205 = 0x18;
    *(uint8_t*)0x7fff001ff204 = 0xc;
    *(uint8_t*)0x7fff001ff203 = 0xf7;
    *(uint8_t*)0x7fff001ff202 = 0xc0;
    *(uint8_t*)0x7fff001ff201 = 0xfb;
    *(uint64_t*)0x7fff001ff200 = v21298;

    // 0x141572828: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001ff147 = t986;
    *(uint8_t*)0x7fff001ff146 = t987;
    *(uint8_t*)0x7fff001ff145 = t988;
    *(uint8_t*)0x7fff001ff144 = t989;
    *(uint8_t*)0x7fff001ff143 = t990;
    *(uint8_t*)0x7fff001ff142 = t991;
    *(uint8_t*)0x7fff001ff141 = t992;
    *(uint64_t*)0x7fff001ff140 = v21313;

    // 0x14157283c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfe9e52c389e7eee;

    // 0x141572843: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x0;
    *(uint8_t*)0x7fff001ff20b = 0x0;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x0;
    *(uint64_t*)0x7fff001ff208 = v21351;

    // 0x1415728c7: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint64_t*)0x7fff001ff1c0 = v21376;

    // 0x1415728fd: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001ff1af = 0x25;
    *(uint8_t*)0x7fff001ff1ae = 0xe1;
    *(uint8_t*)0x7fff001ff1ad = 0xa3;
    *(uint8_t*)0x7fff001ff1ac = 0x90;
    *(uint8_t*)0x7fff001ff1ab = 0x8c;
    *(uint8_t*)0x7fff001ff1aa = 0x8a;
    *(uint8_t*)0x7fff001ff1a9 = 0x5e;
    *(uint64_t*)0x7fff001ff1a8 = v21463;

    // 0x141572917: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001ff157 = 0xf2;
    *(uint8_t*)0x7fff001ff156 = 0xdb;
    *(uint8_t*)0x7fff001ff155 = 0xfd;
    *(uint8_t*)0x7fff001ff154 = 0xf9;
    *(uint8_t*)0x7fff001ff153 = 0x73;
    *(uint8_t*)0x7fff001ff152 = 0x7f;
    *(uint8_t*)0x7fff001ff151 = 0x12;
    *(uint64_t*)0x7fff001ff150 = v21583;

    // 0x14157295e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001ff14f = 0x2d;
    *(uint8_t*)0x7fff001ff14e = 0xc3;
    *(uint8_t*)0x7fff001ff14d = 0x9c;
    *(uint8_t*)0x7fff001ff14c = 0x60;
    *(uint8_t*)0x7fff001ff14b = 0xf9;
    *(uint8_t*)0x7fff001ff14a = 0x4d;
    *(uint8_t*)0x7fff001ff149 = 0x37;
    *(uint64_t*)0x7fff001ff148 = v21667;

    // 0x141572970: test rdi, rdi
    *(bytes<0>*)<sym> = v21590;

    // 0x141572978: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint64_t*)0x7fff001ff1b8 = v21705;

    // 0x141572998: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x1;
    *(uint8_t*)0x7fff001ff09b = 0x40;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x3d;
    *(uint64_t*)0x7fff001ff098 = v21731;

    // 0x14157299f: lea edx, [r9 + 0xc]
    *(bytes<0>*)<sym> = t993;

    // 0x1415729a8: and edx, ecx
    *(bytes<0>*)<sym> = t994;

    // 0x1415729ad: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001ff1f7 = t995;
    *(uint8_t*)0x7fff001ff1f6 = t996;
    *(uint8_t*)0x7fff001ff1f5 = t997;
    *(uint8_t*)0x7fff001ff1f4 = t998;
    *(uint8_t*)0x7fff001ff1f3 = t999;
    *(uint8_t*)0x7fff001ff1f2 = t1000;
    *(uint8_t*)0x7fff001ff1f1 = t1001;
    *(uint64_t*)0x7fff001ff1f0 = v21283;

    // 0x1415729b5: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001ff15f = t1002;
    *(uint8_t*)0x7fff001ff15e = t1003;
    *(uint8_t*)0x7fff001ff15d = t1004;
    *(uint8_t*)0x7fff001ff15c = t1005;
    *(uint8_t*)0x7fff001ff15b = t1006;
    *(uint8_t*)0x7fff001ff15a = t1007;
    *(uint8_t*)0x7fff001ff159 = t1008;
    *(uint64_t*)0x7fff001ff158 = v21776;

    // 0x1415729be: cmp edx, 0xc
    *(bytes<0>*)<sym> = t1009;

    // 0x1415729c4: add esi, ecx
    *(bytes<0>*)<sym> = t1010;

    // 0x1415729d7: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001ff167 = t1011;
    *(uint8_t*)0x7fff001ff166 = t1012;
    *(uint8_t*)0x7fff001ff165 = t1013;
    *(uint8_t*)0x7fff001ff164 = t1014;
    *(uint8_t*)0x7fff001ff163 = t1015;
    *(uint8_t*)0x7fff001ff162 = t1016;
    *(uint8_t*)0x7fff001ff161 = t1017;
    *(uint64_t*)0x7fff001ff160 = v21838;

    // 0x1415729de: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t1018;

    // 0x1415729ec: movzx r8d, cl
    *(bytes<0>*)<sym> = t1019;
    *(bytes<0>*)<sym> = t1020;

    // 0x141572a09: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001ff0a7 = t1021;
    *(uint8_t*)0x7fff001ff0a6 = t1022;
    *(uint8_t*)0x7fff001ff0a5 = t1023;
    *(uint8_t*)0x7fff001ff0a4 = t1024;
    *(uint8_t*)0x7fff001ff0a3 = t1025;
    *(uint8_t*)0x7fff001ff0a2 = t1026;
    *(uint8_t*)0x7fff001ff0a1 = t1027;
    *(uint64_t*)0x7fff001ff0a0 = v21900;

    // 0x141572a1e: mov esi, eax
    *(bytes<0>*)<sym> = t1028;

    // 0x141572b13: mov esi, eax
    *(bytes<0>*)<sym> = t1028;

    // 0x141572b15: shr esi, 0x1e
    *(bytes<0>*)<sym> = t1029;

    // 0x141572b18: mov edi, eax
    *(bytes<0>*)<sym> = t1028;

    // 0x141572b1a: shr edi, 0x14
    *(bytes<0>*)<sym> = t1030;

    // 0x141572b1d: mov r9d, eax
    *(bytes<0>*)<sym> = t1028;

    // 0x141572b20: shr r9d, 0xa
    *(bytes<0>*)<sym> = t1031;

    // 0x141572b24: mov r8d, eax
    *(bytes<0>*)<sym> = t1028;

    // 0x141572b27: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001ff0f7 = t1032;
    *(uint8_t*)0x7fff001ff0f6 = t1033;
    *(uint8_t*)0x7fff001ff0f5 = t1034;
    *(uint8_t*)0x7fff001ff0f4 = t1035;
    *(uint8_t*)0x7fff001ff0f3 = t1036;
    *(uint8_t*)0x7fff001ff0f2 = t1037;
    *(uint8_t*)0x7fff001ff0f1 = t1038;
    *(uint64_t*)0x7fff001ff0f0 = v21915;

    // 0x141572b2e: not r8d
    *(bytes<0>*)<sym> = t1039;

    // 0x141572b3a: and r8d, r15d
    *(bytes<0>*)<sym> = t1040;

    // 0x141572b41: add r9d, r10d
    *(bytes<0>*)<sym> = t1041;

    // 0x141572b47: and r11d, r15d
    *(bytes<0>*)<sym> = t1042;

    // 0x141572b50: add r9d, r14d
    *(bytes<0>*)<sym> = t1043;

    // 0x141572b53: and r9d, r15d
    *(bytes<0>*)<sym> = t1044;

    // 0x141572b59: cmp r9d, r14d
    *(bytes<0>*)<sym> = t1045;

    // 0x141572b63: test r11d, r11d
    *(bytes<0>*)<sym> = v22285;

    // 0x141572b6a: and r9d, r10d
    *(bytes<0>*)<sym> = t1046;

    // 0x141572b6d: or r9d, r15d
    *(bytes<0>*)<sym> = t1047;

    // 0x141572b70: add r9d, edi
    *(bytes<0>*)<sym> = t1048;

    // 0x141572b7e: test r9d, 0x3ff
    *(bytes<0>*)<sym> = t1049;

    // 0x141572ba0: shr eax, 0x1f
    *(bytes<0>*)<sym> = t1050;

    // 0x141572ba3: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001ff1ff = t1051;
    *(uint8_t*)0x7fff001ff1fe = t1052;
    *(uint8_t*)0x7fff001ff1fd = t1053;
    *(uint8_t*)0x7fff001ff1fc = t1054;
    *(uint32_t*)0x7fff001ff1fc = v22440;

    // 0x141572bc2: movzx eax, bl
    *(bytes<0>*)<sym> = t1055;

    // 0x141572bc5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001ff1e7 = t1056;
    *(uint8_t*)0x7fff001ff1e6 = t1057;
    *(uint8_t*)0x7fff001ff1e5 = t1058;
    *(uint8_t*)0x7fff001ff1e4 = t1059;
    *(uint8_t*)0x7fff001ff1e3 = t1060;
    *(uint8_t*)0x7fff001ff1e2 = t1061;
    *(uint8_t*)0x7fff001ff1e1 = t1062;
    *(uint64_t*)0x7fff001ff1e0 = v22517;

    // 0x141572bda: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001ff16f = t1063;
    *(uint8_t*)0x7fff001ff16e = t1064;
    *(uint8_t*)0x7fff001ff16d = t1065;
    *(uint8_t*)0x7fff001ff16c = t1066;
    *(uint8_t*)0x7fff001ff16b = t1067;
    *(uint8_t*)0x7fff001ff16a = t1068;
    *(uint8_t*)0x7fff001ff169 = t1069;
    *(uint64_t*)0x7fff001ff168 = v22544;

    // 0x141572be8: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001ff0d7 = 0xeb;
    *(uint8_t*)0x7fff001ff0d6 = 0xc8;
    *(uint8_t*)0x7fff001ff0d5 = 0xb3;
    *(uint8_t*)0x7fff001ff0d4 = 0xce;
    *(uint8_t*)0x7fff001ff0d3 = 0x9d;
    *(uint8_t*)0x7fff001ff0d2 = 0xea;
    *(uint8_t*)0x7fff001ff0d1 = 0xb0;
    *(uint64_t*)0x7fff001ff0d0 = v22571;

    // 0x141572bf4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001ff137 = t1070;
    *(uint8_t*)0x7fff001ff136 = t1071;
    *(uint8_t*)0x7fff001ff135 = t1072;
    *(uint8_t*)0x7fff001ff134 = t1073;
    *(uint8_t*)0x7fff001ff133 = t1074;
    *(uint8_t*)0x7fff001ff132 = t1075;
    *(uint8_t*)0x7fff001ff131 = t1076;
    *(uint64_t*)0x7fff001ff130 = v22584;

    // 0x141572c03: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001ff12f = t1077;
    *(uint8_t*)0x7fff001ff12e = t1078;
    *(uint8_t*)0x7fff001ff12d = t1079;
    *(uint8_t*)0x7fff001ff12c = t1080;
    *(uint8_t*)0x7fff001ff12b = t1081;
    *(uint8_t*)0x7fff001ff12a = t1082;
    *(uint8_t*)0x7fff001ff129 = t1083;
    *(uint64_t*)0x7fff001ff128 = v22597;

    // 0x141572c12: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x7f;
    *(uint8_t*)0x7fff001ff1ec = 0xff;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x1f;
    *(uint8_t*)0x7fff001ff1e9 = 0xf0;
    *(uint64_t*)0x7fff001ff1e8 = v22610;

    // 0x141572c1e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001ff17f = t1084;
    *(uint8_t*)0x7fff001ff17e = t1085;
    *(uint8_t*)0x7fff001ff17d = t1086;
    *(uint8_t*)0x7fff001ff17c = t1087;
    *(uint8_t*)0x7fff001ff17b = t1088;
    *(uint8_t*)0x7fff001ff17a = t1089;
    *(uint8_t*)0x7fff001ff179 = t1090;
    *(uint64_t*)0x7fff001ff178 = v22623;

    // 0x141572c2d: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001ff0c7 = t1091;
    *(uint8_t*)0x7fff001ff0c6 = t1092;
    *(uint8_t*)0x7fff001ff0c5 = t1093;
    *(uint8_t*)0x7fff001ff0c4 = t1094;
    *(uint8_t*)0x7fff001ff0c3 = t1095;
    *(uint8_t*)0x7fff001ff0c2 = t1096;
    *(uint8_t*)0x7fff001ff0c1 = t1097;
    *(uint64_t*)0x7fff001ff0c0 = v22636;

    // 0x141572c3c: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v22649;

    // 0x141572c4b: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v22662;

    // 0x141572c5a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v22675;

    // 0x141572c6a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint64_t*)0x7fff001ff1c8 = v22690;

    // 0x141572c76: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001ff177 = t1098;
    *(uint8_t*)0x7fff001ff176 = t1099;
    *(uint8_t*)0x7fff001ff175 = t1100;
    *(uint8_t*)0x7fff001ff174 = t1101;
    *(uint8_t*)0x7fff001ff173 = t1102;
    *(uint8_t*)0x7fff001ff172 = t1103;
    *(uint8_t*)0x7fff001ff171 = t1104;
    *(uint64_t*)0x7fff001ff170 = v22703;

    // 0x141572c85: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v22722;

    // 0x141572ca4: mov dword ptr [rbp - 0x168], r8d
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint8_t*)0x7fff001ff0f8 = 0x0;
    *(uint32_t*)0x7fff001ff0f8 = 0x0;

    // 0x141572cb2: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v22791;

    // 0x141572cd7: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v22770;

    // 0x141572ce6: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v22768;

    // 0x141572cfa: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001ff210 = v22772;

    // 0x141572d03: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572d0d: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572d33: mov dword ptr [rbp - 8], r11d
    *(uint32_t*)0x7fff001ff258 = 0x0;

    // 0x141572d51: mov dword ptr [rbp - 0xd8], r9d
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint8_t*)0x7fff001ff188 = 0x0;
    *(uint32_t*)0x7fff001ff188 = 0x0;

    // 0x141572d5b: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572d66: mov dword ptr [rbp - 0x30], r13d
    *(uint8_t*)0x7fff001ff233 = 0x0;
    *(uint8_t*)0x7fff001ff232 = 0x0;
    *(uint8_t*)0x7fff001ff231 = 0x0;
    *(uint32_t*)0x7fff001ff230 = 0x0;

    // 0x141572d70: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572d7a: mov dword ptr [rbp - 0x38], r15d
    *(uint32_t*)0x7fff001ff228 = 0x1;

    // 0x141572d86: cmp r8w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572d91: mov dword ptr [rbp - 0xe0], r14d
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint8_t*)0x7fff001ff180 = 0x0;
    *(uint32_t*)0x7fff001ff180 = 0x0;

    // 0x141572da0: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572daa: mov dword ptr [rbp - 0x88], r11d
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint8_t*)0x7fff001ff1d8 = 0x1;
    *(uint32_t*)0x7fff001ff1d8 = 0x1;

    // 0x141572e04: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001ff1a0 = 0x0;

    // 0x141572e1a: mov dword ptr [rbp - 0x158], eax
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint32_t*)0x7fff001ff108 = 0x0;

    // 0x141572e23: mov dword ptr [rbp - 0x15c], r9d
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint32_t*)0x7fff001ff104 = 0x0;

    // 0x141572e37: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001ff138 = 0x0;

    // 0x141572e58: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x1;
    *(uint64_t*)0x7fff001ff1d0 = v23445;

    // 0x141572e5f: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572e6b: mov dword ptr [rbp - 0x160], ecx
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint32_t*)0x7fff001ff100 = 0x0;

    // 0x141572e78: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint64_t*)0x7fff001ff218 = v23475;

    // 0x141572e89: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x7f;
    *(uint8_t*)0x7fff001ff0ac = 0xff;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x1f;
    *(uint8_t*)0x7fff001ff0a9 = 0xf2;
    *(uint64_t*)0x7fff001ff0a8 = v21178;

    // 0x141572e99: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572ea2: mov dword ptr [rbp - 0x164], edi
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x1;
    *(uint32_t*)0x7fff001ff0fc = 0x1;

    // 0x141572eb3: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572eb6: mov dword ptr [rbp - 0xd0], r14d
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x2;
    *(uint8_t*)0x7fff001ff190 = 0xa9;
    *(uint32_t*)0x7fff001ff190 = 0x2a9;

    // 0x141572ec6: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001ff247 = 0x0;
    *(uint8_t*)0x7fff001ff246 = 0x0;
    *(uint8_t*)0x7fff001ff245 = 0x0;
    *(uint8_t*)0x7fff001ff244 = 0x0;
    *(uint8_t*)0x7fff001ff243 = 0x0;
    *(uint8_t*)0x7fff001ff242 = 0x0;
    *(uint8_t*)0x7fff001ff241 = 0x0;
    *(uint64_t*)0x7fff001ff240 = v23614;

    // 0x141572ed6: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x1;
    *(uint8_t*)0x7fff001ff199 = 0xb8;
    *(uint8_t*)0x7fff001ff198 = 0x0;
    *(uint32_t*)0x7fff001ff198 = 0x1b800;

    // 0x141572f01: mov dword ptr [rbp - 0x18], eax
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x1;
    *(uint8_t*)0x7fff001ff248 = 0xb8;
    *(uint32_t*)0x7fff001ff248 = 0x1b8;

    // 0x141572f0b: mov dword ptr [rbp - 0x154], r14d
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x1;
    *(uint32_t*)0x7fff001ff10c = 0x1;

    // 0x141572f1a: cmp dword ptr [rbp - 0xc0], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572f29: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572f3e: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint64_t*)0x7fff001ff1a0 = v23809;

    // 0x141572f53: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v23831;

    // 0x141572f68: cmp word ptr [rbp - 0x10], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572f80: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572f8f: cmp word ptr [rbp - 0x15c], r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572fb8: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572fe5: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141572ffd: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141573011: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint64_t*)0x7fff001ff210 = v24085;

    // 0x141573025: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint32_t*)0x7fff001ff220 = 0x0;

    // 0x14157303d: mov dword ptr [rbp - 0x10], r10d
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x1;
    *(uint8_t*)0x7fff001ff251 = 0xb9;
    *(uint8_t*)0x7fff001ff250 = 0x91;
    *(uint32_t*)0x7fff001ff250 = 0x1b991;

    // 0x14157304e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x1;
    *(uint64_t*)0x7fff001ff258 = v24178;

    // 0x141573069: cmp cx, r8w
    *(bytes<0>*)<sym> = 0xff56;

    // 0x141573071: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint64_t*)0x7fff001ff228 = v24229;

    // 0x141573090: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x16e;

    // 0x1415730aa: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint8_t*)0x7fff001ff238 = 0x0;
    *(uint32_t*)0x7fff001ff238 = 0x0;

    // 0x1415730bb: cmp word ptr [rbp - 0xd0], ax
    *(bytes<0>*)<sym> = 0x292;

    // 0x1415730c6: setbe byte ptr [rbp - 0x30]
    *(uint8_t*)0x7fff001ff230 = 0x0;

    // 0x1415730ed: cmp di, r8w
    *(bytes<0>*)<sym> = 0xffac;

    // 0x14157310c: cmp cx, ax
    *(bytes<0>*)<sym> = 0x3b0;

    // 0x141573115: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x50;
```
