# Devirtualized pseudocode — chain bdll_18039bf58

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039bf58` |
| seed | `0x3bfc836ca2d04fa3` |
| insns_emulated | `2009` |
| expected_insns | `1871` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1784 |
| raw mem_writes | 1939 |
| stmts after lifting | 3723 |
| constant-only writes before fold | 2095 |
| constant-only writes after fold  | 2095 |
| byte-stores coalesced | 189 |
| stmts killed by DCE | 1251 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.29 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = -(v4828)
    t2 = (v4838 + v4828)
    t3 = zext<?>(v5381)
    t4 = zext<?>(v5384)
    t5 = zext<?>(v5399)
    t6 = zext<?>(v5402)
    t7 = (v5410 >> 0x15)
    t8 = zext<?>(v5421)
    t9 = zext<?>(v5435)
   t10 = concat(0x0, ((v5461 == 1) ? 0x1 : 0x0))
   t11 = zext<?>(v5469)
   t12 = (v5478 << 0x15)
   t13 = (v5480 | v5403)
   t14 = (v5494 >> 0x2a)
   t15 = zext<?>(v5505)
   t16 = zext<?>(v5519)
   t17 = concat(0x0, ((v5546 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v5550)
   t19 = zext<?>(v5558)
   t20 = zext<?>(v5569)
   t21 = (v5559 << 0x2a)
   t22 = (v5487 & v5584)
   t23 = (v5586 | v5577)
   t24 = (v5600 >> 0x3f)
   t25 = concat(extract<63:8>(v5577), ((v5625 == 1) ? 0x1 : 0x0))
   t26 = concat(0x0, (((v5461 == 1) ? 0x1 : 0x0) & ((v5625 == 1) ? 0x1 : 0x0)))
   t27 = concat(0x0, ((((v5461 == 1) ? 0x1 : 0x0) & ((v5625 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5602)))
   t28 = zext<?>(v5644)
   t29 = (v5645 << 0x3f)
   t30 = ((extract<0:0>((v5593 >> 0x3f)) == 0) ? v5593 : (v5593 & (v5593 - 0x8000000000000000)))
   t31 = (v5655 | v5647)
   t32 = (v5664 - v5657)
   t33 = (v5743 * v4158)
   t34 = zext<?>(v5749)
   t35 = zext<?>(v5754)
   t36 = zext<?>(v5762)
   t37 = zext<?>(v5765)
   t38 = zext<?>(v5784)
   t39 = (v5792 >> 0x15)
   t40 = zext<?>(v5812)
   t41 = zext<?>(v5826)
   t42 = concat(0x0, (((~(v5852) & ~(v5856)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5884)
   t44 = zext<?>(v5887)
   t45 = zext<?>(v5896)
   t46 = (v5897 << 0x15)
   t47 = (v5901 | v5785)
   t48 = zext<?>(v5925)
   t49 = (v5745 >> 0x2a)
   t50 = zext<?>(v5940)
   t51 = zext<?>(v5954)
   t52 = concat(0x0, (((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0))
   t53 = concat(0x0, ((v6041 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v6053)
   t55 = zext<?>(v6056)
   t56 = zext<?>(v6064)
   t57 = zext<?>(v6072)
   t58 = zext<?>(v6081)
   t59 = (v6082 << 0x2a)
   t60 = (v5908 & v6093)
   t61 = (v6095 | v6086)
   t62 = (v6118 >> 0x3f)
   t63 = zext<?>(v6138)
   t64 = zext<?>(v6170)
   t65 = concat(0x1fff, (0x1 ^ extract<7:0>(v6120)))
   t66 = concat(0xffffff, (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, (((v6041 == 1) ? 0x1 : 0x0) & (((~(v5852) & ~(v5856)) == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, ((((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0) | (((v6041 == 1) ? 0x1 : 0x0) & (((~(v5852) & ~(v5856)) == 1) ? 0x1 : 0x0))))
   t69 = concat(extract<63:8>(v6073), ((v6239 == 1) ? 0x1 : 0x0))
   t70 = concat(extract<63:8>(v6073), (((v6239 == 1) ? 0x1 : 0x0) & ((((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0) | (((v6041 == 1) ? 0x1 : 0x0) & (((~(v5852) & ~(v5856)) == 1) ? 0x1 : 0x0)))))
   t71 = concat(extract<63:8>(v6073), ((((v6239 == 1) ? 0x1 : 0x0) & ((((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0) | (((v6041 == 1) ? 0x1 : 0x0) & (((~(v5852) & ~(v5856)) == 1) ? 0x1 : 0x0)))) | (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0)))
   t72 = concat(extract<63:8>(v6073), (((((v6239 == 1) ? 0x1 : 0x0) & ((((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0) | (((v6041 == 1) ? 0x1 : 0x0) & (((~(v5852) & ~(v5856)) == 1) ? 0x1 : 0x0)))) | (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0)) ^ (0x1 ^ extract<7:0>(v6120))))
   t73 = zext<?>(v6265)
   t74 = (v6266 << 0x3f)
   t75 = ((extract<0:0>((v6102 >> 0x3f)) == 0) ? v6102 : (v6102 & (v6102 - 0x8000000000000000)))
   t76 = (v6276 | v6268)
   t77 = (v6287 ^ v6285)
   t78 = (v6291 * v6285)
   t79 = (v6302 >> 0x3c)
   t80 = (v6330 >> 0x22)
   t81 = zext<?>(v6341)
   t82 = (v6334 >> (zext<64>(extract<7:0>(v6304)) & 0x3f))
   t83 = (v6344 ^ v6298)
   t84 = (v6362 ^ v6360)
   t85 = (v6366 * v6360)
   t86 = (v6377 >> 0x3c)
   t87 = (v6386 >> 0x22)
   t88 = zext<?>(v6397)
   t89 = (v6390 >> (zext<64>(extract<7:0>(v6379)) & 0x3f))
   t90 = (v6358 * v6285)
   t91 = (v6400 ^ v6373)
   t92 = (v6411 * v6360)
   t93 = (v6418 ^ v6407)
   t94 = (v6429 ^ v6422)
   t95 = concat(0x0, ((v6443 == 0) ? 0x1 : 0x0))
   t96 = (v6460 ^ v6458)
   t97 = (v6473 * v6458)
   t98 = (v6484 >> 0x3c)
   t99 = (v6493 >> 0x22)
  t100 = zext<?>(v6508)
  t101 = (v6501 >> (zext<64>(extract<7:0>(v6486)) & 0x3f))
  t102 = (v6511 ^ v6480)
  t103 = (v6518 * v6458)
  t104 = (v6525 ^ v6407)
  t105 = (v6547 ^ v6529)
  t106 = concat(0x0, ((v6561 == 0) ? 0x1 : 0x0))
  t107 = (v6556 | v6438)
  t108 = concat(0x0, ((v6588 == 1) ? 0x1 : 0x0))
  t109 = (v6594 ^ v6592)
  t110 = (v6596 * v6592)
  t111 = (v6607 >> 0x3c)
  t112 = (v6616 >> 0x22)
  t113 = zext<?>(v6627)
  t114 = (v6620 >> (zext<64>(extract<7:0>(v6609)) & 0x3f))
  t115 = (v6630 ^ v6603)
  t116 = (v6637 * v6592)
  t117 = (v6644 ^ v6407)
  t118 = concat(0x0, ((v6670 == 0) ? 0x1 : 0x0))
  t119 = concat(0x0, ((v6670 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6689)
  t121 = (v6697 * v6690)
  t122 = (v6705 - v6699)
  t123 = (v6699 + v3085)
  t124 = (v6731 * v4158)
  t125 = (v6733 + v6737)
  t126 = (v6739 * v6703)
  t127 = (v6733 + v6745)
  t128 = (v6747 - v6741)
  t129 = (v6741 + v6116)
  t130 = (v6805 * v6703)
  t131 = (v6813 - v6807)
  t132 = (v6829 + v6807)
  t133 = (v6837 + v6845)
  t134 = zext<?>(v6872)
  t135 = zext<?>(v6877)
  t136 = concat(0x0, ((v6894 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6904)
  t138 = (v6907 << 0x15)
  t139 = (v6909 | v6878)
  t140 = concat(0x0, ((v6935 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v6939)
  t142 = zext<?>(v6947)
  t143 = zext<?>(v6958)
  t144 = (v6948 << 0x2a)
  t145 = (v6916 & v6973)
  t146 = (v6975 | v6966)
  t147 = concat(extract<63:8>(v6966), ((v6994 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (((v6894 == 1) ? 0x1 : 0x0) & ((v6994 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, ((((v6894 == 1) ? 0x1 : 0x0) & ((v6994 == 1) ? 0x1 : 0x0)) ^ v6135))
  t150 = zext<?>(v7013)
  t151 = (v7014 << 0x3f)
  t152 = ((extract<0:0>((v6982 >> 0x3f)) == 0) ? v6982 : (v6982 & (v6982 - 0x8000000000000000)))
  t153 = (v7024 | v7016)
  t154 = (v7033 - v7026)
  t155 = (v7035 * v6703)
  t156 = (v7058 - v7026)
  t157 = (v7026 + v7054)
  t158 = (v7060 - v7054)
  t159 = (v7099 * v6703)
  t160 = (v7107 - v7115)
  t161 = (v7115 + v5187)
  t162 = zext<?>(v7366)
  t163 = zext<?>(v7377)
  t164 = concat(0x0, ((v7394 == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v7404)
  t166 = (v7413 << 0x15)
  t167 = (v7415 | v7378)
  t168 = concat(0x0, ((v7441 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7445)
  t170 = zext<?>(v7453)
  t171 = zext<?>(v7464)
  t172 = (v7454 << 0x2a)
  t173 = (v7422 & v7479)
  t174 = (v7481 | v7472)
  t175 = concat(extract<63:8>(v7472), ((v7500 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v7394 == 1) ? 0x1 : 0x0) & ((v7500 == 1) ? 0x1 : 0x0)))
  t177 = concat(0x0, ((((v7394 == 1) ? 0x1 : 0x0) & ((v7500 == 1) ? 0x1 : 0x0)) ^ v6135))
  t178 = zext<?>(v7519)
  t179 = (v7520 << 0x3f)
  t180 = ((extract<0:0>((v7488 >> 0x3f)) == 0) ? v7488 : (v7488 & (v7488 - 0x8000000000000000)))
  t181 = (v7530 | v7522)
  t182 = (v7539 - v7532)
  t183 = (v7541 * v6703)
  t184 = (v7549 + v7532)
  t185 = (v7649 - v7656)
  t186 = (v7796 - v7656)
  t187 = (v7811 - v7698)
  t188 = (v7698 + v7656)
  t189 = zext<?>(v7927)
  t190 = zext<?>(v7932)
  t191 = zext<?>(v7950)
  t192 = (v7951 << 0x15)
  t193 = (v7961 | v7933)
  t194 = zext<?>(v7975)
  t195 = zext<?>(v7995)
  t196 = (v7996 << 0x2a)
  t197 = (v7968 & v8013)
  t198 = (v8015 | v8006)
  t199 = zext<?>(v8029)
  t200 = concat(extract<63:8>(v8030), (((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0))
  t201 = concat(extract<63:8>(v8030), ((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) ^ v5617))
  t202 = zext<?>(v8055)
  t203 = (v8056 << 0x3f)
  t204 = ((extract<0:0>((v8022 >> 0x3f)) == 0) ? v8022 : (v8022 & (v8022 - 0x8000000000000000)))
  t205 = (v8066 | v8058)
  t206 = (v8077 - v8068)
  t207 = (v8079 * v6703)
  t208 = (v8087 + v8068)
  t209 = (v8101 - v8091)
  t210 = (v8339 - v8091)
  t211 = (v8387 - v8091)
  t212 = (v8389 + v8380)
  t213 = (v8091 + v8407)
  t214 = (v8397 - v8407)
  t215 = (v8427 + v8419)
  t216 = (v8972 ^ v8970)
  t217 = (v8974 * v8970)
  t218 = (v8985 >> 0x3c)
  t219 = (v8994 >> 0x22)
  t220 = zext<?>(v9007)
  t221 = (v9000 >> (zext<64>(extract<7:0>(v8987)) & 0x3f))
  t222 = (v9010 ^ v8981)
  t223 = (v9028 * v8970)
  t224 = (v9035 ^ v6407)
  t225 = (v9092 + v9039)
  t226 = (v9094 * v6703)
  t227 = (v9449 - v9255)
  t228 = (v9459 + v9451)
  t229 = (v9558 - v9521)
  t230 = (v9572 - v9521)
  t231 = (v9574 - v9568)
  t232 = (v9590 + v9582)
  t233 = (v9735 - v9521)
  t234 = (v9737 - v9568)
  t235 = (v9761 + v9753)
  t236 = (v9784 + v9521)
  t237 = concat(extract<63:8>(v9753), 0x20)
  t238 = (v9838 - v9788)
  t239 = (v9877 - v9521)
  t240 = (v9879 - v9568)
  t241 = (v9911 - v9905)
  t242 = (v9927 + v9919)
  t243 = (v9521 + v4067)
  t244 = (v9937 + v9784)
  t245 = (v9953 + v9905)
  t246 = (v9969 + v9961)
  t247 = (v9989 ^ v9985)
  t248 = (v9991 * v9985)
  t249 = (v10002 >> 0x3c)
  t250 = (v10011 >> 0x22)
  t251 = zext<?>(v10022)
  t252 = (v10015 >> (zext<64>(extract<7:0>(v10004)) & 0x3f))
  t253 = (v10025 ^ v9998)
  t254 = (v9987 ^ v10058)
  t255 = (v10060 * v10058)
  t256 = (v10071 >> 0x3c)
  t257 = (v10080 >> 0x22)
  t258 = zext<?>(v10091)
  t259 = (v10084 >> (zext<64>(extract<7:0>(v10073)) & 0x3f))
  t260 = (v10051 * v9985)
  t261 = (v10094 ^ v10067)
  t262 = (v10105 * v10058)
  t263 = (v10112 ^ v10101)
  t264 = (v10134 ^ v10116)
  t265 = (v10143 + v10136)
  t266 = zext<?>(v10179)
  t267 = zext<?>(v10182)
  t268 = (v10210 >> 0x15)
  t269 = concat(0x0, (((~(v10228) & ~(v10232)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v10236)
  t271 = zext<?>(v10245)
  t272 = (v10246 << 0x15)
  t273 = (v10256 | v10183)
  t274 = zext<?>(v10270)
  t275 = (v10296 >> 0x2a)
  t276 = concat(0x0, (((~(v10314) & ~(v10318)) == 1) ? 0x1 : 0x0))
  t277 = concat(0x0, ((v10334 == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v10338)
  t279 = zext<?>(v10341)
  t280 = zext<?>(v10349)
  t281 = zext<?>(v10357)
  t282 = zext<?>(v10366)
  t283 = (v10367 << 0x2a)
  t284 = (v10263 & v10384)
  t285 = (v10386 | v10377)
  t286 = (v10145 >> 0x3f)
  t287 = zext<?>(v10414)
  t288 = zext<?>(v10422)
  t289 = concat(extract<63:8>(v10407), (((~(v10432) & ~(v10436)) == 1) ? 0x1 : 0x0))
  t290 = concat(0x0, (((v10334 == 1) ? 0x1 : 0x0) & (((~(v10228) & ~(v10232)) == 1) ? 0x1 : 0x0)))
  t291 = concat(0x0, ((((~(v10314) & ~(v10318)) == 1) ? 0x1 : 0x0) | (((v10334 == 1) ? 0x1 : 0x0) & (((~(v10228) & ~(v10232)) == 1) ? 0x1 : 0x0))))
  t292 = concat(0x0, ((v10459 == 1) ? 0x1 : 0x0))
  t293 = concat(0x0, (((v10459 == 1) ? 0x1 : 0x0) & ((((~(v10314) & ~(v10318)) == 1) ? 0x1 : 0x0) | (((v10334 == 1) ? 0x1 : 0x0) & (((~(v10228) & ~(v10232)) == 1) ? 0x1 : 0x0)))))
  t294 = concat(0x0, ((((v10459 == 1) ? 0x1 : 0x0) & ((((~(v10314) & ~(v10318)) == 1) ? 0x1 : 0x0) | (((v10334 == 1) ? 0x1 : 0x0) & (((~(v10228) & ~(v10232)) == 1) ? 0x1 : 0x0)))) | (((~(v10432) & ~(v10436)) == 1) ? 0x1 : 0x0)))
  t295 = concat(0x0, (((((v10459 == 1) ? 0x1 : 0x0) & ((((~(v10314) & ~(v10318)) == 1) ? 0x1 : 0x0) | (((v10334 == 1) ? 0x1 : 0x0) & (((~(v10228) & ~(v10232)) == 1) ? 0x1 : 0x0)))) | (((~(v10432) & ~(v10436)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v10407)))
  t296 = zext<?>(v10485)
  t297 = (v10486 << 0x3f)
  t298 = ((extract<0:0>((v10393 >> 0x3f)) == 0) ? v10393 : (v10393 & (v10393 - 0x8000000000000000)))
  t299 = (v10496 | v10488)
  t300 = (v10511 + v10507)
  t301 = (v10525 * v10513)
  t302 = (v10507 + v4158)
  t303 = (v10536 - v10532)
  t304 = (v10575 | v10594)
  t305 = (v10596 | v10603)
  t306 = (v10605 | v10612)
  t307 = (v10628 - v10498)
  t308 = (v10630 * v10621)
  t309 = (v10638 + v10498)
  t310 = (v10594 | v10603)
  t311 = (v10661 | v10612)
  t312 = (v10675 - v10677)
  t313 = (v10694 * v10679)
  t314 = (v10677 + v10707)
  t315 = (v10719 - v10711)
  t316 = (v10707 + v10729)
  t317 = (v10679 - v10733)
  t318 = (v10760 - v10711)
  t319 = (v10762 + v10753)
  t320 = (v10770 - v10729)
  t321 = (v10802 + v10800)
  t322 = (v10729 + v10711)
  t323 = (v10820 - v10836)
  t324 = (v10828 + v10836)
  t325 = (v10879 - v10881)
  t326 = (v10687 * v10883)
  t327 = (v10881 + v10891)
  t328 = (v10897 - v10904)
  t329 = (v10922 + v10912)
  t330 = (v10891 + v10932)
  t331 = (v10883 - v10936)
  t332 = (v10958 - v10920)
  t333 = (v10965 - v10932)
  t334 = (v10989 + v10981)
  t335 = (v10932 + v10920)
  t336 = (v11031 + v11019)
  t337 = (v11049 + v10532)
  t338 = (v10590 + v11053)
  t339 = (v11406 ^ v10116)
  t340 = (v11415 + v11408)
  t341 = zext<?>(v11438)
  t342 = zext<?>(v11441)
  t343 = (v11467 >> 0x15)
  t344 = concat(0x0, (((~(v11485) & ~(v11489)) == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v11493)
  t346 = zext<?>(v11502)
  t347 = (v11503 << 0x15)
  t348 = (v11513 | v11442)
  t349 = zext<?>(v11529)
  t350 = (v11555 >> 0x2a)
  t351 = concat(0x0, (((~(v11573) & ~(v11577)) == 1) ? 0x1 : 0x0))
  t352 = concat(0x0, ((v11593 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v11597)
  t354 = zext<?>(v11600)
  t355 = zext<?>(v11608)
  t356 = zext<?>(v11616)
  t357 = zext<?>(v11637)
  t358 = (v11520 & v11645)
  t359 = (v11625 << 0x2a)
  t360 = (v11647 | v11654)
  t361 = (v11417 >> 0x3f)
  t362 = zext<?>(v11682)
  t363 = concat(0x0, (((~(v11692) & ~(v11696)) == 1) ? 0x1 : 0x0))
  t364 = concat(0x0, (((v11593 == 1) ? 0x1 : 0x0) & (((~(v11485) & ~(v11489)) == 1) ? 0x1 : 0x0)))
  t365 = concat(0x0, ((((~(v11573) & ~(v11577)) == 1) ? 0x1 : 0x0) | (((v11593 == 1) ? 0x1 : 0x0) & (((~(v11485) & ~(v11489)) == 1) ? 0x1 : 0x0))))
  t366 = concat(extract<63:8>(v11617), ((v11845 == 1) ? 0x1 : 0x0))
  t367 = concat(extract<63:8>(v11617), (((v11845 == 1) ? 0x1 : 0x0) & ((((~(v11573) & ~(v11577)) == 1) ? 0x1 : 0x0) | (((v11593 == 1) ? 0x1 : 0x0) & (((~(v11485) & ~(v11489)) == 1) ? 0x1 : 0x0)))))
  t368 = concat(extract<63:8>(v11617), ((((v11845 == 1) ? 0x1 : 0x0) & ((((~(v11573) & ~(v11577)) == 1) ? 0x1 : 0x0) | (((v11593 == 1) ? 0x1 : 0x0) & (((~(v11485) & ~(v11489)) == 1) ? 0x1 : 0x0)))) | (((~(v11692) & ~(v11696)) == 1) ? 0x1 : 0x0)))
  t369 = concat(extract<63:8>(v11617), (((((v11845 == 1) ? 0x1 : 0x0) & ((((~(v11573) & ~(v11577)) == 1) ? 0x1 : 0x0) | (((v11593 == 1) ? 0x1 : 0x0) & (((~(v11485) & ~(v11489)) == 1) ? 0x1 : 0x0)))) | (((~(v11692) & ~(v11696)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v11675)))
  t370 = zext<?>(v11871)
  t371 = (v11872 << 0x3f)
  t372 = ((extract<0:0>((v11661 >> 0x3f)) == 0) ? v11661 : (v11661 & (v11661 - 0x8000000000000000)))
  t373 = (v11882 | v11874)
  t374 = -(v11884)
  t375 = (v11897 * v10687)
  t376 = (v11909 - v11884)
  t377 = (v11905 + v11884)
  t378 = (v11911 - v11905)
  t379 = (v12033 * v12035)
  t380 = (v12041 + v12037)
  t381 = (v12069 + v12061)
  t382 = (v12061 - v12079)
  t383 = (v12091 + v12083)
  t384 = (v12113 + v12105)
  t385 = (v12135 + v12127)
  t386 = (v12127 - v12145)
  t387 = (v12157 + v12149)
  t388 = -(v11919)
  t389 = (v11919 + v12057)
  t390 = (v12193 - v12057)
  t391 = (v12217 + v12201)
  t392 = (v12340 * v12035)
  t393 = (v12342 + v4093)
  t394 = (v12354 + v12079)
  t395 = (v12378 + v12145)
  t396 = (v12394 + v10032)
  t397 = (v12410 + v12402)
  t398 = (v12462 * v12596)
  t399 = (v12602 >> 0x20)
  t400 = (v12611 >> 0x3c)
  t401 = (v12604 >> (zext<64>(extract<7:0>(v12613)) & 0x3f))
  t402 = (v12620 ^ v12598)
  t403 = (v12627 * v12596)
  t404 = (v12634 ^ v12592)
  t405 = (v12656 * v12638)
  t406 = -(v12658)
  t407 = (v12674 * v12638)
  t408 = -(v12676)
  t409 = (v12692 * v12638)
  t410 = -(v12694)
  t411 = (v12710 * v12638)
  t412 = (v12716 ^ v12592)
  t413 = (v12718 ^ v12712)
  t414 = (v12732 * v12638)
  t415 = (v12738 - v12734)
  t416 = (v12802 * v12800)
  t417 = (v12808 >> 0x20)
  t418 = (v12817 >> 0x3c)
  t419 = (v12810 >> (zext<64>(extract<7:0>(v12819)) & 0x3f))
  t420 = (v12826 ^ v12804)
  t421 = (v12833 * v12800)
  t422 = (v12840 ^ v12725)
  t423 = (v12851 * v12844)
  t424 = (v12857 ^ v12853)
  t425 = (v12866 * v12844)
  t426 = (v12872 ^ v12868)
  t427 = (v12881 * v12844)
  t428 = (v12887 ^ v12883)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2056)
  t444 = extract<55:48>(v2056)
  t445 = extract<47:40>(v2056)
  t446 = extract<39:32>(v2056)
  t447 = extract<31:24>(v2056)
  t448 = extract<23:16>(v2056)
  t449 = extract<15:8>(v2056)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2055)
  t465 = extract<55:48>(v2055)
  t466 = extract<47:40>(v2055)
  t467 = extract<39:32>(v2055)
  t468 = extract<31:24>(v2055)
  t469 = extract<23:16>(v2055)
  t470 = extract<15:8>(v2055)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2051)
  t479 = extract<55:48>(v2051)
  t480 = extract<47:40>(v2051)
  t481 = extract<39:32>(v2051)
  t482 = extract<31:24>(v2051)
  t483 = extract<23:16>(v2051)
  t484 = extract<15:8>(v2051)
  t485 = extract<63:56>(v2247)
  t486 = extract<55:48>(v2247)
  t487 = extract<47:40>(v2247)
  t488 = extract<39:32>(v2247)
  t489 = extract<31:24>(v2247)
  t490 = extract<23:16>(v2247)
  t491 = extract<15:8>(v2247)
  t492 = extract<63:56>(v2058)
  t493 = extract<55:48>(v2058)
  t494 = extract<47:40>(v2058)
  t495 = extract<39:32>(v2058)
  t496 = extract<31:24>(v2058)
  t497 = extract<23:16>(v2058)
  t498 = extract<15:8>(v2058)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = extract<63:56>(v4080)
  t514 = extract<55:48>(v4080)
  t515 = extract<47:40>(v4080)
  t516 = extract<39:32>(v4080)
  t517 = extract<31:24>(v4080)
  t518 = extract<23:16>(v4080)
  t519 = extract<15:8>(v4080)
  t520 = extract<63:56>(v4106)
  t521 = extract<55:48>(v4106)
  t522 = extract<47:40>(v4106)
  t523 = extract<39:32>(v4106)
  t524 = extract<31:24>(v4106)
  t525 = extract<23:16>(v4106)
  t526 = extract<15:8>(v4106)
  t527 = extract<63:56>(v4119)
  t528 = extract<55:48>(v4119)
  t529 = extract<47:40>(v4119)
  t530 = extract<39:32>(v4119)
  t531 = extract<31:24>(v4119)
  t532 = extract<23:16>(v4119)
  t533 = extract<15:8>(v4119)
  t534 = extract<63:56>(v4132)
  t535 = extract<55:48>(v4132)
  t536 = extract<47:40>(v4132)
  t537 = extract<39:32>(v4132)
  t538 = extract<31:24>(v4132)
  t539 = extract<23:16>(v4132)
  t540 = extract<15:8>(v4132)
  t541 = extract<63:56>(v4145)
  t542 = extract<55:48>(v4145)
  t543 = extract<47:40>(v4145)
  t544 = extract<39:32>(v4145)
  t545 = extract<31:24>(v4145)
  t546 = extract<23:16>(v4145)
  t547 = extract<15:8>(v4145)
  t548 = extract<63:56>(v4158)
  t549 = extract<55:48>(v4158)
  t550 = extract<47:40>(v4158)
  t551 = extract<39:32>(v4158)
  t552 = extract<31:24>(v4158)
  t553 = extract<23:16>(v4158)
  t554 = extract<15:8>(v4158)
  t555 = extract<63:56>(v4171)
  t556 = extract<55:48>(v4171)
  t557 = extract<47:40>(v4171)
  t558 = extract<39:32>(v4171)
  t559 = extract<31:24>(v4171)
  t560 = extract<23:16>(v4171)
  t561 = extract<15:8>(v4171)
  t562 = extract<63:56>(v4197)
  t563 = extract<55:48>(v4197)
  t564 = extract<47:40>(v4197)
  t565 = extract<39:32>(v4197)
  t566 = extract<31:24>(v4197)
  t567 = extract<23:16>(v4197)
  t568 = extract<15:8>(v4197)
  t569 = extract<63:56>(v4249)
  t570 = extract<55:48>(v4249)
  t571 = extract<47:40>(v4249)
  t572 = extract<39:32>(v4249)
  t573 = extract<31:24>(v4249)
  t574 = extract<23:16>(v4249)
  t575 = extract<15:8>(v4249)
  t576 = extract<63:56>(v4842)
  t577 = extract<55:48>(v4842)
  t578 = extract<47:40>(v4842)
  t579 = extract<39:32>(v4842)
  t580 = extract<31:24>(v4842)
  t581 = extract<23:16>(v4842)
  t582 = extract<15:8>(v4842)
  t583 = extract<31:0>(v5379)
  t584 = (v5381 & 0x1fffff)
  t585 = extract<31:24>(v5384)
  t586 = extract<23:16>(v5384)
  t587 = extract<15:8>(v5384)
  t588 = extract<7:0>(v5384)
  t589 = extract<31:0>((0x30 + v5379))
  t590 = (v5399 & 0x1fffff)
  t591 = extract<31:0>(v5414)
  t592 = extract<63:56>(v5414)
  t593 = extract<55:48>(v5414)
  t594 = extract<47:40>(v5414)
  t595 = extract<39:32>(v5414)
  t596 = extract<31:24>(v5414)
  t597 = extract<23:16>(v5414)
  t598 = extract<15:8>(v5414)
  t599 = (v5421 & 0x1fffff)
  t600 = extract<31:24>(v5435)
  t601 = extract<23:16>(v5435)
  t602 = extract<15:8>(v5435)
  t603 = extract<7:0>(v5435)
  t604 = (v5402 - 0x30)
  t605 = (extract<31:0>(v5414) + extract<31:0>(v5467))
  t606 = extract<31:0>(v5498)
  t607 = extract<63:56>(v5498)
  t608 = extract<55:48>(v5498)
  t609 = extract<47:40>(v5498)
  t610 = extract<39:32>(v5498)
  t611 = extract<31:24>(v5498)
  t612 = extract<23:16>(v5498)
  t613 = extract<15:8>(v5498)
  t614 = (v5505 & 0x1fffff)
  t615 = extract<31:24>(v5519)
  t616 = extract<23:16>(v5519)
  t617 = extract<15:8>(v5519)
  t618 = extract<7:0>(v5519)
  t619 = (v5469 & 0x1fffff)
  t620 = (extract<31:0>(v5548) & extract<31:0>(v5467))
  t621 = (v5550 + extract<31:0>(v5498))
  t622 = (v5558 | v5469)
  t623 = extract<63:56>(v5602)
  t624 = extract<55:48>(v5602)
  t625 = extract<47:40>(v5602)
  t626 = extract<39:32>(v5602)
  t627 = extract<31:24>(v5602)
  t628 = extract<23:16>(v5602)
  t629 = extract<15:8>(v5602)
  t630 = (v5569 & 0x1fffff)
  t631 = ((((v5461 == 1) ? 0x1 : 0x0) & ((v5625 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v5602))
  t632 = zext<?>(v5643)
  t633 = extract<31:0>(v5745)
  t634 = (v5749 & 0x1fffff)
  t635 = (v5762 - 0x44d58b84)
  t636 = (v5765 & 0x1fffff)
  t637 = extract<63:56>(v5745)
  t638 = extract<55:48>(v5745)
  t639 = extract<47:40>(v5745)
  t640 = extract<39:32>(v5745)
  t641 = extract<31:24>(v5745)
  t642 = extract<23:16>(v5745)
  t643 = extract<15:8>(v5745)
  t644 = extract<31:0>(v5805)
  t645 = extract<63:56>(v5805)
  t646 = extract<55:48>(v5805)
  t647 = extract<47:40>(v5805)
  t648 = extract<39:32>(v5805)
  t649 = extract<31:24>(v5805)
  t650 = extract<23:16>(v5805)
  t651 = extract<15:8>(v5805)
  t652 = (v5812 & 0x1fffff)
  t653 = (v5754 - v5784)
  t654 = extract<31:0>(v5858)
  t655 = (v5884 - 0x227)
  t656 = extract<31:0>((v5888 + v5805))
  t657 = (v5896 & 0x1fffff)
  t658 = extract<31:0>(v5933)
  t659 = extract<63:56>(v5933)
  t660 = extract<55:48>(v5933)
  t661 = extract<47:40>(v5933)
  t662 = extract<39:32>(v5933)
  t663 = extract<31:24>(v5933)
  t664 = extract<23:16>(v5933)
  t665 = extract<15:8>(v5933)
  t666 = (v5940 & 0x1fffff)
  t667 = (v5826 - v5925)
  t668 = (v5887 & 0x1fffff)
  t669 = extract<31:0>(v6043)
  t670 = (v6053 & extract<31:0>(v5858))
  t671 = (v6056 | extract<31:0>(v6027))
  t672 = (v6064 - 0x1)
  t673 = extract<31:0>((v6073 + v5933))
  t674 = extract<63:56>(v6120)
  t675 = extract<55:48>(v6120)
  t676 = extract<47:40>(v6120)
  t677 = extract<39:32>(v6120)
  t678 = extract<31:24>(v6120)
  t679 = extract<23:16>(v6120)
  t680 = extract<15:8>(v6120)
  t681 = extract<31:0>(v6120)
  t682 = (v6081 & 0x1fffff)
  t683 = (v5954 - v6170)
  t684 = (v6072 & 0x1fffff)
  t685 = (((((v6239 == 1) ? 0x1 : 0x0) & ((((~(v6021) & ~(v6025)) == 1) ? 0x1 : 0x0) | (((v6041 == 1) ? 0x1 : 0x0) & (((~(v5852) & ~(v5856)) == 1) ? 0x1 : 0x0)))) | (((~(v6212) & ~(v6216)) == 1) ? 0x1 : 0x0)) ^ (0x1 ^ extract<7:0>(v6120)))
  t686 = zext<?>(v6264)
  t687 = extract<31:0>(v6304)
  t688 = extract<31:0>(v6379)
  t689 = extract<63:56>(v6364)
  t690 = extract<55:48>(v6364)
  t691 = extract<47:40>(v6364)
  t692 = extract<39:32>(v6364)
  t693 = extract<31:24>(v6364)
  t694 = extract<23:16>(v6364)
  t695 = extract<15:8>(v6364)
  t696 = extract<31:0>(v6486)
  t697 = extract<63:56>(v6407)
  t698 = extract<55:48>(v6407)
  t699 = extract<47:40>(v6407)
  t700 = extract<39:32>(v6407)
  t701 = extract<31:24>(v6407)
  t702 = extract<23:16>(v6407)
  t703 = extract<15:8>(v6407)
  t704 = extract<31:0>(v6609)
  t705 = (v6648 - v6655)
  t706 = (extract<31:0>(v6687) & extract<31:0>(v6590))
  t707 = extract<31:0>((0x4 + v6763))
  t708 = (v6872 & 0x1fffff)
  t709 = (v6877 - 0x4)
  t710 = extract<31:0>((v6900 + v6902))
  t711 = (v6904 & 0x1fffff)
  t712 = (extract<31:0>(v6937) & extract<31:0>(v6900))
  t713 = (v6939 + extract<31:0>(v5933))
  t714 = (v6947 | v6904)
  t715 = (v6958 & 0x1fffff)
  t716 = ((((v6894 == 1) ? 0x1 : 0x0) & ((v6994 == 1) ? 0x1 : 0x0)) ^ v6135)
  t717 = zext<?>(v7012)
  t718 = extract<63:56>(v6703)
  t719 = extract<55:48>(v6703)
  t720 = extract<47:40>(v6703)
  t721 = extract<39:32>(v6703)
  t722 = extract<31:24>(v6689)
  t723 = extract<23:16>(v6689)
  t724 = extract<15:8>(v6689)
  t725 = (extract<31:0>(v6763) + 0x8)
  t726 = (v7366 & 0x1fffff)
  t727 = (v7377 - 0x8)
  t728 = (extract<31:0>(v7402) + extract<31:0>(v7400))
  t729 = (v7404 & 0x1fffff)
  t730 = (extract<31:0>(v7443) & extract<31:0>(v7400))
  t731 = (v7445 + extract<31:0>(v5933))
  t732 = (v7453 | v7404)
  t733 = (v7464 & 0x1fffff)
  t734 = ((((v7394 == 1) ? 0x1 : 0x0) & ((v7500 == 1) ? 0x1 : 0x0)) ^ v6135)
  t735 = zext<?>(v7518)
  t736 = extract<31:0>((0x28 + v7925))
  t737 = (v7927 & 0x1fffff)
  t738 = (v7932 - v5384)
  t739 = (extract<31:0>(v7948) + zext<?>(v7942))
  t740 = (v7950 & 0x1fffff)
  t741 = (v7975 - v5435)
  t742 = (extract<31:0>(v7993) + zext<?>(v7987))
  t743 = (v7995 & 0x1fffff)
  t744 = (v5519 - v8029)
  t745 = ((((~(v8039) & ~(v8043)) == 1) ? 0x1 : 0x0) ^ v5617)
  t746 = zext<?>(v8054)
  t747 = extract<31:0>(v8987)
  t748 = extract<31:0>(v10004)
  t749 = extract<63:56>(v10032)
  t750 = extract<55:48>(v10032)
  t751 = extract<47:40>(v10032)
  t752 = extract<39:32>(v10032)
  t753 = extract<31:24>(v10032)
  t754 = extract<23:16>(v10032)
  t755 = extract<15:8>(v10032)
  t756 = extract<31:0>(v10073)
  t757 = extract<63:56>(v10116)
  t758 = extract<55:48>(v10116)
  t759 = extract<47:40>(v10116)
  t760 = extract<39:32>(v10116)
  t761 = extract<31:24>(v10116)
  t762 = extract<23:16>(v10116)
  t763 = extract<15:8>(v10116)
  t764 = extract<31:0>((v10145 + v10166))
  t765 = (v10179 & 0x1fffff)
  t766 = (0x1ff000 - v10182)
  t767 = (extract<31:0>(v10212) + extract<31:0>(v10234))
  t768 = (0x3fff800 + v10236)
  t769 = (v10245 & 0x1fffff)
  t770 = (0x1ff800 - v10270)
  t771 = (v10236 & 0x1fffff)
  t772 = extract<31:0>(v10336)
  t773 = (v10338 & extract<31:0>(v10234))
  t774 = (v10341 | extract<31:0>(v10320))
  t775 = (v10349 + extract<31:0>(v10298))
  t776 = (0x1f + v10357)
  t777 = extract<31:0>(v10407)
  t778 = (v10366 & 0x1fffff)
  t779 = (0x1f - v10422)
  t780 = (v10357 & 0x1fffff)
  t781 = (((((v10459 == 1) ? 0x1 : 0x0) & ((((~(v10314) & ~(v10318)) == 1) ? 0x1 : 0x0) | (((v10334 == 1) ? 0x1 : 0x0) & (((~(v10228) & ~(v10232)) == 1) ? 0x1 : 0x0)))) | (((~(v10432) & ~(v10436)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v10407))
  t782 = zext<?>(v10484)
  t783 = extract<63:56>(v10642)
  t784 = extract<55:48>(v10642)
  t785 = extract<47:40>(v10642)
  t786 = extract<39:32>(v10642)
  t787 = extract<31:24>(v10642)
  t788 = extract<23:16>(v10642)
  t789 = extract<15:8>(v10642)
  t790 = extract<63:56>(v10687)
  t791 = extract<55:48>(v10687)
  t792 = extract<47:40>(v10687)
  t793 = extract<39:32>(v10687)
  t794 = extract<31:24>(v10687)
  t795 = extract<23:16>(v10687)
  t796 = extract<15:8>(v10687)
  t797 = extract<63:56>(v10860)
  t798 = extract<55:48>(v10860)
  t799 = extract<47:40>(v10860)
  t800 = extract<39:32>(v10860)
  t801 = extract<31:24>(v10860)
  t802 = extract<23:16>(v10860)
  t803 = extract<15:8>(v10860)
  t804 = extract<63:56>(v11231)
  t805 = extract<55:48>(v11231)
  t806 = extract<47:40>(v11231)
  t807 = extract<39:32>(v11231)
  t808 = extract<31:24>(v11231)
  t809 = extract<23:16>(v11231)
  t810 = extract<15:8>(v11231)
  t811 = extract<31:0>((v11417 + v11425))
  t812 = (v11438 & 0x1fffff)
  t813 = (0x1fb669 - v11441)
  t814 = (extract<31:0>(v11469) + extract<31:0>(v11491))
  t815 = (0xbff + v11493)
  t816 = (v11502 & 0x1fffff)
  t817 = (0xbff - v11529)
  t818 = (v11493 & 0x1fffff)
  t819 = extract<31:0>(v11595)
  t820 = (v11597 & extract<31:0>(v11491))
  t821 = (v11600 | extract<31:0>(v11579))
  t822 = (v11608 + extract<31:0>(v11557))
  t823 = (v11616 & 0x1fffff)
  t824 = extract<31:0>(v11675)
  t825 = -(v11637)
  t826 = extract<63:56>(v11700)
  t827 = extract<55:48>(v11700)
  t828 = extract<47:40>(v11700)
  t829 = extract<39:32>(v11700)
  t830 = extract<31:24>(v11700)
  t831 = extract<23:16>(v11700)
  t832 = extract<15:8>(v11700)
  t833 = extract<63:56>(v11713)
  t834 = extract<55:48>(v11713)
  t835 = extract<47:40>(v11713)
  t836 = extract<39:32>(v11713)
  t837 = extract<31:24>(v11713)
  t838 = extract<23:16>(v11713)
  t839 = extract<15:8>(v11713)
  t840 = extract<63:56>(v11726)
  t841 = extract<55:48>(v11726)
  t842 = extract<47:40>(v11726)
  t843 = extract<39:32>(v11726)
  t844 = extract<31:24>(v11726)
  t845 = extract<23:16>(v11726)
  t846 = extract<15:8>(v11726)
  t847 = extract<63:56>(v11039)
  t848 = extract<55:48>(v11039)
  t849 = extract<47:40>(v11039)
  t850 = extract<39:32>(v11039)
  t851 = extract<31:24>(v11039)
  t852 = extract<23:16>(v11039)
  t853 = extract<15:8>(v11039)
  t854 = extract<63:56>(v11061)
  t855 = extract<55:48>(v11061)
  t856 = extract<47:40>(v11061)
  t857 = extract<39:32>(v11061)
  t858 = extract<31:24>(v11061)
  t859 = extract<23:16>(v11061)
  t860 = extract<15:8>(v11061)
  t861 = extract<63:56>(v11761)
  t862 = extract<55:48>(v11761)
  t863 = extract<47:40>(v11761)
  t864 = extract<39:32>(v11761)
  t865 = extract<31:24>(v11761)
  t866 = extract<23:16>(v11761)
  t867 = extract<15:8>(v11761)
  t868 = (((((v11845 == 1) ? 0x1 : 0x0) & ((((~(v11573) & ~(v11577)) == 1) ? 0x1 : 0x0) | (((v11593 == 1) ? 0x1 : 0x0) & (((~(v11485) & ~(v11489)) == 1) ? 0x1 : 0x0)))) | (((~(v11692) & ~(v11696)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v11675))
  t869 = zext<?>(v11870)
  t870 = extract<63:56>(v12221)
  t871 = extract<55:48>(v12221)
  t872 = extract<47:40>(v12221)
  t873 = extract<39:32>(v12221)
  t874 = extract<31:24>(v12221)
  t875 = extract<23:16>(v12221)
  t876 = extract<15:8>(v12221)
  t877 = extract<63:56>(v12468)
  t878 = extract<55:48>(v12468)
  t879 = extract<47:40>(v12468)
  t880 = extract<39:32>(v12468)
  t881 = extract<31:24>(v12468)
  t882 = extract<23:16>(v12468)
  t883 = extract<15:8>(v12468)
  t884 = extract<63:56>(v12472)
  t885 = extract<55:48>(v12472)
  t886 = extract<47:40>(v12472)
  t887 = extract<39:32>(v12472)
  t888 = extract<31:24>(v12472)
  t889 = extract<23:16>(v12472)
  t890 = extract<15:8>(v12472)
  t891 = extract<63:56>(v12488)
  t892 = extract<55:48>(v12488)
  t893 = extract<47:40>(v12488)
  t894 = extract<39:32>(v12488)
  t895 = extract<31:24>(v12488)
  t896 = extract<23:16>(v12488)
  t897 = extract<15:8>(v12488)
  t898 = extract<63:56>(v12446)
  t899 = extract<55:48>(v12446)
  t900 = extract<47:40>(v12446)
  t901 = extract<39:32>(v12446)
  t902 = extract<31:24>(v12446)
  t903 = extract<23:16>(v12446)
  t904 = extract<15:8>(v12446)
  t905 = extract<63:56>(v12480)
  t906 = extract<55:48>(v12480)
  t907 = extract<47:40>(v12480)
  t908 = extract<39:32>(v12480)
  t909 = extract<31:24>(v12480)
  t910 = extract<23:16>(v12480)
  t911 = extract<15:8>(v12480)
  t912 = extract<63:56>(v12594)
  t913 = extract<55:48>(v12594)
  t914 = extract<47:40>(v12594)
  t915 = extract<39:32>(v12594)
  t916 = extract<31:24>(v12594)
  t917 = extract<23:16>(v12594)
  t918 = extract<15:8>(v12594)
  t919 = extract<63:56>(v12592)
  t920 = extract<55:48>(v12592)
  t921 = extract<47:40>(v12592)
  t922 = extract<39:32>(v12592)
  t923 = extract<31:24>(v12592)
  t924 = extract<23:16>(v12592)
  t925 = extract<15:8>(v12592)
  t926 = (v12874 & v12859)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180110399: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d85375: mov rbp, rsp
    rbp = v2770;

    // 0x180d8537f: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x180d85387: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180d853d3: mov rsi, r15
    rsi = v2792;

    // 0x180d853d6: xor rsi, rdx
    rsi = v2854;

    // 0x180d853dd: mov rax, rsi
    rax = v2865;

    // 0x180d853e6: mov r11, rdi
    r11 = v2794;

    // 0x180d853ee: mov rdi, rsi
    rdi = v2865;

    // 0x180d853fb: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180d8540a: mov r9, rdi
    r9 = v2925;

    // 0x180d85417: mov rdi, r15
    rdi = v2792;

    // 0x180d8541a: xor rdi, rdx
    rdi = v2931;

    // 0x180d85421: mov rax, rdi
    rax = v2942;

    // 0x180d85428: mov rsi, rdi
    rsi = v2942;

    // 0x180d8543f: mov rax, r13
    rax = v2966;

    // 0x180d8546c: imul rax, r14
    rax = v3041;

    // 0x180d85488: mov rdx, r11
    rdx = v2880;

    // 0x180d85499: mov r10, r9
    r10 = v2929;

    // 0x180d854c4: mov r8, r15
    r8 = v2792;

    // 0x180d854c7: xor r8, rsi
    r8 = v3161;

    // 0x180d854ce: mov rax, r8
    rax = v3172;

    // 0x180d854d5: mov r9, r8
    r9 = v3172;

    // 0x180d85519: mov r8, r15
    r8 = v2792;

    // 0x180d8551c: xor r8, rsi
    r8 = v3270;

    // 0x180d85523: mov rax, r8
    rax = v3281;

    // 0x180d8552a: mov r9, r8
    r9 = v3281;

    // 0x180d85534: shr r9, cl
    r9 = v3298;

    // 0x180d8557b: mov r10, r15
    r10 = v2792;

    // 0x180d8557e: xor r10, r9
    r10 = v3387;

    // 0x180d85585: mov rax, r10
    rax = v3398;

    // 0x180d8558c: mov r8, r10
    r8 = v3398;

    // 0x180d855aa: mov r10, r15
    r10 = v2792;

    // 0x180d855ad: xor r10, r9
    r10 = v3442;

    // 0x180d855b4: mov rax, r10
    rax = v3453;

    // 0x180d855bb: mov rsi, r10
    rsi = v3453;

    // 0x180d85604: mov r9, r15
    r9 = v2792;

    // 0x180d85607: xor r9, r8
    r9 = v3561;

    // 0x180d8560e: mov rax, r9
    rax = v3572;

    // 0x180d85615: mov r10, r9
    r10 = v3572;

    // 0x180d85658: mov r9, r15
    r9 = v2792;

    // 0x180d8565b: xor r9, r8
    r9 = v3664;

    // 0x180d85662: mov rax, r9
    rax = v3675;

    // 0x180d85669: mov r10, r9
    r10 = v3675;

    // 0x180d8569f: mov r9, r15
    r9 = v2792;

    // 0x180d856a2: xor r9, r8
    r9 = v3752;

    // 0x180d856a9: mov rax, r9
    rax = v3763;

    // 0x180d856b6: mov rsi, r9
    rsi = v3763;

    // 0x180d856d0: mov rbx, r15
    rbx = v2792;

    // 0x180d856d3: xor rbx, r10
    rbx = v3818;

    // 0x180d856da: mov rax, rbx
    rax = v3829;

    // 0x180d856e1: mov r9, rbx
    r9 = v3829;

    // 0x180d85706: mov r10, r15
    r10 = v2792;

    // 0x180d85709: xor r10, r8
    r10 = v3884;

    // 0x180d85710: mov rax, r10
    rax = v3895;

    // 0x180d85717: mov rbx, r10
    rbx = v3895;

    // 0x180d85762: mov r9, r15
    r9 = v2792;

    // 0x180d85765: xor r9, r8
    r9 = v3988;

    // 0x180d8576c: mov rax, r9
    rax = v3999;

    // 0x180d85773: mov r10, r9
    r10 = v3999;

    // 0x180d8579a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d857a5: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d857b1: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d857bd: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d857c9: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d857d8: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180d857e7: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180d857f6: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180d85805: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180d85823: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d8585f: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180d8588d: mov rax, qword ptr [rbp - 0x30]
    rax = v3085;

    // 0x180d85891: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3060;

    // 0x180d858a5: mov rdi, rcx
    rdi = v4296;

    // 0x180d858c5: mov rax, qword ptr [rbp - 0x18]
    rax = v3104;

    // 0x180d858e9: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3510;

    // 0x180d858f0: or rcx, rax
    rcx = v4399;

    // 0x180d858f6: or rcx, rdi
    rcx = v4408;

    // 0x180d85903: mov rax, rcx
    rax = v4415;

    // 0x180d85906: mul rdx
    rax = v4422;

    // 0x180d85909: mov rbx, rax
    rbx = v4426;

    // 0x180d8590c: mov r9, rdx
    r9 = v4427;

    // 0x180d85919: imul rax, rcx
    rax = v4435;

    // 0x180d8591d: add r9, rax
    r9 = v4437;

    // 0x180d8592a: imul rdi, rcx
    rdi = v4449;

    // 0x180d85938: mov rax, rcx
    rax = v4415;

    // 0x180d8593b: mul rdx
    rax = v4455;

    // 0x180d8593e: add rdx, rdi
    rdx = v4451;

    // 0x180d859bc: mov rdi, r15
    rdi = v2792;

    // 0x180d859c5: mov r8, rdi
    r8 = v4617;

    // 0x180d859dd: mov rcx, r8
    rcx = v4670;

    // 0x180d859e4: or rcx, rdx
    rcx = v4608;

    // 0x180d859e7: mov rdx, r15
    rdx = v2792;

    // 0x180d859ee: mov rsi, rdx
    rsi = v4696;

    // 0x180d85a16: or rcx, rdx
    rcx = v4756;

    // 0x180d85a23: mov rdx, rsi
    rdx = v4777;

    // 0x180d85a26: mov r9, rsi
    r9 = v4777;

    // 0x180d85a3e: add rdx, rcx
    rdx = v4793;

    // 0x180d85a41: mov r8, r15
    r8 = v2792;

    // 0x180d85a44: mov rcx, r15
    rcx = v2792;

    // 0x180d85a47: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4249;

    // 0x180d85a4e: sub rcx, rsi
    rcx = t1;

    // 0x180d85a51: imul rcx, r11
    rcx = v4830;

    // 0x180d85a55: add rcx, rsi
    rcx = t2;

    // 0x180d85a58: imul rdx, r14
    rdx = v4816;

    // 0x180d85a5c: mov rsi, r15
    rsi = v2792;

    // 0x180d85a68: imul rsi, r11
    rsi = v4864;

    // 0x180d85a6c: mov r15, r11
    r15 = v3385;

    // 0x180d85a7d: mov r11, qword ptr [rbp - 0x18]
    r11 = v3104;

    // 0x180d85a84: mov rcx, r9
    rcx = v4781;

    // 0x180d85a87: sub rcx, r8
    rcx = v4908;

    // 0x180d85aa2: mov r10, qword ptr [rbp - 0x90]
    r10 = v2916;

    // 0x180d85aac: add rcx, rsi
    rcx = v4945;

    // 0x180d85aaf: add rcx, r8
    rcx = v4953;

    // 0x180d85ab2: imul rcx, r14
    rcx = v4961;

    // 0x180d85ab6: mov r13, r14
    r13 = v2852;

    // 0x180d85acb: mov r9, r8
    r9 = v4824;

    // 0x180d85ace: mov rbx, r8
    rbx = v4824;

    // 0x180d85af3: mov rdx, r9
    rdx = v5055;

    // 0x180d85afa: or rdx, rax
    rdx = v4993;

    // 0x180d85afd: mov rax, rbx
    rax = v5002;

    // 0x180d85b00: mov r14, rbx
    r14 = v5002;

    // 0x180d85b0b: mov rbx, rax
    rbx = v5094;

    // 0x180d85b3a: add rdx, rax
    rdx = v5146;

    // 0x180d85b4d: mov rbx, rax
    rbx = v5187;

    // 0x180d85b85: imul rdi, r13
    rdi = v5236;

    // 0x180d85b89: mov rsi, r14
    rsi = v5081;

    // 0x180d85b8f: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4093;

    // 0x180d85bc0: imul r8, r15
    r8 = v5289;

    // 0x180d85bca: imul rdx, r15
    rdx = v5346;

    // 0x180d85bda: mov rax, qword ptr [rbp - 0x88]
    rax = v4145;

    // 0x180d85be1: mov edx, eax
    rdx = t3;

    // 0x180d85be3: and edx, ecx
    rdx = t4;

    // 0x180d85beb: lea edx, [rax + 0x30]
    rdx = t5;

    // 0x180d85bee: and edx, ecx
    rdx = t6;

    // 0x180d85bf0: mov rsi, rax
    rsi = v5379;

    // 0x180d85bf3: mov rdi, rax
    rdi = v5379;

    // 0x180d85bf6: shr rsi, 0x15
    rsi = t7;

    // 0x180d85bfa: mov eax, esi
    rax = t8;

    // 0x180d85c03: and eax, ecx
    rax = t9;

    // 0x180d85c15: setb cl
    rcx = t10;

    // 0x180d85c18: add esi, ecx
    rsi = t11;

    // 0x180d85c1a: mov rax, rsi
    rax = v5470;

    // 0x180d85c1d: shl rax, 0x15
    rax = t12;

    // 0x180d85c21: or rax, rdx
    rax = t13;

    // 0x180d85c24: mov r9, rdi
    r9 = v5412;

    // 0x180d85c27: mov r8, rdi
    r8 = v5412;

    // 0x180d85c2a: shr r9, 0x2a
    r9 = t14;

    // 0x180d85c2e: mov edx, r9d
    rdx = t15;

    // 0x180d85c38: and edx, ebx
    rdx = t16;

    // 0x180d85c48: sete dl
    rdx = t17;

    // 0x180d85c4b: and edx, ecx
    rdx = t18;

    // 0x180d85c4d: add edx, r9d
    rdx = t19;

    // 0x180d85c50: mov edi, edx
    rdi = t19;

    // 0x180d85c52: or edi, esi
    rdi = t20;

    // 0x180d85c54: shl rdx, 0x2a
    rdx = t21;

    // 0x180d85c62: and rax, rsi
    rax = t22;

    // 0x180d85c65: or rax, rdx
    rax = t23;

    // 0x180d85c68: mov rsi, r8
    rsi = v5496;

    // 0x180d85c6b: shr rsi, 0x3f
    rsi = t24;

    // 0x180d85c7c: sete dl
    rdx = t25;

    // 0x180d85c7f: and cl, dl
    rcx = t26;

    // 0x180d85c81: xor cl, sil
    rcx = t27;

    // 0x180d85c84: movzx ecx, cl
    rcx = t28;

    // 0x180d85c87: shl rcx, 0x3f
    rcx = t29;

    // 0x180d85c8b: btr rax, 0x3f
    rax = t30;

    // 0x180d85c90: or rax, rcx
    rax = t31;

    // 0x180d85c9a: sub rcx, rax
    rcx = t32;

    // 0x180d85c9d: imul rcx, r13
    rcx = v5666;

    // 0x180d85cbd: mov rcx, rax
    rcx = v5682;

    // 0x180d85ce2: imul r15, qword ptr [rbp - 0xa0]
    r15 = t33;

    // 0x180d85cea: mov ecx, r15d
    rcx = t34;

    // 0x180d85cf2: and ecx, esi
    rcx = t35;

    // 0x180d85cf4: mov edx, r15d
    rdx = t36;

    // 0x180d85cf7: sub edx, r11d
    rdx = t37;

    // 0x180d85cff: and edx, esi
    rdx = t38;

    // 0x180d85d01: mov r8, r15
    r8 = v5745;

    // 0x180d85d0b: shr r8, 0x15
    r8 = t39;

    // 0x180d85d0f: mov ebx, r8d
    rbx = t40;

    // 0x180d85d19: and ebx, esi
    rbx = t41;

    // 0x180d85d1b: mov rax, r11
    rax = v5678;

    // 0x180d85d27: seta r12b
    r12 = t42;

    // 0x180d85d3b: mov edi, r12d
    rdi = t43;

    // 0x180d85d3e: sub edi, eax
    rdi = t44;

    // 0x180d85d40: lea esi, [rdi + r8]
    rsi = t45;

    // 0x180d85d44: mov ecx, esi
    rcx = t45;

    // 0x180d85d46: shl rsi, 0x15
    rsi = t46;

    // 0x180d85d4a: or rsi, rdx
    rsi = t47;

    // 0x180d85d54: and ecx, edx
    rcx = t48;

    // 0x180d85d56: shr r15, 0x2a
    r15 = t49;

    // 0x180d85d5a: mov r13d, r15d
    r13 = t50;

    // 0x180d85d64: and r13d, edx
    r13 = t51;

    // 0x180d85d67: mov r9, r11
    r9 = v5678;

    // 0x180d85d8c: seta r8b
    r8 = t52;

    // 0x180d85d98: sete bl
    rbx = t53;

    // 0x180d85d9e: mov ecx, ebx
    rcx = t54;

    // 0x180d85da0: and ecx, r12d
    rcx = t55;

    // 0x180d85da3: or ecx, r8d
    rcx = t56;

    // 0x180d85da6: sub ecx, eax
    rcx = t57;

    // 0x180d85da8: lea edi, [rcx + r15]
    rdi = t58;

    // 0x180d85dac: mov r9d, edi
    r9 = t58;

    // 0x180d85daf: shl rdi, 0x2a
    rdi = t59;

    // 0x180d85dbd: and rsi, r15
    rsi = t60;

    // 0x180d85dc0: or rsi, rdi
    rsi = t61;

    // 0x180d85dc7: mov r15, qword ptr [rbp - 0x140]
    r15 = v5745;

    // 0x180d85dce: mov rdi, r15
    rdi = v6116;

    // 0x180d85dd1: shr rdi, 0x3f
    rdi = t62;

    // 0x180d85ddc: xor edi, r11d
    rdi = t63;

    // 0x180d85dec: and r9d, edx
    r9 = t64;

    // 0x180d85dff: xor dl, dil
    rdx = t65;

    // 0x180d85e05: seta al
    rax = t66;

    // 0x180d85e08: and bl, r12b
    rbx = t67;

    // 0x180d85e0b: or r8b, bl
    r8 = t68;

    // 0x180d85e14: sete cl
    rcx = t69;

    // 0x180d85e17: and cl, r8b
    rcx = t70;

    // 0x180d85e1a: or cl, al
    rcx = t71;

    // 0x180d85e1c: xor cl, dl
    rcx = t72;

    // 0x180d85e1e: movzx eax, cl
    rax = t73;

    // 0x180d85e21: shl rax, 0x3f
    rax = t74;

    // 0x180d85e25: btr rsi, 0x3f
    rsi = t75;

    // 0x180d85e2a: or rsi, rax
    rsi = t76;

    // 0x180d85e37: mov rdx, rsi
    rdx = v6278;

    // 0x180d85e3a: mov rdi, rsi
    rdi = v6278;

    // 0x180d85e3d: xor rdx, rax
    rdx = t77;

    // 0x180d85e40: imul rdx, rax
    rdx = t78;

    // 0x180d85e44: mov r8, rdx
    r8 = v6298;

    // 0x180d85e47: shr r8, 0x3c
    r8 = t79;

    // 0x180d85e4b: mov r10, qword ptr [rbp - 0x18]
    r10 = v3104;

    // 0x180d85e58: mov rsi, rdx
    rsi = v6298;

    // 0x180d85e5d: shr rsi, cl
    rsi = t80;

    // 0x180d85e60: mov ecx, r8d
    rcx = t81;

    // 0x180d85e63: shr rsi, cl
    rsi = t82;

    // 0x180d85e66: xor rsi, rdx
    rsi = t83;

    // 0x180d85e69: mov r11, rsi
    r11 = v6351;

    // 0x180d85e76: mov rsi, rdi
    rsi = v6289;

    // 0x180d85e79: mov r9, rdi
    r9 = v6289;

    // 0x180d85e7c: xor rsi, rdx
    rsi = t84;

    // 0x180d85e7f: imul rsi, rdx
    rsi = t85;

    // 0x180d85e83: mov r8, rsi
    r8 = v6373;

    // 0x180d85e86: shr r8, 0x3c
    r8 = t86;

    // 0x180d85e8a: mov rdi, rsi
    rdi = v6373;

    // 0x180d85e8f: shr rdi, cl
    rdi = t87;

    // 0x180d85e92: mov ecx, r8d
    rcx = t88;

    // 0x180d85e95: shr rdi, cl
    rdi = t89;

    // 0x180d85e98: imul r11, rax
    r11 = t90;

    // 0x180d85e9c: xor rdi, rsi
    rdi = t91;

    // 0x180d85e9f: imul rdi, rdx
    rdi = t92;

    // 0x180d85ea3: xor rdi, r11
    rdi = t93;

    // 0x180d85eb2: xor rdx, rdi
    rdx = t94;

    // 0x180d85eb5: setne al
    rax = t95;

    // 0x180d85ec9: mov rsi, r9
    rsi = v6364;

    // 0x180d85ed3: xor rsi, rax
    rsi = t96;

    // 0x180d85ed6: imul rsi, rax
    rsi = t97;

    // 0x180d85eda: mov r8, rsi
    r8 = v6480;

    // 0x180d85edd: shr r8, 0x3c
    r8 = t98;

    // 0x180d85ee1: mov rdi, rsi
    rdi = v6480;

    // 0x180d85ee9: shr rdi, cl
    rdi = t99;

    // 0x180d85eec: mov ecx, r8d
    rcx = t100;

    // 0x180d85eef: shr rdi, cl
    rdi = t101;

    // 0x180d85ef2: xor rdi, rsi
    rdi = t102;

    // 0x180d85ef5: imul rdi, rax
    rdi = t103;

    // 0x180d85ef9: xor rdi, r11
    rdi = t104;

    // 0x180d85f0f: xor rcx, rdi
    rcx = t105;

    // 0x180d85f12: setne al
    rax = t106;

    // 0x180d85f1e: or rcx, rdx
    rcx = t107;

    // 0x180d85f21: sete al
    rax = t108;

    // 0x180d85f2e: mov rsi, r9
    rsi = v6364;

    // 0x180d85f31: xor rsi, rdx
    rsi = t109;

    // 0x180d85f34: imul rsi, rdx
    rsi = t110;

    // 0x180d85f38: mov r8, rsi
    r8 = v6603;

    // 0x180d85f3b: shr r8, 0x3c
    r8 = t111;

    // 0x180d85f3f: mov rdi, rsi
    rdi = v6603;

    // 0x180d85f44: shr rdi, cl
    rdi = t112;

    // 0x180d85f47: mov ecx, r8d
    rcx = t113;

    // 0x180d85f4a: shr rdi, cl
    rdi = t114;

    // 0x180d85f4d: xor rdi, rsi
    rdi = t115;

    // 0x180d85f50: imul rdi, rdx
    rdi = t116;

    // 0x180d85f54: xor rdi, r11
    rdi = t117;

    // 0x180d85f66: setne dl
    rdx = t118;

    // 0x180d85f75: sete cl
    rcx = t119;

    // 0x180d85f78: and ecx, eax
    rcx = t120;

    // 0x180d85f7a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5724;

    // 0x180d85f81: imul rdx, rcx
    rdx = t121;

    // 0x180d85f85: mov r8, rcx
    r8 = v6690;

    // 0x180d85f88: mov rax, qword ptr [rbp - 0x60]
    rax = v3041;

    // 0x180d85f8c: sub rax, rdx
    rax = t122;

    // 0x180d85f8f: add rdx, qword ptr [rbp - 0x30]
    rdx = t123;

    // 0x180d85f93: mov r14, qword ptr [rbp - 0x70]
    r14 = v4973;

    // 0x180d85f97: imul rax, r14
    rax = v6707;

    // 0x180d85fa8: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t124;

    // 0x180d85fb7: lea rdx, [rcx + r12]
    rdx = t125;

    // 0x180d85fbb: imul rdx, r8
    rdx = t126;

    // 0x180d85fc6: add rcx, r11
    rcx = t127;

    // 0x180d85fc9: sub rcx, rdx
    rcx = t128;

    // 0x180d85fcc: mov rbx, r15
    rbx = v6116;

    // 0x180d85fcf: add rdx, r15
    rdx = t129;

    // 0x180d85fd2: imul rcx, r14
    rcx = v6755;

    // 0x180d85ff3: mov r13, qword ptr [rbp - 0x180]
    r13 = v5682;

    // 0x180d85ffe: imul rdx, r8
    rdx = t130;

    // 0x180d86002: mov r9, qword ptr [rbp - 0x68]
    r9 = v2997;

    // 0x180d86009: sub rcx, rdx
    rcx = t131;

    // 0x180d86013: add rax, rdx
    rax = t132;

    // 0x180d86016: imul rcx, r14
    rcx = v6821;

    // 0x180d8601a: add rax, rcx
    rax = t133;

    // 0x180d86032: lea edx, [rbx + 4]
    rdx = t134;

    // 0x180d8603a: and edx, eax
    rdx = t135;

    // 0x180d86041: setb cl
    rcx = t136;

    // 0x180d86044: mov r10, qword ptr [rbp - 0x178]
    r10 = v5805;

    // 0x180d8604b: lea esi, [rcx + r10]
    rsi = t137;

    // 0x180d8604f: mov rax, rsi
    rax = v6905;

    // 0x180d86052: shl rax, 0x15
    rax = t138;

    // 0x180d86056: or rax, rdx
    rax = t139;

    // 0x180d86061: sete dl
    rdx = t140;

    // 0x180d86064: and edx, ecx
    rdx = t141;

    // 0x180d86066: add edx, dword ptr [rbp - 0xb0]
    rdx = t142;

    // 0x180d8606c: mov edi, edx
    rdi = t142;

    // 0x180d8606e: or edi, esi
    rdi = t143;

    // 0x180d86070: shl rdx, 0x2a
    rdx = t144;

    // 0x180d8607e: and rax, rsi
    rax = t145;

    // 0x180d86081: or rax, rdx
    rax = t146;

    // 0x180d8608a: sete dl
    rdx = t147;

    // 0x180d8608d: and cl, dl
    rcx = t148;

    // 0x180d8608f: xor cl, byte ptr [rbp - 0xa8]
    rcx = t149;

    // 0x180d86095: movzx ecx, cl
    rcx = t150;

    // 0x180d86098: shl rcx, 0x3f
    rcx = t151;

    // 0x180d8609c: btr rax, 0x3f
    rax = t152;

    // 0x180d860a1: or rax, rcx
    rax = t153;

    // 0x180d860a4: mov rcx, r12
    rcx = v6737;

    // 0x180d860a7: sub rcx, rax
    rcx = t154;

    // 0x180d860ae: imul rcx, r8
    rcx = t155;

    // 0x180d860b2: mov rdx, r11
    rdx = v6745;

    // 0x180d860b5: sub rdx, rax
    rdx = t156;

    // 0x180d860b8: add rax, rcx
    rax = t157;

    // 0x180d860bb: sub rdx, rcx
    rdx = t158;

    // 0x180d860be: imul rdx, r14
    rdx = v7076;

    // 0x180d860c6: mov rax, qword ptr [rbp - 0xe0]
    rax = v4924;

    // 0x180d860cd: mov rcx, r13
    rcx = v6803;

    // 0x180d860d6: imul rcx, r8
    rcx = t159;

    // 0x180d860da: sub rax, rcx
    rax = t160;

    // 0x180d860dd: add rcx, qword ptr [rbp - 0x188]
    rcx = t161;

    // 0x180d860e4: imul rax, r14
    rax = v7119;

    // 0x180d860f0: mov r14, qword ptr [rbp - 0x58]
    r14 = v5002;

    // 0x180d8610a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4617;

    // 0x180d86119: or rax, rcx
    rax = v7169;

    // 0x180d86123: mov r9, qword ptr [rbp - 0x78]
    r9 = v4696;

    // 0x180d86142: or rax, rcx
    rax = v7254;

    // 0x180d8614c: mov rsi, r13
    rsi = v7268;

    // 0x180d86152: mov r11, qword ptr [rbp - 0x28]
    r11 = v4770;

    // 0x180d86164: add rax, rsi
    rax = v7261;

    // 0x180d8616e: sub r8, rsi
    r8 = v7288;

    // 0x180d86171: mov rax, qword ptr [rbp - 0x150]
    rax = v2822;

    // 0x180d86182: imul r8, rax
    r8 = v7315;

    // 0x180d86186: mov rax, qword ptr [rbp - 0x18]
    rax = v3104;

    // 0x180d8618e: add ebx, 8
    rbx = t162;

    // 0x180d86196: and ebx, ecx
    rbx = t163;

    // 0x180d8619d: setb sil
    rsi = t164;

    // 0x180d861a1: mov rcx, r10
    rcx = v6902;

    // 0x180d861a4: add ecx, esi
    rcx = t165;

    // 0x180d861a6: mov r10, rcx
    r10 = v7405;

    // 0x180d861a9: shl r10, 0x15
    r10 = t166;

    // 0x180d861ad: or r10, rbx
    r10 = t167;

    // 0x180d861b8: sete bl
    rbx = t168;

    // 0x180d861bb: and ebx, esi
    rbx = t169;

    // 0x180d861bd: add ebx, dword ptr [rbp - 0xb0]
    rbx = t170;

    // 0x180d861c3: mov r15d, ebx
    r15 = t170;

    // 0x180d861c6: or r15d, ecx
    r15 = t171;

    // 0x180d861c9: shl rbx, 0x2a
    rbx = t172;

    // 0x180d861d7: and r10, rcx
    r10 = t173;

    // 0x180d861da: or r10, rbx
    r10 = t174;

    // 0x180d861e4: sete bl
    rbx = t175;

    // 0x180d861e7: and sil, bl
    rsi = t176;

    // 0x180d861ea: xor sil, byte ptr [rbp - 0xa8]
    rsi = t177;

    // 0x180d861f1: movzx esi, sil
    rsi = t178;

    // 0x180d861f5: shl rsi, 0x3f
    rsi = t179;

    // 0x180d861f9: btr r10, 0x3f
    r10 = t180;

    // 0x180d861fe: or r10, rsi
    r10 = t181;

    // 0x180d86201: mov r15, r13
    r15 = v7268;

    // 0x180d86204: sub r15, r10
    r15 = t182;

    // 0x180d86207: imul r15, qword ptr [rbp - 0x40]
    r15 = t183;

    // 0x180d8620c: mov rcx, r14
    rcx = v7152;

    // 0x180d8622b: or rbx, rsi
    rbx = v7559;

    // 0x180d8623b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7296;

    // 0x180d8625a: or rbx, rax
    rbx = v7642;

    // 0x180d8625d: add r15, r10
    r15 = t184;

    // 0x180d86260: mov rax, r13
    rax = v7268;

    // 0x180d86263: mov r14, r13
    r14 = v7268;

    // 0x180d8626d: sub rbx, r15
    rbx = t185;

    // 0x180d86270: add rbx, rax
    rbx = v7680;

    // 0x180d86273: mov r13, qword ptr [rbp - 0x70]
    r13 = v4973;

    // 0x180d86277: imul rbx, r13
    rbx = v7688;

    // 0x180d8627b: mov rdx, rcx
    rdx = v7553;

    // 0x180d86295: mov rax, qword ptr [rbp - 0x10]
    rax = v5004;

    // 0x180d8629d: mov rax, r10
    rax = v7736;

    // 0x180d862a4: or rax, rcx
    rax = v7710;

    // 0x180d862b5: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v5094;

    // 0x180d862d0: sub rax, r15
    rax = t186;

    // 0x180d862d3: add rax, rcx
    rax = v7803;

    // 0x180d862d6: sub rax, rbx
    rax = t187;

    // 0x180d862d9: add rbx, r15
    rbx = t188;

    // 0x180d862e6: mov r9, qword ptr [rbp - 0x18]
    r9 = v3104;

    // 0x180d862ed: mov r10, qword ptr [rbp - 0x60]
    r10 = v7139;

    // 0x180d86301: imul rsi, r13
    rsi = v7858;

    // 0x180d86305: mov rcx, rdx
    rcx = v7702;

    // 0x180d8630e: mov r12, qword ptr [rbp - 0x50]
    r12 = v4884;

    // 0x180d86312: imul rcx, r12
    rcx = v7880;

    // 0x180d8631c: imul rax, r12
    rax = v7819;

    // 0x180d86324: mov r10, qword ptr [rbp - 0x88]
    r10 = v4145;

    // 0x180d8632b: lea eax, [r10 + 0x28]
    rax = t189;

    // 0x180d86334: and eax, esi
    rax = t190;

    // 0x180d8633c: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5414;

    // 0x180d86343: adc edx, 0
    rdx = t191;

    // 0x180d86346: mov ecx, edx
    rcx = t191;

    // 0x180d86348: shl rdx, 0x15
    rdx = t192;

    // 0x180d8634c: or rdx, rax
    rdx = t193;

    // 0x180d8634f: and ecx, esi
    rcx = t194;

    // 0x180d8635c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v5498;

    // 0x180d86363: adc ecx, 0
    rcx = t195;

    // 0x180d86366: mov eax, ecx
    rax = t195;

    // 0x180d86368: shl rcx, 0x2a
    rcx = t196;

    // 0x180d86376: and rdx, rsi
    rdx = t197;

    // 0x180d86379: or rdx, rcx
    rdx = t198;

    // 0x180d8637c: and eax, edi
    rax = t199;

    // 0x180d86384: seta al
    rax = t200;

    // 0x180d86387: xor al, byte ptr [rbp - 0x198]
    rax = t201;

    // 0x180d8638d: movzx eax, al
    rax = t202;

    // 0x180d86390: shl rax, 0x3f
    rax = t203;

    // 0x180d86394: btr rdx, 0x3f
    rdx = t204;

    // 0x180d86399: or rdx, rax
    rdx = t205;

    // 0x180d8639c: mov r15, r14
    r15 = v7666;

    // 0x180d8639f: mov rdi, r14
    rdi = v7666;

    // 0x180d863a2: sub rdi, rdx
    rdi = t206;

    // 0x180d863a5: imul rdi, qword ptr [rbp - 0x40]
    rdi = t207;

    // 0x180d863aa: add rdi, rdx
    rdi = t208;

    // 0x180d863b4: mov rax, r14
    rax = v8099;

    // 0x180d863b7: sub rax, rdi
    rax = t209;

    // 0x180d863ba: imul rax, r13
    rax = v8103;

    // 0x180d863c3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7154;

    // 0x180d863cf: mov rbx, rcx
    rbx = v8119;

    // 0x180d863d2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5004;

    // 0x180d863e1: or rdx, rbx
    rdx = v8134;

    // 0x180d86407: add rdx, rcx
    rdx = v8203;

    // 0x180d8640a: imul rdx, r12
    rdx = v8211;

    // 0x180d86412: mov r11, r9
    r11 = v7837;

    // 0x180d86431: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4617;

    // 0x180d8643e: or rdx, r8
    rdx = v8255;

    // 0x180d86447: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4696;

    // 0x180d86463: or rdx, rcx
    rdx = v8332;

    // 0x180d86466: mov rcx, r15
    rcx = v8075;

    // 0x180d8646c: mov r14, qword ptr [rbp - 0x28]
    r14 = v4770;

    // 0x180d86474: sub rdx, rdi
    rdx = t210;

    // 0x180d86477: add rdx, rcx
    rdx = v8362;

    // 0x180d86487: mov r8, r10
    r8 = v7925;

    // 0x180d8648a: sub r8, rdi
    r8 = t211;

    // 0x180d8648d: add r8, rcx
    r8 = t212;

    // 0x180d86494: imul rdx, r13
    rdx = v8370;

    // 0x180d86498: add rdi, rdx
    rdi = t213;

    // 0x180d8649b: sub r8, rdx
    r8 = t214;

    // 0x180d864a8: add r9, r8
    r9 = t215;

    // 0x180d864ab: imul r9, r12
    r9 = v8429;

    // 0x180d864bb: mov r8, rcx
    r8 = v8405;

    // 0x180d864ce: mov rax, r8
    rax = v8478;

    // 0x180d864d8: mov r10, rcx
    r10 = v8405;

    // 0x180d8650a: or rax, r15
    rax = v8560;

    // 0x180d86528: mov r8, rax
    r8 = v8567;

    // 0x180d8652b: btr r8, 0x3f
    r8 = v8613;

    // 0x180d86530: or r8, rcx
    r8 = v8616;

    // 0x180d8655f: mov rcx, rax
    rcx = v8655;

    // 0x180d86565: imul rcx, r13
    rcx = v8676;

    // 0x180d86569: mov rax, qword ptr [rbp - 0x58]
    rax = v5002;

    // 0x180d8656d: mov r15, rax
    r15 = v8688;

    // 0x180d86579: imul r15, r12
    r15 = v8700;

    // 0x180d8658f: mov rax, qword ptr [rbp - 0x38]
    rax = v4617;

    // 0x180d8659d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8219;

    // 0x180d865ae: or rax, rcx
    rax = v8732;

    // 0x180d865b4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4696;

    // 0x180d865d0: or rax, rcx
    rax = v8809;

    // 0x180d865ec: mov rcx, rsi
    rcx = v8757;

    // 0x180d865f2: sub rcx, rdx
    rcx = v8870;

    // 0x180d865f5: imul rcx, qword ptr [rbp - 0x68]
    rcx = v8878;

    // 0x180d8660f: mov r12, r11
    r12 = v8234;

    // 0x180d8663a: mov rbx, qword ptr [rbp - 0x138]
    rbx = v6364;

    // 0x180d86641: xor rbx, rdx
    rbx = t216;

    // 0x180d86644: imul rbx, rdx
    rbx = t217;

    // 0x180d86648: mov r8, rbx
    r8 = v8981;

    // 0x180d8664b: shr r8, 0x3c
    r8 = t218;

    // 0x180d8664f: mov r10, rbx
    r10 = v8981;

    // 0x180d86659: shr r10, cl
    r10 = t219;

    // 0x180d8665c: mov ecx, r8d
    rcx = t220;

    // 0x180d8665f: shr r10, cl
    r10 = t221;

    // 0x180d86666: xor r10, rbx
    r10 = t222;

    // 0x180d86669: imul r10, rdx
    r10 = t223;

    // 0x180d8666d: xor r10, qword ptr [rbp - 0x190]
    r10 = t224;

    // 0x180d8667e: mov r9, qword ptr [rbp - 0xd8]
    r9 = v6859;

    // 0x180d86685: mov r11, r9
    r11 = v9048;

    // 0x180d8668f: mov r8, r11
    r8 = v9059;

    // 0x180d86696: mov rdx, r11
    rdx = v9059;

    // 0x180d866af: add rdi, r10
    rdi = t225;

    // 0x180d866c3: mov r11, r9
    r11 = v9048;

    // 0x180d866cd: mov r8, r11
    r8 = v9124;

    // 0x180d866d4: mov rsi, r11
    rsi = v9124;

    // 0x180d86704: mov r11, r9
    r11 = v9048;

    // 0x180d8670e: mov r8, r11
    r8 = v9195;

    // 0x180d86715: mov rbx, r11
    rbx = v9195;

    // 0x180d8673b: imul rdi, qword ptr [rbp - 0x40]
    rdi = t226;

    // 0x180d86752: mov r11, r9
    r11 = v9048;

    // 0x180d8675c: mov r8, r11
    r8 = v9286;

    // 0x180d86763: mov rbx, r11
    rbx = v9286;

    // 0x180d86798: mov rcx, r9
    rcx = v9048;

    // 0x180d867a2: mov r8, rcx
    r8 = v9367;

    // 0x180d867a9: mov r9, rcx
    r9 = v9367;

    // 0x180d867ac: mov r11, rcx
    r11 = v9367;

    // 0x180d867cf: mov rcx, r9
    rcx = v9431;

    // 0x180d867d2: sub rcx, rdi
    rcx = t227;

    // 0x180d867df: add rsi, rcx
    rsi = t228;

    // 0x180d867f0: mov r14, qword ptr [rbp - 0x58]
    r14 = v5002;

    // 0x180d867f4: mov r9, r14
    r9 = v9475;

    // 0x180d867f7: xor r9, rdx
    r9 = v9473;

    // 0x180d867fe: mov r8, r9
    r8 = v9486;

    // 0x180d86805: mov rax, r9
    rax = v9486;

    // 0x180d86818: add rsi, rdi
    rsi = v9255;

    // 0x180d8683a: sub rdi, rsi
    rdi = t229;

    // 0x180d8683d: imul rdi, qword ptr [rbp - 0xc8]
    rdi = v9560;

    // 0x180d86845: mov rcx, rax
    rcx = v9540;

    // 0x180d86848: sub rcx, rsi
    rcx = t230;

    // 0x180d8684b: sub rcx, rdi
    rcx = t231;

    // 0x180d86858: add rbx, rcx
    rbx = t232;

    // 0x180d86867: mov r10, qword ptr [rbp - 0x28]
    r10 = v4770;

    // 0x180d8686b: mov rax, qword ptr [rbp - 0x70]
    rax = v4973;

    // 0x180d8688c: mov r9, r14
    r9 = v9475;

    // 0x180d8688f: xor r9, rdx
    r9 = v9658;

    // 0x180d86896: mov r8, r9
    r8 = v9669;

    // 0x180d8689d: mov r15, r9
    r15 = v9669;

    // 0x180d868c2: mov rcx, r15
    rcx = v9713;

    // 0x180d868c5: sub rcx, rsi
    rcx = t233;

    // 0x180d868c8: sub rcx, rdi
    rcx = t234;

    // 0x180d868cb: sub rcx, rbx
    rcx = v9745;

    // 0x180d868d8: add rdx, rcx
    rdx = t235;

    // 0x180d868e6: lea r9, [rdi + rbx]
    r9 = v9568;

    // 0x180d868ea: lea r11, [r9 + rsi]
    r11 = t236;

    // 0x180d868ee: add r11, rdx
    r11 = v9786;

    // 0x180d868fb: xor r14, r15
    r14 = v9796;

    // 0x180d86902: mov r8, r14
    r8 = v9805;

    // 0x180d86909: mov rax, r14
    rax = v9805;

    // 0x180d8690c: mov cl, byte ptr [rbp - 2]
    rcx = t237;

    // 0x180d86922: sub rcx, r11
    rcx = t238;

    // 0x180d8693a: mov r11, rax
    r11 = v9859;

    // 0x180d8693d: sub r11, rsi
    r11 = t239;

    // 0x180d86940: sub r11, rdi
    r11 = t240;

    // 0x180d86943: sub r11, rbx
    r11 = v9887;

    // 0x180d8694a: imul rcx, rax
    rcx = v9840;

    // 0x180d8694e: mov rbx, rax
    rbx = v9903;

    // 0x180d86951: sub r11, rdx
    r11 = v9895;

    // 0x180d86954: sub r11, rcx
    r11 = t241;

    // 0x180d86961: add r8, r11
    r8 = t242;

    // 0x180d86964: add rsi, qword ptr [rbp - 0x158]
    rsi = t243;

    // 0x180d8696b: add rsi, r9
    rsi = t244;

    // 0x180d8696e: add rsi, rdx
    rsi = v9945;

    // 0x180d86971: add rsi, rcx
    rsi = t245;

    // 0x180d8697e: add rax, rsi
    rax = t246;

    // 0x180d86981: mov r10, rax
    r10 = v9971;

    // 0x180d86996: mov rax, qword ptr [rbp - 0x138]
    rax = v6364;

    // 0x180d8699d: mov r9, rax
    r9 = v9987;

    // 0x180d869a0: xor r9, rdx
    r9 = t247;

    // 0x180d869a3: imul r9, rdx
    r9 = t248;

    // 0x180d869a7: mov rdi, r9
    rdi = v9998;

    // 0x180d869aa: shr rdi, 0x3c
    rdi = t249;

    // 0x180d869ae: mov rsi, r9
    rsi = v9998;

    // 0x180d869b4: shr rsi, cl
    rsi = t250;

    // 0x180d869b7: mov ecx, edi
    rcx = t251;

    // 0x180d869b9: shr rsi, cl
    rsi = t252;

    // 0x180d869bc: add r10, r8
    r10 = v9979;

    // 0x180d869c3: xor rsi, r9
    rsi = t253;

    // 0x180d869d0: xor rax, r8
    rax = t254;

    // 0x180d869d3: imul rax, r8
    rax = t255;

    // 0x180d869d7: mov rdi, rax
    rdi = v10067;

    // 0x180d869da: shr rdi, 0x3c
    rdi = t256;

    // 0x180d869de: mov r9, rax
    r9 = v10067;

    // 0x180d869e4: shr r9, cl
    r9 = t257;

    // 0x180d869e7: mov ecx, edi
    rcx = t258;

    // 0x180d869e9: shr r9, cl
    r9 = t259;

    // 0x180d869ec: imul rsi, rdx
    rsi = t260;

    // 0x180d869f0: xor r9, rax
    r9 = t261;

    // 0x180d869f3: imul r9, r8
    r9 = t262;

    // 0x180d869f7: xor r9, rsi
    r9 = t263;

    // 0x180d86a0b: xor rdx, r9
    rdx = t264;

    // 0x180d86a18: add rcx, rdx
    rcx = t265;

    // 0x180d86a1b: mov rax, qword ptr [rbp - 0x18]
    rax = v3104;

    // 0x180d86a24: mov rax, qword ptr [rbp - 0x90]
    rax = v2916;

    // 0x180d86a34: lea r8d, [rcx + rax]
    r8 = t266;

    // 0x180d86a38: and r8d, esi
    r8 = t267;

    // 0x180d86a3b: mov rdx, rax
    rdx = v10166;

    // 0x180d86a4e: mov r11, rcx
    r11 = v10145;

    // 0x180d86a51: shr r11, 0x15
    r11 = t268;

    // 0x180d86a5a: seta sil
    rsi = t269;

    // 0x180d86a5e: add r11d, esi
    r11 = t270;

    // 0x180d86a61: add edx, r11d
    rdx = t271;

    // 0x180d86a64: mov r15d, edx
    r15 = t271;

    // 0x180d86a67: shl rdx, 0x15
    rdx = t272;

    // 0x180d86a6b: or rdx, r8
    rdx = t273;

    // 0x180d86a6e: and r15d, r9d
    r15 = t274;

    // 0x180d86a71: mov r14, rax
    r14 = v10166;

    // 0x180d86a7e: mov r12, rcx
    r12 = v10145;

    // 0x180d86a81: shr r12, 0x2a
    r12 = t275;

    // 0x180d86a8a: seta dil
    rdi = t276;

    // 0x180d86a98: sete r10b
    r10 = t277;

    // 0x180d86a9c: mov r11d, r10d
    r11 = t278;

    // 0x180d86a9f: and r11d, esi
    r11 = t279;

    // 0x180d86aa2: or r11d, edi
    r11 = t280;

    // 0x180d86aa5: add r11d, r12d
    r11 = t281;

    // 0x180d86aa8: add r14d, r11d
    r14 = t282;

    // 0x180d86aab: mov r15d, r14d
    r15 = t282;

    // 0x180d86aae: shl r14, 0x2a
    r14 = t283;

    // 0x180d86abc: and rdx, r12
    rdx = t284;

    // 0x180d86abf: or rdx, r14
    rdx = t285;

    // 0x180d86ac6: shr rcx, 0x3f
    rcx = t286;

    // 0x180d86aca: xor eax, ecx
    rax = t287;

    // 0x180d86acc: and r15d, r9d
    r15 = t288;

    // 0x180d86ad2: seta cl
    rcx = t289;

    // 0x180d86ad5: and r10b, sil
    r10 = t290;

    // 0x180d86ad8: or dil, r10b
    rdi = t291;

    // 0x180d86ae2: sete sil
    rsi = t292;

    // 0x180d86ae6: and sil, dil
    rsi = t293;

    // 0x180d86ae9: or sil, cl
    rsi = t294;

    // 0x180d86aec: xor sil, al
    rsi = t295;

    // 0x180d86aef: movzx ecx, sil
    rcx = t296;

    // 0x180d86af3: shl rcx, 0x3f
    rcx = t297;

    // 0x180d86af7: btr rdx, 0x3f
    rdx = t298;

    // 0x180d86afc: or rdx, rcx
    rdx = t299;

    // 0x180d86b0e: mov rax, qword ptr [rbp - 0x140]
    rax = v5745;

    // 0x180d86b15: add rax, r13
    rax = t300;

    // 0x180d86b18: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6703;

    // 0x180d86b1c: mov r15, qword ptr [rbp - 0x48]
    r15 = v9402;

    // 0x180d86b20: or rdi, r15
    rdi = v10521;

    // 0x180d86b23: imul rdi, rax
    rdi = t301;

    // 0x180d86b27: add r13, qword ptr [rbp - 0xa0]
    r13 = t302;

    // 0x180d86b2e: mov r12, rbx
    r12 = v9909;

    // 0x180d86b31: mov rcx, rbx
    rcx = v9909;

    // 0x180d86b34: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3510;

    // 0x180d86b3e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9613;

    // 0x180d86b42: or rsi, qword ptr [rbp - 0x10]
    rsi = v9640;

    // 0x180d86b46: mov r14, qword ptr [rbp - 0x100]
    r14 = v4296;

    // 0x180d86b4d: or rcx, r14
    rcx = v10550;

    // 0x180d86b50: or rcx, rsi
    rcx = v10568;

    // 0x180d86b53: sub r13, rdi
    r13 = t303;

    // 0x180d86b56: imul r13, rcx
    r13 = v10582;

    // 0x180d86b5a: mov r9, qword ptr [rbp - 0x98]
    r9 = v6563;

    // 0x180d86b61: or rcx, r9
    rcx = t304;

    // 0x180d86b64: mov rax, qword ptr [rbp - 0x1c0]
    rax = v6445;

    // 0x180d86b6b: or rcx, rax
    rcx = t305;

    // 0x180d86b6e: mov r11, qword ptr [rbp - 0x1b8]
    r11 = v6672;

    // 0x180d86b75: or rcx, r11
    rcx = t306;

    // 0x180d86b78: or rcx, r15
    rcx = v10614;

    // 0x180d86b7b: mov r10, qword ptr [rbp - 0x108]
    r10 = v4080;

    // 0x180d86b82: sub r10, rdx
    r10 = t307;

    // 0x180d86b85: imul r10, rcx
    r10 = t308;

    // 0x180d86b89: add r10, rdx
    r10 = t309;

    // 0x180d86b93: or r9, rax
    r9 = t310;

    // 0x180d86b96: or r9, r11
    r9 = t311;

    // 0x180d86b99: mov rax, qword ptr [rbp - 0x1f0]
    rax = v4106;

    // 0x180d86ba0: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v4184;

    // 0x180d86ba7: sub rax, r11
    rax = t312;

    // 0x180d86baa: or r9, r15
    r9 = v10668;

    // 0x180d86bad: mov rcx, r9
    rcx = v10687;

    // 0x180d86bb7: imul rcx, rax
    rcx = t313;

    // 0x180d86bbb: add r11, rcx
    r11 = t314;

    // 0x180d86bbe: mov r10, qword ptr [rbp - 0x110]
    r10 = v4197;

    // 0x180d86bc5: sub r10, r11
    r10 = t315;

    // 0x180d86bc8: imul r10, rbx
    r10 = v10721;

    // 0x180d86bcc: add rcx, r10
    rcx = t316;

    // 0x180d86bcf: sub rax, rcx
    rax = t317;

    // 0x180d86bdc: mov r15, qword ptr [rbp - 0x18]
    r15 = v3104;

    // 0x180d86be3: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4145;

    // 0x180d86bea: sub rdx, r11
    rdx = t318;

    // 0x180d86bed: add rdx, rcx
    rdx = t319;

    // 0x180d86bf0: mov rcx, rax
    rcx = v10741;

    // 0x180d86bf7: sub rdx, r10
    rdx = t320;

    // 0x180d86bfa: sub rdx, rcx
    rdx = v10784;

    // 0x180d86bfd: mov r8, rdx
    r8 = v10792;

    // 0x180d86c0a: add rdx, r8
    rdx = t321;

    // 0x180d86c0d: add r10, r11
    r10 = t322;

    // 0x180d86c10: sub rax, rcx
    rax = v10741;

    // 0x180d86c13: add r10, rcx
    r10 = v10812;

    // 0x180d86c16: imul rdx, r12
    rdx = v10804;

    // 0x180d86c1a: sub rax, rdx
    rax = t323;

    // 0x180d86c1d: add r10, rdx
    r10 = t324;

    // 0x180d86c24: add r10, rax
    r10 = v10848;

    // 0x180d86c2e: mov rax, qword ptr [rbp - 0x200]
    rax = v4119;

    // 0x180d86c35: mov r10, qword ptr [rbp - 0x1f8]
    r10 = v4132;

    // 0x180d86c3c: sub rax, r10
    rax = t325;

    // 0x180d86c3f: imul r9, rax
    r9 = t326;

    // 0x180d86c50: add r10, r9
    r10 = t327;

    // 0x180d86c53: sub rdx, r10
    rdx = t328;

    // 0x180d86c56: mov r11, r10
    r11 = v10904;

    // 0x180d86c63: add r10, rdx
    r10 = t329;

    // 0x180d86c66: imul r10, rbx
    r10 = v10924;

    // 0x180d86c6a: add r9, r10
    r9 = t330;

    // 0x180d86c6d: sub rax, r9
    rax = t331;

    // 0x180d86c81: sub rcx, r11
    rcx = t332;

    // 0x180d86c84: sub rcx, r10
    rcx = t333;

    // 0x180d86c87: sub rcx, rax
    rcx = v10973;

    // 0x180d86c94: add rdx, rcx
    rdx = t334;

    // 0x180d86c97: mov rcx, r14
    rcx = v10566;

    // 0x180d86ca1: or rcx, r12
    rcx = v10544;

    // 0x180d86ca4: imul rdx, rcx
    rdx = v10991;

    // 0x180d86ca8: add r10, r11
    r10 = t335;

    // 0x180d86cab: add r10, rax
    r10 = v11023;

    // 0x180d86cae: add r10, rdx
    r10 = t336;

    // 0x180d86cc0: add rcx, rdi
    rcx = t337;

    // 0x180d86cc3: add r13, rcx
    r13 = t338;

    // 0x180d86cc6: mov rdx, qword ptr [rbp - 0x238]
    rdx = v3341;

    // 0x180d86cd4: mov rdi, qword ptr [rbp - 0x218]
    rdi = v4171;

    // 0x180d86cdb: mov r8, qword ptr [rbp - 0x58]
    r8 = v5002;

    // 0x180d86cdf: sub rdi, r8
    rdi = v11078;

    // 0x180d86ce2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9640;

    // 0x180d86ce6: or rcx, r12
    rcx = v10544;

    // 0x180d86ced: mov rax, rcx
    rax = v11092;

    // 0x180d86cf0: or rax, r14
    rax = v11110;

    // 0x180d86cf3: mov r11, r14
    r11 = v10566;

    // 0x180d86cfb: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2822;

    // 0x180d86d0c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8825;

    // 0x180d86d10: mov r9, qword ptr [rbp - 0xe8]
    r9 = v8853;

    // 0x180d86d17: lea r14, [r9 + rdx]
    r14 = v11141;

    // 0x180d86d26: or rcx, rax
    rcx = v11112;

    // 0x180d86d29: imul rcx, rdi
    rcx = v11082;

    // 0x180d86d2d: mov r9, rcx
    r9 = v11172;

    // 0x180d86d30: mov rcx, qword ptr [rbp - 0x220]
    rcx = v4210;

    // 0x180d86d37: mov rdi, qword ptr [rbp - 0x1d0]
    rdi = v4537;

    // 0x180d86d42: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4516;

    // 0x180d86d50: add rdx, rdi
    rdx = v11182;

    // 0x180d86d53: add rdx, qword ptr [rbp - 0x1e0]
    rdx = v4556;

    // 0x180d86d61: add r9, r8
    r9 = v11176;

    // 0x180d86d6b: mov rdi, qword ptr [rbp - 0x228]
    rdi = v4236;

    // 0x180d86d80: mov rdx, qword ptr [rbp - 0x230]
    rdx = v4223;

    // 0x180d86d9a: mov rdi, rdx
    rdi = v11282;

    // 0x180d86da3: or rax, rsi
    rax = v11125;

    // 0x180d86da6: or rax, qword ptr [rbp - 0x208]
    rax = v4381;

    // 0x180d86dad: or rax, qword ptr [rbp - 0x210]
    rax = v4352;

    // 0x180d86db4: or rax, r11
    rax = v11315;

    // 0x180d86dbb: mul rcx
    rax = v11274;

    // 0x180d86dbe: mov r12, rdx
    r12 = v11334;

    // 0x180d86dc1: add r12, rdi
    r12 = v11329;

    // 0x180d86dc4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8932;

    // 0x180d86dd7: mov rax, qword ptr [rbp - 0xa8]
    rax = v8951;

    // 0x180d86dea: mov rax, qword ptr [rbp - 0x80]
    rax = v8886;

    // 0x180d86dfe: xor rax, qword ptr [rbp - 0xb8]
    rax = t339;

    // 0x180d86e0f: add rdi, rax
    rdi = t340;

    // 0x180d86e12: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4093;

    // 0x180d86e23: lea esi, [rdi + r15]
    rsi = t341;

    // 0x180d86e27: and esi, edx
    rsi = t342;

    // 0x180d86e29: mov rbx, r15
    rbx = v11425;

    // 0x180d86e36: mov rcx, rdi
    rcx = v11417;

    // 0x180d86e39: shr rcx, 0x15
    rcx = t343;

    // 0x180d86e42: seta r11b
    r11 = t344;

    // 0x180d86e46: add ecx, r11d
    rcx = t345;

    // 0x180d86e49: add ebx, ecx
    rbx = t346;

    // 0x180d86e4b: mov edx, ebx
    rdx = t346;

    // 0x180d86e4d: shl rbx, 0x15
    rbx = t347;

    // 0x180d86e51: or rbx, rsi
    rbx = t348;

    // 0x180d86e59: and edx, esi
    rdx = t349;

    // 0x180d86e5b: mov rax, r15
    rax = v11425;

    // 0x180d86e68: mov r14, rdi
    r14 = v11417;

    // 0x180d86e6b: shr r14, 0x2a
    r14 = t350;

    // 0x180d86e74: seta sil
    rsi = t351;

    // 0x180d86e80: sete dl
    rdx = t352;

    // 0x180d86e83: mov ecx, edx
    rcx = t353;

    // 0x180d86e85: and ecx, r11d
    rcx = t354;

    // 0x180d86e88: or ecx, esi
    rcx = t355;

    // 0x180d86e8a: add ecx, r14d
    rcx = t356;

    // 0x180d86e8d: add eax, ecx
    rax = t356;

    // 0x180d86e8f: mov r8d, eax
    r8 = t356;

    // 0x180d86e98: and r8d, r14d
    r8 = t357;

    // 0x180d86ea5: and rbx, r14
    rbx = t358;

    // 0x180d86ea8: shl rax, 0x2a
    rax = t359;

    // 0x180d86eac: or rbx, rax
    rbx = t360;

    // 0x180d86eb3: shr rdi, 0x3f
    rdi = t361;

    // 0x180d86eb7: xor r15d, edi
    r15 = t362;

    // 0x180d86ebd: mov r8, qword ptr [rbp - 0x148]
    r8 = v2673;

    // 0x180d86ec4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10032;

    // 0x180d86ecb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10642;

    // 0x180d86ed6: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10860;

    // 0x180d86eef: mov rdi, qword ptr [rbp - 0x90]
    rdi = v11231;

    // 0x180d86efd: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v11212;

    // 0x180d86f0b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11188;

    // 0x180d86f16: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11352;

    // 0x180d86f24: seta dil
    rdi = t363;

    // 0x180d86f2f: and dl, r11b
    rdx = t364;

    // 0x180d86f32: or sil, dl
    rsi = t365;

    // 0x180d86f3b: sete cl
    rcx = t366;

    // 0x180d86f3e: and cl, sil
    rcx = t367;

    // 0x180d86f41: or cl, dil
    rcx = t368;

    // 0x180d86f44: xor cl, r15b
    rcx = t369;

    // 0x180d86f47: movzx eax, cl
    rax = t370;

    // 0x180d86f4a: shl rax, 0x3f
    rax = t371;

    // 0x180d86f4e: btr rbx, 0x3f
    rbx = t372;

    // 0x180d86f53: or rbx, rax
    rbx = t373;

    // 0x180d86f65: sub rcx, rbx
    rcx = t374;

    // 0x180d86f68: imul rcx, qword ptr [rbp - 0x98]
    rcx = t375;

    // 0x180d86f70: mov rax, qword ptr [rbp - 0xb0]
    rax = v8655;

    // 0x180d86f77: sub rax, rbx
    rax = t376;

    // 0x180d86f7a: lea r12, [rcx + rbx]
    r12 = t377;

    // 0x180d86f7e: sub rax, rcx
    rax = t378;

    // 0x180d86f8f: mov r9, qword ptr [rbp - 0x48]
    r9 = v9402;

    // 0x180d86f97: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9540;

    // 0x180d86f9e: sub rsi, rdx
    rsi = v11945;

    // 0x180d86fae: mov r15, qword ptr [rbp - 0x28]
    r15 = v9613;

    // 0x180d86fb6: add rcx, rdx
    rcx = v11941;

    // 0x180d86fb9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9713;

    // 0x180d86fbd: sub rdx, rcx
    rdx = v11979;

    // 0x180d86fcd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9640;

    // 0x180d86fd5: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v9859;

    // 0x180d86fdc: sub rdx, rcx
    rdx = v12005;

    // 0x180d86fdf: sub rdx, rsi
    rdx = v12007;

    // 0x180d86ff9: mov r13, qword ptr [rbp - 0x40]
    r13 = v6703;

    // 0x180d86ffd: imul rdx, r13
    rdx = t379;

    // 0x180d8700b: add r8, rdx
    r8 = t380;

    // 0x180d87012: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3510;

    // 0x180d87019: imul rax, r10
    rax = v11921;

    // 0x180d8701d: sub rdx, r8
    rdx = v12037;

    // 0x180d8702a: add r9, rdx
    r9 = t381;

    // 0x180d8702d: imul r9, r10
    r9 = v12071;

    // 0x180d87031: sub rdx, r9
    rdx = t382;

    // 0x180d8703e: add r10, rdx
    r10 = t383;

    // 0x180d87045: sub rdx, r10
    rdx = v12083;

    // 0x180d87052: add r11, rdx
    r11 = t384;

    // 0x180d87059: sub rdx, r11
    rdx = v12105;

    // 0x180d87066: add rbx, rdx
    rbx = t385;

    // 0x180d87069: imul rbx, qword ptr [rbp - 0xf0]
    rbx = v12137;

    // 0x180d87071: sub rdx, rbx
    rdx = t386;

    // 0x180d8707e: add r14, rdx
    r14 = t387;

    // 0x180d87081: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4296;

    // 0x180d87090: or rdx, r15
    rdx = v11965;

    // 0x180d87093: or rdx, qword ptr [rbp - 0x18]
    rdx = v11092;

    // 0x180d87097: mov r15, qword ptr [rbp - 0x58]
    r15 = v5002;

    // 0x180d8709b: sub r15, r12
    r15 = t388;

    // 0x180d8709e: add r12, rax
    r12 = t389;

    // 0x180d870a1: sub r15, rax
    r15 = t390;

    // 0x180d870a4: imul r15, rdx
    r15 = v12209;

    // 0x180d870a8: add r15, r12
    r15 = t391;

    // 0x180d870ab: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x180d870ba: mov rdx, qword ptr [rbp - 0x268]
    rdx = v4262;

    // 0x180d870c1: mov r15, qword ptr [rbp - 0x248]
    r15 = v4495;

    // 0x180d870cc: mov rax, qword ptr [rbp - 0x240]
    rax = v4474;

    // 0x180d870d6: add rdx, r15
    rdx = v12246;

    // 0x180d870d9: add rdx, qword ptr [rbp - 0x250]
    rdx = v4571;

    // 0x180d870f0: add rcx, qword ptr [rbp - 0x158]
    rcx = v4067;

    // 0x180d870f7: add rcx, rsi
    rcx = v12295;

    // 0x180d87107: add rax, rdi
    rax = v12313;

    // 0x180d8711c: imul rax, r13
    rax = t392;

    // 0x180d87120: add rax, qword ptr [rbp - 0xd0]
    rax = t393;

    // 0x180d87127: add rax, r8
    rax = v12346;

    // 0x180d8712a: add rax, r9
    rax = t394;

    // 0x180d8712d: add rax, r10
    rax = v12362;

    // 0x180d87130: add rax, r11
    rax = v12370;

    // 0x180d87133: add rax, rbx
    rax = t395;

    // 0x180d87136: add rax, r14
    rax = v12386;

    // 0x180d87139: add rax, qword ptr [rbp - 0x50]
    rax = t396;

    // 0x180d87147: add rcx, rax
    rcx = t397;

    // 0x180d87151: pop rbp
    rbp = v2057;

    // 0x1803da004: mov rsp, r12
    rsp = v12229;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11713;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11726;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11039;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11061;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11761;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12221;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1800e5fd9: mov rdi, rdx
    rdi = v12462;

    // 0x1800e5fdc: mov rsi, rcx
    rsi = v12460;

    // 0x1800e5fe9: imul rdx, rax
    rdx = t398;

    // 0x1800e5fed: mov r14, rdx
    r14 = v12598;

    // 0x1800e5ff0: shr r14, 0x20
    r14 = t399;

    // 0x1800e5ff4: mov rcx, rdx
    rcx = v12598;

    // 0x1800e5ff7: shr rcx, 0x3c
    rcx = t400;

    // 0x1800e5ffb: shr r14, cl
    r14 = t401;

    // 0x1800e5ffe: xor r14, rdx
    r14 = t402;

    // 0x1800e6001: imul r14, rax
    r14 = t403;

    // 0x1800e6005: xor r14, rdi
    r14 = t404;

    // 0x1800e6019: imul rax, r14
    rax = t405;

    // 0x1800e6024: neg rax
    rax = t406;

    // 0x1800e6035: imul rax, r14
    rax = t407;

    // 0x1800e6040: neg rax
    rax = t408;

    // 0x1800e6043: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x1800e6051: imul rax, r14
    rax = t409;

    // 0x1800e605c: neg rax
    rax = t410;

    // 0x1800e606d: imul rax, r14
    rax = t411;

    // 0x1800e607b: xor r8, rdi
    r8 = t412;

    // 0x1800e607e: xor r8, rax
    r8 = t413;

    // 0x1800e608b: imul rax, r14
    rax = t414;

    // 0x1800e6096: sub r9, rax
    r9 = t415;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fef90;

    // 0x18000fb79: mov r11, rdx
    r11 = v12708;

    // 0x18000fb7c: mov r9, rcx
    r9 = v12672;

    // 0x18000fb89: mov rdx, r8
    rdx = v12725;

    // 0x18000fb8c: imul rdx, rax
    rdx = t416;

    // 0x18000fb90: mov r10, rdx
    r10 = v12804;

    // 0x18000fb93: shr r10, 0x20
    r10 = t417;

    // 0x18000fb97: mov rcx, rdx
    rcx = v12804;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t418;

    // 0x18000fb9e: shr r10, cl
    r10 = t419;

    // 0x18000fba1: xor r10, rdx
    r10 = t420;

    // 0x18000fba4: imul r10, rax
    r10 = t421;

    // 0x18000fba8: xor r10, r8
    r10 = t422;

    // 0x18000fbb5: imul rax, r10
    rax = t423;

    // 0x18000fbc3: xor rcx, rax
    rcx = t424;

    // 0x18000fbd0: imul rax, r10
    rax = t425;

    // 0x18000fbde: xor r8, rax
    r8 = t426;

    // 0x18000fbeb: imul rax, r10
    rax = t427;

    // 0x18000fbf9: xor rsi, rax
    rsi = t428;

    // 0x18000fbfc: mov r10, rcx
    r10 = v12859;

    // 0x18000fc04: mov rax, r10
    rax = v12896;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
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
    *(uint8_t*)0x7fff001fee7f = t436;
    *(uint8_t*)0x7fff001fee7e = t437;
    *(uint8_t*)0x7fff001fee7d = t438;
    *(uint8_t*)0x7fff001fee7c = t439;
    *(uint8_t*)0x7fff001fee7b = t440;
    *(uint8_t*)0x7fff001fee7a = t441;
    *(uint8_t*)0x7fff001fee79 = t442;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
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
    *(uint8_t*)0x7fff001feebf = t450;
    *(uint8_t*)0x7fff001feebe = t451;
    *(uint8_t*)0x7fff001feebd = t452;
    *(uint8_t*)0x7fff001feebc = t453;
    *(uint8_t*)0x7fff001feebb = t454;
    *(uint8_t*)0x7fff001feeba = t455;
    *(uint8_t*)0x7fff001feeb9 = t456;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t457;
    *(uint8_t*)0x7fff001feec6 = t458;
    *(uint8_t*)0x7fff001feec5 = t459;
    *(uint8_t*)0x7fff001feec4 = t460;
    *(uint8_t*)0x7fff001feec3 = t461;
    *(uint8_t*)0x7fff001feec2 = t462;
    *(uint8_t*)0x7fff001feec1 = t463;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t464;
    *(uint8_t*)0x7fff001feee6 = t465;
    *(uint8_t*)0x7fff001feee5 = t466;
    *(uint8_t*)0x7fff001feee4 = t467;
    *(uint8_t*)0x7fff001feee3 = t468;
    *(uint8_t*)0x7fff001feee2 = t469;
    *(uint8_t*)0x7fff001feee1 = t470;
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
    *(uint8_t*)0x7fff001feeff = t471;
    *(uint8_t*)0x7fff001feefe = t472;
    *(uint8_t*)0x7fff001feefd = t473;
    *(uint8_t*)0x7fff001feefc = t474;
    *(uint8_t*)0x7fff001feefb = t475;
    *(uint8_t*)0x7fff001feefa = t476;
    *(uint8_t*)0x7fff001feef9 = t477;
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
    *(uint8_t*)0x7fff001fef0f = t478;
    *(uint8_t*)0x7fff001fef0e = t479;
    *(uint8_t*)0x7fff001fef0d = t480;
    *(uint8_t*)0x7fff001fef0c = t481;
    *(uint8_t*)0x7fff001fef0b = t482;
    *(uint8_t*)0x7fff001fef0a = t483;
    *(uint8_t*)0x7fff001fef09 = t484;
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
    *(uint8_t*)0x7fff001fef37 = t485;
    *(uint8_t*)0x7fff001fef36 = t486;
    *(uint8_t*)0x7fff001fef35 = t487;
    *(uint8_t*)0x7fff001fef34 = t488;
    *(uint8_t*)0x7fff001fef33 = t489;
    *(uint8_t*)0x7fff001fef32 = t490;
    *(uint8_t*)0x7fff001fef31 = t491;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t492;
    *(uint8_t*)0x7fff001fef66 = t493;
    *(uint8_t*)0x7fff001fef65 = t494;
    *(uint8_t*)0x7fff001fef64 = t495;
    *(uint8_t*)0x7fff001fef63 = t496;
    *(uint8_t*)0x7fff001fef62 = t497;
    *(uint8_t*)0x7fff001fef61 = t498;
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
    *(uint8_t*)0x7fff001fef7f = t499;
    *(uint8_t*)0x7fff001fef7e = t500;
    *(uint8_t*)0x7fff001fef7d = t501;
    *(uint8_t*)0x7fff001fef7c = t502;
    *(uint8_t*)0x7fff001fef7b = t503;
    *(uint8_t*)0x7fff001fef7a = t504;
    *(uint8_t*)0x7fff001fef79 = t505;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t506;
    *(uint8_t*)0x7fff001fefbe = t507;
    *(uint8_t*)0x7fff001fefbd = t508;
    *(uint8_t*)0x7fff001fefbc = t509;
    *(uint8_t*)0x7fff001fefbb = t510;
    *(uint8_t*)0x7fff001fefba = t511;
    *(uint8_t*)0x7fff001fefb9 = t512;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039bf6f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801103aa: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801103bb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d85374: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d853a8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x216dc4d3550af21f;

    // 0x180d853ae: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2822;

    // 0x180d853c2: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x216dc4d3550af220;

    // 0x180d85442: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v2916;

    // 0x180d8544c: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2997;

    // 0x180d85454: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2798;

    // 0x180d85468: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3041;

    // 0x180d85470: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3060;

    // 0x180d85484: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3085;

    // 0x180d854af: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0xad;
    *(uint8_t*)0x7fff001febd6 = 0xe9;
    *(uint8_t*)0x7fff001febd5 = 0x9;
    *(uint8_t*)0x7fff001febd4 = 0xc3;
    *(uint8_t*)0x7fff001febd3 = 0xd8;
    *(uint8_t*)0x7fff001febd2 = 0xac;
    *(uint8_t*)0x7fff001febd1 = 0x79;
    *(uint64_t*)0x7fff001febd0 = v3141;

    // 0x180d854ec: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v3123;

    // 0x180d85502: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = 0x67;
    *(uint8_t*)0x7fff001febde = 0x10;
    *(uint8_t*)0x7fff001febdd = 0xf3;
    *(uint8_t*)0x7fff001febdc = 0x3c;
    *(uint8_t*)0x7fff001febdb = 0xfa;
    *(uint8_t*)0x7fff001febda = 0x85;
    *(uint8_t*)0x7fff001febd9 = 0xdd;
    *(uint64_t*)0x7fff001febd8 = v3243;

    // 0x180d85550: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0xbe;
    *(uint8_t*)0x7fff001febfe = 0xed;
    *(uint8_t*)0x7fff001febfd = 0xec;
    *(uint8_t*)0x7fff001febfc = 0x45;
    *(uint8_t*)0x7fff001febfb = 0xb6;
    *(uint8_t*)0x7fff001febfa = 0x6a;
    *(uint8_t*)0x7fff001febf9 = 0xeb;
    *(uint64_t*)0x7fff001febf8 = v3341;

    // 0x180d8555a: mov dword ptr [rbp - 0x10], ecx
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180d8556a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x758d41df1a694e4;

    // 0x180d855d1: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3104;

    // 0x180d855d8: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3510;

    // 0x180d855ee: cmp r8, rax
    *(bytes<0>*)<sym> = 0x64721336422232e2;

    // 0x180d855f4: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x180d8561a: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0xa6;

    // 0x180d8562c: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v3493;

    // 0x180d85642: cmp r10, rax
    *(bytes<0>*)<sym> = 0xec1801fb782575d3;

    // 0x180d85648: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180d8568c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa5776232acac5dc2;

    // 0x180d85692: mov dword ptr [rbp - 0x1c], ecx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180d8571a: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x20;

    // 0x180d8573e: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = 0x7e;
    *(uint8_t*)0x7fff001fec6e = 0x9b;
    *(uint8_t*)0x7fff001fec6d = 0x12;
    *(uint8_t*)0x7fff001fec6c = 0xea;
    *(uint8_t*)0x7fff001fec6b = 0xbe;
    *(uint8_t*)0x7fff001fec6a = 0x7b;
    *(uint8_t*)0x7fff001fec69 = 0x53;
    *(uint64_t*)0x7fff001fec68 = v3862;

    // 0x180d85797: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc505eae7b69bf959;

    // 0x180d8579e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xc2;
    *(uint8_t*)0x7fff001fecde = 0xeb;
    *(uint8_t*)0x7fff001fecdd = 0xe6;
    *(uint8_t*)0x7fff001fecdc = 0x5c;
    *(uint8_t*)0x7fff001fecdb = 0x75;
    *(uint8_t*)0x7fff001fecda = 0xa2;
    *(uint8_t*)0x7fff001fecd9 = 0x73;
    *(uint64_t*)0x7fff001fecd8 = v4067;

    // 0x180d857aa: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t513;
    *(uint8_t*)0x7fff001fed2e = t514;
    *(uint8_t*)0x7fff001fed2d = t515;
    *(uint8_t*)0x7fff001fed2c = t516;
    *(uint8_t*)0x7fff001fed2b = t517;
    *(uint8_t*)0x7fff001fed2a = t518;
    *(uint8_t*)0x7fff001fed29 = t519;
    *(uint64_t*)0x7fff001fed28 = v4080;

    // 0x180d857b6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x7f;
    *(uint8_t*)0x7fff001fed62 = 0xff;
    *(uint8_t*)0x7fff001fed61 = 0xb6;
    *(uint64_t*)0x7fff001fed60 = v4093;

    // 0x180d857c2: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = t520;
    *(uint8_t*)0x7fff001fec46 = t521;
    *(uint8_t*)0x7fff001fec45 = t522;
    *(uint8_t*)0x7fff001fec44 = t523;
    *(uint8_t*)0x7fff001fec43 = t524;
    *(uint8_t*)0x7fff001fec42 = t525;
    *(uint8_t*)0x7fff001fec41 = t526;
    *(uint64_t*)0x7fff001fec40 = v4106;

    // 0x180d857d1: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = t527;
    *(uint8_t*)0x7fff001fec36 = t528;
    *(uint8_t*)0x7fff001fec35 = t529;
    *(uint8_t*)0x7fff001fec34 = t530;
    *(uint8_t*)0x7fff001fec33 = t531;
    *(uint8_t*)0x7fff001fec32 = t532;
    *(uint8_t*)0x7fff001fec31 = t533;
    *(uint64_t*)0x7fff001fec30 = v4119;

    // 0x180d857e0: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = t534;
    *(uint8_t*)0x7fff001fec3e = t535;
    *(uint8_t*)0x7fff001fec3d = t536;
    *(uint8_t*)0x7fff001fec3c = t537;
    *(uint8_t*)0x7fff001fec3b = t538;
    *(uint8_t*)0x7fff001fec3a = t539;
    *(uint8_t*)0x7fff001fec39 = t540;
    *(uint64_t*)0x7fff001fec38 = v4132;

    // 0x180d857ef: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t541;
    *(uint8_t*)0x7fff001fedae = t542;
    *(uint8_t*)0x7fff001fedad = t543;
    *(uint8_t*)0x7fff001fedac = t544;
    *(uint8_t*)0x7fff001fedab = t545;
    *(uint8_t*)0x7fff001fedaa = t546;
    *(uint8_t*)0x7fff001feda9 = t547;
    *(uint64_t*)0x7fff001feda8 = v4145;

    // 0x180d857fe: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t548;
    *(uint8_t*)0x7fff001fed96 = t549;
    *(uint8_t*)0x7fff001fed95 = t550;
    *(uint8_t*)0x7fff001fed94 = t551;
    *(uint8_t*)0x7fff001fed93 = t552;
    *(uint8_t*)0x7fff001fed92 = t553;
    *(uint8_t*)0x7fff001fed91 = t554;
    *(uint64_t*)0x7fff001fed90 = v4158;

    // 0x180d8580d: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = t555;
    *(uint8_t*)0x7fff001fec1e = t556;
    *(uint8_t*)0x7fff001fec1d = t557;
    *(uint8_t*)0x7fff001fec1c = t558;
    *(uint8_t*)0x7fff001fec1b = t559;
    *(uint8_t*)0x7fff001fec1a = t560;
    *(uint8_t*)0x7fff001fec19 = t561;
    *(uint64_t*)0x7fff001fec18 = v4171;

    // 0x180d8581c: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x60;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x4;
    *(uint64_t*)0x7fff001fec48 = v4184;

    // 0x180d8582b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t562;
    *(uint8_t*)0x7fff001fed26 = t563;
    *(uint8_t*)0x7fff001fed25 = t564;
    *(uint8_t*)0x7fff001fed24 = t565;
    *(uint8_t*)0x7fff001fed23 = t566;
    *(uint8_t*)0x7fff001fed22 = t567;
    *(uint8_t*)0x7fff001fed21 = t568;
    *(uint64_t*)0x7fff001fed20 = v4197;

    // 0x180d8583a: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4210;

    // 0x180d85849: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4223;

    // 0x180d85858: mov qword ptr [rbp - 0x228], rax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4236;

    // 0x180d85867: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t569;
    *(uint8_t*)0x7fff001fed9e = t570;
    *(uint8_t*)0x7fff001fed9d = t571;
    *(uint8_t*)0x7fff001fed9c = t572;
    *(uint8_t*)0x7fff001fed9b = t573;
    *(uint8_t*)0x7fff001fed9a = t574;
    *(uint8_t*)0x7fff001fed99 = t575;
    *(uint64_t*)0x7fff001fed98 = v4249;

    // 0x180d85876: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v4262;

    // 0x180d858a8: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4296;

    // 0x180d858ce: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v4352;

    // 0x180d858e2: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v4381;

    // 0x180d8594e: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v4474;

    // 0x180d85962: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v4495;

    // 0x180d85976: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4516;

    // 0x180d8598a: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v4537;

    // 0x180d85995: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4556;

    // 0x180d859a0: mov qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v4571;

    // 0x180d859b1: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x180d859c8: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4617;

    // 0x180d859ce: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180d859d3: cmp edx, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d859f1: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4696;

    // 0x180d859f7: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85a3a: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4770;

    // 0x180d85a6f: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7 = t576;
    *(uint8_t*)0x6 = t577;
    *(uint8_t*)0x5 = t578;
    *(uint8_t*)0x4 = t579;
    *(uint8_t*)0x3 = t580;
    *(uint8_t*)0x2 = t581;
    *(uint8_t*)0x1 = t582;
    *(uint64_t*)0x0 = v4842;

    // 0x180d85a9b: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v4924;

    // 0x180d85ac3: mov dword ptr [rbp - 0x120], ebx
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint8_t*)0x7fff001fed10 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x180d85ad8: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5004;

    // 0x180d85adf: mov dword ptr [rbp - 0xe8], r8d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180d85ae9: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85b03: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5002;

    // 0x180d85b0e: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v5094;

    // 0x180d85b17: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d85b50: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x26;
    *(uint8_t*)0x7fff001fecae = 0x62;
    *(uint8_t*)0x7fff001fecad = 0x43;
    *(uint8_t*)0x7fff001fecac = 0xe3;
    *(uint8_t*)0x7fff001fecab = 0x5b;
    *(uint8_t*)0x7fff001fecaa = 0x3f;
    *(uint8_t*)0x7fff001feca9 = 0x64;
    *(uint64_t*)0x7fff001feca8 = v5187;

    // 0x180d85b81: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v4973;

    // 0x180d85bbc: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v4884;

    // 0x180d85bd1: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v5338;

    // 0x180d85be1: mov edx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x180d85be3: and edx, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x180d85be5: mov dword ptr [rbp - 0x118], edx
    *(uint8_t*)0x7fff001fed1b = t585;
    *(uint8_t*)0x7fff001fed1a = t586;
    *(uint8_t*)0x7fff001fed19 = t587;
    *(uint8_t*)0x7fff001fed18 = t588;
    *(uint32_t*)0x7fff001fed18 = v5384;

    // 0x180d85beb: lea edx, [rax + 0x30]
    *(bytes<0>*)<sym> = t589;

    // 0x180d85bee: and edx, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x180d85bfa: mov eax, esi
    *(bytes<0>*)<sym> = t591;

    // 0x180d85bfc: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t592;
    *(uint8_t*)0x7fff001fec8e = t593;
    *(uint8_t*)0x7fff001fec8d = t594;
    *(uint8_t*)0x7fff001fec8c = t595;
    *(uint8_t*)0x7fff001fec8b = t596;
    *(uint8_t*)0x7fff001fec8a = t597;
    *(uint8_t*)0x7fff001fec89 = t598;
    *(uint64_t*)0x7fff001fec88 = v5414;

    // 0x180d85c03: and eax, ecx
    *(bytes<0>*)<sym> = t599;

    // 0x180d85c05: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fed17 = t600;
    *(uint8_t*)0x7fff001fed16 = t601;
    *(uint8_t*)0x7fff001fed15 = t602;
    *(uint8_t*)0x7fff001fed14 = t603;
    *(uint32_t*)0x7fff001fed14 = v5435;

    // 0x180d85c12: cmp edx, 0x30
    *(bytes<0>*)<sym> = t604;

    // 0x180d85c18: add esi, ecx
    *(bytes<0>*)<sym> = t605;

    // 0x180d85c2e: mov edx, r9d
    *(bytes<0>*)<sym> = t606;

    // 0x180d85c31: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t607;
    *(uint8_t*)0x7fff001fec96 = t608;
    *(uint8_t*)0x7fff001fec95 = t609;
    *(uint8_t*)0x7fff001fec94 = t610;
    *(uint8_t*)0x7fff001fec93 = t611;
    *(uint8_t*)0x7fff001fec92 = t612;
    *(uint8_t*)0x7fff001fec91 = t613;
    *(uint64_t*)0x7fff001fec90 = v5498;

    // 0x180d85c38: and edx, ebx
    *(bytes<0>*)<sym> = t614;

    // 0x180d85c3a: mov dword ptr [rbp - 0x114], edx
    *(uint8_t*)0x7fff001fed1f = t615;
    *(uint8_t*)0x7fff001fed1e = t616;
    *(uint8_t*)0x7fff001fed1d = t617;
    *(uint8_t*)0x7fff001fed1c = t618;
    *(uint32_t*)0x7fff001fed1c = v5519;

    // 0x180d85c42: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t619;

    // 0x180d85c4b: and edx, ecx
    *(bytes<0>*)<sym> = t620;

    // 0x180d85c4d: add edx, r9d
    *(bytes<0>*)<sym> = t621;

    // 0x180d85c52: or edi, esi
    *(bytes<0>*)<sym> = t622;

    // 0x180d85c6f: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t623;
    *(uint8_t*)0x7fff001fec9e = t624;
    *(uint8_t*)0x7fff001fec9d = t625;
    *(uint8_t*)0x7fff001fec9c = t626;
    *(uint8_t*)0x7fff001fec9b = t627;
    *(uint8_t*)0x7fff001fec9a = t628;
    *(uint8_t*)0x7fff001fec99 = t629;
    *(uint64_t*)0x7fff001fec98 = v5602;

    // 0x180d85c76: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t630;

    // 0x180d85c84: movzx ecx, cl
    *(bytes<0>*)<sym> = t631;
    *(bytes<0>*)<sym> = t632;

    // 0x180d85caf: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0xff;
    *(uint8_t*)0x7fff001fecb6 = 0xff;
    *(uint8_t*)0x7fff001fecb5 = 0xff;
    *(uint8_t*)0x7fff001fecb4 = 0xff;
    *(uint8_t*)0x7fff001fecb3 = 0xff;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xfc;
    *(uint64_t*)0x7fff001fecb0 = v5682;

    // 0x180d85cb6: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x180d85cd1: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v5724;

    // 0x180d85cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x180d85cf2: and ecx, esi
    *(bytes<0>*)<sym> = t634;

    // 0x180d85cf4: mov edx, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x180d85cf7: sub edx, r11d
    *(bytes<0>*)<sym> = t635;

    // 0x180d85cff: and edx, esi
    *(bytes<0>*)<sym> = t636;

    // 0x180d85d04: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = t637;
    *(uint8_t*)0x7fff001fecf6 = t638;
    *(uint8_t*)0x7fff001fecf5 = t639;
    *(uint8_t*)0x7fff001fecf4 = t640;
    *(uint8_t*)0x7fff001fecf3 = t641;
    *(uint8_t*)0x7fff001fecf2 = t642;
    *(uint8_t*)0x7fff001fecf1 = t643;
    *(uint64_t*)0x7fff001fecf0 = v5745;

    // 0x180d85d0f: mov ebx, r8d
    *(bytes<0>*)<sym> = t644;

    // 0x180d85d12: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = t645;
    *(uint8_t*)0x7fff001fecbe = t646;
    *(uint8_t*)0x7fff001fecbd = t647;
    *(uint8_t*)0x7fff001fecbc = t648;
    *(uint8_t*)0x7fff001fecbb = t649;
    *(uint8_t*)0x7fff001fecba = t650;
    *(uint8_t*)0x7fff001fecb9 = t651;
    *(uint64_t*)0x7fff001fecb8 = v5805;

    // 0x180d85d19: and ebx, esi
    *(bytes<0>*)<sym> = t652;

    // 0x180d85d25: cmp ecx, edx
    *(bytes<0>*)<sym> = t653;

    // 0x180d85d2e: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0xa747c;

    // 0x180d85d3b: mov edi, r12d
    *(bytes<0>*)<sym> = t654;

    // 0x180d85d3e: sub edi, eax
    *(bytes<0>*)<sym> = t655;

    // 0x180d85d40: lea esi, [rdi + r8]
    *(bytes<0>*)<sym> = t656;

    // 0x180d85d54: and ecx, edx
    *(bytes<0>*)<sym> = t657;

    // 0x180d85d5a: mov r13d, r15d
    *(bytes<0>*)<sym> = t658;

    // 0x180d85d5d: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t659;
    *(uint8_t*)0x7fff001fed86 = t660;
    *(uint8_t*)0x7fff001fed85 = t661;
    *(uint8_t*)0x7fff001fed84 = t662;
    *(uint8_t*)0x7fff001fed83 = t663;
    *(uint8_t*)0x7fff001fed82 = t664;
    *(uint8_t*)0x7fff001fed81 = t665;
    *(uint64_t*)0x7fff001fed80 = v5933;

    // 0x180d85d64: and r13d, edx
    *(bytes<0>*)<sym> = t666;

    // 0x180d85d73: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x1ffdd9;

    // 0x180d85d8a: cmp ebx, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x180d85d92: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t668;

    // 0x180d85d9e: mov ecx, ebx
    *(bytes<0>*)<sym> = t669;

    // 0x180d85da0: and ecx, r12d
    *(bytes<0>*)<sym> = t670;

    // 0x180d85da3: or ecx, r8d
    *(bytes<0>*)<sym> = t671;

    // 0x180d85da6: sub ecx, eax
    *(bytes<0>*)<sym> = t672;

    // 0x180d85da8: lea edi, [rcx + r15]
    *(bytes<0>*)<sym> = t673;

    // 0x180d85dd5: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t674;
    *(uint8_t*)0x7fff001fed8e = t675;
    *(uint8_t*)0x7fff001fed8d = t676;
    *(uint8_t*)0x7fff001fed8c = t677;
    *(uint8_t*)0x7fff001fed8b = t678;
    *(uint8_t*)0x7fff001fed8a = t679;
    *(uint8_t*)0x7fff001fed89 = t680;
    *(uint64_t*)0x7fff001fed88 = v6120;

    // 0x180d85ddc: xor edi, r11d
    *(bytes<0>*)<sym> = t681;

    // 0x180d85dec: and r9d, edx
    *(bytes<0>*)<sym> = t682;

    // 0x180d85def: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x180d85e02: cmp r13d, r9d
    *(bytes<0>*)<sym> = t683;

    // 0x180d85e0e: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t684;

    // 0x180d85e1e: movzx eax, cl
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x180d85e60: mov ecx, r8d
    *(bytes<0>*)<sym> = t687;

    // 0x180d85e92: mov ecx, r8d
    *(bytes<0>*)<sym> = t688;

    // 0x180d85eb8: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v6445;

    // 0x180d85ecc: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = t689;
    *(uint8_t*)0x7fff001fecfe = t690;
    *(uint8_t*)0x7fff001fecfd = t691;
    *(uint8_t*)0x7fff001fecfc = t692;
    *(uint8_t*)0x7fff001fecfb = t693;
    *(uint8_t*)0x7fff001fecfa = t694;
    *(uint8_t*)0x7fff001fecf9 = t695;
    *(uint64_t*)0x7fff001fecf8 = v6364;

    // 0x180d85ee6: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xa2;

    // 0x180d85eec: mov ecx, r8d
    *(bytes<0>*)<sym> = t696;

    // 0x180d85efc: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = t697;
    *(uint8_t*)0x7fff001feca6 = t698;
    *(uint8_t*)0x7fff001feca5 = t699;
    *(uint8_t*)0x7fff001feca4 = t700;
    *(uint8_t*)0x7fff001feca3 = t701;
    *(uint8_t*)0x7fff001feca2 = t702;
    *(uint8_t*)0x7fff001feca1 = t703;
    *(uint64_t*)0x7fff001feca0 = v6407;

    // 0x180d85f15: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6563;

    // 0x180d85f47: mov ecx, r8d
    *(bytes<0>*)<sym> = t704;

    // 0x180d85f63: cmp rdi, rcx
    *(bytes<0>*)<sym> = t705;

    // 0x180d85f69: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v6672;

    // 0x180d85f78: and ecx, eax
    *(bytes<0>*)<sym> = t706;

    // 0x180d8602b: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x44;
    *(uint8_t*)0x7fff001fed5a = 0xd5;
    *(uint8_t*)0x7fff001fed59 = 0x8b;
    *(uint64_t*)0x7fff001fed58 = v6859;

    // 0x180d86032: lea edx, [rbx + 4]
    *(bytes<0>*)<sym> = t707;

    // 0x180d8603a: and edx, eax
    *(bytes<0>*)<sym> = t708;

    // 0x180d8603e: cmp edx, 4
    *(bytes<0>*)<sym> = t709;

    // 0x180d8604b: lea esi, [rcx + r10]
    *(bytes<0>*)<sym> = t710;

    // 0x180d8605b: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t711;

    // 0x180d86064: and edx, ecx
    *(bytes<0>*)<sym> = t712;

    // 0x180d86066: add edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t713;

    // 0x180d8606e: or edi, esi
    *(bytes<0>*)<sym> = t714;

    // 0x180d86084: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t715;

    // 0x180d86095: movzx ecx, cl
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x180d860aa: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t718;
    *(uint8_t*)0x7fff001fedf6 = t719;
    *(uint8_t*)0x7fff001fedf5 = t720;
    *(uint8_t*)0x7fff001fedf4 = t721;
    *(uint8_t*)0x7fff001fedf3 = t722;
    *(uint8_t*)0x7fff001fedf2 = t723;
    *(uint8_t*)0x7fff001fedf1 = t724;
    *(uint64_t*)0x7fff001fedf0 = v6703;

    // 0x180d860c2: mov dword ptr [rdx + rax], r15d
    *(uint32_t*)0x7fff001fed00 = 0x44d58b84;

    // 0x180d860ec: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7139;

    // 0x180d860f8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7154;

    // 0x180d86107: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180d86121: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86167: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7296;

    // 0x180d8617e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v7332;

    // 0x180d8618e: add ebx, 8
    *(bytes<0>*)<sym> = t725;

    // 0x180d86196: and ebx, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x180d8619a: cmp ebx, 8
    *(bytes<0>*)<sym> = t727;

    // 0x180d861a4: add ecx, esi
    *(bytes<0>*)<sym> = t728;

    // 0x180d861b2: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t729;

    // 0x180d861bb: and ebx, esi
    *(bytes<0>*)<sym> = t730;

    // 0x180d861bd: add ebx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t731;

    // 0x180d861c6: or r15d, ecx
    *(bytes<0>*)<sym> = t732;

    // 0x180d861dd: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t733;

    // 0x180d861f1: movzx esi, sil
    *(bytes<0>*)<sym> = t734;
    *(bytes<0>*)<sym> = t735;

    // 0x180d8621c: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x180d86231: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8628e: cmp ecx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d862a9: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d86320: mov qword ptr [rax + rbx], rcx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v7902;

    // 0x180d8632b: lea eax, [r10 + 0x28]
    *(bytes<0>*)<sym> = t736;

    // 0x180d86334: and eax, esi
    *(bytes<0>*)<sym> = t737;

    // 0x180d86336: cmp eax, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t738;

    // 0x180d86343: adc edx, 0
    *(bytes<0>*)<sym> = t739;

    // 0x180d8634f: and ecx, esi
    *(bytes<0>*)<sym> = t740;

    // 0x180d86356: cmp ecx, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t741;

    // 0x180d86363: adc ecx, 0
    *(bytes<0>*)<sym> = t742;

    // 0x180d8637c: and eax, edi
    *(bytes<0>*)<sym> = t743;

    // 0x180d8637e: cmp dword ptr [rbp - 0x114], eax
    *(bytes<0>*)<sym> = t744;

    // 0x180d8638d: movzx eax, al
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x180d863c9: cmp ecx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = 0x18;

    // 0x180d863e4: cmp ecx, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8640e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8219;

    // 0x180d8642d: cmp r8d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x10;

    // 0x180d86444: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d864c4: cmp r10d, 0x10
    *(bytes<0>*)<sym> = 0x158bb6;

    // 0x180d864e2: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x226;

    // 0x180d86511: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x226;

    // 0x180d86533: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x44;
    *(uint8_t*)0x7fff001fee02 = 0xd5;
    *(uint8_t*)0x7fff001fee01 = 0x8b;
    *(uint64_t*)0x7fff001fee00 = v8618;

    // 0x180d86558: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xeb;
    *(uint8_t*)0x7fff001fed86 = 0x29;
    *(uint8_t*)0x7fff001fed85 = 0x96;
    *(uint8_t*)0x7fff001fed84 = 0x77;
    *(uint8_t*)0x7fff001fed83 = 0x48;
    *(uint8_t*)0x7fff001fed82 = 0x38;
    *(uint8_t*)0x7fff001fed81 = 0xfc;
    *(uint64_t*)0x7fff001fed80 = v8655;

    // 0x180d8658c: cmp ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x28;

    // 0x180d865a1: mov word ptr [rdx + rsi], bx
    *(uint8_t*)0x19 = 0x1;
    *(uint8_t*)0x18 = 0x1;
    *(uint16_t*)0x18 = 0x101;

    // 0x180d865b1: cmp edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d865d3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8825;

    // 0x180d865e5: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8853;

    // 0x180d865fa: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xec;
    *(uint64_t*)0x7fff001fedb0 = v8886;

    // 0x180d8660b: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x43;
    *(uint8_t*)0x7fff001fedd6 = 0x80;
    *(uint8_t*)0x7fff001fedd5 = 0x71;
    *(uint8_t*)0x7fff001fedd4 = 0x62;
    *(uint8_t*)0x7fff001fedd3 = 0xc6;
    *(uint8_t*)0x7fff001fedd2 = 0xb2;
    *(uint8_t*)0x7fff001fedd1 = 0x15;
    *(uint64_t*)0x7fff001fedd0 = v8903;

    // 0x180d86621: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xec;
    *(uint8_t*)0x7fff001fedce = 0x29;
    *(uint8_t*)0x7fff001fedcd = 0xd2;
    *(uint8_t*)0x7fff001fedcc = 0x7a;
    *(uint8_t*)0x7fff001fedcb = 0xa7;
    *(uint8_t*)0x7fff001fedca = 0xf9;
    *(uint8_t*)0x7fff001fedc9 = 0x2a;
    *(uint64_t*)0x7fff001fedc8 = v8932;

    // 0x180d86629: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0xff;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xff;
    *(uint64_t*)0x7fff001fed88 = v8951;

    // 0x180d8665c: mov ecx, r8d
    *(bytes<0>*)<sym> = t747;

    // 0x180d86662: mov qword ptr [r9 + rdi], r15
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint8_t*)0x23 = 0x0;
    *(uint8_t*)0x22 = 0x0;
    *(uint8_t*)0x21 = 0x0;
    *(uint64_t*)0x20 = v8720;

    // 0x180d86788: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf8a188069356b47f;

    // 0x180d867bd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9402;

    // 0x180d867cb: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0xc3;
    *(uint8_t*)0x7fff001fedbe = 0xfc;
    *(uint8_t*)0x7fff001fedbd = 0xbe;
    *(uint8_t*)0x7fff001fedbc = 0x33;
    *(uint8_t*)0x7fff001fedbb = 0x3;
    *(uint8_t*)0x7fff001fedba = 0x54;
    *(uint8_t*)0x7fff001fedb9 = 0x71;
    *(uint64_t*)0x7fff001fedb8 = v9431;

    // 0x180d86829: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x3f;
    *(uint8_t*)0x7fff001fed3e = 0xb2;
    *(uint8_t*)0x7fff001fed3d = 0x33;
    *(uint8_t*)0x7fff001fed3c = 0x9a;
    *(uint8_t*)0x7fff001fed3b = 0x2c;
    *(uint8_t*)0x7fff001fed3a = 0xf7;
    *(uint8_t*)0x7fff001fed39 = 0x1d;
    *(uint64_t*)0x7fff001fed38 = v9540;

    // 0x180d86872: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9613;

    // 0x180d8687e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9640;

    // 0x180d868ba: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0xe3;
    *(uint8_t*)0x7fff001fedc6 = 0x58;
    *(uint8_t*)0x7fff001fedc5 = 0x46;
    *(uint8_t*)0x7fff001fedc4 = 0x89;
    *(uint8_t*)0x7fff001fedc3 = 0x43;
    *(uint8_t*)0x7fff001fedc2 = 0x15;
    *(uint8_t*)0x7fff001fedc1 = 0x38;
    *(uint64_t*)0x7fff001fedc0 = v9713;

    // 0x180d86933: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x17;
    *(uint8_t*)0x7fff001fed76 = 0x34;
    *(uint8_t*)0x7fff001fed75 = 0xc2;
    *(uint8_t*)0x7fff001fed74 = 0x2b;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0x50;
    *(uint8_t*)0x7fff001fed71 = 0x9d;
    *(uint64_t*)0x7fff001fed70 = v9859;

    // 0x180d869b7: mov ecx, edi
    *(bytes<0>*)<sym> = t748;

    // 0x180d869bf: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t749;
    *(uint8_t*)0x7fff001fede6 = t750;
    *(uint8_t*)0x7fff001fede5 = t751;
    *(uint8_t*)0x7fff001fede4 = t752;
    *(uint8_t*)0x7fff001fede3 = t753;
    *(uint8_t*)0x7fff001fede2 = t754;
    *(uint8_t*)0x7fff001fede1 = t755;
    *(uint64_t*)0x7fff001fede0 = v10032;

    // 0x180d869e7: mov ecx, edi
    *(bytes<0>*)<sym> = t756;

    // 0x180d869fa: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t757;
    *(uint8_t*)0x7fff001fed7e = t758;
    *(uint8_t*)0x7fff001fed7d = t759;
    *(uint8_t*)0x7fff001fed7c = t760;
    *(uint8_t*)0x7fff001fed7b = t761;
    *(uint8_t*)0x7fff001fed7a = t762;
    *(uint8_t*)0x7fff001fed79 = t763;
    *(uint64_t*)0x7fff001fed78 = v10116;

    // 0x180d86a21: mov byte ptr [rbp - 0x1c], al
    *(uint8_t*)0x7fff001fee14 = 0xe6;

    // 0x180d86a34: lea r8d, [rcx + rax]
    *(bytes<0>*)<sym> = t764;

    // 0x180d86a38: and r8d, esi
    *(bytes<0>*)<sym> = t765;

    // 0x180d86a57: cmp edi, r8d
    *(bytes<0>*)<sym> = t766;

    // 0x180d86a5e: add r11d, esi
    *(bytes<0>*)<sym> = t767;

    // 0x180d86a61: add edx, r11d
    *(bytes<0>*)<sym> = t768;

    // 0x180d86a6e: and r15d, r9d
    *(bytes<0>*)<sym> = t769;

    // 0x180d86a87: cmp r10d, r15d
    *(bytes<0>*)<sym> = t770;

    // 0x180d86a91: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t771;

    // 0x180d86a9c: mov r11d, r10d
    *(bytes<0>*)<sym> = t772;

    // 0x180d86a9f: and r11d, esi
    *(bytes<0>*)<sym> = t773;

    // 0x180d86aa2: or r11d, edi
    *(bytes<0>*)<sym> = t774;

    // 0x180d86aa5: add r11d, r12d
    *(bytes<0>*)<sym> = t775;

    // 0x180d86aa8: add r14d, r11d
    *(bytes<0>*)<sym> = t776;

    // 0x180d86aca: xor eax, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x180d86acc: and r15d, r9d
    *(bytes<0>*)<sym> = t778;

    // 0x180d86acf: cmp r8d, r15d
    *(bytes<0>*)<sym> = t779;

    // 0x180d86adb: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t780;

    // 0x180d86aef: movzx ecx, sil
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x180d86b8c: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t783;
    *(uint8_t*)0x7fff001fed2e = t784;
    *(uint8_t*)0x7fff001fed2d = t785;
    *(uint8_t*)0x7fff001fed2c = t786;
    *(uint8_t*)0x7fff001fed2b = t787;
    *(uint8_t*)0x7fff001fed2a = t788;
    *(uint8_t*)0x7fff001fed29 = t789;
    *(uint64_t*)0x7fff001fed28 = v10642;

    // 0x180d86bb0: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t790;
    *(uint8_t*)0x7fff001fed9e = t791;
    *(uint8_t*)0x7fff001fed9d = t792;
    *(uint8_t*)0x7fff001fed9c = t793;
    *(uint8_t*)0x7fff001fed9b = t794;
    *(uint8_t*)0x7fff001fed9a = t795;
    *(uint8_t*)0x7fff001fed99 = t796;
    *(uint64_t*)0x7fff001fed98 = v10687;

    // 0x180d86c27: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t797;
    *(uint8_t*)0x7fff001fed26 = t798;
    *(uint8_t*)0x7fff001fed25 = t799;
    *(uint8_t*)0x7fff001fed24 = t800;
    *(uint8_t*)0x7fff001fed23 = t801;
    *(uint8_t*)0x7fff001fed22 = t802;
    *(uint8_t*)0x7fff001fed21 = t803;
    *(uint64_t*)0x7fff001fed20 = v10860;

    // 0x180d86c9a: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10544;

    // 0x180d86ce9: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11092;

    // 0x180d86d4c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11188;

    // 0x180d86d5a: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11212;

    // 0x180d86d64: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t804;
    *(uint8_t*)0x7fff001feda6 = t805;
    *(uint8_t*)0x7fff001feda5 = t806;
    *(uint8_t*)0x7fff001feda4 = t807;
    *(uint8_t*)0x7fff001feda3 = t808;
    *(uint8_t*)0x7fff001feda2 = t809;
    *(uint8_t*)0x7fff001feda1 = t810;
    *(uint64_t*)0x7fff001feda0 = v11231;

    // 0x180d86dd0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11352;

    // 0x180d86dee: movdqu xmmword ptr [rax + r14], xmm0
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0xff;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint8_t*)0x7fff001fed08 = 0xff;
    *(uint8_t*)0x7fff001fed07 = 0xec;
    *(uint8_t*)0x7fff001fed06 = 0x29;
    *(uint8_t*)0x7fff001fed05 = 0xd2;
    *(uint8_t*)0x7fff001fed04 = 0x7a;
    *(uint8_t*)0x7fff001fed03 = 0xa7;
    *(uint8_t*)0x7fff001fed02 = 0xf9;
    *(uint8_t*)0x7fff001fed01 = 0x2a;
    *(uint128_t*)0x7fff001fed00 = 0xffffffffffffffffec29d27aa7f92a7a;

    // 0x180d86e23: lea esi, [rdi + r15]
    *(bytes<0>*)<sym> = t811;

    // 0x180d86e27: and esi, edx
    *(bytes<0>*)<sym> = t812;

    // 0x180d86e40: cmp eax, esi
    *(bytes<0>*)<sym> = t813;

    // 0x180d86e46: add ecx, r11d
    *(bytes<0>*)<sym> = t814;

    // 0x180d86e49: add ebx, ecx
    *(bytes<0>*)<sym> = t815;

    // 0x180d86e59: and edx, esi
    *(bytes<0>*)<sym> = t816;

    // 0x180d86e71: cmp r8d, edx
    *(bytes<0>*)<sym> = t817;

    // 0x180d86e7a: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t818;

    // 0x180d86e83: mov ecx, edx
    *(bytes<0>*)<sym> = t819;

    // 0x180d86e85: and ecx, r11d
    *(bytes<0>*)<sym> = t820;

    // 0x180d86e88: or ecx, esi
    *(bytes<0>*)<sym> = t821;

    // 0x180d86e8a: add ecx, r14d
    *(bytes<0>*)<sym> = t822;

    // 0x180d86e98: and r8d, r14d
    *(bytes<0>*)<sym> = t823;

    // 0x180d86eb7: xor r15d, edi
    *(bytes<0>*)<sym> = t824;

    // 0x180d86eba: cmp r9d, r8d
    *(bytes<0>*)<sym> = t825;

    // 0x180d86ec8: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t826;
    *(uint8_t*)0x7fff001fee46 = t827;
    *(uint8_t*)0x7fff001fee45 = t828;
    *(uint8_t*)0x7fff001fee44 = t829;
    *(uint8_t*)0x7fff001fee43 = t830;
    *(uint8_t*)0x7fff001fee42 = t831;
    *(uint8_t*)0x7fff001fee41 = t832;
    *(uint64_t*)0x7fff001fee40 = v11700;

    // 0x180d86ed2: mov qword ptr [r8 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t833;
    *(uint8_t*)0x7fff001fee7e = t834;
    *(uint8_t*)0x7fff001fee7d = t835;
    *(uint8_t*)0x7fff001fee7c = t836;
    *(uint8_t*)0x7fff001fee7b = t837;
    *(uint8_t*)0x7fff001fee7a = t838;
    *(uint8_t*)0x7fff001fee79 = t839;
    *(uint64_t*)0x7fff001fee78 = v11713;

    // 0x180d86edd: mov qword ptr [r8 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t840;
    *(uint8_t*)0x7fff001feebe = t841;
    *(uint8_t*)0x7fff001feebd = t842;
    *(uint8_t*)0x7fff001feebc = t843;
    *(uint8_t*)0x7fff001feebb = t844;
    *(uint8_t*)0x7fff001feeba = t845;
    *(uint8_t*)0x7fff001feeb9 = t846;
    *(uint64_t*)0x7fff001feeb8 = v11726;

    // 0x180d86ee1: mov qword ptr [r8 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t847;
    *(uint8_t*)0x7fff001feec6 = t848;
    *(uint8_t*)0x7fff001feec5 = t849;
    *(uint8_t*)0x7fff001feec4 = t850;
    *(uint8_t*)0x7fff001feec3 = t851;
    *(uint8_t*)0x7fff001feec2 = t852;
    *(uint8_t*)0x7fff001feec1 = t853;
    *(uint64_t*)0x7fff001feec0 = v11039;

    // 0x180d86ee8: mov qword ptr [r8 + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t854;
    *(uint8_t*)0x7fff001fef0e = t855;
    *(uint8_t*)0x7fff001fef0d = t856;
    *(uint8_t*)0x7fff001fef0c = t857;
    *(uint8_t*)0x7fff001fef0b = t858;
    *(uint8_t*)0x7fff001fef0a = t859;
    *(uint8_t*)0x7fff001fef09 = t860;
    *(uint64_t*)0x7fff001fef08 = v11061;

    // 0x180d86ef6: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t861;
    *(uint8_t*)0x7fff001fef36 = t862;
    *(uint8_t*)0x7fff001fef35 = t863;
    *(uint8_t*)0x7fff001fef34 = t864;
    *(uint8_t*)0x7fff001fef33 = t865;
    *(uint8_t*)0x7fff001fef32 = t866;
    *(uint8_t*)0x7fff001fef31 = t867;
    *(uint64_t*)0x7fff001fef30 = v11761;

    // 0x180d86f04: mov qword ptr [r8 + 0x148], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v11774;

    // 0x180d86f0f: mov qword ptr [r8 + 0x140], rdi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v11787;

    // 0x180d86f1d: mov qword ptr [r8 + 0x150], rdi
    *(uint64_t*)0x7fff001fef90 = v11800;

    // 0x180d86f28: mov qword ptr [r8 + 0x158], r12
    *(uint64_t*)0x7fff001fef98 = v11375;

    // 0x180d86f35: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t823;

    // 0x180d86f47: movzx eax, cl
    *(bytes<0>*)<sym> = t868;
    *(bytes<0>*)<sym> = t869;

    // 0x180d870b2: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t870;
    *(uint8_t*)0x7fff001fefb6 = t871;
    *(uint8_t*)0x7fff001fefb5 = t872;
    *(uint8_t*)0x7fff001fefb4 = t873;
    *(uint8_t*)0x7fff001fefb3 = t874;
    *(uint8_t*)0x7fff001fefb2 = t875;
    *(uint8_t*)0x7fff001fefb1 = t876;
    *(uint64_t*)0x7fff001fefb0 = v12221;

    // 0x180d870e0: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v12265;

    // 0x180d870e8: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v12252;

    // 0x180d8710a: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12321;

    // 0x1803da007: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x1803da00c;

    // 0x1803da014: call 0x1800e5fce
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x1803da019;

    // 0x1800e5fce: push r15
    *(uint8_t*)0x7fff001feff7 = t877;
    *(uint8_t*)0x7fff001feff6 = t878;
    *(uint8_t*)0x7fff001feff5 = t879;
    *(uint8_t*)0x7fff001feff4 = t880;
    *(uint8_t*)0x7fff001feff3 = t881;
    *(uint8_t*)0x7fff001feff2 = t882;
    *(uint8_t*)0x7fff001feff1 = t883;
    *(uint64_t*)0x7fff001feff0 = v12468;

    // 0x1800e5fd0: push r14
    *(uint8_t*)0x7fff001fefef = t884;
    *(uint8_t*)0x7fff001fefee = t885;
    *(uint8_t*)0x7fff001fefed = t886;
    *(uint8_t*)0x7fff001fefec = t887;
    *(uint8_t*)0x7fff001fefeb = t888;
    *(uint8_t*)0x7fff001fefea = t889;
    *(uint8_t*)0x7fff001fefe9 = t890;
    *(uint64_t*)0x7fff001fefe8 = v12472;

    // 0x1800e5fd2: push rsi
    *(uint8_t*)0x7fff001fefe7 = t891;
    *(uint8_t*)0x7fff001fefe6 = t892;
    *(uint8_t*)0x7fff001fefe5 = t893;
    *(uint8_t*)0x7fff001fefe4 = t894;
    *(uint8_t*)0x7fff001fefe3 = t895;
    *(uint8_t*)0x7fff001fefe2 = t896;
    *(uint8_t*)0x7fff001fefe1 = t897;
    *(uint64_t*)0x7fff001fefe0 = v12488;

    // 0x1800e5fd3: push rdi
    *(uint8_t*)0x7fff001fefdf = t898;
    *(uint8_t*)0x7fff001fefde = t899;
    *(uint8_t*)0x7fff001fefdd = t900;
    *(uint8_t*)0x7fff001fefdc = t901;
    *(uint8_t*)0x7fff001fefdb = t902;
    *(uint8_t*)0x7fff001fefda = t903;
    *(uint8_t*)0x7fff001fefd9 = t904;
    *(uint64_t*)0x7fff001fefd8 = v12446;

    // 0x1800e5fd4: push rbx
    *(uint8_t*)0x7fff001fefd7 = t905;
    *(uint8_t*)0x7fff001fefd6 = t906;
    *(uint8_t*)0x7fff001fefd5 = t907;
    *(uint8_t*)0x7fff001fefd4 = t908;
    *(uint8_t*)0x7fff001fefd3 = t909;
    *(uint8_t*)0x7fff001fefd2 = t910;
    *(uint8_t*)0x7fff001fefd1 = t911;
    *(uint64_t*)0x7fff001fefd0 = v12480;

    // 0x1800e6008: mov qword ptr [rsi], 0
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint64_t*)0x30 = 0x0;

    // 0x1800e6099: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0xe;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1800e609c;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001fefa7 = t912;
    *(uint8_t*)0x7fff001fefa6 = t913;
    *(uint8_t*)0x7fff001fefa5 = t914;
    *(uint8_t*)0x7fff001fefa4 = t915;
    *(uint8_t*)0x7fff001fefa3 = t916;
    *(uint8_t*)0x7fff001fefa2 = t917;
    *(uint8_t*)0x7fff001fefa1 = t918;
    *(uint64_t*)0x7fff001fefa0 = v12594;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fef9f = t919;
    *(uint8_t*)0x7fff001fef9e = t920;
    *(uint8_t*)0x7fff001fef9d = t921;
    *(uint8_t*)0x7fff001fef9c = t922;
    *(uint8_t*)0x7fff001fef9b = t923;
    *(uint8_t*)0x7fff001fef9a = t924;
    *(uint8_t*)0x7fff001fef99 = t925;
    *(uint64_t*)0x7fff001fef98 = v12592;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v12690;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t926;
```
