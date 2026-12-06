# Devirtualized pseudocode — chain driver_1403c29cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c29cb` |
| seed | `0x7dce8ead39827fb1` |
| insns_emulated | `4000` |
| expected_insns | `8730` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1421d5120` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3532 |
| raw mem_writes | 3443 |
| stmts after lifting | 6969 |
| constant-only writes before fold | 4428 |
| constant-only writes after fold  | 4428 |
| byte-stores coalesced | 349 |
| stmts killed by DCE | 3520 |
| CSE duplicate RHS avoided | 121 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.29 |

## Final register state (meta.final_regs)

```
   rax = 0x461ef052b7fb9c22
   rcx = 0x53cb2c5b
   rdx = 0x52215a9a
   r12 = 0x24432c5b
   r13 = 0x1
   rsp = 0x7fff001feca0
   rip = 0x1421d5124
```

## CSE common sub-expressions

```
    t1 = (v2796 - v2792)
    t2 = (v3445 ^ v2792)
    t3 = -(v3469)
    t4 = (v3527 + v3508)
    t5 = (v6102 >> 0x2)
    t6 = zext<?>(v6111)
    t7 = zext<?>(v6173)
    t8 = zext<?>(v6225)
    t9 = zext<?>(v6315)
   t10 = zext<?>(v6323)
   t11 = zext<?>(v6333)
   t12 = zext<?>(v6345)
   t13 = zext<?>(v6353)
   t14 = zext<?>(v6366)
   t15 = zext<?>(v6375)
   t16 = zext<?>(v6383)
   t17 = concat(extract<63:16>(v6249), extract<15:0>(v6173))
   t18 = zext<?>(v6410)
   t19 = zext<?>(v6434)
   t20 = zext<?>(v6443)
   t21 = zext<?>(v6452)
   t22 = zext<?>(v6455)
   t23 = zext<?>(v6463)
   t24 = concat(extract<63:16>(v6456), (extract<15:0>(v6455) + zext<?>(v6473)))
   t25 = concat(extract<63:16>(v6249), (extract<15:0>(v6173) + zext<?>(v6489)))
   t26 = zext<?>(v6505)
   t27 = zext<?>(v6514)
   t28 = zext<?>(v6522)
   t29 = zext<?>(v6531)
   t30 = zext<?>(v7779)
   t31 = zext<?>(v7787)
   t32 = zext<?>(v7806)
   t33 = zext<?>(v7817)
   t34 = zext<?>(v8045)
   t35 = zext<?>(v8092)
   t36 = zext<?>(v8107)
   t37 = concat(extract<63:16>(v9116), (extract<15:0>(v6173) + zext<?>(v9130)))
   t38 = zext<?>(v9258)
   t39 = zext<?>(v9305)
   t40 = concat(extract<63:16>(v9259), (extract<15:0>(v6173) + zext<?>(v9130)))
   t41 = zext<?>(v9329)
   t42 = zext<?>(v9342)
   t43 = zext<?>(v9361)
   t44 = zext<?>(v9364)
   t45 = concat(extract<63:16>(v9365), (extract<15:0>(v9364) + zext<?>(v9376)))
   t46 = concat(extract<63:16>(v9330), ((extract<15:0>(v6173) + zext<?>(v9130)) + zext<?>(v9392)))
   t47 = zext<?>(v9406)
   t48 = zext<?>(v9833)
   t49 = zext<?>(v10743)
   t50 = (v10964 & v10966)
   t51 = (v10968 + v10968)
   t52 = (v10962 + v10966)
   t53 = (v10983 - v10975)
   t54 = (v10966 >> 0x29)
   t55 = (v11004 >> 0x29)
   t56 = zext<?>(v11013)
   t57 = (v10954 + v11065)
   t58 = (v11079 & v11077)
   t59 = (v10985 & v11077)
   t60 = (v11095 >> 0x2a)
   t61 = (v10995 >> 0x2a)
   t62 = zext<?>(v11119)
   t63 = (v10987 & v11077)
   t64 = zext<?>(v11143)
   t65 = (v11144 << 0x2a)
   t66 = (v11165 | v11128)
   t67 = (v11179 + v11172)
   t68 = (v11181 - v11065)
   t69 = (v10962 - v11172)
   t70 = (v11458 + v11172)
   t71 = -(v12058)
   t72 = (v12084 + v12092)
   t73 = (v12076 + v12098)
   t74 = (v12084 - v12098)
   t75 = (v12092 * v12122)
   t76 = (v12128 + v12110)
   t77 = (v14628 - v13729)
   t78 = (v14630 - v14621)
   t79 = (v14648 + v14646)
   t80 = (v14668 + v14676)
   t81 = (v16992 - v16994)
   t82 = (v17030 - v17034)
   t83 = (v17044 + v17036)
   t84 = -(v17060)
   t85 = (v17076 - v16994)
   t86 = (v17078 + v14470)
   t87 = (v17094 * v16994)
   t88 = (v17056 + v17034)
   t89 = (v17096 + v17114)
   t90 = (v17225 - v17215)
   t91 = (v17227 + v17356)
   t92 = (v17383 & 0xffffffffffffff00)
   t93 = (v17392 | v17385)
   t94 = (v17401 * v17394)
   t95 = (v17407 * v17394)
   t96 = (v17356 - v17360)
   t97 = (v17421 - v17215)
   t98 = (v17403 + v17423)
   t99 = (v17409 + v17423)
  t100 = (v17413 + v17227)
  t101 = (v17360 + v17215)
  t102 = (v17511 + v17503)
  t103 = (v17555 - v17548)
  t104 = (v17565 + v17557)
  t105 = (v17588 + v17582)
  t106 = (v18126 - v18128)
  t107 = (v18159 - v18151)
  t108 = (v18144 - v18151)
  t109 = (v18175 - v18171)
  t110 = (v18193 + v18185)
  t111 = (v18205 - v18183)
  t112 = (v18207 - v18183)
  t113 = (v18183 + v18171)
  t114 = (v18211 - v18171)
  t115 = (v18219 - v18171)
  t116 = -(v18337)
  t117 = (v19780 ^ v19596)
  t118 = (v20233 * v20215)
  t119 = (v19672 + v20235)
  t120 = zext<?>(v20437)
  t121 = zext<?>(v20466)
  t122 = zext<?>(v20476)
  t123 = zext<?>(v20481)
  t124 = concat(extract<63:16>(v20467), (extract<15:0>(v20466) + zext<?>(v20491)))
  t125 = zext<?>(v20505)
  t126 = zext<?>(v20513)
  t127 = zext<?>(v20521)
  t128 = zext<?>(v20531)
  t129 = concat(extract<63:8>(v20539), (extract<7:0>(v20531) ^ extract<7:0>(v20521)))
  t130 = concat(extract<63:8>(v20539), ((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)))
  t131 = (v20557 ^ v20555)
  t132 = (v20559 * v20555)
  t133 = (v20570 >> 0x3c)
  t134 = (v20579 >> 0x20)
  t135 = (v20581 >> (zext<64>(extract<7:0>(v20572)) & 0x3f))
  t136 = concat(extract<63:8>(v20539), (((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)) ^ extract<7:0>(v20521)))
  t137 = (v20588 ^ v20566)
  t138 = (v20602 * v20555)
  t139 = (v20615 ^ v20613)
  t140 = (v20617 * v20613)
  t141 = (v20628 >> 0x3c)
  t142 = (v20637 >> 0x20)
  t143 = (v20639 >> (zext<64>(extract<7:0>(v20630)) & 0x3f))
  t144 = (v20646 ^ v20624)
  t145 = (v20653 * v20613)
  t146 = (v20609 ^ v20660)
  t147 = (v20671 ^ v20664)
  t148 = (v20682 ^ v20680)
  t149 = (v20695 * v20680)
  t150 = (v20706 >> 0x3c)
  t151 = (v20715 >> 0x20)
  t152 = (v20717 >> (zext<64>(extract<7:0>(v20708)) & 0x3f))
  t153 = (v20724 ^ v20702)
  t154 = (v20731 * v20680)
  t155 = (v20738 ^ v20660)
  t156 = (v20751 ^ v20749)
  t157 = (v20753 * v20749)
  t158 = (v20764 >> 0x3c)
  t159 = (v20773 >> 0x20)
  t160 = (v20775 >> (zext<64>(extract<7:0>(v20766)) & 0x3f))
  t161 = (v20789 ^ v20742)
  t162 = (v20791 | v20673)
  t163 = (v20782 ^ v20760)
  t164 = (v20805 * v20749)
  t165 = (v20812 ^ v20660)
  t166 = (v20823 ^ v20816)
  t167 = (v20825 | v20798)
  t168 = concat(extract<63:8>(v20539), ~((((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)) ^ extract<7:0>(v20521))))
  t169 = concat(extract<63:8>(v20798), ((v20837 == 0) ? 0x1 : 0x0))
  t170 = concat(extract<63:8>(v20798), (((v20837 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)) ^ extract<7:0>(v20521)))))
  t171 = concat(extract<63:8>(v20850), (extract<7:0>(v20531) ^ (((v20837 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)) ^ extract<7:0>(v20521))))))
  t172 = concat(extract<63:8>(v20850), ((extract<7:0>(v20531) ^ (((v20837 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)) ^ extract<7:0>(v20521))))) & extract<7:0>(v20531)))
  t173 = concat(extract<63:8>(v20850), (((extract<7:0>(v20531) ^ (((v20837 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)) ^ extract<7:0>(v20521))))) & extract<7:0>(v20531)) ^ (((v20837 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)) ^ extract<7:0>(v20521))))))
  t174 = zext<?>(v20894)
  t175 = (v20921 * v20919)
  t176 = (v20878 + v20934)
  t177 = (v20956 - v20948)
  t178 = (v20972 + v20964)
  t179 = (v20984 + v20948)
  t180 = (v20992 + v21002)
  t181 = zext<?>(v21016)
  t182 = zext<?>(v21094)
  t183 = zext<?>(v21104)
  t184 = zext<?>(v21114)
  t185 = zext<?>(v21119)
  t186 = zext<?>(v21124)
  t187 = zext<?>(v21137)
  t188 = zext<?>(v21147)
  t189 = zext<?>(v21150)
  t190 = zext<?>(v21158)
  t191 = concat(extract<63:16>(v21159), (extract<15:0>(v21158) + zext<?>(v21168)))
  t192 = zext<?>(v21182)
  t193 = zext<?>(v21190)
  t194 = zext<?>(v21200)
  t195 = zext<?>(v21224)
  t196 = zext<?>(v21232)
  t197 = (v21201 + v21241)
  t198 = (v21245 - v21233)
  t199 = concat(0x0, ((v21264 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v21280)
  t201 = (v21281 << 0x2a)
  t202 = (v21247 & v21296)
  t203 = (v21298 | v21289)
  t204 = (v20919 * v21338)
  t205 = (v21330 - v21356)
  t206 = (v21370 + v21356)
  t207 = (v21378 + v21386)
  t208 = zext<?>(v21413)
  t209 = zext<?>(v21423)
  t210 = zext<?>(v21431)
  t211 = concat(extract<63:8>(v21424), (extract<7:0>(v21423) + 0x5))
  t212 = concat(extract<63:8>(v21243), ((v21448 == 0) ? 0x1 : 0x0))
  t213 = zext<?>(v21460)
  t214 = concat(extract<63:8>(v21461), (((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)))
  t215 = zext<?>(v21479)
  t216 = concat(extract<63:8>(v21390), (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0))
  t217 = concat(extract<63:8>(v21480), ((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4))
  t218 = zext<?>(v21491)
  t219 = concat(extract<63:8>(v21492), (((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)))
  t220 = concat(extract<63:8>(v21492), ((((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)) + 0xfd))
  t221 = zext<?>(v21510)
  t222 = concat(extract<63:8>(v21492), (((((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)) + 0xfd) << 0x3))
  t223 = concat(extract<63:8>(v21492), ((((((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)) + 0xfd) << 0x3) | extract<7:0>((0x6 + v21424))))
  t224 = concat(extract<63:8>(v21511), (((((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)) + 0xfd) & 0x7))
  t225 = concat(extract<63:8>(v21461), ((v21540 == 1) ? 0x1 : 0x0))
  t226 = concat(extract<63:8>(v21461), (((v21540 == 1) ? 0x1 : 0x0) & ((v21448 == 0) ? 0x1 : 0x0)))
  t227 = concat(extract<63:8>(v21432), ((v21553 == 1) ? 0x1 : 0x0))
  t228 = concat(extract<63:8>(v21243), 0xfd)
  t229 = zext<?>(v21581)
  t230 = concat(extract<63:8>(v21243), (0xfd - extract<7:0>((v21482 + v21561))))
  t231 = concat(extract<63:8>(v21432), (((v21553 == 1) ? 0x1 : 0x0) | (((v21540 == 1) ? 0x1 : 0x0) & ((v21448 == 0) ? 0x1 : 0x0))))
  t232 = concat(extract<63:8>(v21243), ((0xfd - extract<7:0>((v21482 + v21561))) & 0x7))
  t233 = concat(extract<63:8>(v21243), ((v21612 == 1) ? 0x1 : 0x0))
  t234 = concat(extract<63:8>(v21243), (((v21612 == 1) ? 0x1 : 0x0) & (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)))
  t235 = concat(extract<63:8>(v21480), (((~(v21625) & ~(v21629)) == 1) ? 0x1 : 0x0))
  t236 = concat(extract<63:8>(v21480), ((((~(v21625) & ~(v21629)) == 1) ? 0x1 : 0x0) | (((v21612 == 1) ? 0x1 : 0x0) & (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0))))
  t237 = concat(extract<63:8>(v21432), ((((v21553 == 1) ? 0x1 : 0x0) | (((v21540 == 1) ? 0x1 : 0x0) & ((v21448 == 0) ? 0x1 : 0x0))) - ((((~(v21625) & ~(v21629)) == 1) ? 0x1 : 0x0) | (((v21612 == 1) ? 0x1 : 0x0) & (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)))))
  t238 = concat(extract<63:8>(v21432), (((((v21553 == 1) ? 0x1 : 0x0) | (((v21540 == 1) ? 0x1 : 0x0) & ((v21448 == 0) ? 0x1 : 0x0))) - ((((~(v21625) & ~(v21629)) == 1) ? 0x1 : 0x0) | (((v21612 == 1) ? 0x1 : 0x0) & (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)))) << 0x6))
  t239 = concat(extract<63:8>(v21492), (((((((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)) + 0xfd) << 0x3) | extract<7:0>((0x6 + v21424))) & 0x3f))
  t240 = concat(extract<63:8>(v21492), ((((((((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)) + 0xfd) << 0x3) | extract<7:0>((0x6 + v21424))) & 0x3f) | (((((v21553 == 1) ? 0x1 : 0x0) | (((v21540 == 1) ? 0x1 : 0x0) & ((v21448 == 0) ? 0x1 : 0x0))) - ((((~(v21625) & ~(v21629)) == 1) ? 0x1 : 0x0) | (((v21612 == 1) ? 0x1 : 0x0) & (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)))) << 0x6)))
  t241 = zext<?>(v21671)
  t242 = zext<?>(v21681)
  t243 = zext<?>(v21689)
  t244 = zext<?>(v21694)
  t245 = zext<?>(v21703)
  t246 = zext<?>(v21714)
  t247 = zext<?>(v21722)
  t248 = zext<?>(v21730)
  t249 = zext<?>(v21738)
  t250 = zext<?>(v21746)
  t251 = concat(extract<63:16>(v21739), (extract<15:0>(v21738) + zext<?>(v21758)))
  t252 = concat(extract<63:16>(v21731), ((extract<15:0>(v21730) + extract<15:0>(v21722)) + zext<?>(v21774)))
  t253 = zext<?>(v21788)
  t254 = zext<?>(v21797)
  t255 = zext<?>(v21805)
  t256 = zext<?>(v21813)
  t257 = (v21821 * v21814)
  t258 = zext<?>(v21829)
  t259 = (v21837 * v21830)
  t260 = (v21839 + v21823)
  t261 = zext<?>(v21853)
  t262 = zext<?>(v21858)
  t263 = zext<?>(v21868)
  t264 = zext<?>(v21876)
  t265 = zext<?>(v21885)
  t266 = zext<?>(v21888)
  t267 = zext<?>(v21901)
  t268 = zext<?>(v21911)
  t269 = zext<?>(v21919)
  t270 = zext<?>(v21927)
  t271 = zext<?>(v21935)
  t272 = zext<?>(v21943)
  t273 = zext<?>(v21953)
  t274 = (v21961 >> 0x11)
  t275 = concat(extract<63:16>(v21963), (extract<15:0>(v21963) + zext<?>(v21972)))
  t276 = zext<?>(v21988)
  t277 = zext<?>(v21991)
  t278 = zext<?>(v22001)
  t279 = zext<?>(v22009)
  t280 = zext<?>(v22017)
  t281 = zext<?>(v22027)
  t282 = zext<?>(v22037)
  t283 = zext<?>(v22045)
  t284 = zext<?>(v22053)
  t285 = zext<?>(v22056)
  t286 = zext<?>(v22065)
  t287 = zext<?>(v22073)
  t288 = zext<?>(v22081)
  t289 = zext<?>(v22090)
  t290 = zext<?>(v22099)
  t291 = zext<?>(v22108)
  t292 = zext<?>(v22116)
  t293 = zext<?>(v22126)
  t294 = zext<?>(v22134)
  t295 = zext<?>(v22145)
  t296 = concat(extract<63:16>(v22066), (extract<15:0>(v22065) + zext<?>(v22155)))
  t297 = concat(extract<63:16>(v22117), ((extract<15:0>(v22116) + (extract<15:0>(v21963) + zext<?>(v21972))) + zext<?>(v22171)))
  t298 = zext<?>(v22185)
  t299 = zext<?>(v22196)
  t300 = zext<?>(v22205)
  t301 = zext<?>(v22213)
  t302 = zext<?>(v22221)
  t303 = zext<?>(v22224)
  t304 = zext<?>(v22233)
  t305 = zext<?>(v22244)
  t306 = zext<?>(v22255)
  t307 = zext<?>(v22263)
  t308 = zext<?>(v22273)
  t309 = zext<?>(v22281)
  t310 = zext<?>(v22289)
  t311 = zext<?>(v22299)
  t312 = zext<?>(v22309)
  t313 = zext<?>(v22317)
  t314 = zext<?>(v22328)
  t315 = zext<?>(v22336)
  t316 = concat(extract<63:16>(v22186), (extract<15:0>(v22185) + zext<?>(v22346)))
  t317 = concat(extract<63:16>(v22186), ((extract<15:0>(v22185) + zext<?>(v22346)) - zext<?>(v22375)))
  t318 = zext<?>(v22389)
  t319 = zext<?>(v22392)
  t320 = zext<?>(v22401)
  t321 = zext<?>(v22416)
  t322 = zext<?>(v22427)
  t323 = zext<?>(v22435)
  t324 = zext<?>(v22443)
  t325 = zext<?>(v22453)
  t326 = zext<?>(v22461)
  t327 = zext<?>(v22469)
  t328 = zext<?>(v22477)
  t329 = zext<?>(v22485)
  t330 = zext<?>(v22496)
  t331 = zext<?>(v22505)
  t332 = zext<?>(v22513)
  t333 = zext<?>(v22521)
  t334 = zext<?>(v22529)
  t335 = concat(extract<63:16>(v22506), (extract<15:0>(v22505) + zext<?>(v22539)))
  t336 = concat(extract<63:16>(v22522), ((extract<15:0>(v22521) + extract<15:0>(v22416)) + zext<?>(v22555)))
  t337 = zext<?>(v22569)
  t338 = zext<?>(v22580)
  t339 = zext<?>(v22588)
  t340 = zext<?>(v22598)
  t341 = zext<?>(v22606)
  t342 = zext<?>(v22614)
  t343 = zext<?>(v22619)
  t344 = zext<?>(v22624)
  t345 = zext<?>(v22627)
  t346 = zext<?>(v22636)
  t347 = zext<?>(v22649)
  t348 = zext<?>(v22657)
  t349 = zext<?>(v22665)
  t350 = concat(extract<63:16>(v22666), (extract<15:0>(v22665) + zext<?>(v22675)))
  t351 = zext<?>(v22689)
  t352 = zext<?>(v22697)
  t353 = zext<?>(v22700)
  t354 = (v22711 + v22709)
  t355 = (v22713 & v22715)
  t356 = zext<?>(v22750)
  t357 = (v22751 << 0x2a)
  t358 = (v22759 | v22717)
  t359 = concat(extract<63:8>(v22773), (extract<7:0>(v19635) | 0x3))
  t360 = zext<?>(v22782)
  t361 = concat(extract<63:8>(v22783), (extract<7:0>((0x3 + v22711)) - (extract<7:0>(v19635) | 0x3)))
  t362 = (v22795 - v22766)
  t363 = (v22797 * v21338)
  t364 = (v22809 - v22766)
  t365 = (v22811 - v22805)
  t366 = concat(extract<63:8>(v22711), (extract<7:0>(v19635) & 0x7))
  t367 = concat(extract<63:8>(v22785), (extract<7:0>((0x3 + v22711)) & 0x7))
  t368 = zext<?>(v22847)
  t369 = concat(extract<63:8>(v22848), ((extract<7:0>((0x3 + v22711)) - (extract<7:0>(v19635) | 0x3)) & 0x7))
  t370 = concat(extract<63:8>(v22783), ((extract<7:0>((0x3 + v22711)) - (extract<7:0>(v19635) | 0x3)) << 0x3))
  t371 = concat(extract<63:8>(v22783), (((extract<7:0>((0x3 + v22711)) - (extract<7:0>(v19635) | 0x3)) << 0x3) | 0x6))
  t372 = concat(extract<63:8>(v22711), (((~(v22884) & ~(v22888)) == 1) ? 0x1 : 0x0))
  t373 = concat(extract<63:8>(v22711), ((((~(v22884) & ~(v22888)) == 1) ? 0x1 : 0x0) - zext<?>(v22894)))
  t374 = concat(extract<63:8>(v22711), (((((~(v22884) & ~(v22888)) == 1) ? 0x1 : 0x0) - zext<?>(v22894)) << 0x6))
  t375 = concat(extract<63:8>(v22783), ((((extract<7:0>((0x3 + v22711)) - (extract<7:0>(v19635) | 0x3)) << 0x3) | 0x6) & 0x3f))
  t376 = concat(extract<63:8>(v22783), (((((extract<7:0>((0x3 + v22711)) - (extract<7:0>(v19635) | 0x3)) << 0x3) | 0x6) & 0x3f) | (((((~(v22884) & ~(v22888)) == 1) ? 0x1 : 0x0) - zext<?>(v22894)) << 0x6)))
  t377 = zext<?>(v22940)
  t378 = concat(extract<63:8>(v22948), (extract<7:0>(v22940) & 0x2))
  t379 = concat(extract<63:8>(v22948), (0x2 * (extract<7:0>(v22940) & 0x2)))
  t380 = zext<?>(v22965)
  t381 = concat(extract<63:8>(v22966), (extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))))
  t382 = concat(extract<63:8>(v22978), (extract<7:0>(v22940) & 0x7))
  t383 = concat(extract<63:8>(v22968), (extract<7:0>((0x2 + v22941)) & 0x7))
  t384 = concat(extract<63:8>(v22966), ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7))
  t385 = zext<?>(v23003)
  t386 = concat(extract<63:8>(v23011), (extract<7:0>(v23003) & 0x7))
  t387 = concat(extract<63:8>(v23004), (extract<7:0>(v23003) + zext<?>(v23022)))
  t388 = zext<?>(v23036)
  t389 = concat(extract<63:8>(v23037), ((extract<7:0>(v23003) + zext<?>(v23022)) & 0x7))
  t390 = concat(extract<63:8>(v23004), ((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)))
  t391 = zext<?>(v23062)
  t392 = concat(extract<63:8>(v23004), (((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3))
  t393 = concat(extract<63:8>(v23004), ((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)))
  t394 = concat(extract<63:8>(v23063), (((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) & 0x7))
  t395 = concat(extract<63:8>(v22941), (extract<7:0>(v22940) >> 0x6))
  t396 = concat(extract<63:8>(v22941), ((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)))
  t397 = (v22805 + v22766)
  t398 = concat(extract<63:8>(v22941), (((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)))
  t399 = concat(extract<63:8>(v22941), ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6))
  t400 = concat(extract<63:8>(v23004), (((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f))
  t401 = concat(extract<63:8>(v23004), ((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)))
  t402 = zext<?>(v23160)
  t403 = concat(extract<63:8>(v23161), (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) & 0x2))
  t404 = concat(extract<63:8>(v23161), (0x2 * (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) & 0x2)))
  t405 = zext<?>(v23178)
  t406 = concat(extract<63:8>(v23179), (extract<7:0>((0x2 + v23158)) + (0x2 * (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) & 0x2))))
  t407 = concat(extract<63:8>(v23181), (extract<7:0>((0x2 + v23158)) & 0x7))
  t408 = concat(extract<63:8>(v23179), ((extract<7:0>((0x2 + v23158)) + (0x2 * (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) & 0x2))) & 0x7))
  t409 = zext<?>(v23205)
  t410 = concat(extract<63:8>(v23206), (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3))
  t411 = concat(extract<63:8>(v22966), ((v23217 == 1) ? 0x1 : 0x0))
  t412 = concat(extract<63:8>(v23206), ((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)))
  t413 = zext<?>(v23233)
  t414 = concat(extract<63:8>(v23234), (((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) & 0x7))
  t415 = zext<?>(v23251)
  t416 = concat(extract<63:8>(v23252), (((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) - zext<?>(v23245)))
  t417 = zext<?>(v23262)
  t418 = concat(extract<63:8>(v23252), ((((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) - zext<?>(v23245)) << 0x3))
  t419 = concat(extract<63:8>(v23263), ((((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) - zext<?>(v23245)) & 0x7))
  t420 = concat(extract<63:8>(v23004), (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x6))
  t421 = concat(extract<63:8>(v23179), (((~(v23295) & ~(v23299)) == 1) ? 0x1 : 0x0))
  t422 = concat(extract<63:8>(v23206), (((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) - 0x92))
  t423 = concat(extract<63:8>(v23206), ((((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) - 0x92) & 0x7))
  t424 = concat(0xde9019, ((v23324 == 1) ? 0x1 : 0x0))
  t425 = concat(0xde9019, (((v23324 == 1) ? 0x1 : 0x0) & ((v23217 == 1) ? 0x1 : 0x0)))
  t426 = concat(0xde9019, ((((v23324 == 1) ? 0x1 : 0x0) & ((v23217 == 1) ? 0x1 : 0x0)) | (((~(v23295) & ~(v23299)) == 1) ? 0x1 : 0x0)))
  t427 = concat(0xde9019, (((((v23324 == 1) ? 0x1 : 0x0) & ((v23217 == 1) ? 0x1 : 0x0)) | (((~(v23295) & ~(v23299)) == 1) ? 0x1 : 0x0)) + (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x6)))
  t428 = concat(0xde9019, ((((((v23324 == 1) ? 0x1 : 0x0) & ((v23217 == 1) ? 0x1 : 0x0)) | (((~(v23295) & ~(v23299)) == 1) ? 0x1 : 0x0)) + (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x6)) - zext<?>(v23352)))
  t429 = (v23380 * v20910)
  t430 = (v23388 + v23368)
  t431 = (v23411 - v23404)
  t432 = (v23421 + v23413)
  t433 = concat(0xde9019, (((((((v23324 == 1) ? 0x1 : 0x0) & ((v23217 == 1) ? 0x1 : 0x0)) | (((~(v23295) & ~(v23299)) == 1) ? 0x1 : 0x0)) + (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x6)) - zext<?>(v23352)) << 0x6))
  t434 = (v23534 - v23454)
  t435 = (v23551 + v23559)
  t436 = (v23577 + v23454)
  t437 = (v23585 + v23595)
  t438 = (v23392 - v23656)
  t439 = (v23671 + v23663)
  t440 = (v23693 & v23701)
  t441 = (v23687 >> 0x29)
  t442 = zext<?>(v23725)
  t443 = (v23726 << 0x29)
  t444 = (v23734 + v23703)
  t445 = (v23749 + v23741)
  t446 = (v23761 - v23689)
  t447 = (v23751 + v23769)
  t448 = (v23785 + v23689)
  t449 = (v23793 + v23801)
  t450 = (v24024 * v19648)
  t451 = zext<?>(v24032)
  t452 = zext<?>(v24040)
  t453 = zext<?>(v24058)
  t454 = zext<?>(v24067)
  t455 = zext<?>(v24098)
  t456 = zext<?>(v24106)
  t457 = zext<?>(v24123)
  t458 = zext<?>(v24126)
  t459 = zext<?>(v24134)
  t460 = concat(extract<63:16>(v24135), (extract<15:0>(v24134) + zext<?>(v24144)))
  t461 = extract<63:56>(v2048)
  t462 = extract<55:48>(v2048)
  t463 = extract<47:40>(v2048)
  t464 = extract<39:32>(v2048)
  t465 = extract<31:24>(v2048)
  t466 = extract<23:16>(v2048)
  t467 = extract<15:8>(v2048)
  t468 = extract<63:56>(v2050)
  t469 = extract<55:48>(v2050)
  t470 = extract<47:40>(v2050)
  t471 = extract<39:32>(v2050)
  t472 = extract<31:24>(v2050)
  t473 = extract<23:16>(v2050)
  t474 = extract<15:8>(v2050)
  t475 = extract<63:56>(v2054)
  t476 = extract<55:48>(v2054)
  t477 = extract<47:40>(v2054)
  t478 = extract<39:32>(v2054)
  t479 = extract<31:24>(v2054)
  t480 = extract<23:16>(v2054)
  t481 = extract<15:8>(v2054)
  t482 = extract<63:56>(v2058)
  t483 = extract<55:48>(v2058)
  t484 = extract<47:40>(v2058)
  t485 = extract<39:32>(v2058)
  t486 = extract<31:24>(v2058)
  t487 = extract<23:16>(v2058)
  t488 = extract<15:8>(v2058)
  t489 = extract<63:56>(v2056)
  t490 = extract<55:48>(v2056)
  t491 = extract<47:40>(v2056)
  t492 = extract<39:32>(v2056)
  t493 = extract<31:24>(v2056)
  t494 = extract<23:16>(v2056)
  t495 = extract<15:8>(v2056)
  t496 = extract<63:56>(v2051)
  t497 = extract<55:48>(v2051)
  t498 = extract<47:40>(v2051)
  t499 = extract<39:32>(v2051)
  t500 = extract<31:24>(v2051)
  t501 = extract<23:16>(v2051)
  t502 = extract<15:8>(v2051)
  t503 = extract<63:56>(v2053)
  t504 = extract<55:48>(v2053)
  t505 = extract<47:40>(v2053)
  t506 = extract<39:32>(v2053)
  t507 = extract<31:24>(v2053)
  t508 = extract<23:16>(v2053)
  t509 = extract<15:8>(v2053)
  t510 = extract<63:56>(v2055)
  t511 = extract<55:48>(v2055)
  t512 = extract<47:40>(v2055)
  t513 = extract<39:32>(v2055)
  t514 = extract<31:24>(v2055)
  t515 = extract<23:16>(v2055)
  t516 = extract<15:8>(v2055)
  t517 = extract<63:56>(v2057)
  t518 = extract<55:48>(v2057)
  t519 = extract<47:40>(v2057)
  t520 = extract<39:32>(v2057)
  t521 = extract<31:24>(v2057)
  t522 = extract<23:16>(v2057)
  t523 = extract<15:8>(v2057)
  t524 = extract<63:56>(v2403)
  t525 = extract<55:48>(v2403)
  t526 = extract<47:40>(v2403)
  t527 = extract<39:32>(v2403)
  t528 = extract<31:24>(v2403)
  t529 = extract<23:16>(v2403)
  t530 = extract<15:8>(v2403)
  t531 = extract<63:56>(v2059)
  t532 = extract<55:48>(v2059)
  t533 = extract<47:40>(v2059)
  t534 = extract<39:32>(v2059)
  t535 = extract<31:24>(v2059)
  t536 = extract<23:16>(v2059)
  t537 = extract<15:8>(v2059)
  t538 = extract<63:56>(v2049)
  t539 = extract<55:48>(v2049)
  t540 = extract<47:40>(v2049)
  t541 = extract<39:32>(v2049)
  t542 = extract<31:24>(v2049)
  t543 = extract<23:16>(v2049)
  t544 = extract<15:8>(v2049)
  t545 = extract<63:56>(v3445)
  t546 = extract<55:48>(v3445)
  t547 = extract<47:40>(v3445)
  t548 = extract<39:32>(v3445)
  t549 = extract<31:24>(v3445)
  t550 = extract<23:16>(v3445)
  t551 = extract<15:8>(v3445)
  t552 = extract<63:56>(v2792)
  t553 = extract<55:48>(v2792)
  t554 = extract<47:40>(v2792)
  t555 = extract<39:32>(v2792)
  t556 = extract<31:24>(v2792)
  t557 = extract<23:16>(v2792)
  t558 = extract<15:8>(v2792)
  t559 = extract<63:56>(v3469)
  t560 = extract<55:48>(v3469)
  t561 = extract<47:40>(v3469)
  t562 = extract<39:32>(v3469)
  t563 = extract<31:24>(v3469)
  t564 = extract<23:16>(v3469)
  t565 = extract<15:8>(v3469)
  t566 = extract<63:56>(v3508)
  t567 = extract<55:48>(v3508)
  t568 = extract<47:40>(v3508)
  t569 = extract<39:32>(v3508)
  t570 = extract<31:24>(v3508)
  t571 = extract<23:16>(v3508)
  t572 = extract<15:8>(v3508)
  t573 = extract<63:56>(v3529)
  t574 = extract<55:48>(v3529)
  t575 = extract<47:40>(v3529)
  t576 = extract<39:32>(v3529)
  t577 = extract<31:24>(v3529)
  t578 = extract<23:16>(v3529)
  t579 = extract<15:8>(v3529)
  t580 = extract<63:56>(v3802)
  t581 = extract<55:48>(v3802)
  t582 = extract<47:40>(v3802)
  t583 = extract<39:32>(v3802)
  t584 = extract<31:24>(v3802)
  t585 = extract<23:16>(v3802)
  t586 = extract<15:8>(v3802)
  t587 = extract<63:56>(v3854)
  t588 = extract<55:48>(v3854)
  t589 = extract<47:40>(v3854)
  t590 = extract<39:32>(v3854)
  t591 = extract<31:24>(v3854)
  t592 = extract<23:16>(v3854)
  t593 = extract<15:8>(v3854)
  t594 = extract<63:56>(v3893)
  t595 = extract<55:48>(v3893)
  t596 = extract<47:40>(v3893)
  t597 = extract<39:32>(v3893)
  t598 = extract<31:24>(v3893)
  t599 = extract<23:16>(v3893)
  t600 = extract<15:8>(v3893)
  t601 = (extract<31:0>(v6104) * 0x85430505)
  t602 = (v6111 >> 0x11)
  t603 = extract<63:56>(v6174)
  t604 = extract<55:48>(v6174)
  t605 = extract<47:40>(v6174)
  t606 = extract<39:32>(v6174)
  t607 = extract<31:24>(v6173)
  t608 = extract<23:16>(v6173)
  t609 = extract<15:8>(v6173)
  t610 = extract<63:56>(v6137)
  t611 = extract<55:48>(v6137)
  t612 = extract<47:40>(v6137)
  t613 = extract<39:32>(v6137)
  t614 = extract<31:24>(v6111)
  t615 = extract<23:16>(v6111)
  t616 = extract<15:8>(v6111)
  t617 = (v6111 >> 0x10)
  t618 = extract<31:24>(v6225)
  t619 = extract<23:16>(v6225)
  t620 = extract<15:8>(v6225)
  t621 = (v6111 & 0x1ffff)
  t622 = (v6111 & 0x3a46)
  t623 = (v6345 + v6345)
  t624 = (v6111 + 0x13a46)
  t625 = (v6366 & 0x1ffff)
  t626 = -(v6353)
  t627 = (v6333 >> 0x10)
  t628 = (v6111 + v6383)
  t629 = (v6434 + 0x13a46)
  t630 = extract<31:0>((v6411 + (v6426 * 0x2)))
  t631 = (v6452 & 0xa79)
  t632 = (v6443 & 0x1ffff)
  t633 = (v6375 - v6463)
  t634 = (v6375 - 0x13a46)
  t635 = (extract<31:0>(v6497) - extract<31:0>(v6479))
  t636 = (v6505 << 0x11)
  t637 = (v6463 + v6514)
  t638 = (v6522 + 0x8a780000)
  t639 = extract<31:24>(v6531)
  t640 = extract<23:16>(v6531)
  t641 = extract<15:8>(v6531)
  t642 = (v6111 & 0x7fffcce6)
  t643 = (v7779 + v7779)
  t644 = (v6111 + 0x1cce6)
  t645 = (v7806 - v7787)
  t646 = extract<63:56>(v7818)
  t647 = extract<55:48>(v7818)
  t648 = extract<47:40>(v7818)
  t649 = extract<39:32>(v7818)
  t650 = extract<31:24>(v7817)
  t651 = extract<23:16>(v7817)
  t652 = extract<15:8>(v7817)
  t653 = extract<31:24>(v8045)
  t654 = extract<23:16>(v8045)
  t655 = extract<15:8>(v8045)
  t656 = extract<31:24>(v8092)
  t657 = extract<23:16>(v8092)
  t658 = extract<15:8>(v8092)
  t659 = (v7806 & 0x1ffff)
  t660 = extract<31:24>(v8107)
  t661 = extract<23:16>(v8107)
  t662 = extract<15:8>(v8107)
  t663 = extract<7:0>(v8107)
  t664 = extract<31:0>(v9136)
  t665 = (v8092 >> 0x10)
  t666 = extract<31:0>(v9321)
  t667 = (v7817 & 0x1ffff)
  t668 = extract<63:56>(v9343)
  t669 = extract<55:48>(v9343)
  t670 = extract<47:40>(v9343)
  t671 = extract<39:32>(v9343)
  t672 = extract<31:24>(v9342)
  t673 = extract<23:16>(v9342)
  t674 = extract<15:8>(v9342)
  t675 = extract<31:0>((v9306 + (v9330 * 0x2)))
  t676 = (v9361 & 0x6d2b)
  t677 = (v8107 - v9342)
  t678 = (v8107 - v8092)
  t679 = (extract<31:0>(v9398) - extract<31:0>(v9382))
  t680 = (v9406 << 0x11)
  t681 = extract<63:56>(v9834)
  t682 = extract<55:48>(v9834)
  t683 = extract<47:40>(v9834)
  t684 = extract<39:32>(v9834)
  t685 = extract<31:24>(v9833)
  t686 = extract<23:16>(v9833)
  t687 = extract<15:8>(v9833)
  t688 = extract<31:0>((0xffffffffed2a0000 + (v10741 + v10739)))
  t689 = extract<31:24>((0xffffffffed2a0000 + (v10741 + v10739)))
  t690 = extract<23:16>((0xffffffffed2a0000 + (v10741 + v10739)))
  t691 = extract<15:8>((0xffffffffed2a0000 + (v10741 + v10739)))
  t692 = (extract<31:0>(v11006) & extract<31:0>(v10997))
  t693 = (v11088 - v11081)
  t694 = ((extract<31:0>(v11104) + extract<31:0>(v11097)) + zext<?>(v11113))
  t695 = (v11088 - v11128)
  t696 = (v11119 - (v11013 + zext<?>(v11137)))
  t697 = extract<63:56>(v11244)
  t698 = extract<55:48>(v11244)
  t699 = extract<47:40>(v11244)
  t700 = extract<39:32>(v11244)
  t701 = extract<31:24>(v11244)
  t702 = extract<23:16>(v11244)
  t703 = extract<15:8>(v11244)
  t704 = extract<63:56>(v11642)
  t705 = extract<55:48>(v11642)
  t706 = extract<47:40>(v11642)
  t707 = extract<39:32>(v11642)
  t708 = extract<31:24>(v11642)
  t709 = extract<23:16>(v11642)
  t710 = extract<15:8>(v11642)
  t711 = extract<63:56>(v11349)
  t712 = extract<55:48>(v11349)
  t713 = extract<47:40>(v11349)
  t714 = extract<39:32>(v11349)
  t715 = extract<31:24>(v11349)
  t716 = extract<23:16>(v11349)
  t717 = extract<15:8>(v11349)
  t718 = extract<63:56>(v11462)
  t719 = extract<55:48>(v11462)
  t720 = extract<47:40>(v11462)
  t721 = extract<39:32>(v11462)
  t722 = extract<31:24>(v11462)
  t723 = extract<23:16>(v11462)
  t724 = extract<15:8>(v11462)
  t725 = extract<63:56>(v12202)
  t726 = extract<55:48>(v12202)
  t727 = extract<47:40>(v12202)
  t728 = extract<39:32>(v12202)
  t729 = extract<31:24>(v12202)
  t730 = extract<23:16>(v12202)
  t731 = extract<15:8>(v12202)
  t732 = extract<63:56>(v12530)
  t733 = extract<55:48>(v12530)
  t734 = extract<47:40>(v12530)
  t735 = extract<39:32>(v12530)
  t736 = extract<31:24>(v12530)
  t737 = extract<23:16>(v12530)
  t738 = extract<15:8>(v12530)
  t739 = extract<63:56>(v13052)
  t740 = extract<55:48>(v13052)
  t741 = extract<47:40>(v13052)
  t742 = extract<39:32>(v13052)
  t743 = extract<31:24>(v13052)
  t744 = extract<23:16>(v13052)
  t745 = extract<15:8>(v13052)
  t746 = extract<63:56>(v13065)
  t747 = extract<55:48>(v13065)
  t748 = extract<47:40>(v13065)
  t749 = extract<39:32>(v13065)
  t750 = extract<31:24>(v13065)
  t751 = extract<23:16>(v13065)
  t752 = extract<15:8>(v13065)
  t753 = extract<63:56>(v13091)
  t754 = extract<55:48>(v13091)
  t755 = extract<47:40>(v13091)
  t756 = extract<39:32>(v13091)
  t757 = extract<31:24>(v13091)
  t758 = extract<23:16>(v13091)
  t759 = extract<15:8>(v13091)
  t760 = extract<63:56>(v13117)
  t761 = extract<55:48>(v13117)
  t762 = extract<47:40>(v13117)
  t763 = extract<39:32>(v13117)
  t764 = extract<31:24>(v13117)
  t765 = extract<23:16>(v13117)
  t766 = extract<15:8>(v13117)
  t767 = extract<63:56>(v13143)
  t768 = extract<55:48>(v13143)
  t769 = extract<47:40>(v13143)
  t770 = extract<39:32>(v13143)
  t771 = extract<31:24>(v13143)
  t772 = extract<23:16>(v13143)
  t773 = extract<15:8>(v13143)
  t774 = extract<63:56>(v13182)
  t775 = extract<55:48>(v13182)
  t776 = extract<47:40>(v13182)
  t777 = extract<39:32>(v13182)
  t778 = extract<31:24>(v13182)
  t779 = extract<23:16>(v13182)
  t780 = extract<15:8>(v13182)
  t781 = extract<63:56>(v14680)
  t782 = extract<55:48>(v14680)
  t783 = extract<47:40>(v14680)
  t784 = extract<39:32>(v14680)
  t785 = extract<31:24>(v14680)
  t786 = extract<23:16>(v14680)
  t787 = extract<15:8>(v14680)
  t788 = extract<63:56>(v16679)
  t789 = extract<55:48>(v16679)
  t790 = extract<47:40>(v16679)
  t791 = extract<39:32>(v16679)
  t792 = extract<31:24>(v16679)
  t793 = extract<23:16>(v16679)
  t794 = extract<15:8>(v16679)
  t795 = extract<63:56>(v17198)
  t796 = extract<55:48>(v17198)
  t797 = extract<47:40>(v17198)
  t798 = extract<39:32>(v17198)
  t799 = extract<31:24>(v17198)
  t800 = extract<23:16>(v17198)
  t801 = extract<15:8>(v17198)
  t802 = extract<63:56>(v17527)
  t803 = extract<55:48>(v17527)
  t804 = extract<47:40>(v17527)
  t805 = extract<39:32>(v17527)
  t806 = extract<31:24>(v17527)
  t807 = extract<23:16>(v17527)
  t808 = extract<15:8>(v17527)
  t809 = extract<63:56>(v17596)
  t810 = extract<55:48>(v17596)
  t811 = extract<47:40>(v17596)
  t812 = extract<39:32>(v17596)
  t813 = extract<31:24>(v17596)
  t814 = extract<23:16>(v17596)
  t815 = extract<15:8>(v17596)
  t816 = extract<63:56>(v18357)
  t817 = extract<55:48>(v18357)
  t818 = extract<47:40>(v18357)
  t819 = extract<39:32>(v18357)
  t820 = extract<31:24>(v18357)
  t821 = extract<23:16>(v18357)
  t822 = extract<15:8>(v18357)
  t823 = extract<63:56>(v18857)
  t824 = extract<55:48>(v18857)
  t825 = extract<47:40>(v18857)
  t826 = extract<39:32>(v18857)
  t827 = extract<31:24>(v18857)
  t828 = extract<23:16>(v18857)
  t829 = extract<15:8>(v18857)
  t830 = extract<63:56>(v19518)
  t831 = extract<55:48>(v19518)
  t832 = extract<47:40>(v19518)
  t833 = extract<39:32>(v19518)
  t834 = extract<31:24>(v19518)
  t835 = extract<23:16>(v19518)
  t836 = extract<15:8>(v19518)
  t837 = extract<63:56>(v19531)
  t838 = extract<55:48>(v19531)
  t839 = extract<47:40>(v19531)
  t840 = extract<39:32>(v19531)
  t841 = extract<31:24>(v19531)
  t842 = extract<23:16>(v19531)
  t843 = extract<15:8>(v19531)
  t844 = extract<63:56>(v19544)
  t845 = extract<55:48>(v19544)
  t846 = extract<47:40>(v19544)
  t847 = extract<39:32>(v19544)
  t848 = extract<31:24>(v19544)
  t849 = extract<23:16>(v19544)
  t850 = extract<15:8>(v19544)
  t851 = extract<63:56>(v19570)
  t852 = extract<55:48>(v19570)
  t853 = extract<47:40>(v19570)
  t854 = extract<39:32>(v19570)
  t855 = extract<31:24>(v19570)
  t856 = extract<23:16>(v19570)
  t857 = extract<15:8>(v19570)
  t858 = extract<63:56>(v19583)
  t859 = extract<55:48>(v19583)
  t860 = extract<47:40>(v19583)
  t861 = extract<39:32>(v19583)
  t862 = extract<31:24>(v19583)
  t863 = extract<23:16>(v19583)
  t864 = extract<15:8>(v19583)
  t865 = extract<63:56>(v19596)
  t866 = extract<55:48>(v19596)
  t867 = extract<47:40>(v19596)
  t868 = extract<39:32>(v19596)
  t869 = extract<31:24>(v19596)
  t870 = extract<23:16>(v19596)
  t871 = extract<15:8>(v19596)
  t872 = extract<63:56>(v19622)
  t873 = extract<55:48>(v19622)
  t874 = extract<47:40>(v19622)
  t875 = extract<39:32>(v19622)
  t876 = extract<31:24>(v19622)
  t877 = extract<23:16>(v19622)
  t878 = extract<15:8>(v19622)
  t879 = extract<63:56>(v19635)
  t880 = extract<55:48>(v19635)
  t881 = extract<47:40>(v19635)
  t882 = extract<39:32>(v19635)
  t883 = extract<31:24>(v19635)
  t884 = extract<23:16>(v19635)
  t885 = extract<15:8>(v19635)
  t886 = extract<63:56>(v19648)
  t887 = extract<55:48>(v19648)
  t888 = extract<47:40>(v19648)
  t889 = extract<39:32>(v19648)
  t890 = extract<31:24>(v19648)
  t891 = extract<23:16>(v19648)
  t892 = extract<15:8>(v19648)
  t893 = extract<63:56>(v20215)
  t894 = extract<55:48>(v20215)
  t895 = extract<47:40>(v20215)
  t896 = extract<39:32>(v20215)
  t897 = extract<31:24>(v20215)
  t898 = extract<23:16>(v20215)
  t899 = extract<15:8>(v20215)
  t900 = extract<63:56>(v20235)
  t901 = extract<55:48>(v20235)
  t902 = extract<47:40>(v20235)
  t903 = extract<39:32>(v20235)
  t904 = extract<31:24>(v20235)
  t905 = extract<23:16>(v20235)
  t906 = extract<15:8>(v20235)
  t907 = extract<63:56>(v20250)
  t908 = extract<55:48>(v20250)
  t909 = extract<47:40>(v20250)
  t910 = extract<39:32>(v20250)
  t911 = extract<31:24>(v20250)
  t912 = extract<23:16>(v20250)
  t913 = extract<15:8>(v20250)
  t914 = extract<31:0>(v19635)
  t915 = (v20437 >> 0x11)
  t916 = extract<31:0>((v20438 + v20474))
  t917 = (v20476 & 0x1ffff)
  t918 = (v20481 - 0x18001)
  t919 = (extract<31:0>(v20497) - 0x1)
  t920 = (v20505 >> 0xe)
  t921 = (v20513 & 0x1)
  t922 = (v20437 >> 0x1f)
  t923 = extract<63:56>(v20438)
  t924 = extract<55:48>(v20438)
  t925 = extract<47:40>(v20438)
  t926 = extract<39:32>(v20438)
  t927 = (((extract<7:0>(v20531) ^ (((v20837 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)) ^ extract<7:0>(v20521))))) & extract<7:0>(v20531)) ^ (((v20837 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v20531) ^ extract<7:0>(v20521)) & extract<7:0>(v20531)) ^ extract<7:0>(v20521)))))
  t928 = zext<?>(v20893)
  t929 = extract<63:56>(v20895)
  t930 = extract<55:48>(v20895)
  t931 = extract<47:40>(v20895)
  t932 = extract<39:32>(v20895)
  t933 = extract<31:24>(v20894)
  t934 = extract<23:16>(v20894)
  t935 = extract<15:8>(v20894)
  t936 = extract<63:56>(v20910)
  t937 = extract<55:48>(v20910)
  t938 = extract<47:40>(v20910)
  t939 = extract<39:32>(v20910)
  t940 = (v21016 & 0x1fffff)
  t941 = (v21016 >> 0x15)
  t942 = (v21104 * 0x9e600000)
  t943 = (v21094 * 0xea7fc4f3)
  t944 = (v21119 + v21114)
  t945 = (v21124 & 0x1ffff)
  t946 = extract<31:0>((v21125 + v21145))
  t947 = (v21147 & 0x1ffff)
  t948 = (v21124 >> 0x11)
  t949 = (v21150 - v21137)
  t950 = (extract<31:0>(v21174) << 0x11)
  t951 = (v21182 | v21150)
  t952 = (v21190 + 0xd0780000)
  t953 = extract<63:56>(v21201)
  t954 = extract<55:48>(v21201)
  t955 = extract<47:40>(v21201)
  t956 = extract<39:32>(v21201)
  t957 = extract<31:24>(v21200)
  t958 = extract<23:16>(v21200)
  t959 = extract<15:8>(v21200)
  t960 = (v21200 & 0x3717ce75)
  t961 = (v21224 + v21224)
  t962 = (v21243 - v21241)
  t963 = (v21243 - v21247)
  t964 = (extract<31:0>(v21270) - zext<?>(v21274))
  t965 = extract<63:56>(v21338)
  t966 = extract<55:48>(v21338)
  t967 = extract<47:40>(v21338)
  t968 = extract<39:32>(v21338)
  t969 = extract<63:56>(v21390)
  t970 = extract<55:48>(v21390)
  t971 = extract<47:40>(v21390)
  t972 = extract<39:32>(v21390)
  t973 = extract<31:24>(v21390)
  t974 = extract<23:16>(v21390)
  t975 = extract<15:8>(v21390)
  t976 = (v21016 & 0x1ffff)
  t977 = (v21016 >> 0x1f)
  t978 = extract<31:0>((0x6 + v21424))
  t979 = ((extract<7:0>(v21423) + 0x5) - 0x7)
  t980 = (extract<7:0>((0x6 + v21424)) - 0x6)
  t981 = extract<31:0>(v21450)
  t982 = (extract<7:0>((0x6 + v21424)) - (extract<7:0>(v21423) + 0x5))
  t983 = extract<31:0>(v21463)
  t984 = extract<31:0>(v21484)
  t985 = extract<31:0>(v21502)
  t986 = ((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) - 0x7)
  t987 = (((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - 0x3)
  t988 = extract<31:0>((v21482 + v21561))
  t989 = (((0xfd - extract<7:0>((v21482 + v21561))) & 0x7) - 0x4)
  t990 = ((((((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)) + 0xfd) & 0x7) - ((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4))
  t991 = (v21016 >> (zext<32>(((((((((((v21448 == 0) ? 0x1 : 0x0) + zext<?>(v21454)) | 0x4) - (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)) + 0xfd) << 0x3) | extract<7:0>((0x6 + v21424))) & 0x3f) | (((((v21553 == 1) ? 0x1 : 0x0) | (((v21540 == 1) ? 0x1 : 0x0) & ((v21448 == 0) ? 0x1 : 0x0))) - ((((~(v21625) & ~(v21629)) == 1) ? 0x1 : 0x0) | (((v21612 == 1) ? 0x1 : 0x0) & (((~(v21473) & ~(v21477)) == 1) ? 0x1 : 0x0)))) << 0x6))) & 0x1f))
  t992 = (v21671 & v21016)
  t993 = extract<31:0>((v21672 + v21017))
  t994 = (v21689 - v21681)
  t995 = (v21694 - v21681)
  t996 = (v21689 & 0x1ffff)
  t997 = (v21016 >> 0x11)
  t998 = (v21671 >> 0x11)
  t999 = (v21681 >> 0x10)
  t1000 = (v21703 & 0x1ffff)
  t1001 = (v21714 - v21746)
  t1002 = (v21714 - v21413)
  t1003 = (extract<31:0>(v21780) - extract<31:0>(v21764))
  t1004 = (v21788 << 0x11)
  t1005 = (v21746 | v21797)
  t1006 = (v21797 >> 0x15)
  t1007 = (v21805 & 0x1fffff)
  t1008 = extract<31:0>((v21843 + v21851))
  t1009 = (v21853 << 0xd)
  t1010 = (v21858 & v21853)
  t1011 = (v21868 + v21868)
  t1012 = extract<31:0>(v21843)
  t1013 = (v21885 - v21876)
  t1014 = (v21853 & 0xff)
  t1015 = (v21853 >> 0x3)
  t1016 = (v21911 & 0x1fe0)
  t1017 = (v21901 >> 0x3)
  t1018 = (v21927 | v21919)
  t1019 = (v21853 & 0x1ffff)
  t1020 = (v21943 >> 0x10)
  t1021 = (v21943 - 0x1ec7)
  t1022 = extract<31:0>((v21978 + v21986))
  t1023 = (v21988 << 0xe)
  t1024 = (v21953 << 0xd)
  t1025 = (v22001 | v21991)
  t1026 = (v22009 | v21935)
  t1027 = (v22017 << 0x10)
  t1028 = (v21858 & 0xffff)
  t1029 = (v22037 | v22027)
  t1030 = extract<31:0>((v21954 + (v21978 * 0x2)))
  t1031 = (v22053 + 0xce8e)
  t1032 = (v22056 & v22017)
  t1033 = (v22017 & 0xffff)
  t1034 = (v21888 + v22045)
  t1035 = (extract<31:0>(v21843) + v22045)
  t1036 = (v22090 + 0x1ec7)
  t1037 = (v22045 & 0x1e000)
  t1038 = (v22073 >> 0x1)
  t1039 = (v22099 & 0x1ffff)
  t1040 = (0x1ec7 + v22081)
  t1041 = (v22134 & 0x1ffff)
  t1042 = (v22126 - v22145)
  t1043 = (v22126 - v22108)
  t1044 = (extract<31:0>(v22177) - extract<31:0>(v22161))
  t1045 = (v22185 + 0x6747)
  t1046 = (v22196 & 0x7fff)
  t1047 = (v22134 & v22205)
  t1048 = extract<31:0>((v22206 + v22082))
  t1049 = (v22221 + 0x1ec7)
  t1050 = (v22213 + v22213)
  t1051 = (v22224 - v22233)
  t1052 = (v22244 & 0xff)
  t1053 = (v22255 << 0x5)
  t1054 = (v22244 << 0x5)
  t1055 = (v22273 & 0xffffe000)
  t1056 = (v22281 | v22263)
  t1057 = (v22244 & 0x1ffff)
  t1058 = (v22289 & v22244)
  t1059 = (v22309 + v22309)
  t1060 = (v22299 >> 0x10)
  t1061 = (v22224 & 0x1ffff)
  t1062 = (v22336 - v22145)
  t1063 = extract<63:56>(v21305)
  t1064 = extract<55:48>(v21305)
  t1065 = extract<47:40>(v21305)
  t1066 = extract<39:32>(v21305)
  t1067 = extract<31:24>(v21305)
  t1068 = extract<23:16>(v21305)
  t1069 = extract<15:8>(v21305)
  t1070 = (v22336 - v22299)
  t1071 = extract<31:0>((v22329 + (v22381 * 0x2)))
  t1072 = (v22389 + 0xce8e)
  t1073 = (0xff & v22392)
  t1074 = (0x6747 + extract<31:0>(v22381))
  t1075 = (v22416 & 0xffffff80)
  t1076 = (v22427 << 0x6)
  t1077 = (v22435 | extract<31:0>(v22409))
  t1078 = (v22443 & 0xffff)
  t1079 = (v22289 & 0xffff)
  t1080 = (extract<31:0>(v22409) << 0x10)
  t1081 = (v22461 | v22469)
  t1082 = (v22477 + v22244)
  t1083 = (v22485 - v22317)
  t1084 = (v22443 & v22392)
  t1085 = (v22496 & 0x1ffff)
  t1086 = (v22453 >> 0x1)
  t1087 = (v22485 & 0x1ffff)
  t1088 = (v22529 - v22513)
  t1089 = (v22529 - v22299)
  t1090 = (extract<31:0>(v22561) - extract<31:0>(v22545))
  t1091 = (v22569 << 0x11)
  t1092 = (v22580 | v22513)
  t1093 = (v22588 & 0x1fffff)
  t1094 = (v22569 >> 0x4)
  t1095 = (v22606 * 0x17a00000)
  t1096 = (v22598 * 0xc25408bd)
  t1097 = extract<31:0>((v22620 + v22615))
  t1098 = (v22614 + v22619)
  t1099 = (v22627 + 0x2758)
  t1100 = (v22624 & 0x1ffff)
  t1101 = (v22636 & 0x1ffff)
  t1102 = (v22624 >> 0x11)
  t1103 = (v22657 - v22649)
  t1104 = (extract<31:0>(v22681) << 0x11)
  t1105 = extract<31:0>((v22690 + v22658))
  t1106 = (v22697 + 0xbe340000)
  t1107 = (v22717 - v22711)
  t1108 = zext<?>(v22744)
  t1109 = extract<31:0>((0x3 + v22711))
  t1110 = extract<31:0>(v22787)
  t1111 = ((extract<7:0>(v19635) & 0x7) - (extract<7:0>((0x3 + v22711)) & 0x7))
  t1112 = ((extract<7:0>((0x3 + v22711)) & 0x7) - ((extract<7:0>((0x3 + v22711)) - (extract<7:0>(v19635) | 0x3)) & 0x7))
  t1113 = extract<31:24>(v22700)
  t1114 = extract<23:16>(v22700)
  t1115 = extract<15:8>(v22700)
  t1116 = (v22700 >> (zext<32>((((((extract<7:0>((0x3 + v22711)) - (extract<7:0>(v19635) | 0x3)) << 0x3) | 0x6) & 0x3f) | (((((~(v22884) & ~(v22888)) == 1) ? 0x1 : 0x0) - zext<?>(v22894)) << 0x6))) & 0x1f))
  t1117 = extract<31:0>((0x2 + v22941))
  t1118 = (v22940 >> 0x3)
  t1119 = ((extract<7:0>((0x2 + v22941)) & 0x7) - (extract<7:0>(v22940) & 0x7))
  t1120 = extract<31:0>(v23028)
  t1121 = ((extract<7:0>((0x2 + v22941)) & 0x7) - ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7))
  t1122 = extract<31:0>(v23054)
  t1123 = (((extract<7:0>(v23003) + zext<?>(v23022)) & 0x7) - (extract<7:0>(v23003) & 0x7))
  t1124 = (((extract<7:0>(v23003) + zext<?>(v23022)) & 0x7) - (((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) & 0x7))
  t1125 = extract<31:0>(v23158)
  t1126 = extract<31:0>((0x2 + v23158))
  t1127 = ((extract<7:0>((0x2 + v23158)) & 0x7) - 0x2)
  t1128 = extract<31:0>(v23225)
  t1129 = ((extract<7:0>((0x2 + v23158)) & 0x7) - ((extract<7:0>((0x2 + v23158)) + (0x2 * (((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) & 0x2))) & 0x7))
  t1130 = extract<31:0>(v23254)
  t1131 = (0x6 - (((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) & 0x7))
  t1132 = (((((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) - 0x92) & 0x7) - 0x4)
  t1133 = ((((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) & 0x7) - ((((((((((extract<7:0>(v23003) + zext<?>(v23022)) - zext<?>(v23048)) << 0x3) | ((extract<7:0>((0x2 + v22941)) + (0x2 * (extract<7:0>(v22940) & 0x2))) & 0x7)) & 0x3f) | ((((extract<7:0>(v22940) >> 0x6) + zext<?>(v23095)) - zext<?>(v23119)) << 0x6)) >> 0x3) + ((v23217 == 1) ? 0x1 : 0x0)) - zext<?>(v23245)) & 0x7))
  t1134 = (extract<31:0>(v23710) + zext<?>(v23719))
  t1135 = (0x766486f4 & extract<31:0>(v24026))
  t1136 = extract<31:0>((v23609 + v24026))
  t1137 = extract<63:56>(v24026)
  t1138 = extract<55:48>(v24026)
  t1139 = extract<47:40>(v24026)
  t1140 = extract<39:32>(v24026)
  t1141 = extract<31:24>(v24026)
  t1142 = extract<23:16>(v24026)
  t1143 = extract<15:8>(v24026)
  t1144 = (v24040 - v24032)
  t1145 = (v24058 - v24032)
  t1146 = (v24040 & 0xfffff)
  t1147 = (v24067 & 0xfffff)
  t1148 = extract<31:0>(v24043)
  t1149 = (v24123 >> 0x14)
  t1150 = (v24032 >> 0x13)
  t1151 = (v24098 - v24106)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412ece90: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142477966: mov rbp, rsp
    rbp = v2770;

    // 0x142477970: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x142477978: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x142477987: sub rax, r14
    rax = t1;

    // 0x14247798a: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1424779c4: mov r13, rdx
    r13 = v2866;

    // 0x142477a0f: mov rdi, rcx
    rdi = v2925;

    // 0x142477a12: mov r9, rcx
    r9 = v2925;

    // 0x142477a15: xor rdi, rsi
    rdi = v2929;

    // 0x142477a1c: mov rcx, rdi
    rcx = v2942;

    // 0x142477a23: mov r8, rdi
    r8 = v2942;

    // 0x142477a34: mov r15, r8
    r15 = v2978;

    // 0x142477a41: mov rdi, r9
    rdi = v2933;

    // 0x142477a44: mov rbx, r9
    rbx = v2933;

    // 0x142477a47: xor rdi, r8
    rdi = v2984;

    // 0x142477a4e: mov rcx, rdi
    rcx = v2997;

    // 0x142477a55: mov rsi, rdi
    rsi = v2997;

    // 0x142477a6c: mov r10, rbx
    r10 = v2988;

    // 0x142477a76: xor r10, r9
    r10 = v3033;

    // 0x142477a7d: mov rcx, r10
    rcx = v3055;

    // 0x142477a84: mov rdi, r10
    rdi = v3055;

    // 0x142477aa3: mov r9, rbx
    r9 = v2988;

    // 0x142477aa6: xor r9, r8
    r9 = v3099;

    // 0x142477aad: mov rcx, r9
    rcx = v3110;

    // 0x142477ab4: mov r10, r9
    r10 = v3110;

    // 0x142477ad3: mov r13, rax
    r13 = v3170;

    // 0x142477b06: mov r9, rdx
    r9 = v3245;

    // 0x142477b4d: mov r15, r11
    r15 = v2794;

    // 0x142477b50: mov r8, r11
    r8 = v2794;

    // 0x142477b53: xor r8, rsi
    r8 = v3323;

    // 0x142477b5a: mov rcx, r8
    rcx = v3336;

    // 0x142477b61: mov rdi, r8
    rdi = v3336;

    // 0x142477b86: mov rsi, r11
    rsi = v2794;

    // 0x142477b89: xor rsi, rdx
    rsi = v3394;

    // 0x142477b90: mov rcx, rsi
    rcx = v3405;

    // 0x142477b97: mov rax, rsi
    rax = v3405;

    // 0x142477ba8: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x142477bbe: xor rdx, r14
    rdx = t2;

    // 0x142477be1: sub rcx, rdx
    rcx = t3;

    // 0x142477beb: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142477bf0: add rdx, rcx
    rdx = t4;

    // 0x142477c04: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2806;

    // 0x142477c40: mov r8, r15
    r8 = v3325;

    // 0x142477c43: xor r8, rdi
    r8 = v3602;

    // 0x142477c4a: mov rcx, r8
    rcx = v3613;

    // 0x142477c51: mov r9, r8
    r9 = v3613;

    // 0x142477c7f: mov r10, rdi
    r10 = v3688;

    // 0x142477c93: mov r8, r15
    r8 = v3325;

    // 0x142477c96: xor r8, rdi
    r8 = v3703;

    // 0x142477c9d: mov rcx, r8
    rcx = v3714;

    // 0x142477ca4: mov r9, r8
    r9 = v3714;

    // 0x142477ccf: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142477cda: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142477ce6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142477cf5: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142477d13: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142477d40: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142477d70: imul rax, r10
    rax = v3937;

    // 0x142477d84: mov r9, qword ptr [rbp - 0x48]
    r9 = v3157;

    // 0x142477d8c: add rax, rdx
    rax = v3961;

    // 0x142477dbe: imul rdx, r10
    rdx = v4017;

    // 0x142477dcf: add rdx, rcx
    rdx = v4039;

    // 0x142477e04: imul rdx, r10
    rdx = v4093;

    // 0x142477e15: add rdx, rcx
    rdx = v4115;

    // 0x142477e4a: imul rdx, r10
    rdx = v4169;

    // 0x142477e5b: add rdx, rcx
    rdx = v4191;

    // 0x142477e8d: imul rdx, r10
    rdx = v4245;

    // 0x142477e9e: add rdx, rcx
    rdx = v4267;

    // 0x142477ed0: imul rdx, r10
    rdx = v4321;

    // 0x142477ee1: add rdx, rcx
    rdx = v4343;

    // 0x142477f02: mov rsi, r11
    rsi = v3550;

    // 0x142477f12: mov rax, r12
    rax = v3935;

    // 0x142477f15: sub rax, r15
    rax = v4399;

    // 0x142477f18: imul rax, r10
    rax = v4401;

    // 0x142477f1c: mov rdx, rdi
    rdx = v3943;

    // 0x142477f1f: sub rdx, r15
    rdx = v4413;

    // 0x142477f25: add rax, r15
    rax = v4409;

    // 0x142477f3a: mov rdx, r15
    rdx = v3325;

    // 0x142477f47: mov r14, r15
    r14 = v3325;

    // 0x142477f60: or r8, rax
    r8 = v4467;

    // 0x142477f66: imul r12, r10
    r12 = v4526;

    // 0x142477f9f: or rcx, rax
    rcx = v4595;

    // 0x142477fa2: mov rbx, rcx
    rbx = v4638;

    // 0x142477fa5: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v4137;

    // 0x142477fae: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4061;

    // 0x142478010: imul rsi, r10
    rsi = v4797;

    // 0x14247801b: mov r13, r10
    r13 = v3928;

    // 0x1424780d4: or r12, rax
    r12 = v5097;

    // 0x142478108: add rcx, rdx
    rcx = v5163;

    // 0x14247810b: mov r14, qword ptr [rbp - 0x18]
    r14 = v4213;

    // 0x142478129: imul r8, r13
    r8 = v5219;

    // 0x142478145: mov rsi, r14
    rsi = v5186;

    // 0x14247814d: mov rdx, rcx
    rdx = v5178;

    // 0x14247818b: mov r9, rdx
    r9 = v5275;

    // 0x1424781b3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4554;

    // 0x1424781ba: mov r13, qword ptr [rbp - 0x80]
    r13 = v5044;

    // 0x1424781cc: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4645;

    // 0x1424781d3: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4805;

    // 0x1424781de: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5001;

    // 0x142478210: mov rax, qword ptr [rbp - 0xa8]
    rax = v4851;

    // 0x14247823d: mov r13, qword ptr [rbp - 0x108]
    r13 = v3325;

    // 0x142478259: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4476;

    // 0x142478264: or rsi, rdx
    rsi = v5615;

    // 0x142478267: mov r8, qword ptr [rbp - 0x30]
    r8 = v4289;

    // 0x14247826e: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3985;

    // 0x14247827a: mov r15, r8
    r15 = v5654;

    // 0x14247827d: mov rax, rdi
    rax = v5658;

    // 0x14247828e: imul r9, qword ptr [rbp - 0x68]
    r9 = v5693;

    // 0x1424782e6: mov r8, r15
    r8 = v5677;

    // 0x1424782ef: mov r12, rdx
    r12 = v5819;

    // 0x14247834c: mov rax, qword ptr [rbp - 0xe0]
    rax = v5249;

    // 0x142478353: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5554;

    // 0x142478394: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4476;

    // 0x14247839f: or rsi, rax
    rsi = v6044;

    // 0x1424783a2: mov rax, qword ptr [rbp - 0xc0]
    rax = v2806;

    // 0x1424783b7: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2792;

    // 0x1424783be: shr r8, 2
    r8 = t5;

    // 0x1424783c2: imul r8d, ecx
    r8 = t6;

    // 0x1424783c6: mov rax, qword ptr [rbp - 0x58]
    rax = v4365;

    // 0x1424783d1: lea ecx, [rax + r8]
    rcx = t6;

    // 0x1424783d5: mov r9, r8
    r9 = v6112;

    // 0x1424783d8: mov r11, rax
    r11 = v6116;

    // 0x1424783db: mov r8d, ecx
    r8 = t6;

    // 0x1424783de: sub ecx, edi
    rcx = t6;

    // 0x1424783e3: mov r10, rax
    r10 = v6151;

    // 0x1424783ed: mov edx, r9d
    rdx = t6;

    // 0x1424783f0: shr edx, 0x11
    rdx = t7;

    // 0x1424783fa: mov rbx, r11
    rbx = v6139;

    // 0x142478403: mov eax, r9d
    rax = t6;

    // 0x142478406: mov r11, r9
    r11 = v6137;

    // 0x142478410: shr eax, 0x10
    rax = t8;

    // 0x14247841b: lea r9d, [r10 + rdx]
    r9 = t7;

    // 0x14247841f: sub r9d, edi
    r9 = t7;

    // 0x14247842c: mov rax, qword ptr [rbp - 0x68]
    rax = v3928;

    // 0x142478430: imul rdi, rax
    rdi = v6259;

    // 0x14247843b: mov r10, r14
    r10 = v6273;

    // 0x142478455: mov ebx, r11d
    rbx = t6;

    // 0x142478458: and ebx, r15d
    rbx = t9;

    // 0x14247845b: and r8d, r15d
    r8 = t10;

    // 0x14247845e: mov r11d, ecx
    r11 = t6;

    // 0x142478461: and r11d, r15d
    r11 = t11;

    // 0x142478469: mov r15d, ecx
    r15 = t6;

    // 0x14247846c: and r15d, 0x3a46
    r15 = t12;

    // 0x142478473: add r15d, r15d
    r15 = t13;

    // 0x142478476: mov r12d, ecx
    r12 = t6;

    // 0x14247847f: add r12d, r13d
    r12 = t14;

    // 0x142478482: and r12d, edx
    r12 = t15;

    // 0x142478485: neg r15d
    r15 = t16;

    // 0x14247848b: adc r9w, 0
    r9 = t17;

    // 0x142478490: mov ebx, r11d
    rbx = t11;

    // 0x142478493: shr ebx, 0x10
    rbx = t18;

    // 0x142478499: sbb r9w, 0
    r9 = t17;

    // 0x14247849e: add ecx, r15d
    rcx = t19;

    // 0x1424784a1: add ecx, 0x13a46
    rcx = t20;

    // 0x1424784a7: lea ebx, [rbx + r9*2]
    rbx = t21;

    // 0x1424784ab: and ebx, 0xa79
    rbx = t22;

    // 0x1424784b1: and ecx, edx
    rcx = t23;

    // 0x1424784b6: adc bx, 0
    rbx = t24;

    // 0x1424784c1: adc r9w, 0
    r9 = t25;

    // 0x1424784c6: sub r9d, ebx
    r9 = t26;

    // 0x1424784c9: shl r9d, 0x11
    r9 = t27;

    // 0x1424784cd: add ecx, r9d
    rcx = t28;

    // 0x1424784d0: add ecx, 0x8a780000
    rcx = t29;

    // 0x1424784e4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2806;

    // 0x1424784ee: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3815;

    // 0x1424784f5: mov rsi, r11
    rsi = v6558;

    // 0x1424784f8: mov rbx, r14
    rbx = v6273;

    // 0x142478523: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3325;

    // 0x14247853f: mov r8, qword ptr [rbp - 0x60]
    r8 = v4476;

    // 0x14247854b: or r8, rdi
    r8 = v6615;

    // 0x142478555: mov rdi, r9
    rdi = v6654;

    // 0x14247856f: imul rdi, rax
    rdi = v6658;

    // 0x142478576: mov r8, r10
    r8 = v6690;

    // 0x142478590: mov r10, r9
    r10 = v6709;

    // 0x1424785b1: mov rbx, rax
    rbx = v6748;

    // 0x1424785b4: xor rbx, r11
    rbx = v6750;

    // 0x1424785bb: mov rcx, rbx
    rcx = v6761;

    // 0x1424785c2: mov r10, rbx
    r10 = v6761;

    // 0x1424785c9: shr r10, cl
    r10 = v6776;

    // 0x1424785d6: mov r12, rax
    r12 = v6748;

    // 0x1424785d9: xor r12, r15
    r12 = v6790;

    // 0x1424785e0: mov rcx, r12
    rcx = v6801;

    // 0x1424785e7: mov r13, r12
    r13 = v6801;

    // 0x142478602: mov r12, r13
    r12 = v6848;

    // 0x14247861c: mov r13, rax
    r13 = v6748;

    // 0x142478626: mov rbx, rax
    rbx = v6748;

    // 0x142478629: xor rbx, r10
    rbx = v6870;

    // 0x142478630: mov rcx, rbx
    rcx = v6894;

    // 0x142478637: mov r15, rbx
    r15 = v6894;

    // 0x14247864b: mov rax, r12
    rax = v6859;

    // 0x142478662: mov r12, qword ptr [rbp - 0x120]
    r12 = v2898;

    // 0x142478669: imul r8, r12
    r8 = v6698;

    // 0x14247866f: or rcx, r11
    rcx = v6863;

    // 0x14247867f: mov r11, r13
    r11 = v6872;

    // 0x142478682: xor r11, r10
    r11 = v6985;

    // 0x142478689: mov rcx, r11
    rcx = v6996;

    // 0x142478690: mov r15, r11
    r15 = v6996;

    // 0x1424786d2: imul r9, rax
    r9 = v6740;

    // 0x1424786dc: mov r9, qword ptr [rbp - 0x100]
    r9 = v2866;

    // 0x1424786e7: add r8, rcx
    r8 = v7113;

    // 0x14247870b: mov r10, qword ptr [rbp - 0x168]
    r10 = v3828;

    // 0x142478725: imul rdi, r12
    rdi = v7184;

    // 0x142478760: add rsi, r8
    rsi = v7249;

    // 0x142478784: mov rax, qword ptr [rbp - 0xa8]
    rax = v6709;

    // 0x14247878f: imul rsi, qword ptr [rbp - 0x68]
    rsi = v7301;

    // 0x14247879b: mov rax, qword ptr [rbp - 0xb0]
    rax = v3815;

    // 0x1424787bd: add r9, rcx
    r9 = v7354;

    // 0x1424787c7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4365;

    // 0x1424787ce: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4213;

    // 0x1424787d8: mov rax, qword ptr [rbp - 0x118]
    rax = v4061;

    // 0x1424787ef: mov rax, qword ptr [rbp - 0x30]
    rax = v4289;

    // 0x14247880f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3985;

    // 0x142478823: mov rax, qword ptr [rbp - 0xf8]
    rax = v4137;

    // 0x142478875: mov rax, qword ptr [rbp - 0x88]
    rax = v5178;

    // 0x14247888b: mov rax, qword ptr [rbp - 0xd8]
    rax = v6137;

    // 0x142478892: lea edi, [rsi + rax]
    rdi = t6;

    // 0x142478895: sub edi, ebx
    rdi = t6;

    // 0x1424788a3: mov eax, edi
    rax = t6;

    // 0x1424788a5: sub eax, esi
    rax = t6;

    // 0x1424788a7: mov r10d, eax
    r10 = t6;

    // 0x1424788aa: and eax, 0x7fffcce6
    rax = t30;

    // 0x1424788af: add eax, eax
    rax = t31;

    // 0x1424788b3: lea edx, [rdi + rsi]
    rdx = t6;

    // 0x1424788b6: add edx, 0x1cce6
    rdx = t32;

    // 0x1424788bc: mov ebx, edx
    rbx = t32;

    // 0x1424788be: sub edx, eax
    rdx = t33;

    // 0x1424788d2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4716;

    // 0x1424788e1: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5819;

    // 0x1424788e8: mov r11, qword ptr [rbp - 0x180]
    r11 = v6151;

    // 0x142478905: mov r8, r13
    r8 = v7428;

    // 0x142478912: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7474;

    // 0x142478925: mov r13, qword ptr [rbp - 0x30]
    r13 = v7570;

    // 0x142478937: mov r13, qword ptr [rbp - 0x18]
    r13 = v7637;

    // 0x142478948: mov r13, qword ptr [rbp - 8]
    r13 = v7675;

    // 0x142478953: and edi, esi
    rdi = t34;

    // 0x142478969: and r10d, esi
    r10 = t35;

    // 0x142478973: and ebx, esi
    rbx = t36;

    // 0x142478991: mov rsi, r8
    rsi = v7925;

    // 0x1424789b5: mov rcx, rsi
    rcx = v8205;

    // 0x1424789bc: mov rsi, r11
    rsi = v7883;

    // 0x1424789ea: mov r12, qword ptr [rbp - 0x30]
    r12 = v7966;

    // 0x142478a41: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5819;

    // 0x142478a4d: mov rdx, r12
    rdx = v8297;

    // 0x142478aa5: mov rsi, qword ptr [rbp - 8]
    rsi = v8027;

    // 0x142478ab2: mov rax, qword ptr [rbp - 0x98]
    rax = v5841;

    // 0x142478abe: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7995;

    // 0x142478b25: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v7893;

    // 0x142478b65: mov r10, qword ptr [rbp - 8]
    r10 = v8816;

    // 0x142478b76: mov r14, qword ptr [rbp - 0x40]
    r14 = v6174;

    // 0x142478b7a: add r14d, dword ptr [rbp - 0xe8]
    r14 = t7;

    // 0x142478b81: add r14d, esi
    r14 = t7;

    // 0x142478b84: add r14d, r13d
    r14 = t7;

    // 0x142478b87: add r14d, dword ptr [rbp - 0x13c]
    r14 = t7;

    // 0x142478b8e: sub r14d, r11d
    r14 = t7;

    // 0x142478b98: add r14d, r10d
    r14 = t7;

    // 0x142478b9e: sub r14d, r15d
    r14 = t7;

    // 0x142478ba7: sub r14d, esi
    r14 = t7;

    // 0x142478bad: add r14d, r9d
    r14 = t7;

    // 0x142478bb4: sub r14d, r13d
    r14 = t7;

    // 0x142478bbb: sub r14d, r9d
    r14 = t7;

    // 0x142478bbe: add r14d, edx
    r14 = t7;

    // 0x142478bc1: sub r14d, r8d
    r14 = t7;

    // 0x142478bc4: sub r14d, r12d
    r14 = t7;

    // 0x142478bca: add r14d, edx
    r14 = t7;

    // 0x142478bcd: sub r14d, edi
    r14 = t7;

    // 0x142478bd4: sub r14d, r11d
    r14 = t7;

    // 0x142478bd7: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8074;

    // 0x142478bdb: mov r15d, dword ptr [rbp - 0x140]
    r15 = t34;

    // 0x142478be5: adc r14w, 0
    r14 = t37;

    // 0x142478c16: sub r14d, ecx
    r14 = t38;

    // 0x142478c2c: mov esi, dword ptr [rbp - 0x110]
    rsi = t35;

    // 0x142478c32: mov edx, esi
    rdx = t35;

    // 0x142478c34: shr edx, 0x10
    rdx = t39;

    // 0x142478c3a: sbb r14w, cx
    r14 = t40;

    // 0x142478c3e: sub r14d, eax
    r14 = t41;

    // 0x142478c41: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7818;

    // 0x142478c4a: and ecx, eax
    rcx = t42;

    // 0x142478c50: lea eax, [rdx + r14*2]
    rax = t43;

    // 0x142478c54: and eax, 0x6d2b
    rax = t44;

    // 0x142478c59: mov edx, dword ptr [rbp - 0x6c]
    rdx = t36;

    // 0x142478c5e: adc ax, 0
    rax = t45;

    // 0x142478c64: adc r14w, 0
    r14 = t46;

    // 0x142478c69: sub r14d, eax
    r14 = t47;

    // 0x142478c76: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2806;

    // 0x142478c8d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6709;

    // 0x142478c9e: mov r12, qword ptr [rbp - 0x68]
    r12 = v3928;

    // 0x142478ca2: imul rcx, r12
    rcx = v9438;

    // 0x142478cb8: mov r9, rdx
    r9 = v9480;

    // 0x142478cc5: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2988;

    // 0x142478ccc: xor rsi, rdx
    rsi = v9490;

    // 0x142478cd3: mov rcx, rsi
    rcx = v9501;

    // 0x142478cda: mov r8, rsi
    r8 = v9501;

    // 0x142478ce4: add r9, rax
    r9 = v9488;

    // 0x142478d07: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3325;

    // 0x142478d0e: xor rdx, rax
    rdx = v9578;

    // 0x142478d15: mov rcx, rdx
    rcx = v9589;

    // 0x142478d1c: mov rsi, rdx
    rsi = v9589;

    // 0x142478d4d: mov r11, qword ptr [rbp - 0x120]
    r11 = v2898;

    // 0x142478d5a: mov r13, rdi
    r13 = v9417;

    // 0x142478d67: sub rax, rcx
    rax = v9674;

    // 0x142478d71: imul rax, rdx
    rax = v9676;

    // 0x142478d75: add rax, rcx
    rax = v9697;

    // 0x142478d78: mov rdx, rsi
    rdx = v9629;

    // 0x142478d88: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4137;

    // 0x142478d8f: mov r10, rbx
    r10 = v9721;

    // 0x142478d92: xor r10, r8
    r10 = v9719;

    // 0x142478d99: mov rcx, r10
    rcx = v9732;

    // 0x142478da0: mov rsi, r10
    rsi = v9732;

    // 0x142478dc8: mov r8, rbx
    r8 = v9721;

    // 0x142478dcb: xor r8, rdx
    r8 = v9782;

    // 0x142478dd2: mov rcx, r8
    rcx = v9793;

    // 0x142478dd9: mov r10, r8
    r10 = v9793;

    // 0x142478dea: shl r14d, 0x11
    r14 = t48;

    // 0x142478e3a: mov r8, rbx
    r8 = v9721;

    // 0x142478e3d: xor r8, rdx
    r8 = v9933;

    // 0x142478e44: mov rcx, r8
    rcx = v9944;

    // 0x142478e4b: mov r10, r8
    r10 = v9944;

    // 0x142478e8d: mov r10, rbx
    r10 = v9721;

    // 0x142478e90: mov r12, rbx
    r12 = v9721;

    // 0x142478e93: xor r10, r8
    r10 = v10028;

    // 0x142478e9a: mov rcx, r10
    rcx = v10041;

    // 0x142478ea1: mov r11, r10
    r11 = v10041;

    // 0x142478ed2: mov r9, rcx
    r9 = v10111;

    // 0x142478edf: mov r10, r12
    r10 = v10032;

    // 0x142478ee2: xor r10, r8
    r10 = v10120;

    // 0x142478ee9: mov rcx, r10
    rcx = v10131;

    // 0x142478ef0: mov r11, r10
    r11 = v10131;

    // 0x142478f12: add rdi, rax
    rdi = v9701;

    // 0x142478f15: mov rax, r11
    rax = v10189;

    // 0x142478f2c: add rdx, rdi
    rdx = v10207;

    // 0x142478f39: mov r14, qword ptr [rbp - 0xe0]
    r14 = v6748;

    // 0x142478f40: mov rsi, r14
    rsi = v10249;

    // 0x142478f43: xor rsi, rax
    rsi = v10247;

    // 0x142478f4a: mov rcx, rsi
    rcx = v10260;

    // 0x142478f51: mov r8, rsi
    r8 = v10260;

    // 0x142478f69: mov rcx, r8
    rcx = v10300;

    // 0x142478f76: mov r8, qword ptr [rbp - 0x100]
    r8 = v2866;

    // 0x142478f9b: mov rax, rcx
    rax = v10307;

    // 0x142478fa1: sub rax, rbx
    rax = v10360;

    // 0x142478fae: mov r11, r14
    r11 = v10249;

    // 0x142478fb1: xor r11, r10
    r11 = v10376;

    // 0x142478fb8: mov rcx, r11
    rcx = v10387;

    // 0x142478fbf: mov rdi, r11
    rdi = v10387;

    // 0x142478fe7: mov r11, r14
    r11 = v10249;

    // 0x142478fea: xor r11, r10
    r11 = v10437;

    // 0x142478ff1: mov rcx, r11
    rcx = v10448;

    // 0x142478ff8: mov rax, r11
    rax = v10448;

    // 0x142479009: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7057;

    // 0x142479014: mov r12, r8
    r12 = v10322;

    // 0x142479040: mov r10, r14
    r10 = v10249;

    // 0x142479043: xor r10, rdi
    r10 = v10547;

    // 0x14247904a: mov rcx, r10
    rcx = v10558;

    // 0x142479051: mov r11, r10
    r11 = v10558;

    // 0x142479085: mov r11, r14
    r11 = v10249;

    // 0x142479088: xor r11, rdi
    r11 = v10631;

    // 0x14247908f: mov rcx, r11
    rcx = v10642;

    // 0x142479096: mov r10, r11
    r10 = v10642;

    // 0x14247909d: shr r10, cl
    r10 = v10657;

    // 0x1424790aa: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v7127;

    // 0x1424790b1: mov r9, qword ptr [rbp - 0x198]
    r9 = v7261;

    // 0x1424790de: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9343;

    // 0x1424790e2: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9834;

    // 0x1424790e6: lea edi, [rdi + rcx - 0x12d60000]
    rdi = t49;

    // 0x142479104: xor r14, r10
    r14 = v10757;

    // 0x14247910b: mov rcx, r14
    rcx = v10766;

    // 0x142479112: mov rsi, r14
    rsi = v10766;

    // 0x142479126: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v7366;

    // 0x14247913f: mov rax, rsi
    rax = v10817;

    // 0x142479145: sub rax, rbx
    rax = v10837;

    // 0x142479148: sub rax, r13
    rax = v10845;

    // 0x14247915f: add rdx, rbx
    rdx = v10871;

    // 0x142479162: add rdx, r13
    rdx = v10879;

    // 0x142479184: add rax, rcx
    rax = v10897;

    // 0x14247919d: add rsi, qword ptr [rbp - 0x1d8]
    rsi = v3469;

    // 0x1424791a4: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v3445;

    // 0x1424791ab: mov rcx, r10
    rcx = v10962;

    // 0x1424791ae: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x1424791b5: and rcx, rax
    rcx = t50;

    // 0x1424791b8: add rcx, rcx
    rcx = t51;

    // 0x1424791bb: lea r11, [r10 + rax]
    r11 = t52;

    // 0x1424791bf: mov r8, r11
    r8 = v10983;

    // 0x1424791c2: sub r11, rcx
    r11 = t53;

    // 0x1424791c5: mov rdx, rax
    rdx = v10966;

    // 0x1424791c8: shr rax, 0x29
    rax = t54;

    // 0x1424791cc: mov rdi, r10
    rdi = v10962;

    // 0x1424791cf: shr rdi, 0x29
    rdi = t55;

    // 0x1424791d3: and edi, eax
    rdi = t56;

    // 0x1424791d5: mov rcx, qword ptr [rbp - 8]
    rcx = v10160;

    // 0x1424791d9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v9876;

    // 0x1424791dd: or rcx, rbx
    rcx = v11023;

    // 0x1424791e7: mov r12, qword ptr [rbp - 0x48]
    r12 = v9684;

    // 0x1424791f2: mov r9, qword ptr [rbp - 0x128]
    r9 = v3529;

    // 0x1424791f9: imul rcx, r9
    rcx = v11063;

    // 0x1424791fd: add rsi, rcx
    rsi = t57;

    // 0x14247920a: mov r13, r10
    r13 = v10962;

    // 0x14247920d: and r13, r14
    r13 = t58;

    // 0x142479210: and r8, r14
    r8 = t59;

    // 0x142479213: mov rax, r10
    rax = v10962;

    // 0x142479216: shr rax, 0x2a
    rax = t60;

    // 0x14247921a: shr rdx, 0x2a
    rdx = t61;

    // 0x142479221: adc edx, eax
    rdx = t62;

    // 0x142479223: and r11, r14
    r11 = t63;

    // 0x142479229: sbb edx, edi
    rdx = t64;

    // 0x142479235: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9530;

    // 0x142479244: shl rdx, 0x2a
    rdx = t65;

    // 0x142479248: or rdx, r11
    rdx = t66;

    // 0x14247924b: mov rdi, qword ptr [rbp - 0x1f0]
    rdi = v3508;

    // 0x142479252: add rdi, rdx
    rdi = t67;

    // 0x142479255: sub rdi, rcx
    rdi = t68;

    // 0x142479258: mov rax, r9
    rax = v11063;

    // 0x14247925e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v10341;

    // 0x142479269: add rsi, rdi
    rsi = v11069;

    // 0x14247926c: sub rax, rdi
    rax = v11199;

    // 0x14247926f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10490;

    // 0x142479273: or rcx, qword ptr [rbp - 0xb8]
    rcx = v10907;

    // 0x14247927e: mov rdi, rcx
    rdi = v11231;

    // 0x142479281: add rax, rsi
    rax = v11213;

    // 0x14247928b: mov rcx, qword ptr [rbp - 0x208]
    rcx = v3265;

    // 0x142479299: mov rax, qword ptr [rbp - 0x200]
    rax = v3294;

    // 0x1424792a3: or r9, r12
    r9 = v11043;

    // 0x1424792a6: or r9, rdi
    r9 = v11281;

    // 0x1424792a9: mov r14, rdi
    r14 = v11242;

    // 0x1424792b6: mov r11, qword ptr [rbp - 8]
    r11 = v10160;

    // 0x1424792ba: or rax, r11
    rax = v11315;

    // 0x1424792bd: mov rcx, rax
    rcx = v11324;

    // 0x1424792ca: imul rax, rcx
    rax = v11333;

    // 0x1424792db: imul r12, qword ptr [rbp - 0x1e8]
    r12 = v3802;

    // 0x1424792e3: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3365;

    // 0x1424792ea: mov rax, rsi
    rax = v11353;

    // 0x1424792ed: mov r8, qword ptr [rbp - 0x108]
    r8 = v3325;

    // 0x142479306: add rcx, qword ptr [rbp - 0x170]
    rcx = v2988;

    // 0x142479329: add r8, rdi
    r8 = v11379;

    // 0x14247932f: or r9, r11
    r9 = v11397;

    // 0x142479336: add r9, rcx
    r9 = v11369;

    // 0x142479339: mov rax, qword ptr [rbp - 0xc0]
    rax = v2806;

    // 0x142479348: or rcx, qword ptr [rbp - 0x230]
    rcx = v2836;

    // 0x14247934f: sub r10, rdx
    r10 = t69;

    // 0x142479352: or rcx, r14
    rcx = v11436;

    // 0x142479355: imul rcx, r10
    rcx = v11443;

    // 0x142479359: add rcx, rdx
    rcx = t70;

    // 0x14247935c: mov rax, rsi
    rax = v11353;

    // 0x14247935f: mov rbx, qword ptr [rbp - 0x1f8]
    rbx = v3841;

    // 0x142479386: mov r11, qword ptr [rbp - 0xf8]
    r11 = v4137;

    // 0x14247938d: mov r10, qword ptr [rbp - 0x118]
    r10 = v4061;

    // 0x142479394: add r11, r10
    r11 = v11492;

    // 0x142479397: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v4653;

    // 0x14247939e: add rdx, rdx
    rdx = v11502;

    // 0x1424793a1: mov r8, r11
    r8 = v11494;

    // 0x1424793a4: sub r8, rdx
    r8 = v11512;

    // 0x1424793b9: mov r14, rsi
    r14 = v11539;

    // 0x1424793bc: sub r14, rdx
    r14 = v11541;

    // 0x1424793bf: add r15, rbx
    r15 = v11472;

    // 0x1424793c2: mov rdi, r13
    rdi = v11486;

    // 0x1424793c5: sub rdi, rbx
    rdi = v11559;

    // 0x1424793e1: mov r10, qword ptr [rbp - 0x1c0]
    r10 = v2673;

    // 0x1424793e8: mov r8, qword ptr [rbp - 0x18]
    r8 = v10929;

    // 0x1424793ef: mov r8, qword ptr [rbp - 0x128]
    r8 = v11244;

    // 0x14247941f: or r14, rax
    r14 = v11698;

    // 0x142479434: add rsi, rdi
    rsi = v11723;

    // 0x14247943b: imul rsi, qword ptr [rbp - 0x48]
    rsi = v11727;

    // 0x142479443: add rbx, r13
    rbx = v11743;

    // 0x142479446: imul rbx, qword ptr [rbp - 0xf0]
    rbx = v11751;

    // 0x14247944e: mov rax, qword ptr [rbp - 0x28]
    rax = v11242;

    // 0x142479452: mov r12, qword ptr [rbp - 0xb0]
    r12 = v10341;

    // 0x142479459: or rax, r12
    rax = v11765;

    // 0x142479463: add rsi, r15
    rsi = v11739;

    // 0x142479469: add rsi, r13
    rsi = v11782;

    // 0x14247946c: mov rax, qword ptr [rbp - 0x100]
    rax = v2866;

    // 0x142479478: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2898;

    // 0x142479494: mov rdi, qword ptr [rbp - 0x218]
    rdi = v3688;

    // 0x1424794c2: mov rbx, qword ptr [rbp - 0x60]
    rbx = v10490;

    // 0x1424794d4: imul rcx, rdi
    rcx = v11935;

    // 0x1424794d8: mov rax, rdi
    rax = v11928;

    // 0x1424794e5: mul rdx
    rax = v11943;

    // 0x1424794e8: add rdx, rcx
    rdx = v11937;

    // 0x14247950c: mov rdx, qword ptr [rbp - 0x220]
    rdx = v3880;

    // 0x142479517: mov rsi, qword ptr [rbp - 0x228]
    rsi = v3867;

    // 0x142479525: add rdx, rsi
    rdx = v11997;

    // 0x142479528: add rdx, rcx
    rdx = v11991;

    // 0x142479543: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3365;

    // 0x14247955c: mov r8, qword ptr [rbp - 0x238]
    r8 = v3854;

    // 0x142479583: add rsi, r8
    rsi = v12058;

    // 0x142479586: sub rdi, r8
    rdi = t71;

    // 0x142479589: mov r9, qword ptr [rbp - 0x240]
    r9 = v3893;

    // 0x142479590: lea rcx, [rdi + r9]
    rcx = t72;

    // 0x142479594: mov r14, qword ptr [rbp - 0x40]
    r14 = v11045;

    // 0x142479598: imul rcx, r14
    rcx = v12094;

    // 0x14247959c: add rsi, rcx
    rsi = t73;

    // 0x14247959f: sub rdi, rcx
    rdi = t74;

    // 0x1424795a2: mov r11, qword ptr [rbp - 0xe0]
    r11 = v6748;

    // 0x1424795a9: lea rcx, [rdi + r11]
    rcx = v12110;

    // 0x1424795bb: imul r9, r8
    r9 = t75;

    // 0x1424795bf: add r11, rdi
    r11 = v12110;

    // 0x1424795c2: add r9, rdi
    r9 = t76;

    // 0x1424795c9: add rsi, rcx
    rsi = v12102;

    // 0x1424795cc: sub r11, rcx
    r11 = v12132;

    // 0x1424795cf: sub r9, rcx
    r9 = v12140;

    // 0x1424795d6: add rsi, r11
    rsi = v12152;

    // 0x1424795d9: sub r9, r11
    r9 = v12168;

    // 0x1424795dc: mov r11, qword ptr [rbp - 0xb8]
    r11 = v10907;

    // 0x1424795e7: add r9, rsi
    r9 = v12180;

    // 0x1424795fb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9560;

    // 0x142479602: imul rcx, qword ptr [rbp - 0x48]
    rcx = v12225;

    // 0x14247960a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9629;

    // 0x142479623: add rsi, rcx
    rsi = v12237;

    // 0x142479626: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10189;

    // 0x142479642: add rcx, rsi
    rcx = v12269;

    // 0x142479645: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10300;

    // 0x142479660: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10817;

    // 0x142479667: sub rdi, rsi
    rdi = v12335;

    // 0x14247966a: mov r8, rdi
    r8 = v12343;

    // 0x142479685: add rcx, rsi
    rcx = v12367;

    // 0x142479695: add rsi, rdi
    rsi = v12385;

    // 0x1424796a9: add rcx, rdx
    rcx = v12412;

    // 0x1424796ac: imul rcx, r14
    rcx = v12414;

    // 0x1424796c4: sub rdx, rsi
    rdx = v12426;

    // 0x1424796d9: add rax, qword ptr [rbp - 0x168]
    rax = v3828;

    // 0x1424796e3: add rax, rsi
    rax = v12478;

    // 0x1424796e6: add rax, rdi
    rax = v12486;

    // 0x1424796fa: mov r12, r10
    r12 = v11627;

    // 0x142479704: pop rbp
    rbp = v2057;

    // 0x1427b0bf9: mov rbp, rsp
    rbp = v12535;

    // 0x1427b0c03: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1427b0c0b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v11415;

    // 0x1427b0c1a: mov rax, r13
    rax = v12557;

    // 0x1427b0c20: mov r11, qword ptr [r12 + 0x198]
    r11 = v12393;

    // 0x1427b0c38: mov rdi, rax
    rdi = v12565;

    // 0x1427b0c52: mov r9, rsi
    r9 = v12559;

    // 0x1427b0c55: xor r9, r8
    r9 = v12604;

    // 0x1427b0c5c: mov rcx, r9
    rcx = v12615;

    // 0x1427b0c63: mov rdx, r9
    rdx = v12615;

    // 0x1427b0c77: mov rbx, rsi
    rbx = v12559;

    // 0x1427b0c7a: xor rbx, r10
    rbx = v12644;

    // 0x1427b0c81: mov rcx, rbx
    rcx = v12655;

    // 0x1427b0c88: mov r14, rbx
    r14 = v12655;

    // 0x1427b0c8f: shr r14, cl
    r14 = v12670;

    // 0x1427b0cc1: mov r9, rsi
    r9 = v12559;

    // 0x1427b0cc4: xor r9, rdx
    r9 = v12722;

    // 0x1427b0ccb: mov rcx, r9
    rcx = v12744;

    // 0x1427b0cd2: mov r10, r9
    r10 = v12744;

    // 0x1427b0d10: mov r9, rsi
    r9 = v12559;

    // 0x1427b0d13: xor r9, r8
    r9 = v12838;

    // 0x1427b0d1a: mov rcx, r9
    rcx = v12849;

    // 0x1427b0d21: mov r10, r9
    r10 = v12849;

    // 0x1427b0d57: mov r8, rcx
    r8 = v12920;

    // 0x1427b0d83: mov r9, rdx
    r9 = v12977;

    // 0x1427b0d8d: mov rsi, rcx
    rsi = v12981;

    // 0x1427b0d90: mov r10, rcx
    r10 = v12981;

    // 0x1427b0d96: mov rdx, rsi
    rdx = v12987;

    // 0x1427b0d9d: sub rdx, rax
    rdx = v12995;

    // 0x1427b0da0: add rax, r15
    rax = v12561;

    // 0x1427b0da3: imul rdx, r9
    rdx = v13008;

    // 0x1427b0dab: mov rcx, qword ptr [r12]
    rcx = v11629;

    // 0x1427b0db6: mov rcx, qword ptr [r12 + 8]
    rcx = v11642;

    // 0x1427b0dc2: mov rcx, qword ptr [r12 + 0x30]
    rcx = v11349;

    // 0x1427b0dda: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1427b0de9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1427b0df8: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1427b0e07: mov rcx, qword ptr [r12 + 0x128]
    rcx = v11802;

    // 0x1427b0e16: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1427b0e22: mov rcx, qword ptr [r12 + 0x168]
    rcx = v12014;

    // 0x1427b0e31: mov rcx, qword ptr [r12 + 0x160]
    rcx = v12001;

    // 0x1427b0e40: mov rcx, qword ptr [r12 + 0x170]
    rcx = v12202;

    // 0x1427b0e6d: mov rax, qword ptr [rdx + rax]
    rax = v2673;

    // 0x1427b0e96: mov r8, rsi
    r8 = v12987;

    // 0x1427b0e99: sub r8, rdx
    r8 = v13265;

    // 0x1427b0e9c: imul r8, r9
    r8 = v13267;

    // 0x1427b0ea0: lea rax, [rdx + r15]
    rax = v12561;

    // 0x1427b0ecb: sub r9, rdx
    r9 = v13317;

    // 0x1427b0eeb: mov r8, r10
    r8 = v12985;

    // 0x1427b0eee: mov rsi, r10
    rsi = v12985;

    // 0x1427b0ef4: mov r10, r8
    r10 = v13364;

    // 0x1427b0f18: add r9, r14
    r9 = v13407;

    // 0x1427b0f5b: mov rax, qword ptr [rdx + rax]
    rax = v2673;

    // 0x1427b0f8e: mov rdx, r8
    rdx = v13364;

    // 0x1427b0fa8: add rax, r9
    rax = v13578;

    // 0x1427b0fe7: mov rdx, r8
    rdx = v13364;

    // 0x1427b1001: add rax, r9
    rax = v13670;

    // 0x1427b1039: mov rdx, rsi
    rdx = v13362;

    // 0x1427b103c: mov r14, qword ptr [rbp - 0xb0]
    r14 = v13104;

    // 0x1427b105d: add rax, r9
    rax = v13761;

    // 0x1427b106a: movdqu xmm0, xmmword ptr [rdx + rax]
    zmm0 = 0x363aaaf2363aaaf2363aaaf2363aaaf2;

    // 0x1427b107c: mov rdx, r8
    rdx = v13364;

    // 0x1427b1096: add rax, r9
    rax = v13814;

    // 0x1427b10aa: mov rdx, r8
    rdx = v13364;

    // 0x1427b10c4: add rax, r9
    rax = v13874;

    // 0x1427b10d8: mov r9, r8
    r9 = v13364;

    // 0x1427b10f9: add rax, r12
    rax = v13945;

    // 0x1427b110d: mov r9, r8
    r9 = v13364;

    // 0x1427b112e: add rax, r12
    rax = v14005;

    // 0x1427b1159: add rax, r9
    rax = v14074;

    // 0x1427b1181: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12920;

    // 0x1427b1199: sub r8, r9
    r8 = v14154;

    // 0x1427b11a9: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12987;

    // 0x1427b11ad: mov rax, rbx
    rax = v14180;

    // 0x1427b11b0: sub rax, r9
    rax = v14182;

    // 0x1427b11ba: lea rdx, [r9 + rcx]
    rdx = v14192;

    // 0x1427b11be: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12979;

    // 0x1427b11c2: imul r10, rdi
    r10 = v14172;

    // 0x1427b11de: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13221;

    // 0x1427b11e7: mov rcx, qword ptr [rbp - 0x40]
    rcx = v13505;

    // 0x1427b11f2: mov r15, rdx
    r15 = v14246;

    // 0x1427b11ff: mov r12, rcx
    r12 = v14257;

    // 0x1427b1224: mov r15, rdx
    r15 = v14246;

    // 0x1427b125e: or rdx, r9
    rdx = v14430;

    // 0x1427b1292: mov r12, qword ptr [rbp - 0x78]
    r12 = v12592;

    // 0x1427b12b7: mov rcx, r11
    rcx = v12573;

    // 0x1427b12bd: sub rax, r8
    rax = v14533;

    // 0x1427b12cd: sub rbx, r8
    rbx = v14180;

    // 0x1427b12d7: lea rax, [r8 + rsi]
    rax = v14567;

    // 0x1427b12db: mov r11, rdi
    r11 = v14196;

    // 0x1427b12de: imul r9, rdi
    r9 = v14551;

    // 0x1427b12ef: mov r13, rbx
    r13 = v14596;

    // 0x1427b12fc: mov rdi, rcx
    rdi = v14531;

    // 0x1427b1309: mov r8, qword ptr [rbp - 0x20]
    r8 = v13143;

    // 0x1427b130d: sub r8, r14
    r8 = t77;

    // 0x1427b1310: sub r8, rax
    r8 = t78;

    // 0x1427b1313: mov r10, r8
    r10 = v14638;

    // 0x1427b1320: add r8, r10
    r8 = t79;

    // 0x1427b1333: imul r8, r11
    r8 = v14650;

    // 0x1427b1337: add rcx, r8
    rcx = t80;

    // 0x1427b1368: mov rbx, qword ptr [rbp - 0x40]
    rbx = v13505;

    // 0x1427b136c: mov r9, rbx
    r9 = v14728;

    // 0x1427b1376: mov rcx, r9
    rcx = v14739;

    // 0x1427b137d: mov rdi, r9
    rdi = v14739;

    // 0x1427b1384: shr rdi, cl
    rdi = v14754;

    // 0x1427b1391: mov r10, rbx
    r10 = v14728;

    // 0x1427b1394: mov r12, rbx
    r12 = v14728;

    // 0x1427b139e: mov rcx, r10
    rcx = v14781;

    // 0x1427b13a5: mov rbx, r10
    rbx = v14781;

    // 0x1427b13c7: imul r15, r11
    r15 = v14843;

    // 0x1427b13d5: mov r10, qword ptr [rbp - 0xa0]
    r10 = v13306;

    // 0x1427b13eb: mov r15, rsi
    r15 = v14567;

    // 0x1427b13f4: mov rdx, rbx
    rdx = v14828;

    // 0x1427b1418: mov rdi, r12
    rdi = v14772;

    // 0x1427b1422: mov rcx, rdi
    rcx = v14951;

    // 0x1427b1429: mov r8, rdi
    r8 = v14951;

    // 0x1427b143d: mov rsi, qword ptr [rbp - 0x80]
    rsi = v13822;

    // 0x1427b1450: mov r9, rdx
    r9 = v14910;

    // 0x1427b146c: mov rdx, rcx
    rdx = v15051;

    // 0x1427b147d: mov rsi, r12
    rsi = v14772;

    // 0x1427b1487: mov rcx, rsi
    rcx = v15077;

    // 0x1427b148e: mov rdi, rsi
    rdi = v15077;

    // 0x1427b14a2: mov r8, qword ptr [rbp - 0x70]
    r8 = v13882;

    // 0x1427b14df: add r14, r15
    r14 = v14895;

    // 0x1427b14e2: mov r13, r14
    r13 = v15201;

    // 0x1427b14ef: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13221;

    // 0x1427b14f3: mov rsi, rdx
    rsi = v15213;

    // 0x1427b14fd: mov rcx, rsi
    rcx = v15224;

    // 0x1427b1504: mov rdi, rsi
    rdi = v15224;

    // 0x1427b151b: mov r9, rdx
    r9 = v15213;

    // 0x1427b1525: mov rcx, r9
    rcx = v15271;

    // 0x1427b152c: mov r8, r9
    r8 = v15271;

    // 0x1427b1533: shr r8, cl
    r8 = v15286;

    // 0x1427b154e: mov r9, rdx
    r9 = v15213;

    // 0x1427b1558: mov rcx, r9
    rcx = v15333;

    // 0x1427b155f: mov r14, r9
    r14 = v15333;

    // 0x1427b1566: shr r14, cl
    r14 = v15348;

    // 0x1427b1597: mov r9, rdx
    r9 = v15213;

    // 0x1427b15a1: mov rcx, r9
    rcx = v15410;

    // 0x1427b15a8: mov r14, r9
    r14 = v15410;

    // 0x1427b15f6: mov rcx, rdx
    rcx = v15517;

    // 0x1427b15fd: mov r9, rdx
    r9 = v15517;

    // 0x1427b1611: mov r10, qword ptr [rbp - 0xa8]
    r10 = v13605;

    // 0x1427b1618: mov r11, qword ptr [rbp - 0x68]
    r11 = v13953;

    // 0x1427b164f: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v12559;

    // 0x1427b1656: mov rsi, rbx
    rsi = v15612;

    // 0x1427b1659: xor rsi, rdx
    rsi = v15610;

    // 0x1427b1660: mov rcx, rsi
    rcx = v15623;

    // 0x1427b1667: mov rdi, rsi
    rdi = v15623;

    // 0x1427b1687: sub rdi, rax
    rdi = v15681;

    // 0x1427b16a1: mov rdi, rbx
    rdi = v15612;

    // 0x1427b16a4: xor rdi, rsi
    rdi = v15710;

    // 0x1427b16ab: mov rcx, rdi
    rcx = v15721;

    // 0x1427b16b2: mov rdx, rdi
    rdx = v15721;

    // 0x1427b16c1: add r12, rax
    r12 = v15688;

    // 0x1427b16d5: mov rsi, rbx
    rsi = v15612;

    // 0x1427b16d8: xor rsi, rax
    rsi = v15773;

    // 0x1427b16df: mov rcx, rsi
    rcx = v15784;

    // 0x1427b16e6: mov rdi, rsi
    rdi = v15784;

    // 0x1427b16f7: mov r9, qword ptr [rbp - 0x10]
    r9 = v12979;

    // 0x1427b16fe: mov r10, qword ptr [rbp - 0x98]
    r10 = v14531;

    // 0x1427b1712: sub rcx, r12
    rcx = v15837;

    // 0x1427b171c: imul rcx, rax
    rcx = v15839;

    // 0x1427b1720: mov r11, rcx
    r11 = v15860;

    // 0x1427b1741: mov rdi, rbx
    rdi = v15612;

    // 0x1427b1744: xor rdi, rsi
    rdi = v15886;

    // 0x1427b174b: mov rcx, rdi
    rcx = v15897;

    // 0x1427b1752: mov r8, rdi
    r8 = v15897;

    // 0x1427b1787: mov rdi, rbx
    rdi = v15612;

    // 0x1427b178a: xor rdi, rsi
    rdi = v15966;

    // 0x1427b1791: mov rcx, rdi
    rcx = v15977;

    // 0x1427b1798: mov r8, rdi
    r8 = v15977;

    // 0x1427b17cd: mov r8, rcx
    r8 = v16051;

    // 0x1427b17de: mov rsi, rbx
    rsi = v15612;

    // 0x1427b17e1: xor rsi, rax
    rsi = v16071;

    // 0x1427b17e8: mov rcx, rsi
    rcx = v16082;

    // 0x1427b17ef: mov rdi, rsi
    rdi = v16082;

    // 0x1427b1807: mov rax, rdi
    rax = v16122;

    // 0x1427b180a: sub rax, r12
    rax = v16140;

    // 0x1427b1828: lea rax, [r11 + r15]
    rax = v15864;

    // 0x1427b1833: add rax, r12
    rax = v16183;

    // 0x1427b184d: mov r8, rbx
    r8 = v15612;

    // 0x1427b1850: xor r8, r9
    r8 = v16214;

    // 0x1427b1857: mov rcx, r8
    rcx = v16225;

    // 0x1427b185e: mov rdx, r8
    rdx = v16225;

    // 0x1427b1872: mov rax, rbx
    rax = v15612;

    // 0x1427b1875: xor rax, r11
    rax = v16254;

    // 0x1427b187c: mov rcx, rax
    rcx = v16265;

    // 0x1427b1883: mov r14, rax
    r14 = v16265;

    // 0x1427b189b: mov rcx, r10
    rcx = v15828;

    // 0x1427b18a7: mov r10, qword ptr [rbp - 0xa0]
    r10 = v13306;

    // 0x1427b18e6: mov r11, rbx
    r11 = v15612;

    // 0x1427b18e9: mov r8, rbx
    r8 = v15612;

    // 0x1427b18ec: xor r8, rax
    r8 = v16396;

    // 0x1427b18f3: mov rcx, r8
    rcx = v16409;

    // 0x1427b18fa: mov r9, r8
    r9 = v16409;

    // 0x1427b190e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v13605;

    // 0x1427b1915: mov rbx, qword ptr [rbp - 0x48]
    rbx = v14024;

    // 0x1427b1948: mov r8, r11
    r8 = v16398;

    // 0x1427b194b: mov rax, r11
    rax = v16398;

    // 0x1427b194e: xor r8, rsi
    r8 = v16501;

    // 0x1427b1955: mov rcx, r8
    rcx = v16514;

    // 0x1427b195c: mov r9, r8
    r9 = v16514;

    // 0x1427b1970: mov r11, qword ptr [rbp - 0x58]
    r11 = v14082;

    // 0x1427b1988: mov r11, r10
    r11 = v16333;

    // 0x1427b19af: xor rax, rdi
    rax = v16622;

    // 0x1427b19b6: mov rcx, rax
    rcx = v16631;

    // 0x1427b19bd: mov rsi, rax
    rsi = v16631;

    // 0x1427b19c7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14202;

    // 0x1427b19cb: mov r8, qword ptr [rbp - 0x50]
    r8 = v14229;

    // 0x1427b19cf: mov r10, qword ptr [rbp - 0x110]
    r10 = v14855;

    // 0x1427b19da: mov rcx, qword ptr [rbp - 0x120]
    rcx = v14577;

    // 0x1427b19e1: mov r8, qword ptr [rbp - 0x118]
    r8 = v14680;

    // 0x1427b19e8: mov r10, qword ptr [rbp - 0x28]
    r10 = v14876;

    // 0x1427b19fe: mov rcx, rsi
    rcx = v16705;

    // 0x1427b1a01: sub rcx, r12
    rcx = v16723;

    // 0x1427b1a04: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v15864;

    // 0x1427b1a0e: sub rcx, r15
    rcx = v16735;

    // 0x1427b1a11: sub rcx, r13
    rcx = v16743;

    // 0x1427b1a2b: mov r9, qword ptr [rbp - 0x40]
    r9 = v13505;

    // 0x1427b1a36: mov rcx, r9
    rcx = v16780;

    // 0x1427b1a3d: mov r8, r9
    r8 = v16780;

    // 0x1427b1a59: mov rcx, r8
    rcx = v16820;

    // 0x1427b1a5c: sub rcx, r12
    rcx = v16838;

    // 0x1427b1a62: sub rcx, r15
    rcx = v16848;

    // 0x1427b1a6f: mov rbx, rdx
    rbx = v16866;

    // 0x1427b1a72: sub rcx, r13
    rcx = v16856;

    // 0x1427b1a75: sub rcx, rax
    rcx = v16879;

    // 0x1427b1a85: add r12, qword ptr [rbp - 0xc0]
    r12 = v13039;

    // 0x1427b1a93: add r12, r13
    r12 = v16913;

    // 0x1427b1a96: add r12, rax
    r12 = v16921;

    // 0x1427b1a99: mov rax, qword ptr [rbp - 0x20]
    rax = v15179;

    // 0x1427b1aa4: mov r10, rax
    r10 = v16939;

    // 0x1427b1ab8: add r12, rdx
    r12 = v16965;

    // 0x1427b1abf: mov rsi, qword ptr [rbp - 0x88]
    rsi = v13091;

    // 0x1427b1ac6: mov r8, qword ptr [rbp - 0x148]
    r8 = v13052;

    // 0x1427b1acd: sub rsi, r8
    rsi = t81;

    // 0x1427b1ad0: mov rax, qword ptr [rbp - 0x18]
    rax = v15652;

    // 0x1427b1ad4: or rax, qword ptr [rbp - 0x38]
    rax = v12920;

    // 0x1427b1af5: lea rax, [r8 + rsi]
    rax = v16994;

    // 0x1427b1af9: sub rcx, rax
    rcx = t82;

    // 0x1427b1b06: add rdi, rcx
    rdi = t83;

    // 0x1427b1b09: mov r9, qword ptr [rbp - 0x30]
    r9 = v15847;

    // 0x1427b1b0d: imul rdi, r9
    rdi = v17046;

    // 0x1427b1b11: add rsi, rdi
    rsi = v17056;

    // 0x1427b1b14: neg rsi
    rsi = t84;

    // 0x1427b1b17: mov rdx, rsi
    rdx = v17068;

    // 0x1427b1b1a: sub rdx, r8
    rdx = t85;

    // 0x1427b1b1d: add rdx, qword ptr [rbp - 0x128]
    rdx = t86;

    // 0x1427b1b2e: imul rcx, r8
    rcx = t87;

    // 0x1427b1b32: add rdi, rax
    rdi = t88;

    // 0x1427b1b35: mov r15, qword ptr [rbp - 0x10]
    r15 = v16051;

    // 0x1427b1b3d: sub rsi, rdx
    rsi = v17068;

    // 0x1427b1b40: add rdi, rdx
    rdi = v17100;

    // 0x1427b1b43: mov rdx, rsi
    rdx = v17114;

    // 0x1427b1b46: mov rax, rsi
    rax = v17114;

    // 0x1427b1b49: mov r8, qword ptr [rbp - 0xe0]
    r8 = v16342;

    // 0x1427b1b54: add rcx, rsi
    rcx = t89;

    // 0x1427b1b57: sub rcx, rax
    rcx = v17140;

    // 0x1427b1b5a: sub rdx, rax
    rdx = v17130;

    // 0x1427b1b5d: add rdi, rax
    rdi = v17122;

    // 0x1427b1b64: mov r13, rbx
    r13 = v16877;

    // 0x1427b1b67: sub rdx, rcx
    rdx = v17156;

    // 0x1427b1b6a: add rdi, rcx
    rdi = v17164;

    // 0x1427b1b71: add rdi, rdx
    rdi = v17186;

    // 0x1427b1b8c: mov r14, qword ptr [rbp - 0x150]
    r14 = v13065;

    // 0x1427b1b93: mov r10, r14
    r10 = v17223;

    // 0x1427b1b96: sub r10, rsi
    r10 = t90;

    // 0x1427b1b99: or r15, r9
    r15 = v17054;

    // 0x1427b1b9e: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v15590;

    // 0x1427b1bb1: mov rcx, qword ptr [rbp - 0x158]
    rcx = v12898;

    // 0x1427b1bc6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v15466;

    // 0x1427b1bd7: mov r11, qword ptr [rbp - 0x140]
    r11 = v12520;

    // 0x1427b1bea: mov rdi, r8
    rdi = v17134;

    // 0x1427b1bed: or rdi, r13
    rdi = v17176;

    // 0x1427b1bf0: or rdi, r15
    rdi = v17235;

    // 0x1427b1c03: lea r9, [r10 + rcx]
    r9 = t91;

    // 0x1427b1c07: imul rbx, r9
    rbx = v17358;

    // 0x1427b1c0b: mov r12, qword ptr [rbp - 0x98]
    r12 = v14531;

    // 0x1427b1c1d: mov rax, r14
    rax = v17223;

    // 0x1427b1c20: and rax, 0xffffffffffffff00
    rax = t92;

    // 0x1427b1c2a: or r9, rax
    r9 = t93;

    // 0x1427b1c37: imul r14, r9
    r14 = t94;

    // 0x1427b1c45: imul rax, r9
    rax = t95;

    // 0x1427b1c49: sub rcx, rbx
    rcx = t96;

    // 0x1427b1c4c: mov r9, rcx
    r9 = v17413;

    // 0x1427b1c4f: sub r9, rsi
    r9 = t97;

    // 0x1427b1c52: add r14, r9
    r14 = t98;

    // 0x1427b1c55: add rax, r9
    rax = t99;

    // 0x1427b1c58: add rcx, r10
    rcx = t100;

    // 0x1427b1c5b: add rbx, rsi
    rbx = t101;

    // 0x1427b1c62: sub rax, r14
    rax = v17439;

    // 0x1427b1c65: sub rcx, r14
    rcx = v17447;

    // 0x1427b1c68: add rbx, r14
    rbx = v17455;

    // 0x1427b1c6f: sub rcx, rax
    rcx = v17475;

    // 0x1427b1c72: add rbx, rax
    rbx = v17483;

    // 0x1427b1c7f: add rax, rbx
    rax = t102;

    // 0x1427b1c82: mov r14, qword ptr [rbp - 0x20]
    r14 = v16939;

    // 0x1427b1c8a: add rax, rcx
    rax = v17513;

    // 0x1427b1c9e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v13117;

    // 0x1427b1ca5: sub rdx, rax
    rdx = t103;

    // 0x1427b1cb2: add rcx, rdx
    rcx = t104;

    // 0x1427b1cb5: or rdi, r14
    rdi = v17342;

    // 0x1427b1cb8: imul rdi, rcx
    rdi = v17567;

    // 0x1427b1cc9: add rcx, rdi
    rcx = t105;

    // 0x1427b1cd3: mov r9, qword ptr [rbp - 0xb8]
    r9 = v12559;

    // 0x1427b1cda: mov rax, qword ptr [rbp - 0x130]
    rax = v14444;

    // 0x1427b1ce1: sub rax, r9
    rax = v17617;

    // 0x1427b1ce4: mov r10, qword ptr [rbp - 0x88]
    r10 = v17006;

    // 0x1427b1cef: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v13605;

    // 0x1427b1cf6: sub rsi, r9
    rsi = v17633;

    // 0x1427b1cf9: sub rsi, rax
    rsi = v17635;

    // 0x1427b1d00: add rsi, rax
    rsi = v17629;

    // 0x1427b1d23: sub rcx, rsi
    rcx = v17671;

    // 0x1427b1d2d: mov rdi, rsi
    rdi = v17685;

    // 0x1427b1d30: sub rsi, r9
    rsi = v17685;

    // 0x1427b1d33: add rsi, rax
    rsi = v17665;

    // 0x1427b1d3a: add rdx, rdi
    rdx = v17711;

    // 0x1427b1d3d: sub rcx, rdi
    rcx = v17675;

    // 0x1427b1d40: sub rsi, rdi
    rsi = v17703;

    // 0x1427b1d47: add rdx, rcx
    rdx = v17739;

    // 0x1427b1d4a: sub rsi, rcx
    rsi = v17731;

    // 0x1427b1d51: add rsi, rdx
    rsi = v17743;

    // 0x1427b1d83: mov rdi, qword ptr [rbp - 0x170]
    rdi = v13130;

    // 0x1427b1d91: mov rbx, r8
    rbx = v17134;

    // 0x1427b1d9e: mov r8, rdi
    r8 = v17829;

    // 0x1427b1daf: add rax, rdx
    rax = v17831;

    // 0x1427b1dd2: add rcx, rsi
    rcx = v17868;

    // 0x1427b1dd5: add rdi, rsi
    rdi = v17868;

    // 0x1427b1ddc: add rax, rcx
    rax = v17900;

    // 0x1427b1ddf: sub rdi, rcx
    rdi = v17892;

    // 0x1427b1de6: add rdi, rax
    rdi = v17904;

    // 0x1427b1de9: mov rcx, qword ptr [rbp - 0x188]
    rcx = v13169;

    // 0x1427b1e01: mov rsi, qword ptr [rbp - 0x190]
    rsi = v13156;

    // 0x1427b1e22: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v16383;

    // 0x1427b1e2c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13306;

    // 0x1427b1e41: mov r8, rdi
    r8 = v18019;

    // 0x1427b1e49: mov rax, qword ptr [rbp - 0x80]
    rax = v15051;

    // 0x1427b1e56: or rcx, r8
    rcx = v18026;

    // 0x1427b1e59: or rcx, rax
    rcx = v18046;

    // 0x1427b1e5c: mov rax, rcx
    rax = v18062;

    // 0x1427b1e66: add rdx, rsi
    rdx = v18076;

    // 0x1427b1e69: add rax, qword ptr [rbp - 0x178]
    rax = v13467;

    // 0x1427b1e85: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v13078;

    // 0x1427b1e8c: mov rdx, qword ptr [rbp - 0x198]
    rdx = v13182;

    // 0x1427b1e93: sub r9, rdx
    r9 = t106;

    // 0x1427b1ea7: add rdx, r9
    rdx = v18128;

    // 0x1427b1eb4: sub rax, rdx
    rax = t107;

    // 0x1427b1eb7: mov r15, qword ptr [rbp - 0x30]
    r15 = v15847;

    // 0x1427b1ebb: imul rax, r15
    rax = v18161;

    // 0x1427b1ebf: sub rsi, rdx
    rsi = t108;

    // 0x1427b1ec2: mov rdi, rdx
    rdi = v18151;

    // 0x1427b1ec5: sub rsi, rax
    rsi = t109;

    // 0x1427b1ed2: add rdx, rsi
    rdx = t110;

    // 0x1427b1edf: mov r8, qword ptr [rbp - 0x40]
    r8 = v13505;

    // 0x1427b1ee7: sub r8, rdi
    r8 = t111;

    // 0x1427b1eea: sub rsi, rdi
    rsi = t112;

    // 0x1427b1eed: add rdi, rax
    rdi = t113;

    // 0x1427b1ef0: sub r8, rax
    r8 = t114;

    // 0x1427b1ef3: sub rsi, rax
    rsi = t115;

    // 0x1427b1ef6: add rax, r9
    rax = v18171;

    // 0x1427b1ef9: mov r9, qword ptr [rbp - 0x10]
    r9 = v16051;

    // 0x1427b1f01: add rdi, rdx
    rdi = v18227;

    // 0x1427b1f04: sub r8, rdx
    r8 = v18235;

    // 0x1427b1f07: sub rsi, rdx
    rsi = v18243;

    // 0x1427b1f0a: add rax, rdx
    rax = v18251;

    // 0x1427b1f11: add rdi, r8
    rdi = v18265;

    // 0x1427b1f14: sub rsi, r8
    rsi = v18281;

    // 0x1427b1f17: add rax, r8
    rax = v18289;

    // 0x1427b1f1e: add rdi, rsi
    rdi = v18301;

    // 0x1427b1f21: add rax, rsi
    rax = v18317;

    // 0x1427b1f24: neg rax
    rax = t116;

    // 0x1427b1f2b: add rax, rdi
    rax = v18329;

    // 0x1427b1f35: pshufd xmm1, xmm0, 0xee
    zmm1 = 0x363aaaf2363aaaf2363aaaf2363aaaf2;

    // 0x1427b1f3f: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v13208;

    // 0x1427b1f4e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v13195;

    // 0x1427b1f5c: mov r8, rax
    r8 = v18402;

    // 0x1427b1f5f: mov rax, rcx
    rax = v18062;

    // 0x1427b1f65: add rdx, r8
    rdx = v18406;

    // 0x1427b1f68: add rax, rsi
    rax = v18378;

    // 0x1427b1f6b: adc rdx, rdi
    rdx = v18390;

    // 0x1427b1f86: imul rcx, r15
    rcx = v18461;

    // 0x1427b1f9f: sub rcx, rax
    rcx = v18463;

    // 0x1427b1fb3: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16705;

    // 0x1427b1fba: sub rsi, rdx
    rsi = v18513;

    // 0x1427b1fbd: mov rdi, rsi
    rdi = v18521;

    // 0x1427b1fd5: sub rcx, rdx
    rcx = v18541;

    // 0x1427b1fd8: sub rcx, rsi
    rcx = v18553;

    // 0x1427b1ff2: imul rcx, r15
    rcx = v18579;

    // 0x1427b1ffd: add rcx, rax
    rcx = v18585;

    // 0x1427b2000: add rcx, rdx
    rcx = v18593;

    // 0x1427b2003: add rcx, rsi
    rcx = v18601;

    // 0x1427b2017: add rax, rdi
    rax = v18619;

    // 0x1427b202b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15652;

    // 0x1427b204b: add rcx, rdx
    rcx = v18664;

    // 0x1427b2053: sub rdx, rcx
    rdx = v18660;

    // 0x1427b2060: add rsi, rdx
    rsi = v18686;

    // 0x1427b2063: imul rsi, r15
    rsi = v18688;

    // 0x1427b2082: sub rdx, rdi
    rdx = v18700;

    // 0x1427b2096: or r14, r13
    r14 = v17176;

    // 0x1427b2099: sub rdx, r8
    rdx = v18730;

    // 0x1427b20ad: add rax, qword ptr [rbp - 0xb0]
    rax = v13104;

    // 0x1427b20b4: add rax, rcx
    rax = v18781;

    // 0x1427b20ba: add rax, rdi
    rax = v18797;

    // 0x1427b20bd: add rax, r8
    rax = v18805;

    // 0x1427b20c0: add rax, r9
    rax = v18813;

    // 0x1427b20d4: mov r12, r11
    r12 = v17293;

    // 0x1427b20de: pop rbp
    rbp = v12530;

    // 0x1421d4228: mov rbp, rsp
    rbp = v18862;

    // 0x1421d422b: sub rsp, 0x190
    rsp = 0x7fff001feca0;

    // 0x1421d4232: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1421d423a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v17763;

    // 0x1421d4249: mov r10, qword ptr [r12 + 0x198]
    r10 = v18631;

    // 0x1421d425e: mov rdx, r14
    rdx = v18884;

    // 0x1421d427c: mov rdi, rsi
    rdi = v18933;

    // 0x1421d427f: mov r8, rsi
    r8 = v18933;

    // 0x1421d4282: xor rdi, rdx
    rdi = v18935;

    // 0x1421d4289: mov rcx, rdi
    rcx = v18948;

    // 0x1421d4290: mov rsi, rdi
    rsi = v18948;

    // 0x1421d429a: mov rcx, r9
    rcx = v18931;

    // 0x1421d42a0: mov r15, rcx
    r15 = v18979;

    // 0x1421d42b4: mov rdx, r8
    rdx = v18939;

    // 0x1421d42b7: mov r9, r8
    r9 = v18939;

    // 0x1421d42ba: xor rdx, rdi
    rdx = v19000;

    // 0x1421d42c1: mov rcx, rdx
    rcx = v19013;

    // 0x1421d42c8: mov r8, rdx
    r8 = v19013;

    // 0x1421d42e9: mov r11, r8
    r11 = v19059;

    // 0x1421d431c: mov rdi, r9
    rdi = v19004;

    // 0x1421d4326: xor rdi, rsi
    rdi = v19120;

    // 0x1421d432d: mov rcx, rdi
    rcx = v19142;

    // 0x1421d4334: mov r8, rdi
    r8 = v19142;

    // 0x1421d437f: mov r8, r9
    r8 = v19004;

    // 0x1421d4382: xor r8, rdi
    r8 = v19246;

    // 0x1421d4389: mov rcx, r8
    rcx = v19257;

    // 0x1421d4390: mov r9, r8
    r9 = v19257;

    // 0x1421d43dd: imul rcx, r13
    rcx = v19372;

    // 0x1421d4416: mov r11, rsi
    r11 = v19413;

    // 0x1421d4426: imul rdx, r8
    rdx = v19442;

    // 0x1421d442a: mov rsi, r8
    rsi = v19409;

    // 0x1421d444a: mov rcx, qword ptr [r12]
    rcx = v16973;

    // 0x1421d4455: mov rcx, qword ptr [r12 + 8]
    rcx = v17198;

    // 0x1421d4461: mov rcx, qword ptr [r12 + 0x30]
    rcx = v17527;

    // 0x1421d446d: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1421d4479: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1421d4488: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v17596;

    // 0x1421d4497: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1421d44a6: mov rcx, qword ptr [r12 + 0x120]
    rcx = v11462;

    // 0x1421d44b2: mov rcx, qword ptr [r12 + 0x128]
    rcx = v17924;

    // 0x1421d44c1: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1421d44d0: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1421d44dc: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18357;

    // 0x1421d44f2: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1421d4526: imul rdx, r13
    rdx = v19706;

    // 0x1421d4536: imul rcx, rsi
    rcx = v19720;

    // 0x1421d4586: mov r11, r10
    r11 = v18899;

    // 0x1421d4599: imul rdx, r13
    rdx = v19829;

    // 0x1421d45cb: imul r8, rsi
    r8 = v19879;

    // 0x1421d45e0: mov rdi, qword ptr [rcx + rax]
    rdi = v16664;

    // 0x1421d45e4: mov rax, r14
    rax = v18884;

    // 0x1421d45f1: mov r9, rax
    r9 = v19945;

    // 0x1421d4602: mov rdx, rdi
    rdx = v19939;

    // 0x1421d460c: mov rcx, rdx
    rcx = v19977;

    // 0x1421d4613: mov r8, rdx
    r8 = v19977;

    // 0x1421d464f: mov rdx, rdi
    rdx = v19939;

    // 0x1421d4659: mov rcx, rdx
    rcx = v20066;

    // 0x1421d4660: mov r10, rdx
    r10 = v20066;

    // 0x1421d4674: mov r14, r8
    r14 = v20051;

    // 0x1421d468e: mov rdx, rdi
    rdx = v19939;

    // 0x1421d469c: mov rcx, rdx
    rcx = v20146;

    // 0x1421d46a3: mov r10, rdx
    r10 = v20146;

    // 0x1421d46b7: mov r12, r14
    r12 = v20113;

    // 0x1421d46cb: xor r15, qword ptr [rbp - 0x58]
    r15 = t117;

    // 0x1421d46e0: imul rax, r15
    rax = t118;

    // 0x1421d46eb: add rbx, rax
    rbx = t119;

    // 0x1421d46f5: imul r9, r13
    r9 = v20036;

    // 0x1421d4710: imul r10, rsi
    r10 = v20285;

    // 0x1421d475c: mov rcx, rdi
    rcx = v20380;

    // 0x1421d4763: mov r14, rdi
    r14 = v20380;

    // 0x1421d4784: mov edi, dword ptr [r10 + r9]
    rdi = t120;

    // 0x1421d4792: mov rsi, rcx
    rsi = v20444;

    // 0x1421d479c: mov r8d, edi
    r8 = t120;

    // 0x1421d479f: shr r8d, 0x11
    r8 = t121;

    // 0x1421d47a8: lea ebx, [rdi + rcx]
    rbx = t122;

    // 0x1421d47b1: and ebx, r9d
    rbx = t123;

    // 0x1421d47b6: adc r8w, 0
    r8 = t124;

    // 0x1421d47bb: dec r8d
    r8 = t125;

    // 0x1421d47be: shr r8d, 0xe
    r8 = t126;

    // 0x1421d47c2: and r8d, 1
    r8 = t127;

    // 0x1421d47c6: mov ebx, edi
    rbx = t120;

    // 0x1421d47c8: shr ebx, 0x1f
    rbx = t128;

    // 0x1421d47cb: mov r9d, ebx
    r9 = t128;

    // 0x1421d47ce: xor r9b, r8b
    r9 = t129;

    // 0x1421d47d1: and r9b, bl
    r9 = t130;

    // 0x1421d47de: mov r14, rdi
    r14 = v20438;

    // 0x1421d47e1: xor r14, r10
    r14 = t131;

    // 0x1421d47e4: imul r14, r10
    r14 = t132;

    // 0x1421d47e8: mov rcx, r14
    rcx = v20566;

    // 0x1421d47eb: shr rcx, 0x3c
    rcx = t133;

    // 0x1421d47ef: mov r11, r14
    r11 = v20566;

    // 0x1421d47f2: shr r11, 0x20
    r11 = t134;

    // 0x1421d47f6: shr r11, cl
    r11 = t135;

    // 0x1421d47f9: xor r9b, r8b
    r9 = t136;

    // 0x1421d47fc: xor r11, r14
    r11 = t137;

    // 0x1421d47ff: imul r11, r10
    r11 = t138;

    // 0x1421d480d: mov r14, rdi
    r14 = v20438;

    // 0x1421d4810: xor r14, r10
    r14 = t139;

    // 0x1421d4813: imul r14, r10
    r14 = t140;

    // 0x1421d4817: mov rcx, r14
    rcx = v20624;

    // 0x1421d481a: shr rcx, 0x3c
    rcx = t141;

    // 0x1421d481e: mov r8, r14
    r8 = v20624;

    // 0x1421d4821: shr r8, 0x20
    r8 = t142;

    // 0x1421d4825: shr r8, cl
    r8 = t143;

    // 0x1421d4828: xor r8, r14
    r8 = t144;

    // 0x1421d482b: imul r8, r10
    r8 = t145;

    // 0x1421d482f: xor r11, r8
    r11 = t146;

    // 0x1421d483c: xor r10, r11
    r10 = t147;

    // 0x1421d4849: mov r15, rdi
    r15 = v20438;

    // 0x1421d4853: xor r15, r14
    r15 = t148;

    // 0x1421d4856: imul r15, r14
    r15 = t149;

    // 0x1421d485a: mov rcx, r15
    rcx = v20702;

    // 0x1421d485d: shr rcx, 0x3c
    rcx = t150;

    // 0x1421d4861: mov r11, r15
    r11 = v20702;

    // 0x1421d4864: shr r11, 0x20
    r11 = t151;

    // 0x1421d4868: shr r11, cl
    r11 = t152;

    // 0x1421d486b: xor r11, r15
    r11 = t153;

    // 0x1421d486e: imul r11, r14
    r11 = t154;

    // 0x1421d4872: xor r11, r8
    r11 = t155;

    // 0x1421d487f: mov r15, rdi
    r15 = v20438;

    // 0x1421d4882: xor r15, r14
    r15 = t156;

    // 0x1421d4885: imul r15, r14
    r15 = t157;

    // 0x1421d4889: mov rcx, r15
    rcx = v20760;

    // 0x1421d488c: shr rcx, 0x3c
    rcx = t158;

    // 0x1421d4890: mov r13, r15
    r13 = v20760;

    // 0x1421d4893: shr r13, 0x20
    r13 = t159;

    // 0x1421d4897: shr r13, cl
    r13 = t160;

    // 0x1421d48a4: xor rcx, r11
    rcx = t161;

    // 0x1421d48a7: or rcx, r10
    rcx = t162;

    // 0x1421d48aa: xor r13, r15
    r13 = t163;

    // 0x1421d48ad: imul r13, r14
    r13 = t164;

    // 0x1421d48b1: xor r13, r8
    r13 = t165;

    // 0x1421d48be: xor r8, r13
    r8 = t166;

    // 0x1421d48c1: or r8, rcx
    r8 = t167;

    // 0x1421d48c4: not r9b
    r9 = t168;

    // 0x1421d48c7: setne cl
    rcx = t169;

    // 0x1421d48ca: and cl, r9b
    rcx = t170;

    // 0x1421d48cd: mov r8d, ebx
    r8 = t128;

    // 0x1421d48d0: xor r8b, cl
    r8 = t171;

    // 0x1421d48d3: and r8b, bl
    r8 = t172;

    // 0x1421d48d6: mov r9, qword ptr [rbp - 8]
    r9 = v20327;

    // 0x1421d48ea: xor r8b, cl
    r8 = t173;

    // 0x1421d48ed: movzx ecx, r8b
    rcx = t174;

    // 0x1421d48f8: mov rdi, rcx
    rdi = v20895;

    // 0x1421d48fb: or rdi, rsi
    rdi = v20908;

    // 0x1421d48fe: mov rbx, qword ptr [rbp - 0x10]
    rbx = v18987;

    // 0x1421d4906: mov r8, rdi
    r8 = v20910;

    // 0x1421d490d: imul r8, rcx
    r8 = t175;

    // 0x1421d4911: add r10, r8
    r10 = t176;

    // 0x1421d4914: mov rsi, qword ptr [rbp - 0x40]
    rsi = v19354;

    // 0x1421d4918: imul r10, rsi
    r10 = v20938;

    // 0x1421d491c: mov r12, qword ptr [rbp - 0x28]
    r12 = v19413;

    // 0x1421d4920: mov r8, r12
    r8 = v20952;

    // 0x1421d4926: sub r8, r10
    r8 = t177;

    // 0x1421d4933: add r9, r8
    r9 = t178;

    // 0x1421d4936: mov r14, qword ptr [rbp - 0x38]
    r14 = v18884;

    // 0x1421d493d: add rdx, r10
    rdx = t179;

    // 0x1421d4940: mov r10, qword ptr [rbp - 0x30]
    r10 = v19470;

    // 0x1421d4944: imul r9, r10
    r9 = v20974;

    // 0x1421d4948: add rdx, r9
    rdx = t180;

    // 0x1421d4955: mov r15d, dword ptr [r8 + rdx]
    r15 = t181;

    // 0x1421d4963: mov r13, qword ptr [rbp - 0x20]
    r13 = v19817;

    // 0x1421d497b: imul r8, rsi
    r8 = v21040;

    // 0x1421d498b: imul rdx, r10
    rdx = v21054;

    // 0x1421d4997: mov edx, r15d
    rdx = t181;

    // 0x1421d499a: and edx, esi
    rdx = t182;

    // 0x1421d499c: mov ebx, r15d
    rbx = t181;

    // 0x1421d499f: shr ebx, 0x15
    rbx = t183;

    // 0x1421d49ac: imul ebx, esi
    rbx = t184;

    // 0x1421d49af: imul esi, edx, 0xea7fc4f3
    rsi = t185;

    // 0x1421d49b5: add esi, ebx
    rsi = t186;

    // 0x1421d49b7: mov edx, esi
    rdx = t186;

    // 0x1421d49bf: and edx, r9d
    rdx = t187;

    // 0x1421d49c8: lea ebx, [rsi + r8]
    rbx = t188;

    // 0x1421d49cc: and ebx, r9d
    rbx = t189;

    // 0x1421d49cf: shr esi, 0x11
    rsi = t190;

    // 0x1421d49d4: adc si, 0
    rsi = t191;

    // 0x1421d49d8: shl esi, 0x11
    rsi = t192;

    // 0x1421d49db: or esi, ebx
    rsi = t193;

    // 0x1421d49e2: add esi, edx
    rsi = t194;

    // 0x1421d49ea: mov edx, esi
    rdx = t194;

    // 0x1421d49f3: and edx, r8d
    rdx = t195;

    // 0x1421d49f6: add edx, edx
    rdx = t196;

    // 0x1421d49fe: lea r8, [rsi + r9]
    r8 = t197;

    // 0x1421d4a02: mov r12, r8
    r12 = v21243;

    // 0x1421d4a05: sub r12, rdx
    r12 = t198;

    // 0x1421d4a0d: setb dl
    rdx = t199;

    // 0x1421d4a13: sbb edx, 0
    rdx = t200;

    // 0x1421d4a16: shl rdx, 0x2a
    rdx = t201;

    // 0x1421d4a24: and r12, rsi
    r12 = t202;

    // 0x1421d4a27: or r12, rdx
    r12 = t203;

    // 0x1421d4a2a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v19224;

    // 0x1421d4a31: or rsi, qword ptr [rbp - 0xb8]
    rsi = v19330;

    // 0x1421d4a38: mov rdx, qword ptr [rbp - 0x18]
    rdx = v19096;

    // 0x1421d4a3c: or rdx, rsi
    rdx = v21314;

    // 0x1421d4a43: or rdx, rdi
    rdx = v20910;

    // 0x1421d4a4a: imul rcx, rdx
    rcx = t204;

    // 0x1421d4a4e: sub rax, rcx
    rax = t205;

    // 0x1421d4a51: mov rdx, qword ptr [rbp - 8]
    rdx = v20327;

    // 0x1421d4a58: add rdx, rcx
    rdx = t206;

    // 0x1421d4a5b: imul rax, r10
    rax = v21360;

    // 0x1421d4a5f: add rdx, rax
    rdx = t207;

    // 0x1421d4a66: mov edi, r15d
    rdi = t181;

    // 0x1421d4a6e: and edi, eax
    rdi = t208;

    // 0x1421d4a70: mov eax, r15d
    rax = t181;

    // 0x1421d4a73: shr eax, 0x1f
    rax = t209;

    // 0x1421d4a76: lea esi, [rax + 6]
    rsi = t210;

    // 0x1421d4a79: add al, 5
    rax = t211;

    // 0x1421d4a7d: setne r8b
    r8 = t212;

    // 0x1421d4a85: mov r9d, r8d
    r9 = t213;

    // 0x1421d4a88: adc r9b, 0
    r9 = t214;

    // 0x1421d4a8f: mov eax, r9d
    rax = t215;

    // 0x1421d4a92: seta dl
    rdx = t216;

    // 0x1421d4a95: or al, 4
    rax = t217;

    // 0x1421d4a97: mov ecx, eax
    rcx = t218;

    // 0x1421d4a99: sub cl, dl
    rcx = t219;

    // 0x1421d4a9b: add cl, 0xfd
    rcx = t220;

    // 0x1421d4a9e: mov ebx, ecx
    rbx = t221;

    // 0x1421d4aa0: shl cl, 3
    rcx = t222;

    // 0x1421d4aa3: or cl, sil
    rcx = t223;

    // 0x1421d4aa6: and bl, 7
    rbx = t224;

    // 0x1421d4aad: sete r9b
    r9 = t225;

    // 0x1421d4ab1: and r9b, r8b
    r9 = t226;

    // 0x1421d4ab6: setb sil
    rsi = t227;

    // 0x1421d4ac2: mov r8b, 0xfd
    r8 = t228;

    // 0x1421d4ac5: lea r14d, [rdx + r13]
    r14 = t229;

    // 0x1421d4ac9: sub r8b, r14b
    r8 = t230;

    // 0x1421d4acc: or sil, r9b
    rsi = t231;

    // 0x1421d4acf: and r8b, 7
    r8 = t232;

    // 0x1421d4ad7: sete r8b
    r8 = t233;

    // 0x1421d4adb: and r8b, dl
    r8 = t234;

    // 0x1421d4ae0: seta al
    rax = t235;

    // 0x1421d4ae3: or al, r8b
    rax = t236;

    // 0x1421d4ae6: sub sil, al
    rsi = t237;

    // 0x1421d4ae9: shl sil, 6
    rsi = t238;

    // 0x1421d4aed: and cl, 0x3f
    rcx = t239;

    // 0x1421d4af0: or cl, sil
    rcx = t240;

    // 0x1421d4af3: mov eax, r15d
    rax = t181;

    // 0x1421d4af6: shr eax, cl
    rax = t241;

    // 0x1421d4af8: mov edx, eax
    rdx = t241;

    // 0x1421d4afa: and edx, r15d
    rdx = t242;

    // 0x1421d4afd: lea ecx, [rax + r15]
    rcx = t243;

    // 0x1421d4b01: mov esi, ecx
    rsi = t243;

    // 0x1421d4b03: sub ecx, edx
    rcx = t244;

    // 0x1421d4b05: sub ecx, edx
    rcx = t245;

    // 0x1421d4b0c: and esi, ebx
    rsi = t246;

    // 0x1421d4b0e: shr r15d, 0x11
    r15 = t247;

    // 0x1421d4b12: shr eax, 0x11
    rax = t248;

    // 0x1421d4b15: shr edx, 0x10
    rdx = t249;

    // 0x1421d4b18: and ecx, ebx
    rcx = t250;

    // 0x1421d4b22: adc dx, 0
    rdx = t251;

    // 0x1421d4b28: adc ax, r15w
    rax = t252;

    // 0x1421d4b2c: sub eax, edx
    rax = t253;

    // 0x1421d4b2e: shl eax, 0x11
    rax = t254;

    // 0x1421d4b31: or ecx, eax
    rcx = t255;

    // 0x1421d4b33: shr eax, 0x15
    rax = t256;

    // 0x1421d4b40: imul rdx, rax
    rdx = t257;

    // 0x1421d4b49: and ecx, eax
    rcx = t258;

    // 0x1421d4b55: imul rsi, rcx
    rsi = t259;

    // 0x1421d4b59: add rsi, rdx
    rsi = t260;

    // 0x1421d4b62: lea eax, [rsi + r15]
    rax = t261;

    // 0x1421d4b66: mov ecx, eax
    rcx = t261;

    // 0x1421d4b68: shl ecx, 0xd
    rcx = t262;

    // 0x1421d4b6b: mov edx, ecx
    rdx = t262;

    // 0x1421d4b6d: and edx, eax
    rdx = t263;

    // 0x1421d4b6f: add edx, edx
    rdx = t264;

    // 0x1421d4b71: mov r10d, esi
    r10 = t265;

    // 0x1421d4b74: sub r10d, edx
    r10 = t266;

    // 0x1421d4b7c: mov edi, eax
    rdi = t261;

    // 0x1421d4b7e: and edi, ebx
    rdi = t267;

    // 0x1421d4b80: mov r9d, eax
    r9 = t261;

    // 0x1421d4b83: shr eax, 3
    rax = t268;

    // 0x1421d4b86: and eax, 0x1fe0
    rax = t269;

    // 0x1421d4b8b: shr edi, 3
    rdi = t270;

    // 0x1421d4b8e: or edi, eax
    rdi = t271;

    // 0x1421d4b90: and r9d, r8d
    r9 = t272;

    // 0x1421d4b93: mov r8d, r9d
    r8 = t272;

    // 0x1421d4b96: shr r8d, 0x10
    r8 = t273;

    // 0x1421d4b9a: mov rdx, rsi
    rdx = v21843;

    // 0x1421d4b9d: shr rdx, 0x11
    rdx = t274;

    // 0x1421d4ba4: adc dx, 0
    rdx = t275;

    // 0x1421d4bae: lea r14d, [rdx + r9]
    r14 = t276;

    // 0x1421d4bb2: shl r14d, 0xe
    r14 = t277;

    // 0x1421d4bb6: mov eax, r8d
    rax = t273;

    // 0x1421d4bb9: shl eax, 0xd
    rax = t278;

    // 0x1421d4bbc: or eax, r14d
    rax = t279;

    // 0x1421d4bbf: or eax, edi
    rax = t280;

    // 0x1421d4bc1: mov edi, eax
    rdi = t280;

    // 0x1421d4bc3: shl edi, 0x10
    rdi = t281;

    // 0x1421d4bcc: and ecx, r13d
    rcx = t282;

    // 0x1421d4bcf: or ecx, edi
    rcx = t283;

    // 0x1421d4bd1: lea r8d, [r8 + rdx*2]
    r8 = t284;

    // 0x1421d4bd5: add r8d, 0xce8e
    r8 = t285;

    // 0x1421d4bdc: and r8d, eax
    r8 = t286;

    // 0x1421d4bdf: and eax, r13d
    rax = t287;

    // 0x1421d4be2: add r10d, ecx
    r10 = t288;

    // 0x1421d4be5: add esi, ecx
    rsi = t289;

    // 0x1421d4be7: add esi, 0x1ec7
    rsi = t290;

    // 0x1421d4bed: and ecx, 0x1e000
    rcx = t291;

    // 0x1421d4bf3: shr eax, 1
    rax = t292;

    // 0x1421d4bfb: and esi, r14d
    rsi = t293;

    // 0x1421d4bfe: add r15d, r10d
    r15 = t294;

    // 0x1421d4c01: mov edi, r15d
    rdi = t294;

    // 0x1421d4c04: and edi, r14d
    rdi = t295;

    // 0x1421d4c09: adc r8w, 0
    r8 = t296;

    // 0x1421d4c10: adc ax, dx
    rax = t297;

    // 0x1421d4c13: sub eax, r8d
    rax = t298;

    // 0x1421d4c16: mov ecx, eax
    rcx = t298;

    // 0x1421d4c18: add ecx, r9d
    rcx = t299;

    // 0x1421d4c1b: and ecx, 0x7fff
    rcx = t300;

    // 0x1421d4c21: and r15d, ecx
    r15 = t301;

    // 0x1421d4c24: lea esi, [rcx + r10]
    rsi = t302;

    // 0x1421d4c28: add esi, 0x1ec7
    rsi = t303;

    // 0x1421d4c2e: add r15d, r15d
    r15 = t304;

    // 0x1421d4c31: mov edx, esi
    rdx = t303;

    // 0x1421d4c33: sub edx, r15d
    rdx = t305;

    // 0x1421d4c36: mov r8d, edx
    r8 = t305;

    // 0x1421d4c39: and r8d, ebx
    r8 = t306;

    // 0x1421d4c3c: shl r8d, 5
    r8 = t307;

    // 0x1421d4c40: mov ecx, edx
    rcx = t305;

    // 0x1421d4c42: shl ecx, 5
    rcx = t308;

    // 0x1421d4c45: and ecx, 0xffffe000
    rcx = t309;

    // 0x1421d4c4b: or ecx, r8d
    rcx = t310;

    // 0x1421d4c4e: mov r15d, edx
    r15 = t305;

    // 0x1421d4c51: and r15d, r14d
    r15 = t311;

    // 0x1421d4c54: mov r8d, ecx
    r8 = t310;

    // 0x1421d4c57: and r8d, edx
    r8 = t312;

    // 0x1421d4c5a: add r8d, r8d
    r8 = t313;

    // 0x1421d4c5d: mov r10d, r15d
    r10 = t311;

    // 0x1421d4c60: shr r10d, 0x10
    r10 = t314;

    // 0x1421d4c64: and esi, r14d
    rsi = t315;

    // 0x1421d4c69: adc ax, 0
    rax = t316;

    // 0x1421d4c7e: sbb ax, 0
    rax = t317;

    // 0x1421d4c82: lea r10d, [r10 + rax*2]
    r10 = t318;

    // 0x1421d4c86: add r10d, 0xce8e
    r10 = t319;

    // 0x1421d4c8d: and ebx, r10d
    rbx = t320;

    // 0x1421d4c95: add r9d, eax
    r9 = t321;

    // 0x1421d4c98: mov edi, r9d
    rdi = t321;

    // 0x1421d4c9b: and edi, 0xffffff80
    rdi = t322;

    // 0x1421d4c9e: shl edi, 6
    rdi = t323;

    // 0x1421d4ca1: or edi, ebx
    rdi = t324;

    // 0x1421d4ca3: mov eax, edi
    rax = t324;

    // 0x1421d4ca5: and eax, r13d
    rax = t325;

    // 0x1421d4ca8: and ecx, r13d
    rcx = t326;

    // 0x1421d4cab: shl ebx, 0x10
    rbx = t327;

    // 0x1421d4cae: or ecx, ebx
    rcx = t328;

    // 0x1421d4cb0: add ecx, edx
    rcx = t329;

    // 0x1421d4cb2: mov edx, ecx
    rdx = t329;

    // 0x1421d4cb4: sub edx, r8d
    rdx = t330;

    // 0x1421d4cb7: and edi, r10d
    rdi = t331;

    // 0x1421d4cba: and edx, r14d
    rdx = t332;

    // 0x1421d4cbd: shr eax, 1
    rax = t333;

    // 0x1421d4cbf: and ecx, r14d
    rcx = t334;

    // 0x1421d4cc4: adc di, 0
    rdi = t335;

    // 0x1421d4ccb: adc ax, r9w
    rax = t336;

    // 0x1421d4ccf: sub eax, edi
    rax = t337;

    // 0x1421d4cd1: mov ecx, eax
    rcx = t337;

    // 0x1421d4cd3: shl ecx, 0x11
    rcx = t338;

    // 0x1421d4cd6: or ecx, edx
    rcx = t339;

    // 0x1421d4cdd: and ecx, edx
    rcx = t340;

    // 0x1421d4cdf: shr eax, 4
    rax = t341;

    // 0x1421d4ce2: imul eax, eax, 0x17a00000
    rax = t342;

    // 0x1421d4ce8: imul ecx, ecx, 0xc25408bd
    rcx = t343;

    // 0x1421d4cee: lea edx, [rcx + rax]
    rdx = t344;

    // 0x1421d4cf1: add eax, ecx
    rax = t345;

    // 0x1421d4cf3: add eax, 0x2758
    rax = t346;

    // 0x1421d4cf8: mov ecx, edx
    rcx = t344;

    // 0x1421d4cff: and ecx, esi
    rcx = t347;

    // 0x1421d4d01: and eax, esi
    rax = t348;

    // 0x1421d4d03: shr edx, 0x11
    rdx = t349;

    // 0x1421d4d08: adc dx, 0
    rdx = t350;

    // 0x1421d4d0c: shl edx, 0x11
    rdx = t351;

    // 0x1421d4d0f: lea edi, [rdx + rax]
    rdi = t352;

    // 0x1421d4d12: add edi, 0xbe340000
    rdi = t353;

    // 0x1421d4d18: mov r8, qword ptr [rbp - 0x78]
    r8 = v19939;

    // 0x1421d4d1c: mov r9, qword ptr [rbp - 0x120]
    r9 = v20438;

    // 0x1421d4d23: lea rax, [r9 + r8]
    rax = t354;

    // 0x1421d4d31: and rax, rsi
    rax = t355;

    // 0x1421d4d42: adc r8d, 0
    r8 = t356;

    // 0x1421d4d46: shl r8, 0x2a
    r8 = t357;

    // 0x1421d4d4a: or r8, rax
    r8 = t358;

    // 0x1421d4d4d: mov eax, r9d
    rax = t120;

    // 0x1421d4d50: or al, 3
    rax = t359;

    // 0x1421d4d52: lea ecx, [r9 + 3]
    rcx = t360;

    // 0x1421d4d56: mov edx, ecx
    rdx = t360;

    // 0x1421d4d58: sub cl, al
    rcx = t361;

    // 0x1421d4d61: sub rsi, r8
    rsi = t362;

    // 0x1421d4d64: imul rsi, qword ptr [rbp - 0x18]
    rsi = t363;

    // 0x1421d4d70: sub rax, r8
    rax = t364;

    // 0x1421d4d73: sub rax, rsi
    rax = t365;

    // 0x1421d4d76: mov r15, qword ptr [rbp - 0x30]
    r15 = v19470;

    // 0x1421d4d7a: imul rax, r15
    rax = v22819;

    // 0x1421d4d7e: and r9b, 7
    r9 = t366;

    // 0x1421d4d82: and dl, 7
    rdx = t367;

    // 0x1421d4d85: mov r10d, ecx
    r10 = t368;

    // 0x1421d4d88: and r10b, 7
    r10 = t369;

    // 0x1421d4d8c: shl cl, 3
    rcx = t370;

    // 0x1421d4d8f: mov r12, qword ptr [rbp - 0x28]
    r12 = v21561;

    // 0x1421d4d9b: or cl, bl
    rcx = t371;

    // 0x1421d4da0: seta r9b
    r9 = t372;

    // 0x1421d4da7: sbb r9b, 0
    r9 = t373;

    // 0x1421d4dab: shl r9b, 6
    r9 = t374;

    // 0x1421d4daf: and cl, 0x3f
    rcx = t375;

    // 0x1421d4db2: or cl, r9b
    rcx = t376;

    // 0x1421d4dbf: mov rdx, qword ptr [rbp - 8]
    rdx = v21390;

    // 0x1421d4dc8: shr edi, cl
    rdi = t377;

    // 0x1421d4dca: mov ecx, edi
    rcx = t377;

    // 0x1421d4dcc: and cl, 2
    rcx = t378;

    // 0x1421d4dcf: add cl, cl
    rcx = t379;

    // 0x1421d4dd1: lea r9d, [rdi + 2]
    r9 = t380;

    // 0x1421d4dd5: mov r10d, r9d
    r10 = t380;

    // 0x1421d4dd8: add r9b, cl
    r9 = t381;

    // 0x1421d4ddb: mov r11d, edi
    r11 = t377;

    // 0x1421d4dde: and r11b, 7
    r11 = t382;

    // 0x1421d4de2: and r10b, 7
    r10 = t383;

    // 0x1421d4de6: and r9b, 7
    r9 = t384;

    // 0x1421d4dea: mov ecx, edi
    rcx = t377;

    // 0x1421d4dec: shr ecx, 3
    rcx = t385;

    // 0x1421d4def: mov r14d, ecx
    r14 = t385;

    // 0x1421d4df2: and r14b, 7
    r14 = t386;

    // 0x1421d4df9: adc cl, 0
    rcx = t387;

    // 0x1421d4dfc: mov r11d, ecx
    r11 = t388;

    // 0x1421d4dff: and r11b, 7
    r11 = t389;

    // 0x1421d4e06: sbb cl, 0
    rcx = t390;

    // 0x1421d4e09: mov r10d, ecx
    r10 = t391;

    // 0x1421d4e0c: shl cl, 3
    rcx = t392;

    // 0x1421d4e0f: or cl, r9b
    rcx = t393;

    // 0x1421d4e12: and r10b, 7
    r10 = t394;

    // 0x1421d4e16: shr dil, 6
    rdi = t395;

    // 0x1421d4e1d: adc dil, 0
    rdi = t396;

    // 0x1421d4e21: add rsi, r8
    rsi = t397;

    // 0x1421d4e27: sbb dil, 0
    rdi = t398;

    // 0x1421d4e2b: shl dil, 6
    rdi = t399;

    // 0x1421d4e2f: and cl, 0x3f
    rcx = t400;

    // 0x1421d4e32: or cl, dil
    rcx = t401;

    // 0x1421d4e38: mov cl, byte ptr [r13 + rdx]
    rcx = t401;

    // 0x1421d4e3d: mov eax, ecx
    rax = t402;

    // 0x1421d4e3f: and al, 2
    rax = t403;

    // 0x1421d4e41: add al, al
    rax = t404;

    // 0x1421d4e43: lea esi, [rcx + 2]
    rsi = t405;

    // 0x1421d4e46: mov edi, esi
    rdi = t405;

    // 0x1421d4e48: add sil, al
    rsi = t406;

    // 0x1421d4e4b: and dil, 7
    rdi = t407;

    // 0x1421d4e4f: and sil, 7
    rsi = t408;

    // 0x1421d4e53: mov r8d, ecx
    r8 = t409;

    // 0x1421d4e56: shr r8b, 3
    r8 = t410;

    // 0x1421d4e5e: setb r9b
    r9 = t411;

    // 0x1421d4e62: add r8b, r9b
    r8 = t412;

    // 0x1421d4e65: mov r10d, r8d
    r10 = t413;

    // 0x1421d4e68: and r10b, 7
    r10 = t414;

    // 0x1421d4e6f: mov eax, r8d
    rax = t415;

    // 0x1421d4e72: sbb al, 0
    rax = t416;

    // 0x1421d4e74: mov edi, eax
    rdi = t417;

    // 0x1421d4e76: shl al, 3
    rax = t418;

    // 0x1421d4e7c: and dil, 7
    rdi = t419;

    // 0x1421d4e80: shr cl, 6
    rcx = t420;

    // 0x1421d4e86: seta sil
    rsi = t421;

    // 0x1421d4e8a: sub r8b, r12b
    r8 = t422;

    // 0x1421d4e8d: and r8b, 7
    r8 = t423;

    // 0x1421d4e95: sete bl
    rbx = t424;

    // 0x1421d4e98: and bl, r9b
    rbx = t425;

    // 0x1421d4e9b: or bl, sil
    rbx = t426;

    // 0x1421d4e9e: add bl, cl
    rbx = t427;

    // 0x1421d4ea3: sbb bl, 0
    rbx = t428;

    // 0x1421d4ea6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18987;

    // 0x1421d4eaa: mov rsi, qword ptr [rbp - 0x68]
    rsi = v20008;

    // 0x1421d4ebe: imul rdi, qword ptr [rbp - 0x60]
    rdi = t429;

    // 0x1421d4ec3: add rdi, rsi
    rdi = t430;

    // 0x1421d4ed0: mov r12, qword ptr [rbp - 0x20]
    r12 = v19817;

    // 0x1421d4ed7: mov rcx, rdi
    rcx = v23392;

    // 0x1421d4eda: sub rcx, r9
    rcx = t431;

    // 0x1421d4ee7: add r10, rcx
    r10 = t432;

    // 0x1421d4eea: shl bl, 6
    rbx = t433;

    // 0x1421d4ef1: mov r13, qword ptr [rbp - 0x40]
    r13 = v19354;

    // 0x1421d4ef5: imul r10, r13
    r10 = v23423;

    // 0x1421d4f18: mov rbx, qword ptr [rbp - 0x78]
    rbx = v19939;

    // 0x1421d4f1c: lea r11, [rbx + rcx]
    r11 = v23473;

    // 0x1421d4f31: mov r8, rcx
    r8 = v23460;

    // 0x1421d4f4b: mov rax, qword ptr [rbp - 0x50]
    rax = v18912;

    // 0x1421d4f63: add rdx, rbx
    rdx = v23549;

    // 0x1421d4f66: sub rax, r10
    rax = t434;

    // 0x1421d4f69: add rdx, rax
    rdx = t435;

    // 0x1421d4f6c: mov r11, qword ptr [rbp - 0x38]
    r11 = v18884;

    // 0x1421d4f73: add r9, r10
    r9 = t436;

    // 0x1421d4f76: mov rsi, r15
    rsi = v22827;

    // 0x1421d4f79: imul rdx, r15
    rdx = v23567;

    // 0x1421d4f7d: add r9, rdx
    r9 = t437;

    // 0x1421d4f8a: mov r15d, dword ptr [rax + r9]
    r15 = 0x766486f4;

    // 0x1421d4f98: mov rbx, r12
    rbx = v23402;

    // 0x1421d4f9e: mov rdx, r11
    rdx = v23575;

    // 0x1421d4fa1: mov r12, r11
    r12 = v23575;

    // 0x1421d4fcb: sub rdi, rax
    rdi = t438;

    // 0x1421d4fd8: add rdx, rdi
    rdx = t439;

    // 0x1421d4fdb: mov r11, rsi
    r11 = v23593;

    // 0x1421d4fde: imul r10, rsi
    r10 = v23646;

    // 0x1421d4fe2: mov rdi, qword ptr [r10 + r9]
    rdi = v16679;

    // 0x1421d4fe6: imul rdx, r13
    rdx = v23673;

    // 0x1421d4fea: add rcx, rdi
    rcx = v23687;

    // 0x1421d4ff7: and rcx, rsi
    rcx = t440;

    // 0x1421d4ffa: shr rdi, 0x29
    rdi = t441;

    // 0x1421d5001: adc edi, r8d
    rdi = t442;

    // 0x1421d5004: shl rdi, 0x29
    rdi = t443;

    // 0x1421d5008: add rdi, rcx
    rdi = t444;

    // 0x1421d5015: add rcx, rdi
    rcx = t445;

    // 0x1421d5018: mov rsi, qword ptr [rbp - 0x50]
    rsi = v18912;

    // 0x1421d501f: sub rsi, rdx
    rsi = t446;

    // 0x1421d5022: add rcx, rsi
    rcx = t447;

    // 0x1421d5028: add rax, rdx
    rax = t448;

    // 0x1421d502b: imul rcx, r11
    rcx = v23777;

    // 0x1421d502f: mov r14, r11
    r14 = v23681;

    // 0x1421d5032: add rax, rcx
    rax = t449;

    // 0x1421d5073: or ecx, edx
    rcx = 0x53cb2c5b;

    // 0x1421d50bf: mov r12, r9
    r12 = v23939;

    // 0x1421d50c6: imul edx, edi
    rdx = 0x52215a9a;

    // 0x1421d50d3: imul r8, qword ptr [rbp - 0x130]
    r8 = t450;

    // 0x1421d50de: and edi, r8d
    rdi = t451;

    // 0x1421d50e1: lea esi, [r15 + r8]
    rsi = t452;

    // 0x1421d50e5: mov r9, r8
    r9 = v24026;

    // 0x1421d50ef: mov r8d, esi
    r8 = t452;

    // 0x1421d50f2: sub esi, edi
    rsi = t453;

    // 0x1421d50f4: sub esi, edi
    rsi = t454;

    // 0x1421d5105: and r10d, ebx
    r10 = 0x486f4;

    // 0x1421d5108: and r8d, ebx
    r8 = t455;

    // 0x1421d510b: and esi, ebx
    rsi = t456;

    // 0x1421d5110: shr r11d, 0x14
    r11 = 0x766;

    // 0x1421d5114: mov ebx, r9d
    rbx = t457;

    // 0x1421d5117: shr ebx, 0x14
    rbx = t458;

    // 0x1421d511a: shr edi, 0x13
    rdi = t459;

    // 0x1421d5120: adc di, 0
    rdi = t460;

    // 0x1403c29d3: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x1403c29d8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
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
    *(uint8_t*)0x7fff001fee77 = t468;
    *(uint8_t*)0x7fff001fee76 = t469;
    *(uint8_t*)0x7fff001fee75 = t470;
    *(uint8_t*)0x7fff001fee74 = t471;
    *(uint8_t*)0x7fff001fee73 = t472;
    *(uint8_t*)0x7fff001fee72 = t473;
    *(uint8_t*)0x7fff001fee71 = t474;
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
    *(uint8_t*)0x7fff001fee97 = t475;
    *(uint8_t*)0x7fff001fee96 = t476;
    *(uint8_t*)0x7fff001fee95 = t477;
    *(uint8_t*)0x7fff001fee94 = t478;
    *(uint8_t*)0x7fff001fee93 = t479;
    *(uint8_t*)0x7fff001fee92 = t480;
    *(uint8_t*)0x7fff001fee91 = t481;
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
    *(uint8_t*)0x7fff001feecf = t482;
    *(uint8_t*)0x7fff001feece = t483;
    *(uint8_t*)0x7fff001feecd = t484;
    *(uint8_t*)0x7fff001feecc = t485;
    *(uint8_t*)0x7fff001feecb = t486;
    *(uint8_t*)0x7fff001feeca = t487;
    *(uint8_t*)0x7fff001feec9 = t488;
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
    *(uint8_t*)0x7fff001fee27 = t489;
    *(uint8_t*)0x7fff001fee26 = t490;
    *(uint8_t*)0x7fff001fee25 = t491;
    *(uint8_t*)0x7fff001fee24 = t492;
    *(uint8_t*)0x7fff001fee23 = t493;
    *(uint8_t*)0x7fff001fee22 = t494;
    *(uint8_t*)0x7fff001fee21 = t495;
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
    *(uint8_t*)0x7fff001fef2f = t496;
    *(uint8_t*)0x7fff001fef2e = t497;
    *(uint8_t*)0x7fff001fef2d = t498;
    *(uint8_t*)0x7fff001fef2c = t499;
    *(uint8_t*)0x7fff001fef2b = t500;
    *(uint8_t*)0x7fff001fef2a = t501;
    *(uint8_t*)0x7fff001fef29 = t502;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t503;
    *(uint8_t*)0x7fff001fef3e = t504;
    *(uint8_t*)0x7fff001fef3d = t505;
    *(uint8_t*)0x7fff001fef3c = t506;
    *(uint8_t*)0x7fff001fef3b = t507;
    *(uint8_t*)0x7fff001fef3a = t508;
    *(uint8_t*)0x7fff001fef39 = t509;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t510;
    *(uint8_t*)0x7fff001fef46 = t511;
    *(uint8_t*)0x7fff001fef45 = t512;
    *(uint8_t*)0x7fff001fef44 = t513;
    *(uint8_t*)0x7fff001fef43 = t514;
    *(uint8_t*)0x7fff001fef42 = t515;
    *(uint8_t*)0x7fff001fef41 = t516;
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
    *(uint8_t*)0x7fff001fef67 = t517;
    *(uint8_t*)0x7fff001fef66 = t518;
    *(uint8_t*)0x7fff001fef65 = t519;
    *(uint8_t*)0x7fff001fef64 = t520;
    *(uint8_t*)0x7fff001fef63 = t521;
    *(uint8_t*)0x7fff001fef62 = t522;
    *(uint8_t*)0x7fff001fef61 = t523;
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
    *(uint8_t*)0x7fff001fef97 = t524;
    *(uint8_t*)0x7fff001fef96 = t525;
    *(uint8_t*)0x7fff001fef95 = t526;
    *(uint8_t*)0x7fff001fef94 = t527;
    *(uint8_t*)0x7fff001fef93 = t528;
    *(uint8_t*)0x7fff001fef92 = t529;
    *(uint8_t*)0x7fff001fef91 = t530;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t531;
    *(uint8_t*)0x7fff001fef9e = t532;
    *(uint8_t*)0x7fff001fef9d = t533;
    *(uint8_t*)0x7fff001fef9c = t534;
    *(uint8_t*)0x7fff001fef9b = t535;
    *(uint8_t*)0x7fff001fef9a = t536;
    *(uint8_t*)0x7fff001fef99 = t537;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t538;
    *(uint8_t*)0x7fff001fefb6 = t539;
    *(uint8_t*)0x7fff001fefb5 = t540;
    *(uint8_t*)0x7fff001fefb4 = t541;
    *(uint8_t*)0x7fff001fefb3 = t542;
    *(uint8_t*)0x7fff001fefb2 = t543;
    *(uint8_t*)0x7fff001fefb1 = t544;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403c29e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412ecea1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412eceb2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142477965: push rbp
    *(uint8_t*)0x7fff001fee37 = t517;
    *(uint8_t*)0x7fff001fee36 = t518;
    *(uint8_t*)0x7fff001fee35 = t519;
    *(uint8_t*)0x7fff001fee34 = t520;
    *(uint8_t*)0x7fff001fee33 = t521;
    *(uint8_t*)0x7fff001fee32 = t522;
    *(uint8_t*)0x7fff001fee31 = t523;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142477992: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v2806;

    // 0x1424779a5: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xbabe70611b7c2817;

    // 0x1424779ab: mov qword ptr [rbp - 0x230], rdx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v2836;

    // 0x1424779be: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xbabe70611b7c2818;

    // 0x1424779c7: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v2866;

    // 0x1424779da: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3c0c71fcfd0b17e;

    // 0x1424779e0: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v2898;

    // 0x1424779f1: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3c0c71fcfd0b17d;

    // 0x142477a6f: mov qword ptr [rbp - 0x170], rbx
    *(uint64_t*)0x7fff001fecc0 = v2988;

    // 0x142477acb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3157;

    // 0x142477ad6: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = 0x1f;
    *(uint8_t*)0x7fff001fec7e = 0x4c;
    *(uint8_t*)0x7fff001fec7d = 0x9;
    *(uint8_t*)0x7fff001fec7c = 0x85;
    *(uint8_t*)0x7fff001fec7b = 0x5d;
    *(uint8_t*)0x7fff001fec7a = 0xf;
    *(uint8_t*)0x7fff001fec79 = 0x3f;
    *(uint64_t*)0x7fff001fec78 = v2982;

    // 0x142477af5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4da0e019d956b55b;

    // 0x142477afc: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3232;

    // 0x142477b1b: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3265;

    // 0x142477b34: mov qword ptr [rbp - 0x200], rdx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3294;

    // 0x142477b6e: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v3365;

    // 0x142477bb0: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t545;
    *(uint8_t*)0x7fff001fec56 = t546;
    *(uint8_t*)0x7fff001fec55 = t547;
    *(uint8_t*)0x7fff001fec54 = t548;
    *(uint8_t*)0x7fff001fec53 = t549;
    *(uint8_t*)0x7fff001fec52 = t550;
    *(uint8_t*)0x7fff001fec51 = t551;
    *(uint64_t*)0x7fff001fec50 = v3445;

    // 0x142477bb7: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t552;
    *(uint8_t*)0x7fff001fed46 = t553;
    *(uint8_t*)0x7fff001fed45 = t554;
    *(uint8_t*)0x7fff001fed44 = t555;
    *(uint8_t*)0x7fff001fed43 = t556;
    *(uint8_t*)0x7fff001fed42 = t557;
    *(uint8_t*)0x7fff001fed41 = t558;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x142477bc1: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = t559;
    *(uint8_t*)0x7fff001fec5e = t560;
    *(uint8_t*)0x7fff001fec5d = t561;
    *(uint8_t*)0x7fff001fec5c = t562;
    *(uint8_t*)0x7fff001fec5b = t563;
    *(uint8_t*)0x7fff001fec5a = t564;
    *(uint8_t*)0x7fff001fec59 = t565;
    *(uint64_t*)0x7fff001fec58 = v3469;

    // 0x142477bcc: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3487;

    // 0x142477be4: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = t566;
    *(uint8_t*)0x7fff001fec46 = t567;
    *(uint8_t*)0x7fff001fec45 = t568;
    *(uint8_t*)0x7fff001fec44 = t569;
    *(uint8_t*)0x7fff001fec43 = t570;
    *(uint8_t*)0x7fff001fec42 = t571;
    *(uint8_t*)0x7fff001fec41 = t572;
    *(uint64_t*)0x7fff001fec40 = v3508;

    // 0x142477bf3: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t573;
    *(uint8_t*)0x7fff001fed0e = t574;
    *(uint8_t*)0x7fff001fed0d = t575;
    *(uint8_t*)0x7fff001fed0c = t576;
    *(uint8_t*)0x7fff001fed0b = t577;
    *(uint8_t*)0x7fff001fed0a = t578;
    *(uint8_t*)0x7fff001fed09 = t579;
    *(uint64_t*)0x7fff001fed08 = v3529;

    // 0x142477c2a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142477c30: mov dword ptr [rbp - 0x15c], ebx
    *(uint32_t*)0x7fff001fecd4 = 0x1;

    // 0x142477c65: mov qword ptr [rbp - 0x1b0], rax
    *(uint64_t*)0x7fff001fec80 = v3441;

    // 0x142477c78: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142477c82: mov qword ptr [rbp - 0x218], rdi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3688;

    // 0x142477cc5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142477cc8: mov qword ptr [rbp - 0x1c0], r12
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x7f;
    *(uint8_t*)0x7fff001fec74 = 0xff;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x1f;
    *(uint8_t*)0x7fff001fec71 = 0xee;
    *(uint64_t*)0x7fff001fec70 = v2673;

    // 0x142477cd3: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3789;

    // 0x142477cdf: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t580;
    *(uint8_t*)0x7fff001fec4e = t581;
    *(uint8_t*)0x7fff001fec4d = t582;
    *(uint8_t*)0x7fff001fec4c = t583;
    *(uint8_t*)0x7fff001fec4b = t584;
    *(uint8_t*)0x7fff001fec4a = t585;
    *(uint8_t*)0x7fff001fec49 = t586;
    *(uint64_t*)0x7fff001fec48 = v3802;

    // 0x142477cee: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3815;

    // 0x142477cfd: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v3828;

    // 0x142477d0c: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3841;

    // 0x142477d1b: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = t587;
    *(uint8_t*)0x7fff001febfe = t588;
    *(uint8_t*)0x7fff001febfd = t589;
    *(uint8_t*)0x7fff001febfc = t590;
    *(uint8_t*)0x7fff001febfb = t591;
    *(uint8_t*)0x7fff001febfa = t592;
    *(uint8_t*)0x7fff001febf9 = t593;
    *(uint64_t*)0x7fff001febf8 = v3854;

    // 0x142477d2a: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3867;

    // 0x142477d39: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v3880;

    // 0x142477d48: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t594;
    *(uint8_t*)0x7fff001febf6 = t595;
    *(uint8_t*)0x7fff001febf5 = t596;
    *(uint8_t*)0x7fff001febf4 = t597;
    *(uint8_t*)0x7fff001febf3 = t598;
    *(uint8_t*)0x7fff001febf2 = t599;
    *(uint8_t*)0x7fff001febf1 = t600;
    *(uint64_t*)0x7fff001febf0 = v3893;

    // 0x142477d4f: mov qword ptr [r13 + r14], r15
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v3325;

    // 0x142477d5c: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x1;

    // 0x142477d9c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3985;

    // 0x142477ddf: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4061;

    // 0x142477e25: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4137;

    // 0x142477e6b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4213;

    // 0x142477eae: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4289;

    // 0x142477ef1: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4365;

    // 0x142477f2c: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed60 = v4391;

    // 0x142477f4e: cmp rax, rdx
    *(bytes<0>*)<sym> = v4467;

    // 0x142477f51: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4458;

    // 0x142477f74: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4554;

    // 0x142477f8e: cmp rax, rdx
    *(bytes<0>*)<sym> = v4595;

    // 0x142477f94: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4476;

    // 0x142477fb7: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v4653;

    // 0x142477fd9: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v4716;

    // 0x142477fe5: mov dword ptr [rbp - 0x154], edx
    *(uint32_t*)0x7fff001fecdc = 0x0;

    // 0x142478006: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4645;

    // 0x142478014: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4805;

    // 0x14247801e: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3928;

    // 0x142478033: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v4851;

    // 0x142478065: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478075: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478086: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v5001;

    // 0x14247808f: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478094: cmp edi, edx
    *(bytes<0>*)<sym> = 0x8fa7;

    // 0x14247809a: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5044;

    // 0x1424780ad: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v3325;

    // 0x1424780c5: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v5097;

    // 0x14247813e: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v5249;

    // 0x142478150: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5178;

    // 0x142478159: mov dword ptr [rbp - 0x14c], eax
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x142478192: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v5380;

    // 0x1424781a2: mov dword ptr [rbp - 0x150], edx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1424781ac: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424781c2: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247820a: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247821a: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0xb739;

    // 0x142478221: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5554;

    // 0x14247823a: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0xf97cb739;

    // 0x142478255: cmp rdx, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424782f2: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5819;

    // 0x1424782fe: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v5841;

    // 0x14247830c: mov dword ptr [rbp - 0x144], r15d
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x14247831f: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478326: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478345: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247835d: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x8966;

    // 0x142478390: cmp rax, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v6044;

    // 0x1424783c2: imul r8d, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x1424783e6: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v6151;

    // 0x1424783f0: shr edx, 0x11
    *(bytes<0>*)<sym> = t602;

    // 0x1424783f3: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t603;
    *(uint8_t*)0x7fff001fedf6 = t604;
    *(uint8_t*)0x7fff001fedf5 = t605;
    *(uint8_t*)0x7fff001fedf4 = t606;
    *(uint8_t*)0x7fff001fedf3 = t607;
    *(uint8_t*)0x7fff001fedf2 = t608;
    *(uint8_t*)0x7fff001fedf1 = t609;
    *(uint64_t*)0x7fff001fedf0 = v6174;

    // 0x142478409: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t610;
    *(uint8_t*)0x7fff001fed5e = t611;
    *(uint8_t*)0x7fff001fed5d = t612;
    *(uint8_t*)0x7fff001fed5c = t613;
    *(uint8_t*)0x7fff001fed5b = t614;
    *(uint8_t*)0x7fff001fed5a = t615;
    *(uint8_t*)0x7fff001fed59 = t616;
    *(uint64_t*)0x7fff001fed58 = v6137;

    // 0x142478410: shr eax, 0x10
    *(bytes<0>*)<sym> = t617;

    // 0x142478413: mov dword ptr [rbp - 0x148], eax
    *(uint8_t*)0x7fff001feceb = t618;
    *(uint8_t*)0x7fff001fecea = t619;
    *(uint8_t*)0x7fff001fece9 = t620;
    *(uint32_t*)0x7fff001fece8 = v6225;

    // 0x142478458: and ebx, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x14247845b: and r8d, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x142478461: and r11d, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x14247846c: and r15d, 0x3a46
    *(bytes<0>*)<sym> = t622;

    // 0x142478473: add r15d, r15d
    *(bytes<0>*)<sym> = t623;

    // 0x14247847f: add r12d, r13d
    *(bytes<0>*)<sym> = t624;

    // 0x142478482: and r12d, edx
    *(bytes<0>*)<sym> = t625;

    // 0x142478485: neg r15d
    *(bytes<0>*)<sym> = t626;

    // 0x142478488: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478493: shr ebx, 0x10
    *(bytes<0>*)<sym> = t627;

    // 0x142478496: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14247849e: add ecx, r15d
    *(bytes<0>*)<sym> = t628;

    // 0x1424784a1: add ecx, 0x13a46
    *(bytes<0>*)<sym> = t629;

    // 0x1424784a7: lea ebx, [rbx + r9*2]
    *(bytes<0>*)<sym> = t630;

    // 0x1424784ab: and ebx, 0xa79
    *(bytes<0>*)<sym> = t631;

    // 0x1424784b1: and ecx, edx
    *(bytes<0>*)<sym> = t632;

    // 0x1424784b3: cmp r12d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x1424784ba: cmp r12d, r13d
    *(bytes<0>*)<sym> = t634;

    // 0x1424784c6: sub r9d, ebx
    *(bytes<0>*)<sym> = t635;

    // 0x1424784c9: shl r9d, 0x11
    *(bytes<0>*)<sym> = t636;

    // 0x1424784cd: add ecx, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x1424784d0: add ecx, 0x8a780000
    *(bytes<0>*)<sym> = t638;

    // 0x1424784d6: mov dword ptr [r10 + rsi], ecx
    *(uint8_t*)0x7fff001fed63 = t639;
    *(uint8_t*)0x7fff001fed62 = t640;
    *(uint8_t*)0x7fff001fed61 = t641;
    *(uint32_t*)0x7fff001fed60 = v6531;

    // 0x14247853b: cmp rdi, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v6615;

    // 0x142478589: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v6709;

    // 0x14247861f: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v6748;

    // 0x14247864e: mov qword ptr [rbp - 0x190], r12
    *(uint64_t*)0x7fff001feca0 = v6859;

    // 0x1424786ae: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424786bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7057;

    // 0x1424786ea: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v7127;

    // 0x142478763: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v7261;

    // 0x1424787a5: mov qword ptr [rbp - 0x188], rdi
    *(uint64_t*)0x7fff001feca8 = v7311;

    // 0x1424787c0: mov qword ptr [rbp - 0x1a0], r9
    *(uint64_t*)0x7fff001fec90 = v7366;

    // 0x142478806: mov qword ptr [rbp - 0x110], rdx
    *(uint64_t*)0x7fff001fed20 = v7474;

    // 0x142478843: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7570;

    // 0x142478860: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7637;

    // 0x142478871: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7675;

    // 0x1424788aa: and eax, 0x7fffcce6
    *(bytes<0>*)<sym> = t642;

    // 0x1424788af: add eax, eax
    *(bytes<0>*)<sym> = t643;

    // 0x1424788b6: add edx, 0x1cce6
    *(bytes<0>*)<sym> = t644;

    // 0x1424788be: sub edx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1424788c0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t646;
    *(uint8_t*)0x7fff001fedde = t647;
    *(uint8_t*)0x7fff001feddd = t648;
    *(uint8_t*)0x7fff001feddc = t649;
    *(uint8_t*)0x7fff001feddb = t650;
    *(uint8_t*)0x7fff001fedda = t651;
    *(uint8_t*)0x7fff001fedd9 = t652;
    *(uint64_t*)0x7fff001fedd8 = v7818;

    // 0x1424788f4: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v7893;

    // 0x14247891e: mov dword ptr [rbp - 0x134], r15d
    *(uint32_t*)0x7fff001fecfc = 0x0;

    // 0x14247892c: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v7966;

    // 0x14247893e: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v7995;

    // 0x14247894f: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v8027;

    // 0x142478953: and edi, esi
    *(bytes<0>*)<sym> = t621;

    // 0x142478955: mov dword ptr [rbp - 0x140], edi
    *(uint8_t*)0x7fff001fecf3 = t653;
    *(uint8_t*)0x7fff001fecf2 = t654;
    *(uint8_t*)0x7fff001fecf1 = t655;
    *(uint32_t*)0x7fff001fecf0 = v8045;

    // 0x142478965: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v8074;

    // 0x142478969: and r10d, esi
    *(bytes<0>*)<sym> = t621;

    // 0x14247896c: mov dword ptr [rbp - 0x110], r10d
    *(uint8_t*)0x7fff001fed23 = t656;
    *(uint8_t*)0x7fff001fed22 = t657;
    *(uint8_t*)0x7fff001fed21 = t658;
    *(uint32_t*)0x7fff001fed20 = v8092;

    // 0x142478973: and ebx, esi
    *(bytes<0>*)<sym> = t659;

    // 0x142478975: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = t660;
    *(uint8_t*)0x7fff001fedc6 = t661;
    *(uint8_t*)0x7fff001fedc5 = t662;
    *(uint8_t*)0x7fff001fedc4 = t663;
    *(uint32_t*)0x7fff001fedc4 = v8107;

    // 0x14247897b: cmp dword ptr [rbp - 0x80], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478984: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478994: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789a6: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789d2: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789de: cmp dword ptr [rbp - 0x70], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789ee: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424789f4: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x142478a0f: mov dword ptr [rbp - 0xd8], r8d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x142478a1f: mov dword ptr [rbp - 0x4c], eax
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x142478a2b: cmp dword ptr [rbp - 0x74], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478a37: cmp dword ptr [rbp - 0x18], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478a3e: mov dword ptr [rbp - 0x74], eax
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x142478a64: mov dword ptr [rbp - 0x80], r15d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x142478a74: mov dword ptr [rbp - 0x138], ebx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x142478a97: cmp dword ptr [rbp - 0x14c], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478aa0: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x142478aa9: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478aaf: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142478ac8: mov dword ptr [rbp - 0x13c], edi
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x142478b0d: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142478b15: cmp dword ptr [rbp - 0x38], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478b1b: mov dword ptr [rbp - 0x18], eax
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x142478b21: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v8816;

    // 0x142478b73: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x142478be2: cmp r15d, edi
    *(bytes<0>*)<sym> = v8045;

    // 0x142478c16: sub r14d, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x142478c34: shr edx, 0x10
    *(bytes<0>*)<sym> = t665;

    // 0x142478c37: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142478c3e: sub r14d, eax
    *(bytes<0>*)<sym> = t666;

    // 0x142478c4a: and ecx, eax
    *(bytes<0>*)<sym> = t667;

    // 0x142478c4c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t668;
    *(uint8_t*)0x7fff001fedde = t669;
    *(uint8_t*)0x7fff001feddd = t670;
    *(uint8_t*)0x7fff001feddc = t671;
    *(uint8_t*)0x7fff001feddb = t672;
    *(uint8_t*)0x7fff001fedda = t673;
    *(uint8_t*)0x7fff001fedd9 = t674;
    *(uint64_t*)0x7fff001fedd8 = v9343;

    // 0x142478c50: lea eax, [rdx + r14*2]
    *(bytes<0>*)<sym> = t675;

    // 0x142478c54: and eax, 0x6d2b
    *(bytes<0>*)<sym> = t676;

    // 0x142478c5c: cmp edx, ecx
    *(bytes<0>*)<sym> = t677;

    // 0x142478c62: cmp edx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x142478c69: sub r14d, eax
    *(bytes<0>*)<sym> = t679;

    // 0x142478ce7: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9530;

    // 0x142478cf9: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9560;

    // 0x142478d34: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v9629;

    // 0x142478d6d: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v9684;

    // 0x142478dea: shl r14d, 0x11
    *(bytes<0>*)<sym> = t680;

    // 0x142478dee: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t681;
    *(uint8_t*)0x7fff001fedf6 = t682;
    *(uint8_t*)0x7fff001fedf5 = t683;
    *(uint8_t*)0x7fff001fedf4 = t684;
    *(uint8_t*)0x7fff001fedf3 = t685;
    *(uint8_t*)0x7fff001fedf2 = t686;
    *(uint8_t*)0x7fff001fedf1 = t687;
    *(uint64_t*)0x7fff001fedf0 = v9834;

    // 0x142478e01: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x24;

    // 0x142478e0a: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v9876;

    // 0x142478e21: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe0a2d48e8522b2d8;

    // 0x142478e2a: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x142478e72: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1bf90fd1e749ce4b;

    // 0x142478e7c: mov dword ptr [rbp - 0x98], r8d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x142478ebf: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd3f5f56ad0fc38f1;

    // 0x142478eca: mov dword ptr [rbp - 0x38], ebx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x142478efd: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v10160;

    // 0x142478f0b: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v10189;

    // 0x142478f6c: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v10300;

    // 0x142478f90: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v10341;

    // 0x142479010: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10490;

    // 0x14247902b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x662d2761c4b681b8;

    // 0x142479032: mov dword ptr [rbp - 0xc], r15d
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x142479071: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x27796a248f6bd919;

    // 0x142479078: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1424790b8: mov qword ptr [rcx + r8], r9
    *(uint64_t*)0x7fff001fed60 = v10675;

    // 0x1424790db: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6085e8cc04657e5c;

    // 0x1424790e6: lea edi, [rdi + rcx - 0x12d60000]
    *(bytes<0>*)<sym> = t688;

    // 0x1424790f4: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14247912d: mov dword ptr [rcx + r8], edi
    *(uint8_t*)0x7fff001fed63 = t689;
    *(uint8_t*)0x7fff001fed62 = t690;
    *(uint8_t*)0x7fff001fed61 = t691;
    *(uint32_t*)0x7fff001fed60 = v10743;

    // 0x14247913b: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10817;

    // 0x142479179: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v10907;

    // 0x142479187: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10929;

    // 0x1424791d3: and edi, eax
    *(bytes<0>*)<sym> = t692;

    // 0x1424791e0: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v11025;

    // 0x1424791ee: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11045;

    // 0x14247921e: cmp r8, r13
    *(bytes<0>*)<sym> = t693;

    // 0x142479221: adc edx, eax
    *(bytes<0>*)<sym> = t694;

    // 0x142479226: cmp r8, r11
    *(bytes<0>*)<sym> = t695;

    // 0x142479229: sbb edx, edi
    *(bytes<0>*)<sym> = t696;

    // 0x142479240: mov dword ptr [rax + rdi], r8d
    *(uint32_t*)0x7fff001fed60 = 0x24;

    // 0x142479284: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t697;
    *(uint8_t*)0x7fff001fed0e = t698;
    *(uint8_t*)0x7fff001fed0d = t699;
    *(uint8_t*)0x7fff001fed0c = t700;
    *(uint8_t*)0x7fff001fed0b = t701;
    *(uint8_t*)0x7fff001fed0a = t702;
    *(uint8_t*)0x7fff001fed09 = t703;
    *(uint64_t*)0x7fff001fed08 = v11244;

    // 0x1424792ac: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v11242;

    // 0x1424793ca: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xffffffffbe5f7059;

    // 0x1424793d2: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424793d8: cmp r11, r10
    *(bytes<0>*)<sym> = v11494;

    // 0x1424793de: cmp r11, r8
    *(bytes<0>*)<sym> = v11494;

    // 0x1424793ec: mov qword ptr [r10], r8
    *(uint64_t*)0x7fff001fee40 = v11629;

    // 0x1424793f6: mov qword ptr [r10 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t704;
    *(uint8_t*)0x7fff001fee4e = t705;
    *(uint8_t*)0x7fff001fee4d = t706;
    *(uint8_t*)0x7fff001fee4c = t707;
    *(uint8_t*)0x7fff001fee4b = t708;
    *(uint8_t*)0x7fff001fee4a = t709;
    *(uint8_t*)0x7fff001fee49 = t710;
    *(uint64_t*)0x7fff001fee48 = v11642;

    // 0x1424793fa: mov qword ptr [r10 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t711;
    *(uint8_t*)0x7fff001fee76 = t712;
    *(uint8_t*)0x7fff001fee75 = t713;
    *(uint8_t*)0x7fff001fee74 = t714;
    *(uint8_t*)0x7fff001fee73 = t715;
    *(uint8_t*)0x7fff001fee72 = t716;
    *(uint8_t*)0x7fff001fee71 = t717;
    *(uint64_t*)0x7fff001fee70 = v11349;

    // 0x1424793fe: mov qword ptr [r10 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v11415;

    // 0x142479405: mov qword ptr [r10 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t718;
    *(uint8_t*)0x7fff001fef66 = t719;
    *(uint8_t*)0x7fff001fef65 = t720;
    *(uint8_t*)0x7fff001fef64 = t721;
    *(uint8_t*)0x7fff001fef63 = t722;
    *(uint8_t*)0x7fff001fef62 = t723;
    *(uint8_t*)0x7fff001fef61 = t724;
    *(uint64_t*)0x7fff001fef60 = v11462;

    // 0x142479505: mov qword ptr [r10 + 0x128], rsi
    *(uint64_t*)0x7fff001fef68 = v11802;

    // 0x14247952b: mov qword ptr [r10 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v12014;

    // 0x142479532: mov qword ptr [r10 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v12001;

    // 0x1424795ea: mov qword ptr [r10 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t725;
    *(uint8_t*)0x7fff001fefb6 = t726;
    *(uint8_t*)0x7fff001fefb5 = t727;
    *(uint8_t*)0x7fff001fefb4 = t728;
    *(uint8_t*)0x7fff001fefb3 = t729;
    *(uint8_t*)0x7fff001fefb2 = t730;
    *(uint8_t*)0x7fff001fefb1 = t731;
    *(uint64_t*)0x7fff001fefb0 = v12202;

    // 0x142479698: mov qword ptr [r10 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v12393;

    // 0x1427b0bf8: push rbp
    *(uint8_t*)0x7fff001fee37 = t732;
    *(uint8_t*)0x7fff001fee36 = t733;
    *(uint8_t*)0x7fff001fee35 = t734;
    *(uint8_t*)0x7fff001fee34 = t735;
    *(uint8_t*)0x7fff001fee33 = t736;
    *(uint8_t*)0x7fff001fee32 = t737;
    *(uint8_t*)0x7fff001fee31 = t738;
    *(uint64_t*)0x7fff001fee30 = v12530;

    // 0x1427b0cba: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v12559;

    // 0x1427b0ce6: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v12702;

    // 0x1427b0cfc: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v12818;

    // 0x1427b0d42: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v12898;

    // 0x1427b0d5a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v12920;

    // 0x1427b0d68: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1c0a54b83e5cb999;

    // 0x1427b0d7d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1c0a54b83e5cb99a;

    // 0x1427b0d99: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v12987;

    // 0x1427b0da7: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v12979;

    // 0x1427b0daf: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v13039;

    // 0x1427b0dbb: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t739;
    *(uint8_t*)0x7fff001fecee = t740;
    *(uint8_t*)0x7fff001feced = t741;
    *(uint8_t*)0x7fff001fecec = t742;
    *(uint8_t*)0x7fff001feceb = t743;
    *(uint8_t*)0x7fff001fecea = t744;
    *(uint8_t*)0x7fff001fece9 = t745;
    *(uint64_t*)0x7fff001fece8 = v13052;

    // 0x1427b0dc7: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t746;
    *(uint8_t*)0x7fff001fece6 = t747;
    *(uint8_t*)0x7fff001fece5 = t748;
    *(uint8_t*)0x7fff001fece4 = t749;
    *(uint8_t*)0x7fff001fece3 = t750;
    *(uint8_t*)0x7fff001fece2 = t751;
    *(uint8_t*)0x7fff001fece1 = t752;
    *(uint64_t*)0x7fff001fece0 = v13065;

    // 0x1427b0dd3: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v13078;

    // 0x1427b0de2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t753;
    *(uint8_t*)0x7fff001fedae = t754;
    *(uint8_t*)0x7fff001fedad = t755;
    *(uint8_t*)0x7fff001fedac = t756;
    *(uint8_t*)0x7fff001fedab = t757;
    *(uint8_t*)0x7fff001fedaa = t758;
    *(uint8_t*)0x7fff001feda9 = t759;
    *(uint64_t*)0x7fff001feda8 = v13091;

    // 0x1427b0df1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v13104;

    // 0x1427b0e00: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t760;
    *(uint8_t*)0x7fff001fecd6 = t761;
    *(uint8_t*)0x7fff001fecd5 = t762;
    *(uint8_t*)0x7fff001fecd4 = t763;
    *(uint8_t*)0x7fff001fecd3 = t764;
    *(uint8_t*)0x7fff001fecd2 = t765;
    *(uint8_t*)0x7fff001fecd1 = t766;
    *(uint64_t*)0x7fff001fecd0 = v13117;

    // 0x1427b0e0f: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v13130;

    // 0x1427b0e1e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t767;
    *(uint8_t*)0x7fff001fee16 = t768;
    *(uint8_t*)0x7fff001fee15 = t769;
    *(uint8_t*)0x7fff001fee14 = t770;
    *(uint8_t*)0x7fff001fee13 = t771;
    *(uint8_t*)0x7fff001fee12 = t772;
    *(uint8_t*)0x7fff001fee11 = t773;
    *(uint64_t*)0x7fff001fee10 = v13143;

    // 0x1427b0e2a: mov qword ptr [rbp - 0x190], rcx
    *(uint64_t*)0x7fff001feca0 = v13156;

    // 0x1427b0e39: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v13169;

    // 0x1427b0e48: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t774;
    *(uint8_t*)0x7fff001fec9e = t775;
    *(uint8_t*)0x7fff001fec9d = t776;
    *(uint8_t*)0x7fff001fec9c = t777;
    *(uint8_t*)0x7fff001fec9b = t778;
    *(uint8_t*)0x7fff001fec9a = t779;
    *(uint8_t*)0x7fff001fec99 = t780;
    *(uint64_t*)0x7fff001fec98 = v13182;

    // 0x1427b0e57: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13195;

    // 0x1427b0e66: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13208;

    // 0x1427b0e71: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v13221;

    // 0x1427b0eb4: cmp r11, r9
    *(bytes<0>*)<sym> = 0xbfc4f858ba82201c;

    // 0x1427b0f1f: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v13306;

    // 0x1427b0f33: mov qword ptr [rbp - 0x168], rbx
    *(uint64_t*)0x7fff001fecc8 = v13440;

    // 0x1427b0f49: mov qword ptr [rbp - 0x178], r14
    *(uint64_t*)0x7fff001fecb8 = v13467;

    // 0x1427b0f54: mov qword ptr [rbp - 0x180], rcx
    *(uint64_t*)0x7fff001fecb0 = v13486;

    // 0x1427b0f5f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v13505;

    // 0x1427b0f7b: movdqu xmmword ptr [rax + r9], xmm1
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint8_t*)0x7fff001ff068 = 0x0;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint128_t*)0x7fff001ff060 = 0x0;

    // 0x1427b0fc5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13605;

    // 0x1427b0fd6: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v13605;

    // 0x1427b1028: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x7fff001ff0b7 = 0x92;
    *(uint8_t*)0x7fff001ff0b6 = 0xdd;
    *(uint8_t*)0x7fff001ff0b5 = 0x9a;
    *(uint8_t*)0x7fff001ff0b4 = 0x8;
    *(uint8_t*)0x7fff001ff0b3 = 0xfb;
    *(uint8_t*)0x7fff001ff0b2 = 0x20;
    *(uint8_t*)0x7fff001ff0b1 = 0xc0;
    *(uint64_t*)0x7fff001ff0b0 = v13697;

    // 0x1427b1099: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v13822;

    // 0x1427b10c7: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v13882;

    // 0x1427b10de: mov qword ptr [rbp - 0x140], r12
    *(uint64_t*)0x7fff001fecf0 = v12520;

    // 0x1427b10fc: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v13953;

    // 0x1427b1127: mov qword ptr [rbp - 0x138], r13
    *(uint64_t*)0x7fff001fecf8 = v12557;

    // 0x1427b1131: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14024;

    // 0x1427b115c: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14082;

    // 0x1427b116d: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v12592;

    // 0x1427b11c9: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v14202;

    // 0x1427b11d4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v14229;

    // 0x1427b1209: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffe011c0;

    // 0x1427b1230: cmp r13d, r9d
    *(bytes<0>*)<sym> = 0xff800100;

    // 0x1427b1239: test r12d, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x1427b127e: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v14470;

    // 0x1427b12e5: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v14577;

    // 0x1427b12ff: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v14531;

    // 0x1427b133a: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t781;
    *(uint8_t*)0x7fff001fed1e = t782;
    *(uint8_t*)0x7fff001fed1d = t783;
    *(uint8_t*)0x7fff001fed1c = t784;
    *(uint8_t*)0x7fff001fed1b = t785;
    *(uint8_t*)0x7fff001fed1a = t786;
    *(uint8_t*)0x7fff001fed19 = t787;
    *(uint64_t*)0x7fff001fed18 = v14680;

    // 0x1427b13bd: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v14444;

    // 0x1427b13ce: mov qword ptr [rbp - 0x110], r15
    *(uint64_t*)0x7fff001fed20 = v14855;

    // 0x1427b13e0: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v14876;

    // 0x1427b1403: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x34ba905484133777;

    // 0x1427b140b: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1427b1441: movdqu xmmword ptr [rcx + rsi], xmm0
    *(uint8_t*)0x7fff001ff0c7 = 0x36;
    *(uint8_t*)0x7fff001ff0c6 = 0x3a;
    *(uint8_t*)0x7fff001ff0c5 = 0xaa;
    *(uint8_t*)0x7fff001ff0c4 = 0xf2;
    *(uint8_t*)0x7fff001ff0c3 = 0x36;
    *(uint8_t*)0x7fff001ff0c2 = 0x3a;
    *(uint8_t*)0x7fff001ff0c1 = 0xaa;
    *(uint8_t*)0x7fff001ff0c0 = 0xf2;
    *(uint8_t*)0x7fff001ff0bf = 0x36;
    *(uint8_t*)0x7fff001ff0be = 0x3a;
    *(uint8_t*)0x7fff001ff0bd = 0xaa;
    *(uint8_t*)0x7fff001ff0bc = 0xf2;
    *(uint8_t*)0x7fff001ff0bb = 0x36;
    *(uint8_t*)0x7fff001ff0ba = 0x3a;
    *(uint8_t*)0x7fff001ff0b9 = 0xaa;
    *(uint128_t*)0x7fff001ff0b8 = 0x363aaaf2363aaaf2363aaaf2363aaaf2;

    // 0x1427b1453: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v14910;

    // 0x1427b1466: cmp r8, rax
    *(bytes<0>*)<sym> = 0x708849a1629d364;

    // 0x1427b146f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v15051;

    // 0x1427b14a6: movdqu xmmword ptr [rcx + r8], xmm1
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;

    // 0x1427b14c4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xf122c33f8765702;

    // 0x1427b14cf: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1427b14d7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15179;

    // 0x1427b15cd: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15466;

    // 0x1427b15da: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v15488;

    // 0x1427b161c: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v15548;

    // 0x1427b163a: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v15590;

    // 0x1427b1674: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v15652;

    // 0x1427b1718: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v15847;

    // 0x1427b17b9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4cbc2a1dbfd96577;

    // 0x1427b17d0: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16051;

    // 0x1427b1803: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v16122;

    // 0x1427b180d: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v15864;

    // 0x1427b182c: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v16183;

    // 0x1427b18b4: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v16342;

    // 0x1427b18ce: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9165dfef9560930d;

    // 0x1427b18d5: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v16383;

    // 0x1427b1919: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint64_t*)0x7fff001ff0e5 = v16440;

    // 0x1427b1933: cmp r9, rax
    *(bytes<0>*)<sym> = 0x4124aaea3e5f19a;

    // 0x1427b193b: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1427b1974: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v16440;

    // 0x1427b199a: cmp r9, rsi
    *(bytes<0>*)<sym> = 0xea112ea88e4c2de1;

    // 0x1427b19a2: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1427b19d6: mov qword ptr [r8 + rcx], r10
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x1;
    *(uint8_t*)0x7fff001ff05b = 0x40;
    *(uint8_t*)0x7fff001ff05a = 0x31;
    *(uint8_t*)0x7fff001ff059 = 0x19;
    *(uint64_t*)0x7fff001ff058 = v16664;

    // 0x1427b19ec: mov qword ptr [r10 + rcx], r8
    *(uint8_t*)0x7fff001ff0af = t788;
    *(uint8_t*)0x7fff001ff0ae = t789;
    *(uint8_t*)0x7fff001ff0ad = t790;
    *(uint8_t*)0x7fff001ff0ac = t791;
    *(uint8_t*)0x7fff001ff0ab = t792;
    *(uint8_t*)0x7fff001ff0aa = t793;
    *(uint8_t*)0x7fff001ff0a9 = t794;
    *(uint64_t*)0x7fff001ff0a8 = v16679;

    // 0x1427b19fa: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v16705;

    // 0x1427b1a55: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v16820;

    // 0x1427b1aa7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16939;

    // 0x1427b1abb: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v16973;

    // 0x1427b1ad8: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v17006;

    // 0x1427b1bd0: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v17280;

    // 0x1427b1bde: mov qword ptr [r11], r12
    *(uint8_t*)0x7fff001fee47 = 0x78;
    *(uint8_t*)0x7fff001fee46 = 0xdb;
    *(uint8_t*)0x7fff001fee45 = 0x5c;
    *(uint8_t*)0x7fff001fee44 = 0x2c;
    *(uint8_t*)0x7fff001fee43 = 0x52;
    *(uint8_t*)0x7fff001fee42 = 0x89;
    *(uint8_t*)0x7fff001fee41 = 0xf9;
    *(uint64_t*)0x7fff001fee40 = v16973;

    // 0x1427b1be1: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t795;
    *(uint8_t*)0x7fff001fee4e = t796;
    *(uint8_t*)0x7fff001fee4d = t797;
    *(uint8_t*)0x7fff001fee4c = t798;
    *(uint8_t*)0x7fff001fee4b = t799;
    *(uint8_t*)0x7fff001fee4a = t800;
    *(uint8_t*)0x7fff001fee49 = t801;
    *(uint64_t*)0x7fff001fee48 = v17198;

    // 0x1427b1c8d: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t802;
    *(uint8_t*)0x7fff001fee76 = t803;
    *(uint8_t*)0x7fff001fee75 = t804;
    *(uint8_t*)0x7fff001fee74 = t805;
    *(uint8_t*)0x7fff001fee73 = t806;
    *(uint8_t*)0x7fff001fee72 = t807;
    *(uint8_t*)0x7fff001fee71 = t808;
    *(uint64_t*)0x7fff001fee70 = v17527;

    // 0x1427b1ccc: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t809;
    *(uint8_t*)0x7fff001fef2e = t810;
    *(uint8_t*)0x7fff001fef2d = t811;
    *(uint8_t*)0x7fff001fef2c = t812;
    *(uint8_t*)0x7fff001fef2b = t813;
    *(uint8_t*)0x7fff001fef2a = t814;
    *(uint8_t*)0x7fff001fef29 = t815;
    *(uint64_t*)0x7fff001fef28 = v17596;

    // 0x1427b1d54: mov qword ptr [r11 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17763;

    // 0x1427b1e1b: mov qword ptr [r11 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v17924;

    // 0x1427b1e77: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v18096;

    // 0x1427b1e7e: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v18088;

    // 0x1427b1f2e: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t816;
    *(uint8_t*)0x7fff001fefb6 = t817;
    *(uint8_t*)0x7fff001fefb5 = t818;
    *(uint8_t*)0x7fff001fefb4 = t819;
    *(uint8_t*)0x7fff001fefb3 = t820;
    *(uint8_t*)0x7fff001fefb2 = t821;
    *(uint8_t*)0x7fff001fefb1 = t822;
    *(uint64_t*)0x7fff001fefb0 = v18357;

    // 0x1427b1f6e: mov qword ptr [r11 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x36;
    *(uint8_t*)0x7fff001fefc6 = 0x3a;
    *(uint8_t*)0x7fff001fefc5 = 0xaa;
    *(uint8_t*)0x7fff001fefc4 = 0xf2;
    *(uint8_t*)0x7fff001fefc3 = 0x36;
    *(uint8_t*)0x7fff001fefc2 = 0x3a;
    *(uint8_t*)0x7fff001fefc1 = 0xaa;
    *(uint64_t*)0x7fff001fefc0 = v18431;

    // 0x1427b1f75: mov qword ptr [r11 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x36;
    *(uint8_t*)0x7fff001fefbe = 0x3a;
    *(uint8_t*)0x7fff001fefbd = 0xaa;
    *(uint8_t*)0x7fff001fefbc = 0xf2;
    *(uint8_t*)0x7fff001fefbb = 0x36;
    *(uint8_t*)0x7fff001fefba = 0x3a;
    *(uint8_t*)0x7fff001fefb9 = 0xaa;
    *(uint64_t*)0x7fff001fefb8 = v18423;

    // 0x1427b201a: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xae;
    *(uint8_t*)0x7fff001fefde = 0xeb;
    *(uint8_t*)0x7fff001fefdd = 0x29;
    *(uint8_t*)0x7fff001fefdc = 0x20;
    *(uint8_t*)0x7fff001fefdb = 0xde;
    *(uint8_t*)0x7fff001fefda = 0x90;
    *(uint8_t*)0x7fff001fefd9 = 0x19;
    *(uint64_t*)0x7fff001fefd8 = v18631;

    // 0x1421d4227: push rbp
    *(uint8_t*)0x7fff001fee37 = t823;
    *(uint8_t*)0x7fff001fee36 = t824;
    *(uint8_t*)0x7fff001fee35 = t825;
    *(uint8_t*)0x7fff001fee34 = t826;
    *(uint8_t*)0x7fff001fee33 = t827;
    *(uint8_t*)0x7fff001fee32 = t828;
    *(uint8_t*)0x7fff001fee31 = t829;
    *(uint64_t*)0x7fff001fee30 = v18857;

    // 0x1421d4242: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18886;

    // 0x1421d4264: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v18912;

    // 0x1421d42fb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d4302: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v19096;

    // 0x1421d430c: mov dword ptr [rbp - 0xc8], edi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x1;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x1421d431f: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v19004;

    // 0x1421d4345: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0xe9;
    *(uint8_t*)0x7fff001fed4e = 0x30;
    *(uint8_t*)0x7fff001fed4d = 0xb;
    *(uint8_t*)0x7fff001fed4c = 0x14;
    *(uint8_t*)0x7fff001fed4b = 0x15;
    *(uint8_t*)0x7fff001fed4a = 0x11;
    *(uint8_t*)0x7fff001fed49 = 0xe4;
    *(uint64_t*)0x7fff001fed48 = v19070;

    // 0x1421d435d: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d4364: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v19224;

    // 0x1421d436f: mov dword ptr [rbp - 0xe0], esi
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x1421d43b6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d43bd: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19330;

    // 0x1421d43cc: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x1421d43d5: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xfd;
    *(uint64_t*)0x7fff001fee20 = v18987;

    // 0x1421d43eb: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x5496ab58f0717ef1;

    // 0x1421d4402: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x5496ab58f0717ef2;

    // 0x1421d4419: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v19413;

    // 0x1421d4443: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x9e;
    *(uint8_t*)0x7fff001fed36 = 0x51;
    *(uint8_t*)0x7fff001fed35 = 0xaf;
    *(uint8_t*)0x7fff001fed34 = 0xdb;
    *(uint8_t*)0x7fff001fed33 = 0xf5;
    *(uint8_t*)0x7fff001fed32 = 0xac;
    *(uint8_t*)0x7fff001fed31 = 0xb4;
    *(uint64_t*)0x7fff001fed30 = v19486;

    // 0x1421d444e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x78;
    *(uint8_t*)0x7fff001fed1e = 0xdb;
    *(uint8_t*)0x7fff001fed1d = 0x5c;
    *(uint8_t*)0x7fff001fed1c = 0x2c;
    *(uint8_t*)0x7fff001fed1b = 0x52;
    *(uint8_t*)0x7fff001fed1a = 0x89;
    *(uint8_t*)0x7fff001fed19 = 0xf9;
    *(uint64_t*)0x7fff001fed18 = v19505;

    // 0x1421d445a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t830;
    *(uint8_t*)0x7fff001fedae = t831;
    *(uint8_t*)0x7fff001fedad = t832;
    *(uint8_t*)0x7fff001fedac = t833;
    *(uint8_t*)0x7fff001fedab = t834;
    *(uint8_t*)0x7fff001fedaa = t835;
    *(uint8_t*)0x7fff001feda9 = t836;
    *(uint64_t*)0x7fff001feda8 = v19518;

    // 0x1421d4466: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t837;
    *(uint8_t*)0x7fff001fed3e = t838;
    *(uint8_t*)0x7fff001fed3d = t839;
    *(uint8_t*)0x7fff001fed3c = t840;
    *(uint8_t*)0x7fff001fed3b = t841;
    *(uint8_t*)0x7fff001fed3a = t842;
    *(uint8_t*)0x7fff001fed39 = t843;
    *(uint64_t*)0x7fff001fed38 = v19531;

    // 0x1421d4472: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t844;
    *(uint8_t*)0x7fff001fecce = t845;
    *(uint8_t*)0x7fff001feccd = t846;
    *(uint8_t*)0x7fff001feccc = t847;
    *(uint8_t*)0x7fff001feccb = t848;
    *(uint8_t*)0x7fff001fecca = t849;
    *(uint8_t*)0x7fff001fecc9 = t850;
    *(uint64_t*)0x7fff001fecc8 = v19544;

    // 0x1421d4481: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v19557;

    // 0x1421d4490: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t851;
    *(uint8_t*)0x7fff001fecb6 = t852;
    *(uint8_t*)0x7fff001fecb5 = t853;
    *(uint8_t*)0x7fff001fecb4 = t854;
    *(uint8_t*)0x7fff001fecb3 = t855;
    *(uint8_t*)0x7fff001fecb2 = t856;
    *(uint8_t*)0x7fff001fecb1 = t857;
    *(uint64_t*)0x7fff001fecb0 = v19570;

    // 0x1421d449f: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t858;
    *(uint8_t*)0x7fff001fecae = t859;
    *(uint8_t*)0x7fff001fecad = t860;
    *(uint8_t*)0x7fff001fecac = t861;
    *(uint8_t*)0x7fff001fecab = t862;
    *(uint8_t*)0x7fff001fecaa = t863;
    *(uint8_t*)0x7fff001feca9 = t864;
    *(uint64_t*)0x7fff001feca8 = v19583;

    // 0x1421d44ae: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t865;
    *(uint8_t*)0x7fff001fedde = t866;
    *(uint8_t*)0x7fff001feddd = t867;
    *(uint8_t*)0x7fff001feddc = t868;
    *(uint8_t*)0x7fff001feddb = t869;
    *(uint8_t*)0x7fff001fedda = t870;
    *(uint8_t*)0x7fff001fedd9 = t871;
    *(uint64_t*)0x7fff001fedd8 = v19596;

    // 0x1421d44ba: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19609;

    // 0x1421d44c9: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t872;
    *(uint8_t*)0x7fff001feca6 = t873;
    *(uint8_t*)0x7fff001feca5 = t874;
    *(uint8_t*)0x7fff001feca4 = t875;
    *(uint8_t*)0x7fff001feca3 = t876;
    *(uint8_t*)0x7fff001feca2 = t877;
    *(uint8_t*)0x7fff001feca1 = t878;
    *(uint64_t*)0x7fff001feca0 = v19622;

    // 0x1421d44d8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t879;
    *(uint8_t*)0x7fff001fedb6 = t880;
    *(uint8_t*)0x7fff001fedb5 = t881;
    *(uint8_t*)0x7fff001fedb4 = t882;
    *(uint8_t*)0x7fff001fedb3 = t883;
    *(uint8_t*)0x7fff001fedb2 = t884;
    *(uint8_t*)0x7fff001fedb1 = t885;
    *(uint64_t*)0x7fff001fedb0 = v19635;

    // 0x1421d44e4: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t886;
    *(uint8_t*)0x7fff001fed06 = t887;
    *(uint8_t*)0x7fff001fed05 = t888;
    *(uint8_t*)0x7fff001fed04 = t889;
    *(uint8_t*)0x7fff001fed03 = t890;
    *(uint8_t*)0x7fff001fed02 = t891;
    *(uint8_t*)0x7fff001fed01 = t892;
    *(uint64_t*)0x7fff001fed00 = v19648;

    // 0x1421d44eb: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v18847;

    // 0x1421d4504: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed87 = t844;
    *(uint8_t*)0x7fff001fed86 = t845;
    *(uint8_t*)0x7fff001fed85 = t846;
    *(uint8_t*)0x7fff001fed84 = t847;
    *(uint8_t*)0x7fff001fed83 = t848;
    *(uint8_t*)0x7fff001fed82 = t849;
    *(uint8_t*)0x7fff001fed81 = t850;
    *(uint64_t*)0x7fff001fed80 = v19544;

    // 0x1421d4547: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fed87 = t879;
    *(uint8_t*)0x7fff001fed86 = t880;
    *(uint8_t*)0x7fff001fed85 = t881;
    *(uint8_t*)0x7fff001fed84 = t882;
    *(uint8_t*)0x7fff001fed83 = t883;
    *(uint8_t*)0x7fff001fed82 = t884;
    *(uint8_t*)0x7fff001fed81 = t885;
    *(uint64_t*)0x7fff001fed80 = v19635;

    // 0x1421d457f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xc7;
    *(uint8_t*)0x7fff001fed5e = 0xbb;
    *(uint8_t*)0x7fff001fed5d = 0xa3;
    *(uint8_t*)0x7fff001fed5c = 0xd9;
    *(uint8_t*)0x7fff001fed5b = 0x2d;
    *(uint8_t*)0x7fff001fed5a = 0x49;
    *(uint8_t*)0x7fff001fed59 = 0xd5;
    *(uint64_t*)0x7fff001fed58 = v19799;

    // 0x1421d459d: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19354;

    // 0x1421d45c1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v18884;

    // 0x1421d45cf: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19470;

    // 0x1421d45f4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x2;
    *(uint64_t*)0x7fff001fede8 = v19945;

    // 0x1421d462a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x16;
    *(uint8_t*)0x7fff001fedce = 0x23;
    *(uint8_t*)0x7fff001fedcd = 0x56;
    *(uint8_t*)0x7fff001fedcc = 0x94;
    *(uint8_t*)0x7fff001fedcb = 0x81;
    *(uint8_t*)0x7fff001fedca = 0xbe;
    *(uint8_t*)0x7fff001fedc9 = 0x9d;
    *(uint64_t*)0x7fff001fedc8 = v20008;

    // 0x1421d4691: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x31;
    *(uint8_t*)0x7fff001fedb9 = 0x19;
    *(uint64_t*)0x7fff001fedb8 = v19939;

    // 0x1421d46ba: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x5d;
    *(uint8_t*)0x7fff001fedc6 = 0xba;
    *(uint8_t*)0x7fff001fedc5 = 0x89;
    *(uint8_t*)0x7fff001fedc4 = 0xb8;
    *(uint8_t*)0x7fff001fedc3 = 0xd3;
    *(uint8_t*)0x7fff001fedc2 = 0x11;
    *(uint8_t*)0x7fff001fedc1 = 0x77;
    *(uint64_t*)0x7fff001fedc0 = v20113;

    // 0x1421d46cf: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = t893;
    *(uint8_t*)0x7fff001fecde = t894;
    *(uint8_t*)0x7fff001fecdd = t895;
    *(uint8_t*)0x7fff001fecdc = t896;
    *(uint8_t*)0x7fff001fecdb = t897;
    *(uint8_t*)0x7fff001fecda = t898;
    *(uint8_t*)0x7fff001fecd9 = t899;
    *(uint64_t*)0x7fff001fecd8 = v20215;

    // 0x1421d46e4: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t900;
    *(uint8_t*)0x7fff001fecd6 = t901;
    *(uint8_t*)0x7fff001fecd5 = t902;
    *(uint8_t*)0x7fff001fecd4 = t903;
    *(uint8_t*)0x7fff001fecd3 = t904;
    *(uint8_t*)0x7fff001fecd2 = t905;
    *(uint8_t*)0x7fff001fecd1 = t906;
    *(uint64_t*)0x7fff001fecd0 = v20235;

    // 0x1421d46ee: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t907;
    *(uint8_t*)0x7fff001fecbe = t908;
    *(uint8_t*)0x7fff001fecbd = t909;
    *(uint8_t*)0x7fff001fecbc = t910;
    *(uint8_t*)0x7fff001fecbb = t911;
    *(uint8_t*)0x7fff001fecba = t912;
    *(uint8_t*)0x7fff001fecb9 = t913;
    *(uint64_t*)0x7fff001fecb8 = v20250;

    // 0x1421d471e: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0xae;
    *(uint8_t*)0x7fff001fee16 = 0xeb;
    *(uint8_t*)0x7fff001fee15 = 0x29;
    *(uint8_t*)0x7fff001fee14 = 0x20;
    *(uint8_t*)0x7fff001fee13 = 0xde;
    *(uint8_t*)0x7fff001fee12 = 0x90;
    *(uint8_t*)0x7fff001fee11 = 0x19;
    *(uint64_t*)0x7fff001fee10 = v19817;

    // 0x1421d4732: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v20327;

    // 0x1421d4781: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf72ff46f71ad0ad;

    // 0x1421d4784: mov edi, dword ptr [r10 + r9]
    *(bytes<0>*)<sym> = t914;

    // 0x1421d4795: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v20444;

    // 0x1421d479f: shr r8d, 0x11
    *(bytes<0>*)<sym> = t915;

    // 0x1421d47a8: lea ebx, [rdi + rcx]
    *(bytes<0>*)<sym> = t916;

    // 0x1421d47b1: and ebx, r9d
    *(bytes<0>*)<sym> = t917;

    // 0x1421d47b4: cmp ebx, ecx
    *(bytes<0>*)<sym> = t918;

    // 0x1421d47bb: dec r8d
    *(bytes<0>*)<sym> = t919;

    // 0x1421d47be: shr r8d, 0xe
    *(bytes<0>*)<sym> = t920;

    // 0x1421d47c2: and r8d, 1
    *(bytes<0>*)<sym> = t921;

    // 0x1421d47c8: shr ebx, 0x1f
    *(bytes<0>*)<sym> = t922;

    // 0x1421d484c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t923;
    *(uint8_t*)0x7fff001fed16 = t924;
    *(uint8_t*)0x7fff001fed15 = t925;
    *(uint8_t*)0x7fff001fed14 = t926;
    *(uint8_t*)0x7fff001fed13 = t883;
    *(uint8_t*)0x7fff001fed12 = t884;
    *(uint8_t*)0x7fff001fed11 = t885;
    *(uint64_t*)0x7fff001fed10 = v20438;

    // 0x1421d48ed: movzx ecx, r8b
    *(bytes<0>*)<sym> = t927;
    *(bytes<0>*)<sym> = t928;

    // 0x1421d48f1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t929;
    *(uint8_t*)0x7fff001feda6 = t930;
    *(uint8_t*)0x7fff001feda5 = t931;
    *(uint8_t*)0x7fff001feda4 = t932;
    *(uint8_t*)0x7fff001feda3 = t933;
    *(uint8_t*)0x7fff001feda2 = t934;
    *(uint8_t*)0x7fff001feda1 = t935;
    *(uint64_t*)0x7fff001feda0 = v20895;

    // 0x1421d4909: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t936;
    *(uint8_t*)0x7fff001fedd6 = t937;
    *(uint8_t*)0x7fff001fedd5 = t938;
    *(uint8_t*)0x7fff001fedd4 = t939;
    *(uint8_t*)0x7fff001fedd3 = t933;
    *(uint8_t*)0x7fff001fedd2 = t934;
    *(uint8_t*)0x7fff001fedd1 = t935;
    *(uint64_t*)0x7fff001fedd0 = v20910;

    // 0x1421d4955: mov r15d, dword ptr [r8 + rdx]
    *(bytes<0>*)<sym> = t914;

    // 0x1421d499a: and edx, esi
    *(bytes<0>*)<sym> = t940;

    // 0x1421d499f: shr ebx, 0x15
    *(bytes<0>*)<sym> = t941;

    // 0x1421d49ac: imul ebx, esi
    *(bytes<0>*)<sym> = t942;

    // 0x1421d49af: imul esi, edx, 0xea7fc4f3
    *(bytes<0>*)<sym> = t943;

    // 0x1421d49b5: add esi, ebx
    *(bytes<0>*)<sym> = t944;

    // 0x1421d49bf: and edx, r9d
    *(bytes<0>*)<sym> = t945;

    // 0x1421d49c8: lea ebx, [rsi + r8]
    *(bytes<0>*)<sym> = t946;

    // 0x1421d49cc: and ebx, r9d
    *(bytes<0>*)<sym> = t947;

    // 0x1421d49cf: shr esi, 0x11
    *(bytes<0>*)<sym> = t948;

    // 0x1421d49d2: cmp ebx, edx
    *(bytes<0>*)<sym> = t949;

    // 0x1421d49d8: shl esi, 0x11
    *(bytes<0>*)<sym> = t950;

    // 0x1421d49db: or esi, ebx
    *(bytes<0>*)<sym> = t951;

    // 0x1421d49e2: add esi, edx
    *(bytes<0>*)<sym> = t952;

    // 0x1421d49ec: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t953;
    *(uint8_t*)0x7fff001fecc6 = t954;
    *(uint8_t*)0x7fff001fecc5 = t955;
    *(uint8_t*)0x7fff001fecc4 = t956;
    *(uint8_t*)0x7fff001fecc3 = t957;
    *(uint8_t*)0x7fff001fecc2 = t958;
    *(uint8_t*)0x7fff001fecc1 = t959;
    *(uint64_t*)0x7fff001fecc0 = v21201;

    // 0x1421d49f3: and edx, r8d
    *(bytes<0>*)<sym> = t960;

    // 0x1421d49f6: add edx, edx
    *(bytes<0>*)<sym> = t961;

    // 0x1421d4a0a: cmp r8, r9
    *(bytes<0>*)<sym> = t962;

    // 0x1421d4a10: cmp r8, r12
    *(bytes<0>*)<sym> = t963;

    // 0x1421d4a13: sbb edx, 0
    *(bytes<0>*)<sym> = t964;

    // 0x1421d4a46: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t965;
    *(uint8_t*)0x7fff001fee1e = t966;
    *(uint8_t*)0x7fff001fee1d = t967;
    *(uint8_t*)0x7fff001fee1c = t968;
    *(uint8_t*)0x7fff001fee1b = t933;
    *(uint8_t*)0x7fff001fee1a = t934;
    *(uint8_t*)0x7fff001fee19 = t935;
    *(uint64_t*)0x7fff001fee18 = v21338;

    // 0x1421d4a62: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t969;
    *(uint8_t*)0x7fff001fee2e = t970;
    *(uint8_t*)0x7fff001fee2d = t971;
    *(uint8_t*)0x7fff001fee2c = t972;
    *(uint8_t*)0x7fff001fee2b = t973;
    *(uint8_t*)0x7fff001fee2a = t974;
    *(uint8_t*)0x7fff001fee29 = t975;
    *(uint64_t*)0x7fff001fee28 = v21390;

    // 0x1421d4a6e: and edi, eax
    *(bytes<0>*)<sym> = t976;

    // 0x1421d4a73: shr eax, 0x1f
    *(bytes<0>*)<sym> = t977;

    // 0x1421d4a76: lea esi, [rax + 6]
    *(bytes<0>*)<sym> = t978;

    // 0x1421d4a7b: cmp al, 7
    *(bytes<0>*)<sym> = t979;

    // 0x1421d4a81: cmp sil, 6
    *(bytes<0>*)<sym> = t980;

    // 0x1421d4a85: mov r9d, r8d
    *(bytes<0>*)<sym> = t981;

    // 0x1421d4a8c: cmp sil, al
    *(bytes<0>*)<sym> = t982;

    // 0x1421d4a8f: mov eax, r9d
    *(bytes<0>*)<sym> = t983;

    // 0x1421d4a97: mov ecx, eax
    *(bytes<0>*)<sym> = t984;

    // 0x1421d4a9e: mov ebx, ecx
    *(bytes<0>*)<sym> = t985;

    // 0x1421d4aa9: cmp r9b, 7
    *(bytes<0>*)<sym> = t986;

    // 0x1421d4ab4: cmp al, 3
    *(bytes<0>*)<sym> = t987;

    // 0x1421d4abe: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = 0xae;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0x29;
    *(uint8_t*)0x7fff001fee0c = 0x20;
    *(uint8_t*)0x7fff001fee0b = 0xde;
    *(uint8_t*)0x7fff001fee0a = 0x90;
    *(uint8_t*)0x7fff001fee09 = 0x19;
    *(uint64_t*)0x7fff001fee08 = v21561;

    // 0x1421d4ac5: lea r14d, [rdx + r13]
    *(bytes<0>*)<sym> = t988;

    // 0x1421d4ad3: cmp r8b, 4
    *(bytes<0>*)<sym> = t989;

    // 0x1421d4ade: cmp bl, al
    *(bytes<0>*)<sym> = t990;

    // 0x1421d4af6: shr eax, cl
    *(bytes<0>*)<sym> = t991;

    // 0x1421d4afa: and edx, r15d
    *(bytes<0>*)<sym> = t992;

    // 0x1421d4afd: lea ecx, [rax + r15]
    *(bytes<0>*)<sym> = t993;

    // 0x1421d4b03: sub ecx, edx
    *(bytes<0>*)<sym> = t994;

    // 0x1421d4b05: sub ecx, edx
    *(bytes<0>*)<sym> = t995;

    // 0x1421d4b0c: and esi, ebx
    *(bytes<0>*)<sym> = t996;

    // 0x1421d4b0e: shr r15d, 0x11
    *(bytes<0>*)<sym> = t997;

    // 0x1421d4b12: shr eax, 0x11
    *(bytes<0>*)<sym> = t998;

    // 0x1421d4b15: shr edx, 0x10
    *(bytes<0>*)<sym> = t999;

    // 0x1421d4b18: and ecx, ebx
    *(bytes<0>*)<sym> = t1000;

    // 0x1421d4b20: cmp esi, ecx
    *(bytes<0>*)<sym> = t1001;

    // 0x1421d4b26: cmp esi, edi
    *(bytes<0>*)<sym> = t1002;

    // 0x1421d4b2c: sub eax, edx
    *(bytes<0>*)<sym> = t1003;

    // 0x1421d4b2e: shl eax, 0x11
    *(bytes<0>*)<sym> = t1004;

    // 0x1421d4b31: or ecx, eax
    *(bytes<0>*)<sym> = t1005;

    // 0x1421d4b33: shr eax, 0x15
    *(bytes<0>*)<sym> = t1006;

    // 0x1421d4b49: and ecx, eax
    *(bytes<0>*)<sym> = t1007;

    // 0x1421d4b62: lea eax, [rsi + r15]
    *(bytes<0>*)<sym> = t1008;

    // 0x1421d4b68: shl ecx, 0xd
    *(bytes<0>*)<sym> = t1009;

    // 0x1421d4b6d: and edx, eax
    *(bytes<0>*)<sym> = t1010;

    // 0x1421d4b6f: add edx, edx
    *(bytes<0>*)<sym> = t1011;

    // 0x1421d4b71: mov r10d, esi
    *(bytes<0>*)<sym> = t1012;

    // 0x1421d4b74: sub r10d, edx
    *(bytes<0>*)<sym> = t1013;

    // 0x1421d4b7e: and edi, ebx
    *(bytes<0>*)<sym> = t1014;

    // 0x1421d4b83: shr eax, 3
    *(bytes<0>*)<sym> = t1015;

    // 0x1421d4b86: and eax, 0x1fe0
    *(bytes<0>*)<sym> = t1016;

    // 0x1421d4b8b: shr edi, 3
    *(bytes<0>*)<sym> = t1017;

    // 0x1421d4b8e: or edi, eax
    *(bytes<0>*)<sym> = t1018;

    // 0x1421d4b90: and r9d, r8d
    *(bytes<0>*)<sym> = t1019;

    // 0x1421d4b96: shr r8d, 0x10
    *(bytes<0>*)<sym> = t1020;

    // 0x1421d4ba1: cmp r9d, r15d
    *(bytes<0>*)<sym> = t1021;

    // 0x1421d4bae: lea r14d, [rdx + r9]
    *(bytes<0>*)<sym> = t1022;

    // 0x1421d4bb2: shl r14d, 0xe
    *(bytes<0>*)<sym> = t1023;

    // 0x1421d4bb9: shl eax, 0xd
    *(bytes<0>*)<sym> = t1024;

    // 0x1421d4bbc: or eax, r14d
    *(bytes<0>*)<sym> = t1025;

    // 0x1421d4bbf: or eax, edi
    *(bytes<0>*)<sym> = t1026;

    // 0x1421d4bc3: shl edi, 0x10
    *(bytes<0>*)<sym> = t1027;

    // 0x1421d4bcc: and ecx, r13d
    *(bytes<0>*)<sym> = t1028;

    // 0x1421d4bcf: or ecx, edi
    *(bytes<0>*)<sym> = t1029;

    // 0x1421d4bd1: lea r8d, [r8 + rdx*2]
    *(bytes<0>*)<sym> = t1030;

    // 0x1421d4bd5: add r8d, 0xce8e
    *(bytes<0>*)<sym> = t1031;

    // 0x1421d4bdc: and r8d, eax
    *(bytes<0>*)<sym> = t1032;

    // 0x1421d4bdf: and eax, r13d
    *(bytes<0>*)<sym> = t1033;

    // 0x1421d4be2: add r10d, ecx
    *(bytes<0>*)<sym> = t1034;

    // 0x1421d4be5: add esi, ecx
    *(bytes<0>*)<sym> = t1035;

    // 0x1421d4be7: add esi, 0x1ec7
    *(bytes<0>*)<sym> = t1036;

    // 0x1421d4bed: and ecx, 0x1e000
    *(bytes<0>*)<sym> = t1037;

    // 0x1421d4bf3: shr eax, 1
    *(bytes<0>*)<sym> = t1038;

    // 0x1421d4bfb: and esi, r14d
    *(bytes<0>*)<sym> = t1039;

    // 0x1421d4bfe: add r15d, r10d
    *(bytes<0>*)<sym> = t1040;

    // 0x1421d4c04: and edi, r14d
    *(bytes<0>*)<sym> = t1041;

    // 0x1421d4c07: cmp esi, edi
    *(bytes<0>*)<sym> = t1042;

    // 0x1421d4c0e: cmp esi, ecx
    *(bytes<0>*)<sym> = t1043;

    // 0x1421d4c13: sub eax, r8d
    *(bytes<0>*)<sym> = t1044;

    // 0x1421d4c18: add ecx, r9d
    *(bytes<0>*)<sym> = t1045;

    // 0x1421d4c1b: and ecx, 0x7fff
    *(bytes<0>*)<sym> = t1046;

    // 0x1421d4c21: and r15d, ecx
    *(bytes<0>*)<sym> = t1047;

    // 0x1421d4c24: lea esi, [rcx + r10]
    *(bytes<0>*)<sym> = t1048;

    // 0x1421d4c28: add esi, 0x1ec7
    *(bytes<0>*)<sym> = t1049;

    // 0x1421d4c2e: add r15d, r15d
    *(bytes<0>*)<sym> = t1050;

    // 0x1421d4c33: sub edx, r15d
    *(bytes<0>*)<sym> = t1051;

    // 0x1421d4c39: and r8d, ebx
    *(bytes<0>*)<sym> = t1052;

    // 0x1421d4c3c: shl r8d, 5
    *(bytes<0>*)<sym> = t1053;

    // 0x1421d4c42: shl ecx, 5
    *(bytes<0>*)<sym> = t1054;

    // 0x1421d4c45: and ecx, 0xffffe000
    *(bytes<0>*)<sym> = t1055;

    // 0x1421d4c4b: or ecx, r8d
    *(bytes<0>*)<sym> = t1056;

    // 0x1421d4c51: and r15d, r14d
    *(bytes<0>*)<sym> = t1057;

    // 0x1421d4c57: and r8d, edx
    *(bytes<0>*)<sym> = t1058;

    // 0x1421d4c5a: add r8d, r8d
    *(bytes<0>*)<sym> = t1059;

    // 0x1421d4c60: shr r10d, 0x10
    *(bytes<0>*)<sym> = t1060;

    // 0x1421d4c64: and esi, r14d
    *(bytes<0>*)<sym> = t1061;

    // 0x1421d4c67: cmp esi, edi
    *(bytes<0>*)<sym> = t1062;

    // 0x1421d4c77: mov qword ptr [rdi + r11], r12
    *(uint8_t*)0x7fff001fed87 = t1063;
    *(uint8_t*)0x7fff001fed86 = t1064;
    *(uint8_t*)0x7fff001fed85 = t1065;
    *(uint8_t*)0x7fff001fed84 = t1066;
    *(uint8_t*)0x7fff001fed83 = t1067;
    *(uint8_t*)0x7fff001fed82 = t1068;
    *(uint8_t*)0x7fff001fed81 = t1069;
    *(uint64_t*)0x7fff001fed80 = v21305;

    // 0x1421d4c7b: cmp esi, r15d
    *(bytes<0>*)<sym> = t1070;

    // 0x1421d4c82: lea r10d, [r10 + rax*2]
    *(bytes<0>*)<sym> = t1071;

    // 0x1421d4c86: add r10d, 0xce8e
    *(bytes<0>*)<sym> = t1072;

    // 0x1421d4c8d: and ebx, r10d
    *(bytes<0>*)<sym> = t1073;

    // 0x1421d4c95: add r9d, eax
    *(bytes<0>*)<sym> = t1074;

    // 0x1421d4c9b: and edi, 0xffffff80
    *(bytes<0>*)<sym> = t1075;

    // 0x1421d4c9e: shl edi, 6
    *(bytes<0>*)<sym> = t1076;

    // 0x1421d4ca1: or edi, ebx
    *(bytes<0>*)<sym> = t1077;

    // 0x1421d4ca5: and eax, r13d
    *(bytes<0>*)<sym> = t1078;

    // 0x1421d4ca8: and ecx, r13d
    *(bytes<0>*)<sym> = t1079;

    // 0x1421d4cab: shl ebx, 0x10
    *(bytes<0>*)<sym> = t1080;

    // 0x1421d4cae: or ecx, ebx
    *(bytes<0>*)<sym> = t1081;

    // 0x1421d4cb0: add ecx, edx
    *(bytes<0>*)<sym> = t1082;

    // 0x1421d4cb4: sub edx, r8d
    *(bytes<0>*)<sym> = t1083;

    // 0x1421d4cb7: and edi, r10d
    *(bytes<0>*)<sym> = t1084;

    // 0x1421d4cba: and edx, r14d
    *(bytes<0>*)<sym> = t1085;

    // 0x1421d4cbd: shr eax, 1
    *(bytes<0>*)<sym> = t1086;

    // 0x1421d4cbf: and ecx, r14d
    *(bytes<0>*)<sym> = t1087;

    // 0x1421d4cc2: cmp ecx, edx
    *(bytes<0>*)<sym> = t1088;

    // 0x1421d4cc8: cmp ecx, r15d
    *(bytes<0>*)<sym> = t1089;

    // 0x1421d4ccf: sub eax, edi
    *(bytes<0>*)<sym> = t1090;

    // 0x1421d4cd3: shl ecx, 0x11
    *(bytes<0>*)<sym> = t1091;

    // 0x1421d4cd6: or ecx, edx
    *(bytes<0>*)<sym> = t1092;

    // 0x1421d4cdd: and ecx, edx
    *(bytes<0>*)<sym> = t1093;

    // 0x1421d4cdf: shr eax, 4
    *(bytes<0>*)<sym> = t1094;

    // 0x1421d4ce2: imul eax, eax, 0x17a00000
    *(bytes<0>*)<sym> = t1095;

    // 0x1421d4ce8: imul ecx, ecx, 0xc25408bd
    *(bytes<0>*)<sym> = t1096;

    // 0x1421d4cee: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t1097;

    // 0x1421d4cf1: add eax, ecx
    *(bytes<0>*)<sym> = t1098;

    // 0x1421d4cf3: add eax, 0x2758
    *(bytes<0>*)<sym> = t1099;

    // 0x1421d4cff: and ecx, esi
    *(bytes<0>*)<sym> = t1100;

    // 0x1421d4d01: and eax, esi
    *(bytes<0>*)<sym> = t1101;

    // 0x1421d4d03: shr edx, 0x11
    *(bytes<0>*)<sym> = t1102;

    // 0x1421d4d06: cmp eax, ecx
    *(bytes<0>*)<sym> = t1103;

    // 0x1421d4d0c: shl edx, 0x11
    *(bytes<0>*)<sym> = t1104;

    // 0x1421d4d0f: lea edi, [rdx + rax]
    *(bytes<0>*)<sym> = t1105;

    // 0x1421d4d12: add edi, 0xbe340000
    *(bytes<0>*)<sym> = t1106;

    // 0x1421d4d38: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22724;

    // 0x1421d4d3f: cmp rax, r9
    *(bytes<0>*)<sym> = t1107;

    // 0x1421d4d42: adc r8d, 0
    *(bytes<0>*)<sym> = t1108;

    // 0x1421d4d52: lea ecx, [r9 + 3]
    *(bytes<0>*)<sym> = t1109;

    // 0x1421d4d85: mov r10d, ecx
    *(bytes<0>*)<sym> = t1110;

    // 0x1421d4d9d: cmp r9b, dl
    *(bytes<0>*)<sym> = t1111;

    // 0x1421d4da4: cmp dl, r10b
    *(bytes<0>*)<sym> = t1112;

    // 0x1421d4dc3: mov dword ptr [r13 + rdx], edi
    *(uint8_t*)0x7fff001fed83 = t1113;
    *(uint8_t*)0x7fff001fed82 = t1114;
    *(uint8_t*)0x7fff001fed81 = t1115;
    *(uint32_t*)0x7fff001fed80 = v22700;

    // 0x1421d4dc8: shr edi, cl
    *(bytes<0>*)<sym> = t1116;

    // 0x1421d4dd1: lea r9d, [rdi + 2]
    *(bytes<0>*)<sym> = t1117;

    // 0x1421d4dec: shr ecx, 3
    *(bytes<0>*)<sym> = t1118;

    // 0x1421d4df6: cmp r10b, r11b
    *(bytes<0>*)<sym> = t1119;

    // 0x1421d4dfc: mov r11d, ecx
    *(bytes<0>*)<sym> = t1120;

    // 0x1421d4e03: cmp r10b, r9b
    *(bytes<0>*)<sym> = t1121;

    // 0x1421d4e09: mov r10d, ecx
    *(bytes<0>*)<sym> = t1122;

    // 0x1421d4e1a: cmp r11b, r14b
    *(bytes<0>*)<sym> = t1123;

    // 0x1421d4e24: cmp r11b, r10b
    *(bytes<0>*)<sym> = t1124;

    // 0x1421d4e3d: mov eax, ecx
    *(bytes<0>*)<sym> = t1125;

    // 0x1421d4e43: lea esi, [rcx + 2]
    *(bytes<0>*)<sym> = t1126;

    // 0x1421d4e53: mov r8d, ecx
    *(bytes<0>*)<sym> = t1125;

    // 0x1421d4e5a: cmp dil, 2
    *(bytes<0>*)<sym> = t1127;

    // 0x1421d4e65: mov r10d, r8d
    *(bytes<0>*)<sym> = t1128;

    // 0x1421d4e6c: cmp dil, sil
    *(bytes<0>*)<sym> = t1129;

    // 0x1421d4e6f: mov eax, r8d
    *(bytes<0>*)<sym> = t1128;

    // 0x1421d4e74: mov edi, eax
    *(bytes<0>*)<sym> = t1130;

    // 0x1421d4e83: cmp bl, r10b
    *(bytes<0>*)<sym> = t1131;

    // 0x1421d4e91: cmp r8b, 4
    *(bytes<0>*)<sym> = t1132;

    // 0x1421d4ea0: cmp r10b, dil
    *(bytes<0>*)<sym> = t1133;

    // 0x1421d4f38: cmp r11, r14
    *(bytes<0>*)<sym> = v23479;

    // 0x1421d4ffe: cmp rcx, r14
    *(bytes<0>*)<sym> = v23703;

    // 0x1421d5001: adc edi, r8d
    *(bytes<0>*)<sym> = t1134;

    // 0x1421d506a: cmp edx, esi
    *(bytes<0>*)<sym> = 0xe99c;

    // 0x1421d50a4: cmp esi, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1421d50b2: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x76;
    *(uint8_t*)0x7fff001fed72 = 0x64;
    *(uint8_t*)0x7fff001fed71 = 0x86;
    *(uint64_t*)0x7fff001fed70 = v23979;

    // 0x1421d50c2: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x24;
    *(uint8_t*)0x7fff001fede2 = 0x43;
    *(uint8_t*)0x7fff001fede1 = 0x2c;
    *(uint64_t*)0x7fff001fede0 = v23939;

    // 0x1421d50de: and edi, r8d
    *(bytes<0>*)<sym> = t1135;

    // 0x1421d50e1: lea esi, [r15 + r8]
    *(bytes<0>*)<sym> = t1136;

    // 0x1421d50e8: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t1137;
    *(uint8_t*)0x7fff001fed56 = t1138;
    *(uint8_t*)0x7fff001fed55 = t1139;
    *(uint8_t*)0x7fff001fed54 = t1140;
    *(uint8_t*)0x7fff001fed53 = t1141;
    *(uint8_t*)0x7fff001fed52 = t1142;
    *(uint8_t*)0x7fff001fed51 = t1143;
    *(uint64_t*)0x7fff001fed50 = v24026;

    // 0x1421d50f2: sub esi, edi
    *(bytes<0>*)<sym> = t1144;

    // 0x1421d50f4: sub esi, edi
    *(bytes<0>*)<sym> = t1145;

    // 0x1421d50fe: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x76;
    *(uint8_t*)0x7fff001fecf2 = 0x64;
    *(uint8_t*)0x7fff001fecf1 = 0x86;
    *(uint64_t*)0x7fff001fecf0 = v23609;

    // 0x1421d5108: and r8d, ebx
    *(bytes<0>*)<sym> = t1146;

    // 0x1421d510b: and esi, ebx
    *(bytes<0>*)<sym> = t1147;

    // 0x1421d5114: mov ebx, r9d
    *(bytes<0>*)<sym> = t1148;

    // 0x1421d5117: shr ebx, 0x14
    *(bytes<0>*)<sym> = t1149;

    // 0x1421d511a: shr edi, 0x13
    *(bytes<0>*)<sym> = t1150;

    // 0x1421d511d: cmp r8d, esi
    *(bytes<0>*)<sym> = t1151;
```
