# Devirtualized pseudocode — chain bdll_1803c4663

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c4663` |
| seed | `0xeb866f65cdc8b4f3` |
| insns_emulated | `4000` |
| expected_insns | `4032` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180864278` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3645 |
| raw mem_writes | 2556 |
| stmts after lifting | 6201 |
| constant-only writes before fold | 3832 |
| constant-only writes after fold  | 3832 |
| byte-stores coalesced | 274 |
| stmts killed by DCE | 3035 |
| CSE duplicate RHS avoided | 28 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x44d8d683ba80006e
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fec58
   rip = 0x18086427b
```

## CSE common sub-expressions

```
    t1 = (v3192 * v3190)
    t2 = (v3194 + v3136)
    t3 = (v8224 ^ v8220)
    t4 = (v8226 * v8220)
    t5 = (v8237 >> 0x3c)
    t6 = (v8246 >> 0x20)
    t7 = (v8248 >> (zext<64>(extract<7:0>(v8239)) & 0x3f))
    t8 = (v8255 ^ v8233)
    t9 = (v8271 ^ v8269)
   t10 = (v8273 * v8269)
   t11 = (v8284 >> 0x3c)
   t12 = (v8293 >> 0x20)
   t13 = (v8295 >> (zext<64>(extract<7:0>(v8286)) & 0x3f))
   t14 = (v8262 * v8220)
   t15 = (v8302 ^ v8280)
   t16 = (v8313 * v8269)
   t17 = (v8320 ^ v8309)
   t18 = (v8333 ^ v8331)
   t19 = (v8335 * v8331)
   t20 = (v8346 >> 0x3c)
   t21 = (v8355 >> 0x20)
   t22 = (v8357 >> (zext<64>(extract<7:0>(v8348)) & 0x3f))
   t23 = (v8371 ^ v8324)
   t24 = (v8364 ^ v8342)
   t25 = (v8380 * v8331)
   t26 = (v8387 ^ v8309)
   t27 = (v8398 ^ v8391)
   t28 = (v8400 | v8373)
   t29 = (v8416 ^ v8414)
   t30 = (v8418 * v8414)
   t31 = (v8429 >> 0x3c)
   t32 = (v8438 >> 0x20)
   t33 = (v8440 >> (zext<64>(extract<7:0>(v8431)) & 0x3f))
   t34 = (v8447 ^ v8425)
   t35 = (v8454 * v8414)
   t36 = (v8461 ^ v8309)
   t37 = (v8472 ^ v8465)
   t38 = (v8474 | v8407)
   t39 = concat(0x0, ((v8503 == 1) ? 0x1 : 0x0))
   t40 = (v8518 - v8222)
   t41 = (v8222 ^ v8582)
   t42 = (v8584 * v8582)
   t43 = (v8595 >> 0x3c)
   t44 = (v8604 >> 0x20)
   t45 = (v8606 >> (zext<64>(extract<7:0>(v8597)) & 0x3f))
   t46 = (v8613 ^ v8591)
   t47 = (v8620 * v8582)
   t48 = (v8627 ^ v8309)
   t49 = (v7949 + v8631)
   t50 = (v8697 + v8689)
   t51 = zext<?>(v9251)
   t52 = zext<?>(v9259)
   t53 = zext<?>(v9268)
   t54 = zext<?>(v9273)
   t55 = (v9282 >> 0x1d)
   t56 = zext<?>(v9300)
   t57 = zext<?>(v9308)
   t58 = zext<?>(v9313)
   t59 = zext<?>(v9321)
   t60 = zext<?>(v9329)
   t61 = (v9337 >> 0x1e)
   t62 = zext<?>(v9355)
   t63 = zext<?>(v9358)
   t64 = concat(0x0, (((~(v9375) & ~(v9379)) == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, (((~(v9392) & ~(v9396)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v9400)
   t67 = zext<?>(v9411)
   t68 = zext<?>(v9420)
   t69 = (v9421 << 0x1e)
   t70 = (v9330 | v9431)
   t71 = (v9445 >> 0x3b)
   t72 = zext<?>(v9463)
   t73 = zext<?>(v9473)
   t74 = zext<?>(v9481)
   t75 = (v9249 >> 0x3c)
   t76 = concat(extract<63:8>(v9359), (((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v9513)
   t78 = concat(extract<63:8>(v9514), ((v9527 == 1) ? 0x1 : 0x0))
   t79 = concat(0x0, ((((~(v9375) & ~(v9379)) == 1) ? 0x1 : 0x0) & ((v9527 == 1) ? 0x1 : 0x0)))
   t80 = concat(0x0, (((((~(v9375) & ~(v9379)) == 1) ? 0x1 : 0x0) & ((v9527 == 1) ? 0x1 : 0x0)) | (((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0)))
   t81 = concat(extract<63:8>(v9514), (((~(v9547) & ~(v9551)) == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v9565)
   t83 = zext<?>(v9574)
   t84 = concat(0x896cb5182334cb, ((v9588 == 1) ? 0x1 : 0x0))
   t85 = concat(0x0, ((((~(v9392) & ~(v9396)) == 1) ? 0x1 : 0x0) & ((v9588 == 1) ? 0x1 : 0x0)))
   t86 = concat(0x0, (((((~(v9392) & ~(v9396)) == 1) ? 0x1 : 0x0) & ((v9588 == 1) ? 0x1 : 0x0)) | (((~(v9547) & ~(v9551)) == 1) ? 0x1 : 0x0)))
   t87 = concat(0x0, ((((((~(v9392) & ~(v9396)) == 1) ? 0x1 : 0x0) & ((v9588 == 1) ? 0x1 : 0x0)) | (((~(v9547) & ~(v9551)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9463)))
   t88 = concat(0x0, (0x1 + extract<7:0>(v9489)))
   t89 = concat(0x0, ((0x1 + extract<7:0>(v9489)) + (((((~(v9375) & ~(v9379)) == 1) ? 0x1 : 0x0) & ((v9527 == 1) ? 0x1 : 0x0)) | (((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0))))
   t90 = concat(0x0, (((0x1 + extract<7:0>(v9489)) + (((((~(v9375) & ~(v9379)) == 1) ? 0x1 : 0x0) & ((v9527 == 1) ? 0x1 : 0x0)) | (((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0))) - ((((((~(v9392) & ~(v9396)) == 1) ? 0x1 : 0x0) & ((v9588 == 1) ? 0x1 : 0x0)) | (((~(v9547) & ~(v9551)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9463))))
   t91 = zext<?>(v9639)
   t92 = (v9640 << 0x3c)
   t93 = (v9438 & v9649)
   t94 = (v9651 | v9642)
   t95 = (v9667 * v9665)
   t96 = (v9693 * v9691)
   t97 = (v9695 + v9699)
   t98 = (v9699 * v9665)
   t99 = (v9703 + v9695)
  t100 = (v9707 - v9742)
  t101 = (v9766 * v9658)
  t102 = (v9669 + v9758)
  t103 = (v9701 - v9758)
  t104 = (v9773 - v9758)
  t105 = (v9929 * v9931)
  t106 = (v9931 * v9937)
  t107 = concat(extract<63:8>(v9855), 0x0)
  t108 = (v10206 + v10210)
  t109 = (v10246 * v10253)
  t110 = (v10253 & 0xffffffffffffff00)
  t111 = (v10313 | v10306)
  t112 = (v10322 * v10315)
  t113 = (v10238 + v10338)
  t114 = (v10324 + v10210)
  t115 = (v10358 - v10338)
  t116 = (v10388 - v10338)
  t117 = (v10210 + v10195)
  t118 = (v10444 - v10338)
  t119 = (v10259 - v10468)
  t120 = -(v11372)
  t121 = (v11563 * v11565)
  t122 = (v11584 * v11578)
  t123 = (v11591 + v11567)
  t124 = (v11578 * v11561)
  t125 = (v11603 + v3198)
  t126 = (v11675 - v11677)
  t127 = (v11712 - v11710)
  t128 = (v11814 - v11812)
  t129 = (v12195 + v8631)
  t130 = (v15224 - v15226)
  t131 = (v15242 - v15226)
  t132 = concat(extract<63:8>(v15260), 0x0)
  t133 = concat(extract<63:8>(v15270), 0x1)
  t134 = (v16115 * v13204)
  t135 = zext<?>(v16132)
  t136 = (v16107 * v16153)
  t137 = (v16166 - v16160)
  t138 = (v16160 + v12798)
  t139 = (v16236 * v16164)
  t140 = (v16276 - v16249)
  t141 = (v16292 + v16249)
  t142 = (v16300 + v16308)
  t143 = (v16878 * v16885)
  t144 = (v16893 - v16887)
  t145 = (v16909 + v16887)
  t146 = (v16917 + v16927)
  t147 = (v17333 * v17324)
  t148 = (v17339 - v17335)
  t149 = (v17355 + v17335)
  t150 = (v17363 + v17371)
  t151 = (v17759 | v17324)
  t152 = (v17761 | v17770)
  t153 = (v17408 * v17777)
  t154 = (v17819 - v17815)
  t155 = (v17835 + v17827)
  t156 = (v17845 + v17815)
  t157 = (v17853 + v17863)
  t158 = (v17911 * v17777)
  t159 = (v17919 - v17913)
  t160 = (v17935 + v17913)
  t161 = (v17943 + v17951)
  t162 = (v17988 * v17777)
  t163 = (v18000 - v17996)
  t164 = (v18016 + v17996)
  t165 = (v18024 + v18032)
  t166 = (v18098 ^ v18094)
  t167 = (v18100 * v18094)
  t168 = (v18111 >> 0x3c)
  t169 = (v18120 >> 0x20)
  t170 = (v18122 >> (zext<64>(extract<7:0>(v18113)) & 0x3f))
  t171 = (v18138 ^ v18136)
  t172 = (v18142 * v18136)
  t173 = (v18153 >> 0x3c)
  t174 = (v18162 >> 0x20)
  t175 = (v18164 >> (zext<64>(extract<7:0>(v18155)) & 0x3f))
  t176 = (v18129 ^ v18107)
  t177 = (v18178 * v18094)
  t178 = (v18171 ^ v18149)
  t179 = (v18189 * v18136)
  t180 = (v18202 ^ v18200)
  t181 = (v18204 * v18200)
  t182 = (v18215 >> 0x3c)
  t183 = (v18224 >> 0x20)
  t184 = (v18226 >> (zext<64>(extract<7:0>(v18217)) & 0x3f))
  t185 = (v18233 ^ v18211)
  t186 = (v18240 * v18200)
  t187 = (v18185 ^ v18196)
  t188 = (v18284 + v18266)
  t189 = (v18247 ^ v18196)
  t190 = concat(0x0, ((v18318 == 1) ? 0x1 : 0x0))
  t191 = (v18324 ^ v18322)
  t192 = (v18326 * v18322)
  t193 = (v18337 >> 0x3c)
  t194 = (v18346 >> 0x20)
  t195 = (v18348 >> (zext<64>(extract<7:0>(v18339)) & 0x3f))
  t196 = (v18355 ^ v18333)
  t197 = (v18362 * v18322)
  t198 = (v18369 ^ v18196)
  t199 = concat(0x0, ((v18388 == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v18394)
  t201 = (v18411 ^ v18409)
  t202 = (v18413 * v18409)
  t203 = (v18424 >> 0x3c)
  t204 = (v18433 >> 0x20)
  t205 = (v18435 >> (zext<64>(extract<7:0>(v18426)) & 0x3f))
  t206 = (v18442 ^ v18420)
  t207 = (v18449 * v18409)
  t208 = (v18456 ^ v18196)
  t209 = concat(0x0, ((v18475 == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v18488)
  t211 = (v18294 * v18489)
  t212 = (v18603 - v18507)
  t213 = (v18624 + v18605)
  t214 = (v18685 - v18709)
  t215 = (v18732 + v18724)
  t216 = -(v18750)
  t217 = (v18908 + v18900)
  t218 = (v18910 * v16133)
  t219 = (v18900 - v18918)
  t220 = (v18930 + v18922)
  t221 = (v18952 + v18944)
  t222 = (v18966 ^ v18962)
  t223 = (v18968 * v18962)
  t224 = (v18979 >> 0x3c)
  t225 = (v18988 >> 0x20)
  t226 = (v18990 >> (zext<64>(extract<7:0>(v18981)) & 0x3f))
  t227 = (v19006 ^ v19004)
  t228 = (v19008 * v19004)
  t229 = (v19019 >> 0x3c)
  t230 = (v19028 >> 0x20)
  t231 = (v19030 >> (zext<64>(extract<7:0>(v19021)) & 0x3f))
  t232 = (v18997 ^ v18975)
  t233 = (v19044 * v18962)
  t234 = (v19037 ^ v19015)
  t235 = (v19055 * v19004)
  t236 = (v19051 ^ v19062)
  t237 = (v19073 ^ v19066)
  t238 = (v19084 ^ v19082)
  t239 = (v19086 * v19082)
  t240 = (v19097 >> 0x3c)
  t241 = (v19106 >> 0x20)
  t242 = (v19108 >> (zext<64>(extract<7:0>(v19099)) & 0x3f))
  t243 = (v19115 ^ v19093)
  t244 = (v19122 * v19082)
  t245 = (v19129 ^ v19062)
  t246 = (v19140 ^ v19133)
  t247 = (v19151 ^ v19149)
  t248 = (v19153 * v19149)
  t249 = (v19164 >> 0x3c)
  t250 = (v19173 >> 0x20)
  t251 = (v19175 >> (zext<64>(extract<7:0>(v19166)) & 0x3f))
  t252 = (v19142 | v19075)
  t253 = (v19182 ^ v19160)
  t254 = (v19196 * v19149)
  t255 = (v19203 ^ v19062)
  t256 = (v19214 ^ v19207)
  t257 = (v19216 | v19189)
  t258 = concat(0x0, ((v19256 == 1) ? 0x1 : 0x0))
  t259 = zext<?>(v19262)
  t260 = (v18964 ^ v19272)
  t261 = (v19274 * v19272)
  t262 = (v19285 >> 0x3c)
  t263 = (v19294 >> 0x20)
  t264 = (v19296 >> (zext<64>(extract<7:0>(v19287)) & 0x3f))
  t265 = (v19303 ^ v19281)
  t266 = (v19310 * v19272)
  t267 = (v19317 ^ v19062)
  t268 = (v19339 - v19341)
  t269 = (v19385 - v18918)
  t270 = (v19401 - v19234)
  t271 = (v19417 + v19409)
  t272 = (v19427 + v13165)
  t273 = (v19461 + v18918)
  t274 = (v19477 + v19234)
  t275 = (v19419 * v19270)
  t276 = (v19485 + v19493)
  t277 = (v19549 * v18489)
  t278 = (v19557 - v19551)
  t279 = (v19594 - v19579)
  t280 = (v19630 + v19579)
  t281 = (v19636 - v19648)
  t282 = (v19541 - v19648)
  t283 = -(v19648)
  t284 = -(v19579)
  t285 = (v19702 + v19535)
  t286 = (v19816 * v16133)
  t287 = (v19808 + v19840)
  t288 = (v19824 - v19840)
  t289 = (v19832 - v19840)
  t290 = (v19497 | v19238)
  t291 = (v19880 * v19888)
  t292 = (v19906 + v19872)
  t293 = zext<?>(v20074)
  t294 = zext<?>(v20082)
  t295 = zext<?>(v20091)
  t296 = zext<?>(v20098)
  t297 = (v20107 >> 0x1d)
  t298 = zext<?>(v20125)
  t299 = zext<?>(v20159)
  t300 = zext<?>(v20164)
  t301 = zext<?>(v20172)
  t302 = zext<?>(v20180)
  t303 = (v20188 >> 0x1e)
  t304 = zext<?>(v20208)
  t305 = zext<?>(v20211)
  t306 = concat(0x0, (((~(v20228) & ~(v20232)) == 1) ? 0x1 : 0x0))
  t307 = concat(0x0, (((~(v20245) & ~(v20249)) == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v20253)
  t309 = zext<?>(v20264)
  t310 = zext<?>(v20273)
  t311 = (v20274 << 0x1e)
  t312 = (v20181 | v20284)
  t313 = (v20190 >> 0x3b)
  t314 = zext<?>(v20316)
  t315 = zext<?>(v20326)
  t316 = zext<?>(v20334)
  t317 = (v20342 >> 0x3c)
  t318 = concat(extract<63:8>(v20212), (((~(v20360) & ~(v20364)) == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v20368)
  t320 = concat(extract<63:8>(v20369), ((v20382 == 1) ? 0x1 : 0x0))
  t321 = concat(0x0, ((((~(v20228) & ~(v20232)) == 1) ? 0x1 : 0x0) & ((v20382 == 1) ? 0x1 : 0x0)))
  t322 = concat(0x0, (((((~(v20228) & ~(v20232)) == 1) ? 0x1 : 0x0) & ((v20382 == 1) ? 0x1 : 0x0)) | (((~(v20360) & ~(v20364)) == 1) ? 0x1 : 0x0)))
  t323 = concat(extract<63:8>(v20369), (((~(v20402) & ~(v20406)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v20420)
  t325 = zext<?>(v20429)
  t326 = concat(0x8dc46099f1b11a, ((v20443 == 1) ? 0x1 : 0x0))
  t327 = concat(0x0, ((((~(v20245) & ~(v20249)) == 1) ? 0x1 : 0x0) & ((v20443 == 1) ? 0x1 : 0x0)))
  t328 = concat(0x0, (((((~(v20245) & ~(v20249)) == 1) ? 0x1 : 0x0) & ((v20443 == 1) ? 0x1 : 0x0)) | (((~(v20402) & ~(v20406)) == 1) ? 0x1 : 0x0)))
  t329 = concat(0x0, ((((((~(v20245) & ~(v20249)) == 1) ? 0x1 : 0x0) & ((v20443 == 1) ? 0x1 : 0x0)) | (((~(v20402) & ~(v20406)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v20316)))
  t330 = concat(0x0, (0xb + extract<7:0>(v20344)))
  t331 = concat(0x0, ((0xb + extract<7:0>(v20344)) + (((((~(v20228) & ~(v20232)) == 1) ? 0x1 : 0x0) & ((v20382 == 1) ? 0x1 : 0x0)) | (((~(v20360) & ~(v20364)) == 1) ? 0x1 : 0x0))))
  t332 = concat(0x0, (((0xb + extract<7:0>(v20344)) + (((((~(v20228) & ~(v20232)) == 1) ? 0x1 : 0x0) & ((v20382 == 1) ? 0x1 : 0x0)) | (((~(v20360) & ~(v20364)) == 1) ? 0x1 : 0x0))) - ((((((~(v20245) & ~(v20249)) == 1) ? 0x1 : 0x0) & ((v20443 == 1) ? 0x1 : 0x0)) | (((~(v20402) & ~(v20406)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v20316))))
  t333 = zext<?>(v20494)
  t334 = (v20495 << 0x3c)
  t335 = (v20291 & v20504)
  t336 = (v20506 + v20497)
  t337 = -(v20523)
  t338 = (v20525 + v20513)
  t339 = (v20585 * v20523)
  t340 = (v20644 ^ v13295)
  t341 = (v20659 + v20652)
  t342 = (v20733 + v20757)
  t343 = -(v20757)
  t344 = (v20769 * v19270)
  t345 = (v20777 + v20761)
  t346 = (v20809 - v20802)
  t347 = (v20811 + v20819)
  t348 = (v20829 * v18489)
  t349 = (v20831 + v20802)
  t350 = (v20848 - v20852)
  t351 = (v20879 + v20871)
  t352 = -(v21129)
  t353 = (v21139 - v20802)
  t354 = (v21151 + v21141)
  t355 = (v21173 + v20821)
  t356 = (v21257 * v16133)
  t357 = (v21285 - v21265)
  t358 = (v21314 - v21127)
  t359 = (v21364 - v21265)
  t360 = (v21388 + v21380)
  t361 = (v21398 - v20802)
  t362 = (v21400 - v21330)
  t363 = (v21452 - v21265)
  t364 = (v21468 - v21448)
  t365 = (v21476 + v21149)
  t366 = (v21508 + v21265)
  t367 = (v21524 + v21448)
  t368 = (v21540 + v21532)
  t369 = (v21484 * v19270)
  t370 = (v21542 + v21550)
  t371 = concat(extract<63:8>(v22184), ~(extract<7:0>(v22184)))
  t372 = zext<?>(v22191)
  t373 = zext<?>(v22194)
  t374 = zext<?>(v22202)
  t375 = zext<?>(v22210)
  t376 = zext<?>(v22247)
  t377 = zext<?>(v22255)
  t378 = (v22256 | v22163)
  t379 = (v22263 * v22109)
  t380 = (v22284 * v22291)
  t381 = (v22291 - v22276)
  t382 = (v22307 * v21739)
  t383 = (v22280 - v22309)
  t384 = (v22293 - v22327)
  t385 = (v22335 - v22305)
  t386 = (v22327 + v22305)
  t387 = (v22297 - v22327)
  t388 = -(v22327)
  t389 = (v22648 | v22654)
  t390 = (v22441 * v22663)
  t391 = (v22670 + v22433)
  t392 = zext<?>(v22780)
  t393 = (v22815 | v22663)
  t394 = (v22829 * v22822)
  t395 = (v22835 + v22831)
  t396 = (v22837 * v13282)
  t397 = (v22858 * v22877)
  t398 = (v22875 + v22885)
  t399 = -(v22889)
  t400 = (v22907 * v16133)
  t401 = (v22885 + v22909)
  t402 = (v22877 - v22913)
  t403 = (v22935 - v22909)
  t404 = (v22899 - v22959)
  t405 = (v22959 + v22889)
  t406 = (v22967 - v22983)
  t407 = (v22975 + v22983)
  t408 = (v22987 * v19270)
  t409 = (v22995 + v23003)
  t410 = (0x947b + (v23158 + v23160))
  t411 = (v23368 * v22758)
  t412 = (v23374 - v23370)
  t413 = (v23336 + v23376)
  t414 = (v23415 - v23400)
  t415 = (v23451 + v23400)
  t416 = (v23457 - v23469)
  t417 = (v23360 - v23469)
  t418 = -(v23469)
  t419 = -(v23400)
  t420 = (v23521 + v23356)
  t421 = (v23635 * v23659)
  t422 = (v23627 + v23661)
  t423 = (v23643 - v23661)
  t424 = (v23651 - v23661)
  t425 = (v23703 * v19888)
  t426 = (v23711 + v23695)
  t427 = (v23734 + v18266)
  t428 = (v23736 * v23744)
  t429 = (v23750 - v23746)
  t430 = (v23760 + v23752)
  t431 = (v23770 * v23744)
  t432 = (v23772 + v23776)
  t433 = -(v23806)
  t434 = (v23844 + v23836)
  t435 = (v23846 * v23659)
  t436 = (v23836 - v23854)
  t437 = (v23866 + v23858)
  t438 = (v23876 - v23790)
  t439 = (v23894 - v23854)
  t440 = (v23922 + v23914)
  t441 = extract<63:56>(v2059)
  t442 = extract<55:48>(v2059)
  t443 = extract<47:40>(v2059)
  t444 = extract<39:32>(v2059)
  t445 = extract<31:24>(v2059)
  t446 = extract<23:16>(v2059)
  t447 = extract<15:8>(v2059)
  t448 = extract<63:56>(v2050)
  t449 = extract<55:48>(v2050)
  t450 = extract<47:40>(v2050)
  t451 = extract<39:32>(v2050)
  t452 = extract<31:24>(v2050)
  t453 = extract<23:16>(v2050)
  t454 = extract<15:8>(v2050)
  t455 = extract<63:56>(v2056)
  t456 = extract<55:48>(v2056)
  t457 = extract<47:40>(v2056)
  t458 = extract<39:32>(v2056)
  t459 = extract<31:24>(v2056)
  t460 = extract<23:16>(v2056)
  t461 = extract<15:8>(v2056)
  t462 = extract<63:56>(v2048)
  t463 = extract<55:48>(v2048)
  t464 = extract<47:40>(v2048)
  t465 = extract<39:32>(v2048)
  t466 = extract<31:24>(v2048)
  t467 = extract<23:16>(v2048)
  t468 = extract<15:8>(v2048)
  t469 = extract<63:56>(v2049)
  t470 = extract<55:48>(v2049)
  t471 = extract<47:40>(v2049)
  t472 = extract<39:32>(v2049)
  t473 = extract<31:24>(v2049)
  t474 = extract<23:16>(v2049)
  t475 = extract<15:8>(v2049)
  t476 = extract<63:56>(v2055)
  t477 = extract<55:48>(v2055)
  t478 = extract<47:40>(v2055)
  t479 = extract<39:32>(v2055)
  t480 = extract<31:24>(v2055)
  t481 = extract<23:16>(v2055)
  t482 = extract<15:8>(v2055)
  t483 = extract<63:56>(v2054)
  t484 = extract<55:48>(v2054)
  t485 = extract<47:40>(v2054)
  t486 = extract<39:32>(v2054)
  t487 = extract<31:24>(v2054)
  t488 = extract<23:16>(v2054)
  t489 = extract<15:8>(v2054)
  t490 = extract<63:56>(v2051)
  t491 = extract<55:48>(v2051)
  t492 = extract<47:40>(v2051)
  t493 = extract<39:32>(v2051)
  t494 = extract<31:24>(v2051)
  t495 = extract<23:16>(v2051)
  t496 = extract<15:8>(v2051)
  t497 = extract<63:56>(v2247)
  t498 = extract<55:48>(v2247)
  t499 = extract<47:40>(v2247)
  t500 = extract<39:32>(v2247)
  t501 = extract<31:24>(v2247)
  t502 = extract<23:16>(v2247)
  t503 = extract<15:8>(v2247)
  t504 = extract<63:56>(v2058)
  t505 = extract<55:48>(v2058)
  t506 = extract<47:40>(v2058)
  t507 = extract<39:32>(v2058)
  t508 = extract<31:24>(v2058)
  t509 = extract<23:16>(v2058)
  t510 = extract<15:8>(v2058)
  t511 = extract<63:56>(v2053)
  t512 = extract<55:48>(v2053)
  t513 = extract<47:40>(v2053)
  t514 = extract<39:32>(v2053)
  t515 = extract<31:24>(v2053)
  t516 = extract<23:16>(v2053)
  t517 = extract<15:8>(v2053)
  t518 = extract<63:56>(v2057)
  t519 = extract<55:48>(v2057)
  t520 = extract<47:40>(v2057)
  t521 = extract<39:32>(v2057)
  t522 = extract<31:24>(v2057)
  t523 = extract<23:16>(v2057)
  t524 = extract<15:8>(v2057)
  t525 = extract<63:56>(v2805)
  t526 = extract<55:48>(v2805)
  t527 = extract<47:40>(v2805)
  t528 = extract<39:32>(v2805)
  t529 = extract<31:24>(v2805)
  t530 = extract<23:16>(v2805)
  t531 = extract<15:8>(v2805)
  t532 = extract<63:56>(v2818)
  t533 = extract<55:48>(v2818)
  t534 = extract<47:40>(v2818)
  t535 = extract<39:32>(v2818)
  t536 = extract<31:24>(v2818)
  t537 = extract<23:16>(v2818)
  t538 = extract<15:8>(v2818)
  t539 = extract<63:56>(v2833)
  t540 = extract<55:48>(v2833)
  t541 = extract<47:40>(v2833)
  t542 = extract<39:32>(v2833)
  t543 = extract<31:24>(v2833)
  t544 = extract<23:16>(v2833)
  t545 = extract<15:8>(v2833)
  t546 = extract<63:56>(v2846)
  t547 = extract<55:48>(v2846)
  t548 = extract<47:40>(v2846)
  t549 = extract<39:32>(v2846)
  t550 = extract<31:24>(v2846)
  t551 = extract<23:16>(v2846)
  t552 = extract<15:8>(v2846)
  t553 = extract<63:56>(v2952)
  t554 = extract<55:48>(v2952)
  t555 = extract<47:40>(v2952)
  t556 = extract<39:32>(v2952)
  t557 = extract<31:24>(v2952)
  t558 = extract<23:16>(v2952)
  t559 = extract<15:8>(v2952)
  t560 = extract<63:56>(v2967)
  t561 = extract<55:48>(v2967)
  t562 = extract<47:40>(v2967)
  t563 = extract<39:32>(v2967)
  t564 = extract<31:24>(v2967)
  t565 = extract<23:16>(v2967)
  t566 = extract<15:8>(v2967)
  t567 = extract<63:56>(v2980)
  t568 = extract<55:48>(v2980)
  t569 = extract<47:40>(v2980)
  t570 = extract<39:32>(v2980)
  t571 = extract<31:24>(v2980)
  t572 = extract<23:16>(v2980)
  t573 = extract<15:8>(v2980)
  t574 = extract<63:56>(v3006)
  t575 = extract<55:48>(v3006)
  t576 = extract<47:40>(v3006)
  t577 = extract<39:32>(v3006)
  t578 = extract<31:24>(v3006)
  t579 = extract<23:16>(v3006)
  t580 = extract<15:8>(v3006)
  t581 = extract<63:56>(v3019)
  t582 = extract<55:48>(v3019)
  t583 = extract<47:40>(v3019)
  t584 = extract<39:32>(v3019)
  t585 = extract<31:24>(v3019)
  t586 = extract<23:16>(v3019)
  t587 = extract<15:8>(v3019)
  t588 = extract<63:56>(v3045)
  t589 = extract<55:48>(v3045)
  t590 = extract<47:40>(v3045)
  t591 = extract<39:32>(v3045)
  t592 = extract<31:24>(v3045)
  t593 = extract<23:16>(v3045)
  t594 = extract<15:8>(v3045)
  t595 = extract<63:56>(v3198)
  t596 = extract<55:48>(v3198)
  t597 = extract<47:40>(v3198)
  t598 = extract<39:32>(v3198)
  t599 = extract<31:24>(v3198)
  t600 = extract<23:16>(v3198)
  t601 = extract<15:8>(v3198)
  t602 = extract<63:56>(v8563)
  t603 = extract<55:48>(v8563)
  t604 = extract<47:40>(v8563)
  t605 = extract<39:32>(v8563)
  t606 = extract<31:24>(v8563)
  t607 = extract<23:16>(v8563)
  t608 = extract<15:8>(v8563)
  t609 = extract<63:56>(v8631)
  t610 = extract<55:48>(v8631)
  t611 = extract<47:40>(v8631)
  t612 = extract<39:32>(v8631)
  t613 = extract<31:24>(v8631)
  t614 = extract<23:16>(v8631)
  t615 = extract<15:8>(v8631)
  t616 = (0x8594d55 & extract<31:0>(v9249))
  t617 = (v9251 + v9251)
  t618 = extract<31:0>((v9239 + v9249))
  t619 = (v9268 - v9259)
  t620 = (extract<31:0>(v9284) & 0xc8f60c80)
  t621 = extract<31:0>(v9249)
  t622 = (v9308 & 0x3fffffff)
  t623 = (v9268 & 0x3fffffff)
  t624 = (v9273 & 0x3fffffff)
  t625 = extract<31:0>((v9348 + v9339))
  t626 = (extract<31:0>(v9339) & 0x3fffffff)
  t627 = (v9313 - v9321)
  t628 = (v9329 - v9321)
  t629 = (v9355 + extract<31:0>(v9381))
  t630 = (v9400 - v9300)
  t631 = (v9411 - extract<31:0>(v9398))
  t632 = (extract<31:0>(v9447) & 0x3)
  t633 = (v9400 & 0x3fffffff)
  t634 = (v9420 & 0x3fffffff)
  t635 = (v9358 - v9473)
  t636 = (0x647b0640 + extract<31:0>(v9381))
  t637 = (v9513 & 0x3fffffff)
  t638 = (v9481 - v9473)
  t639 = (v9300 + extract<31:0>(v9398))
  t640 = -(v9565)
  t641 = (v9574 & 0x3fffffff)
  t642 = (((0x1 + extract<7:0>(v9489)) + (((((~(v9375) & ~(v9379)) == 1) ? 0x1 : 0x0) & ((v9527 == 1) ? 0x1 : 0x0)) | (((~(v9505) & ~(v9509)) == 1) ? 0x1 : 0x0))) - ((((((~(v9392) & ~(v9396)) == 1) ? 0x1 : 0x0) & ((v9588 == 1) ? 0x1 : 0x0)) | (((~(v9547) & ~(v9551)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9463)))
  t643 = zext<?>(v9638)
  t644 = extract<63:56>(v10105)
  t645 = extract<55:48>(v10105)
  t646 = extract<47:40>(v10105)
  t647 = extract<39:32>(v10105)
  t648 = extract<31:24>(v10105)
  t649 = extract<23:16>(v10105)
  t650 = extract<15:8>(v10105)
  t651 = extract<63:56>(v9855)
  t652 = extract<55:48>(v9855)
  t653 = extract<47:40>(v9855)
  t654 = extract<39:32>(v9855)
  t655 = extract<31:24>(v9855)
  t656 = extract<23:16>(v9855)
  t657 = extract<15:8>(v9855)
  t658 = extract<63:56>(v10552)
  t659 = extract<55:48>(v10552)
  t660 = extract<47:40>(v10552)
  t661 = extract<39:32>(v10552)
  t662 = extract<31:24>(v10552)
  t663 = extract<23:16>(v10552)
  t664 = extract<15:8>(v10552)
  t665 = extract<63:56>(v10728)
  t666 = extract<55:48>(v10728)
  t667 = extract<47:40>(v10728)
  t668 = extract<39:32>(v10728)
  t669 = extract<31:24>(v10728)
  t670 = extract<23:16>(v10728)
  t671 = extract<15:8>(v10728)
  t672 = extract<63:56>(v11386)
  t673 = extract<55:48>(v11386)
  t674 = extract<47:40>(v11386)
  t675 = extract<39:32>(v11386)
  t676 = extract<31:24>(v11386)
  t677 = extract<23:16>(v11386)
  t678 = extract<15:8>(v11386)
  t679 = extract<63:56>(v11621)
  t680 = extract<55:48>(v11621)
  t681 = extract<47:40>(v11621)
  t682 = extract<39:32>(v11621)
  t683 = extract<31:24>(v11621)
  t684 = extract<23:16>(v11621)
  t685 = extract<15:8>(v11621)
  t686 = extract<63:56>(v11691)
  t687 = extract<55:48>(v11691)
  t688 = extract<47:40>(v11691)
  t689 = extract<39:32>(v11691)
  t690 = extract<31:24>(v11691)
  t691 = extract<23:16>(v11691)
  t692 = extract<15:8>(v11691)
  t693 = extract<63:56>(v11726)
  t694 = extract<55:48>(v11726)
  t695 = extract<47:40>(v11726)
  t696 = extract<39:32>(v11726)
  t697 = extract<31:24>(v11726)
  t698 = extract<23:16>(v11726)
  t699 = extract<15:8>(v11726)
  t700 = extract<63:56>(v11828)
  t701 = extract<55:48>(v11828)
  t702 = extract<47:40>(v11828)
  t703 = extract<39:32>(v11828)
  t704 = extract<31:24>(v11828)
  t705 = extract<23:16>(v11828)
  t706 = extract<15:8>(v11828)
  t707 = extract<63:56>(v12358)
  t708 = extract<55:48>(v12358)
  t709 = extract<47:40>(v12358)
  t710 = extract<39:32>(v12358)
  t711 = extract<31:24>(v12358)
  t712 = extract<23:16>(v12358)
  t713 = extract<15:8>(v12358)
  t714 = extract<63:56>(v13178)
  t715 = extract<55:48>(v13178)
  t716 = extract<47:40>(v13178)
  t717 = extract<39:32>(v13178)
  t718 = extract<31:24>(v13178)
  t719 = extract<23:16>(v13178)
  t720 = extract<15:8>(v13178)
  t721 = extract<63:56>(v13191)
  t722 = extract<55:48>(v13191)
  t723 = extract<47:40>(v13191)
  t724 = extract<39:32>(v13191)
  t725 = extract<31:24>(v13191)
  t726 = extract<23:16>(v13191)
  t727 = extract<15:8>(v13191)
  t728 = extract<63:56>(v13204)
  t729 = extract<55:48>(v13204)
  t730 = extract<47:40>(v13204)
  t731 = extract<39:32>(v13204)
  t732 = extract<31:24>(v13204)
  t733 = extract<23:16>(v13204)
  t734 = extract<15:8>(v13204)
  t735 = extract<63:56>(v13230)
  t736 = extract<55:48>(v13230)
  t737 = extract<47:40>(v13230)
  t738 = extract<39:32>(v13230)
  t739 = extract<31:24>(v13230)
  t740 = extract<23:16>(v13230)
  t741 = extract<15:8>(v13230)
  t742 = extract<63:56>(v13243)
  t743 = extract<55:48>(v13243)
  t744 = extract<47:40>(v13243)
  t745 = extract<39:32>(v13243)
  t746 = extract<31:24>(v13243)
  t747 = extract<23:16>(v13243)
  t748 = extract<15:8>(v13243)
  t749 = extract<63:56>(v13295)
  t750 = extract<55:48>(v13295)
  t751 = extract<47:40>(v13295)
  t752 = extract<39:32>(v13295)
  t753 = extract<31:24>(v13295)
  t754 = extract<23:16>(v13295)
  t755 = extract<15:8>(v13295)
  t756 = extract<63:56>(v16117)
  t757 = extract<55:48>(v16117)
  t758 = extract<47:40>(v16117)
  t759 = extract<39:32>(v16117)
  t760 = extract<31:24>(v16117)
  t761 = extract<23:16>(v16117)
  t762 = extract<15:8>(v16117)
  t763 = (extract<31:0>(v16117) & 0x1)
  t764 = extract<63:56>(v16133)
  t765 = extract<55:48>(v16133)
  t766 = extract<47:40>(v16133)
  t767 = extract<39:32>(v16133)
  t768 = extract<31:24>(v16132)
  t769 = extract<23:16>(v16132)
  t770 = extract<15:8>(v16132)
  t771 = extract<63:56>(v16253)
  t772 = extract<55:48>(v16253)
  t773 = extract<47:40>(v16253)
  t774 = extract<39:32>(v16253)
  t775 = extract<63:56>(v18038)
  t776 = extract<55:48>(v18038)
  t777 = extract<47:40>(v18038)
  t778 = extract<39:32>(v18038)
  t779 = extract<31:24>(v18038)
  t780 = extract<23:16>(v18038)
  t781 = extract<15:8>(v18038)
  t782 = extract<63:56>(v18266)
  t783 = extract<55:48>(v18266)
  t784 = extract<47:40>(v18266)
  t785 = extract<39:32>(v18266)
  t786 = extract<31:24>(v18266)
  t787 = extract<23:16>(v18266)
  t788 = extract<15:8>(v18266)
  t789 = (v18296 - v18303)
  t790 = (v18373 - v18380)
  t791 = (extract<31:0>(v18392) & extract<31:0>(v18320))
  t792 = extract<31:24>(v18394)
  t793 = extract<23:16>(v18394)
  t794 = extract<15:8>(v18394)
  t795 = (v18460 - v18467)
  t796 = ((v18475 == 1) ? 0x1 : 0x0)
  t797 = extract<31:0>(v18479)
  t798 = (v18394 & extract<31:0>(v18479))
  t799 = extract<63:56>(v18489)
  t800 = extract<55:48>(v18489)
  t801 = extract<47:40>(v18489)
  t802 = extract<39:32>(v18489)
  t803 = extract<31:24>(v18488)
  t804 = extract<23:16>(v18488)
  t805 = extract<15:8>(v18488)
  t806 = extract<63:56>(v18507)
  t807 = extract<55:48>(v18507)
  t808 = extract<47:40>(v18507)
  t809 = extract<39:32>(v18507)
  t810 = extract<31:24>(v18507)
  t811 = extract<23:16>(v18507)
  t812 = extract<15:8>(v18507)
  t813 = (extract<31:0>(v19260) & 0x1)
  t814 = extract<63:56>(v19321)
  t815 = extract<55:48>(v19321)
  t816 = extract<47:40>(v19321)
  t817 = extract<39:32>(v19321)
  t818 = extract<31:24>(v19321)
  t819 = extract<23:16>(v19321)
  t820 = extract<15:8>(v19321)
  t821 = extract<63:56>(v19270)
  t822 = extract<55:48>(v19270)
  t823 = extract<47:40>(v19270)
  t824 = extract<39:32>(v19270)
  t825 = extract<31:24>(v19262)
  t826 = extract<23:16>(v19262)
  t827 = extract<15:8>(v19262)
  t828 = extract<63:56>(v19510)
  t829 = extract<55:48>(v19510)
  t830 = extract<47:40>(v19510)
  t831 = extract<39:32>(v19510)
  t832 = extract<31:24>(v19510)
  t833 = extract<23:16>(v19510)
  t834 = extract<15:8>(v19510)
  t835 = extract<63:56>(v19888)
  t836 = extract<55:48>(v19888)
  t837 = extract<47:40>(v19888)
  t838 = extract<39:32>(v19888)
  t839 = extract<31:24>(v19888)
  t840 = extract<23:16>(v19888)
  t841 = extract<15:8>(v19888)
  t842 = extract<63:56>(v19952)
  t843 = extract<55:48>(v19952)
  t844 = extract<47:40>(v19952)
  t845 = extract<39:32>(v19952)
  t846 = extract<31:24>(v19952)
  t847 = extract<23:16>(v19952)
  t848 = extract<15:8>(v19952)
  t849 = (0x845c7426 & extract<31:0>(v20072))
  t850 = (v20074 + v20074)
  t851 = extract<31:0>((v20062 + v20072))
  t852 = (v20091 - v20082)
  t853 = (extract<31:0>(v20109) & 0x8994604c)
  t854 = extract<31:0>(v20094)
  t855 = (v20159 & 0x3fffffff)
  t856 = (v20091 & 0x3fffffff)
  t857 = (v20098 & 0x3fffffff)
  t858 = extract<31:0>((v20201 + v20192))
  t859 = (extract<31:0>(v20192) & 0x3fffffff)
  t860 = (v20164 - v20172)
  t861 = (v20180 - v20172)
  t862 = (v20208 + extract<31:0>(v20234))
  t863 = (v20253 - v20125)
  t864 = (v20264 - extract<31:0>(v20251))
  t865 = (extract<31:0>(v20300) & 0x16)
  t866 = (v20253 & 0x3fffffff)
  t867 = (v20273 & 0x3fffffff)
  t868 = (v20211 - v20326)
  t869 = (0xc4ca3026 + extract<31:0>(v20234))
  t870 = (v20368 & 0x3fffffff)
  t871 = (v20334 - v20326)
  t872 = (v20125 + extract<31:0>(v20251))
  t873 = -(v20420)
  t874 = (v20429 & 0x3fffffff)
  t875 = (((0xb + extract<7:0>(v20344)) + (((((~(v20228) & ~(v20232)) == 1) ? 0x1 : 0x0) & ((v20382 == 1) ? 0x1 : 0x0)) | (((~(v20360) & ~(v20364)) == 1) ? 0x1 : 0x0))) - ((((((~(v20245) & ~(v20249)) == 1) ? 0x1 : 0x0) & ((v20443 == 1) ? 0x1 : 0x0)) | (((~(v20402) & ~(v20406)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v20316)))
  t876 = zext<?>(v20493)
  t877 = extract<63:56>(v20781)
  t878 = extract<55:48>(v20781)
  t879 = extract<47:40>(v20781)
  t880 = extract<39:32>(v20781)
  t881 = extract<31:24>(v20781)
  t882 = extract<23:16>(v20781)
  t883 = extract<15:8>(v20781)
  t884 = extract<63:56>(v20831)
  t885 = extract<55:48>(v20831)
  t886 = extract<47:40>(v20831)
  t887 = extract<39:32>(v20831)
  t888 = extract<31:24>(v20831)
  t889 = extract<23:16>(v20831)
  t890 = extract<15:8>(v20831)
  t891 = extract<63:56>(v20852)
  t892 = extract<55:48>(v20852)
  t893 = extract<47:40>(v20852)
  t894 = extract<39:32>(v20852)
  t895 = extract<31:24>(v20852)
  t896 = extract<23:16>(v20852)
  t897 = extract<15:8>(v20852)
  t898 = extract<63:56>(v21554)
  t899 = extract<55:48>(v21554)
  t900 = extract<47:40>(v21554)
  t901 = extract<39:32>(v21554)
  t902 = extract<31:24>(v21554)
  t903 = extract<23:16>(v21554)
  t904 = extract<15:8>(v21554)
  t905 = ~(extract<7:0>(v22184))
  t906 = zext<?>(v22190)
  t907 = (v22191 & extract<31:0>(v18479))
  t908 = (v22194 & v18394)
  t909 = (0x1 & v22202)
  t910 = (v22210 & 0x1)
  t911 = (v22247 & 0x1)
  t912 = (v18488 & 0x1)
  t913 = extract<63:56>(v23162)
  t914 = extract<55:48>(v23162)
  t915 = extract<47:40>(v23162)
  t916 = extract<39:32>(v23162)
  t917 = extract<31:24>(v23162)
  t918 = extract<23:16>(v23162)
  t919 = extract<15:8>(v23162)
  t920 = extract<63:56>(v23188)
  t921 = extract<55:48>(v23188)
  t922 = extract<47:40>(v23188)
  t923 = extract<39:32>(v23188)
  t924 = extract<31:24>(v23188)
  t925 = extract<23:16>(v23188)
  t926 = extract<15:8>(v23188)
  t927 = extract<63:56>(v23201)
  t928 = extract<55:48>(v23201)
  t929 = extract<47:40>(v23201)
  t930 = extract<39:32>(v23201)
  t931 = extract<31:24>(v23201)
  t932 = extract<23:16>(v23201)
  t933 = extract<15:8>(v23201)
  t934 = extract<63:56>(v23214)
  t935 = extract<55:48>(v23214)
  t936 = extract<47:40>(v23214)
  t937 = extract<39:32>(v23214)
  t938 = extract<31:24>(v23214)
  t939 = extract<23:16>(v23214)
  t940 = extract<15:8>(v23214)
  t941 = extract<63:56>(v22867)
  t942 = extract<55:48>(v22867)
  t943 = extract<47:40>(v22867)
  t944 = extract<39:32>(v22867)
  t945 = extract<31:24>(v22867)
  t946 = extract<23:16>(v22867)
  t947 = extract<15:8>(v22867)
  t948 = extract<63:56>(v22674)
  t949 = extract<55:48>(v22674)
  t950 = extract<47:40>(v22674)
  t951 = extract<39:32>(v22674)
  t952 = extract<31:24>(v22674)
  t953 = extract<23:16>(v22674)
  t954 = extract<15:8>(v22674)
  t955 = extract<63:56>(v22845)
  t956 = extract<55:48>(v22845)
  t957 = extract<47:40>(v22845)
  t958 = extract<39:32>(v22845)
  t959 = extract<31:24>(v22845)
  t960 = extract<23:16>(v22845)
  t961 = extract<15:8>(v22845)
  t962 = extract<63:56>(v23007)
  t963 = extract<55:48>(v23007)
  t964 = extract<47:40>(v23007)
  t965 = extract<39:32>(v23007)
  t966 = extract<31:24>(v23007)
  t967 = extract<23:16>(v23007)
  t968 = extract<15:8>(v23007)
  t969 = extract<63:56>(v23715)
  t970 = extract<55:48>(v23715)
  t971 = extract<47:40>(v23715)
  t972 = extract<39:32>(v23715)
  t973 = extract<31:24>(v23715)
  t974 = extract<23:16>(v23715)
  t975 = extract<15:8>(v23715)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816ddc28: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18122456a: mov rbp, rsp
    rbp = v2770;

    // 0x181224574: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18122457f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x18122458b: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181224597: mov r11, qword ptr [r12 + 0x50]
    r11 = v2234;

    // 0x18122459c: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1812245a5: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1812245b4: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1812245e2: mov rcx, r14
    rcx = v2889;

    // 0x18122460e: add rax, rdx
    rax = v2936;

    // 0x181224611: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x181224620: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x181224628: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x181224637: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x181224655: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x181224664: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x181224673: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181224682: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1812246bb: mov rax, rdx
    rax = v2965;

    // 0x1812246be: mov r9, rdx
    r9 = v2965;

    // 0x181224728: mov rcx, rdi
    rcx = v2980;

    // 0x18122472b: imul rcx, rsi
    rcx = t1;

    // 0x18122472f: add rcx, qword ptr [rdx + r14]
    rcx = t2;

    // 0x181224809: add r8, r10
    r8 = v3419;

    // 0x181224814: mov rcx, qword ptr [rcx + r14]
    rcx = v3136;

    // 0x181224823: mov rcx, qword ptr [rdx + r14]
    rcx = v3136;

    // 0x18122482f: mov rcx, qword ptr [rsi + r14]
    rcx = v3136;

    // 0x18122483e: mov rcx, qword ptr [rdi + r14]
    rcx = v3136;

    // 0x18122484d: mov rax, qword ptr [rax + r14]
    rax = v3136;

    // 0x181224870: mov rax, rcx
    rax = v3533;

    // 0x181224873: mov rsi, rcx
    rsi = v3533;

    // 0x18122487f: mov rdi, rdx
    rdi = v3539;

    // 0x181224887: mov rdx, rax
    rdx = v3576;

    // 0x18122488e: or rdi, rdx
    rdi = v3572;

    // 0x181224891: mov r8, rdi
    r8 = v3593;

    // 0x181224894: mov rdx, rsi
    rdx = v3548;

    // 0x181224897: mov rdi, rsi
    rdi = v3548;

    // 0x1812248be: mov r9, r8
    r9 = v3648;

    // 0x1812248cb: xor rsi, rdx
    rsi = v3657;

    // 0x1812248d2: mov rcx, rsi
    rcx = v3666;

    // 0x1812248d9: mov r8, rsi
    r8 = v3666;

    // 0x1812248e3: or r9, rax
    r9 = v3655;

    // 0x1812248e6: mov r14, r9
    r14 = v3695;

    // 0x181224901: mov rdx, rdi
    rdx = v3604;

    // 0x181224904: xor rdx, rax
    rdx = v3726;

    // 0x18122490b: mov rcx, rdx
    rcx = v3737;

    // 0x181224912: mov rsi, rdx
    rsi = v3737;

    // 0x181224926: mov r9, r8
    r9 = v3722;

    // 0x181224940: mov rsi, rdi
    rsi = v3604;

    // 0x181224943: mov r8, rdi
    r8 = v3604;

    // 0x18122494d: xor rsi, rdx
    rsi = v3795;

    // 0x181224954: mov rcx, rsi
    rcx = v3819;

    // 0x18122495b: mov rdi, rsi
    rdi = v3819;

    // 0x18122496f: mov r10, r9
    r10 = v3784;

    // 0x181224988: or r9, rax
    r9 = v3788;

    // 0x181224998: mov rsi, r8
    rsi = v3799;

    // 0x18122499b: xor rsi, rax
    rsi = v3904;

    // 0x1812249a2: mov rcx, rsi
    rcx = v3915;

    // 0x1812249a9: mov r8, rsi
    r8 = v3915;

    // 0x1812249cf: mov r10, rax
    r10 = v3978;

    // 0x1812249dc: mov r8, r13
    r8 = v3073;

    // 0x1812249df: xor r8, rsi
    r8 = v3982;

    // 0x1812249e6: mov rcx, r8
    rcx = v3993;

    // 0x1812249ed: mov rax, r8
    rax = v3993;

    // 0x181224a0f: mov rsi, r13
    rsi = v3073;

    // 0x181224a12: xor rsi, rdx
    rsi = v4051;

    // 0x181224a19: mov rcx, rsi
    rcx = v4062;

    // 0x181224a20: mov r8, rsi
    r8 = v4062;

    // 0x181224a4b: mov r11, r13
    r11 = v3073;

    // 0x181224a4e: xor r11, r8
    r11 = v4118;

    // 0x181224a55: mov rcx, r11
    rcx = v4129;

    // 0x181224a5c: mov rsi, r11
    rsi = v4129;

    // 0x181224a7a: mov r11, r13
    r11 = v3073;

    // 0x181224a7d: xor r11, r8
    r11 = v4176;

    // 0x181224a84: mov rcx, r11
    rcx = v4187;

    // 0x181224a8b: mov rbx, r11
    rbx = v4187;

    // 0x181224aca: imul rdx, r10
    rdx = v4261;

    // 0x181224b0d: mov r8, rsi
    r8 = v4354;

    // 0x181224bd8: mov r12, r13
    r12 = v3073;

    // 0x181224bdb: xor r12, r8
    r12 = v4686;

    // 0x181224be2: mov rcx, r12
    rcx = v4708;

    // 0x181224be9: mov rdx, r12
    rdx = v4708;

    // 0x181224c07: mov r8, r13
    r8 = v3073;

    // 0x181224c0a: xor r8, rax
    r8 = v4755;

    // 0x181224c11: mov rcx, r8
    rcx = v4766;

    // 0x181224c18: mov r12, r8
    r12 = v4766;

    // 0x181224c43: mov r15, r13
    r15 = v3073;

    // 0x181224c46: xor r15, r12
    r15 = v4822;

    // 0x181224c4d: mov rcx, r15
    rcx = v4833;

    // 0x181224c54: mov r8, r15
    r8 = v4833;

    // 0x181224c72: mov rax, r13
    rax = v3073;

    // 0x181224c75: xor rax, r15
    rax = v4880;

    // 0x181224c7c: mov rcx, rax
    rcx = v4891;

    // 0x181224c83: mov r12, rax
    r12 = v4891;

    // 0x181224c8a: shr r12, cl
    r12 = v4906;

    // 0x181224ccb: or rdi, r9
    rdi = v3895;

    // 0x181224cd8: mov rdx, r13
    rdx = v3073;

    // 0x181224cdb: xor rdx, rax
    rdx = v5006;

    // 0x181224ce2: mov rcx, rdx
    rcx = v5017;

    // 0x181224ce9: mov rbx, rdx
    rbx = v5017;

    // 0x181224d00: mov rsi, r13
    rsi = v3073;

    // 0x181224d03: xor rsi, rdx
    rsi = v5053;

    // 0x181224d0a: mov rcx, rsi
    rcx = v5064;

    // 0x181224d11: mov r9, rsi
    r9 = v5064;

    // 0x181224d33: mov rdx, r13
    rdx = v3073;

    // 0x181224d36: xor rdx, rax
    rdx = v5115;

    // 0x181224d3d: mov rcx, rdx
    rcx = v5126;

    // 0x181224d44: mov rsi, rdx
    rsi = v5126;

    // 0x181224d7f: mov rsi, r13
    rsi = v3073;

    // 0x181224d82: xor rsi, rdx
    rsi = v5198;

    // 0x181224d89: mov rcx, rsi
    rcx = v5209;

    // 0x181224d90: mov r8, rsi
    r8 = v5209;

    // 0x181224dca: or rcx, rdi
    rcx = v5278;

    // 0x181224df2: mov rdi, rcx
    rdi = v5371;

    // 0x181224df5: mov r14, rcx
    r14 = v5371;

    // 0x181224df8: xor rdi, rax
    rdi = v5373;

    // 0x181224dff: mov rcx, rdi
    rcx = v5386;

    // 0x181224e06: mov rbx, rdi
    rbx = v5386;

    // 0x181224e1a: mov rsi, r14
    rsi = v5377;

    // 0x181224e1d: xor rsi, rdx
    rsi = v5415;

    // 0x181224e24: mov rcx, rsi
    rcx = v5426;

    // 0x181224e2b: mov r8, rsi
    r8 = v5426;

    // 0x181224e32: shr r8, cl
    r8 = v5441;

    // 0x181224e68: mov rdx, r14
    rdx = v5377;

    // 0x181224e6b: xor rdx, rax
    rdx = v5497;

    // 0x181224e72: mov rcx, rdx
    rcx = v5519;

    // 0x181224e79: mov rsi, rdx
    rsi = v5519;

    // 0x181224eb4: mov rsi, r14
    rsi = v5377;

    // 0x181224eb7: xor rsi, rdx
    rsi = v5606;

    // 0x181224ebe: mov rcx, rsi
    rcx = v5617;

    // 0x181224ec5: mov rdi, rsi
    rdi = v5617;

    // 0x181224ef4: or rax, r12
    rax = v5486;

    // 0x181224f00: mov rcx, r14
    rcx = v5681;

    // 0x181224f03: mov r12, qword ptr [rbp - 0x50]
    r12 = v4022;

    // 0x181224f07: or rcx, r12
    rcx = v5709;

    // 0x181224f0d: or rcx, rax
    rcx = v5711;

    // 0x181224f10: imul rcx, qword ptr [rbp - 0x70]
    rcx = v4495;

    // 0x181224f1c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3695;

    // 0x181224f26: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4280;

    // 0x181224f47: mov rcx, rdx
    rcx = v5779;

    // 0x181224f5c: add rsi, rax
    rsi = v5797;

    // 0x181224f5f: sub rcx, rax
    rcx = v5789;

    // 0x181224f62: mov r8, qword ptr [rbp - 0x20]
    r8 = v2887;

    // 0x181224f6d: mov rax, r10
    rax = v5805;

    // 0x181224f70: or rax, r12
    rax = v5709;

    // 0x181224f77: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4261;

    // 0x181224f7b: imul rsi, rax
    rsi = v5866;

    // 0x181224fc1: mov r8, rcx
    r8 = v5844;

    // 0x181224fd9: mov rax, qword ptr [rbp - 0x38]
    rax = v4354;

    // 0x181225029: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2859;

    // 0x181225030: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2965;

    // 0x181225041: mov rcx, rbx
    rcx = v6164;

    // 0x181225060: mov r9, qword ptr [rbp - 0x18]
    r9 = v5593;

    // 0x181225078: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5805;

    // 0x181225090: or rsi, rcx
    rsi = v6257;

    // 0x1812250a0: imul rdx, rcx
    rdx = v6184;

    // 0x1812250b1: mov r9, rdi
    r9 = v6151;

    // 0x1812250cd: mov r10, qword ptr [rbp - 0x20]
    r10 = v2887;

    // 0x1812250d5: add rax, rdi
    rax = v6367;

    // 0x1812250f6: imul rdi, rcx
    rdi = v6408;

    // 0x181225114: add rdx, rsi
    rdx = v6448;

    // 0x181225131: mov r9, rbx
    r9 = v6164;

    // 0x181225137: imul r9, rcx
    r9 = v6489;

    // 0x18122514b: add rdi, rsi
    rdi = v6525;

    // 0x181225155: mov r12, qword ptr [rbp - 0x58]
    r12 = v3073;

    // 0x18122519f: mov r13, qword ptr [rbp - 0x38]
    r13 = v4354;

    // 0x181225241: mov r10, r9
    r10 = v6829;

    // 0x181225281: or r8, rcx
    r8 = v6978;

    // 0x181225299: or rdx, rcx
    rdx = v7003;

    // 0x1812252a6: mov r8, rdx
    r8 = v7010;

    // 0x1812252a9: xor r8, rdi
    r8 = v7017;

    // 0x1812252b0: mov rcx, r8
    rcx = v7028;

    // 0x1812252b7: mov rsi, r8
    rsi = v7028;

    // 0x1812252ce: mov r10, rdx
    r10 = v7010;

    // 0x1812252d1: xor r10, r9
    r10 = v7064;

    // 0x1812252d8: mov rcx, r10
    rcx = v7075;

    // 0x1812252df: mov r8, r10
    r8 = v7075;

    // 0x181225301: mov r9, rdx
    r9 = v7010;

    // 0x181225304: xor r9, rdi
    r9 = v7126;

    // 0x18122530b: mov rcx, r9
    rcx = v7137;

    // 0x181225312: mov r10, r9
    r10 = v7137;

    // 0x181225340: or rdi, rcx
    rdi = v7168;

    // 0x18122534d: xor rdx, r8
    rdx = v7209;

    // 0x181225354: mov rcx, rdx
    rcx = v7218;

    // 0x18122535b: mov r9, rdx
    r9 = v7218;

    // 0x18122538a: or rcx, rdi
    rcx = v7202;

    // 0x181225396: mov r10, rax
    r10 = v7313;

    // 0x1812253a3: mov rax, qword ptr [rbp - 0x90]
    rax = v3032;

    // 0x1812253aa: mov rdi, rax
    rdi = v7324;

    // 0x1812253ad: xor rdi, rsi
    rdi = v7322;

    // 0x1812253b4: mov rcx, rdi
    rcx = v7335;

    // 0x1812253bb: mov rdx, rdi
    rdx = v7335;

    // 0x1812253cf: mov r9, rax
    r9 = v7324;

    // 0x1812253d2: mov r11, rax
    r11 = v7324;

    // 0x1812253d5: xor r9, r8
    r9 = v7364;

    // 0x1812253dc: mov rcx, r9
    rcx = v7377;

    // 0x1812253e3: mov rax, r9
    rax = v7377;

    // 0x181225415: mov r9, r11
    r9 = v7368;

    // 0x181225418: mov rsi, r11
    rsi = v7368;

    // 0x18122541b: xor rsi, rdx
    rsi = v7444;

    // 0x181225422: mov rcx, rsi
    rcx = v7457;

    // 0x181225429: mov r8, rsi
    r8 = v7457;

    // 0x181225461: mov rbx, r10
    rbx = v7320;

    // 0x181225482: mov r8, r9
    r8 = v7446;

    // 0x181225485: mov rdx, r9
    rdx = v7446;

    // 0x181225488: xor r8, rdi
    r8 = v7563;

    // 0x18122548f: mov rcx, r8
    rcx = v7576;

    // 0x181225496: mov r9, r8
    r9 = v7576;

    // 0x18122549d: shr r9, cl
    r9 = v7591;

    // 0x1812254c8: mov r9, rcx
    r9 = v7647;

    // 0x1812254d9: mov rdi, rdx
    rdi = v7567;

    // 0x1812254dc: xor rdi, rsi
    rdi = v7667;

    // 0x1812254e3: mov rcx, rdi
    rcx = v7678;

    // 0x1812254ea: mov rdx, rdi
    rdx = v7678;

    // 0x181225501: mov r8, qword ptr [rbp - 0x98]
    r8 = v3604;

    // 0x181225508: xor r8, rdi
    r8 = v7714;

    // 0x18122550f: mov rcx, r8
    rcx = v7725;

    // 0x181225516: mov r10, r8
    r10 = v7725;

    // 0x181225527: mov rsi, rdx
    rsi = v7758;

    // 0x18122553f: mov rdi, r10
    rdi = v7789;

    // 0x18122554c: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5377;

    // 0x181225553: xor r8, rax
    r8 = v7798;

    // 0x18122555a: mov rcx, r8
    rcx = v7809;

    // 0x181225561: mov rdx, r8
    rdx = v7809;

    // 0x181225583: mov r10, rbx
    r10 = v7523;

    // 0x181225597: add rax, r10
    rax = v7866;

    // 0x1812255a5: sub r10, rax
    r10 = v7860;

    // 0x1812255bc: add rax, r10
    rax = v7907;

    // 0x1812255bf: imul rax, qword ptr [rbp - 0x50]
    rax = v7926;

    // 0x1812255db: mov rax, qword ptr [rbp - 0x30]
    rax = v5805;

    // 0x1812255e3: mov r15, qword ptr [rbp - 0x18]
    r15 = v6205;

    // 0x1812255ea: mov r9, rax
    r9 = v7967;

    // 0x1812255f8: sub rax, r14
    rax = v7984;

    // 0x181225610: sub rax, rbx
    rax = v7997;

    // 0x18122562f: mov rax, qword ptr [rbp - 0x48]
    rax = v2859;

    // 0x18122563e: mov rax, rdx
    rax = v7849;

    // 0x18122564a: sub rax, r14
    rax = v8105;

    // 0x18122564d: sub rax, rbx
    rax = v8113;

    // 0x181225650: sub rax, r8
    rax = v8121;

    // 0x181225660: mov rax, qword ptr [rbp - 0x10]
    rax = v6257;

    // 0x18122567a: mov rax, r10
    rax = v7949;

    // 0x18122567d: sub rax, rcx
    rax = v8184;

    // 0x181225680: sub rax, r8
    rax = v8186;

    // 0x181225683: sub rax, rdi
    rax = v8194;

    // 0x18122569d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2805;

    // 0x1812256a4: mov r15, rsi
    r15 = v8222;

    // 0x1812256a7: xor r15, r12
    r15 = t3;

    // 0x1812256aa: imul r15, r12
    r15 = t4;

    // 0x1812256ae: mov rcx, r15
    rcx = v8233;

    // 0x1812256b1: shr rcx, 0x3c
    rcx = t5;

    // 0x1812256b5: mov rdx, r15
    rdx = v8233;

    // 0x1812256b8: shr rdx, 0x20
    rdx = t6;

    // 0x1812256bc: shr rdx, cl
    rdx = t7;

    // 0x1812256bf: xor rdx, r15
    rdx = t8;

    // 0x1812256cc: mov rax, rsi
    rax = v8222;

    // 0x1812256cf: xor rax, r15
    rax = t9;

    // 0x1812256d2: imul rax, r15
    rax = t10;

    // 0x1812256d6: mov rcx, rax
    rcx = v8280;

    // 0x1812256d9: shr rcx, 0x3c
    rcx = t11;

    // 0x1812256dd: mov r13, rax
    r13 = v8280;

    // 0x1812256e0: shr r13, 0x20
    r13 = t12;

    // 0x1812256e4: shr r13, cl
    r13 = t13;

    // 0x1812256e7: imul rdx, r12
    rdx = t14;

    // 0x1812256eb: xor r13, rax
    r13 = t15;

    // 0x1812256ee: imul r13, r15
    r13 = t16;

    // 0x1812256f2: xor r13, rdx
    r13 = t17;

    // 0x1812256ff: mov r12, rsi
    r12 = v8222;

    // 0x181225702: xor r12, rax
    r12 = t18;

    // 0x181225705: imul r12, rax
    r12 = t19;

    // 0x181225709: mov rcx, r12
    rcx = v8342;

    // 0x18122570c: shr rcx, 0x3c
    rcx = t20;

    // 0x181225710: mov r15, r12
    r15 = v8342;

    // 0x181225713: shr r15, 0x20
    r15 = t21;

    // 0x181225717: shr r15, cl
    r15 = t22;

    // 0x181225724: xor rcx, r13
    rcx = t23;

    // 0x181225727: xor r15, r12
    r15 = t24;

    // 0x18122572a: imul r15, rax
    r15 = t25;

    // 0x18122572e: xor r15, rdx
    r15 = t26;

    // 0x18122573b: xor r12, r15
    r12 = t27;

    // 0x18122573e: or r12, rcx
    r12 = t28;

    // 0x18122574b: mov r15, rsi
    r15 = v8222;

    // 0x18122574e: xor r15, rax
    r15 = t29;

    // 0x181225751: imul r15, rax
    r15 = t30;

    // 0x181225755: mov rcx, r15
    rcx = v8425;

    // 0x181225758: shr rcx, 0x3c
    rcx = t31;

    // 0x18122575c: mov r13, r15
    r13 = v8425;

    // 0x18122575f: shr r13, 0x20
    r13 = t32;

    // 0x181225763: shr r13, cl
    r13 = t33;

    // 0x181225766: xor r13, r15
    r13 = t34;

    // 0x181225769: imul r13, rax
    r13 = t35;

    // 0x18122576d: xor r13, rdx
    r13 = t36;

    // 0x18122577a: xor rax, r13
    rax = t37;

    // 0x18122577d: mov r15, qword ptr [rbp - 0x48]
    r15 = v2859;

    // 0x181225781: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2887;

    // 0x18122578c: mov r13, r15
    r13 = v8485;

    // 0x18122578f: or rax, r12
    rax = t38;

    // 0x181225797: sete al
    rax = t39;

    // 0x18122579c: mov r15, rax
    r15 = v8509;

    // 0x18122579f: mov rax, qword ptr [rbp - 0x80]
    rax = v3467;

    // 0x1812257a3: sub rax, rsi
    rax = t40;

    // 0x1812257a6: or r13, r15
    r13 = v8516;

    // 0x1812257ad: mov r12, r15
    r12 = v8516;

    // 0x1812257bb: add rax, rsi
    rax = v8222;

    // 0x1812257cc: xor rsi, r15
    rsi = t41;

    // 0x1812257cf: imul rsi, r15
    rsi = t42;

    // 0x1812257d3: mov rcx, rsi
    rcx = v8591;

    // 0x1812257d6: shr rcx, 0x3c
    rcx = t43;

    // 0x1812257da: mov r13, rsi
    r13 = v8591;

    // 0x1812257dd: shr r13, 0x20
    r13 = t44;

    // 0x1812257e1: shr r13, cl
    r13 = t45;

    // 0x1812257e4: xor r13, rsi
    r13 = t46;

    // 0x1812257e7: imul r13, r15
    r13 = t47;

    // 0x1812257eb: xor r13, rdx
    r13 = t48;

    // 0x1812257f5: add r10, r13
    r10 = t49;

    // 0x1812257f8: sub r10, r14
    r10 = v8649;

    // 0x1812257fb: sub r10, rbx
    r10 = v8657;

    // 0x1812257fe: sub r10, r8
    r10 = v8665;

    // 0x181225801: sub r10, rdi
    r10 = v8673;

    // 0x181225804: sub r10, r9
    r10 = v8681;

    // 0x181225811: add rax, r10
    rax = t50;

    // 0x181225814: add r11, qword ptr [rbp - 0x110]
    r11 = v2792;

    // 0x18122581b: add r11, qword ptr [rbp - 0x138]
    r11 = v8707;

    // 0x181225829: add r11, qword ptr [rbp - 0x130]
    r11 = v8723;

    // 0x181225830: add r11, r8
    r11 = v8731;

    // 0x181225833: add r11, rdi
    r11 = v8739;

    // 0x181225836: add r11, r9
    r11 = v8747;

    // 0x18122584a: add rcx, rax
    rcx = v8765;

    // 0x18122585e: mov r11, qword ptr [rbp - 0x58]
    r11 = v3073;

    // 0x181225866: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7320;

    // 0x18122587c: add rax, rcx
    rax = v8800;

    // 0x18122589b: add rcx, rdx
    rcx = v8826;

    // 0x18122589e: mov rdi, rcx
    rdi = v8836;

    // 0x1812258b4: sub rdx, rdi
    rdx = v8826;

    // 0x1812258b7: add rsi, rdx
    rsi = v8856;

    // 0x1812258bf: add rdi, rsi
    rdi = v8872;

    // 0x1812258c2: add rax, rdi
    rax = v8876;

    // 0x1812258c5: sub rcx, rdi
    rcx = v8836;

    // 0x1812258d6: add rdi, rdx
    rdi = v8856;

    // 0x1812258d9: sub rdi, rsi
    rdi = v8906;

    // 0x1812258dc: mov r8, rdi
    r8 = v8914;

    // 0x1812258e4: sub rcx, r8
    rcx = v8892;

    // 0x1812258f0: add rax, r9
    rax = v8940;

    // 0x1812258f3: sub rdi, r9
    rdi = v8914;

    // 0x18122590c: add r11, qword ptr [rbp - 0xf0]
    r11 = v2818;

    // 0x181225913: add r9, rdx
    r9 = v8856;

    // 0x181225916: add r11, rdx
    r11 = v8970;

    // 0x181225919: sub r9, rsi
    r9 = v8978;

    // 0x18122591c: sub r11, rsi
    r11 = v8986;

    // 0x18122591f: sub r9, r8
    r9 = v8994;

    // 0x181225922: sub r11, r8
    r11 = v9002;

    // 0x181225925: sub r9, rcx
    r9 = v9010;

    // 0x181225928: sub r11, rcx
    r11 = v9018;

    // 0x181225930: add rax, rdi
    rax = v9042;

    // 0x181225933: sub r9, rdi
    r9 = v9026;

    // 0x181225936: mov rcx, r11
    rcx = v9034;

    // 0x181225939: sub rcx, rdi
    rcx = v9062;

    // 0x181225941: add rax, r9
    rax = v9072;

    // 0x181225944: sub rcx, r9
    rcx = v9064;

    // 0x18122594c: mov r9, rcx
    r9 = v9092;

    // 0x181225959: mov r8, qword ptr [rbp - 0x98]
    r8 = v3604;

    // 0x181225960: mov rdi, r8
    rdi = v9100;

    // 0x181225963: xor rdi, rsi
    rdi = v9098;

    // 0x18122596a: mov rcx, rdi
    rcx = v9111;

    // 0x181225971: mov rdx, rdi
    rdx = v9111;

    // 0x18122597b: add r9, rax
    r9 = v9076;

    // 0x181225993: mov rdi, r8
    rdi = v9100;

    // 0x181225996: xor rdi, rsi
    rdi = v9170;

    // 0x18122599d: mov rcx, rdi
    rcx = v9181;

    // 0x1812259a4: mov r13, rdi
    r13 = v9181;

    // 0x1812259d4: mov r15, qword ptr [rbp - 0x100]
    r15 = v3006;

    // 0x1812259db: and esi, r15d
    rsi = t51;

    // 0x1812259de: add esi, esi
    rsi = t52;

    // 0x1812259e0: lea r12d, [rdx + r15]
    r12 = t53;

    // 0x1812259e4: mov r10d, r12d
    r10 = t53;

    // 0x1812259e7: sub r12d, esi
    r12 = t54;

    // 0x1812259ea: mov rsi, r15
    rsi = v9249;

    // 0x1812259ed: shr rsi, 0x1d
    rsi = t55;

    // 0x1812259f1: mov rdi, rdx
    rdi = v9239;

    // 0x1812259f8: and esi, edi
    rsi = t56;

    // 0x1812259fa: mov ebx, r15d
    rbx = t57;

    // 0x181225a02: and ebx, eax
    rbx = t58;

    // 0x181225a04: and r10d, eax
    r10 = t59;

    // 0x181225a07: and r12d, eax
    r12 = t60;

    // 0x181225a0a: mov r9, r15
    r9 = v9249;

    // 0x181225a0d: shr r9, 0x1e
    r9 = t61;

    // 0x181225a11: mov r8, rdx
    r8 = v9239;

    // 0x181225a18: lea r14d, [r8 + r9]
    r14 = t62;

    // 0x181225a1c: and r9d, eax
    r9 = t63;

    // 0x181225a24: seta dil
    rdi = t64;

    // 0x181225a2d: seta bl
    rbx = t65;

    // 0x181225a30: add r14d, edi
    r14 = t66;

    // 0x181225a33: mov r11d, r14d
    r11 = t66;

    // 0x181225a36: sub r14d, esi
    r14 = t67;

    // 0x181225a39: sub r14d, ebx
    r14 = t68;

    // 0x181225a3c: mov eax, r14d
    rax = t68;

    // 0x181225a3f: shl r14, 0x1e
    r14 = t69;

    // 0x181225a43: or r12, r14
    r12 = t70;

    // 0x181225a46: mov r14, r15
    r14 = v9249;

    // 0x181225a49: shr r14, 0x3b
    r14 = t71;

    // 0x181225a4d: mov r10, rdx
    r10 = v9239;

    // 0x181225a54: and r14d, edx
    r14 = t72;

    // 0x181225a5c: and r11d, ecx
    r11 = t73;

    // 0x181225a5f: and eax, ecx
    rax = t74;

    // 0x181225a61: shr r15, 0x3c
    r15 = t75;

    // 0x181225a6c: seta r9b
    r9 = t76;

    // 0x181225a70: add r8d, edi
    r8 = t77;

    // 0x181225a7a: sete r8b
    r8 = t78;

    // 0x181225a7e: and dil, r8b
    rdi = t79;

    // 0x181225a81: or dil, r9b
    rdi = t80;

    // 0x181225a87: seta r8b
    r8 = t81;

    // 0x181225a95: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6620;

    // 0x181225a9c: mov rcx, qword ptr [rbp - 0x150]
    rcx = v6537;

    // 0x181225aa6: add esi, ebx
    rsi = t82;

    // 0x181225aa8: neg esi
    rsi = t83;

    // 0x181225ab0: sete al
    rax = t84;

    // 0x181225ab3: and bl, al
    rbx = t85;

    // 0x181225ab5: or bl, r8b
    rbx = t86;

    // 0x181225ab8: add bl, r14b
    rbx = t87;

    // 0x181225abb: add r10b, r15b
    r10 = t88;

    // 0x181225abe: add r10b, dil
    r10 = t89;

    // 0x181225ac1: sub r10b, bl
    r10 = t90;

    // 0x181225ac4: movzx eax, r10b
    rax = t91;

    // 0x181225ac8: shl rax, 0x3c
    rax = t92;

    // 0x181225ad6: and r12, r10
    r12 = t93;

    // 0x181225ad9: or r12, rax
    r12 = t94;

    // 0x181225ae6: mov rdx, r12
    rdx = v9658;

    // 0x181225ae9: imul rdx, rax
    rdx = t95;

    // 0x181225aef: mov rsi, qword ptr [rbp - 0x140]
    rsi = v7625;

    // 0x181225b0a: mov r8, r12
    r8 = v9658;

    // 0x181225b0d: imul r8, rdi
    r8 = t96;

    // 0x181225b11: mov r9, qword ptr [rbp - 0x78]
    r9 = v2833;

    // 0x181225b15: lea rsi, [r8 + r9]
    rsi = t97;

    // 0x181225b19: imul r9, rax
    r9 = t98;

    // 0x181225b1d: add r9, r8
    r9 = t99;

    // 0x181225b20: or rcx, qword ptr [rbp - 0x50]
    rcx = v9689;

    // 0x181225b28: mov rax, qword ptr [rbp - 0x30]
    rax = v5805;

    // 0x181225b2c: or rax, rcx
    rax = v9715;

    // 0x181225b2f: imul rax, rsi
    rax = v9701;

    // 0x181225b33: sub r9, rax
    r9 = t100;

    // 0x181225b3b: add r9, rax
    r9 = v9742;

    // 0x181225b41: imul rdi, r12
    rdi = t101;

    // 0x181225b45: add rdx, r9
    rdx = t102;

    // 0x181225b48: sub rsi, r9
    rsi = t103;

    // 0x181225b4b: sub rdi, r9
    rdi = t104;

    // 0x181225b4e: mov rax, qword ptr [rbp - 0x28]
    rax = v8050;

    // 0x181225b56: add rdx, rax
    rdx = v9777;

    // 0x181225b59: sub rdi, rax
    rdi = v9793;

    // 0x181225b5c: sub rsi, rax
    rsi = v9785;

    // 0x181225b64: add rdx, rdi
    rdx = v9807;

    // 0x181225b67: sub rsi, rdi
    rsi = v9823;

    // 0x181225b6f: add rsi, rdx
    rsi = v9835;

    // 0x181225b72: mov rax, qword ptr [rbp - 0x158]
    rax = v6879;

    // 0x181225b7d: mov rcx, qword ptr [rbp - 0x160]
    rcx = v6796;

    // 0x181225b84: or rcx, rax
    rcx = v9865;

    // 0x181225b92: or rcx, rax
    rcx = v9883;

    // 0x181225bc7: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2846;

    // 0x181225bce: imul r12, r11
    r12 = t105;

    // 0x181225bdc: imul r11, r9
    r11 = t106;

    // 0x181225be0: add rdi, r11
    rdi = v9939;

    // 0x181225bf3: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2831;

    // 0x181225c06: mov r8, rdx
    r8 = v9966;

    // 0x181225c0d: mov r14, rax
    r14 = v9921;

    // 0x181225c3f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2673;

    // 0x181225c46: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8777;

    // 0x181225c50: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8563;

    // 0x181225c58: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9140;

    // 0x181225c64: mov rcx, r10
    rcx = v10090;

    // 0x181225c67: seta sil
    rsi = t107;

    // 0x181225c92: or r13, rax
    r13 = v10179;

    // 0x181225c9f: mov rax, r13
    rax = v10195;

    // 0x181225ca6: sub r11, rdi
    r11 = v9939;

    // 0x181225ca9: add rax, r11
    rax = t108;

    // 0x181225cb1: add rdi, rax
    rdi = v10226;

    // 0x181225cb4: add r12, rdi
    r12 = v9933;

    // 0x181225cba: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2846;

    // 0x181225cc1: imul r9, rdx
    r9 = t109;

    // 0x181225cc5: sub r9, rdi
    r9 = v10255;

    // 0x181225cd2: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2859;

    // 0x181225ce5: and rdx, 0xffffffffffffff00
    rdx = t110;

    // 0x181225cef: or rdi, rdx
    rdi = t111;

    // 0x181225cfc: imul rsi, rdi
    rsi = t112;

    // 0x181225d00: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5844;

    // 0x181225d0b: mov rdi, r9
    rdi = v10259;

    // 0x181225d0e: mov r15, qword ptr [rbp - 0x50]
    r15 = v4022;

    // 0x181225d12: imul rdi, r15
    rdi = v10334;

    // 0x181225d16: add r12, rdi
    r12 = t113;

    // 0x181225d19: add rsi, r11
    rsi = t114;

    // 0x181225d1c: sub rsi, rax
    rsi = v10350;

    // 0x181225d1f: sub rsi, rdi
    rsi = t115;

    // 0x181225d22: mov r8, rsi
    r8 = v10366;

    // 0x181225d2a: add rbx, r11
    rbx = v10210;

    // 0x181225d2d: sub rbx, rax
    rbx = v10380;

    // 0x181225d30: sub rbx, rdi
    rbx = t116;

    // 0x181225d33: sub rbx, r8
    rbx = v10396;

    // 0x181225d36: mov rdx, qword ptr [rbp - 0x18]
    rdx = v7975;

    // 0x181225d42: add r12, r10
    r12 = v10342;

    // 0x181225d45: sub rsi, r10
    rsi = v10366;

    // 0x181225d48: add r11, r13
    r11 = t117;

    // 0x181225d4b: sub r11, rax
    r11 = v10436;

    // 0x181225d4e: sub r11, rdi
    r11 = t118;

    // 0x181225d51: sub r11, r8
    r11 = v10452;

    // 0x181225d54: add r8, rdi
    r8 = v10338;

    // 0x181225d57: sub r9, r8
    r9 = t119;

    // 0x181225d5a: sub r11, rbx
    r11 = v10460;

    // 0x181225d5d: sub r9, rbx
    r9 = v10476;

    // 0x181225d65: add r12, rsi
    r12 = v10420;

    // 0x181225d68: sub r11, rsi
    r11 = v10484;

    // 0x181225d6b: sub r9, rsi
    r9 = v10492;

    // 0x181225d73: add r12, r11
    r12 = v10504;

    // 0x181225d76: sub r9, r11
    r9 = v10520;

    // 0x181225d7e: add r9, r12
    r9 = v10532;

    // 0x181225d88: mov rax, qword ptr [rbp - 0x68]
    rax = v6275;

    // 0x181225da7: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3604;

    // 0x181225dae: mov rdx, rbx
    rdx = v10602;

    // 0x181225db1: xor rdx, rax
    rdx = v10600;

    // 0x181225db8: mov rcx, rdx
    rcx = v10613;

    // 0x181225dbf: mov rsi, rdx
    rsi = v10613;

    // 0x181225dd3: mov r9, rbx
    r9 = v10602;

    // 0x181225dd6: xor r9, rdi
    r9 = v10642;

    // 0x181225ddd: mov rcx, r9
    rcx = v10653;

    // 0x181225de4: mov r10, r9
    r10 = v10653;

    // 0x181225e1a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2967;

    // 0x181225e21: sub rcx, rbx
    rcx = v10726;

    // 0x181225e2b: mov r12, qword ptr [rbp - 0x40]
    r12 = v7320;

    // 0x181225e2f: mov r13, r12
    r13 = v10747;

    // 0x181225e32: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7647;

    // 0x181225e36: or r13, rdi
    r13 = v10751;

    // 0x181225e3d: sub rdx, rbx
    rdx = v10722;

    // 0x181225e40: sub rdx, r13
    rdx = v10764;

    // 0x181225e88: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3032;

    // 0x181225e8f: sub rcx, rbx
    rcx = v10820;

    // 0x181225ea7: add rsi, r11
    rsi = v10798;

    // 0x181225eb2: sub r11, rsi
    r11 = v10843;

    // 0x181225eb5: add r9, r11
    r9 = v10808;

    // 0x181225eb8: imul r9, r15
    r9 = v10878;

    // 0x181225ec4: sub rax, rbx
    rax = v10792;

    // 0x181225ec7: sub rax, r15
    rax = v10905;

    // 0x181225ed7: mov rax, r9
    rax = v10923;

    // 0x181225edf: add r15, rax
    r15 = v10933;

    // 0x181225ee2: sub r9, rax
    r9 = v10923;

    // 0x181225ef7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5848;

    // 0x181225efb: mov rdx, rcx
    rdx = v10965;

    // 0x181225efe: or rdx, rdi
    rdx = v10967;

    // 0x181225f01: or rdx, r12
    rdx = v10969;

    // 0x181225f39: lea r14, [r12 + rsi]
    r14 = v11021;

    // 0x181225f45: sub r12, r14
    r12 = v11017;

    // 0x181225f52: lea rdi, [r12 + rax]
    rdi = v11048;

    // 0x181225f56: imul rdi, rcx
    rdi = v11050;

    // 0x181225f61: mov rax, qword ptr [rbp - 0x18]
    rax = v7975;

    // 0x181225f65: or rdx, rax
    rdx = v10976;

    // 0x181225f6e: mov r14, r12
    r14 = v11076;

    // 0x181225f75: mov r12, rsi
    r12 = v11094;

    // 0x181225f7f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8149;

    // 0x181225f83: or rdx, rsi
    rdx = v11069;

    // 0x181225f86: mov rdi, rbx
    rdi = v10602;

    // 0x181225f91: add rbx, r15
    rbx = v10937;

    // 0x181225fa5: mov rbx, rax
    rbx = v11067;

    // 0x181225fac: sub r9, rbx
    r9 = v10945;

    // 0x181225faf: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8050;

    // 0x181225fbf: sub r15, rax
    r15 = v11171;

    // 0x181225fc6: mov rax, r14
    rax = v11092;

    // 0x181225fc9: sub rax, r12
    rax = v11224;

    // 0x181225fe1: sub rax, r14
    rax = v11226;

    // 0x181225ff5: mov rcx, rsi
    rcx = v11111;

    // 0x181226003: mov rax, qword ptr [rbp - 0x20]
    rax = v8528;

    // 0x181226007: or rcx, rax
    rcx = v11305;

    // 0x181226012: or r8, rcx
    r8 = v11325;

    // 0x18122601f: imul rcx, r8
    rcx = v11339;

    // 0x181226038: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2673;

    // 0x181226047: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v2952;

    // 0x18122604e: sub rdi, rcx
    rdi = t120;

    // 0x181226055: add rdi, rcx
    rdi = v11372;

    // 0x181226060: mov r14, qword ptr [rbp - 0x88]
    r14 = v10728;

    // 0x181226067: sub r14, r13
    r14 = v11405;

    // 0x18122606a: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11122;

    // 0x18122606e: add rdi, r10
    rdi = v10816;

    // 0x181226071: sub r14, r10
    r14 = v11407;

    // 0x181226074: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3058;

    // 0x18122607b: mov rax, qword ptr [rbp - 0x78]
    rax = v9715;

    // 0x18122609b: mov r13, rax
    r13 = v11437;

    // 0x1812260a6: add r8, rax
    r8 = v11451;

    // 0x1812260a9: mov rsi, r8
    rsi = v11466;

    // 0x1812260ac: mov r10, qword ptr [rbp - 0x30]
    r10 = v5805;

    // 0x1812260d0: or r10, qword ptr [rbp - 0x18]
    r10 = v7975;

    // 0x1812260d4: mov rax, qword ptr [rbp - 0x28]
    rax = v8050;

    // 0x1812260d8: or r10, rax
    r10 = v11522;

    // 0x1812260db: or r10, qword ptr [rbp - 0x10]
    r10 = v11307;

    // 0x1812260e3: add r14, rdi
    r14 = v11417;

    // 0x1812260fc: mov rcx, qword ptr [rbp - 0x190]
    rcx = v2980;

    // 0x181226103: imul r14, rcx
    r14 = t121;

    // 0x181226107: or rdx, rax
    rdx = v11113;

    // 0x18122610a: imul rdx, rcx
    rdx = v11565;

    // 0x18122611b: imul rcx, rdx
    rcx = t122;

    // 0x18122611f: add rcx, r14
    rcx = t123;

    // 0x181226122: imul rdx, r10
    rdx = t124;

    // 0x181226126: add rdx, qword ptr [rbp - 0x198]
    rdx = t125;

    // 0x18122612d: mov r14, qword ptr [rbp - 0x20]
    r14 = v8528;

    // 0x181226135: add rdx, rcx
    rdx = v11595;

    // 0x181226140: mov rax, qword ptr [rbp - 0x1b0]
    rax = v2993;

    // 0x181226147: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3501;

    // 0x181226155: add rcx, rax
    rcx = v11640;

    // 0x181226160: mov rax, qword ptr [rbp - 0x178]
    rax = v3484;

    // 0x181226167: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3006;

    // 0x18122616e: sub rax, rcx
    rax = t126;

    // 0x181226175: add rax, rcx
    rax = v11677;

    // 0x181226180: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3019;

    // 0x181226187: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3518;

    // 0x18122618e: sub rcx, rax
    rcx = t127;

    // 0x181226195: add rcx, rax
    rcx = v11710;

    // 0x1812261a0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11135;

    // 0x1812261a7: add rcx, qword ptr [rbp - 0x68]
    rcx = v11199;

    // 0x1812261ab: mov rax, qword ptr [rbp - 0x90]
    rax = v10822;

    // 0x1812261b2: sub rax, rbx
    rax = v11755;

    // 0x1812261b5: sub rax, r9
    rax = v11757;

    // 0x1812261b8: add rcx, r15
    rcx = v11220;

    // 0x1812261bb: sub rax, r15
    rax = v11765;

    // 0x1812261c2: add rax, rcx
    rax = v11773;

    // 0x1812261cd: mov rax, qword ptr [rbp - 0x1c0]
    rax = v3045;

    // 0x1812261d4: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3450;

    // 0x1812261db: sub rcx, rax
    rcx = t128;

    // 0x1812261e2: add rcx, rax
    rcx = v11812;

    // 0x1812261fa: mov r10, qword ptr [rbp - 0x108]
    r10 = v3058;

    // 0x181226213: add r13, rax
    r13 = v11858;

    // 0x181226216: mov r9, qword ptr [rbp - 0xe0]
    r9 = v7849;

    // 0x181226220: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11500;

    // 0x181226227: sub r9, rdi
    r9 = v11878;

    // 0x181226237: mov rbx, r9
    rbx = v11888;

    // 0x18122623a: mov r9, qword ptr [rbp - 0x18]
    r9 = v7975;

    // 0x181226242: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11451;

    // 0x181226246: sub rdx, rsi
    rdx = v11914;

    // 0x18122624d: add rsi, r9
    rsi = v11924;

    // 0x181226250: add r13, rsi
    r13 = v11928;

    // 0x181226253: sub r8, rsi
    r8 = v11466;

    // 0x18122625a: add r10, rdx
    r10 = v11916;

    // 0x18122625d: sub r10, r9
    r10 = v11956;

    // 0x181226260: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8050;

    // 0x181226268: add r13, r8
    r13 = v11974;

    // 0x18122626b: sub r10, r8
    r10 = v11964;

    // 0x181226273: add r10, r13
    r10 = v11978;

    // 0x18122627e: sub rbx, rax
    rbx = v11906;

    // 0x181226299: sub r11, rdi
    r11 = v12039;

    // 0x18122629c: sub r11, rax
    r11 = v12047;

    // 0x18122629f: mov r8, qword ptr [rbp - 0x110]
    r8 = v2792;

    // 0x1812262a6: sub r11, rcx
    r11 = v12055;

    // 0x1812262b9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10985;

    // 0x1812262c0: add rdx, r8
    rdx = v12063;

    // 0x1812262c3: add rdx, qword ptr [rbp - 0x80]
    rdx = v12093;

    // 0x1812262cb: add rdx, rdi
    rdx = v12109;

    // 0x1812262ce: add rdx, rax
    rdx = v12117;

    // 0x1812262d1: add rdx, rcx
    rdx = v12125;

    // 0x1812262e5: add rax, rsi
    rax = v12143;

    // 0x181226310: add rax, qword ptr [rbp - 0xd0]
    rax = t129;

    // 0x18122631f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2831;

    // 0x181226336: add rcx, rax
    rcx = v12221;

    // 0x181226341: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v11290;

    // 0x181226348: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11259;

    // 0x18122634c: sub rcx, rsi
    rcx = v12250;

    // 0x181226360: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11000;

    // 0x181226364: add rcx, rdx
    rcx = v12209;

    // 0x181226367: add rcx, qword ptr [rbp - 0x38]
    rcx = v12276;

    // 0x181226372: add rcx, qword ptr [rbp - 0xa8]
    rcx = v12292;

    // 0x181226379: add rcx, qword ptr [rbp - 0x70]
    rcx = v12300;

    // 0x18122637d: add rcx, rsi
    rcx = v12308;

    // 0x181226380: add rcx, rax
    rcx = v12316;

    // 0x18122639e: pop rbp
    rbp = v2057;

    // 0x1808620f4: mov rbp, rsp
    rbp = v12363;

    // 0x1808620f7: sub rsp, 0x1d8
    rsp = 0x7fff001fec58;

    // 0x1808620fe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v12155;

    // 0x180862113: mov r14, rax
    r14 = v12389;

    // 0x180862130: mov rax, qword ptr [r12 + 0x38]
    rax = v10118;

    // 0x180862157: mov rdi, rax
    rdi = v12458;

    // 0x18086215a: xor rdi, rsi
    rdi = v12460;

    // 0x180862161: mov rcx, rdi
    rcx = v12471;

    // 0x180862168: mov rdx, rdi
    rdx = v12471;

    // 0x180862183: mov rdi, rax
    rdi = v12458;

    // 0x180862186: xor rdi, rsi
    rdi = v12511;

    // 0x18086218d: mov rcx, rdi
    rcx = v12522;

    // 0x180862194: mov r8, rdi
    r8 = v12522;

    // 0x1808621bf: mov r8, rax
    r8 = v12458;

    // 0x1808621c2: xor r8, rsi
    r8 = v12578;

    // 0x1808621c9: mov rcx, r8
    rcx = v12589;

    // 0x1808621d0: mov r9, r8
    r9 = v12589;

    // 0x1808621da: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x180862203: xor rax, rdi
    rax = v12654;

    // 0x18086220a: mov rcx, rax
    rcx = v12663;

    // 0x180862211: mov r8, rax
    r8 = v12663;

    // 0x180862229: mov r15, r13
    r15 = v12701;

    // 0x180862258: mov r9, qword ptr [rbp - 0x28]
    r9 = v12426;

    // 0x18086225c: imul r15, r9
    r15 = v12763;

    // 0x18086228b: mov r14, rdi
    r14 = v12828;

    // 0x180862336: sub rcx, rdx
    rcx = v13108;

    // 0x18086233c: add rax, rdx
    rax = v13124;

    // 0x18086233f: imul rcx, r9
    rcx = v13116;

    // 0x180862346: mov rdx, rax
    rdx = v13144;

    // 0x18086234d: mov rcx, qword ptr [r12]
    rcx = v10092;

    // 0x180862358: mov rcx, qword ptr [r12 + 8]
    rcx = v10105;

    // 0x180862364: mov rcx, qword ptr [r12 + 0x78]
    rcx = v9855;

    // 0x180862370: mov rcx, qword ptr [r12 + 0x80]
    rcx = v10552;

    // 0x18086237f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v11355;

    // 0x18086238e: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x18086239d: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v11386;

    // 0x1808623ac: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1808623b8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v11542;

    // 0x1808623c7: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v11656;

    // 0x1808623d6: mov rcx, qword ptr [r12 + 0x120]
    rcx = v11691;

    // 0x1808623e2: mov rcx, qword ptr [r12 + 0x170]
    rcx = v11793;

    // 0x1808623f1: mov rcx, qword ptr [r12 + 0x190]
    rcx = v11998;

    // 0x180862400: mov rax, qword ptr [rbp - 8]
    rax = v12798;

    // 0x180862404: mov rax, qword ptr [r15 + rax]
    rax = v11451;

    // 0x180862444: mov rcx, rax
    rcx = v13425;

    // 0x180862455: mov r8, rcx
    r8 = v13432;

    // 0x180862889: mov rax, qword ptr [rbp - 0x88]
    rax = v13230;

    // 0x180862890: sub rcx, rax
    rcx = t130;

    // 0x180862893: mov r13, qword ptr [rbp - 0x20]
    r13 = v13089;

    // 0x18086289f: sub rdx, rax
    rdx = t131;

    // 0x1808628a2: sub rdx, rcx
    rdx = v15244;

    // 0x1808628a5: add rcx, rax
    rcx = v15226;

    // 0x1808628a8: mov r15, qword ptr [rbp - 0x28]
    r15 = v12426;

    // 0x1808628ac: imul rdx, r15
    rdx = v15252;

    // 0x1808628b0: mov rsi, qword ptr [rbp - 0x110]
    rsi = v13336;

    // 0x1808628c2: mov r14, qword ptr [rbp - 0x60]
    r14 = v12454;

    // 0x1808628cd: mov r8, rsi
    r8 = v15274;

    // 0x1808628d0: mov r11, rsi
    r11 = v15274;

    // 0x1808628ff: or rax, r8
    rax = v15364;

    // 0x180862905: mov r8, r11
    r8 = v15300;

    // 0x180862918: mov r11, qword ptr [rbp - 0x48]
    r11 = v13144;

    // 0x180862924: seta cl
    rcx = t132;

    // 0x18086292a: sete dl
    rdx = t133;

    // 0x18086294b: or rax, rcx
    rax = v15450;

    // 0x180862955: sub rcx, rax
    rcx = v15473;

    // 0x180862960: sub rdx, rax
    rdx = v15487;

    // 0x180862963: add rax, rcx
    rax = v15483;

    // 0x180862966: sub rdx, rcx
    rdx = v15489;

    // 0x180862977: mov r9, rdi
    r9 = v15413;

    // 0x180862990: imul rdx, r15
    rdx = v15505;

    // 0x1808629a1: mov r10, r9
    r10 = v15524;

    // 0x1808629d6: mov r12, r11
    r12 = v15404;

    // 0x180862a5d: mov r13, qword ptr [rbp - 0x40]
    r13 = v12385;

    // 0x180862a71: mov r10, qword ptr [rbp - 0x18]
    r10 = v12828;

    // 0x180862a7d: mov r8, qword ptr [rbp - 0x20]
    r8 = v13089;

    // 0x180862a85: sub rcx, rdx
    rcx = v15913;

    // 0x180862a8f: add rax, rdx
    rax = v15935;

    // 0x180862a92: imul rcx, r15
    rcx = v15927;

    // 0x180862aec: mov rdx, r10
    rdx = v15909;

    // 0x180862b0a: imul rax, qword ptr [rbp - 0x98]
    rax = t134;

    // 0x180862b16: and eax, 1
    rax = t135;

    // 0x180862b1d: mov rcx, r8
    rcx = v15921;

    // 0x180862b20: or rcx, rax
    rcx = v16133;

    // 0x180862b23: imul rdx, rcx
    rdx = t136;

    // 0x180862b27: mov rsi, rcx
    rsi = v16153;

    // 0x180862b2a: mov rax, qword ptr [rbp - 0x38]
    rax = v12763;

    // 0x180862b2e: sub rax, rdx
    rax = t137;

    // 0x180862b31: add rdx, qword ptr [rbp - 8]
    rdx = t138;

    // 0x180862b35: mov r8, r15
    r8 = v15268;

    // 0x180862b38: imul rax, r15
    rax = v16168;

    // 0x180862b54: mov r14, r13
    r14 = v15890;

    // 0x180862b57: mov r13, qword ptr [rbp - 0x70]
    r13 = v13256;

    // 0x180862b7a: imul rdx, rsi
    rdx = t139;

    // 0x180862b7e: mov r15, rsi
    r15 = v16164;

    // 0x180862b8f: sub rcx, rdx
    rcx = t140;

    // 0x180862b95: add rax, rdx
    rax = t141;

    // 0x180862b98: imul rcx, r8
    rcx = v16284;

    // 0x180862b9c: add rax, rcx
    rax = t142;

    // 0x180862bb7: mov r8, rdx
    r8 = v16322;

    // 0x180862bc1: mov rcx, r8
    rcx = v16335;

    // 0x180862bc8: mov rax, r8
    rax = v16335;

    // 0x180862be3: mov r8, rdx
    r8 = v16322;

    // 0x180862bed: mov rcx, r8
    rcx = v16386;

    // 0x180862bf4: mov r9, r8
    r9 = v16386;

    // 0x180862c1f: mov r10, rdx
    r10 = v16322;

    // 0x180862c29: mov rcx, r10
    rcx = v16453;

    // 0x180862c30: mov r8, r10
    r8 = v16453;

    // 0x180862c4e: mov r10, rdx
    r10 = v16322;

    // 0x180862c58: mov rcx, r10
    rcx = v16511;

    // 0x180862c5f: mov r11, r10
    r11 = v16511;

    // 0x180862cb0: mov r8, rdx
    r8 = v16322;

    // 0x180862cb7: mov r9, rdx
    r9 = v16322;

    // 0x180862d45: mov rdx, r15
    rdx = v16253;

    // 0x180862d48: or rdx, rsi
    rdx = v16876;

    // 0x180862d4f: imul rdx, rdi
    rdx = t143;

    // 0x180862d53: mov r12, qword ptr [rbp - 8]
    r12 = v16257;

    // 0x180862d5a: sub rcx, rdx
    rcx = t144;

    // 0x180862d60: add rax, rdx
    rax = t145;

    // 0x180862d63: mov r14, qword ptr [rbp - 0x28]
    r14 = v12426;

    // 0x180862d67: imul rcx, r14
    rcx = v16901;

    // 0x180862d6b: add rax, rcx
    rax = t146;

    // 0x180862d78: mov r11, qword ptr [rbp - 0xa0]
    r11 = v16190;

    // 0x180862d7f: mov rdx, r11
    rdx = v16941;

    // 0x180862d89: mov rcx, rdx
    rcx = v16952;

    // 0x180862d90: mov rdi, rdx
    rdi = v16952;

    // 0x180862da7: mov r10, r11
    r10 = v16941;

    // 0x180862db1: mov rcx, r10
    rcx = v16999;

    // 0x180862db8: mov rdx, r10
    rdx = v16999;

    // 0x180862dbf: shr rdx, cl
    rdx = v17014;

    // 0x180862dd0: mov rsi, rdx
    rsi = v17039;

    // 0x180862ddd: mov r9, r11
    r9 = v16941;

    // 0x180862de0: mov rdx, r11
    rdx = v16941;

    // 0x180862dea: mov rcx, r9
    rcx = v17065;

    // 0x180862df1: mov r10, r9
    r10 = v17065;

    // 0x180862e08: mov r11, rcx
    r11 = v17096;

    // 0x180862e3e: mov r13, qword ptr [rbp - 0x40]
    r13 = v12385;

    // 0x180862e64: mov r10, rdx
    r10 = v17056;

    // 0x180862e6e: mov rcx, r10
    rcx = v17213;

    // 0x180862e75: mov r11, r10
    r11 = v17213;

    // 0x180862ebd: mov r11, r15
    r11 = v16253;

    // 0x180862ec0: or r11, rax
    r11 = v17322;

    // 0x180862ec3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16218;

    // 0x180862ecb: imul rax, r11
    rax = t147;

    // 0x180862ed2: sub r8, rax
    r8 = t148;

    // 0x180862ed9: add rdi, rax
    rdi = t149;

    // 0x180862edc: imul r8, r14
    r8 = v17347;

    // 0x180862ee0: add rdi, r8
    rdi = t150;

    // 0x180862efe: mov rax, rdx
    rax = v17331;

    // 0x180862f1b: mov rax, rcx
    rax = v17385;

    // 0x180862f1e: mov r15, rcx
    r15 = v17385;

    // 0x180862f28: mov rcx, rax
    rcx = v17429;

    // 0x180862f2f: mov rdi, rax
    rdi = v17429;

    // 0x180862f46: mov r14, r15
    r14 = v17420;

    // 0x180862f50: mov rcx, r14
    rcx = v17476;

    // 0x180862f57: mov r12, r14
    r12 = v17476;

    // 0x180862f97: mov rbx, r15
    rbx = v17420;

    // 0x180862fa8: mov rcx, rbx
    rcx = v17589;

    // 0x180862faf: mov r14, rbx
    r14 = v17589;

    // 0x180862fe6: mov r14, r15
    r14 = v17420;

    // 0x180862ff0: mov rcx, r14
    rcx = v17676;

    // 0x180862ff7: mov r15, r14
    r15 = v17676;

    // 0x18086301d: mov r15, rbx
    r15 = v17740;

    // 0x18086302f: mov rcx, rsi
    rcx = v17554;

    // 0x180863032: or rcx, r11
    rcx = t151;

    // 0x180863035: mov r11, rbx
    r11 = v17746;

    // 0x18086303b: or rcx, r11
    rcx = t152;

    // 0x180863048: mov r14, r13
    r14 = v17167;

    // 0x18086304e: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v12618;

    // 0x180863055: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13256;

    // 0x18086305f: imul r10, rcx
    r10 = t153;

    // 0x180863066: sub rbx, r10
    rbx = t154;

    // 0x180863073: add r11, rbx
    r11 = t155;

    // 0x180863079: add r8, r10
    r8 = t156;

    // 0x18086307c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12426;

    // 0x180863080: imul r11, rbx
    r11 = v17837;

    // 0x180863084: add r8, r11
    r8 = t157;

    // 0x1808630b6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16218;

    // 0x1808630be: imul r11, rcx
    r11 = t158;

    // 0x1808630c2: mov rsi, qword ptr [rbp - 8]
    rsi = v16257;

    // 0x1808630c9: sub r10, r11
    r10 = t159;

    // 0x1808630cf: add r8, r11
    r8 = t160;

    // 0x1808630d2: imul r10, rbx
    r10 = v17927;

    // 0x1808630d6: add r8, r10
    r8 = t161;

    // 0x180863104: imul rdx, rcx
    rdx = t162;

    // 0x18086310b: sub r8, rdx
    r8 = t163;

    // 0x180863111: add rax, rdx
    rax = t164;

    // 0x180863114: imul r8, rbx
    r8 = v18008;

    // 0x180863118: mov rdx, rbx
    rdx = v17861;

    // 0x18086311b: add rax, r8
    rax = t165;

    // 0x180863153: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v13178;

    // 0x18086315a: mov r10, rsi
    r10 = v18096;

    // 0x18086315d: xor r10, r8
    r10 = t166;

    // 0x180863160: imul r10, r8
    r10 = t167;

    // 0x180863164: mov rcx, r10
    rcx = v18107;

    // 0x180863167: shr rcx, 0x3c
    rcx = t168;

    // 0x18086316b: mov r14, r10
    r14 = v18107;

    // 0x18086316e: shr r14, 0x20
    r14 = t169;

    // 0x180863172: shr r14, cl
    r14 = t170;

    // 0x18086317f: mov rbx, rsi
    rbx = v18096;

    // 0x180863182: mov r13, rsi
    r13 = v18096;

    // 0x180863185: xor rbx, r11
    rbx = t171;

    // 0x180863188: imul rbx, r11
    rbx = t172;

    // 0x18086318c: mov rcx, rbx
    rcx = v18149;

    // 0x18086318f: shr rcx, 0x3c
    rcx = t173;

    // 0x180863193: mov rsi, rbx
    rsi = v18149;

    // 0x180863196: shr rsi, 0x20
    rsi = t174;

    // 0x18086319a: shr rsi, cl
    rsi = t175;

    // 0x18086319d: xor r14, r10
    r14 = t176;

    // 0x1808631a0: imul r14, r8
    r14 = t177;

    // 0x1808631a4: xor rsi, rbx
    rsi = t178;

    // 0x1808631a7: imul rsi, r11
    rsi = t179;

    // 0x1808631b5: mov r10, r13
    r10 = v18140;

    // 0x1808631b8: xor r10, r8
    r10 = t180;

    // 0x1808631bb: imul r10, r8
    r10 = t181;

    // 0x1808631bf: mov rcx, r10
    rcx = v18211;

    // 0x1808631c2: shr rcx, 0x3c
    rcx = t182;

    // 0x1808631c6: mov r11, r10
    r11 = v18211;

    // 0x1808631c9: shr r11, 0x20
    r11 = t183;

    // 0x1808631cd: shr r11, cl
    r11 = t184;

    // 0x1808631d0: xor r11, r10
    r11 = t185;

    // 0x1808631d3: imul r11, r8
    r11 = t186;

    // 0x1808631d7: imul rax, rdx
    rax = v18086;

    // 0x1808631e2: xor r14, rsi
    r14 = t187;

    // 0x1808631f6: add rax, r14
    rax = t188;

    // 0x1808631f9: mov rdx, rax
    rdx = v18286;

    // 0x1808631fc: xor r11, rsi
    r11 = t189;

    // 0x18086320e: sete bl
    rbx = t190;

    // 0x18086321b: mov r10, r13
    r10 = v18140;

    // 0x18086321e: xor r10, r8
    r10 = t191;

    // 0x180863221: imul r10, r8
    r10 = t192;

    // 0x180863225: mov rcx, r10
    rcx = v18333;

    // 0x180863228: shr rcx, 0x3c
    rcx = t193;

    // 0x18086322c: mov r11, r10
    r11 = v18333;

    // 0x18086322f: shr r11, 0x20
    r11 = t194;

    // 0x180863233: shr r11, cl
    r11 = t195;

    // 0x180863236: xor r11, r10
    r11 = t196;

    // 0x180863239: imul r11, r8
    r11 = t197;

    // 0x18086323d: xor r11, rsi
    r11 = t198;

    // 0x180863252: sete al
    rax = t199;

    // 0x180863255: and eax, ebx
    rax = t200;

    // 0x180863267: mov r10, r13
    r10 = v18140;

    // 0x18086326a: xor r10, r8
    r10 = t201;

    // 0x18086326d: imul r10, r8
    r10 = t202;

    // 0x180863271: mov rcx, r10
    rcx = v18420;

    // 0x180863274: shr rcx, 0x3c
    rcx = t203;

    // 0x180863278: mov r11, r10
    r11 = v18420;

    // 0x18086327b: shr r11, 0x20
    r11 = t204;

    // 0x18086327f: shr r11, cl
    r11 = t205;

    // 0x180863282: xor r11, r10
    r11 = t206;

    // 0x180863285: imul r11, r8
    r11 = t207;

    // 0x180863289: xor r11, rsi
    r11 = t208;

    // 0x18086329e: sete sil
    rsi = t209;

    // 0x1808632a8: and eax, esi
    rax = t210;

    // 0x1808632ae: imul rdx, rax
    rdx = t211;

    // 0x1808632c6: mov r8, qword ptr [rbp - 0x100]
    r8 = v17420;

    // 0x1808632d4: mov rcx, r8
    rcx = v18538;

    // 0x1808632db: mov r9, r8
    r9 = v18538;

    // 0x1808632f9: mov rax, r9
    rax = v18585;

    // 0x1808632fc: sub rax, rdx
    rax = t212;

    // 0x180863310: add r9, rax
    r9 = t213;

    // 0x18086331d: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v16190;

    // 0x18086332b: mov rcx, rsi
    rcx = v18645;

    // 0x180863332: mov r8, rsi
    r8 = v18645;

    // 0x18086334b: mov rcx, r15
    rcx = v18567;

    // 0x180863352: lea rax, [rdx + rcx]
    rax = v18507;

    // 0x180863356: mov r10, rcx
    r10 = v18705;

    // 0x180863360: sub r8, rax
    r8 = t214;

    // 0x18086336d: add rdi, r8
    rdi = t215;

    // 0x180863370: mov rdx, qword ptr [rbp - 0x38]
    rdx = v17304;

    // 0x180863374: mov r12, rdx
    r12 = v18742;

    // 0x18086337b: add rax, r12
    rax = v18709;

    // 0x18086337e: neg rax
    rax = t216;

    // 0x180863381: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16852;

    // 0x180863385: mov r8, rcx
    r8 = v18766;

    // 0x180863395: sub r9, r12
    r9 = v18626;

    // 0x180863398: sub r9, r10
    r9 = v18794;

    // 0x18086339b: sub r9, r8
    r9 = v18802;

    // 0x1808633a8: sub rdi, r12
    rdi = v18734;

    // 0x1808633b2: sub rdi, r8
    rdi = v18840;

    // 0x1808633b5: sub rdi, r9
    rdi = v18859;

    // 0x1808633c7: sub rax, rcx
    rax = v18758;

    // 0x1808633ca: sub rax, rdi
    rax = v18892;

    // 0x1808633d7: add r11, rax
    r11 = t217;

    // 0x1808633da: imul r11, qword ptr [rbp - 0x50]
    r11 = t218;

    // 0x1808633df: sub rax, r11
    rax = t219;

    // 0x1808633ec: add r10, rax
    r10 = t220;

    // 0x1808633f4: sub rax, r10
    rax = v18922;

    // 0x180863401: add rbx, rax
    rbx = t221;

    // 0x18086340e: mov r14, r13
    r14 = v18140;

    // 0x180863411: mov rax, r13
    rax = v18140;

    // 0x180863414: xor rax, r15
    rax = t222;

    // 0x180863417: imul rax, r15
    rax = t223;

    // 0x18086341b: mov rcx, rax
    rcx = v18975;

    // 0x18086341e: shr rcx, 0x3c
    rcx = t224;

    // 0x180863422: mov r13, rax
    r13 = v18975;

    // 0x180863425: shr r13, 0x20
    r13 = t225;

    // 0x180863429: shr r13, cl
    r13 = t226;

    // 0x180863436: mov rdx, r14
    rdx = v18964;

    // 0x180863439: xor rdx, r8
    rdx = t227;

    // 0x18086343c: imul rdx, r8
    rdx = t228;

    // 0x180863440: mov rcx, rdx
    rcx = v19015;

    // 0x180863443: shr rcx, 0x3c
    rcx = t229;

    // 0x180863447: mov rsi, rdx
    rsi = v19015;

    // 0x18086344a: shr rsi, 0x20
    rsi = t230;

    // 0x18086344e: shr rsi, cl
    rsi = t231;

    // 0x180863451: xor r13, rax
    r13 = t232;

    // 0x180863454: imul r13, r15
    r13 = t233;

    // 0x180863458: xor rsi, rdx
    rsi = t234;

    // 0x18086345b: imul rsi, r8
    rsi = t235;

    // 0x18086345f: xor r13, rsi
    r13 = t236;

    // 0x18086346c: xor r15, r13
    r15 = t237;

    // 0x180863479: mov rdx, r14
    rdx = v18964;

    // 0x18086347c: xor rdx, rax
    rdx = t238;

    // 0x18086347f: imul rdx, rax
    rdx = t239;

    // 0x180863483: mov rcx, rdx
    rcx = v19093;

    // 0x180863486: shr rcx, 0x3c
    rcx = t240;

    // 0x18086348a: mov r8, rdx
    r8 = v19093;

    // 0x18086348d: shr r8, 0x20
    r8 = t241;

    // 0x180863491: shr r8, cl
    r8 = t242;

    // 0x180863494: xor r8, rdx
    r8 = t243;

    // 0x180863497: imul r8, rax
    r8 = t244;

    // 0x18086349b: xor r8, rsi
    r8 = t245;

    // 0x1808634a8: xor r13, r8
    r13 = t246;

    // 0x1808634b5: mov rdx, r14
    rdx = v18964;

    // 0x1808634b8: xor rdx, rax
    rdx = t247;

    // 0x1808634bb: imul rdx, rax
    rdx = t248;

    // 0x1808634bf: mov rcx, rdx
    rcx = v19160;

    // 0x1808634c2: shr rcx, 0x3c
    rcx = t249;

    // 0x1808634c6: mov r8, rdx
    r8 = v19160;

    // 0x1808634c9: shr r8, 0x20
    r8 = t250;

    // 0x1808634cd: shr r8, cl
    r8 = t251;

    // 0x1808634d0: or r13, r15
    r13 = t252;

    // 0x1808634d3: xor r8, rdx
    r8 = t253;

    // 0x1808634d6: imul r8, rax
    r8 = t254;

    // 0x1808634da: xor r8, rsi
    r8 = t255;

    // 0x1808634e7: xor rax, r8
    rax = t256;

    // 0x1808634ea: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12385;

    // 0x1808634ee: mov rcx, qword ptr [rbp - 0x28]
    rcx = v12426;

    // 0x1808634f4: imul rbx, rdx
    rbx = v18954;

    // 0x1808634f8: mov r15, rdx
    r15 = v19227;

    // 0x1808634ff: or rax, r13
    rax = t257;

    // 0x180863507: sete al
    rax = t258;

    // 0x18086350a: and eax, ecx
    rax = t259;

    // 0x18086350c: mov r8, rax
    r8 = v19263;

    // 0x180863519: xor r14, rax
    r14 = t260;

    // 0x18086351c: imul r14, rax
    r14 = t261;

    // 0x180863520: mov rcx, r14
    rcx = v19281;

    // 0x180863523: shr rcx, 0x3c
    rcx = t262;

    // 0x180863527: mov r13, r14
    r13 = v19281;

    // 0x18086352a: shr r13, 0x20
    r13 = t263;

    // 0x18086352e: shr r13, cl
    r13 = t264;

    // 0x180863531: xor r13, r14
    r13 = t265;

    // 0x180863534: imul r13, rax
    r13 = t266;

    // 0x180863538: xor r13, rsi
    r13 = t267;

    // 0x180863542: mov rax, r13
    rax = v19321;

    // 0x180863545: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v18507;

    // 0x18086354c: sub rax, rdx
    rax = t268;

    // 0x18086354f: sub rax, r12
    rax = v19343;

    // 0x180863552: mov rsi, qword ptr [rbp - 0x138]
    rsi = v18705;

    // 0x180863559: sub rax, rsi
    rax = v19351;

    // 0x18086355c: sub rax, qword ptr [rbp - 0x130]
    rax = v19361;

    // 0x180863563: sub rax, r9
    rax = v19369;

    // 0x180863566: sub rax, rdi
    rax = v19377;

    // 0x180863569: sub rax, r11
    rax = t269;

    // 0x18086356c: sub rax, r10
    rax = v19393;

    // 0x18086356f: sub rax, rbx
    rax = t270;

    // 0x18086357c: add rcx, rax
    rcx = t271;

    // 0x18086357f: mov rax, rdx
    rax = v19341;

    // 0x180863582: add rax, qword ptr [rbp - 0x128]
    rax = t272;

    // 0x180863589: add rax, rsi
    rax = v19429;

    // 0x18086358c: add rax, r12
    rax = v19437;

    // 0x18086358f: add rax, qword ptr [rbp - 0x140]
    rax = v19445;

    // 0x180863596: add rax, rdi
    rax = v19453;

    // 0x180863599: add rax, r11
    rax = t273;

    // 0x18086359c: add rax, r10
    rax = v19469;

    // 0x18086359f: add rax, rbx
    rax = t274;

    // 0x1808635a2: imul rcx, r8
    rcx = t275;

    // 0x1808635a6: mov r14, r8
    r14 = v19270;

    // 0x1808635ad: add rax, rcx
    rax = t276;

    // 0x1808635c1: mov rax, qword ptr [rbp - 0xb8]
    rax = v16070;

    // 0x1808635c8: mov rsi, rax
    rsi = v19531;

    // 0x1808635cf: mov rbx, qword ptr [rbp - 0x60]
    rbx = v12454;

    // 0x1808635d3: add rbx, rsi
    rbx = v19535;

    // 0x1808635d6: mov rdi, rbx
    rdi = v19541;

    // 0x1808635d9: imul rdi, qword ptr [rbp - 0x30]
    rdi = t277;

    // 0x1808635ec: mov r9, rax
    r9 = v19531;

    // 0x1808635ef: sub rdx, rdi
    rdx = t278;

    // 0x1808635f2: mov rax, rdx
    rax = v19563;

    // 0x1808635f5: mov r13, qword ptr [rbp - 0x10]
    r13 = v18567;

    // 0x1808635fd: add rdi, rax
    rdi = v19551;

    // 0x180863607: sub rcx, rdi
    rcx = t279;

    // 0x18086360a: mov r8, rcx
    r8 = v19598;

    // 0x180863612: add rax, r8
    rax = v19608;

    // 0x180863615: sub rdx, rax
    rdx = v19563;

    // 0x180863634: add rax, rdi
    rax = t280;

    // 0x180863637: lea r9, [rdi + r8]
    r9 = v19579;

    // 0x18086363b: sub r10, r9
    r10 = t281;

    // 0x18086363e: sub rbx, r9
    rbx = t282;

    // 0x180863641: neg r9
    r9 = t283;

    // 0x18086364d: add rax, r11
    rax = v19640;

    // 0x180863650: sub rcx, r11
    rcx = v19598;

    // 0x180863665: sub r11, rdi
    r11 = t284;

    // 0x180863668: add r11, rsi
    r11 = t285;

    // 0x18086366b: sub r11, r8
    r11 = v19710;

    // 0x18086366e: sub rdx, r9
    rdx = v19620;

    // 0x180863671: sub r10, r9
    r10 = v19650;

    // 0x180863674: sub rbx, r9
    rbx = v19658;

    // 0x180863677: sub r11, r9
    r11 = v19718;

    // 0x18086367f: add rax, rdx
    rax = v19680;

    // 0x180863682: sub rcx, rdx
    rcx = v19688;

    // 0x180863685: sub r10, rdx
    r10 = v19734;

    // 0x180863688: mov rsi, rbx
    rsi = v19742;

    // 0x18086368b: sub rsi, rdx
    rsi = v19786;

    // 0x18086368e: sub r11, rdx
    r11 = v19750;

    // 0x180863696: add rax, rcx
    rax = v19762;

    // 0x180863699: sub r10, rcx
    r10 = v19778;

    // 0x18086369c: sub rsi, rcx
    rsi = v19788;

    // 0x18086369f: sub r11, rcx
    r11 = v19796;

    // 0x1808636a2: imul r10, qword ptr [rbp - 0x50]
    r10 = t286;

    // 0x1808636a7: add rax, r10
    rax = t287;

    // 0x1808636aa: sub rsi, r10
    rsi = t288;

    // 0x1808636ad: sub r11, r10
    r11 = t289;

    // 0x1808636b5: add rax, rsi
    rax = v19844;

    // 0x1808636b8: sub r11, rsi
    r11 = v19860;

    // 0x1808636bb: or r14, r15
    r14 = t290;

    // 0x1808636c2: imul r11, r14
    r11 = t291;

    // 0x1808636d0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v16190;

    // 0x1808636d7: mov rdi, r8
    rdi = v19912;

    // 0x1808636e1: mov rcx, rdi
    rcx = v19923;

    // 0x1808636e8: mov rdx, rdi
    rdx = v19923;

    // 0x1808636f2: add r11, rax
    r11 = t292;

    // 0x18086370d: mov rsi, r8
    rsi = v19912;

    // 0x180863717: mov rcx, rsi
    rcx = v19993;

    // 0x18086371e: mov rdi, rsi
    rdi = v19993;

    // 0x180863725: shr rdi, cl
    rdi = v20008;

    // 0x180863756: mov rdx, qword ptr [rbp - 0x58]
    rdx = v13295;

    // 0x18086375a: and eax, edx
    rax = t293;

    // 0x18086375c: add eax, eax
    rax = t294;

    // 0x18086375e: lea r9d, [r8 + rdx]
    r9 = t295;

    // 0x180863762: mov rcx, rdx
    rcx = v20072;

    // 0x180863765: mov edi, r9d
    rdi = t295;

    // 0x180863768: sub r9d, eax
    r9 = t296;

    // 0x18086376b: mov r10, rdx
    r10 = v20072;

    // 0x18086376e: shr r10, 0x1d
    r10 = t297;

    // 0x180863772: mov rax, r8
    rax = v20062;

    // 0x180863779: and r10d, eax
    r10 = t298;

    // 0x18086377c: mov rax, qword ptr [rbp - 0x90]
    rax = v13191;

    // 0x1808637a3: add r13, rax
    r13 = v20133;

    // 0x1808637a6: mov eax, ecx
    rax = t299;

    // 0x1808637ad: and eax, ebx
    rax = t300;

    // 0x1808637af: and edi, ebx
    rdi = t301;

    // 0x1808637b1: and r9d, ebx
    r9 = t302;

    // 0x1808637b4: mov r15, rcx
    r15 = v20094;

    // 0x1808637b7: mov rdx, rcx
    rdx = v20094;

    // 0x1808637ba: shr r15, 0x1e
    r15 = t303;

    // 0x1808637be: mov r14, r8
    r14 = v20062;

    // 0x1808637c5: lea r12d, [r14 + r15]
    r12 = t304;

    // 0x1808637c9: and r15d, ebx
    r15 = t305;

    // 0x1808637d0: seta bl
    rbx = t306;

    // 0x1808637d9: seta r11b
    r11 = t307;

    // 0x1808637dd: add r12d, ebx
    r12 = t308;

    // 0x1808637e0: mov edi, r12d
    rdi = t308;

    // 0x1808637e3: sub r12d, r10d
    r12 = t309;

    // 0x1808637e6: sub r12d, r11d
    r12 = t310;

    // 0x1808637e9: mov ecx, r12d
    rcx = t310;

    // 0x1808637ec: shl r12, 0x1e
    r12 = t311;

    // 0x1808637f0: or r9, r12
    r9 = t312;

    // 0x1808637f3: mov rax, rdx
    rax = v20190;

    // 0x1808637f6: shr rdx, 0x3b
    rdx = t313;

    // 0x1808637fa: mov r12, r8
    r12 = v20062;

    // 0x180863801: and edx, r8d
    rdx = t314;

    // 0x18086380a: and edi, r8d
    rdi = t315;

    // 0x18086380d: and ecx, r8d
    rcx = t316;

    // 0x180863810: mov r8, rax
    r8 = v20298;

    // 0x180863813: shr r8, 0x3c
    r8 = t317;

    // 0x18086381e: seta r15b
    r15 = t318;

    // 0x180863822: add r14d, ebx
    r14 = t319;

    // 0x18086382c: sete r14b
    r14 = t320;

    // 0x180863830: and bl, r14b
    rbx = t321;

    // 0x180863833: or bl, r15b
    rbx = t322;

    // 0x180863838: seta r14b
    r14 = t323;

    // 0x180863846: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v17877;

    // 0x18086384d: mov rax, qword ptr [rbp - 0xb0]
    rax = v18038;

    // 0x180863857: add r10d, r11d
    r10 = t324;

    // 0x18086385a: neg r10d
    r10 = t325;

    // 0x180863864: sete dil
    rdi = t326;

    // 0x180863868: and r11b, dil
    r11 = t327;

    // 0x18086386b: or r11b, r14b
    r11 = t328;

    // 0x18086386e: add r11b, dl
    r11 = t329;

    // 0x180863871: add r12b, r8b
    r12 = t330;

    // 0x180863874: add r12b, bl
    r12 = t331;

    // 0x180863877: sub r12b, r11b
    r12 = t332;

    // 0x18086387a: movzx eax, r12b
    rax = t333;

    // 0x18086387e: shl rax, 0x3c
    rax = t334;

    // 0x18086388c: and r9, rcx
    r9 = t335;

    // 0x18086388f: add r9, rax
    r9 = t336;

    // 0x180863892: mov r8, rsi
    r8 = v20141;

    // 0x180863895: mov r11, qword ptr [rbp - 0x90]
    r11 = v13191;

    // 0x18086389c: sub r8, r11
    r8 = t337;

    // 0x18086389f: add r8, r9
    r8 = t338;

    // 0x1808638a2: mov rax, r8
    rax = v20533;

    // 0x1808638aa: add r13, rax
    r13 = v20151;

    // 0x1808638ad: sub rsi, rax
    rsi = v20141;

    // 0x1808638b0: mov rcx, rsi
    rcx = v20555;

    // 0x1808638b8: add rax, rcx
    rax = v20565;

    // 0x1808638bb: sub r8, rax
    r8 = v20533;

    // 0x1808638c8: imul r9, r11
    r9 = t339;

    // 0x1808638cc: add r9, rsi
    r9 = v20587;

    // 0x1808638cf: sub r9, rcx
    r9 = v20591;

    // 0x1808638db: add r13, rax
    r13 = v20547;

    // 0x1808638de: mov r10, rsi
    r10 = v20555;

    // 0x1808638e1: sub r10, rax
    r10 = v20621;

    // 0x1808638ee: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12385;

    // 0x180863902: xor rdi, qword ptr [rbp - 0x58]
    rdi = t340;

    // 0x180863906: sub rsi, r11
    rsi = t337;

    // 0x180863909: add rsi, rdi
    rsi = t341;

    // 0x18086390c: sub rsi, rcx
    rsi = v20667;

    // 0x18086390f: sub r8, r9
    r8 = v20577;

    // 0x180863912: sub rsi, r9
    rsi = v20675;

    // 0x18086391a: add r13, r8
    r13 = v20613;

    // 0x18086391d: sub r10, r8
    r10 = v20623;

    // 0x180863920: sub rsi, r8
    rsi = v20691;

    // 0x180863923: mov rax, r10
    rax = v20711;

    // 0x18086392e: add r13, rax
    r13 = v20703;

    // 0x180863931: sub rsi, rax
    rsi = v20719;

    // 0x180863934: sub r10, rax
    r10 = v20711;

    // 0x180863937: imul rsi, qword ptr [rbp - 0x68]
    rsi = v20741;

    // 0x18086393c: add r13, rsi
    r13 = t342;

    // 0x18086393f: sub r10, rsi
    r10 = t343;

    // 0x180863942: imul r10, qword ptr [rbp - 0x28]
    r10 = t344;

    // 0x180863947: add r10, r13
    r10 = t345;

    // 0x18086395e: mov rbx, qword ptr [rbp - 0x80]
    rbx = v16117;

    // 0x180863962: sub rbx, r8
    rbx = t346;

    // 0x18086396f: add rbx, rax
    rbx = t347;

    // 0x180863972: mov rcx, rbx
    rcx = v20821;

    // 0x180863975: imul rcx, qword ptr [rbp - 0x30]
    rcx = t348;

    // 0x180863990: add rcx, r8
    rcx = t349;

    // 0x180863997: sub rax, rcx
    rax = t350;

    // 0x1808639a4: add r10, rax
    r10 = t351;

    // 0x1808639c5: mov r11, qword ptr [rbp - 0x10]
    r11 = v18567;

    // 0x1808639cd: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v12618;

    // 0x1808639e6: mov r12, rdi
    r12 = v20914;

    // 0x1808639f3: mov r9, rax
    r9 = v20900;

    // 0x180863a02: mov r14, qword ptr [rbp - 0xd8]
    r14 = v17877;

    // 0x180863a0d: mov r15, qword ptr [rbp - 0x148]
    r15 = v18251;

    // 0x180863a6c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v20831;

    // 0x180863a73: lea r12, [r9 + r11]
    r12 = v21127;

    // 0x180863a77: neg r12
    r12 = t352;

    // 0x180863a7a: mov rax, r12
    rax = v21131;

    // 0x180863a7d: sub rax, r8
    rax = t353;

    // 0x180863a8d: add rdx, rax
    rdx = t354;

    // 0x180863a90: mov rcx, rdx
    rcx = v21159;

    // 0x180863a98: sub r12, rcx
    r12 = v21131;

    // 0x180863a9b: mov rax, r12
    rax = v21173;

    // 0x180863aa3: sub rdx, rcx
    rdx = v21159;

    // 0x180863aa6: sub rdx, rax
    rdx = v21187;

    // 0x180863aa9: mov r14, r12
    r14 = v21173;

    // 0x180863aac: add r12, rbx
    r12 = t355;

    // 0x180863ab3: sub r10, rbx
    r10 = v20881;

    // 0x180863ab6: sub r10, rax
    r10 = v21215;

    // 0x180863abe: sub rdx, r10
    rdx = v21195;

    // 0x180863aca: sub r14, rdi
    r14 = v21203;

    // 0x180863acd: sub r14, rdx
    r14 = v21249;

    // 0x180863ad0: imul r14, qword ptr [rbp - 0x50]
    r14 = t356;

    // 0x180863ad5: sub r12, rax
    r12 = v21205;

    // 0x180863ad8: sub r12, r10
    r12 = v21269;

    // 0x180863adb: sub r12, rdx
    r12 = v21277;

    // 0x180863ade: sub r12, r14
    r12 = t357;

    // 0x180863af7: sub r13, r9
    r13 = t358;

    // 0x180863afa: mov rsi, r9
    rsi = v21127;

    // 0x180863afd: sub r13, r11
    r13 = v21322;

    // 0x180863b00: sub r13, rcx
    r13 = v21332;

    // 0x180863b03: sub r13, rax
    r13 = v21340;

    // 0x180863b06: sub r13, r10
    r13 = v21348;

    // 0x180863b09: sub r13, rdx
    r13 = v21356;

    // 0x180863b0c: sub r13, r14
    r13 = t359;

    // 0x180863b0f: sub r13, r12
    r13 = v21372;

    // 0x180863b1c: add r9, r13
    r9 = t360;

    // 0x180863b1f: mov r13, qword ptr [rbp - 0x98]
    r13 = v13204;

    // 0x180863b26: sub r13, r8
    r13 = t361;

    // 0x180863b29: sub r13, rsi
    r13 = t362;

    // 0x180863b2c: sub r13, r11
    r13 = v21408;

    // 0x180863b2f: sub r13, rcx
    r13 = v21416;

    // 0x180863b32: sub r13, rax
    r13 = v21424;

    // 0x180863b35: sub r13, r10
    r13 = v21432;

    // 0x180863b38: imul r9, qword ptr [rbp - 0x68]
    r9 = v21390;

    // 0x180863b3d: sub r13, rdx
    r13 = v21440;

    // 0x180863b40: sub r13, r14
    r13 = t363;

    // 0x180863b43: sub r13, r12
    r13 = v21460;

    // 0x180863b46: sub r13, r9
    r13 = t364;

    // 0x180863b49: add r13, r15
    r13 = t365;

    // 0x180863b4c: add rbx, qword ptr [rbp - 0x58]
    rbx = v20852;

    // 0x180863b50: add rbx, rdi
    rbx = v21492;

    // 0x180863b53: add rbx, rdx
    rbx = v21500;

    // 0x180863b56: add rbx, r14
    rbx = t366;

    // 0x180863b59: add rbx, r12
    rbx = v21516;

    // 0x180863b5c: add rbx, r9
    rbx = t367;

    // 0x180863b69: add rax, rbx
    rax = t368;

    // 0x180863b6c: imul r13, qword ptr [rbp - 0x28]
    r13 = t369;

    // 0x180863b71: add rax, r13
    rax = t370;

    // 0x180863b88: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v13473;

    // 0x180863b9d: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v13355;

    // 0x180863bab: mov rsi, rdx
    rsi = v21612;

    // 0x180863bb1: mov rdx, rcx
    rdx = v21632;

    // 0x180863bb8: or r9, rdx
    r9 = v21642;

    // 0x180863bda: or r9, rax
    r9 = v21690;

    // 0x180863be7: mov r14, qword ptr [rbp - 0xe0]
    r14 = v13217;

    // 0x180863bfc: mov r8, r9
    r8 = v21706;

    // 0x180863c03: add rax, r8
    rax = v21725;

    // 0x180863c06: mov r11, rax
    r11 = v21729;

    // 0x180863c09: mov r12, qword ptr [rbp - 0x30]
    r12 = v18489;

    // 0x180863c1f: sub rdi, r11
    rdi = v21747;

    // 0x180863c22: mov rdx, rdi
    rdx = v21751;

    // 0x180863c2a: add r11, rdx
    r11 = v21761;

    // 0x180863c34: sub rsi, r11
    rsi = v21780;

    // 0x180863c37: mov rcx, rsi
    rcx = v21784;

    // 0x180863c3a: mov r15, qword ptr [rbp - 0x38]
    r15 = v17304;

    // 0x180863c42: add rdx, rcx
    rdx = v21796;

    // 0x180863c45: sub rdi, rdx
    rdi = v21751;

    // 0x180863c64: add r10, r11
    r10 = v21765;

    // 0x180863c6b: sub rbx, rdx
    rbx = v21824;

    // 0x180863c6e: sub rax, rdx
    rax = v21729;

    // 0x180863c74: mov r13, qword ptr [rbp - 0x48]
    r13 = v16852;

    // 0x180863c80: add r10, r9
    r10 = v21868;

    // 0x180863c83: sub rsi, r9
    rsi = v21784;

    // 0x180863c86: mov r9, r14
    r9 = v21715;

    // 0x180863c89: sub r9, r11
    r9 = v21886;

    // 0x180863c8c: add r9, r8
    r9 = v21725;

    // 0x180863c8f: sub r9, rcx
    r9 = v21896;

    // 0x180863c92: sub rdi, rdx
    rdi = v21808;

    // 0x180863c95: sub rbx, rdx
    rbx = v21838;

    // 0x180863c98: sub rax, rdx
    rax = v21846;

    // 0x180863c9b: sub r9, rdx
    r9 = v21904;

    // 0x180863c9e: mov r14, qword ptr [rbp - 8]
    r14 = v18776;

    // 0x180863ca6: add r10, rdi
    r10 = v21946;

    // 0x180863ca9: sub rsi, rdi
    rsi = v21878;

    // 0x180863cac: sub rbx, rdi
    rbx = v21920;

    // 0x180863caf: sub rax, rdi
    rax = v21928;

    // 0x180863cb2: sub r9, rdi
    r9 = v21936;

    // 0x180863cba: add r10, rsi
    r10 = v21990;

    // 0x180863cbd: sub rbx, rsi
    rbx = v21966;

    // 0x180863cc0: sub rax, rsi
    rax = v21974;

    // 0x180863cc3: sub r9, rsi
    r9 = v21982;

    // 0x180863ccb: add r10, rbx
    r10 = v22026;

    // 0x180863cce: sub rax, rbx
    rax = v22010;

    // 0x180863cd1: sub r9, rbx
    r9 = v22018;

    // 0x180863cd4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13089;

    // 0x180863cdc: add r10, rax
    r10 = v22056;

    // 0x180863cdf: sub r9, rax
    r9 = v22046;

    // 0x180863ce2: mov r11, qword ptr [rbp - 0x60]
    r11 = v19888;

    // 0x180863cea: add r9, r10
    r9 = v22060;

    // 0x180863cfe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v13308;

    // 0x180863d09: add rax, qword ptr [rbp - 0x88]
    rax = v13230;

    // 0x180863d10: mov rsi, qword ptr [rbp - 0x150]
    rsi = v17652;

    // 0x180863d1e: mov rdi, qword ptr [rbp - 0x160]
    rdi = v17746;

    // 0x180863d28: mov rsi, qword ptr [rbp - 0x168]
    rsi = v17284;

    // 0x180863d4b: mov rcx, rdx
    rcx = v22054;

    // 0x180863d4e: or rcx, r11
    rcx = v22076;

    // 0x180863d5b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16117;

    // 0x180863d5f: not dl
    rdx = t371;

    // 0x180863d65: movzx edx, dl
    rdx = t372;

    // 0x180863d68: and edx, dword ptr [rbp - 0xec]
    rdx = t373;

    // 0x180863d6e: and edx, dword ptr [rbp - 0xf0]
    rdx = t374;

    // 0x180863d74: and r11d, edx
    r11 = t375;

    // 0x180863d77: mov r9, r13
    r9 = v21862;

    // 0x180863d8d: and r11d, edx
    r11 = t376;

    // 0x180863d90: and r11d, esi
    r11 = t377;

    // 0x180863d93: or r11, rcx
    r11 = t378;

    // 0x180863d96: imul r11, rax
    r11 = t379;

    // 0x180863da4: mov rdx, qword ptr [rbp - 0x180]
    rdx = v17244;

    // 0x180863dab: mov rcx, rdx
    rcx = v22276;

    // 0x180863db5: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v13243;

    // 0x180863dbc: imul rax, r8
    rax = t380;

    // 0x180863dc0: sub r8, rdx
    r8 = t381;

    // 0x180863dc3: mov r10, rdx
    r10 = v22276;

    // 0x180863dc6: mov rdx, r8
    rdx = v22297;

    // 0x180863dc9: imul rdx, r12
    rdx = t382;

    // 0x180863dcd: sub rcx, rdx
    rcx = t383;

    // 0x180863dd0: mov r9, qword ptr [rbp - 0x10]
    r9 = v18567;

    // 0x180863dd8: add rcx, rdx
    rcx = v22309;

    // 0x180863ddb: sub rax, rcx
    rax = t384;

    // 0x180863dde: sub rax, r10
    rax = t385;

    // 0x180863de1: lea rbx, [rcx + r10]
    rbx = t386;

    // 0x180863de5: sub r8, rcx
    r8 = t387;

    // 0x180863de8: neg rcx
    rcx = t388;

    // 0x180863deb: mov rdi, r15
    rdi = v21794;

    // 0x180863df2: add rbx, rcx
    rbx = v22351;

    // 0x180863df5: sub r8, rcx
    r8 = v22353;

    // 0x180863df8: sub rax, rcx
    rax = v22343;

    // 0x180863dfb: mov rcx, r13
    rcx = v21862;

    // 0x180863e02: add rbx, rcx
    rbx = v22375;

    // 0x180863e05: sub rax, rcx
    rax = v22391;

    // 0x180863e08: sub r8, rcx
    r8 = v22383;

    // 0x180863e0f: add rbx, rax
    rbx = v22405;

    // 0x180863e12: sub r8, rax
    r8 = v22421;

    // 0x180863e15: mov rax, qword ptr [rbp - 0x40]
    rax = v12385;

    // 0x180863e1d: mov rcx, rax
    rcx = v22458;

    // 0x180863e20: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v16190;

    // 0x180863e27: mov rax, rdx
    rax = v22468;

    // 0x180863e44: mov r12, qword ptr [rbp - 0x1c8]
    r12 = v13269;

    // 0x180863e4b: sub r14, r12
    r14 = v22490;

    // 0x180863e56: sub rdx, r10
    rdx = v22468;

    // 0x180863e5d: add r9, rdi
    r9 = v22518;

    // 0x180863e60: sub r14, r9
    r14 = v22496;

    // 0x180863e71: sub rax, r9
    rax = v22540;

    // 0x180863e77: mov r15, r13
    r15 = v21862;

    // 0x180863e7e: sub r9, r12
    r9 = v22552;

    // 0x180863e81: add r9, qword ptr [rbp - 0x110]
    r9 = v13336;

    // 0x180863e88: sub r14, r13
    r14 = v22530;

    // 0x180863e90: add rdi, r13
    rdi = v22562;

    // 0x180863e93: sub rdx, rdi
    rdx = v22510;

    // 0x180863e96: sub rdx, r14
    rdx = v22602;

    // 0x180863e99: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18822;

    // 0x180863ea1: sub r9, r13
    r9 = v22574;

    // 0x180863ea4: sub r9, r14
    r9 = v22624;

    // 0x180863ea7: sub r9, rdx
    r9 = v22632;

    // 0x180863eaa: mov r12, qword ptr [rbp - 0x108]
    r12 = v16253;

    // 0x180863eb5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v19888;

    // 0x180863eb9: or r12, rsi
    r12 = t389;

    // 0x180863ebc: or r12, rcx
    r12 = v22656;

    // 0x180863ebf: imul r8, r12
    r8 = t390;

    // 0x180863ec3: add r8, rbx
    r8 = t391;

    // 0x180863ec6: sub rax, r13
    rax = v22544;

    // 0x180863ec9: add rdi, r10
    rdi = v22508;

    // 0x180863ecc: sub rax, r14
    rax = v22682;

    // 0x180863ecf: add rdi, r14
    rdi = v22590;

    // 0x180863ed2: sub rax, rdx
    rax = v22698;

    // 0x180863ed5: add rdi, rdx
    rdi = v22620;

    // 0x180863ed8: sub rax, r9
    rax = v22714;

    // 0x180863edb: add rdi, r9
    rdi = v22650;

    // 0x180863ee2: add rdi, rax
    rdi = v22746;

    // 0x180863ee5: mov r14, qword ptr [rbp - 0x30]
    r14 = v18489;

    // 0x180863ee9: mov eax, r14d
    rax = t210;

    // 0x180863eec: mov r9, qword ptr [rbp - 0x38]
    r9 = v17304;

    // 0x180863ef0: or eax, r9d
    rax = t210;

    // 0x180863ef3: or eax, dword ptr [rbp - 0x10]
    rax = t210;

    // 0x180863efa: and eax, r10d
    rax = t392;

    // 0x180863f09: mov r15, r9
    r15 = v22762;

    // 0x180863f11: or rdx, r12
    rdx = t393;

    // 0x180863f1e: imul r9, rdx
    r9 = t394;

    // 0x180863f2c: add r12, r9
    r12 = t395;

    // 0x180863f2f: imul r12, qword ptr [rbp - 0x1d0]
    r12 = t396;

    // 0x180863f37: mov rdx, qword ptr [rbp - 8]
    rdx = v18776;

    // 0x180863f3b: or rdx, rcx
    rdx = v22618;

    // 0x180863f3e: or rax, rdx
    rax = v22781;

    // 0x180863f41: mov rsi, qword ptr [rbp - 0x88]
    rsi = v22146;

    // 0x180863f48: add r11, rsi
    r11 = v22270;

    // 0x180863f4b: mov rcx, qword ptr [rbp - 0x100]
    rcx = v17420;

    // 0x180863f55: imul rax, rsi
    rax = t397;

    // 0x180863f59: add rcx, rax
    rcx = t398;

    // 0x180863f5c: mov r9, qword ptr [rbp - 0x118]
    r9 = v13308;

    // 0x180863f63: sub r9, rcx
    r9 = t399;

    // 0x180863f66: mov rdx, r9
    rdx = v22899;

    // 0x180863f69: imul rdx, qword ptr [rbp - 0x50]
    rdx = t400;

    // 0x180863f6e: add rax, rdx
    rax = t401;

    // 0x180863f71: sub rsi, rax
    rsi = t402;

    // 0x180863f79: mov rax, qword ptr [rbp - 0xd8]
    rax = v17877;

    // 0x180863f80: sub rax, rcx
    rax = t399;

    // 0x180863f83: sub rax, rdx
    rax = t403;

    // 0x180863f86: sub rax, rsi
    rax = v22943;

    // 0x180863f89: add rsi, rdx
    rsi = v22909;

    // 0x180863f8c: sub r9, rsi
    r9 = t404;

    // 0x180863f8f: add rsi, rcx
    rsi = t405;

    // 0x180863f92: imul rax, qword ptr [rbp - 0x68]
    rax = v22951;

    // 0x180863f97: sub r9, rax
    r9 = t406;

    // 0x180863f9a: add rsi, rax
    rsi = t407;

    // 0x180863f9d: imul r9, qword ptr [rbp - 0x28]
    r9 = t408;

    // 0x180863fa2: add rsi, r9
    rsi = t409;

    // 0x180863fa5: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v15515;

    // 0x180863faf: mov rdx, qword ptr [rbp - 0x198]
    rdx = v15580;

    // 0x180863fbe: mov r10, rdx
    r10 = v23019;

    // 0x180863fe2: mov r10, r9
    r10 = v23090;

    // 0x180863fe8: mov r9, rdx
    r9 = v23110;

    // 0x180864009: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v19510;

    // 0x180864010: lea rcx, [rdx + rcx + 0x947b]
    rcx = t410;

    // 0x18086401c: mov r10, qword ptr [rbp - 0x120]
    r10 = v11359;

    // 0x180864026: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v19952;

    // 0x180864031: mov rcx, qword ptr [rbp - 0x90]
    rcx = v20781;

    // 0x18086403c: mov rcx, qword ptr [rbp - 0x98]
    rcx = v21554;

    // 0x18086404a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v22082;

    // 0x180864091: or rbx, rax
    rbx = v23305;

    // 0x1808640ba: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v13321;

    // 0x1808640cf: mov rsi, rbx
    rsi = v23321;

    // 0x1808640d6: add rax, rsi
    rax = v23356;

    // 0x1808640d9: mov r8, rax
    r8 = v23360;

    // 0x1808640dc: imul r8, r14
    r8 = t411;

    // 0x1808640e0: mov rdi, rsi
    rdi = v23356;

    // 0x1808640e3: sub rdi, r8
    rdi = t412;

    // 0x1808640e6: add rdx, rdi
    rdx = t413;

    // 0x1808640e9: mov rdi, rdx
    rdi = v23384;

    // 0x1808640ec: mov r9, qword ptr [rbp - 0x10]
    r9 = v18567;

    // 0x1808640f4: add r8, rdi
    r8 = v23370;

    // 0x1808640fe: sub rcx, r8
    rcx = t414;

    // 0x180864101: mov r9, rcx
    r9 = v23419;

    // 0x180864108: add rdi, r9
    rdi = v23429;

    // 0x18086410b: sub rdx, rdi
    rdx = v23384;

    // 0x18086412a: add rdi, r8
    rdi = t415;

    // 0x18086412d: lea rbx, [r8 + r9]
    rbx = v23400;

    // 0x180864131: sub r14, rbx
    r14 = t416;

    // 0x180864134: sub rax, rbx
    rax = t417;

    // 0x180864137: neg rbx
    rbx = t418;

    // 0x18086413a: mov r11, qword ptr [rbp - 0x48]
    r11 = v16852;

    // 0x180864146: add rdi, r15
    rdi = v23461;

    // 0x180864149: sub rcx, r15
    rcx = v23419;

    // 0x18086414c: mov r15, r13
    r15 = v23346;

    // 0x18086414f: sub r15, r8
    r15 = t419;

    // 0x180864152: add r15, rsi
    r15 = t420;

    // 0x180864155: sub r15, r9
    r15 = v23529;

    // 0x180864158: sub rdx, rbx
    rdx = v23441;

    // 0x18086415b: sub r14, rbx
    r14 = v23471;

    // 0x18086415e: sub rax, rbx
    rax = v23479;

    // 0x180864161: sub r15, rbx
    r15 = v23537;

    // 0x180864164: mov rbx, qword ptr [rbp - 8]
    rbx = v18776;

    // 0x18086416c: add rdi, rdx
    rdi = v23503;

    // 0x18086416f: sub rcx, rdx
    rcx = v23511;

    // 0x180864172: sub r14, rdx
    r14 = v23553;

    // 0x180864175: sub rax, rdx
    rax = v23561;

    // 0x180864178: sub r15, rdx
    r15 = v23569;

    // 0x180864180: add rdi, rcx
    rdi = v23583;

    // 0x180864183: sub r14, rcx
    r14 = v23599;

    // 0x180864186: sub rax, rcx
    rax = v23607;

    // 0x180864189: sub r15, rcx
    r15 = v23615;

    // 0x18086418c: mov r13, qword ptr [rbp - 0x50]
    r13 = v16133;

    // 0x180864190: imul r14, r13
    r14 = t421;

    // 0x180864194: add rdi, r14
    rdi = t422;

    // 0x180864197: sub rax, r14
    rax = t423;

    // 0x18086419a: sub r15, r14
    r15 = t424;

    // 0x18086419d: mov r12, qword ptr [rbp - 0x20]
    r12 = v13089;

    // 0x1808641a5: add rdi, rax
    rdi = v23665;

    // 0x1808641a8: sub r15, rax
    r15 = v23681;

    // 0x1808641ab: imul r15, qword ptr [rbp - 0x60]
    r15 = t425;

    // 0x1808641b0: add r15, rdi
    r15 = t426;

    // 0x1808641c4: add rax, qword ptr [rbp - 0x190]
    rax = t427;

    // 0x1808641cb: mov r10, qword ptr [rbp - 0x30]
    r10 = v18489;

    // 0x1808641cf: imul rax, r10
    rax = t428;

    // 0x1808641d3: mov rdx, qword ptr [rbp - 0x188]
    rdx = v18585;

    // 0x1808641da: sub rdx, rax
    rdx = t429;

    // 0x1808641e7: add rsi, rdx
    rsi = t430;

    // 0x1808641f4: imul rdi, r10
    rdi = t431;

    // 0x1808641f8: movabs rcx, 0x44d8d683ba80006e
    rcx = 0x44d8d683ba80006e;

    // 0x180864202: lea rdx, [rdi + rcx]
    rdx = t432;

    // 0x180864206: mov r8, qword ptr [rbp - 0x10]
    r8 = v18567;

    // 0x18086420a: imul rdx, r8
    rdx = 0x0;

    // 0x180864212: add rax, r8
    rax = v23746;

    // 0x180864215: sub rsi, r8
    rsi = v23762;

    // 0x180864218: mov r8, rax
    r8 = v23790;

    // 0x18086421b: neg r8
    r8 = t433;

    // 0x18086421e: mov r9, r11
    r9 = v23495;

    // 0x180864221: imul r9, r8
    r9 = 0x0;

    // 0x180864225: sub rsi, r9
    rsi = v23798;

    // 0x18086422c: lea rbx, [r9 + rsi]
    rbx = 0x0;

    // 0x180864230: sub r8, rbx
    r8 = v23808;

    // 0x18086423d: add r14, r8
    r14 = t434;

    // 0x180864240: imul r14, r13
    r14 = t435;

    // 0x180864244: sub r8, r14
    r8 = t436;

    // 0x180864251: add r15, r8
    r15 = t437;

    // 0x180864254: mov r8, qword ptr [rbp - 0xc0]
    r8 = v19321;

    // 0x18086425b: sub r8, rax
    r8 = t438;

    // 0x18086425e: sub r8, r9
    r8 = v23878;

    // 0x180864261: sub r8, rsi
    r8 = v23886;

    // 0x180864264: imul r15, r12
    r15 = 0x0;

    // 0x180864268: sub r8, r14
    r8 = t439;

    // 0x18086426b: sub r8, r15
    r8 = v23906;

    // 0x180864278: add rsi, r8
    rsi = t440;

    // 0x1803c466b: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1803c4670;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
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
    *(uint8_t*)0x7fff001fee7f = t448;
    *(uint8_t*)0x7fff001fee7e = t449;
    *(uint8_t*)0x7fff001fee7d = t450;
    *(uint8_t*)0x7fff001fee7c = t451;
    *(uint8_t*)0x7fff001fee7b = t452;
    *(uint8_t*)0x7fff001fee7a = t453;
    *(uint8_t*)0x7fff001fee79 = t454;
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
    *(uint8_t*)0x7fff001fee27 = t455;
    *(uint8_t*)0x7fff001fee26 = t456;
    *(uint8_t*)0x7fff001fee25 = t457;
    *(uint8_t*)0x7fff001fee24 = t458;
    *(uint8_t*)0x7fff001fee23 = t459;
    *(uint8_t*)0x7fff001fee22 = t460;
    *(uint8_t*)0x7fff001fee21 = t461;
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
    *(uint8_t*)0x7fff001feebf = t462;
    *(uint8_t*)0x7fff001feebe = t463;
    *(uint8_t*)0x7fff001feebd = t464;
    *(uint8_t*)0x7fff001feebc = t465;
    *(uint8_t*)0x7fff001feebb = t466;
    *(uint8_t*)0x7fff001feeba = t467;
    *(uint8_t*)0x7fff001feeb9 = t468;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t469;
    *(uint8_t*)0x7fff001feec6 = t470;
    *(uint8_t*)0x7fff001feec5 = t471;
    *(uint8_t*)0x7fff001feec4 = t472;
    *(uint8_t*)0x7fff001feec3 = t473;
    *(uint8_t*)0x7fff001feec2 = t474;
    *(uint8_t*)0x7fff001feec1 = t475;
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
    *(uint8_t*)0x7fff001feee7 = t476;
    *(uint8_t*)0x7fff001feee6 = t477;
    *(uint8_t*)0x7fff001feee5 = t478;
    *(uint8_t*)0x7fff001feee4 = t479;
    *(uint8_t*)0x7fff001feee3 = t480;
    *(uint8_t*)0x7fff001feee2 = t481;
    *(uint8_t*)0x7fff001feee1 = t482;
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
    *(uint8_t*)0x7fff001feeff = t483;
    *(uint8_t*)0x7fff001feefe = t484;
    *(uint8_t*)0x7fff001feefd = t485;
    *(uint8_t*)0x7fff001feefc = t486;
    *(uint8_t*)0x7fff001feefb = t487;
    *(uint8_t*)0x7fff001feefa = t488;
    *(uint8_t*)0x7fff001feef9 = t489;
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
    *(uint8_t*)0x7fff001fef0f = t490;
    *(uint8_t*)0x7fff001fef0e = t491;
    *(uint8_t*)0x7fff001fef0d = t492;
    *(uint8_t*)0x7fff001fef0c = t493;
    *(uint8_t*)0x7fff001fef0b = t494;
    *(uint8_t*)0x7fff001fef0a = t495;
    *(uint8_t*)0x7fff001fef09 = t496;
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
    *(uint8_t*)0x7fff001fef37 = t497;
    *(uint8_t*)0x7fff001fef36 = t498;
    *(uint8_t*)0x7fff001fef35 = t499;
    *(uint8_t*)0x7fff001fef34 = t500;
    *(uint8_t*)0x7fff001fef33 = t501;
    *(uint8_t*)0x7fff001fef32 = t502;
    *(uint8_t*)0x7fff001fef31 = t503;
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
    *(uint8_t*)0x7fff001fef67 = t504;
    *(uint8_t*)0x7fff001fef66 = t505;
    *(uint8_t*)0x7fff001fef65 = t506;
    *(uint8_t*)0x7fff001fef64 = t507;
    *(uint8_t*)0x7fff001fef63 = t508;
    *(uint8_t*)0x7fff001fef62 = t509;
    *(uint8_t*)0x7fff001fef61 = t510;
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
    *(uint8_t*)0x7fff001fef7f = t511;
    *(uint8_t*)0x7fff001fef7e = t512;
    *(uint8_t*)0x7fff001fef7d = t513;
    *(uint8_t*)0x7fff001fef7c = t514;
    *(uint8_t*)0x7fff001fef7b = t515;
    *(uint8_t*)0x7fff001fef7a = t516;
    *(uint8_t*)0x7fff001fef79 = t517;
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
    *(uint8_t*)0x7fff001fefbf = t518;
    *(uint8_t*)0x7fff001fefbe = t519;
    *(uint8_t*)0x7fff001fefbd = t520;
    *(uint8_t*)0x7fff001fefbc = t521;
    *(uint8_t*)0x7fff001fefbb = t522;
    *(uint8_t*)0x7fff001fefba = t523;
    *(uint8_t*)0x7fff001fefb9 = t524;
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

    // 0x1803c467a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816ddc39: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816ddc4a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181224569: push rbp
    *(uint8_t*)0x7fff001fee37 = t518;
    *(uint8_t*)0x7fff001fee36 = t519;
    *(uint8_t*)0x7fff001fee35 = t520;
    *(uint8_t*)0x7fff001fee34 = t521;
    *(uint8_t*)0x7fff001fee33 = t522;
    *(uint8_t*)0x7fff001fee32 = t523;
    *(uint8_t*)0x7fff001fee31 = t524;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181224578: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x181224584: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t525;
    *(uint8_t*)0x7fff001fed96 = t526;
    *(uint8_t*)0x7fff001fed95 = t527;
    *(uint8_t*)0x7fff001fed94 = t528;
    *(uint8_t*)0x7fff001fed93 = t529;
    *(uint8_t*)0x7fff001fed92 = t530;
    *(uint8_t*)0x7fff001fed91 = t531;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x181224590: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t532;
    *(uint8_t*)0x7fff001fed46 = t533;
    *(uint8_t*)0x7fff001fed45 = t534;
    *(uint8_t*)0x7fff001fed44 = t535;
    *(uint8_t*)0x7fff001fed43 = t536;
    *(uint8_t*)0x7fff001fed42 = t537;
    *(uint8_t*)0x7fff001fed41 = t538;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x1812245a1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t539;
    *(uint8_t*)0x7fff001fedbe = t540;
    *(uint8_t*)0x7fff001fedbd = t541;
    *(uint8_t*)0x7fff001fedbc = t542;
    *(uint8_t*)0x7fff001fedbb = t543;
    *(uint8_t*)0x7fff001fedba = t544;
    *(uint8_t*)0x7fff001fedb9 = t545;
    *(uint64_t*)0x7fff001fedb8 = v2833;

    // 0x1812245ad: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t546;
    *(uint8_t*)0x7fff001fed7e = t547;
    *(uint8_t*)0x7fff001fed7d = t548;
    *(uint8_t*)0x7fff001fed7c = t549;
    *(uint8_t*)0x7fff001fed7b = t550;
    *(uint8_t*)0x7fff001fed7a = t551;
    *(uint8_t*)0x7fff001fed79 = t552;
    *(uint64_t*)0x7fff001fed78 = v2846;

    // 0x1812245d5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xfa5880e3c6617060;

    // 0x181224600: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v2919;

    // 0x181224619: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t553;
    *(uint8_t*)0x7fff001fec96 = t554;
    *(uint8_t*)0x7fff001fec95 = t555;
    *(uint8_t*)0x7fff001fec94 = t556;
    *(uint8_t*)0x7fff001fec93 = t557;
    *(uint8_t*)0x7fff001fec92 = t558;
    *(uint8_t*)0x7fff001fec91 = t559;
    *(uint64_t*)0x7fff001fec90 = v2952;

    // 0x181224630: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t560;
    *(uint8_t*)0x7fff001fedae = t561;
    *(uint8_t*)0x7fff001fedad = t562;
    *(uint8_t*)0x7fff001fedac = t563;
    *(uint8_t*)0x7fff001fedab = t564;
    *(uint8_t*)0x7fff001fedaa = t565;
    *(uint8_t*)0x7fff001feda9 = t566;
    *(uint64_t*)0x7fff001feda8 = v2967;

    // 0x18122463f: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t567;
    *(uint8_t*)0x7fff001feca6 = t568;
    *(uint8_t*)0x7fff001feca5 = t569;
    *(uint8_t*)0x7fff001feca4 = t570;
    *(uint8_t*)0x7fff001feca3 = t571;
    *(uint8_t*)0x7fff001feca2 = t572;
    *(uint8_t*)0x7fff001feca1 = t573;
    *(uint64_t*)0x7fff001feca0 = v2980;

    // 0x18122464e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint64_t*)0x7fff001fec80 = v2993;

    // 0x18122465d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t574;
    *(uint8_t*)0x7fff001fed36 = t575;
    *(uint8_t*)0x7fff001fed35 = t576;
    *(uint8_t*)0x7fff001fed34 = t577;
    *(uint8_t*)0x7fff001fed33 = t578;
    *(uint8_t*)0x7fff001fed32 = t579;
    *(uint8_t*)0x7fff001fed31 = t580;
    *(uint64_t*)0x7fff001fed30 = v3006;

    // 0x18122466c: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t581;
    *(uint8_t*)0x7fff001fec7e = t582;
    *(uint8_t*)0x7fff001fec7d = t583;
    *(uint8_t*)0x7fff001fec7c = t584;
    *(uint8_t*)0x7fff001fec7b = t585;
    *(uint8_t*)0x7fff001fec7a = t586;
    *(uint8_t*)0x7fff001fec79 = t587;
    *(uint64_t*)0x7fff001fec78 = v3019;

    // 0x18122467b: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3032;

    // 0x18122468a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t588;
    *(uint8_t*)0x7fff001fec76 = t589;
    *(uint8_t*)0x7fff001fec75 = t590;
    *(uint8_t*)0x7fff001fec74 = t591;
    *(uint8_t*)0x7fff001fec73 = t592;
    *(uint8_t*)0x7fff001fec72 = t593;
    *(uint8_t*)0x7fff001fec71 = t594;
    *(uint64_t*)0x7fff001fec70 = v3045;

    // 0x181224699: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3058;

    // 0x1812246c1: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2965;

    // 0x1812246f9: mov qword ptr [rdx + r14], rsi
    *(uint64_t*)0x7fff001fed10 = v3136;

    // 0x181224733: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t595;
    *(uint8_t*)0x7fff001fec9e = t596;
    *(uint8_t*)0x7fff001fec9d = t597;
    *(uint8_t*)0x7fff001fec9c = t598;
    *(uint8_t*)0x7fff001fec9b = t599;
    *(uint8_t*)0x7fff001fec9a = t600;
    *(uint8_t*)0x7fff001fec99 = t601;
    *(uint64_t*)0x7fff001fec98 = v3198;

    // 0x1812247d8: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v2831;

    // 0x18122480c: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2887;

    // 0x181224818: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v3450;

    // 0x181224827: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3467;

    // 0x181224833: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3484;

    // 0x181224842: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3501;

    // 0x181224851: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3518;

    // 0x18122487c: cmp edx, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x18122489e: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812248e9: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v3695;

    // 0x181224946: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3604;

    // 0x181224972: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v3784;

    // 0x1812249fa: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4022;

    // 0x181224ac6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4261;

    // 0x181224ace: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4280;

    // 0x181224ae2: mov dword ptr [rbp - 0x40], esi
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x181224af6: cmp esi, eax
    *(bytes<0>*)<sym> = 0xc0000023;

    // 0x181224b0b: cmp esi, edx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x181224b10: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v4354;

    // 0x181224b27: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x181224b45: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2859;

    // 0x181224b6a: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v4495;

    // 0x181224baa: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x38001;

    // 0x181224bd1: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x181224dc1: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181224dd4: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x181224dd9: cmp dl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x181224e61: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v5377;

    // 0x181224e8a: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v5462;

    // 0x181224ea6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5593;

    // 0x181224ee6: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181224f54: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5805;

    // 0x181224f73: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5848;

    // 0x181224f85: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3073;

    // 0x181224fc4: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5844;

    // 0x181224fd5: cmp r10d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = 0x3fffffdc;

    // 0x181225007: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18122500e: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18122501b: mov dword ptr [rdx + r15], eax
    *(uint32_t*)0x7fff001fed18 = 0xffffffdc;

    // 0x181225067: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6205;

    // 0x181225085: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6257;

    // 0x18122508c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6275;

    // 0x181225097: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x18122514e: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v6537;

    // 0x18122516b: cmp dword ptr [rbp - 0x40], esi
    *(bytes<0>*)<sym> = 0xffffffc1;

    // 0x181225183: cmp esi, r10d
    *(bytes<0>*)<sym> = 0xc0000040;

    // 0x181225198: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v6620;

    // 0x1812251b0: cmp r11d, eax
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1812251cb: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18122520d: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18122521b: mov qword ptr [rbp - 0x160], r14
    *(uint64_t*)0x7fff001fecd0 = v6796;

    // 0x181225224: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x18122523a: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181225247: mov qword ptr [rbp - 0x158], r10
    *(uint64_t*)0x7fff001fecd8 = v6879;

    // 0x181225267: cmp r9d, eax
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x181225464: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v7320;

    // 0x18122546d: mov qword ptr [rbp - 0x148], r14
    *(uint64_t*)0x7fff001fece8 = v7543;

    // 0x1812254b7: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v7625;

    // 0x1812254cb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7647;

    // 0x18122552a: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v7758;

    // 0x18122559e: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v7882;

    // 0x1812255b5: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v7796;

    // 0x1812255c4: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v7934;

    // 0x1812255f1: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v7849;

    // 0x18122560c: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v7975;

    // 0x181225627: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8050;

    // 0x181225667: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8149;

    // 0x181225673: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v8171;

    // 0x1812257a9: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v8528;

    // 0x1812257b0: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v8516;

    // 0x1812257be: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t602;
    *(uint8_t*)0x7fff001fedb6 = t603;
    *(uint8_t*)0x7fff001fedb5 = t604;
    *(uint8_t*)0x7fff001fedb4 = t605;
    *(uint8_t*)0x7fff001fedb3 = t606;
    *(uint8_t*)0x7fff001fedb2 = t607;
    *(uint8_t*)0x7fff001fedb1 = t608;
    *(uint64_t*)0x7fff001fedb0 = v8563;

    // 0x1812257ee: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t609;
    *(uint8_t*)0x7fff001fed66 = t610;
    *(uint8_t*)0x7fff001fed65 = t611;
    *(uint8_t*)0x7fff001fed64 = t612;
    *(uint8_t*)0x7fff001fed63 = t613;
    *(uint8_t*)0x7fff001fed62 = t614;
    *(uint8_t*)0x7fff001fed61 = t615;
    *(uint64_t*)0x7fff001fed60 = v8631;

    // 0x18122584d: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8777;

    // 0x18122597e: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v9140;

    // 0x1812259db: and esi, r15d
    *(bytes<0>*)<sym> = t616;

    // 0x1812259de: add esi, esi
    *(bytes<0>*)<sym> = t617;

    // 0x1812259e0: lea r12d, [rdx + r15]
    *(bytes<0>*)<sym> = t618;

    // 0x1812259e7: sub r12d, esi
    *(bytes<0>*)<sym> = t619;

    // 0x1812259f8: and esi, edi
    *(bytes<0>*)<sym> = t620;

    // 0x1812259fa: mov ebx, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x181225a02: and ebx, eax
    *(bytes<0>*)<sym> = t622;

    // 0x181225a04: and r10d, eax
    *(bytes<0>*)<sym> = t623;

    // 0x181225a07: and r12d, eax
    *(bytes<0>*)<sym> = t624;

    // 0x181225a18: lea r14d, [r8 + r9]
    *(bytes<0>*)<sym> = t625;

    // 0x181225a1c: and r9d, eax
    *(bytes<0>*)<sym> = t626;

    // 0x181225a21: cmp ebx, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x181225a2a: cmp r12d, r10d
    *(bytes<0>*)<sym> = t628;

    // 0x181225a30: add r14d, edi
    *(bytes<0>*)<sym> = t629;

    // 0x181225a36: sub r14d, esi
    *(bytes<0>*)<sym> = t630;

    // 0x181225a39: sub r14d, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x181225a54: and r14d, edx
    *(bytes<0>*)<sym> = t632;

    // 0x181225a5c: and r11d, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x181225a5f: and eax, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x181225a69: cmp r9d, r11d
    *(bytes<0>*)<sym> = t635;

    // 0x181225a70: add r8d, edi
    *(bytes<0>*)<sym> = t636;

    // 0x181225a73: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t637;

    // 0x181225a84: cmp eax, r11d
    *(bytes<0>*)<sym> = t638;

    // 0x181225aa6: add esi, ebx
    *(bytes<0>*)<sym> = t639;

    // 0x181225aa8: neg esi
    *(bytes<0>*)<sym> = t640;

    // 0x181225aaa: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t641;

    // 0x181225ac4: movzx eax, r10b
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x181225b24: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9715;

    // 0x181225c1c: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x4997;

    // 0x181225c3c: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0xfffffffa;

    // 0x181225c4d: mov qword ptr [r10], r14
    *(uint64_t*)0x7fff001fee40 = v10092;

    // 0x181225c54: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t644;
    *(uint8_t*)0x7fff001fee4e = t645;
    *(uint8_t*)0x7fff001fee4d = t646;
    *(uint8_t*)0x7fff001fee4c = t647;
    *(uint8_t*)0x7fff001fee4b = t648;
    *(uint8_t*)0x7fff001fee4a = t649;
    *(uint8_t*)0x7fff001fee49 = t650;
    *(uint64_t*)0x7fff001fee48 = v10105;

    // 0x181225c5c: mov qword ptr [r10 + 0x38], rcx
    *(uint64_t*)0x7fff001fee78 = v10118;

    // 0x181225c60: mov qword ptr [r10 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t651;
    *(uint8_t*)0x7fff001feebe = t652;
    *(uint8_t*)0x7fff001feebd = t653;
    *(uint8_t*)0x7fff001feebc = t654;
    *(uint8_t*)0x7fff001feebb = t655;
    *(uint8_t*)0x7fff001feeba = t656;
    *(uint8_t*)0x7fff001feeb9 = t657;
    *(uint64_t*)0x7fff001feeb8 = v9855;

    // 0x181225c6b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x6;

    // 0x181225cd9: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v10271;

    // 0x181225d81: mov qword ptr [rcx + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t658;
    *(uint8_t*)0x7fff001feec6 = t659;
    *(uint8_t*)0x7fff001feec5 = t660;
    *(uint8_t*)0x7fff001feec4 = t661;
    *(uint8_t*)0x7fff001feec3 = t662;
    *(uint8_t*)0x7fff001feec2 = t663;
    *(uint8_t*)0x7fff001feec1 = t664;
    *(uint64_t*)0x7fff001feec0 = v10552;

    // 0x181225e24: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t665;
    *(uint8_t*)0x7fff001fedae = t666;
    *(uint8_t*)0x7fff001fedad = t667;
    *(uint8_t*)0x7fff001fedac = t668;
    *(uint8_t*)0x7fff001fedab = t669;
    *(uint8_t*)0x7fff001fedaa = t670;
    *(uint8_t*)0x7fff001feda9 = t671;
    *(uint64_t*)0x7fff001feda8 = v10728;

    // 0x181225e92: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10822;

    // 0x181225eae: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v10855;

    // 0x181225ebc: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v10886;

    // 0x181225f12: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v10985;

    // 0x181225f1d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v11000;

    // 0x181225f41: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v11025;

    // 0x181225f5a: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v11052;

    // 0x181225f78: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v11094;

    // 0x181225f8d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11122;

    // 0x181225f94: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v11135;

    // 0x181225f9b: sub qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v10822;

    // 0x181225fbb: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v11199;

    // 0x181225fdd: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v11244;

    // 0x181225fe4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v11259;

    // 0x181225ffc: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11290;

    // 0x18122600a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11307;

    // 0x18122603f: mov qword ptr [r12 + 0x88], r8
    *(uint64_t*)0x7fff001feec8 = v11355;

    // 0x181226058: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t672;
    *(uint8_t*)0x7fff001feefe = t673;
    *(uint8_t*)0x7fff001feefd = t674;
    *(uint8_t*)0x7fff001feefc = t675;
    *(uint8_t*)0x7fff001feefb = t676;
    *(uint8_t*)0x7fff001feefa = t677;
    *(uint8_t*)0x7fff001feef9 = t678;
    *(uint64_t*)0x7fff001feef8 = v11386;

    // 0x1812260a2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11451;

    // 0x1812260c9: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11500;

    // 0x1812260e6: mov qword ptr [r12 + 0xc8], r14
    *(uint64_t*)0x7fff001fef08 = v11542;

    // 0x181226138: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t679;
    *(uint8_t*)0x7fff001fef36 = t680;
    *(uint8_t*)0x7fff001fef35 = t681;
    *(uint8_t*)0x7fff001fef34 = t682;
    *(uint8_t*)0x7fff001fef33 = t683;
    *(uint8_t*)0x7fff001fef32 = t684;
    *(uint8_t*)0x7fff001fef31 = t685;
    *(uint64_t*)0x7fff001fef30 = v11621;

    // 0x181226158: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v11656;

    // 0x181226178: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t686;
    *(uint8_t*)0x7fff001fef66 = t687;
    *(uint8_t*)0x7fff001fef65 = t688;
    *(uint8_t*)0x7fff001fef64 = t689;
    *(uint8_t*)0x7fff001fef63 = t690;
    *(uint8_t*)0x7fff001fef62 = t691;
    *(uint8_t*)0x7fff001fef61 = t692;
    *(uint64_t*)0x7fff001fef60 = v11691;

    // 0x181226198: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t693;
    *(uint8_t*)0x7fff001fef7e = t694;
    *(uint8_t*)0x7fff001fef7d = t695;
    *(uint8_t*)0x7fff001fef7c = t696;
    *(uint8_t*)0x7fff001fef7b = t697;
    *(uint8_t*)0x7fff001fef7a = t698;
    *(uint8_t*)0x7fff001fef79 = t699;
    *(uint64_t*)0x7fff001fef78 = v11726;

    // 0x1812261c5: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v11793;

    // 0x1812261e5: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t700;
    *(uint8_t*)0x7fff001fefbe = t701;
    *(uint8_t*)0x7fff001fefbd = t702;
    *(uint8_t*)0x7fff001fefbc = t703;
    *(uint8_t*)0x7fff001fefbb = t704;
    *(uint8_t*)0x7fff001fefba = t705;
    *(uint8_t*)0x7fff001fefb9 = t706;
    *(uint64_t*)0x7fff001fefb8 = v11828;

    // 0x181226276: mov qword ptr [r12 + 0x190], r10
    *(uint64_t*)0x7fff001fefd0 = v11998;

    // 0x1812262e8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xfe;
    *(uint8_t*)0x7fff001fefde = 0x17;
    *(uint8_t*)0x7fff001fefdd = 0xa4;
    *(uint8_t*)0x7fff001fefdc = 0xfa;
    *(uint8_t*)0x7fff001fefdb = 0x6a;
    *(uint8_t*)0x7fff001fefda = 0x27;
    *(uint8_t*)0x7fff001fefd9 = 0xf2;
    *(uint64_t*)0x7fff001fefd8 = v12155;

    // 0x1812262fe: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x5b;
    *(uint8_t*)0x7fff001fefe6 = 0x3e;
    *(uint8_t*)0x7fff001fefe5 = 0x3a;
    *(uint8_t*)0x7fff001fefe4 = 0x4f;
    *(uint8_t*)0x7fff001fefe3 = 0xf6;
    *(uint8_t*)0x7fff001fefe2 = 0x6a;
    *(uint8_t*)0x7fff001fefe1 = 0xf9;
    *(uint64_t*)0x7fff001fefe0 = v12176;

    // 0x181226339: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3c;
    *(uint8_t*)0x7fff001fefe9 = 0x6f;
    *(uint64_t*)0x7fff001fefe8 = v12229;

    // 0x1808620f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t707;
    *(uint8_t*)0x7fff001fee36 = t708;
    *(uint8_t*)0x7fff001fee35 = t709;
    *(uint8_t*)0x7fff001fee34 = t710;
    *(uint8_t*)0x7fff001fee33 = t711;
    *(uint8_t*)0x7fff001fee32 = t712;
    *(uint8_t*)0x7fff001fee31 = t713;
    *(uint64_t*)0x7fff001fee30 = v12358;

    // 0x180862122: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9c5b6a1380ad344;

    // 0x180862125: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v12385;

    // 0x18086212c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12426;

    // 0x180862135: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v12439;

    // 0x18086222c: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v12701;

    // 0x180862230: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v12396;

    // 0x180862254: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v12763;

    // 0x180862270: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12798;

    // 0x18086228e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v12828;

    // 0x180862292: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v12618;

    // 0x1808622c4: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v12454;

    // 0x1808622cc: cmp bx, 1
    *(bytes<0>*)<sym> = 0x1ffe;

    // 0x1808622d8: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x1fff;

    // 0x1808622ec: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862327: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13089;

    // 0x180862349: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13144;

    // 0x180862351: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x89;
    *(uint8_t*)0x7fff001fed0e = 0x3f;
    *(uint8_t*)0x7fff001fed0d = 0x78;
    *(uint8_t*)0x7fff001fed0c = 0xcb;
    *(uint8_t*)0x7fff001fed0b = 0x7;
    *(uint8_t*)0x7fff001fed0a = 0xf2;
    *(uint8_t*)0x7fff001fed09 = 0x3a;
    *(uint64_t*)0x7fff001fed08 = v13165;

    // 0x18086235d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t714;
    *(uint8_t*)0x7fff001fed76 = t715;
    *(uint8_t*)0x7fff001fed75 = t716;
    *(uint8_t*)0x7fff001fed74 = t717;
    *(uint8_t*)0x7fff001fed73 = t718;
    *(uint8_t*)0x7fff001fed72 = t719;
    *(uint8_t*)0x7fff001fed71 = t720;
    *(uint64_t*)0x7fff001fed70 = v13178;

    // 0x180862369: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t721;
    *(uint8_t*)0x7fff001feda6 = t722;
    *(uint8_t*)0x7fff001feda5 = t723;
    *(uint8_t*)0x7fff001feda4 = t724;
    *(uint8_t*)0x7fff001feda3 = t725;
    *(uint8_t*)0x7fff001feda2 = t726;
    *(uint8_t*)0x7fff001feda1 = t727;
    *(uint64_t*)0x7fff001feda0 = v13191;

    // 0x180862378: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t728;
    *(uint8_t*)0x7fff001fed9e = t729;
    *(uint8_t*)0x7fff001fed9d = t730;
    *(uint8_t*)0x7fff001fed9c = t731;
    *(uint8_t*)0x7fff001fed9b = t732;
    *(uint8_t*)0x7fff001fed9a = t733;
    *(uint8_t*)0x7fff001fed99 = t734;
    *(uint64_t*)0x7fff001fed98 = v13204;

    // 0x180862387: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v13217;

    // 0x180862396: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t735;
    *(uint8_t*)0x7fff001fedae = t736;
    *(uint8_t*)0x7fff001fedad = t737;
    *(uint8_t*)0x7fff001fedac = t738;
    *(uint8_t*)0x7fff001fedab = t739;
    *(uint8_t*)0x7fff001fedaa = t740;
    *(uint8_t*)0x7fff001feda9 = t741;
    *(uint64_t*)0x7fff001feda8 = v13230;

    // 0x1808623a5: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t742;
    *(uint8_t*)0x7fff001fec76 = t743;
    *(uint8_t*)0x7fff001fec75 = t744;
    *(uint8_t*)0x7fff001fec74 = t745;
    *(uint8_t*)0x7fff001fec73 = t746;
    *(uint8_t*)0x7fff001fec72 = t747;
    *(uint8_t*)0x7fff001fec71 = t748;
    *(uint64_t*)0x7fff001fec70 = v13243;

    // 0x1808623b4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v13256;

    // 0x1808623c0: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v13269;

    // 0x1808623cf: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x60;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x4;
    *(uint64_t*)0x7fff001fec60 = v13282;

    // 0x1808623de: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t749;
    *(uint8_t*)0x7fff001fedde = t750;
    *(uint8_t*)0x7fff001feddd = t751;
    *(uint8_t*)0x7fff001feddc = t752;
    *(uint8_t*)0x7fff001feddb = t753;
    *(uint8_t*)0x7fff001fedda = t754;
    *(uint8_t*)0x7fff001fedd9 = t755;
    *(uint64_t*)0x7fff001fedd8 = v13295;

    // 0x1808623ea: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v13308;

    // 0x1808623f9: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v13321;

    // 0x180862408: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v13336;

    // 0x180862423: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v13355;

    // 0x18086242d: cmp al, 0x1f
    *(bytes<0>*)<sym> = 0xe8;

    // 0x180862435: cmp al, dl
    *(bytes<0>*)<sym> = 0xff;

    // 0x18086244e: mov dword ptr [rbp - 0xf4], r10d
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x180862458: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v13432;

    // 0x180862466: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v13473;

    // 0x180862492: cmp si, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18086249b: cmp bx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808624bf: cmp r8w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808624c8: test edi, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808624d7: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808624e2: test eax, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862588: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v11359;

    // 0x180862595: cmp si, ax
    *(bytes<0>*)<sym> = 0xfb7;

    // 0x1808625f9: cmp dword ptr [rbp - 0x30], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862606: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862616: cmp cx, r12w
    *(bytes<0>*)<sym> = 0x14fc;

    // 0x18086262b: cmp r8w, si
    *(bytes<0>*)<sym> = 0xf049;

    // 0x180862642: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0xfffff4fc;

    // 0x180862673: cmp r12w, r11w
    *(bytes<0>*)<sym> = 0xeb04;

    // 0x18086269f: cmp ax, si
    *(bytes<0>*)<sym> = 0xeca0;

    // 0x1808626b9: test ax, ax
    *(bytes<0>*)<sym> = 0x68;

    // 0x1808626cb: cmp ax, r11w
    *(bytes<0>*)<sym> = 0xff98;

    // 0x180862700: cmp si, cx
    *(bytes<0>*)<sym> = 0xf4cb;

    // 0x18086272e: cmp cx, dx
    *(bytes<0>*)<sym> = 0xf9b1;

    // 0x180862744: cmp dx, bx
    *(bytes<0>*)<sym> = 0x1c;

    // 0x18086275d: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x4cb;

    // 0x180862767: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862790: mov dword ptr [rbp - 0x30], edx
    *(uint32_t*)0x7fff001fee00 = 0x6132;

    // 0x1808627e6: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0xfffff0bd;

    // 0x180862807: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x127b;

    // 0x180862815: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0xfffff27b;

    // 0x180862855: cmp r13d, edx
    *(bytes<0>*)<sym> = 0xec850000;

    // 0x180862860: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x1c9b0000;

    // 0x1808628ec: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18086290c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862927: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862981: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0xa8;
    *(uint8_t*)0x7fff001fec92 = 0xe2;
    *(uint8_t*)0x7fff001fec91 = 0xc2;
    *(uint64_t*)0x7fff001fec90 = v15515;

    // 0x1808629b3: cmp bl, dil
    *(bytes<0>*)<sym> = 0x5;

    // 0x1808629bc: cmp bl, cl
    *(bytes<0>*)<sym> = 0xa;

    // 0x1808629df: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v15580;

    // 0x180862a14: cmp si, di
    *(bytes<0>*)<sym> = 0xa5;

    // 0x180862a20: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862a34: cmp di, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862a39: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862ab5: cmp di, 1
    *(bytes<0>*)<sym> = 0x2a5;

    // 0x180862ace: cmp si, 1
    *(bytes<0>*)<sym> = 0x7b5;

    // 0x180862ae1: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v16070;

    // 0x180862ae8: mov dword ptr [rcx + rax], r9d
    *(uint8_t*)0x7fff001fedbb = 0xa8;
    *(uint8_t*)0x7fff001fedba = 0xe2;
    *(uint8_t*)0x7fff001fedb9 = 0xc2;
    *(uint32_t*)0x7fff001fedb8 = 0xa8e2c2a6;

    // 0x180862b12: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t756;
    *(uint8_t*)0x7fff001fedb6 = t757;
    *(uint8_t*)0x7fff001fedb5 = t758;
    *(uint8_t*)0x7fff001fedb4 = t759;
    *(uint8_t*)0x7fff001fedb3 = t760;
    *(uint8_t*)0x7fff001fedb2 = t761;
    *(uint8_t*)0x7fff001fedb1 = t762;
    *(uint64_t*)0x7fff001fedb0 = v16117;

    // 0x180862b16: and eax, 1
    *(bytes<0>*)<sym> = t763;

    // 0x180862b19: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t764;
    *(uint8_t*)0x7fff001fede6 = t765;
    *(uint8_t*)0x7fff001fede5 = t766;
    *(uint8_t*)0x7fff001fede4 = t767;
    *(uint8_t*)0x7fff001fede3 = t768;
    *(uint8_t*)0x7fff001fede2 = t769;
    *(uint8_t*)0x7fff001fede1 = t770;
    *(uint64_t*)0x7fff001fede0 = v16133;

    // 0x180862b40: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0xa8;
    *(uint8_t*)0x7fff001fed92 = 0xe2;
    *(uint8_t*)0x7fff001fed91 = 0xc2;
    *(uint64_t*)0x7fff001fed90 = v16190;

    // 0x180862b76: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v16218;

    // 0x180862b88: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v16257;

    // 0x180862cea: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x10;

    // 0x180862cf7: test r11d, r11d
    *(bytes<0>*)<sym> = 0x3ffffffd;

    // 0x180862d0b: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180862d3a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16852;

    // 0x180862d3e: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t771;
    *(uint8_t*)0x7fff001fed2e = t772;
    *(uint8_t*)0x7fff001fed2d = t773;
    *(uint8_t*)0x7fff001fed2c = t774;
    *(uint8_t*)0x7fff001fed2b = t768;
    *(uint8_t*)0x7fff001fed2a = t769;
    *(uint8_t*)0x7fff001fed29 = t770;
    *(uint64_t*)0x7fff001fed28 = v16253;

    // 0x180862e0b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x97;
    *(uint8_t*)0x7fff001fecc6 = 0x5c;
    *(uint8_t*)0x7fff001fecc5 = 0xd9;
    *(uint8_t*)0x7fff001fecc4 = 0x88;
    *(uint8_t*)0x7fff001fecc3 = 0xa7;
    *(uint8_t*)0x7fff001fecc2 = 0xc9;
    *(uint8_t*)0x7fff001fecc1 = 0xfd;
    *(uint64_t*)0x7fff001fecc0 = v17096;

    // 0x180862e1c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v17050;

    // 0x180862e2d: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x25;
    *(uint8_t*)0x7fff001fecbe = 0xf1;
    *(uint8_t*)0x7fff001fecbd = 0x19;
    *(uint8_t*)0x7fff001fecbc = 0x54;
    *(uint8_t*)0x7fff001fecbb = 0x9a;
    *(uint8_t*)0x7fff001fecba = 0x69;
    *(uint8_t*)0x7fff001fecb9 = 0x97;
    *(uint64_t*)0x7fff001fecb8 = v17147;

    // 0x180862e8d: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0xa8;
    *(uint8_t*)0x7fff001fecb2 = 0xe2;
    *(uint8_t*)0x7fff001fecb1 = 0xc2;
    *(uint64_t*)0x7fff001fecb0 = v17244;

    // 0x180862ead: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xc6;
    *(uint8_t*)0x7fff001fecce = 0xb5;
    *(uint8_t*)0x7fff001feccd = 0xc9;
    *(uint8_t*)0x7fff001feccc = 0x26;
    *(uint8_t*)0x7fff001feccb = 0x23;
    *(uint8_t*)0x7fff001fecca = 0xce;
    *(uint8_t*)0x7fff001fecc9 = 0x32;
    *(uint64_t*)0x7fff001fecc8 = v17284;

    // 0x180862eb9: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17304;

    // 0x180862f7e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v17536;

    // 0x180862f86: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17554;

    // 0x180862f9a: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xa8;
    *(uint8_t*)0x7fff001fed32 = 0xe2;
    *(uint8_t*)0x7fff001fed31 = 0xc2;
    *(uint64_t*)0x7fff001fed30 = v17420;

    // 0x180862fd5: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v17652;

    // 0x180863017: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd83bfb992580737e;

    // 0x180863028: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v17746;

    // 0x180863095: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v17877;

    // 0x18086311e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t775;
    *(uint8_t*)0x7fff001fed86 = t776;
    *(uint8_t*)0x7fff001fed85 = t777;
    *(uint8_t*)0x7fff001fed84 = t778;
    *(uint8_t*)0x7fff001fed83 = t779;
    *(uint8_t*)0x7fff001fed82 = t780;
    *(uint8_t*)0x7fff001fed81 = t781;
    *(uint64_t*)0x7fff001fed80 = v18038;

    // 0x1808631db: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x2;
    *(uint64_t*)0x7fff001fece8 = v18251;

    // 0x1808631e5: mov qword ptr [rbp - 0x190], r14
    *(uint8_t*)0x7fff001feca7 = t782;
    *(uint8_t*)0x7fff001feca6 = t783;
    *(uint8_t*)0x7fff001feca5 = t784;
    *(uint8_t*)0x7fff001feca4 = t785;
    *(uint8_t*)0x7fff001feca3 = t786;
    *(uint8_t*)0x7fff001feca2 = t787;
    *(uint8_t*)0x7fff001feca1 = t788;
    *(uint64_t*)0x7fff001feca0 = v18266;

    // 0x18086320b: cmp r11, rcx
    *(bytes<0>*)<sym> = t789;

    // 0x18086324a: cmp r11, rcx
    *(bytes<0>*)<sym> = t790;

    // 0x180863255: and eax, ebx
    *(bytes<0>*)<sym> = t791;

    // 0x180863257: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = t792;
    *(uint8_t*)0x7fff001fed42 = t793;
    *(uint8_t*)0x7fff001fed41 = t794;
    *(uint32_t*)0x7fff001fed40 = v18394;

    // 0x180863296: cmp r11, rcx
    *(bytes<0>*)<sym> = t795;

    // 0x1808632a2: mov dword ptr [rbp - 0xec], esi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = t796;
    *(uint32_t*)0x7fff001fed44 = t797;

    // 0x1808632a8: and eax, esi
    *(bytes<0>*)<sym> = t798;

    // 0x1808632aa: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t799;
    *(uint8_t*)0x7fff001fee06 = t800;
    *(uint8_t*)0x7fff001fee05 = t801;
    *(uint8_t*)0x7fff001fee04 = t802;
    *(uint8_t*)0x7fff001fee03 = t803;
    *(uint8_t*)0x7fff001fee02 = t804;
    *(uint8_t*)0x7fff001fee01 = t805;
    *(uint64_t*)0x7fff001fee00 = v18489;

    // 0x1808632f2: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x93;
    *(uint8_t*)0x7fff001fecae = 0x30;
    *(uint8_t*)0x7fff001fecad = 0x1;
    *(uint8_t*)0x7fff001fecac = 0xed;
    *(uint8_t*)0x7fff001fecab = 0x61;
    *(uint8_t*)0x7fff001fecaa = 0xd0;
    *(uint8_t*)0x7fff001feca9 = 0x3c;
    *(uint64_t*)0x7fff001feca8 = v18585;

    // 0x1808632ff: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t806;
    *(uint8_t*)0x7fff001fed66 = t807;
    *(uint8_t*)0x7fff001fed65 = t808;
    *(uint8_t*)0x7fff001fed64 = t809;
    *(uint8_t*)0x7fff001fed63 = t810;
    *(uint8_t*)0x7fff001fed62 = t811;
    *(uint8_t*)0x7fff001fed61 = t812;
    *(uint64_t*)0x7fff001fed60 = v18507;

    // 0x180863347: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v18567;

    // 0x180863359: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v18705;

    // 0x180863391: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v18776;

    // 0x1808633a4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18822;

    // 0x1808633ab: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18770;

    // 0x1808633c0: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18879;

    // 0x1808634fb: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19227;

    // 0x18086350a: and eax, ecx
    *(bytes<0>*)<sym> = t813;

    // 0x18086353b: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t814;
    *(uint8_t*)0x7fff001fed76 = t815;
    *(uint8_t*)0x7fff001fed75 = t816;
    *(uint8_t*)0x7fff001fed74 = t817;
    *(uint8_t*)0x7fff001fed73 = t818;
    *(uint8_t*)0x7fff001fed72 = t819;
    *(uint8_t*)0x7fff001fed71 = t820;
    *(uint64_t*)0x7fff001fed70 = v19321;

    // 0x1808635a9: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t821;
    *(uint8_t*)0x7fff001fee0e = t822;
    *(uint8_t*)0x7fff001fee0d = t823;
    *(uint8_t*)0x7fff001fee0c = t824;
    *(uint8_t*)0x7fff001fee0b = t825;
    *(uint8_t*)0x7fff001fee0a = t826;
    *(uint8_t*)0x7fff001fee09 = t827;
    *(uint64_t*)0x7fff001fee08 = v19270;

    // 0x1808635b0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t828;
    *(uint8_t*)0x7fff001fed66 = t829;
    *(uint8_t*)0x7fff001fed65 = t830;
    *(uint8_t*)0x7fff001fed64 = t831;
    *(uint8_t*)0x7fff001fed63 = t832;
    *(uint8_t*)0x7fff001fed62 = t833;
    *(uint8_t*)0x7fff001fed61 = t834;
    *(uint64_t*)0x7fff001fed60 = v19510;

    // 0x1808636be: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t835;
    *(uint8_t*)0x7fff001fedd6 = t836;
    *(uint8_t*)0x7fff001fedd5 = t837;
    *(uint8_t*)0x7fff001fedd4 = t838;
    *(uint8_t*)0x7fff001fedd3 = t839;
    *(uint8_t*)0x7fff001fedd2 = t840;
    *(uint8_t*)0x7fff001fedd1 = t841;
    *(uint64_t*)0x7fff001fedd0 = v19888;

    // 0x1808636f5: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t842;
    *(uint8_t*)0x7fff001fed6e = t843;
    *(uint8_t*)0x7fff001fed6d = t844;
    *(uint8_t*)0x7fff001fed6c = t845;
    *(uint8_t*)0x7fff001fed6b = t846;
    *(uint8_t*)0x7fff001fed6a = t847;
    *(uint8_t*)0x7fff001fed69 = t848;
    *(uint64_t*)0x7fff001fed68 = v19952;

    // 0x180863732: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x8d;
    *(uint8_t*)0x7fff001fed7e = 0x22;
    *(uint8_t*)0x7fff001fed7d = 0xec;
    *(uint8_t*)0x7fff001fed7c = 0x75;
    *(uint8_t*)0x7fff001fed7b = 0xba;
    *(uint8_t*)0x7fff001fed7a = 0x51;
    *(uint8_t*)0x7fff001fed79 = 0x8a;
    *(uint64_t*)0x7fff001fed78 = v20033;

    // 0x18086375a: and eax, edx
    *(bytes<0>*)<sym> = t849;

    // 0x18086375c: add eax, eax
    *(bytes<0>*)<sym> = t850;

    // 0x18086375e: lea r9d, [r8 + rdx]
    *(bytes<0>*)<sym> = t851;

    // 0x180863768: sub r9d, eax
    *(bytes<0>*)<sym> = t852;

    // 0x180863779: and r10d, eax
    *(bytes<0>*)<sym> = t853;

    // 0x1808637a6: mov eax, ecx
    *(bytes<0>*)<sym> = t854;

    // 0x1808637ad: and eax, ebx
    *(bytes<0>*)<sym> = t855;

    // 0x1808637af: and edi, ebx
    *(bytes<0>*)<sym> = t856;

    // 0x1808637b1: and r9d, ebx
    *(bytes<0>*)<sym> = t857;

    // 0x1808637c5: lea r12d, [r14 + r15]
    *(bytes<0>*)<sym> = t858;

    // 0x1808637c9: and r15d, ebx
    *(bytes<0>*)<sym> = t859;

    // 0x1808637ce: cmp eax, edi
    *(bytes<0>*)<sym> = t860;

    // 0x1808637d6: cmp r9d, edi
    *(bytes<0>*)<sym> = t861;

    // 0x1808637dd: add r12d, ebx
    *(bytes<0>*)<sym> = t862;

    // 0x1808637e3: sub r12d, r10d
    *(bytes<0>*)<sym> = t863;

    // 0x1808637e6: sub r12d, r11d
    *(bytes<0>*)<sym> = t864;

    // 0x180863801: and edx, r8d
    *(bytes<0>*)<sym> = t865;

    // 0x18086380a: and edi, r8d
    *(bytes<0>*)<sym> = t866;

    // 0x18086380d: and ecx, r8d
    *(bytes<0>*)<sym> = t867;

    // 0x18086381b: cmp r15d, edi
    *(bytes<0>*)<sym> = t868;

    // 0x180863822: add r14d, ebx
    *(bytes<0>*)<sym> = t869;

    // 0x180863825: test r14d, 0x3fffffff
    *(bytes<0>*)<sym> = t870;

    // 0x180863836: cmp ecx, edi
    *(bytes<0>*)<sym> = t871;

    // 0x180863857: add r10d, r11d
    *(bytes<0>*)<sym> = t872;

    // 0x18086385a: neg r10d
    *(bytes<0>*)<sym> = t873;

    // 0x18086385d: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t874;

    // 0x18086387a: movzx eax, r12b
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x18086394a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t877;
    *(uint8_t*)0x7fff001feda6 = t878;
    *(uint8_t*)0x7fff001feda5 = t879;
    *(uint8_t*)0x7fff001feda4 = t880;
    *(uint8_t*)0x7fff001feda3 = t881;
    *(uint8_t*)0x7fff001feda2 = t882;
    *(uint8_t*)0x7fff001feda1 = t883;
    *(uint64_t*)0x7fff001feda0 = v20781;

    // 0x18086397a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t884;
    *(uint8_t*)0x7fff001fed86 = t885;
    *(uint8_t*)0x7fff001fed85 = t886;
    *(uint8_t*)0x7fff001fed84 = t887;
    *(uint8_t*)0x7fff001fed83 = t888;
    *(uint8_t*)0x7fff001fed82 = t889;
    *(uint8_t*)0x7fff001fed81 = t890;
    *(uint64_t*)0x7fff001fed80 = v20831;

    // 0x180863993: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t891;
    *(uint8_t*)0x7fff001fedde = t892;
    *(uint8_t*)0x7fff001feddd = t893;
    *(uint8_t*)0x7fff001feddc = t894;
    *(uint8_t*)0x7fff001feddb = t895;
    *(uint8_t*)0x7fff001fedda = t896;
    *(uint8_t*)0x7fff001fedd9 = t897;
    *(uint64_t*)0x7fff001fedd8 = v20852;

    // 0x1808639fc: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x3bd0b28a;

    // 0x180863a14: mov qword ptr [r15 + r13], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v20980;

    // 0x180863a3b: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xdfaf45e5;

    // 0x180863a42: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2050ba1b;

    // 0x180863b74: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t898;
    *(uint8_t*)0x7fff001fed9e = t899;
    *(uint8_t*)0x7fff001fed9d = t900;
    *(uint8_t*)0x7fff001fed9c = t901;
    *(uint8_t*)0x7fff001fed9b = t902;
    *(uint8_t*)0x7fff001fed9a = t903;
    *(uint8_t*)0x7fff001fed99 = t904;
    *(uint64_t*)0x7fff001fed98 = v21554;

    // 0x180863b94: cmp dword ptr [rbp - 0x1a8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180863ba6: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180863bbb: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180863bc2: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180863ced: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22082;

    // 0x180863d44: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22146;

    // 0x180863d65: movzx edx, dl
    *(bytes<0>*)<sym> = t905;
    *(bytes<0>*)<sym> = t906;

    // 0x180863d68: and edx, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t907;

    // 0x180863d6e: and edx, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t908;

    // 0x180863d74: and r11d, edx
    *(bytes<0>*)<sym> = t909;

    // 0x180863d84: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x180863d8a: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x180863d8d: and r11d, edx
    *(bytes<0>*)<sym> = t910;

    // 0x180863d90: and r11d, esi
    *(bytes<0>*)<sym> = t911;

    // 0x180863efa: and eax, r10d
    *(bytes<0>*)<sym> = t912;

    // 0x180863fd4: cmp r10d, edx
    *(bytes<0>*)<sym> = 0xd71d3d5b;

    // 0x180863fdd: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x14a;

    // 0x180863ff2: test r10d, r10d
    *(bytes<0>*)<sym> = 0x2;

    // 0x180863ffc: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180864018: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t913;
    *(uint8_t*)0x7fff001fedf6 = t914;
    *(uint8_t*)0x7fff001fedf5 = t915;
    *(uint8_t*)0x7fff001fedf4 = t916;
    *(uint8_t*)0x7fff001fedf3 = t917;
    *(uint8_t*)0x7fff001fedf2 = t918;
    *(uint8_t*)0x7fff001fedf1 = t919;
    *(uint64_t*)0x7fff001fedf0 = v23162;

    // 0x180864023: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t913;
    *(uint8_t*)0x7fff001fee46 = t914;
    *(uint8_t*)0x7fff001fee45 = t915;
    *(uint8_t*)0x7fff001fee44 = t916;
    *(uint8_t*)0x7fff001fee43 = t917;
    *(uint8_t*)0x7fff001fee42 = t918;
    *(uint8_t*)0x7fff001fee41 = t919;
    *(uint64_t*)0x7fff001fee40 = v23162;

    // 0x18086402d: mov qword ptr [r10 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t920;
    *(uint8_t*)0x7fff001fee7e = t921;
    *(uint8_t*)0x7fff001fee7d = t922;
    *(uint8_t*)0x7fff001fee7c = t923;
    *(uint8_t*)0x7fff001fee7b = t924;
    *(uint8_t*)0x7fff001fee7a = t925;
    *(uint8_t*)0x7fff001fee79 = t926;
    *(uint64_t*)0x7fff001fee78 = v23188;

    // 0x180864038: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t927;
    *(uint8_t*)0x7fff001feebe = t928;
    *(uint8_t*)0x7fff001feebd = t929;
    *(uint8_t*)0x7fff001feebc = t930;
    *(uint8_t*)0x7fff001feebb = t931;
    *(uint8_t*)0x7fff001feeba = t932;
    *(uint8_t*)0x7fff001feeb9 = t933;
    *(uint64_t*)0x7fff001feeb8 = v23201;

    // 0x180864043: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t934;
    *(uint8_t*)0x7fff001feec6 = t935;
    *(uint8_t*)0x7fff001feec5 = t936;
    *(uint8_t*)0x7fff001feec4 = t937;
    *(uint8_t*)0x7fff001feec3 = t938;
    *(uint8_t*)0x7fff001feec2 = t939;
    *(uint8_t*)0x7fff001feec1 = t940;
    *(uint64_t*)0x7fff001feec0 = v23214;

    // 0x180864051: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v23227;

    // 0x180864058: mov qword ptr [r10 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t941;
    *(uint8_t*)0x7fff001feee6 = t942;
    *(uint8_t*)0x7fff001feee5 = t943;
    *(uint8_t*)0x7fff001feee4 = t944;
    *(uint8_t*)0x7fff001feee3 = t945;
    *(uint8_t*)0x7fff001feee2 = t946;
    *(uint8_t*)0x7fff001feee1 = t947;
    *(uint64_t*)0x7fff001feee0 = v22867;

    // 0x18086405f: mov qword ptr [r10 + 0xb8], r8
    *(uint8_t*)0x7fff001feeff = t948;
    *(uint8_t*)0x7fff001feefe = t949;
    *(uint8_t*)0x7fff001feefd = t950;
    *(uint8_t*)0x7fff001feefc = t951;
    *(uint8_t*)0x7fff001feefb = t952;
    *(uint8_t*)0x7fff001feefa = t953;
    *(uint8_t*)0x7fff001feef9 = t954;
    *(uint64_t*)0x7fff001feef8 = v22674;

    // 0x180864066: mov qword ptr [r10 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v22750;

    // 0x18086406d: mov qword ptr [r10 + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t955;
    *(uint8_t*)0x7fff001fef3e = t956;
    *(uint8_t*)0x7fff001fef3d = t957;
    *(uint8_t*)0x7fff001fef3c = t958;
    *(uint8_t*)0x7fff001fef3b = t959;
    *(uint8_t*)0x7fff001fef3a = t960;
    *(uint8_t*)0x7fff001fef39 = t961;
    *(uint64_t*)0x7fff001fef38 = v22845;

    // 0x180864074: mov qword ptr [r10 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t962;
    *(uint8_t*)0x7fff001fefb6 = t963;
    *(uint8_t*)0x7fff001fefb5 = t964;
    *(uint8_t*)0x7fff001fefb4 = t965;
    *(uint8_t*)0x7fff001fefb3 = t966;
    *(uint8_t*)0x7fff001fefb2 = t967;
    *(uint8_t*)0x7fff001fefb1 = t968;
    *(uint64_t*)0x7fff001fefb0 = v23007;

    // 0x1808641b3: mov qword ptr [r10 + 0x190], r15
    *(uint8_t*)0x7fff001fefd7 = t969;
    *(uint8_t*)0x7fff001fefd6 = t970;
    *(uint8_t*)0x7fff001fefd5 = t971;
    *(uint8_t*)0x7fff001fefd4 = t972;
    *(uint8_t*)0x7fff001fefd3 = t973;
    *(uint8_t*)0x7fff001fefd2 = t974;
    *(uint8_t*)0x7fff001fefd1 = t975;
    *(uint64_t*)0x7fff001fefd0 = v23715;
```
