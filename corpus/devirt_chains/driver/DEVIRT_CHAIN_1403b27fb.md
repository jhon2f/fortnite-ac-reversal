# Devirtualized pseudocode — chain driver_1403b27fb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b27fb` |
| seed | `0x56255aa30acc0e19` |
| insns_emulated | `3995` |
| expected_insns | `1561` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fdf76` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1394 |
| raw mem_writes | 6678 |
| stmts after lifting | 3408 |
| constant-only writes before fold | 1322 |
| constant-only writes after fold  | 1322 |
| byte-stores coalesced | 193 |
| stmts killed by DCE | 822 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.21 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fdf78
```

## CSE common sub-expressions

```
    t1 = (v2792 - v2807)
    t2 = (v2877 + v2807)
    t3 = (v3113 - v2889)
    t4 = (v3131 + v3104)
    t5 = (v3227 - v2889)
    t6 = (v3229 + v3209)
    t7 = (v3237 - v3147)
    t8 = (v3253 + v3245)
    t9 = (v4162 * v4149)
   t10 = (v4168 >> 0x1a)
   t11 = zext<?>(v4190)
   t12 = zext<?>(v4197)
   t13 = concat(0x0, ((v4214 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v4222)
   t15 = concat(0x0, ((v4237 == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v4241)
   t17 = zext<?>(v4256)
   t18 = zext<?>(v4274)
   t19 = concat(0x0, ((v4293 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v4301)
   t21 = zext<?>(v4304)
   t22 = zext<?>(v4312)
   t23 = zext<?>(v4332)
   t24 = concat(0x0, ((v4353 == 0) ? 0x1 : 0x0))
   t25 = concat(0x0, ((v4369 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v4373)
   t27 = zext<?>(v4381)
   t28 = zext<?>(v4389)
   t29 = zext<?>(v4404)
   t30 = zext<?>(v4413)
   t31 = concat(0x0, (((~(v4430) & ~(v4434)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v4445)
   t33 = zext<?>(v4467)
   t34 = concat(extract<63:8>(v4333), (((~(v4477) & ~(v4481)) == 1) ? 0x1 : 0x0))
   t35 = (v4485 + v4487)
   t36 = concat(0x0, ((((~(v4430) & ~(v4434)) == 1) ? 0x1 : 0x0) | (((~(v4477) & ~(v4481)) == 1) ? 0x1 : 0x0)))
   t37 = zext<?>(v4499)
   t38 = zext<?>(v4502)
   t39 = (v4511 << 0x1a)
   t40 = (v4414 | v4513)
   t41 = (v4527 & v4520)
   t42 = (v4536 >> 0x34)
   t43 = zext<?>(v4545)
   t44 = zext<?>(v4554)
   t45 = (v4555 << 0x34)
   t46 = (v4529 | v4557)
   t47 = (v4582 * v4564)
   t48 = (v5017 * v5015)
   t49 = zext<?>(v5456)
   t50 = zext<?>(v5459)
   t51 = zext<?>(v5475)
   t52 = concat(0x0, ((v5481 == 0) ? 0x1 : 0x0))
   t53 = zext<?>(v5487)
   t54 = zext<?>(v5496)
   t55 = zext<?>(v5519)
   t56 = concat(0x0, ((v5525 == 0) ? 0x1 : 0x0))
   t57 = concat(0x0, ((v5525 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v5531)
   t59 = zext<?>(v5539)
   t60 = zext<?>(v5547)
   t61 = zext<?>(v5556)
   t62 = zext<?>(v5567)
   t63 = zext<?>(v5571)
   t64 = concat(0x0, (((~(v5583) & ~(v5587)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5591)
   t66 = zext<?>(v5600)
   t67 = zext<?>(v5609)
   t68 = concat(0x0, (((~(v5626) & ~(v5630)) == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v5636)
   t70 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5661)
   t72 = zext<?>(v5669)
   t73 = zext<?>(v5677)
   t74 = zext<?>(v5686)
   t75 = zext<?>(v5695)
   t76 = zext<?>(v5706)
   t77 = zext<?>(v5714)
   t78 = (v5722 >> 0x3f)
   t79 = zext<?>(v5731)
   t80 = zext<?>(v5739)
   t81 = concat(extract<63:8>(v5724), (extract<7:0>(v5724) ^ extract<7:0>(v5739)))
   t82 = concat(extract<63:8>(v5754), (extract<7:0>(v5739) ^ extract<7:0>(v5714)))
   t83 = concat(extract<63:8>(v5754), ((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))))
   t84 = concat(extract<63:8>(v5754), (((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ extract<7:0>(v5714)))
   t85 = (v5601 << 0x1a)
   t86 = (v5572 | v5777)
   t87 = (v5791 & v5784)
   t88 = (v5696 << 0x34)
   t89 = (v5793 | v5800)
   t90 = (v5816 ^ v5814)
   t91 = (v5818 * v5814)
   t92 = (v5829 >> 0x3c)
   t93 = (v5838 >> 0x20)
   t94 = (v5840 >> (zext<64>(extract<7:0>(v5831)) & 0x3f))
   t95 = (v5856 ^ v5854)
   t96 = (v5858 * v5854)
   t97 = (v5869 >> 0x3c)
   t98 = (v5878 >> 0x20)
   t99 = (v5880 >> (zext<64>(extract<7:0>(v5871)) & 0x3f))
  t100 = (v5847 ^ v5825)
  t101 = (v5894 * v5814)
  t102 = (v5887 ^ v5865)
  t103 = (v5905 * v5854)
  t104 = (v5901 ^ v5912)
  t105 = (v5923 ^ v5916)
  t106 = (v5934 ^ v5932)
  t107 = (v5936 * v5932)
  t108 = (v5947 >> 0x3c)
  t109 = (v5956 >> 0x20)
  t110 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
  t111 = (v5965 ^ v5943)
  t112 = (v5972 * v5932)
  t113 = (v5979 ^ v5912)
  t114 = (v5990 ^ v5983)
  t115 = (v5992 | v5925)
  t116 = (v5807 ^ v6006)
  t117 = (v6008 * v6006)
  t118 = (v6019 >> 0x3c)
  t119 = (v6028 >> 0x20)
  t120 = (v6030 >> (zext<64>(extract<7:0>(v6021)) & 0x3f))
  t121 = (v6037 ^ v6015)
  t122 = (v6044 * v6006)
  t123 = (v6051 ^ v5912)
  t124 = (v6062 ^ v6055)
  t125 = (v6064 | v5999)
  t126 = concat(extract<63:8>(v5754), ~((((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ extract<7:0>(v5714))))
  t127 = concat(extract<63:8>(v6071), ((v6076 == 0) ? 0x1 : 0x0))
  t128 = concat(extract<63:8>(v6071), (((v6076 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ extract<7:0>(v5714)))))
  t129 = concat(extract<63:8>(v5740), (extract<7:0>(v5739) ^ (((v6076 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ extract<7:0>(v5714))))))
  t130 = concat(extract<63:8>(v5740), ((extract<7:0>(v5739) ^ (((v6076 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ extract<7:0>(v5714))))) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))))
  t131 = (v6107 ^ v6103)
  t132 = (v6109 * v6103)
  t133 = (v6120 >> 0x3c)
  t134 = (v6129 >> 0x20)
  t135 = (v6131 >> (zext<64>(extract<7:0>(v6122)) & 0x3f))
  t136 = (v6138 ^ v6116)
  t137 = (v6154 ^ v6152)
  t138 = (v6156 * v6152)
  t139 = (v6167 >> 0x3c)
  t140 = (v6176 >> 0x20)
  t141 = (v6178 >> (zext<64>(extract<7:0>(v6169)) & 0x3f))
  t142 = (v6145 * v6103)
  t143 = (v6185 ^ v6163)
  t144 = (v6196 * v6152)
  t145 = (v6192 ^ v6203)
  t146 = (v6216 ^ v6214)
  t147 = (v6218 * v6214)
  t148 = (v6229 >> 0x3c)
  t149 = (v6238 >> 0x20)
  t150 = (v6240 >> (zext<64>(extract<7:0>(v6231)) & 0x3f))
  t151 = (v6254 ^ v6207)
  t152 = (v6247 ^ v6225)
  t153 = (v6263 * v6214)
  t154 = (v6270 ^ v6203)
  t155 = (v6281 ^ v6274)
  t156 = (v6283 | v6256)
  t157 = (v6299 ^ v6297)
  t158 = (v6301 * v6297)
  t159 = (v6312 >> 0x3c)
  t160 = (v6321 >> 0x20)
  t161 = (v6323 >> (zext<64>(extract<7:0>(v6314)) & 0x3f))
  t162 = (v6330 ^ v6308)
  t163 = (v6337 * v6297)
  t164 = (v6344 ^ v6203)
  t165 = (v6355 ^ v6348)
  t166 = concat(extract<63:8>(v5740), (((extract<7:0>(v5739) ^ (((v6076 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ extract<7:0>(v5714))))) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ (((v6076 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ extract<7:0>(v5714))))))
  t167 = zext<?>(v6372)
  t168 = (v6390 * v6373)
  t169 = (v6373 * v6452)
  t170 = (v6458 + v6454)
  t171 = (v6357 | v6290)
  t172 = concat(0x0, ((v6497 == 1) ? 0x1 : 0x0))
  t173 = (v6505 ^ v6503)
  t174 = (v6507 * v6503)
  t175 = (v6518 >> 0x3c)
  t176 = (v6527 >> 0x20)
  t177 = (v6529 >> (zext<64>(extract<7:0>(v6520)) & 0x3f))
  t178 = zext<?>(v6543)
  t179 = (v6536 ^ v6514)
  t180 = (v6564 * v6503)
  t181 = (v6571 ^ v6203)
  t182 = (v6586 ^ v6582)
  t183 = (v6588 * v6582)
  t184 = (v6599 >> 0x3c)
  t185 = (v6608 >> 0x20)
  t186 = (v6610 >> (zext<64>(extract<7:0>(v6601)) & 0x3f))
  t187 = (v6626 ^ v6624)
  t188 = (v6628 * v6624)
  t189 = (v6639 >> 0x3c)
  t190 = (v6648 >> 0x20)
  t191 = (v6650 >> (zext<64>(extract<7:0>(v6641)) & 0x3f))
  t192 = (v6617 ^ v6595)
  t193 = (v6664 * v6582)
  t194 = (v6657 ^ v6635)
  t195 = (v6675 * v6624)
  t196 = (v6671 ^ v6682)
  t197 = (v6693 ^ v6686)
  t198 = (v6704 ^ v6702)
  t199 = (v6706 * v6702)
  t200 = (v6717 >> 0x3c)
  t201 = (v6726 >> 0x20)
  t202 = (v6728 >> (zext<64>(extract<7:0>(v6719)) & 0x3f))
  t203 = (v6735 ^ v6713)
  t204 = (v6742 * v6702)
  t205 = (v6749 ^ v6682)
  t206 = (v6760 ^ v6753)
  t207 = (v6771 ^ v6769)
  t208 = (v6775 * v6769)
  t209 = (v6786 >> 0x3c)
  t210 = (v6795 >> 0x20)
  t211 = (v6797 >> (zext<64>(extract<7:0>(v6788)) & 0x3f))
  t212 = (v6762 | v6695)
  t213 = (v6804 ^ v6782)
  t214 = (v6818 * v6769)
  t215 = (v6825 ^ v6682)
  t216 = (v6836 ^ v6829)
  t217 = (v6454 - v6472)
  t218 = (v6853 + v6575)
  t219 = (v6855 + v6845)
  t220 = (v6863 * v6551)
  t221 = (v6845 - v6871)
  t222 = (v6894 + v6886)
  t223 = (v6838 | v6811)
  t224 = concat(0x0, ((v6926 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v6936)
  t226 = (v6959 ^ v6957)
  t227 = (v6961 * v6957)
  t228 = (v6972 >> 0x3c)
  t229 = (v6981 >> 0x20)
  t230 = (v6983 >> (zext<64>(extract<7:0>(v6974)) & 0x3f))
  t231 = (v6990 ^ v6968)
  t232 = (v6997 * v6957)
  t233 = (v7004 ^ v6682)
  t234 = (v6886 + v7008)
  t235 = (v7026 - v6917)
  t236 = (v7047 + v7039)
  t237 = (v7049 * v6944)
  t238 = (v6917 + v7057)
  t239 = (v7063 - v7061)
  t240 = (v7073 + v7065)
  t241 = (v7087 ^ v7083)
  t242 = (v7089 * v7083)
  t243 = (v7100 >> 0x3c)
  t244 = (v7109 >> 0x20)
  t245 = (v7111 >> (zext<64>(extract<7:0>(v7102)) & 0x3f))
  t246 = (v7127 ^ v7125)
  t247 = (v7129 * v7125)
  t248 = (v7140 >> 0x3c)
  t249 = (v7149 >> 0x20)
  t250 = (v7151 >> (zext<64>(extract<7:0>(v7142)) & 0x3f))
  t251 = (v7118 ^ v7096)
  t252 = (v7165 * v7083)
  t253 = (v7158 ^ v7136)
  t254 = (v7176 * v7125)
  t255 = (v7183 ^ v7172)
  t256 = (v7194 ^ v7187)
  t257 = (v7205 ^ v7203)
  t258 = (v7207 * v7203)
  t259 = (v7218 >> 0x3c)
  t260 = (v7227 >> 0x20)
  t261 = (v7229 >> (zext<64>(extract<7:0>(v7220)) & 0x3f))
  t262 = (v7236 ^ v7214)
  t263 = (v7243 * v7203)
  t264 = (v7250 ^ v7172)
  t265 = (v7261 ^ v7254)
  t266 = (v7272 ^ v7270)
  t267 = (v7274 * v7270)
  t268 = (v7285 >> 0x3c)
  t269 = (v7294 >> 0x20)
  t270 = (v7296 >> (zext<64>(extract<7:0>(v7287)) & 0x3f))
  t271 = (v7263 | v7196)
  t272 = (v7303 ^ v7281)
  t273 = (v7317 * v7270)
  t274 = (v7324 ^ v7172)
  t275 = (v7335 ^ v7328)
  t276 = (v7337 | v7310)
  t277 = concat(0x0, ((v7386 == 1) ? 0x1 : 0x0))
  t278 = (v7445 ^ v7443)
  t279 = (v7447 * v7443)
  t280 = (v7458 >> 0x3c)
  t281 = (v7467 >> 0x20)
  t282 = (v7469 >> (zext<64>(extract<7:0>(v7460)) & 0x3f))
  t283 = zext<?>(v7483)
  t284 = (v7476 ^ v7454)
  t285 = (v7502 * v7443)
  t286 = (v7509 ^ v7172)
  t287 = (v6886 + v7513)
  t288 = (v7531 - v6917)
  t289 = (v7539 - v7057)
  t290 = (v7547 - v7370)
  t291 = (v7563 + v7555)
  t292 = (v7575 + v7573)
  t293 = (v7577 + v6468)
  t294 = (v7585 + v6871)
  t295 = (v7593 + v7061)
  t296 = (v7601 + v7370)
  t297 = (v7565 * v7484)
  t298 = (v7609 + v7617)
  t299 = (v6575 + v7573)
  t300 = (v7666 + v7658)
  t301 = (v7682 * v4149)
  t302 = zext<?>(v7688)
  t303 = zext<?>(v7693)
  t304 = zext<?>(v7701)
  t305 = zext<?>(v7704)
  t306 = zext<?>(v7713)
  t307 = zext<?>(v7720)
  t308 = zext<?>(v7729)
  t309 = zext<?>(v7734)
  t310 = zext<?>(v7742)
  t311 = zext<?>(v7752)
  t312 = (v7761 + v7629)
  t313 = (v7763 + 0x98075)
  t314 = (v7629 + v7761)
  t315 = (v7803 * v6373)
  t316 = (v7650 + v7805)
  t317 = (v7805 - v7817)
  t318 = (v7668 + v7832)
  t319 = (v7840 * v6544)
  t320 = (v7832 - v7848)
  t321 = zext<?>(v7903)
  t322 = zext<?>(v7906)
  t323 = zext<?>(v7914)
  t324 = zext<?>(v7922)
  t325 = zext<?>(v7930)
  t326 = zext<?>(v7938)
  t327 = (v7946 >> 0x1b)
  t328 = (v7955 >> 0x1b)
  t329 = zext<?>(v7964)
  t330 = zext<?>(v7967)
  t331 = zext<?>(v7982)
  t332 = zext<?>(v7985)
  t333 = concat(0x0, (((~(v8002) & ~(v8006)) == 1) ? 0x1 : 0x0))
  t334 = concat(0x0, (((~(v8019) & ~(v8023)) == 1) ? 0x1 : 0x0))
  t335 = zext<?>(v8036)
  t336 = zext<?>(v8039)
  t337 = zext<?>(v8050)
  t338 = zext<?>(v8065)
  t339 = zext<?>(v8074)
  t340 = zext<?>(v8085)
  t341 = zext<?>(v8100)
  t342 = zext<?>(v8123)
  t343 = zext<?>(v8143)
  t344 = concat(0x0, (((~(v8160) & ~(v8164)) == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v8168)
  t346 = zext<?>(v8182)
  t347 = zext<?>(v8193)
  t348 = zext<?>(v8201)
  t349 = concat(0x0, (((~(v8218) & ~(v8222)) == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v8233)
  t351 = zext<?>(v8242)
  t352 = zext<?>(v8253)
  t353 = (v8243 << 0x1b)
  t354 = (v8261 | v7939)
  t355 = (v8275 >> 0x36)
  t356 = (v7684 >> 0x36)
  t357 = zext<?>(v8291)
  t358 = zext<?>(v8294)
  t359 = concat(0x0, (((~(v8320) & ~(v8324)) == 1) ? 0x1 : 0x0))
  t360 = zext<?>(v8328)
  t361 = concat(0x0, ((v8349 == 1) ? 0x1 : 0x0))
  t362 = zext<?>(v8353)
  t363 = zext<?>(v8361)
  t364 = concat(0x0, ((v8381 == 1) ? 0x1 : 0x0))
  t365 = zext<?>(v8385)
  t366 = concat(0x0, (((~(v8402) & ~(v8406)) == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v8410)
  t368 = concat(0x0, (((~(v8427) & ~(v8431)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v8435)
  t370 = zext<?>(v8438)
  t371 = zext<?>(v8447)
  t372 = concat(0x0, ((v8468 == 1) ? 0x1 : 0x0))
  t373 = zext<?>(v8472)
  t374 = zext<?>(v8480)
  t375 = concat(0x0, (((~(v8497) & ~(v8501)) == 1) ? 0x1 : 0x0))
  t376 = concat(0x0, ((v8532 == 1) ? 0x1 : 0x0))
  t377 = zext<?>(v8536)
  t378 = zext<?>(v8544)
  t379 = zext<?>(v8552)
  t380 = zext<?>(v8561)
  t381 = zext<?>(v8570)
  t382 = zext<?>(v8579)
  t383 = zext<?>(v8588)
  t384 = zext<?>(v8597)
  t385 = (v8606 & v8268)
  t386 = (v8598 << 0x36)
  t387 = (v8608 - v8622)
  t388 = (v8624 + v8615)
  t389 = (v8646 * v8622)
  t390 = (v8648 - v8642)
  t391 = (v8652 * v8660)
  t392 = (v8662 + v8642)
  t393 = (v8674 * v8676)
  t394 = (v8678 + v8686)
  t395 = (v8696 + v8688)
  t396 = (v8688 + v7008)
  t397 = (v8706 - v8716)
  t398 = (v8739 + v8731)
  t399 = (v8753 | v8760)
  t400 = (v8741 * v8760)
  t401 = (v8795 | v8714)
  t402 = (v8804 * v8622)
  t403 = (v8806 - v8666)
  t404 = (v8666 + v8622)
  t405 = -(v8666)
  t406 = (v8828 - v8622)
  t407 = (v8810 * v8797)
  t408 = (v8818 + v8838)
  t409 = (v8830 + v4700)
  t410 = (v8852 - v8838)
  t411 = (v8820 - v8838)
  t412 = (v8844 + v8876)
  t413 = (v8868 - v8876)
  t414 = (v8888 * v7484)
  t415 = (v8896 + v8880)
  t416 = (v8921 * v8923)
  t417 = (v8937 * v8935)
  t418 = (v8939 + v8925)
  t419 = (v8931 * v8919)
  t420 = (v8955 * v8923)
  t421 = (v8957 + v8951)
  t422 = (v8961 * v8660)
  t423 = (v8943 + v8971)
  t424 = (v8951 - v8971)
  t425 = (v9193 + v7882)
  t426 = (v9195 * v8842)
  t427 = (v9218 - v9203)
  t428 = (v9228 + v9220)
  t429 = (v9278 * v8676)
  t430 = (v9251 + v9280)
  t431 = (v9280 - v9292)
  t432 = (v9270 + v9307)
  t433 = (v9323 + v8684)
  t434 = (v9325 + v9307)
  t435 = (v9315 * v8842)
  t436 = (v9333 - v9341)
  t437 = (v9364 + v9356)
  t438 = (v9397 * v9399)
  t439 = (v9399 * v8676)
  t440 = (v9431 * v8676)
  t441 = (v9450 * v8676)
  t442 = (v9467 * v8676)
  t443 = (v9484 * v8676)
  t444 = (v9389 * v8676)
  t445 = (v9433 * v9540)
  t446 = (v9546 + v9542)
  t447 = (v9542 - v9556)
  t448 = (v9568 + v9560)
  t449 = (v9570 * v8969)
  t450 = (v9560 - v9580)
  t451 = (v9603 + v9595)
  t452 = (v9605 * v8842)
  t453 = (v9595 - v9613)
  t454 = (v9636 + v9628)
  t455 = (v9628 - v9648)
  t456 = (v9671 + v9663)
  t457 = (v9683 + v2792)
  t458 = (v9538 * v9708)
  t459 = (v9725 * v9708)
  t460 = (v9731 * v9710)
  t461 = (v9727 + v9733)
  t462 = (v9866 * v9762)
  t463 = (v8640 | v9762)
  t464 = (v9885 * v9762)
  t465 = (v9902 * v9762)
  t466 = (v9681 * v9762)
  t467 = (v9762 | v9848)
  t468 = (v9941 * v9943)
  t469 = (v9943 * v9949)
  t470 = (v9945 + v8994)
  t471 = (v9951 + v8994)
  t472 = (v9955 * v9798)
  t473 = (v9975 + v9971)
  t474 = (v9963 - v9971)
  t475 = (v9985 * v9934)
  t476 = (v9995 + v9977)
  t477 = concat(extract<63:8>(v9999), 0x0)
  t478 = concat(extract<63:8>(v9919), ((v6926 == 0) ? 0x1 : 0x0))
  t479 = concat(extract<63:8>(v9919), (((v6926 == 0) ? 0x1 : 0x0) & 0x18))
  t480 = zext<?>(v10060)
  t481 = (v10061 | v9993)
  t482 = (v10051 * v10063)
  t483 = (v10108 * v10063)
  t484 = (v10139 | v10141)
  t485 = (v9878 | v10141)
  t486 = (v10143 | v10157)
  t487 = (v10150 | v10157)
  t488 = (v10186 * v4726)
  t489 = (v10193 - v9693)
  t490 = (v10205 * v10157)
  t491 = (v10211 * v4149)
  t492 = (v9733 - v9745)
  t493 = (v10213 + v10217)
  t494 = (v10236 * v10157)
  t495 = (v10157 * v10248)
  t496 = (v10254 * v10250)
  t497 = (v10256 + v10248)
  t498 = (v10274 * v10250)
  t499 = (v10270 + v10276)
  t500 = (v10280 * v10288)
  t501 = (v10260 + v10290)
  t502 = (v10276 - v10290)
  t503 = (v10302 * v9993)
  t504 = (v10310 + v10294)
  t505 = zext<?>(v10335)
  t506 = zext<?>(v10343)
  t507 = (v10352 - v10344)
  t508 = (v10364 * v10354)
  t509 = (v10366 + v10362)
  t510 = (v9874 + v10433)
  t511 = (v10460 | v10177)
  t512 = (v10469 * v10462)
  t513 = (v10475 + v10471)
  t514 = (v10477 * v4700)
  t515 = (v10571 * v10573)
  t516 = (v10575 + v9401)
  t517 = (v10587 * v10573)
  t518 = (v10589 + v4590)
  t519 = (v10593 * v10177)
  t520 = (v10601 + v10579)
  t521 = (v10624 * v4726)
  t522 = (v10626 + v10630)
  t523 = (v10640 - v10630)
  t524 = (v10632 + v10207)
  t525 = (v10642 - v10207)
  t526 = (v10197 - v10207)
  t527 = (v10658 * v10288)
  t528 = (v10650 + v10674)
  t529 = (v10666 - v10674)
  t530 = (v10686 * v9993)
  t531 = (v10694 + v10678)
  t532 = (v10721 * v10063)
  t533 = (v10754 * v9710)
  t534 = (v10760 * v10762)
  t535 = (v10756 + v10764)
  t536 = (v10768 + v9745)
  t537 = (v10784 * v10762)
  t538 = (v10786 + v10790)
  t539 = (v10792 - v10244)
  t540 = (v10800 * v10288)
  t541 = (v10812 * v10762)
  t542 = (v10814 + v10790)
  t543 = (v10776 + v10244)
  t544 = (v10818 - v10244)
  t545 = (v10826 + v10808)
  t546 = (v10834 - v10808)
  t547 = (v10850 * v9993)
  t548 = (v10858 + v10842)
  t549 = (v10881 + v7817)
  t550 = (v10883 + v7848)
  t551 = (v10891 + v9203)
  t552 = (v10909 + v10907)
  t553 = (v10911 + v9887)
  t554 = (v10940 + v9452)
  t555 = (v10942 + v9341)
  t556 = (v10960 + v10958)
  t557 = (v10962 + v9904)
  t558 = (v10989 + v9469)
  t559 = (v10999 + v10991)
  t560 = (v11001 + v8780)
  t561 = (v11030 + v9486)
  t562 = (v11057 + v11059)
  t563 = (v11061 + 0x98075)
  t564 = (v9556 + v9501)
  t565 = (v11077 + v9580)
  t566 = (v11085 + v9613)
  t567 = (v11093 + v9648)
  t568 = (v11101 + v9919)
  t569 = (v11117 + v11109)
  t570 = (v11119 + v11069)
  t571 = extract<63:56>(v2048)
  t572 = extract<55:48>(v2048)
  t573 = extract<47:40>(v2048)
  t574 = extract<39:32>(v2048)
  t575 = extract<31:24>(v2048)
  t576 = extract<23:16>(v2048)
  t577 = extract<15:8>(v2048)
  t578 = extract<63:56>(v2050)
  t579 = extract<55:48>(v2050)
  t580 = extract<47:40>(v2050)
  t581 = extract<39:32>(v2050)
  t582 = extract<31:24>(v2050)
  t583 = extract<23:16>(v2050)
  t584 = extract<15:8>(v2050)
  t585 = extract<63:56>(v2054)
  t586 = extract<55:48>(v2054)
  t587 = extract<47:40>(v2054)
  t588 = extract<39:32>(v2054)
  t589 = extract<31:24>(v2054)
  t590 = extract<23:16>(v2054)
  t591 = extract<15:8>(v2054)
  t592 = extract<63:56>(v2058)
  t593 = extract<55:48>(v2058)
  t594 = extract<47:40>(v2058)
  t595 = extract<39:32>(v2058)
  t596 = extract<31:24>(v2058)
  t597 = extract<23:16>(v2058)
  t598 = extract<15:8>(v2058)
  t599 = extract<63:56>(v2056)
  t600 = extract<55:48>(v2056)
  t601 = extract<47:40>(v2056)
  t602 = extract<39:32>(v2056)
  t603 = extract<31:24>(v2056)
  t604 = extract<23:16>(v2056)
  t605 = extract<15:8>(v2056)
  t606 = extract<63:56>(v2051)
  t607 = extract<55:48>(v2051)
  t608 = extract<47:40>(v2051)
  t609 = extract<39:32>(v2051)
  t610 = extract<31:24>(v2051)
  t611 = extract<23:16>(v2051)
  t612 = extract<15:8>(v2051)
  t613 = extract<63:56>(v2053)
  t614 = extract<55:48>(v2053)
  t615 = extract<47:40>(v2053)
  t616 = extract<39:32>(v2053)
  t617 = extract<31:24>(v2053)
  t618 = extract<23:16>(v2053)
  t619 = extract<15:8>(v2053)
  t620 = extract<63:56>(v2055)
  t621 = extract<55:48>(v2055)
  t622 = extract<47:40>(v2055)
  t623 = extract<39:32>(v2055)
  t624 = extract<31:24>(v2055)
  t625 = extract<23:16>(v2055)
  t626 = extract<15:8>(v2055)
  t627 = extract<63:56>(v2057)
  t628 = extract<55:48>(v2057)
  t629 = extract<47:40>(v2057)
  t630 = extract<39:32>(v2057)
  t631 = extract<31:24>(v2057)
  t632 = extract<23:16>(v2057)
  t633 = extract<15:8>(v2057)
  t634 = extract<63:56>(v2403)
  t635 = extract<55:48>(v2403)
  t636 = extract<47:40>(v2403)
  t637 = extract<39:32>(v2403)
  t638 = extract<31:24>(v2403)
  t639 = extract<23:16>(v2403)
  t640 = extract<15:8>(v2403)
  t641 = extract<63:56>(v2059)
  t642 = extract<55:48>(v2059)
  t643 = extract<47:40>(v2059)
  t644 = extract<39:32>(v2059)
  t645 = extract<31:24>(v2059)
  t646 = extract<23:16>(v2059)
  t647 = extract<15:8>(v2059)
  t648 = extract<63:56>(v2049)
  t649 = extract<55:48>(v2049)
  t650 = extract<47:40>(v2049)
  t651 = extract<39:32>(v2049)
  t652 = extract<31:24>(v2049)
  t653 = extract<23:16>(v2049)
  t654 = extract<15:8>(v2049)
  t655 = extract<63:56>(v2792)
  t656 = extract<55:48>(v2792)
  t657 = extract<47:40>(v2792)
  t658 = extract<39:32>(v2792)
  t659 = extract<31:24>(v2792)
  t660 = extract<23:16>(v2792)
  t661 = extract<15:8>(v2792)
  t662 = extract<63:56>(v2889)
  t663 = extract<55:48>(v2889)
  t664 = extract<47:40>(v2889)
  t665 = extract<39:32>(v2889)
  t666 = extract<31:24>(v2889)
  t667 = extract<23:16>(v2889)
  t668 = extract<15:8>(v2889)
  t669 = extract<63:56>(v3147)
  t670 = extract<55:48>(v3147)
  t671 = extract<47:40>(v3147)
  t672 = extract<39:32>(v3147)
  t673 = extract<31:24>(v3147)
  t674 = extract<23:16>(v3147)
  t675 = extract<15:8>(v3147)
  t676 = extract<63:56>(v3445)
  t677 = extract<55:48>(v3445)
  t678 = extract<47:40>(v3445)
  t679 = extract<39:32>(v3445)
  t680 = extract<31:24>(v3445)
  t681 = extract<23:16>(v3445)
  t682 = extract<15:8>(v3445)
  t683 = extract<63:56>(v4149)
  t684 = extract<55:48>(v4149)
  t685 = extract<47:40>(v4149)
  t686 = extract<39:32>(v4149)
  t687 = extract<31:24>(v4149)
  t688 = extract<23:16>(v4149)
  t689 = extract<15:8>(v4149)
  t690 = extract<63:56>(v4170)
  t691 = extract<55:48>(v4170)
  t692 = extract<47:40>(v4170)
  t693 = extract<39:32>(v4170)
  t694 = extract<31:24>(v4170)
  t695 = extract<23:16>(v4170)
  t696 = extract<15:8>(v4170)
  t697 = extract<31:0>((0x3f + v4164))
  t698 = (v4190 & 0x3ffffff)
  t699 = (v4197 - 0x3f)
  t700 = extract<31:0>((v4220 + v4177))
  t701 = (v4222 & 0x3ffffff)
  t702 = (extract<31:0>(v4239) & extract<31:0>(v4220))
  t703 = extract<31:24>(v4241)
  t704 = extract<23:16>(v4241)
  t705 = extract<15:8>(v4241)
  t706 = extract<31:0>((v4164 + v4193))
  t707 = extract<63:56>(v4164)
  t708 = extract<55:48>(v4164)
  t709 = extract<47:40>(v4164)
  t710 = extract<39:32>(v4164)
  t711 = extract<31:24>(v4164)
  t712 = extract<23:16>(v4164)
  t713 = extract<15:8>(v4164)
  t714 = (v4256 & 0x3ffffff)
  t715 = (v4274 - 0x3ffffc0)
  t716 = extract<31:0>((v4299 + v4223))
  t717 = (v4301 - 0x1)
  t718 = (v4222 + extract<31:0>(v4299))
  t719 = (v4304 & 0x3ffffff)
  t720 = (v4332 - 0x3ffffff)
  t721 = (v4312 & 0x3ffffff)
  t722 = (extract<31:0>(v4371) & extract<31:0>(v4299))
  t723 = (v4373 | extract<31:0>(v4355))
  t724 = (v4190 | 0x3ffffc0)
  t725 = extract<31:24>(v4389)
  t726 = extract<23:16>(v4389)
  t727 = extract<15:8>(v4389)
  t728 = (v4256 - v4389)
  t729 = (v4404 & 0x3ffffff)
  t730 = (v4413 - v4274)
  t731 = extract<31:0>(v4436)
  t732 = (v4312 - extract<31:0>(v4436))
  t733 = extract<63:56>(v4446)
  t734 = extract<55:48>(v4446)
  t735 = extract<47:40>(v4446)
  t736 = extract<39:32>(v4446)
  t737 = extract<31:24>(v4445)
  t738 = extract<23:16>(v4445)
  t739 = extract<15:8>(v4445)
  t740 = (v4445 & 0x3ffffff)
  t741 = (v4467 - v4332)
  t742 = ((((~(v4430) & ~(v4434)) == 1) ? 0x1 : 0x0) | (((~(v4477) & ~(v4481)) == 1) ? 0x1 : 0x0))
  t743 = zext<?>(v4498)
  t744 = (v4381 - v4499)
  t745 = (extract<31:0>(v4538) + v4241)
  t746 = extract<31:0>((v4503 + v4546))
  t747 = extract<63:56>(v4564)
  t748 = extract<55:48>(v4564)
  t749 = extract<47:40>(v4564)
  t750 = extract<39:32>(v4564)
  t751 = extract<31:24>(v4564)
  t752 = extract<23:16>(v4564)
  t753 = extract<15:8>(v4564)
  t754 = extract<63:56>(v4590)
  t755 = extract<55:48>(v4590)
  t756 = extract<47:40>(v4590)
  t757 = extract<39:32>(v4590)
  t758 = extract<31:24>(v4590)
  t759 = extract<23:16>(v4590)
  t760 = extract<15:8>(v4590)
  t761 = extract<63:56>(v4622)
  t762 = extract<55:48>(v4622)
  t763 = extract<47:40>(v4622)
  t764 = extract<39:32>(v4622)
  t765 = extract<31:24>(v4622)
  t766 = extract<23:16>(v4622)
  t767 = extract<15:8>(v4622)
  t768 = extract<63:56>(v4635)
  t769 = extract<55:48>(v4635)
  t770 = extract<47:40>(v4635)
  t771 = extract<39:32>(v4635)
  t772 = extract<31:24>(v4635)
  t773 = extract<23:16>(v4635)
  t774 = extract<15:8>(v4635)
  t775 = extract<63:56>(v4648)
  t776 = extract<55:48>(v4648)
  t777 = extract<47:40>(v4648)
  t778 = extract<39:32>(v4648)
  t779 = extract<31:24>(v4648)
  t780 = extract<23:16>(v4648)
  t781 = extract<15:8>(v4648)
  t782 = extract<63:56>(v4661)
  t783 = extract<55:48>(v4661)
  t784 = extract<47:40>(v4661)
  t785 = extract<39:32>(v4661)
  t786 = extract<31:24>(v4661)
  t787 = extract<23:16>(v4661)
  t788 = extract<15:8>(v4661)
  t789 = extract<63:56>(v4687)
  t790 = extract<55:48>(v4687)
  t791 = extract<47:40>(v4687)
  t792 = extract<39:32>(v4687)
  t793 = extract<31:24>(v4687)
  t794 = extract<23:16>(v4687)
  t795 = extract<15:8>(v4687)
  t796 = extract<63:56>(v4700)
  t797 = extract<55:48>(v4700)
  t798 = extract<47:40>(v4700)
  t799 = extract<39:32>(v4700)
  t800 = extract<31:24>(v4700)
  t801 = extract<23:16>(v4700)
  t802 = extract<15:8>(v4700)
  t803 = extract<63:56>(v4726)
  t804 = extract<55:48>(v4726)
  t805 = extract<47:40>(v4726)
  t806 = extract<39:32>(v4726)
  t807 = extract<31:24>(v4726)
  t808 = extract<23:16>(v4726)
  t809 = extract<15:8>(v4726)
  t810 = extract<63:56>(v5019)
  t811 = extract<55:48>(v5019)
  t812 = extract<47:40>(v5019)
  t813 = extract<39:32>(v5019)
  t814 = extract<31:24>(v5019)
  t815 = extract<23:16>(v5019)
  t816 = extract<15:8>(v5019)
  t817 = extract<63:56>(v5034)
  t818 = extract<55:48>(v5034)
  t819 = extract<47:40>(v5034)
  t820 = extract<39:32>(v5034)
  t821 = extract<31:24>(v5034)
  t822 = extract<23:16>(v5034)
  t823 = extract<15:8>(v5034)
  t824 = extract<31:0>(v5454)
  t825 = -(v5456)
  t826 = (v5459 & 0x3ffffff)
  t827 = (extract<31:0>(v5485) + extract<31:0>(v5483))
  t828 = -(v5487)
  t829 = (v5496 & 0x3ffffff)
  t830 = (extract<31:0>(v5529) & extract<31:0>(v5483))
  t831 = (v5531 | extract<31:0>(v5527))
  t832 = (extract<31:0>(v4220) + concat(v4326, v4327, v4328, v4329))
  t833 = (v5547 - extract<31:0>(v5483))
  t834 = ~(v4389)
  t835 = extract<15:0>(v5567)
  t836 = zext<?>(v5570)
  t837 = (v5475 - v5571)
  t838 = (v5556 + extract<31:0>(v5589))
  t839 = (v5591 - extract<31:0>(v4436))
  t840 = (0x3ffffff & v5600)
  t841 = (v5519 - v5609)
  t842 = (v4445 + extract<31:0>(v5589))
  t843 = (v5636 & 0x3ffffff)
  t844 = (extract<31:0>(v5659) & extract<31:0>(v5589))
  t845 = (v5661 | extract<31:0>(v5632))
  t846 = (v4502 + v4241)
  t847 = (v5677 - v5539)
  t848 = (v5686 + v5669)
  t849 = (v5695 >> 0xb)
  t850 = (v5706 & 0x1)
  t851 = (v4545 >> 0xb)
  t852 = (v5731 & 0x1)
  t853 = (((extract<7:0>(v5739) ^ (((v6076 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ extract<7:0>(v5714))))) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ (((v6076 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v5739) ^ extract<7:0>(v5714)) & (extract<7:0>(v5724) ^ extract<7:0>(v5739))) ^ extract<7:0>(v5714)))))
  t854 = zext<?>(v6371)
  t855 = extract<63:56>(v6373)
  t856 = extract<55:48>(v6373)
  t857 = extract<47:40>(v6373)
  t858 = extract<39:32>(v6373)
  t859 = extract<31:24>(v6372)
  t860 = extract<23:16>(v6372)
  t861 = extract<15:8>(v6372)
  t862 = extract<63:56>(v6398)
  t863 = extract<55:48>(v6398)
  t864 = extract<47:40>(v6398)
  t865 = extract<39:32>(v6398)
  t866 = extract<31:24>(v6398)
  t867 = extract<23:16>(v6398)
  t868 = extract<15:8>(v6398)
  t869 = extract<63:56>(v6468)
  t870 = extract<55:48>(v6468)
  t871 = extract<47:40>(v6468)
  t872 = extract<39:32>(v6468)
  t873 = extract<31:24>(v6468)
  t874 = extract<23:16>(v6468)
  t875 = extract<15:8>(v6468)
  t876 = (extract<31:0>(v6501) & 0x1)
  t877 = extract<63:56>(v6544)
  t878 = extract<55:48>(v6544)
  t879 = extract<47:40>(v6544)
  t880 = extract<39:32>(v6544)
  t881 = extract<31:24>(v6543)
  t882 = extract<23:16>(v6543)
  t883 = extract<15:8>(v6543)
  t884 = (extract<31:0>(v6930) & 0x1)
  t885 = extract<63:56>(v6937)
  t886 = extract<55:48>(v6937)
  t887 = extract<47:40>(v6937)
  t888 = extract<39:32>(v6937)
  t889 = extract<31:24>(v6936)
  t890 = extract<23:16>(v6936)
  t891 = extract<15:8>(v6936)
  t892 = extract<63:56>(v7008)
  t893 = extract<55:48>(v7008)
  t894 = extract<47:40>(v7008)
  t895 = extract<39:32>(v7008)
  t896 = extract<31:24>(v7008)
  t897 = extract<23:16>(v7008)
  t898 = extract<15:8>(v7008)
  t899 = extract<63:56>(v6917)
  t900 = extract<55:48>(v6917)
  t901 = extract<47:40>(v6917)
  t902 = extract<39:32>(v6917)
  t903 = extract<31:24>(v6917)
  t904 = extract<23:16>(v6917)
  t905 = extract<15:8>(v6917)
  t906 = (extract<31:0>(v7441) & 0x1)
  t907 = extract<63:56>(v7484)
  t908 = extract<55:48>(v7484)
  t909 = extract<47:40>(v7484)
  t910 = extract<39:32>(v7484)
  t911 = extract<31:24>(v7483)
  t912 = extract<23:16>(v7483)
  t913 = extract<15:8>(v7483)
  t914 = extract<63:56>(v7513)
  t915 = extract<55:48>(v7513)
  t916 = extract<47:40>(v7513)
  t917 = extract<39:32>(v7513)
  t918 = extract<31:24>(v7513)
  t919 = extract<23:16>(v7513)
  t920 = extract<15:8>(v7513)
  t921 = extract<31:0>(v7684)
  t922 = (v7688 | extract<31:0>(v7691))
  t923 = extract<31:0>((v7691 + (v7684 * 0x2)))
  t924 = (v7701 - v7693)
  t925 = extract<31:0>((v7684 + v7691))
  t926 = (v7713 - v7693)
  t927 = extract<31:0>((0x1 + v7684))
  t928 = (v7720 & v7729)
  t929 = (v7704 + 0x1)
  t930 = (v7742 - v7734)
  t931 = extract<63:56>(v7765)
  t932 = extract<55:48>(v7765)
  t933 = extract<47:40>(v7765)
  t934 = extract<39:32>(v7765)
  t935 = extract<31:24>(v7765)
  t936 = extract<23:16>(v7765)
  t937 = extract<15:8>(v7765)
  t938 = extract<63:56>(v7784)
  t939 = extract<55:48>(v7784)
  t940 = extract<47:40>(v7784)
  t941 = extract<39:32>(v7784)
  t942 = extract<31:24>(v7784)
  t943 = extract<23:16>(v7784)
  t944 = extract<15:8>(v7784)
  t945 = extract<63:56>(v7817)
  t946 = extract<55:48>(v7817)
  t947 = extract<47:40>(v7817)
  t948 = extract<39:32>(v7817)
  t949 = extract<31:24>(v7817)
  t950 = extract<23:16>(v7817)
  t951 = extract<15:8>(v7817)
  t952 = extract<63:56>(v7848)
  t953 = extract<55:48>(v7848)
  t954 = extract<47:40>(v7848)
  t955 = extract<39:32>(v7848)
  t956 = extract<31:24>(v7848)
  t957 = extract<23:16>(v7848)
  t958 = extract<15:8>(v7848)
  t959 = extract<63:56>(v7863)
  t960 = extract<55:48>(v7863)
  t961 = extract<47:40>(v7863)
  t962 = extract<39:32>(v7863)
  t963 = extract<31:24>(v7863)
  t964 = extract<23:16>(v7863)
  t965 = extract<15:8>(v7863)
  t966 = extract<63:56>(v7882)
  t967 = extract<55:48>(v7882)
  t968 = extract<47:40>(v7882)
  t969 = extract<39:32>(v7882)
  t970 = extract<31:24>(v7882)
  t971 = extract<23:16>(v7882)
  t972 = extract<15:8>(v7882)
  t973 = (v7903 & 0x7ffffff)
  t974 = (v7713 & 0x7ffffff)
  t975 = (v7720 & 0x7ffffff)
  t976 = (v7742 & 0x7ffffff)
  t977 = (v7752 & 0x7ffffff)
  t978 = extract<31:0>(v7957)
  t979 = (v7964 & 0x7ffffff)
  t980 = extract<31:24>(v7967)
  t981 = extract<23:16>(v7967)
  t982 = extract<15:8>(v7967)
  t983 = (v7982 | extract<31:0>(v7948))
  t984 = (v7906 - v7914)
  t985 = (v7922 - v7914)
  t986 = extract<31:0>(v8025)
  t987 = extract<31:0>((v7957 + v7948))
  t988 = (v8036 + extract<31:0>(v8008))
  t989 = (v8039 & 0x7ffffff)
  t990 = extract<31:24>(v8050)
  t991 = extract<23:16>(v8050)
  t992 = extract<15:8>(v8050)
  t993 = (v8039 - v7985)
  t994 = (v8065 - extract<31:0>(v8025))
  t995 = (v8074 & 0x7ffffff)
  t996 = extract<31:24>(v8085)
  t997 = extract<23:16>(v8085)
  t998 = extract<15:8>(v8085)
  t999 = (v7729 & 0x7ffffff)
  t1000 = extract<31:24>(v8100)
  t1001 = extract<23:16>(v8100)
  t1002 = extract<15:8>(v8100)
  t1003 = (v8100 - 0x1)
  t1004 = (extract<31:0>(v8034) + zext<?>(v8117))
  t1005 = extract<63:56>(v8124)
  t1006 = extract<55:48>(v8124)
  t1007 = extract<47:40>(v8124)
  t1008 = extract<39:32>(v8124)
  t1009 = extract<31:24>(v8123)
  t1010 = extract<23:16>(v8123)
  t1011 = extract<15:8>(v8123)
  t1012 = (v8123 & 0x1f)
  t1013 = (v8100 - v7930)
  t1014 = extract<31:0>((v8075 + v8166))
  t1015 = extract<63:56>(v8169)
  t1016 = extract<55:48>(v8169)
  t1017 = extract<47:40>(v8169)
  t1018 = extract<39:32>(v8169)
  t1019 = extract<31:24>((v8075 + v8166))
  t1020 = extract<23:16>((v8075 + v8166))
  t1021 = extract<15:8>((v8075 + v8166))
  t1022 = (v8168 + v8143)
  t1023 = (v8182 & 0x7ffffff)
  t1024 = (v8074 & v8143)
  t1025 = (v7938 - v7930)
  t1026 = extract<31:0>(v8224)
  t1027 = (v8201 + extract<31:0>(v8224))
  t1028 = (v8182 - v8233)
  t1029 = (v8242 & 0x7ffffff)
  t1030 = extract<31:0>(v8284)
  t1031 = (v8291 | extract<31:0>(v8277))
  t1032 = extract<31:24>(v8294)
  t1033 = extract<23:16>(v8294)
  t1034 = extract<15:8>(v8294)
  t1035 = (v7967 - v8050)
  t1036 = (extract<31:0>(v7948) + extract<31:0>(v8008))
  t1037 = (v8328 & 0x7ffffff)
  t1038 = (extract<31:0>(v8351) & extract<31:0>(v8008))
  t1039 = (v8353 | extract<31:0>(v8326))
  t1040 = (extract<31:0>((v8075 + v8166)) & 0x7ffffff)
  t1041 = (extract<31:0>(v8383) & extract<31:0>(v8166))
  t1042 = (v8143 - v8193)
  t1043 = (extract<31:0>(v8408) | v8385)
  t1044 = (v8085 - v8050)
  t1045 = (v7985 + v8435)
  t1046 = -(v8438)
  t1047 = (v8447 & 0x7ffffff)
  t1048 = (extract<31:0>(v8470) & v8435)
  t1049 = (v8472 | extract<31:0>(v8433))
  t1050 = (v8253 - v8193)
  t1051 = extract<63:56>(v8507)
  t1052 = extract<55:48>(v8507)
  t1053 = extract<47:40>(v8507)
  t1054 = extract<39:32>(v8507)
  t1055 = extract<31:24>(v8507)
  t1056 = extract<23:16>(v8507)
  t1057 = extract<15:8>(v8507)
  t1058 = (extract<31:0>(v8534) & extract<31:0>(v8224))
  t1059 = (v8536 | extract<31:0>(v8503))
  t1060 = (v8480 + v8294)
  t1061 = (v8552 + v8544)
  t1062 = (extract<31:0>(v8284) + extract<31:0>(v8277))
  t1063 = (v8570 + v8361)
  t1064 = (v8579 + v8410)
  t1065 = (v8588 - v8561)
  t1066 = extract<63:56>(v8716)
  t1067 = extract<55:48>(v8716)
  t1068 = extract<47:40>(v8716)
  t1069 = extract<39:32>(v8716)
  t1070 = extract<31:24>(v8716)
  t1071 = extract<23:16>(v8716)
  t1072 = extract<15:8>(v8716)
  t1073 = extract<63:56>(v8762)
  t1074 = extract<55:48>(v8762)
  t1075 = extract<47:40>(v8762)
  t1076 = extract<39:32>(v8762)
  t1077 = extract<31:24>(v8762)
  t1078 = extract<23:16>(v8762)
  t1079 = extract<15:8>(v8762)
  t1080 = extract<63:56>(v8780)
  t1081 = extract<55:48>(v8780)
  t1082 = extract<47:40>(v8780)
  t1083 = extract<39:32>(v8780)
  t1084 = extract<31:24>(v8780)
  t1085 = extract<23:16>(v8780)
  t1086 = extract<15:8>(v8780)
  t1087 = extract<63:56>(v8900)
  t1088 = extract<55:48>(v8900)
  t1089 = extract<47:40>(v8900)
  t1090 = extract<39:32>(v8900)
  t1091 = extract<31:24>(v8900)
  t1092 = extract<23:16>(v8900)
  t1093 = extract<15:8>(v8900)
  t1094 = extract<63:56>(v8975)
  t1095 = extract<55:48>(v8975)
  t1096 = extract<47:40>(v8975)
  t1097 = extract<39:32>(v8975)
  t1098 = extract<31:24>(v8975)
  t1099 = extract<23:16>(v8975)
  t1100 = extract<15:8>(v8975)
  t1101 = extract<63:56>(v9203)
  t1102 = extract<55:48>(v9203)
  t1103 = extract<47:40>(v9203)
  t1104 = extract<39:32>(v9203)
  t1105 = extract<31:24>(v9203)
  t1106 = extract<23:16>(v9203)
  t1107 = extract<15:8>(v9203)
  t1108 = extract<63:56>(v9230)
  t1109 = extract<55:48>(v9230)
  t1110 = extract<47:40>(v9230)
  t1111 = extract<39:32>(v9230)
  t1112 = extract<31:24>(v9230)
  t1113 = extract<23:16>(v9230)
  t1114 = extract<15:8>(v9230)
  t1115 = extract<63:56>(v9292)
  t1116 = extract<55:48>(v9292)
  t1117 = extract<47:40>(v9292)
  t1118 = extract<39:32>(v9292)
  t1119 = extract<31:24>(v9292)
  t1120 = extract<23:16>(v9292)
  t1121 = extract<15:8>(v9292)
  t1122 = extract<63:56>(v9341)
  t1123 = extract<55:48>(v9341)
  t1124 = extract<47:40>(v9341)
  t1125 = extract<39:32>(v9341)
  t1126 = extract<31:24>(v9341)
  t1127 = extract<23:16>(v9341)
  t1128 = extract<15:8>(v9341)
  t1129 = extract<63:56>(v9366)
  t1130 = extract<55:48>(v9366)
  t1131 = extract<47:40>(v9366)
  t1132 = extract<39:32>(v9366)
  t1133 = extract<31:24>(v9366)
  t1134 = extract<23:16>(v9366)
  t1135 = extract<15:8>(v9366)
  t1136 = extract<63:56>(v9401)
  t1137 = extract<55:48>(v9401)
  t1138 = extract<47:40>(v9401)
  t1139 = extract<39:32>(v9401)
  t1140 = extract<31:24>(v9401)
  t1141 = extract<23:16>(v9401)
  t1142 = extract<15:8>(v9401)
  t1143 = extract<63:56>(v9416)
  t1144 = extract<55:48>(v9416)
  t1145 = extract<47:40>(v9416)
  t1146 = extract<39:32>(v9416)
  t1147 = extract<31:24>(v9416)
  t1148 = extract<23:16>(v9416)
  t1149 = extract<15:8>(v9416)
  t1150 = extract<63:56>(v9435)
  t1151 = extract<55:48>(v9435)
  t1152 = extract<47:40>(v9435)
  t1153 = extract<39:32>(v9435)
  t1154 = extract<31:24>(v9435)
  t1155 = extract<23:16>(v9435)
  t1156 = extract<15:8>(v9435)
  t1157 = extract<63:56>(v9452)
  t1158 = extract<55:48>(v9452)
  t1159 = extract<47:40>(v9452)
  t1160 = extract<39:32>(v9452)
  t1161 = extract<31:24>(v9452)
  t1162 = extract<23:16>(v9452)
  t1163 = extract<15:8>(v9452)
  t1164 = extract<63:56>(v9469)
  t1165 = extract<55:48>(v9469)
  t1166 = extract<47:40>(v9469)
  t1167 = extract<39:32>(v9469)
  t1168 = extract<31:24>(v9469)
  t1169 = extract<23:16>(v9469)
  t1170 = extract<15:8>(v9469)
  t1171 = extract<63:56>(v9486)
  t1172 = extract<55:48>(v9486)
  t1173 = extract<47:40>(v9486)
  t1174 = extract<39:32>(v9486)
  t1175 = extract<31:24>(v9486)
  t1176 = extract<23:16>(v9486)
  t1177 = extract<15:8>(v9486)
  t1178 = extract<63:56>(v9501)
  t1179 = extract<55:48>(v9501)
  t1180 = extract<47:40>(v9501)
  t1181 = extract<39:32>(v9501)
  t1182 = extract<31:24>(v9501)
  t1183 = extract<23:16>(v9501)
  t1184 = extract<15:8>(v9501)
  t1185 = extract<63:56>(v8676)
  t1186 = extract<55:48>(v8676)
  t1187 = extract<47:40>(v8676)
  t1188 = extract<39:32>(v8676)
  t1189 = extract<63:56>(v9580)
  t1190 = extract<55:48>(v9580)
  t1191 = extract<47:40>(v9580)
  t1192 = extract<39:32>(v9580)
  t1193 = extract<31:24>(v9580)
  t1194 = extract<23:16>(v9580)
  t1195 = extract<15:8>(v9580)
  t1196 = extract<63:56>(v9613)
  t1197 = extract<55:48>(v9613)
  t1198 = extract<47:40>(v9613)
  t1199 = extract<39:32>(v9613)
  t1200 = extract<31:24>(v9613)
  t1201 = extract<23:16>(v9613)
  t1202 = extract<15:8>(v9613)
  t1203 = extract<63:56>(v9648)
  t1204 = extract<55:48>(v9648)
  t1205 = extract<47:40>(v9648)
  t1206 = extract<39:32>(v9648)
  t1207 = extract<31:24>(v9648)
  t1208 = extract<23:16>(v9648)
  t1209 = extract<15:8>(v9648)
  t1210 = extract<63:56>(v9693)
  t1211 = extract<55:48>(v9693)
  t1212 = extract<47:40>(v9693)
  t1213 = extract<39:32>(v9693)
  t1214 = extract<31:24>(v9693)
  t1215 = extract<23:16>(v9693)
  t1216 = extract<15:8>(v9693)
  t1217 = extract<63:56>(v9710)
  t1218 = extract<55:48>(v9710)
  t1219 = extract<47:40>(v9710)
  t1220 = extract<39:32>(v9710)
  t1221 = extract<31:24>(v9710)
  t1222 = extract<23:16>(v9710)
  t1223 = extract<15:8>(v9710)
  t1224 = extract<63:56>(v9745)
  t1225 = extract<55:48>(v9745)
  t1226 = extract<47:40>(v9745)
  t1227 = extract<39:32>(v9745)
  t1228 = extract<31:24>(v9745)
  t1229 = extract<23:16>(v9745)
  t1230 = extract<15:8>(v9745)
  t1231 = extract<63:56>(v8842)
  t1232 = extract<55:48>(v8842)
  t1233 = extract<47:40>(v8842)
  t1234 = extract<39:32>(v8842)
  t1235 = extract<31:24>(v8842)
  t1236 = extract<23:16>(v8842)
  t1237 = extract<15:8>(v8842)
  t1238 = extract<63:56>(v9887)
  t1239 = extract<55:48>(v9887)
  t1240 = extract<47:40>(v9887)
  t1241 = extract<39:32>(v9887)
  t1242 = extract<31:24>(v9887)
  t1243 = extract<23:16>(v9887)
  t1244 = extract<15:8>(v9887)
  t1245 = extract<63:56>(v9904)
  t1246 = extract<55:48>(v9904)
  t1247 = extract<47:40>(v9904)
  t1248 = extract<39:32>(v9904)
  t1249 = extract<31:24>(v9904)
  t1250 = extract<23:16>(v9904)
  t1251 = extract<15:8>(v9904)
  t1252 = extract<63:56>(v9919)
  t1253 = extract<55:48>(v9919)
  t1254 = extract<47:40>(v9919)
  t1255 = extract<39:32>(v9919)
  t1256 = extract<31:24>(v9919)
  t1257 = extract<23:16>(v9919)
  t1258 = extract<15:8>(v9919)
  t1259 = extract<63:56>(v9999)
  t1260 = extract<55:48>(v9999)
  t1261 = extract<47:40>(v9999)
  t1262 = extract<39:32>(v9999)
  t1263 = extract<31:24>(v9999)
  t1264 = extract<23:16>(v9999)
  t1265 = extract<15:8>(v9999)
  t1266 = (((v6926 == 0) ? 0x1 : 0x0) & 0x18)
  t1267 = zext<?>(v10059)
  t1268 = extract<63:56>(v10063)
  t1269 = extract<55:48>(v10063)
  t1270 = extract<47:40>(v10063)
  t1271 = extract<39:32>(v10063)
  t1272 = extract<31:24>(v10063)
  t1273 = extract<23:16>(v10063)
  t1274 = extract<15:8>(v10063)
  t1275 = extract<63:56>(v10085)
  t1276 = extract<55:48>(v10085)
  t1277 = extract<47:40>(v10085)
  t1278 = extract<39:32>(v10085)
  t1279 = extract<31:24>(v10085)
  t1280 = extract<23:16>(v10085)
  t1281 = extract<15:8>(v10085)
  t1282 = extract<63:56>(v10120)
  t1283 = extract<55:48>(v10120)
  t1284 = extract<47:40>(v10120)
  t1285 = extract<39:32>(v10120)
  t1286 = extract<31:24>(v10120)
  t1287 = extract<23:16>(v10120)
  t1288 = extract<15:8>(v10120)
  t1289 = extract<63:56>(v10159)
  t1290 = extract<55:48>(v10159)
  t1291 = extract<47:40>(v10159)
  t1292 = extract<39:32>(v10159)
  t1293 = extract<31:24>(v10159)
  t1294 = extract<23:16>(v10159)
  t1295 = extract<15:8>(v10159)
  t1296 = extract<63:56>(v10217)
  t1297 = extract<55:48>(v10217)
  t1298 = extract<47:40>(v10217)
  t1299 = extract<39:32>(v10217)
  t1300 = extract<31:24>(v10217)
  t1301 = extract<23:16>(v10217)
  t1302 = extract<15:8>(v10217)
  t1303 = extract<63:56>(v10314)
  t1304 = extract<55:48>(v10314)
  t1305 = extract<47:40>(v10314)
  t1306 = extract<39:32>(v10314)
  t1307 = extract<31:24>(v10314)
  t1308 = extract<23:16>(v10314)
  t1309 = extract<15:8>(v10314)
  t1310 = (v8123 << 0x1b)
  t1311 = (v10335 + v8100)
  t1312 = extract<63:56>(v10370)
  t1313 = extract<55:48>(v10370)
  t1314 = extract<47:40>(v10370)
  t1315 = extract<39:32>(v10370)
  t1316 = extract<31:24>(v10370)
  t1317 = extract<23:16>(v10370)
  t1318 = extract<15:8>(v10370)
  t1319 = extract<63:56>(v10441)
  t1320 = extract<55:48>(v10441)
  t1321 = extract<47:40>(v10441)
  t1322 = extract<39:32>(v10441)
  t1323 = extract<31:24>(v10441)
  t1324 = extract<23:16>(v10441)
  t1325 = extract<15:8>(v10441)
  t1326 = extract<63:56>(v10485)
  t1327 = extract<55:48>(v10485)
  t1328 = extract<47:40>(v10485)
  t1329 = extract<39:32>(v10485)
  t1330 = extract<31:24>(v10485)
  t1331 = extract<23:16>(v10485)
  t1332 = extract<15:8>(v10485)
  t1333 = extract<63:56>(v10605)
  t1334 = extract<55:48>(v10605)
  t1335 = extract<47:40>(v10605)
  t1336 = extract<39:32>(v10605)
  t1337 = extract<31:24>(v10605)
  t1338 = extract<23:16>(v10605)
  t1339 = extract<15:8>(v10605)
  t1340 = extract<63:56>(v10698)
  t1341 = extract<55:48>(v10698)
  t1342 = extract<47:40>(v10698)
  t1343 = extract<39:32>(v10698)
  t1344 = extract<31:24>(v10698)
  t1345 = extract<23:16>(v10698)
  t1346 = extract<15:8>(v10698)
  t1347 = extract<63:56>(v10733)
  t1348 = extract<55:48>(v10733)
  t1349 = extract<47:40>(v10733)
  t1350 = extract<39:32>(v10733)
  t1351 = extract<31:24>(v10733)
  t1352 = extract<23:16>(v10733)
  t1353 = extract<15:8>(v10733)
  t1354 = extract<63:56>(v10862)
  t1355 = extract<55:48>(v10862)
  t1356 = extract<47:40>(v10862)
  t1357 = extract<39:32>(v10862)
  t1358 = extract<31:24>(v10862)
  t1359 = extract<23:16>(v10862)
  t1360 = extract<15:8>(v10862)
  t1361 = extract<63:56>(v10919)
  t1362 = extract<55:48>(v10919)
  t1363 = extract<47:40>(v10919)
  t1364 = extract<39:32>(v10919)
  t1365 = extract<31:24>(v10919)
  t1366 = extract<23:16>(v10919)
  t1367 = extract<15:8>(v10919)
  t1368 = extract<63:56>(v10970)
  t1369 = extract<55:48>(v10970)
  t1370 = extract<47:40>(v10970)
  t1371 = extract<39:32>(v10970)
  t1372 = extract<31:24>(v10970)
  t1373 = extract<23:16>(v10970)
  t1374 = extract<15:8>(v10970)
  t1375 = extract<63:56>(v11009)
  t1376 = extract<55:48>(v11009)
  t1377 = extract<47:40>(v11009)
  t1378 = extract<39:32>(v11009)
  t1379 = extract<31:24>(v11009)
  t1380 = extract<23:16>(v11009)
  t1381 = extract<15:8>(v11009)
  t1382 = extract<63:56>(v11038)
  t1383 = extract<55:48>(v11038)
  t1384 = extract<47:40>(v11038)
  t1385 = extract<39:32>(v11038)
  t1386 = extract<31:24>(v11038)
  t1387 = extract<23:16>(v11038)
  t1388 = extract<15:8>(v11038)
  t1389 = extract<7:0>(v11193)
  t1390 = (0x2 * extract<7:0>(v11193))
  t1391 = (0x3 * extract<7:0>(v11193))
  t1392 = (0x4 * extract<7:0>(v11193))
  t1393 = (0x5 * extract<7:0>(v11193))
  t1394 = (0x6 * extract<7:0>(v11193))
  t1395 = (0x7 * extract<7:0>(v11193))
  t1396 = (0x8 * extract<7:0>(v11193))
  t1397 = (0x9 * extract<7:0>(v11193))
  t1398 = (0xa * extract<7:0>(v11193))
  t1399 = (0xb * extract<7:0>(v11193))
  t1400 = (0xc * extract<7:0>(v11193))
  t1401 = (0xd * extract<7:0>(v11193))
  t1402 = (0xe * extract<7:0>(v11193))
  t1403 = (0xf * extract<7:0>(v11193))
  t1404 = (0x10 * extract<7:0>(v11193))
  t1405 = (0x11 * extract<7:0>(v11193))
  t1406 = (0x12 * extract<7:0>(v11193))
  t1407 = (0x13 * extract<7:0>(v11193))
  t1408 = (0x14 * extract<7:0>(v11193))
  t1409 = (0x15 * extract<7:0>(v11193))
  t1410 = (0x16 * extract<7:0>(v11193))
  t1411 = (0x17 * extract<7:0>(v11193))
  t1412 = (0x18 * extract<7:0>(v11193))
  t1413 = (0x19 * extract<7:0>(v11193))
  t1414 = (0x1a * extract<7:0>(v11193))
  t1415 = (0x1b * extract<7:0>(v11193))
  t1416 = (0x1c * extract<7:0>(v11193))
  t1417 = (0x1d * extract<7:0>(v11193))
  t1418 = (0x1e * extract<7:0>(v11193))
  t1419 = (0x1f * extract<7:0>(v11193))
  t1420 = (0x20 * extract<7:0>(v11193))
  t1421 = (0x21 * extract<7:0>(v11193))
  t1422 = (0x22 * extract<7:0>(v11193))
  t1423 = (0x23 * extract<7:0>(v11193))
  t1424 = (0x24 * extract<7:0>(v11193))
  t1425 = (0x25 * extract<7:0>(v11193))
  t1426 = (0x26 * extract<7:0>(v11193))
  t1427 = (0x27 * extract<7:0>(v11193))
  t1428 = (0x28 * extract<7:0>(v11193))
  t1429 = (0x29 * extract<7:0>(v11193))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414aef62: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c94e58: mov rbp, rsp
    rbp = v2770;

    // 0x140c94e62: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140c94e71: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x140c94e80: sub rdi, rsi
    rdi = t1;

    // 0x140c94eb5: imul rdi, rcx
    rdi = v2809;

    // 0x140c94eb9: add rdi, rsi
    rdi = t2;

    // 0x140c94ebc: mov r11, rdi
    r11 = v2881;

    // 0x140c94ee5: mov rdi, rcx
    rdi = v2922;

    // 0x140c94ee8: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140c94f1a: mov r9, rdx
    r9 = v2932;

    // 0x140c94f1d: mov r10, rdx
    r10 = v2932;

    // 0x140c94f40: mov rdx, rcx
    rdx = v3040;

    // 0x140c94f4a: mov rdx, r10
    rdx = v2976;

    // 0x140c94f7a: sub rbx, r11
    rbx = t3;

    // 0x140c94f7d: add rbx, rax
    rbx = t4;

    // 0x140c94f80: imul rbx, rdi
    rbx = v3139;

    // 0x140c94f9e: mov rdx, r8
    rdx = v2805;

    // 0x140c94fa7: mov r8, rcx
    r8 = v3192;

    // 0x140c94fbf: mov rcx, rsi
    rcx = v2926;

    // 0x140c94fc2: sub rcx, r11
    rcx = t5;

    // 0x140c94fc5: add rcx, rax
    rcx = t6;

    // 0x140c94fc8: sub rcx, rbx
    rcx = t7;

    // 0x140c94fd5: add rax, rcx
    rax = t8;

    // 0x140c94fd8: mov r10, rax
    r10 = v3255;

    // 0x140c94ff5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x140c95020: add rcx, rsi
    rcx = v3276;

    // 0x140c95023: imul rcx, rdi
    rcx = v3309;

    // 0x140c95027: add rax, rcx
    rax = v3317;

    // 0x140c9503a: mov r9, rdx
    r9 = v3284;

    // 0x140c95040: mov rcx, rdx
    rcx = v3284;

    // 0x140c95051: mov rdx, r11
    rdx = v3386;

    // 0x140c9505f: mov rdi, rsi
    rdi = v3399;

    // 0x140c95074: add rdi, rax
    rdi = v3412;

    // 0x140c95077: mov r14, rdi
    r14 = v3427;

    // 0x140c9507a: add rdi, rdx
    rdi = v3392;

    // 0x140c9507d: imul r10, r8
    r10 = v3263;

    // 0x140c950d1: mov rbx, rdx
    rbx = v3469;

    // 0x140c95125: mov rax, qword ptr [rbp - 0x160]
    rax = v3284;

    // 0x140c95143: mov rcx, rdx
    rcx = v3469;

    // 0x140c95208: btr r11, 0x3f
    r11 = v3961;

    // 0x140c95217: mov rax, qword ptr [rbp - 0x28]
    rax = v3340;

    // 0x140c9521e: imul rax, qword ptr [rbp - 8]
    rax = v4116;

    // 0x140c9522b: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x140c95232: mov rax, qword ptr [rax + 0x170]
    rax = v2049;

    // 0x140c95247: imul rcx, rax
    rcx = t9;

    // 0x140c9524b: mov rax, rcx
    rax = v4164;

    // 0x140c9524e: shr rax, 0x1a
    rax = t10;

    // 0x140c95252: mov rdx, rax
    rdx = v4170;

    // 0x140c9525c: lea r13d, [rcx + 0x3f]
    r13 = t11;

    // 0x140c95265: mov eax, r13d
    rax = t11;

    // 0x140c95268: and eax, ebx
    rax = t12;

    // 0x140c95270: setb r10b
    r10 = t13;

    // 0x140c95274: lea esi, [r10 + rdx]
    rsi = t14;

    // 0x140c95281: sete r9b
    r9 = t15;

    // 0x140c95285: and r9d, r10d
    r9 = t16;

    // 0x140c9528c: lea r8d, [rcx + rbx]
    r8 = t17;

    // 0x140c95290: mov rdx, rcx
    rdx = v4164;

    // 0x140c95297: mov r11d, r8d
    r11 = t17;

    // 0x140c9529a: and r11d, ebx
    r11 = t18;

    // 0x140c952a8: setb al
    rax = t19;

    // 0x140c952ab: lea r14d, [rax + rsi]
    r14 = t20;

    // 0x140c952af: dec r14d
    r14 = t21;

    // 0x140c952b2: add esi, eax
    rsi = t22;

    // 0x140c952bb: and r14d, ebx
    r14 = t23;

    // 0x140c952c4: setne r12b
    r12 = t24;

    // 0x140c952d0: sete dil
    rdi = t25;

    // 0x140c952d4: and edi, eax
    rdi = t26;

    // 0x140c952d6: or edi, r12d
    rdi = t27;

    // 0x140c952d9: or r13d, r15d
    r13 = t28;

    // 0x140c952e3: sub r8d, r13d
    r8 = t29;

    // 0x140c952e6: and r8d, ebx
    r8 = t30;

    // 0x140c952ef: seta r15b
    r15 = t31;

    // 0x140c952f7: sub esi, r15d
    rsi = t32;

    // 0x140c952fa: mov r11d, esi
    r11 = t32;

    // 0x140c95301: and r11d, ebx
    r11 = t33;

    // 0x140c95307: seta r14b
    r14 = t34;

    // 0x140c9530b: mov rax, qword ptr [rbp - 0x20]
    rax = v2889;

    // 0x140c9530f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3147;

    // 0x140c95316: lea r11, [rax + rcx]
    r11 = t35;

    // 0x140c9531a: or r15b, r14b
    r15 = t36;

    // 0x140c9531d: movzx r14d, r15b
    r14 = t37;

    // 0x140c95321: sub edi, r14d
    rdi = t38;

    // 0x140c95324: mov r14, rsi
    r14 = v4446;

    // 0x140c95327: shl r14, 0x1a
    r14 = t39;

    // 0x140c9532b: or r8, r14
    r8 = t40;

    // 0x140c95338: and rax, r8
    rax = t41;

    // 0x140c9533b: mov r15, rdx
    r15 = v4259;

    // 0x140c9533e: shr r15, 0x34
    r15 = t42;

    // 0x140c95342: add r15d, r9d
    r15 = t43;

    // 0x140c95345: lea r8d, [rdi + r15]
    r8 = t44;

    // 0x140c95349: shl r8, 0x34
    r8 = t45;

    // 0x140c9534d: or rax, r8
    rax = t46;

    // 0x140c95361: imul r8, rax
    r8 = t47;

    // 0x140c95365: mov rax, qword ptr [rbp - 0xc0]
    rax = v2673;

    // 0x140c9536c: add r8, qword ptr [rax + 0x128]
    r8 = v4584;

    // 0x140c9537a: mov r8, qword ptr [rax]
    r8 = v2710;

    // 0x140c95384: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x140c9538c: mov r8, qword ptr [rax + 0x30]
    r8 = v2050;

    // 0x140c95394: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x140c9539f: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x140c953ad: mov r8, qword ptr [rax + 0xc0]
    r8 = v2390;

    // 0x140c953bb: mov r8, qword ptr [rax + 0xe8]
    r8 = v2051;

    // 0x140c953c9: mov r8, qword ptr [rax + 0x100]
    r8 = v2055;

    // 0x140c953e5: mov rax, qword ptr [rax + 0x150]
    rax = v2403;

    // 0x140c953f3: mov rax, qword ptr [rbp - 0x148]
    rax = v3445;

    // 0x140c953fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4128;

    // 0x140c95408: mov rax, qword ptr [rbp - 0x10]
    rax = v2932;

    // 0x140c95423: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2989;

    // 0x140c9542b: mov r12, r8
    r12 = v4788;

    // 0x140c95443: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3060;

    // 0x140c9547b: imul r14, r8
    r14 = v4868;

    // 0x140c9549a: mov r12, rax
    r12 = v4910;

    // 0x140c954d2: mov r11, r14
    r11 = v4988;

    // 0x140c954d8: imul r11, r8
    r11 = v4992;

    // 0x140c954ed: mov r9, qword ptr [rbp - 0x98]
    r9 = v4726;

    // 0x140c954f4: imul r9, r11
    r9 = t48;

    // 0x140c954fc: add rax, r9
    rax = v5019;

    // 0x140c95506: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2932;

    // 0x140c95520: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2989;

    // 0x140c9553d: mov r9, qword ptr [rbp - 0x58]
    r9 = v3060;

    // 0x140c95564: mov rax, r14
    rax = v4988;

    // 0x140c9556a: imul rax, r8
    rax = v5171;

    // 0x140c95590: mov r14, rax
    r14 = v5224;

    // 0x140c955c0: mov rax, rcx
    rax = v5284;

    // 0x140c955d7: mov r11, rsi
    r11 = v5306;

    // 0x140c955dd: imul r11, r8
    r11 = v5310;

    // 0x140c9561d: mov rax, rsi
    rax = v5306;

    // 0x140c95623: imul rax, r8
    rax = v5431;

    // 0x140c9562e: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4164;

    // 0x140c95632: mov r14d, esi
    r14 = t49;

    // 0x140c95635: neg r14d
    r14 = t50;

    // 0x140c9563a: and r14d, ebx
    r14 = t51;

    // 0x140c9563d: setne al
    rax = t52;

    // 0x140c95640: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4170;

    // 0x140c95647: add ecx, eax
    rcx = t53;

    // 0x140c95649: neg ecx
    rcx = t54;

    // 0x140c95651: and ecx, ebx
    rcx = t55;

    // 0x140c95653: setne r8b
    r8 = t56;

    // 0x140c95657: sete r11b
    r11 = t57;

    // 0x140c9565b: and r11d, eax
    r11 = t58;

    // 0x140c9565e: or r11d, r8d
    r11 = t59;

    // 0x140c95661: add r10d, dword ptr [rbp - 0x90]
    r10 = t60;

    // 0x140c95668: sub r10d, eax
    r10 = t61;

    // 0x140c9566b: mov eax, dword ptr [rbp - 0x88]
    rax = t28;

    // 0x140c95671: not eax
    rax = t62;

    // 0x140c95673: movzx r8d, ax
    r8 = t63;

    // 0x140c9567c: seta al
    rax = t64;

    // 0x140c9567f: add r10d, eax
    r10 = t65;

    // 0x140c95682: sub r10d, dword ptr [rbp - 0x80]
    r10 = t66;

    // 0x140c95686: and ebx, r10d
    rbx = t67;

    // 0x140c9568e: seta r9b
    r9 = t68;

    // 0x140c95692: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4446;

    // 0x140c95696: add ecx, eax
    rcx = t69;

    // 0x140c956a0: sete dl
    rdx = t70;

    // 0x140c956a3: and edx, eax
    rdx = t71;

    // 0x140c956a5: or edx, r9d
    rdx = t72;

    // 0x140c956a8: add edi, dword ptr [rbp - 0x30]
    rdi = t73;

    // 0x140c956ab: sub edi, r11d
    rdi = t74;

    // 0x140c956ae: add edi, edx
    rdi = t75;

    // 0x140c956b0: mov eax, edi
    rax = t75;

    // 0x140c956b2: shr eax, 0xb
    rax = t76;

    // 0x140c956b5: and eax, 1
    rax = t77;

    // 0x140c956b8: mov rbx, rsi
    rbx = v5454;

    // 0x140c956bb: shr rbx, 0x3f
    rbx = t78;

    // 0x140c956bf: shr r15d, 0xb
    r15 = t79;

    // 0x140c956c3: and r15d, 1
    r15 = t80;

    // 0x140c956c7: xor bl, r15b
    rbx = t81;

    // 0x140c956ca: mov edx, r15d
    rdx = t80;

    // 0x140c956cd: xor dl, al
    rdx = t82;

    // 0x140c956cf: and dl, bl
    rdx = t83;

    // 0x140c956d1: xor dl, al
    rdx = t84;

    // 0x140c956d3: shl r10, 0x1a
    r10 = t85;

    // 0x140c956d7: or r8, r10
    r8 = t86;

    // 0x140c956e4: and rsi, r8
    rsi = t87;

    // 0x140c956e7: shl rdi, 0x34
    rdi = t88;

    // 0x140c956eb: or rsi, rdi
    rsi = t89;

    // 0x140c956f8: mov r9, rsi
    r9 = v5807;

    // 0x140c956fb: xor r9, r8
    r9 = t90;

    // 0x140c956fe: imul r9, r8
    r9 = t91;

    // 0x140c95702: mov rcx, r9
    rcx = v5825;

    // 0x140c95705: shr rcx, 0x3c
    rcx = t92;

    // 0x140c95709: mov rdi, r9
    rdi = v5825;

    // 0x140c9570c: shr rdi, 0x20
    rdi = t93;

    // 0x140c95710: shr rdi, cl
    rdi = t94;

    // 0x140c9571d: mov r11, rsi
    r11 = v5807;

    // 0x140c95720: xor r11, r10
    r11 = t95;

    // 0x140c95723: imul r11, r10
    r11 = t96;

    // 0x140c95727: mov rcx, r11
    rcx = v5865;

    // 0x140c9572a: shr rcx, 0x3c
    rcx = t97;

    // 0x140c9572e: mov rax, r11
    rax = v5865;

    // 0x140c95731: shr rax, 0x20
    rax = t98;

    // 0x140c95735: shr rax, cl
    rax = t99;

    // 0x140c95738: xor rdi, r9
    rdi = t100;

    // 0x140c9573b: imul rdi, r8
    rdi = t101;

    // 0x140c9573f: xor rax, r11
    rax = t102;

    // 0x140c95742: imul rax, r10
    rax = t103;

    // 0x140c95746: xor rdi, rax
    rdi = t104;

    // 0x140c95753: xor r8, rdi
    r8 = t105;

    // 0x140c95760: mov r9, rsi
    r9 = v5807;

    // 0x140c95763: xor r9, rdi
    r9 = t106;

    // 0x140c95766: imul r9, rdi
    r9 = t107;

    // 0x140c9576a: mov rcx, r9
    rcx = v5943;

    // 0x140c9576d: shr rcx, 0x3c
    rcx = t108;

    // 0x140c95771: mov r10, r9
    r10 = v5943;

    // 0x140c95774: shr r10, 0x20
    r10 = t109;

    // 0x140c95778: shr r10, cl
    r10 = t110;

    // 0x140c9577b: xor r10, r9
    r10 = t111;

    // 0x140c9577e: imul r10, rdi
    r10 = t112;

    // 0x140c95782: xor r10, rax
    r10 = t113;

    // 0x140c9578f: xor rdi, r10
    rdi = t114;

    // 0x140c95792: or rdi, r8
    rdi = t115;

    // 0x140c9579f: xor rsi, r8
    rsi = t116;

    // 0x140c957a2: imul rsi, r8
    rsi = t117;

    // 0x140c957a6: mov rcx, rsi
    rcx = v6015;

    // 0x140c957a9: shr rcx, 0x3c
    rcx = t118;

    // 0x140c957ad: mov r9, rsi
    r9 = v6015;

    // 0x140c957b0: shr r9, 0x20
    r9 = t119;

    // 0x140c957b4: shr r9, cl
    r9 = t120;

    // 0x140c957b7: xor r9, rsi
    r9 = t121;

    // 0x140c957ba: imul r9, r8
    r9 = t122;

    // 0x140c957be: xor r9, rax
    r9 = t123;

    // 0x140c957cb: xor rax, r9
    rax = t124;

    // 0x140c957ce: or rax, rdi
    rax = t125;

    // 0x140c957d1: not dl
    rdx = t126;

    // 0x140c957d3: setne al
    rax = t127;

    // 0x140c957d6: and al, dl
    rax = t128;

    // 0x140c957d8: xor r15b, al
    r15 = t129;

    // 0x140c957db: and r15b, bl
    r15 = t130;

    // 0x140c957e8: mov r10, qword ptr [rbp - 0x50]
    r10 = v4622;

    // 0x140c957ec: mov rdx, r10
    rdx = v6105;

    // 0x140c957ef: xor rdx, rdi
    rdx = t131;

    // 0x140c957f2: imul rdx, rdi
    rdx = t132;

    // 0x140c957f6: mov rcx, rdx
    rcx = v6116;

    // 0x140c957f9: shr rcx, 0x3c
    rcx = t133;

    // 0x140c957fd: mov rsi, rdx
    rsi = v6116;

    // 0x140c95800: shr rsi, 0x20
    rsi = t134;

    // 0x140c95804: shr rsi, cl
    rsi = t135;

    // 0x140c95807: xor rsi, rdx
    rsi = t136;

    // 0x140c95814: mov r9, r10
    r9 = v6105;

    // 0x140c95817: xor r9, r8
    r9 = t137;

    // 0x140c9581a: imul r9, r8
    r9 = t138;

    // 0x140c9581e: mov rcx, r9
    rcx = v6163;

    // 0x140c95821: shr rcx, 0x3c
    rcx = t139;

    // 0x140c95825: mov rdx, r9
    rdx = v6163;

    // 0x140c95828: shr rdx, 0x20
    rdx = t140;

    // 0x140c9582c: shr rdx, cl
    rdx = t141;

    // 0x140c9582f: imul rsi, rdi
    rsi = t142;

    // 0x140c95833: xor rdx, r9
    rdx = t143;

    // 0x140c95836: imul rdx, r8
    rdx = t144;

    // 0x140c9583a: xor rsi, rdx
    rsi = t145;

    // 0x140c95847: mov r8, r10
    r8 = v6105;

    // 0x140c9584a: xor r8, rdi
    r8 = t146;

    // 0x140c9584d: imul r8, rdi
    r8 = t147;

    // 0x140c95851: mov rcx, r8
    rcx = v6225;

    // 0x140c95854: shr rcx, 0x3c
    rcx = t148;

    // 0x140c95858: mov r9, r8
    r9 = v6225;

    // 0x140c9585b: shr r9, 0x20
    r9 = t149;

    // 0x140c9585f: shr r9, cl
    r9 = t150;

    // 0x140c9586c: xor rcx, rsi
    rcx = t151;

    // 0x140c9586f: xor r9, r8
    r9 = t152;

    // 0x140c95872: imul r9, rdi
    r9 = t153;

    // 0x140c95876: xor r9, rdx
    r9 = t154;

    // 0x140c95883: xor rsi, r9
    rsi = t155;

    // 0x140c95886: or rsi, rcx
    rsi = t156;

    // 0x140c95893: mov r8, r10
    r8 = v6105;

    // 0x140c95896: xor r8, rdi
    r8 = t157;

    // 0x140c95899: imul r8, rdi
    r8 = t158;

    // 0x140c9589d: mov rcx, r8
    rcx = v6308;

    // 0x140c958a0: shr rcx, 0x3c
    rcx = t159;

    // 0x140c958a4: mov r9, r8
    r9 = v6308;

    // 0x140c958a7: shr r9, 0x20
    r9 = t160;

    // 0x140c958ab: shr r9, cl
    r9 = t161;

    // 0x140c958ae: xor r9, r8
    r9 = t162;

    // 0x140c958b1: imul r9, rdi
    r9 = t163;

    // 0x140c958b5: xor r9, rdx
    r9 = t164;

    // 0x140c958c2: xor rcx, r9
    rcx = t165;

    // 0x140c958c5: xor r15b, al
    r15 = t166;

    // 0x140c958c8: movzx r14d, r15b
    r14 = t167;

    // 0x140c958e2: imul rax, r14
    rax = t168;

    // 0x140c958ea: mov rax, qword ptr [rbp - 0x18]
    rax = v3182;

    // 0x140c958f8: mov r13, rax
    r13 = v6413;

    // 0x140c958fb: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2864;

    // 0x140c95913: imul r14, rax
    r14 = t169;

    // 0x140c95921: add rax, r14
    rax = t170;

    // 0x140c95924: imul rax, rdi
    rax = v6460;

    // 0x140c95928: mov rdi, rax
    rdi = v6468;

    // 0x140c95931: or rcx, rsi
    rcx = t171;

    // 0x140c95934: sete al
    rax = t172;

    // 0x140c95937: mov rsi, rax
    rsi = v6499;

    // 0x140c95944: mov r8, r10
    r8 = v6105;

    // 0x140c95947: xor r8, rax
    r8 = t173;

    // 0x140c9594a: imul r8, rax
    r8 = t174;

    // 0x140c9594e: mov rcx, r8
    rcx = v6514;

    // 0x140c95951: shr rcx, 0x3c
    rcx = t175;

    // 0x140c95955: mov r12, r8
    r12 = v6514;

    // 0x140c95958: shr r12, 0x20
    r12 = t176;

    // 0x140c9595c: shr r12, cl
    r12 = t177;

    // 0x140c9595f: and esi, r9d
    rsi = t178;

    // 0x140c95962: mov rbx, rsi
    rbx = v6544;

    // 0x140c95969: xor r12, r8
    r12 = t179;

    // 0x140c9596c: imul r12, rax
    r12 = t180;

    // 0x140c95970: xor r12, rdx
    r12 = t181;

    // 0x140c9597d: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4661;

    // 0x140c95984: mov r9, rsi
    r9 = v6584;

    // 0x140c95987: xor r9, rax
    r9 = t182;

    // 0x140c9598a: imul r9, rax
    r9 = t183;

    // 0x140c9598e: mov rcx, r9
    rcx = v6595;

    // 0x140c95991: shr rcx, 0x3c
    rcx = t184;

    // 0x140c95995: mov rdx, r9
    rdx = v6595;

    // 0x140c95998: shr rdx, 0x20
    rdx = t185;

    // 0x140c9599c: shr rdx, cl
    rdx = t186;

    // 0x140c959a9: mov r11, rsi
    r11 = v6584;

    // 0x140c959ac: xor r11, r10
    r11 = t187;

    // 0x140c959af: imul r11, r10
    r11 = t188;

    // 0x140c959b3: mov rcx, r11
    rcx = v6635;

    // 0x140c959b6: shr rcx, 0x3c
    rcx = t189;

    // 0x140c959ba: mov r8, r11
    r8 = v6635;

    // 0x140c959bd: shr r8, 0x20
    r8 = t190;

    // 0x140c959c1: shr r8, cl
    r8 = t191;

    // 0x140c959c4: xor rdx, r9
    rdx = t192;

    // 0x140c959c7: imul rdx, rax
    rdx = t193;

    // 0x140c959cb: xor r8, r11
    r8 = t194;

    // 0x140c959ce: imul r8, r10
    r8 = t195;

    // 0x140c959d2: xor rdx, r8
    rdx = t196;

    // 0x140c959df: xor rax, rdx
    rax = t197;

    // 0x140c959ec: mov r9, rsi
    r9 = v6584;

    // 0x140c959ef: xor r9, rdx
    r9 = t198;

    // 0x140c959f2: imul r9, rdx
    r9 = t199;

    // 0x140c959f6: mov rcx, r9
    rcx = v6713;

    // 0x140c959f9: shr rcx, 0x3c
    rcx = t200;

    // 0x140c959fd: mov r10, r9
    r10 = v6713;

    // 0x140c95a00: shr r10, 0x20
    r10 = t201;

    // 0x140c95a04: shr r10, cl
    r10 = t202;

    // 0x140c95a07: xor r10, r9
    r10 = t203;

    // 0x140c95a0a: imul r10, rdx
    r10 = t204;

    // 0x140c95a0e: xor r10, r8
    r10 = t205;

    // 0x140c95a1b: xor r9, r10
    r9 = t206;

    // 0x140c95a28: mov r10, rsi
    r10 = v6584;

    // 0x140c95a2b: mov r15, rsi
    r15 = v6584;

    // 0x140c95a2e: xor r10, rdx
    r10 = t207;

    // 0x140c95a31: imul r10, rdx
    r10 = t208;

    // 0x140c95a35: mov rcx, r10
    rcx = v6782;

    // 0x140c95a38: shr rcx, 0x3c
    rcx = t209;

    // 0x140c95a3c: mov r11, r10
    r11 = v6782;

    // 0x140c95a3f: shr r11, 0x20
    r11 = t210;

    // 0x140c95a43: shr r11, cl
    r11 = t211;

    // 0x140c95a46: or r9, rax
    r9 = t212;

    // 0x140c95a49: xor r11, r10
    r11 = t213;

    // 0x140c95a4c: imul r11, rdx
    r11 = t214;

    // 0x140c95a50: xor r11, r8
    r11 = t215;

    // 0x140c95a5d: xor rcx, r11
    rcx = t216;

    // 0x140c95a60: sub r14, rdi
    r14 = t217;

    // 0x140c95a6d: add rdi, r12
    rdi = t218;

    // 0x140c95a70: add rdi, r14
    rdi = t219;

    // 0x140c95a73: imul rdi, rbx
    rdi = t220;

    // 0x140c95a77: mov rax, qword ptr [rbp - 0xb0]
    rax = v2924;

    // 0x140c95a83: sub r14, rdi
    r14 = t221;

    // 0x140c95a90: add rsi, r14
    rsi = t222;

    // 0x140c95a9d: imul rsi, rdx
    rsi = v6896;

    // 0x140c95aa1: or rcx, r9
    rcx = t223;

    // 0x140c95aa9: sete cl
    rcx = t224;

    // 0x140c95ab3: and ecx, eax
    rcx = t225;

    // 0x140c95ab5: mov rax, rcx
    rax = v6937;

    // 0x140c95ac9: mov r10, r15
    r10 = v6773;

    // 0x140c95acc: xor r10, r9
    r10 = t226;

    // 0x140c95acf: imul r10, r9
    r10 = t227;

    // 0x140c95ad3: mov rcx, r10
    rcx = v6968;

    // 0x140c95ad6: shr rcx, 0x3c
    rcx = t228;

    // 0x140c95ada: mov rdx, r10
    rdx = v6968;

    // 0x140c95add: shr rdx, 0x20
    rdx = t229;

    // 0x140c95ae1: shr rdx, cl
    rdx = t230;

    // 0x140c95ae4: xor rdx, r10
    rdx = t231;

    // 0x140c95ae7: imul rdx, r9
    rdx = t232;

    // 0x140c95aeb: xor rdx, r8
    rdx = t233;

    // 0x140c95af2: lea rcx, [r14 + rdx]
    rcx = t234;

    // 0x140c95afa: sub rcx, rsi
    rcx = t235;

    // 0x140c95b07: add r11, rcx
    r11 = t236;

    // 0x140c95b0a: imul r11, rax
    r11 = t237;

    // 0x140c95b0e: lea r8, [rsi + r11]
    r8 = t238;

    // 0x140c95b12: mov rcx, r14
    rcx = v6886;

    // 0x140c95b15: sub rcx, r8
    rcx = t239;

    // 0x140c95b22: add r10, rcx
    r10 = t240;

    // 0x140c95b2f: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4648;

    // 0x140c95b36: mov rbx, rsi
    rbx = v7085;

    // 0x140c95b39: xor rbx, r9
    rbx = t241;

    // 0x140c95b3c: imul rbx, r9
    rbx = t242;

    // 0x140c95b40: mov rcx, rbx
    rcx = v7096;

    // 0x140c95b43: shr rcx, 0x3c
    rcx = t243;

    // 0x140c95b47: mov r15, rbx
    r15 = v7096;

    // 0x140c95b4a: shr r15, 0x20
    r15 = t244;

    // 0x140c95b4e: shr r15, cl
    r15 = t245;

    // 0x140c95b5b: mov rdx, rsi
    rdx = v7085;

    // 0x140c95b5e: xor rdx, r13
    rdx = t246;

    // 0x140c95b61: imul rdx, r13
    rdx = t247;

    // 0x140c95b65: mov rcx, rdx
    rcx = v7136;

    // 0x140c95b68: shr rcx, 0x3c
    rcx = t248;

    // 0x140c95b6c: mov rax, rdx
    rax = v7136;

    // 0x140c95b6f: shr rax, 0x20
    rax = t249;

    // 0x140c95b73: shr rax, cl
    rax = t250;

    // 0x140c95b76: xor r15, rbx
    r15 = t251;

    // 0x140c95b79: imul r15, r9
    r15 = t252;

    // 0x140c95b7d: xor rax, rdx
    rax = t253;

    // 0x140c95b80: imul rax, r13
    rax = t254;

    // 0x140c95b84: xor rax, r15
    rax = t255;

    // 0x140c95b91: xor r9, rax
    r9 = t256;

    // 0x140c95b9e: mov rdx, rsi
    rdx = v7085;

    // 0x140c95ba1: xor rdx, rax
    rdx = t257;

    // 0x140c95ba4: imul rdx, rax
    rdx = t258;

    // 0x140c95ba8: mov rcx, rdx
    rcx = v7214;

    // 0x140c95bab: shr rcx, 0x3c
    rcx = t259;

    // 0x140c95baf: mov r13, rdx
    r13 = v7214;

    // 0x140c95bb2: shr r13, 0x20
    r13 = t260;

    // 0x140c95bb6: shr r13, cl
    r13 = t261;

    // 0x140c95bb9: xor r13, rdx
    r13 = t262;

    // 0x140c95bbc: imul r13, rax
    r13 = t263;

    // 0x140c95bc0: xor r13, r15
    r13 = t264;

    // 0x140c95bcd: xor rbx, r13
    rbx = t265;

    // 0x140c95bda: mov rdx, rsi
    rdx = v7085;

    // 0x140c95bdd: xor rdx, rax
    rdx = t266;

    // 0x140c95be0: imul rdx, rax
    rdx = t267;

    // 0x140c95be4: mov rcx, rdx
    rcx = v7281;

    // 0x140c95be7: shr rcx, 0x3c
    rcx = t268;

    // 0x140c95beb: mov r13, rdx
    r13 = v7281;

    // 0x140c95bee: shr r13, 0x20
    r13 = t269;

    // 0x140c95bf2: shr r13, cl
    r13 = t270;

    // 0x140c95bf5: or rbx, r9
    rbx = t271;

    // 0x140c95bf8: xor r13, rdx
    r13 = t272;

    // 0x140c95bfb: imul r13, rax
    r13 = t273;

    // 0x140c95bff: xor r13, r15
    r13 = t274;

    // 0x140c95c0c: xor rax, r13
    rax = t275;

    // 0x140c95c0f: mov r9, qword ptr [rbp - 8]
    r9 = v3192;

    // 0x140c95c16: mov r13, qword ptr [rbp - 0x18]
    r13 = v3182;

    // 0x140c95c27: imul r10, rcx
    r10 = v7075;

    // 0x140c95c2d: or rax, rbx
    rax = t276;

    // 0x140c95c30: mov rax, qword ptr [rbp - 0x130]
    rax = v4968;

    // 0x140c95c37: mov rdx, qword ptr [rbp - 0x128]
    rdx = v5000;

    // 0x140c95c49: mov rax, qword ptr [rbp - 0x120]
    rax = v5151;

    // 0x140c95c50: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5179;

    // 0x140c95c5f: mov rax, qword ptr [rbp - 0x108]
    rax = v5284;

    // 0x140c95c66: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5318;

    // 0x140c95c78: sete cl
    rcx = t277;

    // 0x140c95c7b: mov rbx, rcx
    rbx = v7439;

    // 0x140c95c88: mov rdx, rsi
    rdx = v7085;

    // 0x140c95c8b: xor rdx, rax
    rdx = t278;

    // 0x140c95c8e: imul rdx, rax
    rdx = t279;

    // 0x140c95c92: mov rcx, rdx
    rcx = v7454;

    // 0x140c95c95: shr rcx, 0x3c
    rcx = t280;

    // 0x140c95c99: mov rsi, rdx
    rsi = v7454;

    // 0x140c95c9c: shr rsi, 0x20
    rsi = t281;

    // 0x140c95ca0: shr rsi, cl
    rsi = t282;

    // 0x140c95ca3: and ebx, r9d
    rbx = t283;

    // 0x140c95cad: xor rsi, rdx
    rsi = t284;

    // 0x140c95cb0: imul rsi, rax
    rsi = t285;

    // 0x140c95cb4: xor rsi, r15
    rsi = t286;

    // 0x140c95cbb: add r14, rsi
    r14 = t287;

    // 0x140c95cbe: sub r14, qword ptr [rbp - 0x30]
    r14 = t288;

    // 0x140c95cc2: sub r14, r11
    r14 = t289;

    // 0x140c95cc5: sub r14, r10
    r14 = t290;

    // 0x140c95cd2: add rax, r14
    rax = t291;

    // 0x140c95cd5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4609;

    // 0x140c95cdc: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6398;

    // 0x140c95ce0: add rdx, rcx
    rdx = t292;

    // 0x140c95ce3: add rdx, qword ptr [rbp - 0x38]
    rdx = t293;

    // 0x140c95ce7: add rdx, rdi
    rdx = t294;

    // 0x140c95cea: add rdx, r8
    rdx = t295;

    // 0x140c95ced: add rdx, r10
    rdx = t296;

    // 0x140c95cf0: imul rax, rbx
    rax = t297;

    // 0x140c95cf4: add rdx, rax
    rdx = t298;

    // 0x140c95cf7: mov r8, rdx
    r8 = v7621;

    // 0x140c95d1b: add r12, rcx
    r12 = t299;

    // 0x140c95d28: add r10, r12
    r10 = t300;

    // 0x140c95d2b: mov rax, qword ptr [rbp - 0x118]
    rax = v5411;

    // 0x140c95d32: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5439;

    // 0x140c95d47: imul rdx, qword ptr [rbp - 0x68]
    rdx = t301;

    // 0x140c95d4c: mov eax, edx
    rax = t302;

    // 0x140c95d4e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4635;

    // 0x140c95d52: or eax, ecx
    rax = t303;

    // 0x140c95d54: lea esi, [rcx + rdx*2]
    rsi = t304;

    // 0x140c95d57: sub esi, eax
    rsi = t305;

    // 0x140c95d59: lea ebx, [rdx + rcx]
    rbx = t306;

    // 0x140c95d5c: mov r15, rcx
    r15 = v7691;

    // 0x140c95d5f: mov ecx, ebx
    rcx = t306;

    // 0x140c95d61: sub ebx, eax
    rbx = t307;

    // 0x140c95d63: lea r11d, [rdx + 1]
    r11 = t308;

    // 0x140c95d67: mov edi, ebx
    rdi = t307;

    // 0x140c95d69: and ebx, r11d
    rbx = t309;

    // 0x140c95d6c: inc esi
    rsi = t310;

    // 0x140c95d6e: mov r13d, esi
    r13 = t310;

    // 0x140c95d71: sub esi, ebx
    rsi = t311;

    // 0x140c95d7d: lea rbx, [rax + r8]
    rbx = t312;

    // 0x140c95d81: add rbx, 0x98075
    rbx = t313;

    // 0x140c95d8c: add r8, rax
    r8 = t314;

    // 0x140c95d9d: imul rax, qword ptr [rbp - 0x40]
    rax = t315;

    // 0x140c95da2: add r9, rax
    r9 = t316;

    // 0x140c95da5: imul r9, qword ptr [rbp - 0x48]
    r9 = v7809;

    // 0x140c95db1: sub rax, r9
    rax = t317;

    // 0x140c95db4: add r10, rax
    r10 = t318;

    // 0x140c95db7: imul r10, qword ptr [rbp - 0x58]
    r10 = t319;

    // 0x140c95dc3: sub rax, r10
    rax = t320;

    // 0x140c95dca: add r14, rax
    r14 = v7863;

    // 0x140c95dd6: mov r8d, edx
    r8 = t321;

    // 0x140c95dd9: and r8d, eax
    r8 = t322;

    // 0x140c95ddc: and ecx, eax
    rcx = t323;

    // 0x140c95dde: and edi, eax
    rdi = t324;

    // 0x140c95de0: and r13d, eax
    r13 = t325;

    // 0x140c95de3: and esi, eax
    rsi = t326;

    // 0x140c95de5: mov r14, r15
    r14 = v7716;

    // 0x140c95de8: shr r14, 0x1b
    r14 = t327;

    // 0x140c95dec: mov r9, rdx
    r9 = v7684;

    // 0x140c95def: shr r9, 0x1b
    r9 = t328;

    // 0x140c95df3: mov ebx, r9d
    rbx = t329;

    // 0x140c95df6: and ebx, eax
    rbx = t330;

    // 0x140c95dfe: mov r10d, r9d
    r10 = t331;

    // 0x140c95e01: or r10d, r14d
    r10 = t332;

    // 0x140c95e09: seta bl
    rbx = t333;

    // 0x140c95e11: seta r8b
    r8 = t334;

    // 0x140c95e19: mov rcx, r9
    rcx = v7957;

    // 0x140c95e1c: lea edi, [r9 + r14]
    rdi = t335;

    // 0x140c95e20: add edi, ebx
    rdi = t336;

    // 0x140c95e22: mov r9d, edi
    r9 = t336;

    // 0x140c95e25: and r9d, eax
    r9 = t337;

    // 0x140c95e2f: sub edi, r10d
    rdi = t338;

    // 0x140c95e32: sub edi, r8d
    rdi = t339;

    // 0x140c95e35: mov r8d, edi
    r8 = t339;

    // 0x140c95e38: and r8d, eax
    r8 = t340;

    // 0x140c95e42: and r11d, eax
    r11 = t341;

    // 0x140c95e50: adc ecx, 0
    rcx = t342;

    // 0x140c95e5a: and ecx, 0x1f
    rcx = t343;

    // 0x140c95e63: seta r9b
    r9 = t344;

    // 0x140c95e67: lea r8d, [rdi + r9]
    r8 = t345;

    // 0x140c95e72: add r8d, ecx
    r8 = t346;

    // 0x140c95e75: mov r12d, r8d
    r12 = t346;

    // 0x140c95e78: and r12d, eax
    r12 = t347;

    // 0x140c95e7b: and edi, ecx
    rdi = t348;

    // 0x140c95e83: seta r11b
    r11 = t349;

    // 0x140c95e8e: add edi, r11d
    rdi = t350;

    // 0x140c95e91: sub r8d, edi
    r8 = t351;

    // 0x140c95e94: mov r13d, r8d
    r13 = t351;

    // 0x140c95e97: and r13d, eax
    r13 = t352;

    // 0x140c95e9a: shl r8, 0x1b
    r8 = t353;

    // 0x140c95e9e: or r8, rsi
    r8 = t354;

    // 0x140c95ea1: mov r15, qword ptr [rbp - 0x20]
    r15 = v4635;

    // 0x140c95ea5: shr r15, 0x36
    r15 = t355;

    // 0x140c95ea9: shr rdx, 0x36
    rdx = t356;

    // 0x140c95ead: mov eax, edx
    rax = t357;

    // 0x140c95eaf: or eax, r15d
    rax = t358;

    // 0x140c95eba: mov r11d, dword ptr [rbp - 0xd8]
    r11 = t337;

    // 0x140c95ec8: seta al
    rax = t359;

    // 0x140c95ecb: add r14d, ebx
    r14 = t360;

    // 0x140c95ed7: sete sil
    rsi = t361;

    // 0x140c95edb: and esi, ebx
    rsi = t362;

    // 0x140c95edd: or esi, eax
    rsi = t363;

    // 0x140c95eeb: sete al
    rax = t364;

    // 0x140c95eee: and eax, r9d
    rax = t365;

    // 0x140c95ef6: seta bl
    rbx = t366;

    // 0x140c95ef9: or ebx, eax
    rbx = t367;

    // 0x140c95f04: seta al
    rax = t368;

    // 0x140c95f07: mov r9d, dword ptr [rbp - 0x70]
    r9 = t369;

    // 0x140c95f0b: add r10d, r9d
    r10 = t370;

    // 0x140c95f0e: neg r10d
    r10 = t371;

    // 0x140c95f1a: sete cl
    rcx = t372;

    // 0x140c95f1d: and ecx, r9d
    rcx = t373;

    // 0x140c95f20: or ecx, eax
    rcx = t374;

    // 0x140c95f27: seta al
    rax = t375;

    // 0x140c95f2a: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x140c95f31: mov r9, qword ptr [rbp - 0x30]
    r9 = v7765;

    // 0x140c95f3d: sete r9b
    r9 = t376;

    // 0x140c95f41: and r9d, dword ptr [rbp - 0xf8]
    r9 = t377;

    // 0x140c95f48: or r9d, eax
    r9 = t378;

    // 0x140c95f4b: add ecx, dword ptr [rbp - 0xe0]
    rcx = t379;

    // 0x140c95f51: add ecx, r9d
    rcx = t380;

    // 0x140c95f54: add edx, r15d
    rdx = t381;

    // 0x140c95f57: add edx, esi
    rdx = t382;

    // 0x140c95f59: add edx, ebx
    rdx = t383;

    // 0x140c95f5b: sub edx, ecx
    rdx = t384;

    // 0x140c95f67: and rax, r8
    rax = t385;

    // 0x140c95f6a: shl rdx, 0x36
    rdx = t386;

    // 0x140c95f6e: mov r15, qword ptr [rbp - 0x50]
    r15 = v4622;

    // 0x140c95f72: sub rax, r15
    rax = t387;

    // 0x140c95f75: add rax, rdx
    rax = t388;

    // 0x140c95f78: mov r11, qword ptr [rbp - 0x48]
    r11 = v6434;

    // 0x140c95f7c: imul rax, r11
    rax = v8632;

    // 0x140c95f8a: imul rdi, r15
    rdi = t389;

    // 0x140c95f8e: sub rdi, rax
    rdi = t390;

    // 0x140c95f91: mov r12, qword ptr [rbp - 0x58]
    r12 = v6544;

    // 0x140c95f95: imul rdi, r12
    rdi = t391;

    // 0x140c95f99: add rdi, rax
    rdi = t392;

    // 0x140c95fa6: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6373;

    // 0x140c95faa: imul rax, rbx
    rax = t393;

    // 0x140c95fae: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4674;

    // 0x140c95fb5: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4609;

    // 0x140c95fc0: add rax, r10
    rax = t394;

    // 0x140c95fcd: add rdx, rax
    rdx = t395;

    // 0x140c95fd0: add rax, qword ptr [rbp - 0x80]
    rax = t396;

    // 0x140c95fd4: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6904;

    // 0x140c95fdb: imul rdx, rcx
    rdx = v8698;

    // 0x140c95fe3: sub rax, rdx
    rax = t397;

    // 0x140c95ff0: add rdx, rax
    rdx = t398;

    // 0x140c95ff3: mov r9, rcx
    r9 = v8714;

    // 0x140c95ff6: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7357;

    // 0x140c96000: mov rax, qword ptr [rbp - 0x88]
    rax = v6937;

    // 0x140c96007: or r9, rax
    r9 = t399;

    // 0x140c96011: imul rdx, rax
    rdx = t400;

    // 0x140c96019: mov r9, rax
    r9 = v8760;

    // 0x140c9601c: or r9, rcx
    r9 = t401;

    // 0x140c96029: imul rax, r15
    rax = t402;

    // 0x140c9602d: sub rax, rdi
    rax = t403;

    // 0x140c96030: lea rcx, [rdi + r15]
    rcx = t404;

    // 0x140c96034: neg rdi
    rdi = t405;

    // 0x140c96037: mov rdx, rdi
    rdx = v8820;

    // 0x140c9603a: sub rdx, r15
    rdx = t406;

    // 0x140c9603d: imul rax, r9
    rax = t407;

    // 0x140c96041: mov r15, r9
    r15 = v8797;

    // 0x140c96044: add rcx, rax
    rcx = t408;

    // 0x140c96047: add rdx, qword ptr [rbp - 0x180]
    rdx = t409;

    // 0x140c9604e: sub rdx, rax
    rdx = t410;

    // 0x140c96051: sub rdi, rax
    rdi = t411;

    // 0x140c96054: imul rdx, r8
    rdx = v8860;

    // 0x140c96058: add rcx, rdx
    rcx = t412;

    // 0x140c9605b: sub rdi, rdx
    rdi = t413;

    // 0x140c9605e: imul rdi, qword ptr [rbp - 0xb0]
    rdi = t414;

    // 0x140c96066: add rdi, rcx
    rdi = t415;

    // 0x140c9607b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4635;

    // 0x140c9607f: imul rcx, rdi
    rcx = t416;

    // 0x140c96083: mov r13, r11
    r13 = v8640;

    // 0x140c96086: imul r13, rdi
    r13 = v8923;

    // 0x140c96094: mov rdx, r13
    rdx = v8931;

    // 0x140c96097: imul rdx, r8
    rdx = t417;

    // 0x140c9609b: add rdx, rcx
    rdx = t418;

    // 0x140c9609e: imul r13, rax
    r13 = t419;

    // 0x140c960ac: imul rax, rdi
    rax = t420;

    // 0x140c960b0: add rax, r13
    rax = t421;

    // 0x140c960b3: mov rdi, r12
    rdi = v8660;

    // 0x140c960b6: imul rax, r12
    rax = t422;

    // 0x140c960ba: add rdx, rax
    rdx = t423;

    // 0x140c960c4: sub r13, rax
    r13 = t424;

    // 0x140c960e6: mov rax, qword ptr [rbp - 0x160]
    rax = v3284;

    // 0x140c960ed: mov r14, rax
    r14 = v9040;

    // 0x140c960f4: add r14, qword ptr [rbp - 0x140]
    r14 = v4096;

    // 0x140c960fb: mov r12, rbx
    r12 = v8676;

    // 0x140c96125: add rdx, rcx
    rdx = v9081;

    // 0x140c96141: sub rcx, rdx
    rcx = v9081;

    // 0x140c96144: add r8, rcx
    r8 = v9114;

    // 0x140c96159: add rdx, rcx
    rdx = v9114;

    // 0x140c96160: add r14, rcx
    r14 = v9048;

    // 0x140c9616a: add r9, rcx
    r9 = v9114;

    // 0x140c96177: add rcx, qword ptr [rbp - 0x38]
    rcx = t425;

    // 0x140c9617b: imul rcx, r15
    rcx = t426;

    // 0x140c96186: mov rax, qword ptr [rbp - 8]
    rax = v7863;

    // 0x140c9618a: sub rax, rcx
    rax = t427;

    // 0x140c96197: add rcx, rax
    rcx = t428;

    // 0x140c961d0: imul rcx, rbx
    rcx = t429;

    // 0x140c961d4: add rax, rcx
    rax = t430;

    // 0x140c961d7: imul rax, r11
    rax = v9284;

    // 0x140c961e2: sub rcx, rax
    rcx = t431;

    // 0x140c961e5: add r10, rcx
    r10 = t432;

    // 0x140c961e8: mov rax, qword ptr [rbp - 0x78]
    rax = v7513;

    // 0x140c961ec: add rax, rsi
    rax = t433;

    // 0x140c961ef: add rax, rcx
    rax = t434;

    // 0x140c961f2: imul r10, r15
    r10 = t435;

    // 0x140c961fd: sub rax, r10
    rax = t436;

    // 0x140c9620a: add rcx, rax
    rcx = t437;

    // 0x140c9622d: mov rax, qword ptr [rbp - 0x158]
    rax = v4564;

    // 0x140c96234: imul rdx, rax
    rdx = t438;

    // 0x140c9623f: imul rax, rbx
    rax = t439;

    // 0x140c96254: mov rax, rbx
    rax = v8676;

    // 0x140c96257: imul r10, rbx
    r10 = t440;

    // 0x140c9626c: imul r10, rbx
    r10 = t441;

    // 0x140c96281: imul r10, rbx
    r10 = t442;

    // 0x140c96293: imul r10, rbx
    r10 = t443;

    // 0x140c9629b: imul rcx, rbx
    rcx = t444;

    // 0x140c962b1: mov rsi, rbx
    rsi = v8676;

    // 0x140c962be: imul rax, rcx
    rax = t445;

    // 0x140c962cc: add rbx, rax
    rbx = t446;

    // 0x140c962cf: imul rbx, r11
    rbx = v9548;

    // 0x140c962d3: sub rax, rbx
    rax = t447;

    // 0x140c962e0: add r10, rax
    r10 = t448;

    // 0x140c962e3: mov r8, rdi
    r8 = v8969;

    // 0x140c962e6: imul r10, rdi
    r10 = t449;

    // 0x140c962f1: sub rax, r10
    rax = t450;

    // 0x140c962fe: add rdi, rax
    rdi = t451;

    // 0x140c96301: imul rdi, r15
    rdi = t452;

    // 0x140c9630c: sub rax, rdi
    rax = t453;

    // 0x140c96319: add rdx, rax
    rdx = t454;

    // 0x140c9631c: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7357;

    // 0x140c96323: imul rdx, rcx
    rdx = v9638;

    // 0x140c9632e: sub rax, rdx
    rax = t455;

    // 0x140c9633b: add rdi, rax
    rdi = t456;

    // 0x140c9633e: mov rdx, rdi
    rdx = v9673;

    // 0x140c96341: mov rax, qword ptr [rbp - 0x28]
    rax = v5019;

    // 0x140c96345: add rax, qword ptr [rbp - 0x188]
    rax = t457;

    // 0x140c9634c: imul rax, r11
    rax = v9685;

    // 0x140c96354: mov rax, qword ptr [rbp - 0x68]
    rax = v4149;

    // 0x140c96358: imul rsi, rax
    rsi = t458;

    // 0x140c9636d: imul rdi, rax
    rdi = t459;

    // 0x140c9637b: imul r12, rsi
    r12 = t460;

    // 0x140c9637f: add rdi, r12
    rdi = t461;

    // 0x140c96382: imul rdi, r11
    rdi = v9737;

    // 0x140c9638a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9015;

    // 0x140c96391: mov r10, qword ptr [rbp - 0xb0]
    r10 = v7484;

    // 0x140c96398: or rsi, r10
    rsi = v9762;

    // 0x140c9639b: mov rax, qword ptr [rbp - 0x50]
    rax = v9122;

    // 0x140c963a7: mov r8, qword ptr [rbp - 0x10]
    r8 = v9147;

    // 0x140c963ab: sub r8, rax
    r8 = v9788;

    // 0x140c963ae: mov rdi, r15
    rdi = v8842;

    // 0x140c963bc: sub r14, rax
    r14 = v9166;

    // 0x140c963bf: sub r14, r8
    r14 = v9815;

    // 0x140c963c2: mov r15, r8
    r15 = v9811;

    // 0x140c963c9: imul r14, rcx
    r14 = v9823;

    // 0x140c963cd: mov r8, rcx
    r8 = v9646;

    // 0x140c963d0: sub r9, rax
    r9 = v9185;

    // 0x140c963d3: sub r9, r15
    r9 = v9850;

    // 0x140c963d9: imul r9, r10
    r9 = t462;

    // 0x140c963dd: or r11, r10
    r11 = t463;

    // 0x140c963e0: mov rcx, qword ptr [rbp - 8]
    rcx = v9230;

    // 0x140c963e4: imul rcx, r10
    rcx = t464;

    // 0x140c963ec: mov rax, qword ptr [rbp - 0x18]
    rax = v9366;

    // 0x140c963f0: imul rax, r10
    rax = t465;

    // 0x140c963f8: imul rdx, r10
    rdx = t466;

    // 0x140c96400: or r10, r8
    r10 = t467;

    // 0x140c9640d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4635;

    // 0x140c96411: imul r15, rcx
    r15 = t468;

    // 0x140c9641f: imul rcx, rax
    rcx = t469;

    // 0x140c96423: add r15, r13
    r15 = t470;

    // 0x140c96426: add rcx, r13
    rcx = t471;

    // 0x140c96429: imul r15, rdi
    r15 = t472;

    // 0x140c9642d: mov rax, qword ptr [rbp - 0x1b0]
    rax = v8975;

    // 0x140c96434: add rax, r15
    rax = t473;

    // 0x140c96437: sub rcx, r15
    rcx = t474;

    // 0x140c9643a: mov r13, r10
    r13 = v9934;

    // 0x140c9643d: imul rcx, r10
    rcx = t475;

    // 0x140c96441: add rcx, rax
    rcx = t476;

    // 0x140c96444: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2673;

    // 0x140c9644f: mov cl, byte ptr [rbp - 0xb8]
    rcx = t477;

    // 0x140c96455: mov rax, qword ptr [rbp - 0x1b8]
    rax = v9002;

    // 0x140c9645e: mov dl, byte ptr [rbp - 0x138]
    rdx = t478;

    // 0x140c96464: or dl, cl
    rdx = t478;

    // 0x140c96466: and dl, al
    rdx = t479;

    // 0x140c96468: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4648;

    // 0x140c9646f: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7426;

    // 0x140c96476: sub rcx, rdi
    rcx = v10047;

    // 0x140c96479: movzx eax, dl
    rax = t480;

    // 0x140c9647c: or rax, r13
    rax = t481;

    // 0x140c96483: imul rcx, rax
    rcx = t482;

    // 0x140c96487: add rcx, rdi
    rcx = v10081;

    // 0x140c9648e: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4661;

    // 0x140c96495: mov rdx, qword ptr [rbp - 0x128]
    rdx = v7409;

    // 0x140c9649c: sub rcx, rdx
    rcx = v10104;

    // 0x140c9649f: imul rcx, rax
    rcx = t483;

    // 0x140c964a3: add rcx, rdx
    rcx = v10116;

    // 0x140c964ad: mov rax, rsi
    rax = v9764;

    // 0x140c964b0: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8762;

    // 0x140c964b7: or rax, rcx
    rax = t484;

    // 0x140c964ba: or r11, rcx
    r11 = t485;

    // 0x140c964bd: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6544;

    // 0x140c964c1: or rax, rsi
    rax = t486;

    // 0x140c964cb: or r11, rsi
    r11 = t487;

    // 0x140c964db: imul rdi, qword ptr [rbp - 0x98]
    rdi = t488;

    // 0x140c964e3: sub rdi, qword ptr [rbp - 0x28]
    rdi = t489;

    // 0x140c964e7: mov r15, rdi
    r15 = v10197;

    // 0x140c964ea: imul r15, rsi
    r15 = t490;

    // 0x140c964f8: imul r8, qword ptr [rbp - 0x68]
    r8 = t491;

    // 0x140c964fd: sub r12, qword ptr [rbp - 0x40]
    r12 = t492;

    // 0x140c96508: add r8, r12
    r8 = t493;

    // 0x140c9650b: imul r8, rsi
    r8 = t494;

    // 0x140c9650f: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v2926;

    // 0x140c96516: imul rsi, rcx
    rsi = t495;

    // 0x140c96524: imul rdx, rsi
    rdx = t496;

    // 0x140c96528: add rdx, rcx
    rdx = t497;

    // 0x140c96543: imul rax, rsi
    rax = t498;

    // 0x140c96547: add rcx, rax
    rcx = t499;

    // 0x140c9654a: mov r12, qword ptr [rbp - 0x190]
    r12 = v8842;

    // 0x140c96551: imul rcx, r12
    rcx = t500;

    // 0x140c96555: add rdx, rcx
    rdx = t501;

    // 0x140c96558: sub rax, rcx
    rax = t502;

    // 0x140c9655b: imul rax, r13
    rax = t503;

    // 0x140c9655f: add rax, rdx
    rax = t504;

    // 0x140c96569: mov rax, qword ptr [rbp - 0x108]
    rax = v8124;

    // 0x140c96570: shl eax, 0x1b
    rax = t505;

    // 0x140c96573: add eax, dword ptr [rbp - 0x100]
    rax = t506;

    // 0x140c96579: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v4687;

    // 0x140c96580: sub rcx, rax
    rcx = t507;

    // 0x140c96583: mov rdx, rax
    rdx = v10344;

    // 0x140c96586: mov rax, qword ptr [rbp - 0xc8]
    rax = v10159;

    // 0x140c9658d: imul rax, rcx
    rax = t508;

    // 0x140c96591: add rax, rdx
    rax = t509;

    // 0x140c965bf: add rcx, rax
    rcx = v10391;

    // 0x140c965c2: add rcx, qword ptr [rbp - 0x1c8]
    rcx = v9093;

    // 0x140c965c9: add rcx, qword ptr [rbp - 0x50]
    rcx = v9773;

    // 0x140c965cd: add rcx, qword ptr [rbp - 0x10]
    rcx = v9811;

    // 0x140c965d1: add rcx, r14
    rcx = v9844;

    // 0x140c965d4: add r9, rcx
    r9 = t510;

    // 0x140c965de: mov rcx, qword ptr [rbp - 0x198]
    rcx = v8676;

    // 0x140c965e5: or rcx, r11
    rcx = t511;

    // 0x140c965f2: imul rax, rcx
    rax = t512;

    // 0x140c96600: add rcx, rax
    rcx = t513;

    // 0x140c96603: imul rcx, qword ptr [rbp - 0x180]
    rcx = t514;

    // 0x140c9661c: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v4713;

    // 0x140c96627: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v8676;

    // 0x140c96640: add rcx, rax
    rcx = v10504;

    // 0x140c9665f: add rdx, rax
    rdx = v10530;

    // 0x140c96666: add rdx, rcx
    rdx = v10520;

    // 0x140c9667a: mov rdx, qword ptr [rbp - 0x158]
    rdx = v9416;

    // 0x140c96681: imul rax, rdx
    rax = t515;

    // 0x140c96685: add rax, qword ptr [rbp - 0x1c0]
    rax = t516;

    // 0x140c96696: imul rcx, rdx
    rcx = t517;

    // 0x140c9669a: add rcx, qword ptr [rbp - 0x1e8]
    rcx = t518;

    // 0x140c966a1: imul rcx, r11
    rcx = t519;

    // 0x140c966a5: add rcx, rax
    rcx = t520;

    // 0x140c966b9: imul rax, qword ptr [rbp - 0x98]
    rax = t521;

    // 0x140c966c1: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9693;

    // 0x140c966c5: add rax, rdx
    rax = t522;

    // 0x140c966c8: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5034;

    // 0x140c966cf: sub rcx, rdx
    rcx = t523;

    // 0x140c966d2: add rax, r15
    rax = t524;

    // 0x140c966d5: sub rcx, r15
    rcx = t525;

    // 0x140c966d8: sub rdi, r15
    rdi = t526;

    // 0x140c966db: imul rcx, r12
    rcx = t527;

    // 0x140c966df: add rax, rcx
    rax = t528;

    // 0x140c966e2: sub rdi, rcx
    rdi = t529;

    // 0x140c966e5: imul rdi, r13
    rdi = t530;

    // 0x140c966e9: add rdi, rax
    rdi = t531;

    // 0x140c966f3: mov rax, qword ptr [rbp - 0x188]
    rax = v2792;

    // 0x140c966fa: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7392;

    // 0x140c96701: sub rax, rcx
    rax = v10717;

    // 0x140c96704: imul rax, qword ptr [rbp - 0x20]
    rax = t532;

    // 0x140c96709: add rax, rcx
    rax = v10729;

    // 0x140c96713: mov rsi, r10
    rsi = v10007;

    // 0x140c96720: imul rax, qword ptr [rbp - 0x1a0]
    rax = t533;

    // 0x140c96732: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4149;

    // 0x140c96736: imul rcx, rdi
    rcx = t534;

    // 0x140c9673a: add rax, rcx
    rax = t535;

    // 0x140c9673d: add rax, qword ptr [rbp - 0x40]
    rax = t536;

    // 0x140c9674b: imul rcx, rdi
    rcx = t537;

    // 0x140c9674f: mov r10, qword ptr [rbp - 0xb8]
    r10 = v10217;

    // 0x140c96756: add rcx, r10
    rcx = t538;

    // 0x140c96759: sub rcx, r8
    rcx = t539;

    // 0x140c9675c: imul rcx, r12
    rcx = t540;

    // 0x140c9676a: imul rdx, rdi
    rdx = t541;

    // 0x140c9676e: add rdx, r10
    rdx = t542;

    // 0x140c96771: add rax, r8
    rax = t543;

    // 0x140c96774: sub rdx, r8
    rdx = t544;

    // 0x140c96777: add rax, rcx
    rax = t545;

    // 0x140c9677a: sub rdx, rcx
    rdx = t546;

    // 0x140c9677d: imul rdx, r13
    rdx = t547;

    // 0x140c96781: add rdx, rax
    rdx = t548;

    // 0x140c9678b: mov rax, qword ptr [rbp - 0xe8]
    rax = v9435;

    // 0x140c96792: add rax, qword ptr [rbp - 0x118]
    rax = t549;

    // 0x140c96799: add rax, qword ptr [rbp - 0x110]
    rax = t550;

    // 0x140c967a0: add rax, qword ptr [rbp - 0x140]
    rax = t551;

    // 0x140c967a7: mov rcx, rax
    rcx = v10899;

    // 0x140c967b4: add rax, rcx
    rax = t552;

    // 0x140c967b7: add rax, qword ptr [rbp - 8]
    rax = t553;

    // 0x140c967bb: mov r12, rsi
    r12 = v10752;

    // 0x140c967c5: mov rax, qword ptr [rbp - 0x90]
    rax = v9292;

    // 0x140c967cc: add rax, qword ptr [rbp - 0xf8]
    rax = t554;

    // 0x140c967d3: add rax, qword ptr [rbp - 0x88]
    rax = t555;

    // 0x140c967da: mov rcx, rax
    rcx = v10950;

    // 0x140c967e7: add rax, rcx
    rax = t556;

    // 0x140c967ea: add rax, qword ptr [rbp - 0x18]
    rax = t557;

    // 0x140c967f5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8716;

    // 0x140c967f9: add rcx, qword ptr [rbp - 0x70]
    rcx = t558;

    // 0x140c96807: add rax, rcx
    rax = t559;

    // 0x140c9680a: add rax, qword ptr [rbp - 0x30]
    rax = t560;

    // 0x140c96826: add rax, qword ptr [rbp - 0x38]
    rax = t561;

    // 0x140c96831: mov rax, qword ptr [rbp - 0xa0]
    rax = v4674;

    // 0x140c96838: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7784;

    // 0x140c9683c: add rax, rcx
    rax = t562;

    // 0x140c9683f: add rax, 0x98075
    rax = t563;

    // 0x140c96845: add rbx, qword ptr [rbp - 0x78]
    rbx = t564;

    // 0x140c96849: add rbx, qword ptr [rbp - 0xf0]
    rbx = t565;

    // 0x140c96850: add rbx, qword ptr [rbp - 0xd8]
    rbx = t566;

    // 0x140c96857: add rbx, qword ptr [rbp - 0xd0]
    rbx = t567;

    // 0x140c9685e: add rbx, qword ptr [rbp - 0x48]
    rbx = t568;

    // 0x140c9686c: add rcx, rbx
    rcx = t569;

    // 0x140c9686f: add rcx, rax
    rcx = t570;

    // 0x140c96879: pop rbp
    rbp = v2057;

    // 0x140399b1e: mov rsp, r12
    rsp = v10927;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8900;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9999;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v10085;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10120;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10370;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10441;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10485;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10552;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10605;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10698;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10733;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10862;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140399b2e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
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
    *(uint8_t*)0x7fff001fee77 = t578;
    *(uint8_t*)0x7fff001fee76 = t579;
    *(uint8_t*)0x7fff001fee75 = t580;
    *(uint8_t*)0x7fff001fee74 = t581;
    *(uint8_t*)0x7fff001fee73 = t582;
    *(uint8_t*)0x7fff001fee72 = t583;
    *(uint8_t*)0x7fff001fee71 = t584;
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
    *(uint8_t*)0x7fff001fee97 = t585;
    *(uint8_t*)0x7fff001fee96 = t586;
    *(uint8_t*)0x7fff001fee95 = t587;
    *(uint8_t*)0x7fff001fee94 = t588;
    *(uint8_t*)0x7fff001fee93 = t589;
    *(uint8_t*)0x7fff001fee92 = t590;
    *(uint8_t*)0x7fff001fee91 = t591;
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
    *(uint8_t*)0x7fff001feecf = t592;
    *(uint8_t*)0x7fff001feece = t593;
    *(uint8_t*)0x7fff001feecd = t594;
    *(uint8_t*)0x7fff001feecc = t595;
    *(uint8_t*)0x7fff001feecb = t596;
    *(uint8_t*)0x7fff001feeca = t597;
    *(uint8_t*)0x7fff001feec9 = t598;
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
    *(uint8_t*)0x7fff001fee27 = t599;
    *(uint8_t*)0x7fff001fee26 = t600;
    *(uint8_t*)0x7fff001fee25 = t601;
    *(uint8_t*)0x7fff001fee24 = t602;
    *(uint8_t*)0x7fff001fee23 = t603;
    *(uint8_t*)0x7fff001fee22 = t604;
    *(uint8_t*)0x7fff001fee21 = t605;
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
    *(uint8_t*)0x7fff001fef2f = t606;
    *(uint8_t*)0x7fff001fef2e = t607;
    *(uint8_t*)0x7fff001fef2d = t608;
    *(uint8_t*)0x7fff001fef2c = t609;
    *(uint8_t*)0x7fff001fef2b = t610;
    *(uint8_t*)0x7fff001fef2a = t611;
    *(uint8_t*)0x7fff001fef29 = t612;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t613;
    *(uint8_t*)0x7fff001fef3e = t614;
    *(uint8_t*)0x7fff001fef3d = t615;
    *(uint8_t*)0x7fff001fef3c = t616;
    *(uint8_t*)0x7fff001fef3b = t617;
    *(uint8_t*)0x7fff001fef3a = t618;
    *(uint8_t*)0x7fff001fef39 = t619;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t620;
    *(uint8_t*)0x7fff001fef46 = t621;
    *(uint8_t*)0x7fff001fef45 = t622;
    *(uint8_t*)0x7fff001fef44 = t623;
    *(uint8_t*)0x7fff001fef43 = t624;
    *(uint8_t*)0x7fff001fef42 = t625;
    *(uint8_t*)0x7fff001fef41 = t626;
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
    *(uint8_t*)0x7fff001fef67 = t627;
    *(uint8_t*)0x7fff001fef66 = t628;
    *(uint8_t*)0x7fff001fef65 = t629;
    *(uint8_t*)0x7fff001fef64 = t630;
    *(uint8_t*)0x7fff001fef63 = t631;
    *(uint8_t*)0x7fff001fef62 = t632;
    *(uint8_t*)0x7fff001fef61 = t633;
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
    *(uint8_t*)0x7fff001fef97 = t634;
    *(uint8_t*)0x7fff001fef96 = t635;
    *(uint8_t*)0x7fff001fef95 = t636;
    *(uint8_t*)0x7fff001fef94 = t637;
    *(uint8_t*)0x7fff001fef93 = t638;
    *(uint8_t*)0x7fff001fef92 = t639;
    *(uint8_t*)0x7fff001fef91 = t640;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t641;
    *(uint8_t*)0x7fff001fef9e = t642;
    *(uint8_t*)0x7fff001fef9d = t643;
    *(uint8_t*)0x7fff001fef9c = t644;
    *(uint8_t*)0x7fff001fef9b = t645;
    *(uint8_t*)0x7fff001fef9a = t646;
    *(uint8_t*)0x7fff001fef99 = t647;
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
    *(uint8_t*)0x7fff001fefb7 = t648;
    *(uint8_t*)0x7fff001fefb6 = t649;
    *(uint8_t*)0x7fff001fefb5 = t650;
    *(uint8_t*)0x7fff001fefb4 = t651;
    *(uint8_t*)0x7fff001fefb3 = t652;
    *(uint8_t*)0x7fff001fefb2 = t653;
    *(uint8_t*)0x7fff001fefb1 = t654;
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

    // 0x1403b2812: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414aef73: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414aef84: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c94e57: push rbp
    *(uint8_t*)0x7fff001fee37 = t627;
    *(uint8_t*)0x7fff001fee36 = t628;
    *(uint8_t*)0x7fff001fee35 = t629;
    *(uint8_t*)0x7fff001fee34 = t630;
    *(uint8_t*)0x7fff001fee33 = t631;
    *(uint8_t*)0x7fff001fee32 = t632;
    *(uint8_t*)0x7fff001fee31 = t633;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c94e6a: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t655;
    *(uint8_t*)0x7fff001fecae = t656;
    *(uint8_t*)0x7fff001fecad = t657;
    *(uint8_t*)0x7fff001fecac = t658;
    *(uint8_t*)0x7fff001fecab = t659;
    *(uint8_t*)0x7fff001fecaa = t660;
    *(uint8_t*)0x7fff001feca9 = t661;
    *(uint64_t*)0x7fff001feca8 = v2792;

    // 0x140c94e8f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd3f7bb5f7777616d;

    // 0x140c94e95: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v2834;

    // 0x140c94ea8: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd3f7bb5f7777616e;

    // 0x140c94eae: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2864;

    // 0x140c94ec9: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9d0a4e46b92ccf1f;

    // 0x140c94edf: cmp r8, rax
    *(bytes<0>*)<sym> = 0x9d0a4e46b92ccf20;

    // 0x140c94f02: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xf0;
    *(uint64_t*)0x7fff001fec40 = v2926;

    // 0x140c94f12: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x2456b000;

    // 0x140c94f20: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x140c94f2b: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v2989;

    // 0x140c94f31: mov dword ptr [rbp - 0x40], ecx
    *(uint32_t*)0x7fff001fedf0 = 0x15c11fbc;

    // 0x140c94f36: cmp ebx, 0x68
    *(bytes<0>*)<sym> = 0x2456b000;

    // 0x140c94f51: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3060;

    // 0x140c94f55: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x15c11fbc;

    // 0x140c94f76: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t662;
    *(uint8_t*)0x7fff001fee16 = t663;
    *(uint8_t*)0x7fff001fee15 = t664;
    *(uint8_t*)0x7fff001fee14 = t665;
    *(uint8_t*)0x7fff001fee13 = t666;
    *(uint8_t*)0x7fff001fee12 = t667;
    *(uint8_t*)0x7fff001fee11 = t668;
    *(uint64_t*)0x7fff001fee10 = v2889;

    // 0x140c94f84: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t669;
    *(uint8_t*)0x7fff001fed96 = t670;
    *(uint8_t*)0x7fff001fed95 = t671;
    *(uint8_t*)0x7fff001fed94 = t672;
    *(uint8_t*)0x7fff001fed93 = t673;
    *(uint8_t*)0x7fff001fed92 = t674;
    *(uint8_t*)0x7fff001fed91 = t675;
    *(uint64_t*)0x7fff001fed90 = v3147;

    // 0x140c94f8b: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v2924;

    // 0x140c94fa1: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6285438d4da8b176;

    // 0x140c94faa: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3192;

    // 0x140c94fbb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3182;

    // 0x140c94ffd: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3284;

    // 0x140c9502a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3321;

    // 0x140c95031: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3340;

    // 0x140c9506d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3412;

    // 0x140c95081: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t676;
    *(uint8_t*)0x7fff001fecee = t677;
    *(uint8_t*)0x7fff001feced = t678;
    *(uint8_t*)0x7fff001fecec = t679;
    *(uint8_t*)0x7fff001feceb = t680;
    *(uint8_t*)0x7fff001fecea = t681;
    *(uint8_t*)0x7fff001fece9 = t682;
    *(uint64_t*)0x7fff001fece8 = v3445;

    // 0x140c9509e: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x140c950eb: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c950f2: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x1fccee;

    // 0x140c9514c: cmp qword ptr [rbp - 0x98], r14
    *(bytes<0>*)<sym> = v3412;

    // 0x140c95156: cmp rdx, r14
    *(bytes<0>*)<sym> = v3469;

    // 0x140c95168: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x92331;

    // 0x140c9518d: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c9519f: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c951d7: cmp esi, ebx
    *(bytes<0>*)<sym> = 0xffe798ad;

    // 0x140c951ea: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c951f7: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c95210: mov qword ptr [rbp - 0x140], r11
    *(uint64_t*)0x7fff001fecf0 = v4096;

    // 0x140c95227: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4128;

    // 0x140c95239: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t683;
    *(uint8_t*)0x7fff001fedce = t684;
    *(uint8_t*)0x7fff001fedcd = t685;
    *(uint8_t*)0x7fff001fedcc = t686;
    *(uint8_t*)0x7fff001fedcb = t687;
    *(uint8_t*)0x7fff001fedca = t688;
    *(uint8_t*)0x7fff001fedc9 = t689;
    *(uint64_t*)0x7fff001fedc8 = v4149;

    // 0x140c95255: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t690;
    *(uint8_t*)0x7fff001fecfe = t691;
    *(uint8_t*)0x7fff001fecfd = t692;
    *(uint8_t*)0x7fff001fecfc = t693;
    *(uint8_t*)0x7fff001fecfb = t694;
    *(uint8_t*)0x7fff001fecfa = t695;
    *(uint8_t*)0x7fff001fecf9 = t696;
    *(uint64_t*)0x7fff001fecf8 = v4170;

    // 0x140c9525c: lea r13d, [rcx + 0x3f]
    *(bytes<0>*)<sym> = t697;

    // 0x140c95268: and eax, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x140c9526d: cmp eax, 0x3f
    *(bytes<0>*)<sym> = t699;

    // 0x140c95274: lea esi, [r10 + rdx]
    *(bytes<0>*)<sym> = t700;

    // 0x140c9527b: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t701;

    // 0x140c95285: and r9d, r10d
    *(bytes<0>*)<sym> = t702;

    // 0x140c95288: mov dword ptr [rbp - 0x30], r9d
    *(uint8_t*)0x7fff001fee03 = t703;
    *(uint8_t*)0x7fff001fee02 = t704;
    *(uint8_t*)0x7fff001fee01 = t705;
    *(uint32_t*)0x7fff001fee00 = v4241;

    // 0x140c9528c: lea r8d, [rcx + rbx]
    *(bytes<0>*)<sym> = t706;

    // 0x140c95293: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t707;
    *(uint8_t*)0x7fff001fedc6 = t708;
    *(uint8_t*)0x7fff001fedc5 = t709;
    *(uint8_t*)0x7fff001fedc4 = t710;
    *(uint8_t*)0x7fff001fedc3 = t711;
    *(uint8_t*)0x7fff001fedc2 = t712;
    *(uint8_t*)0x7fff001fedc1 = t713;
    *(uint64_t*)0x7fff001fedc0 = v4164;

    // 0x140c9529a: and r11d, ebx
    *(bytes<0>*)<sym> = t714;

    // 0x140c952a5: cmp r11d, r15d
    *(bytes<0>*)<sym> = t715;

    // 0x140c952ab: lea r14d, [rax + rsi]
    *(bytes<0>*)<sym> = t716;

    // 0x140c952af: dec r14d
    *(bytes<0>*)<sym> = t717;

    // 0x140c952b2: add esi, eax
    *(bytes<0>*)<sym> = t718;

    // 0x140c952b4: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4299;

    // 0x140c952bb: and r14d, ebx
    *(bytes<0>*)<sym> = t719;

    // 0x140c952c1: cmp r14d, ebx
    *(bytes<0>*)<sym> = t720;

    // 0x140c952ca: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t721;

    // 0x140c952d4: and edi, eax
    *(bytes<0>*)<sym> = t722;

    // 0x140c952d6: or edi, r12d
    *(bytes<0>*)<sym> = t723;

    // 0x140c952d9: or r13d, r15d
    *(bytes<0>*)<sym> = t724;

    // 0x140c952dc: mov dword ptr [rbp - 0x88], r13d
    *(uint8_t*)0x7fff001fedab = t725;
    *(uint8_t*)0x7fff001fedaa = t726;
    *(uint8_t*)0x7fff001feda9 = t727;
    *(uint32_t*)0x7fff001feda8 = v4389;

    // 0x140c952e3: sub r8d, r13d
    *(bytes<0>*)<sym> = t728;

    // 0x140c952e6: and r8d, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x140c952ec: cmp r8d, r11d
    *(bytes<0>*)<sym> = t730;

    // 0x140c952f3: mov dword ptr [rbp - 0x80], r15d
    *(uint32_t*)0x7fff001fedb0 = t731;

    // 0x140c952f7: sub esi, r15d
    *(bytes<0>*)<sym> = t732;

    // 0x140c952fd: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t733;
    *(uint8_t*)0x7fff001fedfe = t734;
    *(uint8_t*)0x7fff001fedfd = t735;
    *(uint8_t*)0x7fff001fedfc = t736;
    *(uint8_t*)0x7fff001fedfb = t737;
    *(uint8_t*)0x7fff001fedfa = t738;
    *(uint8_t*)0x7fff001fedf9 = t739;
    *(uint64_t*)0x7fff001fedf8 = v4446;

    // 0x140c95301: and r11d, ebx
    *(bytes<0>*)<sym> = t740;

    // 0x140c95304: cmp r11d, r14d
    *(bytes<0>*)<sym> = t741;

    // 0x140c9531d: movzx r14d, r15b
    *(bytes<0>*)<sym> = t742;
    *(bytes<0>*)<sym> = t743;

    // 0x140c95321: sub edi, r14d
    *(bytes<0>*)<sym> = t744;

    // 0x140c95342: add r15d, r9d
    *(bytes<0>*)<sym> = t745;

    // 0x140c95345: lea r8d, [rdi + r15]
    *(bytes<0>*)<sym> = t746;

    // 0x140c95350: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t747;
    *(uint8_t*)0x7fff001fecde = t748;
    *(uint8_t*)0x7fff001fecdd = t749;
    *(uint8_t*)0x7fff001fecdc = t750;
    *(uint8_t*)0x7fff001fecdb = t751;
    *(uint8_t*)0x7fff001fecda = t752;
    *(uint8_t*)0x7fff001fecd9 = t753;
    *(uint64_t*)0x7fff001fecd8 = v4564;

    // 0x140c95373: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = t754;
    *(uint8_t*)0x7fff001fec4e = t755;
    *(uint8_t*)0x7fff001fec4d = t756;
    *(uint8_t*)0x7fff001fec4c = t757;
    *(uint8_t*)0x7fff001fec4b = t758;
    *(uint8_t*)0x7fff001fec4a = t759;
    *(uint8_t*)0x7fff001fec49 = t760;
    *(uint64_t*)0x7fff001fec48 = v4590;

    // 0x140c9537d: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0xd;
    *(uint8_t*)0x7fff001fece6 = 0xec;
    *(uint8_t*)0x7fff001fece5 = 0xeb;
    *(uint8_t*)0x7fff001fece4 = 0xe9;
    *(uint8_t*)0x7fff001fece3 = 0x88;
    *(uint8_t*)0x7fff001fece2 = 0xa0;
    *(uint8_t*)0x7fff001fece1 = 0x91;
    *(uint64_t*)0x7fff001fece0 = v4609;

    // 0x140c95388: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t761;
    *(uint8_t*)0x7fff001fede6 = t762;
    *(uint8_t*)0x7fff001fede5 = t763;
    *(uint8_t*)0x7fff001fede4 = t764;
    *(uint8_t*)0x7fff001fede3 = t765;
    *(uint8_t*)0x7fff001fede2 = t766;
    *(uint8_t*)0x7fff001fede1 = t767;
    *(uint64_t*)0x7fff001fede0 = v4622;

    // 0x140c95390: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t768;
    *(uint8_t*)0x7fff001fee16 = t769;
    *(uint8_t*)0x7fff001fee15 = t770;
    *(uint8_t*)0x7fff001fee14 = t771;
    *(uint8_t*)0x7fff001fee13 = t772;
    *(uint8_t*)0x7fff001fee12 = t773;
    *(uint8_t*)0x7fff001fee11 = t774;
    *(uint64_t*)0x7fff001fee10 = v4635;

    // 0x140c95398: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t775;
    *(uint8_t*)0x7fff001fecc6 = t776;
    *(uint8_t*)0x7fff001fecc5 = t777;
    *(uint8_t*)0x7fff001fecc4 = t778;
    *(uint8_t*)0x7fff001fecc3 = t779;
    *(uint8_t*)0x7fff001fecc2 = t780;
    *(uint8_t*)0x7fff001fecc1 = t781;
    *(uint64_t*)0x7fff001fecc0 = v4648;

    // 0x140c953a6: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t782;
    *(uint8_t*)0x7fff001fecbe = t783;
    *(uint8_t*)0x7fff001fecbd = t784;
    *(uint8_t*)0x7fff001fecbc = t785;
    *(uint8_t*)0x7fff001fecbb = t786;
    *(uint8_t*)0x7fff001fecba = t787;
    *(uint8_t*)0x7fff001fecb9 = t788;
    *(uint64_t*)0x7fff001fecb8 = v4661;

    // 0x140c953b4: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v4674;

    // 0x140c953c2: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = t789;
    *(uint8_t*)0x7fff001fec5e = t790;
    *(uint8_t*)0x7fff001fec5d = t791;
    *(uint8_t*)0x7fff001fec5c = t792;
    *(uint8_t*)0x7fff001fec5b = t793;
    *(uint8_t*)0x7fff001fec5a = t794;
    *(uint8_t*)0x7fff001fec59 = t795;
    *(uint64_t*)0x7fff001fec58 = v4687;

    // 0x140c953d0: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t796;
    *(uint8_t*)0x7fff001fecb6 = t797;
    *(uint8_t*)0x7fff001fecb5 = t798;
    *(uint8_t*)0x7fff001fecb4 = t799;
    *(uint8_t*)0x7fff001fecb3 = t800;
    *(uint8_t*)0x7fff001fecb2 = t801;
    *(uint8_t*)0x7fff001fecb1 = t802;
    *(uint64_t*)0x7fff001fecb0 = v4700;

    // 0x140c953de: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4713;

    // 0x140c953ec: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t803;
    *(uint8_t*)0x7fff001fed9e = t804;
    *(uint8_t*)0x7fff001fed9d = t805;
    *(uint8_t*)0x7fff001fed9c = t806;
    *(uint8_t*)0x7fff001fed9b = t807;
    *(uint8_t*)0x7fff001fed9a = t808;
    *(uint8_t*)0x7fff001fed99 = t809;
    *(uint64_t*)0x7fff001fed98 = v4726;

    // 0x140c953fe: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v4741;

    // 0x140c9541c: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x2456b000;

    // 0x140c95435: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x15c11fbc;

    // 0x140c9548f: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x2456b000;

    // 0x140c954a4: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x15c11fbc;

    // 0x140c954c0: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4968;

    // 0x140c954dc: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v5000;

    // 0x140c954f8: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t810;
    *(uint8_t*)0x7fff001fee0e = t811;
    *(uint8_t*)0x7fff001fee0d = t812;
    *(uint8_t*)0x7fff001fee0c = t813;
    *(uint8_t*)0x7fff001fee0b = t814;
    *(uint8_t*)0x7fff001fee0a = t815;
    *(uint8_t*)0x7fff001fee09 = t816;
    *(uint64_t*)0x7fff001fee08 = v5019;

    // 0x140c954ff: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t817;
    *(uint8_t*)0x7fff001fecee = t818;
    *(uint8_t*)0x7fff001feced = t819;
    *(uint8_t*)0x7fff001fecec = t820;
    *(uint8_t*)0x7fff001feceb = t821;
    *(uint8_t*)0x7fff001fecea = t822;
    *(uint8_t*)0x7fff001fece9 = t823;
    *(uint64_t*)0x7fff001fece8 = v5034;

    // 0x140c9551d: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x1b0;

    // 0x140c9553a: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c9555d: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v5151;

    // 0x140c9556e: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5179;

    // 0x140c95586: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x2456b000;

    // 0x140c9559a: test eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x15c11fbc;

    // 0x140c955c3: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v5284;

    // 0x140c955e1: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x1a;
    *(uint8_t*)0x7fff001fed36 = 0x90;
    *(uint8_t*)0x7fff001fed35 = 0x38;
    *(uint8_t*)0x7fff001fed34 = 0xf;
    *(uint64_t*)0x7fff001fed30 = v5318;

    // 0x140c955f1: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x1c0;

    // 0x140c95601: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c95616: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5411;

    // 0x140c95627: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5439;

    // 0x140c95632: mov r14d, esi
    *(bytes<0>*)<sym> = t824;

    // 0x140c95635: neg r14d
    *(bytes<0>*)<sym> = t825;

    // 0x140c9563a: and r14d, ebx
    *(bytes<0>*)<sym> = t826;

    // 0x140c95647: add ecx, eax
    *(bytes<0>*)<sym> = t827;

    // 0x140c95649: neg ecx
    *(bytes<0>*)<sym> = t828;

    // 0x140c95651: and ecx, ebx
    *(bytes<0>*)<sym> = t829;

    // 0x140c9565b: and r11d, eax
    *(bytes<0>*)<sym> = t830;

    // 0x140c9565e: or r11d, r8d
    *(bytes<0>*)<sym> = t831;

    // 0x140c95661: add r10d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t832;

    // 0x140c95668: sub r10d, eax
    *(bytes<0>*)<sym> = t833;

    // 0x140c95671: not eax
    *(bytes<0>*)<sym> = t834;

    // 0x140c95673: movzx r8d, ax
    *(bytes<0>*)<sym> = t835;
    *(bytes<0>*)<sym> = t836;

    // 0x140c95679: cmp r14d, r8d
    *(bytes<0>*)<sym> = t837;

    // 0x140c9567f: add r10d, eax
    *(bytes<0>*)<sym> = t838;

    // 0x140c95682: sub r10d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t839;

    // 0x140c95686: and ebx, r10d
    *(bytes<0>*)<sym> = t840;

    // 0x140c9568c: cmp ecx, ebx
    *(bytes<0>*)<sym> = t841;

    // 0x140c95696: add ecx, eax
    *(bytes<0>*)<sym> = t842;

    // 0x140c9569a: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t843;

    // 0x140c956a3: and edx, eax
    *(bytes<0>*)<sym> = t844;

    // 0x140c956a5: or edx, r9d
    *(bytes<0>*)<sym> = t845;

    // 0x140c956a8: add edi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t846;

    // 0x140c956ab: sub edi, r11d
    *(bytes<0>*)<sym> = t847;

    // 0x140c956ae: add edi, edx
    *(bytes<0>*)<sym> = t848;

    // 0x140c956b2: shr eax, 0xb
    *(bytes<0>*)<sym> = t849;

    // 0x140c956b5: and eax, 1
    *(bytes<0>*)<sym> = t850;

    // 0x140c956bf: shr r15d, 0xb
    *(bytes<0>*)<sym> = t851;

    // 0x140c956c3: and r15d, 1
    *(bytes<0>*)<sym> = t852;

    // 0x140c958c8: movzx r14d, r15b
    *(bytes<0>*)<sym> = t853;
    *(bytes<0>*)<sym> = t854;

    // 0x140c958cc: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t855;
    *(uint8_t*)0x7fff001fedf6 = t856;
    *(uint8_t*)0x7fff001fedf5 = t857;
    *(uint8_t*)0x7fff001fedf4 = t858;
    *(uint8_t*)0x7fff001fedf3 = t859;
    *(uint8_t*)0x7fff001fedf2 = t860;
    *(uint8_t*)0x7fff001fedf1 = t861;
    *(uint64_t*)0x7fff001fedf0 = v6373;

    // 0x140c958e6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t862;
    *(uint8_t*)0x7fff001fedd6 = t863;
    *(uint8_t*)0x7fff001fedd5 = t864;
    *(uint8_t*)0x7fff001fedd4 = t865;
    *(uint8_t*)0x7fff001fedd3 = t866;
    *(uint8_t*)0x7fff001fedd2 = t867;
    *(uint8_t*)0x7fff001fedd1 = t868;
    *(uint64_t*)0x7fff001fedd0 = v6398;

    // 0x140c95905: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6434;

    // 0x140c9592b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t869;
    *(uint8_t*)0x7fff001fedfe = t870;
    *(uint8_t*)0x7fff001fedfd = t871;
    *(uint8_t*)0x7fff001fedfc = t872;
    *(uint8_t*)0x7fff001fedfb = t873;
    *(uint8_t*)0x7fff001fedfa = t874;
    *(uint8_t*)0x7fff001fedf9 = t875;
    *(uint64_t*)0x7fff001fedf8 = v6468;

    // 0x140c9595f: and esi, r9d
    *(bytes<0>*)<sym> = t876;

    // 0x140c95965: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t877;
    *(uint8_t*)0x7fff001fedde = t878;
    *(uint8_t*)0x7fff001feddd = t879;
    *(uint8_t*)0x7fff001feddc = t880;
    *(uint8_t*)0x7fff001feddb = t881;
    *(uint8_t*)0x7fff001fedda = t882;
    *(uint8_t*)0x7fff001fedd9 = t883;
    *(uint64_t*)0x7fff001fedd8 = v6544;

    // 0x140c95a96: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6904;

    // 0x140c95ab3: and ecx, eax
    *(bytes<0>*)<sym> = t884;

    // 0x140c95ab8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t885;
    *(uint8_t*)0x7fff001fedae = t886;
    *(uint8_t*)0x7fff001fedad = t887;
    *(uint8_t*)0x7fff001fedac = t888;
    *(uint8_t*)0x7fff001fedab = t889;
    *(uint8_t*)0x7fff001fedaa = t890;
    *(uint8_t*)0x7fff001feda9 = t891;
    *(uint64_t*)0x7fff001feda8 = v6937;

    // 0x140c95aee: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t892;
    *(uint8_t*)0x7fff001fedb6 = t893;
    *(uint8_t*)0x7fff001fedb5 = t894;
    *(uint8_t*)0x7fff001fedb4 = t895;
    *(uint8_t*)0x7fff001fedb3 = t896;
    *(uint8_t*)0x7fff001fedb2 = t897;
    *(uint8_t*)0x7fff001fedb1 = t898;
    *(uint64_t*)0x7fff001fedb0 = v7008;

    // 0x140c95af6: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t899;
    *(uint8_t*)0x7fff001fee06 = t900;
    *(uint8_t*)0x7fff001fee05 = t901;
    *(uint8_t*)0x7fff001fee04 = t902;
    *(uint8_t*)0x7fff001fee03 = t903;
    *(uint8_t*)0x7fff001fee02 = t904;
    *(uint8_t*)0x7fff001fee01 = t905;
    *(uint64_t*)0x7fff001fee00 = v6917;

    // 0x140c95c20: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7357;

    // 0x140c95c42: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7392;

    // 0x140c95c58: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7409;

    // 0x140c95c71: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7426;

    // 0x140c95ca3: and ebx, r9d
    *(bytes<0>*)<sym> = t906;

    // 0x140c95ca6: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t907;
    *(uint8_t*)0x7fff001fed86 = t908;
    *(uint8_t*)0x7fff001fed85 = t909;
    *(uint8_t*)0x7fff001fed84 = t910;
    *(uint8_t*)0x7fff001fed83 = t911;
    *(uint8_t*)0x7fff001fed82 = t912;
    *(uint8_t*)0x7fff001fed81 = t913;
    *(uint64_t*)0x7fff001fed80 = v7484;

    // 0x140c95cb7: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t914;
    *(uint8_t*)0x7fff001fedbe = t915;
    *(uint8_t*)0x7fff001fedbd = t916;
    *(uint8_t*)0x7fff001fedbc = t917;
    *(uint8_t*)0x7fff001fedbb = t918;
    *(uint8_t*)0x7fff001fedba = t919;
    *(uint8_t*)0x7fff001fedb9 = t920;
    *(uint64_t*)0x7fff001fedb8 = v7513;

    // 0x140c95d4c: mov eax, edx
    *(bytes<0>*)<sym> = t921;

    // 0x140c95d52: or eax, ecx
    *(bytes<0>*)<sym> = t922;

    // 0x140c95d54: lea esi, [rcx + rdx*2]
    *(bytes<0>*)<sym> = t923;

    // 0x140c95d57: sub esi, eax
    *(bytes<0>*)<sym> = t924;

    // 0x140c95d59: lea ebx, [rdx + rcx]
    *(bytes<0>*)<sym> = t925;

    // 0x140c95d61: sub ebx, eax
    *(bytes<0>*)<sym> = t926;

    // 0x140c95d63: lea r11d, [rdx + 1]
    *(bytes<0>*)<sym> = t927;

    // 0x140c95d69: and ebx, r11d
    *(bytes<0>*)<sym> = t928;

    // 0x140c95d6c: inc esi
    *(bytes<0>*)<sym> = t929;

    // 0x140c95d71: sub esi, ebx
    *(bytes<0>*)<sym> = t930;

    // 0x140c95d88: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t931;
    *(uint8_t*)0x7fff001fee06 = t932;
    *(uint8_t*)0x7fff001fee05 = t933;
    *(uint8_t*)0x7fff001fee04 = t934;
    *(uint8_t*)0x7fff001fee03 = t935;
    *(uint8_t*)0x7fff001fee02 = t936;
    *(uint8_t*)0x7fff001fee01 = t937;
    *(uint64_t*)0x7fff001fee00 = v7765;

    // 0x140c95d8f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t938;
    *(uint8_t*)0x7fff001fedd6 = t939;
    *(uint8_t*)0x7fff001fedd5 = t940;
    *(uint8_t*)0x7fff001fedd4 = t941;
    *(uint8_t*)0x7fff001fedd3 = t942;
    *(uint8_t*)0x7fff001fedd2 = t943;
    *(uint8_t*)0x7fff001fedd1 = t944;
    *(uint64_t*)0x7fff001fedd0 = v7784;

    // 0x140c95daa: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t945;
    *(uint8_t*)0x7fff001fed1e = t946;
    *(uint8_t*)0x7fff001fed1d = t947;
    *(uint8_t*)0x7fff001fed1c = t948;
    *(uint8_t*)0x7fff001fed1b = t949;
    *(uint8_t*)0x7fff001fed1a = t950;
    *(uint8_t*)0x7fff001fed19 = t951;
    *(uint64_t*)0x7fff001fed18 = v7817;

    // 0x140c95dbc: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t952;
    *(uint8_t*)0x7fff001fed26 = t953;
    *(uint8_t*)0x7fff001fed25 = t954;
    *(uint8_t*)0x7fff001fed24 = t955;
    *(uint8_t*)0x7fff001fed23 = t956;
    *(uint8_t*)0x7fff001fed22 = t957;
    *(uint8_t*)0x7fff001fed21 = t958;
    *(uint64_t*)0x7fff001fed20 = v7848;

    // 0x140c95dc6: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t959;
    *(uint8_t*)0x7fff001fee2e = t960;
    *(uint8_t*)0x7fff001fee2d = t961;
    *(uint8_t*)0x7fff001fee2c = t962;
    *(uint8_t*)0x7fff001fee2b = t963;
    *(uint8_t*)0x7fff001fee2a = t964;
    *(uint8_t*)0x7fff001fee29 = t965;
    *(uint64_t*)0x7fff001fee28 = v7863;

    // 0x140c95dcd: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t966;
    *(uint8_t*)0x7fff001fedfe = t967;
    *(uint8_t*)0x7fff001fedfd = t968;
    *(uint8_t*)0x7fff001fedfc = t969;
    *(uint8_t*)0x7fff001fedfb = t970;
    *(uint8_t*)0x7fff001fedfa = t971;
    *(uint8_t*)0x7fff001fedf9 = t972;
    *(uint64_t*)0x7fff001fedf8 = v7882;

    // 0x140c95dd6: mov r8d, edx
    *(bytes<0>*)<sym> = t921;

    // 0x140c95dd9: and r8d, eax
    *(bytes<0>*)<sym> = t973;

    // 0x140c95ddc: and ecx, eax
    *(bytes<0>*)<sym> = t974;

    // 0x140c95dde: and edi, eax
    *(bytes<0>*)<sym> = t975;

    // 0x140c95de0: and r13d, eax
    *(bytes<0>*)<sym> = t976;

    // 0x140c95de3: and esi, eax
    *(bytes<0>*)<sym> = t977;

    // 0x140c95df3: mov ebx, r9d
    *(bytes<0>*)<sym> = t978;

    // 0x140c95df6: and ebx, eax
    *(bytes<0>*)<sym> = t979;

    // 0x140c95df8: mov dword ptr [rbp - 0xe8], ebx
    *(uint8_t*)0x7fff001fed4b = t980;
    *(uint8_t*)0x7fff001fed4a = t981;
    *(uint8_t*)0x7fff001fed49 = t982;
    *(uint32_t*)0x7fff001fed48 = v7967;

    // 0x140c95dfe: mov r10d, r9d
    *(bytes<0>*)<sym> = t978;

    // 0x140c95e01: or r10d, r14d
    *(bytes<0>*)<sym> = t983;

    // 0x140c95e06: cmp r8d, ecx
    *(bytes<0>*)<sym> = t984;

    // 0x140c95e0f: cmp edi, ecx
    *(bytes<0>*)<sym> = t985;

    // 0x140c95e15: mov dword ptr [rbp - 0x70], r8d
    *(uint32_t*)0x7fff001fedc0 = t986;

    // 0x140c95e1c: lea edi, [r9 + r14]
    *(bytes<0>*)<sym> = t987;

    // 0x140c95e20: add edi, ebx
    *(bytes<0>*)<sym> = t988;

    // 0x140c95e25: and r9d, eax
    *(bytes<0>*)<sym> = t989;

    // 0x140c95e28: mov dword ptr [rbp - 0xd8], r9d
    *(uint8_t*)0x7fff001fed5b = t990;
    *(uint8_t*)0x7fff001fed5a = t991;
    *(uint8_t*)0x7fff001fed59 = t992;
    *(uint32_t*)0x7fff001fed58 = v8050;

    // 0x140c95e2f: sub edi, r10d
    *(bytes<0>*)<sym> = t993;

    // 0x140c95e32: sub edi, r8d
    *(bytes<0>*)<sym> = t994;

    // 0x140c95e38: and r8d, eax
    *(bytes<0>*)<sym> = t995;

    // 0x140c95e3b: mov dword ptr [rbp - 0xf0], r8d
    *(uint8_t*)0x7fff001fed43 = t996;
    *(uint8_t*)0x7fff001fed42 = t997;
    *(uint8_t*)0x7fff001fed41 = t998;
    *(uint32_t*)0x7fff001fed40 = v8085;

    // 0x140c95e42: and r11d, eax
    *(bytes<0>*)<sym> = t999;

    // 0x140c95e45: mov dword ptr [rbp - 0x100], r11d
    *(uint8_t*)0x7fff001fed33 = t1000;
    *(uint8_t*)0x7fff001fed32 = t1001;
    *(uint8_t*)0x7fff001fed31 = t1002;
    *(uint32_t*)0x7fff001fed30 = v8100;

    // 0x140c95e4c: cmp r11d, 1
    *(bytes<0>*)<sym> = t1003;

    // 0x140c95e50: adc ecx, 0
    *(bytes<0>*)<sym> = t1004;

    // 0x140c95e53: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t1005;
    *(uint8_t*)0x7fff001fed2e = t1006;
    *(uint8_t*)0x7fff001fed2d = t1007;
    *(uint8_t*)0x7fff001fed2c = t1008;
    *(uint8_t*)0x7fff001fed2b = t1009;
    *(uint8_t*)0x7fff001fed2a = t1010;
    *(uint8_t*)0x7fff001fed29 = t1011;
    *(uint64_t*)0x7fff001fed28 = v8124;

    // 0x140c95e5a: and ecx, 0x1f
    *(bytes<0>*)<sym> = t1012;

    // 0x140c95e60: cmp r11d, r13d
    *(bytes<0>*)<sym> = t1013;

    // 0x140c95e67: lea r8d, [rdi + r9]
    *(bytes<0>*)<sym> = t1014;

    // 0x140c95e6b: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t1015;
    *(uint8_t*)0x7fff001fed66 = t1016;
    *(uint8_t*)0x7fff001fed65 = t1017;
    *(uint8_t*)0x7fff001fed64 = t1018;
    *(uint8_t*)0x7fff001fed63 = t1019;
    *(uint8_t*)0x7fff001fed62 = t1020;
    *(uint8_t*)0x7fff001fed61 = t1021;
    *(uint64_t*)0x7fff001fed60 = v8169;

    // 0x140c95e72: add r8d, ecx
    *(bytes<0>*)<sym> = t1022;

    // 0x140c95e78: and r12d, eax
    *(bytes<0>*)<sym> = t1023;

    // 0x140c95e7b: and edi, ecx
    *(bytes<0>*)<sym> = t1024;

    // 0x140c95e80: cmp esi, r13d
    *(bytes<0>*)<sym> = t1025;

    // 0x140c95e87: mov dword ptr [rbp - 0xf8], r11d
    *(uint32_t*)0x7fff001fed38 = t1026;

    // 0x140c95e8e: add edi, r11d
    *(bytes<0>*)<sym> = t1027;

    // 0x140c95e91: sub r8d, edi
    *(bytes<0>*)<sym> = t1028;

    // 0x140c95e97: and r13d, eax
    *(bytes<0>*)<sym> = t1029;

    // 0x140c95ead: mov eax, edx
    *(bytes<0>*)<sym> = t1030;

    // 0x140c95eaf: or eax, r15d
    *(bytes<0>*)<sym> = t1031;

    // 0x140c95eb2: mov dword ptr [rbp - 0xe0], eax
    *(uint8_t*)0x7fff001fed53 = t1032;
    *(uint8_t*)0x7fff001fed52 = t1033;
    *(uint8_t*)0x7fff001fed51 = t1034;
    *(uint32_t*)0x7fff001fed50 = v8294;

    // 0x140c95ec1: cmp dword ptr [rbp - 0xe8], r11d
    *(bytes<0>*)<sym> = t1035;

    // 0x140c95ecb: add r14d, ebx
    *(bytes<0>*)<sym> = t1036;

    // 0x140c95ed0: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = t1037;

    // 0x140c95edb: and esi, ebx
    *(bytes<0>*)<sym> = t1038;

    // 0x140c95edd: or esi, eax
    *(bytes<0>*)<sym> = t1039;

    // 0x140c95ee1: test dword ptr [rbp - 0xd0], 0x7ffffff
    *(bytes<0>*)<sym> = t1040;

    // 0x140c95eee: and eax, r9d
    *(bytes<0>*)<sym> = t1041;

    // 0x140c95ef3: cmp ecx, r12d
    *(bytes<0>*)<sym> = t1042;

    // 0x140c95ef9: or ebx, eax
    *(bytes<0>*)<sym> = t1043;

    // 0x140c95efd: cmp dword ptr [rbp - 0xf0], r11d
    *(bytes<0>*)<sym> = t1044;

    // 0x140c95f07: mov r9d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t986;

    // 0x140c95f0b: add r10d, r9d
    *(bytes<0>*)<sym> = t1045;

    // 0x140c95f0e: neg r10d
    *(bytes<0>*)<sym> = t1046;

    // 0x140c95f13: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t1047;

    // 0x140c95f1d: and ecx, r9d
    *(bytes<0>*)<sym> = t1048;

    // 0x140c95f20: or ecx, eax
    *(bytes<0>*)<sym> = t1049;

    // 0x140c95f24: cmp r13d, r12d
    *(bytes<0>*)<sym> = t1050;

    // 0x140c95f35: mov qword ptr [r14], r9
    *(uint8_t*)0x7fff001fee47 = t1051;
    *(uint8_t*)0x7fff001fee46 = t1052;
    *(uint8_t*)0x7fff001fee45 = t1053;
    *(uint8_t*)0x7fff001fee44 = t1054;
    *(uint8_t*)0x7fff001fee43 = t1055;
    *(uint8_t*)0x7fff001fee42 = t1056;
    *(uint8_t*)0x7fff001fee41 = t1057;
    *(uint64_t*)0x7fff001fee40 = v8507;

    // 0x140c95f3b: test edi, edi
    *(bytes<0>*)<sym> = v8233;

    // 0x140c95f41: and r9d, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t1058;

    // 0x140c95f48: or r9d, eax
    *(bytes<0>*)<sym> = t1059;

    // 0x140c95f4b: add ecx, dword ptr [rbp - 0xe0]
    *(bytes<0>*)<sym> = t1060;

    // 0x140c95f51: add ecx, r9d
    *(bytes<0>*)<sym> = t1061;

    // 0x140c95f54: add edx, r15d
    *(bytes<0>*)<sym> = t1062;

    // 0x140c95f57: add edx, esi
    *(bytes<0>*)<sym> = t1063;

    // 0x140c95f59: add edx, ebx
    *(bytes<0>*)<sym> = t1064;

    // 0x140c95f5b: sub edx, ecx
    *(bytes<0>*)<sym> = t1065;

    // 0x140c95fdf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t1066;
    *(uint8_t*)0x7fff001fedb6 = t1067;
    *(uint8_t*)0x7fff001fedb5 = t1068;
    *(uint8_t*)0x7fff001fedb4 = t1069;
    *(uint8_t*)0x7fff001fedb3 = t1070;
    *(uint8_t*)0x7fff001fedb2 = t1071;
    *(uint8_t*)0x7fff001fedb1 = t1072;
    *(uint64_t*)0x7fff001fedb0 = v8716;

    // 0x140c9600a: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t1073;
    *(uint8_t*)0x7fff001fed56 = t1074;
    *(uint8_t*)0x7fff001fed55 = t1075;
    *(uint8_t*)0x7fff001fed54 = t1076;
    *(uint8_t*)0x7fff001fed53 = t1077;
    *(uint8_t*)0x7fff001fed52 = t1078;
    *(uint8_t*)0x7fff001fed51 = t1079;
    *(uint64_t*)0x7fff001fed50 = v8762;

    // 0x140c96015: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1080;
    *(uint8_t*)0x7fff001fee06 = t1081;
    *(uint8_t*)0x7fff001fee05 = t1082;
    *(uint8_t*)0x7fff001fee04 = t1083;
    *(uint8_t*)0x7fff001fee03 = t1084;
    *(uint8_t*)0x7fff001fee02 = t1085;
    *(uint8_t*)0x7fff001fee01 = t1086;
    *(uint64_t*)0x7fff001fee00 = v8780;

    // 0x140c96069: mov qword ptr [r14 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t1087;
    *(uint8_t*)0x7fff001fee4e = t1088;
    *(uint8_t*)0x7fff001fee4d = t1089;
    *(uint8_t*)0x7fff001fee4c = t1090;
    *(uint8_t*)0x7fff001fee4b = t1091;
    *(uint8_t*)0x7fff001fee4a = t1092;
    *(uint8_t*)0x7fff001fee49 = t1093;
    *(uint64_t*)0x7fff001fee48 = v8900;

    // 0x140c960bd: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t1094;
    *(uint8_t*)0x7fff001fec86 = t1095;
    *(uint8_t*)0x7fff001fec85 = t1096;
    *(uint8_t*)0x7fff001fec84 = t1097;
    *(uint8_t*)0x7fff001fec83 = t1098;
    *(uint8_t*)0x7fff001fec82 = t1099;
    *(uint8_t*)0x7fff001fec81 = t1100;
    *(uint64_t*)0x7fff001fec80 = v8975;

    // 0x140c960cb: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v9002;

    // 0x140c960d5: or qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9015;

    // 0x140c96102: mov qword ptr [rbp - 0x1d0], r12
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v9058;

    // 0x140c9612c: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v9093;

    // 0x140c96147: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v9122;

    // 0x140c9615c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9147;

    // 0x140c9617f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t1101;
    *(uint8_t*)0x7fff001fecf6 = t1102;
    *(uint8_t*)0x7fff001fecf5 = t1103;
    *(uint8_t*)0x7fff001fecf4 = t1104;
    *(uint8_t*)0x7fff001fecf3 = t1105;
    *(uint8_t*)0x7fff001fecf2 = t1106;
    *(uint8_t*)0x7fff001fecf1 = t1107;
    *(uint64_t*)0x7fff001fecf0 = v9203;

    // 0x140c9619a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t1108;
    *(uint8_t*)0x7fff001fee2e = t1109;
    *(uint8_t*)0x7fff001fee2d = t1110;
    *(uint8_t*)0x7fff001fee2c = t1111;
    *(uint8_t*)0x7fff001fee2b = t1112;
    *(uint8_t*)0x7fff001fee2a = t1113;
    *(uint8_t*)0x7fff001fee29 = t1114;
    *(uint64_t*)0x7fff001fee28 = v9230;

    // 0x140c961db: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1115;
    *(uint8_t*)0x7fff001feda6 = t1116;
    *(uint8_t*)0x7fff001feda5 = t1117;
    *(uint8_t*)0x7fff001feda4 = t1118;
    *(uint8_t*)0x7fff001feda3 = t1119;
    *(uint8_t*)0x7fff001feda2 = t1120;
    *(uint8_t*)0x7fff001feda1 = t1121;
    *(uint64_t*)0x7fff001feda0 = v9292;

    // 0x140c961f6: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t1122;
    *(uint8_t*)0x7fff001fedae = t1123;
    *(uint8_t*)0x7fff001fedad = t1124;
    *(uint8_t*)0x7fff001fedac = t1125;
    *(uint8_t*)0x7fff001fedab = t1126;
    *(uint8_t*)0x7fff001fedaa = t1127;
    *(uint8_t*)0x7fff001feda9 = t1128;
    *(uint64_t*)0x7fff001feda8 = v9341;

    // 0x140c9620d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t1129;
    *(uint8_t*)0x7fff001fee1e = t1130;
    *(uint8_t*)0x7fff001fee1d = t1131;
    *(uint8_t*)0x7fff001fee1c = t1132;
    *(uint8_t*)0x7fff001fee1b = t1133;
    *(uint8_t*)0x7fff001fee1a = t1134;
    *(uint8_t*)0x7fff001fee19 = t1135;
    *(uint64_t*)0x7fff001fee18 = v9366;

    // 0x140c96238: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t1136;
    *(uint8_t*)0x7fff001fec76 = t1137;
    *(uint8_t*)0x7fff001fec75 = t1138;
    *(uint8_t*)0x7fff001fec74 = t1139;
    *(uint8_t*)0x7fff001fec73 = t1140;
    *(uint8_t*)0x7fff001fec72 = t1141;
    *(uint8_t*)0x7fff001fec71 = t1142;
    *(uint64_t*)0x7fff001fec70 = v9401;

    // 0x140c96243: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t1143;
    *(uint8_t*)0x7fff001fecde = t1144;
    *(uint8_t*)0x7fff001fecdd = t1145;
    *(uint8_t*)0x7fff001fecdc = t1146;
    *(uint8_t*)0x7fff001fecdb = t1147;
    *(uint8_t*)0x7fff001fecda = t1148;
    *(uint8_t*)0x7fff001fecd9 = t1149;
    *(uint64_t*)0x7fff001fecd8 = v9416;

    // 0x140c9625b: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t1150;
    *(uint8_t*)0x7fff001fed4e = t1151;
    *(uint8_t*)0x7fff001fed4d = t1152;
    *(uint8_t*)0x7fff001fed4c = t1153;
    *(uint8_t*)0x7fff001fed4b = t1154;
    *(uint8_t*)0x7fff001fed4a = t1155;
    *(uint8_t*)0x7fff001fed49 = t1156;
    *(uint64_t*)0x7fff001fed48 = v9435;

    // 0x140c96270: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t1157;
    *(uint8_t*)0x7fff001fed3e = t1158;
    *(uint8_t*)0x7fff001fed3d = t1159;
    *(uint8_t*)0x7fff001fed3c = t1160;
    *(uint8_t*)0x7fff001fed3b = t1161;
    *(uint8_t*)0x7fff001fed3a = t1162;
    *(uint8_t*)0x7fff001fed39 = t1163;
    *(uint64_t*)0x7fff001fed38 = v9452;

    // 0x140c96285: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t1164;
    *(uint8_t*)0x7fff001fedc6 = t1165;
    *(uint8_t*)0x7fff001fedc5 = t1166;
    *(uint8_t*)0x7fff001fedc4 = t1167;
    *(uint8_t*)0x7fff001fedc3 = t1168;
    *(uint8_t*)0x7fff001fedc2 = t1169;
    *(uint8_t*)0x7fff001fedc1 = t1170;
    *(uint64_t*)0x7fff001fedc0 = v9469;

    // 0x140c96297: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t1171;
    *(uint8_t*)0x7fff001fedfe = t1172;
    *(uint8_t*)0x7fff001fedfd = t1173;
    *(uint8_t*)0x7fff001fedfc = t1174;
    *(uint8_t*)0x7fff001fedfb = t1175;
    *(uint8_t*)0x7fff001fedfa = t1176;
    *(uint8_t*)0x7fff001fedf9 = t1177;
    *(uint64_t*)0x7fff001fedf8 = v9486;

    // 0x140c9629f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t1178;
    *(uint8_t*)0x7fff001fedbe = t1179;
    *(uint8_t*)0x7fff001fedbd = t1180;
    *(uint8_t*)0x7fff001fedbc = t1181;
    *(uint8_t*)0x7fff001fedbb = t1182;
    *(uint8_t*)0x7fff001fedba = t1183;
    *(uint8_t*)0x7fff001fedb9 = t1184;
    *(uint64_t*)0x7fff001fedb8 = v9501;

    // 0x140c962a3: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = t1185;
    *(uint8_t*)0x7fff001fec9e = t1186;
    *(uint8_t*)0x7fff001fec9d = t1187;
    *(uint8_t*)0x7fff001fec9c = t1188;
    *(uint8_t*)0x7fff001fec9b = t859;
    *(uint8_t*)0x7fff001fec9a = t860;
    *(uint8_t*)0x7fff001fec99 = t861;
    *(uint64_t*)0x7fff001fec98 = v8676;

    // 0x140c962aa: mov qword ptr [rbp - 0x1a8], rbx
    *(uint8_t*)0x7fff001fec8f = t1185;
    *(uint8_t*)0x7fff001fec8e = t1186;
    *(uint8_t*)0x7fff001fec8d = t1187;
    *(uint8_t*)0x7fff001fec8c = t1188;
    *(uint8_t*)0x7fff001fec8b = t859;
    *(uint8_t*)0x7fff001fec8a = t860;
    *(uint8_t*)0x7fff001fec89 = t861;
    *(uint64_t*)0x7fff001fec88 = v8676;

    // 0x140c962ea: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t1189;
    *(uint8_t*)0x7fff001fed46 = t1190;
    *(uint8_t*)0x7fff001fed45 = t1191;
    *(uint8_t*)0x7fff001fed44 = t1192;
    *(uint8_t*)0x7fff001fed43 = t1193;
    *(uint8_t*)0x7fff001fed42 = t1194;
    *(uint8_t*)0x7fff001fed41 = t1195;
    *(uint64_t*)0x7fff001fed40 = v9580;

    // 0x140c96305: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t1196;
    *(uint8_t*)0x7fff001fed5e = t1197;
    *(uint8_t*)0x7fff001fed5d = t1198;
    *(uint8_t*)0x7fff001fed5c = t1199;
    *(uint8_t*)0x7fff001fed5b = t1200;
    *(uint8_t*)0x7fff001fed5a = t1201;
    *(uint8_t*)0x7fff001fed59 = t1202;
    *(uint64_t*)0x7fff001fed58 = v9613;

    // 0x140c96327: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t1203;
    *(uint8_t*)0x7fff001fed66 = t1204;
    *(uint8_t*)0x7fff001fed65 = t1205;
    *(uint8_t*)0x7fff001fed64 = t1206;
    *(uint8_t*)0x7fff001fed63 = t1207;
    *(uint8_t*)0x7fff001fed62 = t1208;
    *(uint8_t*)0x7fff001fed61 = t1209;
    *(uint64_t*)0x7fff001fed60 = v9648;

    // 0x140c96350: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t1210;
    *(uint8_t*)0x7fff001fee0e = t1211;
    *(uint8_t*)0x7fff001fee0d = t1212;
    *(uint8_t*)0x7fff001fee0c = t1213;
    *(uint8_t*)0x7fff001fee0b = t1214;
    *(uint8_t*)0x7fff001fee0a = t1215;
    *(uint8_t*)0x7fff001fee09 = t1216;
    *(uint64_t*)0x7fff001fee08 = v9693;

    // 0x140c9635c: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = t1217;
    *(uint8_t*)0x7fff001fec96 = t1218;
    *(uint8_t*)0x7fff001fec95 = t1219;
    *(uint8_t*)0x7fff001fec94 = t1220;
    *(uint8_t*)0x7fff001fec93 = t1221;
    *(uint8_t*)0x7fff001fec92 = t1222;
    *(uint8_t*)0x7fff001fec91 = t1223;
    *(uint64_t*)0x7fff001fec90 = v9710;

    // 0x140c96386: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t1224;
    *(uint8_t*)0x7fff001fedf6 = t1225;
    *(uint8_t*)0x7fff001fedf5 = t1226;
    *(uint8_t*)0x7fff001fedf4 = t1227;
    *(uint8_t*)0x7fff001fedf3 = t1228;
    *(uint8_t*)0x7fff001fedf2 = t1229;
    *(uint8_t*)0x7fff001fedf1 = t1230;
    *(uint64_t*)0x7fff001fedf0 = v9745;

    // 0x140c963a3: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9773;

    // 0x140c963b1: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = t1231;
    *(uint8_t*)0x7fff001feca6 = t1232;
    *(uint8_t*)0x7fff001feca5 = t1233;
    *(uint8_t*)0x7fff001feca4 = t1234;
    *(uint8_t*)0x7fff001feca3 = t1235;
    *(uint8_t*)0x7fff001feca2 = t1236;
    *(uint8_t*)0x7fff001feca1 = t1237;
    *(uint64_t*)0x7fff001feca0 = v8842;

    // 0x140c963c5: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9811;

    // 0x140c963e8: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t1238;
    *(uint8_t*)0x7fff001fee2e = t1239;
    *(uint8_t*)0x7fff001fee2d = t1240;
    *(uint8_t*)0x7fff001fee2c = t1241;
    *(uint8_t*)0x7fff001fee2b = t1242;
    *(uint8_t*)0x7fff001fee2a = t1243;
    *(uint8_t*)0x7fff001fee29 = t1244;
    *(uint64_t*)0x7fff001fee28 = v9887;

    // 0x140c963f4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t1245;
    *(uint8_t*)0x7fff001fee1e = t1246;
    *(uint8_t*)0x7fff001fee1d = t1247;
    *(uint8_t*)0x7fff001fee1c = t1248;
    *(uint8_t*)0x7fff001fee1b = t1249;
    *(uint8_t*)0x7fff001fee1a = t1250;
    *(uint8_t*)0x7fff001fee19 = t1251;
    *(uint64_t*)0x7fff001fee18 = v9904;

    // 0x140c963fc: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t1252;
    *(uint8_t*)0x7fff001fedee = t1253;
    *(uint8_t*)0x7fff001feded = t1254;
    *(uint8_t*)0x7fff001fedec = t1255;
    *(uint8_t*)0x7fff001fedeb = t1256;
    *(uint8_t*)0x7fff001fedea = t1257;
    *(uint8_t*)0x7fff001fede9 = t1258;
    *(uint64_t*)0x7fff001fede8 = v9919;

    // 0x140c9644b: mov qword ptr [r10 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1259;
    *(uint8_t*)0x7fff001fee76 = t1260;
    *(uint8_t*)0x7fff001fee75 = t1261;
    *(uint8_t*)0x7fff001fee74 = t1262;
    *(uint8_t*)0x7fff001fee73 = t1263;
    *(uint8_t*)0x7fff001fee72 = t1264;
    *(uint8_t*)0x7fff001fee71 = t1265;
    *(uint64_t*)0x7fff001fee70 = v9999;

    // 0x140c96479: movzx eax, dl
    *(bytes<0>*)<sym> = t1266;
    *(bytes<0>*)<sym> = t1267;

    // 0x140c9647f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t1268;
    *(uint8_t*)0x7fff001fee16 = t1269;
    *(uint8_t*)0x7fff001fee15 = t1270;
    *(uint8_t*)0x7fff001fee14 = t1271;
    *(uint8_t*)0x7fff001fee13 = t1272;
    *(uint8_t*)0x7fff001fee12 = t1273;
    *(uint8_t*)0x7fff001fee11 = t1274;
    *(uint64_t*)0x7fff001fee10 = v10063;

    // 0x140c9648a: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t1275;
    *(uint8_t*)0x7fff001fee96 = t1276;
    *(uint8_t*)0x7fff001fee95 = t1277;
    *(uint8_t*)0x7fff001fee94 = t1278;
    *(uint8_t*)0x7fff001fee93 = t1279;
    *(uint8_t*)0x7fff001fee92 = t1280;
    *(uint8_t*)0x7fff001fee91 = t1281;
    *(uint64_t*)0x7fff001fee90 = v10085;

    // 0x140c964a6: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t1282;
    *(uint8_t*)0x7fff001feece = t1283;
    *(uint8_t*)0x7fff001feecd = t1284;
    *(uint8_t*)0x7fff001feecc = t1285;
    *(uint8_t*)0x7fff001feecb = t1286;
    *(uint8_t*)0x7fff001feeca = t1287;
    *(uint8_t*)0x7fff001feec9 = t1288;
    *(uint64_t*)0x7fff001feec8 = v10120;

    // 0x140c964c4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t1289;
    *(uint8_t*)0x7fff001fed6e = t1290;
    *(uint8_t*)0x7fff001fed6d = t1291;
    *(uint8_t*)0x7fff001fed6c = t1292;
    *(uint8_t*)0x7fff001fed6b = t1293;
    *(uint8_t*)0x7fff001fed6a = t1294;
    *(uint8_t*)0x7fff001fed69 = t1295;
    *(uint64_t*)0x7fff001fed68 = v10159;

    // 0x140c96501: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t1296;
    *(uint8_t*)0x7fff001fed7e = t1297;
    *(uint8_t*)0x7fff001fed7d = t1298;
    *(uint8_t*)0x7fff001fed7c = t1299;
    *(uint8_t*)0x7fff001fed7b = t1300;
    *(uint8_t*)0x7fff001fed7a = t1301;
    *(uint8_t*)0x7fff001fed79 = t1302;
    *(uint64_t*)0x7fff001fed78 = v10217;

    // 0x140c96562: mov qword ptr [r10 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t1303;
    *(uint8_t*)0x7fff001feeee = t1304;
    *(uint8_t*)0x7fff001feeed = t1305;
    *(uint8_t*)0x7fff001feeec = t1306;
    *(uint8_t*)0x7fff001feeeb = t1307;
    *(uint8_t*)0x7fff001feeea = t1308;
    *(uint8_t*)0x7fff001feee9 = t1309;
    *(uint64_t*)0x7fff001feee8 = v10314;

    // 0x140c96570: shl eax, 0x1b
    *(bytes<0>*)<sym> = t1310;

    // 0x140c96573: add eax, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t1311;

    // 0x140c96594: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1312;
    *(uint8_t*)0x7fff001fef2e = t1313;
    *(uint8_t*)0x7fff001fef2d = t1314;
    *(uint8_t*)0x7fff001fef2c = t1315;
    *(uint8_t*)0x7fff001fef2b = t1316;
    *(uint8_t*)0x7fff001fef2a = t1317;
    *(uint8_t*)0x7fff001fef29 = t1318;
    *(uint64_t*)0x7fff001fef28 = v10370;

    // 0x140c965d7: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t1319;
    *(uint8_t*)0x7fff001fef36 = t1320;
    *(uint8_t*)0x7fff001fef35 = t1321;
    *(uint8_t*)0x7fff001fef34 = t1322;
    *(uint8_t*)0x7fff001fef33 = t1323;
    *(uint8_t*)0x7fff001fef32 = t1324;
    *(uint8_t*)0x7fff001fef31 = t1325;
    *(uint64_t*)0x7fff001fef30 = v10441;

    // 0x140c9660b: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t1326;
    *(uint8_t*)0x7fff001fef46 = t1327;
    *(uint8_t*)0x7fff001fef45 = t1328;
    *(uint8_t*)0x7fff001fef44 = t1329;
    *(uint8_t*)0x7fff001fef43 = t1330;
    *(uint8_t*)0x7fff001fef42 = t1331;
    *(uint8_t*)0x7fff001fef41 = t1332;
    *(uint64_t*)0x7fff001fef40 = v10485;

    // 0x140c96669: mov qword ptr [r10 + 0x108], rdx
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v10552;

    // 0x140c966a8: mov qword ptr [r10 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = t1333;
    *(uint8_t*)0x7fff001fef6e = t1334;
    *(uint8_t*)0x7fff001fef6d = t1335;
    *(uint8_t*)0x7fff001fef6c = t1336;
    *(uint8_t*)0x7fff001fef6b = t1337;
    *(uint8_t*)0x7fff001fef6a = t1338;
    *(uint8_t*)0x7fff001fef69 = t1339;
    *(uint64_t*)0x7fff001fef68 = v10605;

    // 0x140c966ec: mov qword ptr [r10 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t1340;
    *(uint8_t*)0x7fff001fef96 = t1341;
    *(uint8_t*)0x7fff001fef95 = t1342;
    *(uint8_t*)0x7fff001fef94 = t1343;
    *(uint8_t*)0x7fff001fef93 = t1344;
    *(uint8_t*)0x7fff001fef92 = t1345;
    *(uint8_t*)0x7fff001fef91 = t1346;
    *(uint64_t*)0x7fff001fef90 = v10698;

    // 0x140c9670c: mov qword ptr [r10 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t1347;
    *(uint8_t*)0x7fff001fef9e = t1348;
    *(uint8_t*)0x7fff001fef9d = t1349;
    *(uint8_t*)0x7fff001fef9c = t1350;
    *(uint8_t*)0x7fff001fef9b = t1351;
    *(uint8_t*)0x7fff001fef9a = t1352;
    *(uint8_t*)0x7fff001fef99 = t1353;
    *(uint64_t*)0x7fff001fef98 = v10733;

    // 0x140c96784: mov qword ptr [rsi + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t1354;
    *(uint8_t*)0x7fff001fefb6 = t1355;
    *(uint8_t*)0x7fff001fefb5 = t1356;
    *(uint8_t*)0x7fff001fefb4 = t1357;
    *(uint8_t*)0x7fff001fefb3 = t1358;
    *(uint8_t*)0x7fff001fefb2 = t1359;
    *(uint8_t*)0x7fff001fefb1 = t1360;
    *(uint64_t*)0x7fff001fefb0 = v10862;

    // 0x140c967be: mov qword ptr [rsi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1361;
    *(uint8_t*)0x7fff001fefde = t1362;
    *(uint8_t*)0x7fff001fefdd = t1363;
    *(uint8_t*)0x7fff001fefdc = t1364;
    *(uint8_t*)0x7fff001fefdb = t1365;
    *(uint8_t*)0x7fff001fefda = t1366;
    *(uint8_t*)0x7fff001fefd9 = t1367;
    *(uint64_t*)0x7fff001fefd8 = v10919;

    // 0x140c967ee: mov qword ptr [rsi + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1368;
    *(uint8_t*)0x7fff001fefe6 = t1369;
    *(uint8_t*)0x7fff001fefe5 = t1370;
    *(uint8_t*)0x7fff001fefe4 = t1371;
    *(uint8_t*)0x7fff001fefe3 = t1372;
    *(uint8_t*)0x7fff001fefe2 = t1373;
    *(uint8_t*)0x7fff001fefe1 = t1374;
    *(uint64_t*)0x7fff001fefe0 = v10970;

    // 0x140c9680e: mov qword ptr [rsi + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t1375;
    *(uint8_t*)0x7fff001fefee = t1376;
    *(uint8_t*)0x7fff001fefed = t1377;
    *(uint8_t*)0x7fff001fefec = t1378;
    *(uint8_t*)0x7fff001fefeb = t1379;
    *(uint8_t*)0x7fff001fefea = t1380;
    *(uint8_t*)0x7fff001fefe9 = t1381;
    *(uint64_t*)0x7fff001fefe8 = v11009;

    // 0x140c9682a: mov qword ptr [rsi + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1382;
    *(uint8_t*)0x7fff001feff6 = t1383;
    *(uint8_t*)0x7fff001feff5 = t1384;
    *(uint8_t*)0x7fff001feff4 = t1385;
    *(uint8_t*)0x7fff001feff3 = t1386;
    *(uint8_t*)0x7fff001feff2 = t1387;
    *(uint8_t*)0x7fff001feff1 = t1388;
    *(uint64_t*)0x7fff001feff0 = v11038;

    // 0x140399b21: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x9b;
    *(uint64_t*)0x7fff001fee38 = 0x140399b26;

    // 0x140399b2e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x9b;
    *(uint64_t*)0x7fff001feff8 = 0x140399b32;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1389;
    *(uint8_t*)0xe19d4d24663fccee = t1389;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1390;
    *(uint8_t*)0xe19d4d24663fccee = t1390;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1391;
    *(uint8_t*)0xe19d4d24663fccee = t1391;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1392;
    *(uint8_t*)0xe19d4d24663fccee = t1392;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1393;
    *(uint8_t*)0xe19d4d24663fccee = t1393;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1394;
    *(uint8_t*)0xe19d4d24663fccee = t1394;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1395;
    *(uint8_t*)0xe19d4d24663fccee = t1395;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1396;
    *(uint8_t*)0xe19d4d24663fccee = t1396;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1397;
    *(uint8_t*)0xe19d4d24663fccee = t1397;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1398;
    *(uint8_t*)0xe19d4d24663fccee = t1398;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1399;
    *(uint8_t*)0xe19d4d24663fccee = t1399;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1400;
    *(uint8_t*)0xe19d4d24663fccee = t1400;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1401;
    *(uint8_t*)0xe19d4d24663fccee = t1401;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1402;
    *(uint8_t*)0xe19d4d24663fccee = t1402;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1403;
    *(uint8_t*)0xe19d4d24663fccee = t1403;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1404;
    *(uint8_t*)0xe19d4d24663fccee = t1404;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1405;
    *(uint8_t*)0xe19d4d24663fccee = t1405;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1406;
    *(uint8_t*)0xe19d4d24663fccee = t1406;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1407;
    *(uint8_t*)0xe19d4d24663fccee = t1407;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1408;
    *(uint8_t*)0xe19d4d24663fccee = t1408;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1409;
    *(uint8_t*)0xe19d4d24663fccee = t1409;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1410;
    *(uint8_t*)0xe19d4d24663fccee = t1410;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1411;
    *(uint8_t*)0xe19d4d24663fccee = t1411;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1412;
    *(uint8_t*)0xe19d4d24663fccee = t1412;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1413;
    *(uint8_t*)0xe19d4d24663fccee = t1413;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1414;
    *(uint8_t*)0xe19d4d24663fccee = t1414;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1415;
    *(uint8_t*)0xe19d4d24663fccee = t1415;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1416;
    *(uint8_t*)0xe19d4d24663fccee = t1416;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1417;
    *(uint8_t*)0xe19d4d24663fccee = t1417;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1418;
    *(uint8_t*)0xe19d4d24663fccee = t1418;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1419;
    *(uint8_t*)0xe19d4d24663fccee = t1419;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1420;
    *(uint8_t*)0xe19d4d24663fccee = t1420;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1421;
    *(uint8_t*)0xe19d4d24663fccee = t1421;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1422;
    *(uint8_t*)0xe19d4d24663fccee = t1422;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1423;
    *(uint8_t*)0xe19d4d24663fccee = t1423;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1424;
    *(uint8_t*)0xe19d4d24663fccee = t1424;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1425;
    *(uint8_t*)0xe19d4d24663fccee = t1425;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1426;
    *(uint8_t*)0xe19d4d24663fccee = t1426;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1427;
    *(uint8_t*)0xe19d4d24663fccee = t1427;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1428;
    *(uint8_t*)0xe19d4d24663fccee = t1428;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t1429;
    *(uint8_t*)0xe19d4d24663fccee = t1429;
```
