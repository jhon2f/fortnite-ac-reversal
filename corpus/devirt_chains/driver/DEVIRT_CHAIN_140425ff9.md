# Devirtualized pseudocode — chain driver_140425ff9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140425ff9` |
| seed | `0x3b117edffb3f279d` |
| insns_emulated | `4000` |
| expected_insns | `1438` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8d36cc4ebeafd911` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1374 |
| raw mem_writes | 6421 |
| stmts after lifting | 7795 |
| constant-only writes before fold | 6213 |
| constant-only writes after fold  | 6213 |
| byte-stores coalesced | 136 |
| stmts killed by DCE | 5668 |
| CSE duplicate RHS avoided | 32 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0xdf66e01589279032
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x8d36cc4ebeafd913
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2812)
    t3 = zext<?>(v2820)
    t4 = zext<?>(v2823)
    t5 = (v2831 >> 0x15)
    t6 = zext<?>(v2842)
    t7 = zext<?>(v2845)
    t8 = zext<?>(v2861)
    t9 = zext<?>(v2872)
   t10 = (v2862 << 0x15)
   t11 = (v2824 | v2880)
   t12 = (v2894 >> 0x2a)
   t13 = zext<?>(v2916)
   t14 = zext<?>(v2919)
   t15 = zext<?>(v2935)
   t16 = zext<?>(v2959)
   t17 = (v2936 << 0x2a)
   t18 = (v2887 & v2974)
   t19 = (v2976 | v2967)
   t20 = (v2990 >> 0x3f)
   t21 = concat(extract<63:8>(v2960), (((~(v3001) & ~(v3005)) == 1) ? 0x1 : 0x0))
   t22 = concat(extract<63:8>(v2960), ((((~(v3001) & ~(v3005)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v2992)))
   t23 = zext<?>(v3017)
   t24 = (v3018 << 0x3f)
   t25 = ((extract<0:0>((v2983 >> 0x3f)) == 0) ? v2983 : (v2983 & (v2983 - 0x8000000000000000)))
   t26 = (v3072 | v3020)
   t27 = (v3221 - v3074)
   t28 = (v3408 - v3074)
   t29 = (v3372 + v3074)
   t30 = (v3410 - v3372)
   t31 = zext<?>(v4771)
   t32 = zext<?>(v4774)
   t33 = zext<?>(v4782)
   t34 = zext<?>(v4785)
   t35 = (v4793 >> 0x1e)
   t36 = zext<?>(v4804)
   t37 = zext<?>(v4807)
   t38 = zext<?>(v4823)
   t39 = (v4824 << 0x1e)
   t40 = (v4786 | v4834)
   t41 = zext<?>(v4848)
   t42 = (v4795 >> 0x3c)
   t43 = concat(extract<63:8>(v4856), (extract<7:0>(v4856) + zext<?>(v4865)))
   t44 = zext<?>(v4895)
   t45 = (v4896 << 0x3c)
   t46 = (v4841 & v4905)
   t47 = (v4907 | v4898)
   t48 = (v4923 - v4914)
   t49 = (v4933 + v4914)
   t50 = zext<?>(v4951)
   t51 = (v4925 * v4952)
   t52 = (v4941 + v4959)
   t53 = (v4963 - v4713)
   t54 = (v4971 - v4733)
   t55 = (v5003 + v5011)
   t56 = (v5135 * v5427)
   t57 = (v5457 + v5453)
   t58 = (v5465 - v5330)
   t59 = (v5481 + v5473)
   t60 = (v5499 + v5509)
   t61 = (v5594 ^ v5590)
   t62 = (v5596 * v5590)
   t63 = (v5607 >> 0x3c)
   t64 = (v5616 >> 0x20)
   t65 = (v5618 >> (zext<64>(extract<7:0>(v5609)) & 0x3f))
   t66 = (v5625 ^ v5603)
   t67 = (v5655 * v5590)
   t68 = (v5668 ^ v5666)
   t69 = (v5670 * v5666)
   t70 = (v5681 >> 0x3c)
   t71 = (v5690 >> 0x20)
   t72 = (v5692 >> (zext<64>(extract<7:0>(v5683)) & 0x3f))
   t73 = (v5699 ^ v5677)
   t74 = (v5706 * v5666)
   t75 = (v5713 ^ v5662)
   t76 = (v5726 ^ v5724)
   t77 = (v5728 * v5724)
   t78 = (v5739 >> 0x3c)
   t79 = (v5748 >> 0x20)
   t80 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
   t81 = (v5764 ^ v5717)
   t82 = (v5757 ^ v5735)
   t83 = (v5773 * v5724)
   t84 = (v5780 ^ v5662)
   t85 = (v5791 ^ v5784)
   t86 = (v5793 | v5766)
   t87 = concat(0x0, ((v5833 == 1) ? 0x1 : 0x0))
   t88 = (v5839 ^ v5837)
   t89 = (v5841 * v5837)
   t90 = (v5852 >> 0x3c)
   t91 = (v5861 >> 0x20)
   t92 = (v5863 >> (zext<64>(extract<7:0>(v5854)) & 0x3f))
   t93 = (v5870 ^ v5848)
   t94 = (v5877 * v5837)
   t95 = (v5884 ^ v5662)
   t96 = concat(0x0, ((v5910 == 1) ? 0x1 : 0x0))
   t97 = (v5918 ^ v5916)
   t98 = (v5920 * v5916)
   t99 = (v5931 >> 0x3c)
  t100 = (v5940 >> 0x20)
  t101 = (v5942 >> (zext<64>(extract<7:0>(v5933)) & 0x3f))
  t102 = zext<?>(v5956)
  t103 = (v5949 ^ v5927)
  t104 = (v5977 * v5916)
  t105 = (v5984 ^ v5662)
  t106 = (v6061 ^ v6057)
  t107 = (v6063 * v6057)
  t108 = (v6074 >> 0x3c)
  t109 = (v6083 >> 0x20)
  t110 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
  t111 = (v6092 ^ v6070)
  t112 = (v6123 * v6057)
  t113 = (v6136 ^ v6134)
  t114 = (v6138 * v6134)
  t115 = (v6149 >> 0x3c)
  t116 = (v6158 >> 0x20)
  t117 = (v6160 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
  t118 = (v6167 ^ v6145)
  t119 = (v6174 * v6134)
  t120 = (v6130 ^ v6181)
  t121 = (v6194 ^ v6192)
  t122 = (v6196 * v6192)
  t123 = (v6207 >> 0x3c)
  t124 = (v6216 >> 0x20)
  t125 = (v6218 >> (zext<64>(extract<7:0>(v6209)) & 0x3f))
  t126 = (v6232 ^ v6185)
  t127 = (v6225 ^ v6203)
  t128 = (v6241 * v6192)
  t129 = (v6248 ^ v6181)
  t130 = (v6259 ^ v6252)
  t131 = (v6261 | v6234)
  t132 = (v6277 ^ v6275)
  t133 = (v6279 * v6275)
  t134 = (v6290 >> 0x3c)
  t135 = (v6299 >> 0x20)
  t136 = (v6301 >> (zext<64>(extract<7:0>(v6292)) & 0x3f))
  t137 = (v6308 ^ v6286)
  t138 = (v6315 * v6275)
  t139 = (v6322 ^ v6181)
  t140 = (v6333 ^ v6326)
  t141 = (v6352 + v5995)
  t142 = (v6362 * v5964)
  t143 = -(v6370)
  t144 = (v6395 + v6385)
  t145 = (v6385 - v6411)
  t146 = (v6447 + v6439)
  t147 = (v6335 | v6268)
  t148 = concat(0x0, ((v6466 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v6472)
  t150 = (v6059 ^ v6493)
  t151 = (v6495 * v6493)
  t152 = (v6506 >> 0x3c)
  t153 = (v6515 >> 0x20)
  t154 = (v6517 >> (zext<64>(extract<7:0>(v6508)) & 0x3f))
  t155 = (v6524 ^ v6502)
  t156 = (v6531 * v6493)
  t157 = (v6538 ^ v6181)
  t158 = (v6542 + v6439)
  t159 = (v6549 - v6457)
  t160 = (v6607 + v6557)
  t161 = (v6609 * v6480)
  t162 = (v6713 + v6457)
  t163 = (v6741 - v6728)
  t164 = (v6751 + v6743)
  t165 = (v6439 + v6933)
  t166 = (v6951 - v6457)
  t167 = (v6959 - v6713)
  t168 = (v6967 - v6774)
  t169 = (v6983 + v6975)
  t170 = zext<?>(v6995)
  t171 = (v6743 - v6774)
  t172 = (v7034 + v7026)
  t173 = (v7046 + v6370)
  t174 = (v7054 + v6411)
  t175 = (v7062 + v6728)
  t176 = (v7070 + v6774)
  t177 = (v7094 + v7086)
  t178 = (v7036 * v6996)
  t179 = (v7096 + v7104)
  t180 = (v7178 | v6421)
  t181 = (v7198 | v5957)
  t182 = (v7200 | v7180)
  t183 = (v7232 * v7170)
  t184 = (v7368 - v7234)
  t185 = (v7392 - v7234)
  t186 = (v7376 + v7402)
  t187 = (v7394 - v7402)
  t188 = (v7414 * v7422)
  t189 = (v7440 + v7406)
  t190 = zext<?>(v7465)
  t191 = zext<?>(v7470)
  t192 = zext<?>(v7478)
  t193 = zext<?>(v7487)
  t194 = zext<?>(v7494)
  t195 = (v7503 >> 0x14)
  t196 = (v7512 >> 0x14)
  t197 = zext<?>(v7521)
  t198 = zext<?>(v7529)
  t199 = zext<?>(v7534)
  t200 = zext<?>(v7542)
  t201 = zext<?>(v7550)
  t202 = (v7558 >> 0x15)
  t203 = (v7567 >> 0x15)
  t204 = zext<?>(v7576)
  t205 = zext<?>(v7579)
  t206 = concat(0x0, (((~(v7596) & ~(v7600)) == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, (((~(v7613) & ~(v7617)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v7621)
  t209 = zext<?>(v7632)
  t210 = zext<?>(v7641)
  t211 = (v7642 << 0x15)
  t212 = (v7551 | v7652)
  t213 = (v7666 >> 0x29)
  t214 = (v7675 >> 0x29)
  t215 = zext<?>(v7684)
  t216 = zext<?>(v7707)
  t217 = zext<?>(v7715)
  t218 = (v7723 >> 0x2a)
  t219 = (v7732 >> 0x2a)
  t220 = zext<?>(v7752)
  t221 = zext<?>(v7761)
  t222 = concat(0x0, (((~(v7778) & ~(v7782)) == 1) ? 0x1 : 0x0))
  t223 = zext<?>(v7793)
  t224 = concat(0x0, ((v7814 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v7818)
  t226 = zext<?>(v7821)
  t227 = zext<?>(v7829)
  t228 = concat(0x0, (((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v7861)
  t230 = zext<?>(v7870)
  t231 = concat(0x0, ((v7891 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v7895)
  t233 = zext<?>(v7898)
  t234 = zext<?>(v7906)
  t235 = zext<?>(v7914)
  t236 = zext<?>(v7925)
  t237 = zext<?>(v7934)
  t238 = (v7935 << 0x2a)
  t239 = (v7659 & v7952)
  t240 = (v7954 | v7945)
  t241 = (v7968 >> 0x3f)
  t242 = (v7979 >> 0x3f)
  t243 = zext<?>(v7988)
  t244 = (v7468 >> 0x3e)
  t245 = (v7977 >> 0x3e)
  t246 = zext<?>(v8010)
  t247 = zext<?>(v8018)
  t248 = zext<?>(v8028)
  t249 = zext<?>(v8036)
  t250 = concat(extract<63:8>(v7981), (((~(v8046) & ~(v8050)) == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, (((v7814 == 1) ? 0x1 : 0x0) & v7790))
  t252 = concat(0x0, ((((~(v7778) & ~(v7782)) == 1) ? 0x1 : 0x0) | (((v7814 == 1) ? 0x1 : 0x0) & v7790)))
  t253 = zext<?>(v8068)
  t254 = concat(extract<63:8>(v8069), ((v8082 == 1) ? 0x1 : 0x0))
  t255 = concat(extract<63:8>(v8069), (((v8082 == 1) ? 0x1 : 0x0) & ((((~(v7778) & ~(v7782)) == 1) ? 0x1 : 0x0) | (((v7814 == 1) ? 0x1 : 0x0) & v7790))))
  t256 = concat(extract<63:8>(v8069), ((((v8082 == 1) ? 0x1 : 0x0) & ((((~(v7778) & ~(v7782)) == 1) ? 0x1 : 0x0) | (((v7814 == 1) ? 0x1 : 0x0) & v7790))) | (((~(v8046) & ~(v8050)) == 1) ? 0x1 : 0x0)))
  t257 = concat(extract<63:8>(v8069), (((((v8082 == 1) ? 0x1 : 0x0) & ((((~(v7778) & ~(v7782)) == 1) ? 0x1 : 0x0) | (((v7814 == 1) ? 0x1 : 0x0) & v7790))) | (((~(v8046) & ~(v8050)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8018)))
  t258 = concat(0x0, (((~(v8109) & ~(v8113)) == 1) ? 0x1 : 0x0))
  t259 = concat(0x0, (((v7891 == 1) ? 0x1 : 0x0) & v7858))
  t260 = concat(0x0, ((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) | (((v7891 == 1) ? 0x1 : 0x0) & v7858)))
  t261 = zext<?>(v8131)
  t262 = zext<?>(v8140)
  t263 = concat(extract<63:8>(v7981), ((v8154 == 1) ? 0x1 : 0x0))
  t264 = concat(extract<63:8>(v7981), (((v8154 == 1) ? 0x1 : 0x0) & ((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) | (((v7891 == 1) ? 0x1 : 0x0) & v7858))))
  t265 = concat(extract<63:8>(v7981), ((((v8154 == 1) ? 0x1 : 0x0) & ((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) | (((v7891 == 1) ? 0x1 : 0x0) & v7858))) | (((~(v8109) & ~(v8113)) == 1) ? 0x1 : 0x0)))
  t266 = concat(extract<63:8>(v7981), (((((v8154 == 1) ? 0x1 : 0x0) & ((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) | (((v7891 == 1) ? 0x1 : 0x0) & v7858))) | (((~(v8109) & ~(v8113)) == 1) ? 0x1 : 0x0)) ^ (((((v8082 == 1) ? 0x1 : 0x0) & ((((~(v7778) & ~(v7782)) == 1) ? 0x1 : 0x0) | (((v7814 == 1) ? 0x1 : 0x0) & v7790))) | (((~(v8046) & ~(v8050)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8018))))
  t267 = zext<?>(v8180)
  t268 = (v8181 << 0x3f)
  t269 = ((extract<0:0>((v7961 >> 0x3f)) == 0) ? v7961 : (v7961 & (v7961 - 0x8000000000000000)))
  t270 = (v8191 | v8183)
  t271 = (v8202 | v6473)
  t272 = (v8216 - v8193)
  t273 = (v8209 | v3354)
  t274 = (v8226 | v7422)
  t275 = (v8242 | v8233)
  t276 = (v8218 * v8249)
  t277 = (v8280 + v8193)
  t278 = (v8324 * v8267)
  t279 = (v8334 + v8342)
  t280 = zext<?>(v8371)
  t281 = zext<?>(v8379)
  t282 = zext<?>(v8403)
  t283 = (v8420 >> 0x15)
  t284 = zext<?>(v8449)
  t285 = zext<?>(v8452)
  t286 = concat(0x0, (((~(v8469) & ~(v8473)) == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, (((~(v8486) & ~(v8490)) == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v8494)
  t289 = zext<?>(v8503)
  t290 = zext<?>(v8508)
  t291 = zext<?>(v8517)
  t292 = (v8518 << 0x15)
  t293 = zext<?>(v8544)
  t294 = zext<?>(v8552)
  t295 = (v8369 >> 0x2a)
  t296 = zext<?>(v8592)
  t297 = zext<?>(v8595)
  t298 = concat(0x0, (((~(v8612) & ~(v8616)) == 1) ? 0x1 : 0x0))
  t299 = zext<?>(v8629)
  t300 = concat(0x0, ((v8650 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v8654)
  t302 = zext<?>(v8657)
  t303 = zext<?>(v8665)
  t304 = concat(0x0, (((~(v8682) & ~(v8686)) == 1) ? 0x1 : 0x0))
  t305 = zext<?>(v8697)
  t306 = zext<?>(v8706)
  t307 = concat(0x0, ((v8727 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v8731)
  t309 = zext<?>(v8734)
  t310 = zext<?>(v8742)
  t311 = zext<?>(v8750)
  t312 = zext<?>(v8761)
  t313 = zext<?>(v8770)
  t314 = (v8771 << 0x2a)
  t315 = (v8535 & v8788)
  t316 = (v8790 | v8781)
  t317 = (v8813 >> 0x3f)
  t318 = zext<?>(v8822)
  t319 = concat(extract<63:8>(v8823), extract<7:0>(v8815))
  t320 = concat(extract<63:8>(v8832), (extract<7:0>(v8832) ^ extract<7:0>(v8815)))
  t321 = zext<?>(v8848)
  t322 = zext<?>(v8856)
  t323 = concat(0x1fff, (((~(v8866) & ~(v8870)) == 1) ? 0x1 : 0x0))
  t324 = concat(0x0, (((v8650 == 1) ? 0x1 : 0x0) & v8626))
  t325 = concat(0x0, ((((~(v8612) & ~(v8616)) == 1) ? 0x1 : 0x0) | (((v8650 == 1) ? 0x1 : 0x0) & v8626)))
  t326 = zext<?>(v8888)
  t327 = concat(extract<63:8>(v8823), ((v8902 == 1) ? 0x1 : 0x0))
  t328 = concat(extract<63:8>(v8823), (((v8902 == 1) ? 0x1 : 0x0) & ((((~(v8612) & ~(v8616)) == 1) ? 0x1 : 0x0) | (((v8650 == 1) ? 0x1 : 0x0) & v8626))))
  t329 = concat(extract<63:8>(v8823), ((((v8902 == 1) ? 0x1 : 0x0) & ((((~(v8612) & ~(v8616)) == 1) ? 0x1 : 0x0) | (((v8650 == 1) ? 0x1 : 0x0) & v8626))) | (((~(v8866) & ~(v8870)) == 1) ? 0x1 : 0x0)))
  t330 = concat(extract<63:8>(v8823), (((((v8902 == 1) ? 0x1 : 0x0) & ((((~(v8612) & ~(v8616)) == 1) ? 0x1 : 0x0) | (((v8650 == 1) ? 0x1 : 0x0) & v8626))) | (((~(v8866) & ~(v8870)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8832) ^ extract<7:0>(v8815))))
  t331 = concat(0x1fff, (((~(v8929) & ~(v8933)) == 1) ? 0x1 : 0x0))
  t332 = concat(0x0, (((v8727 == 1) ? 0x1 : 0x0) & v8694))
  t333 = concat(0x0, ((((~(v8682) & ~(v8686)) == 1) ? 0x1 : 0x0) | (((v8727 == 1) ? 0x1 : 0x0) & v8694)))
  t334 = zext<?>(v8951)
  t335 = zext<?>(v8960)
  t336 = concat(0x0, ((v8974 == 1) ? 0x1 : 0x0))
  t337 = concat(0x0, (((v8974 == 1) ? 0x1 : 0x0) & ((((~(v8682) & ~(v8686)) == 1) ? 0x1 : 0x0) | (((v8727 == 1) ? 0x1 : 0x0) & v8694))))
  t338 = concat(0x0, ((((v8974 == 1) ? 0x1 : 0x0) & ((((~(v8682) & ~(v8686)) == 1) ? 0x1 : 0x0) | (((v8727 == 1) ? 0x1 : 0x0) & v8694))) | (((~(v8929) & ~(v8933)) == 1) ? 0x1 : 0x0)))
  t339 = concat(0x0, (((((v8974 == 1) ? 0x1 : 0x0) & ((((~(v8682) & ~(v8686)) == 1) ? 0x1 : 0x0) | (((v8727 == 1) ? 0x1 : 0x0) & v8694))) | (((~(v8929) & ~(v8933)) == 1) ? 0x1 : 0x0)) ^ (((((v8902 == 1) ? 0x1 : 0x0) & ((((~(v8612) & ~(v8616)) == 1) ? 0x1 : 0x0) | (((v8650 == 1) ? 0x1 : 0x0) & v8626))) | (((~(v8866) & ~(v8870)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8832) ^ extract<7:0>(v8815)))))
  t340 = zext<?>(v9000)
  t341 = (v9001 << 0x3f)
  t342 = ((extract<0:0>((v8797 >> 0x3f)) == 0) ? v8797 : (v8797 & (v8797 - 0x8000000000000000)))
  t343 = (v9011 | v9003)
  t344 = (v9020 - v9013)
  t345 = (v9022 * v9030)
  t346 = (v9032 + v9013)
  t347 = (v9078 * v9030)
  t348 = (v9088 + v9096)
  t349 = (v9209 - v9202)
  t350 = (v9211 * v9100)
  t351 = (v9219 + v9202)
  t352 = (v9253 - v9244)
  t353 = (v9255 + v9263)
  t354 = (v9279 - v9275)
  t355 = (v9281 - v9244)
  t356 = (v9289 + v9263)
  t357 = (v9297 * v7180)
  t358 = (v9309 | v6761)
  t359 = (v9265 - v9275)
  t360 = (v9318 - v9305)
  t361 = (v9326 * v9311)
  t362 = (v9275 + v9244)
  t363 = (v9338 + v9305)
  t364 = (v9354 + v9346)
  t365 = (v9356 + v9334)
  t366 = (v9381 - v9374)
  t367 = (v9391 + v9383)
  t368 = (v9393 * v8233)
  t369 = (v9407 + v9401)
  t370 = (v9446 * v9427)
  t371 = zext<?>(v9454)
  t372 = zext<?>(v9459)
  t373 = zext<?>(v9467)
  t374 = zext<?>(v9470)
  t375 = zext<?>(v9478)
  t376 = zext<?>(v9487)
  t377 = zext<?>(v9490)
  t378 = zext<?>(v9498)
  t379 = zext<?>(v9507)
  t380 = zext<?>(v9510)
  t381 = zext<?>(v9519)
  t382 = (v9527 >> 0x1e)
  t383 = zext<?>(v9536)
  t384 = zext<?>(v9539)
  t385 = (v9549 >> 0x1d)
  t386 = zext<?>(v9558)
  t387 = concat(0x0, (((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v9591)
  t389 = zext<?>(v9619)
  t390 = zext<?>(v9628)
  t391 = (v9629 << 0x1e)
  t392 = (v9520 | v9639)
  t393 = zext<?>(v9653)
  t394 = zext<?>(v9661)
  t395 = (v9669 >> 0x3c)
  t396 = (v9452 >> 0x3b)
  t397 = concat(extract<63:8>(v9678), (extract<7:0>(v9678) & 0x2))
  t398 = concat(extract<63:8>(v9654), (((~(v9694) & ~(v9698)) == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v9702)
  t400 = zext<?>(v9711)
  t401 = concat(extract<63:8>(v9712), ((v9725 == 1) ? 0x1 : 0x0))
  t402 = concat(0x0, ((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) & ((v9725 == 1) ? 0x1 : 0x0)))
  t403 = concat(0x0, (((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) & ((v9725 == 1) ? 0x1 : 0x0)) | (((~(v9694) & ~(v9698)) == 1) ? 0x1 : 0x0)))
  t404 = concat(0x0, ((((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) & ((v9725 == 1) ? 0x1 : 0x0)) | (((~(v9694) & ~(v9698)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9678) & 0x2)))
  t405 = concat(extract<63:8>(v9671), (extract<7:0>(v9671) + zext<?>(v9752)))
  t406 = concat(extract<63:8>(v9671), ((extract<7:0>(v9671) + zext<?>(v9752)) - ((((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) & ((v9725 == 1) ? 0x1 : 0x0)) | (((~(v9694) & ~(v9698)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9678) & 0x2))))
  t407 = (v9646 & v9891)
  t408 = concat(extract<63:8>(v9671), (((extract<7:0>(v9671) + zext<?>(v9752)) - ((((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) & ((v9725 == 1) ? 0x1 : 0x0)) | (((~(v9694) & ~(v9698)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9678) & 0x2))) + 0x9))
  t409 = zext<?>(v9909)
  t410 = (v9910 << 0x3c)
  t411 = (v9919 + v9912)
  t412 = (v9927 - v9448)
  t413 = (v9945 - v9448)
  t414 = (v9935 + v9957)
  t415 = (v9947 - v9957)
  t416 = (v9969 * v9977)
  t417 = (v9979 + v9961)
  t418 = (v10002 + v5988)
  t419 = (v10004 * v10012)
  t420 = (v10018 - v10014)
  t421 = (v10028 + v10020)
  t422 = (v10040 + v10014)
  t423 = (v10052 - v10044)
  t424 = (v10062 + v10054)
  t425 = (v10084 - v10076)
  t426 = (v10086 * v6996)
  t427 = (v10076 + v3432)
  t428 = (v10106 + v10098)
  t429 = (v10108 + v10094)
  t430 = (v10161 * v10012)
  t431 = -(v10169)
  t432 = (v10181 + v10173)
  t433 = (v10173 - v10191)
  t434 = (v10203 + v10195)
  t435 = (v10205 * v7180)
  t436 = (v10195 - v10213)
  t437 = (v10225 + v10217)
  t438 = (v10217 - v10235)
  t439 = (v10249 + v10247)
  t440 = (v10251 * v9977)
  t441 = (v10265 + v10169)
  t442 = (v10273 + v10191)
  t443 = (v10281 + v10213)
  t444 = (v10289 + v10235)
  t445 = (v10297 + v10259)
  t446 = (v10313 + v10305)
  t447 = (v10315 + v9760)
  t448 = (v10521 * v10519)
  t449 = (v10527 >> 0x20)
  t450 = (v10536 >> 0x3c)
  t451 = (v10529 >> (zext<64>(extract<7:0>(v10538)) & 0x3f))
  t452 = (v10523 ^ v10545)
  t453 = (v10569 * v10519)
  t454 = (v10576 ^ v10415)
  t455 = (0x48 + v10517)
  t456 = (v10593 * v10580)
  t457 = -(v10595)
  t458 = (v10611 * v10580)
  t459 = -(v10613)
  t460 = (v10629 * v10580)
  t461 = (v10635 ^ v10415)
  t462 = (v10637 ^ v10631)
  t463 = (v10587 * v10580)
  t464 = (v10671 - v10667)
  t465 = extract<63:56>(v2048)
  t466 = extract<55:48>(v2048)
  t467 = extract<47:40>(v2048)
  t468 = extract<39:32>(v2048)
  t469 = extract<31:24>(v2048)
  t470 = extract<23:16>(v2048)
  t471 = extract<15:8>(v2048)
  t472 = extract<63:56>(v2050)
  t473 = extract<55:48>(v2050)
  t474 = extract<47:40>(v2050)
  t475 = extract<39:32>(v2050)
  t476 = extract<31:24>(v2050)
  t477 = extract<23:16>(v2050)
  t478 = extract<15:8>(v2050)
  t479 = extract<63:56>(v2054)
  t480 = extract<55:48>(v2054)
  t481 = extract<47:40>(v2054)
  t482 = extract<39:32>(v2054)
  t483 = extract<31:24>(v2054)
  t484 = extract<23:16>(v2054)
  t485 = extract<15:8>(v2054)
  t486 = extract<63:56>(v2058)
  t487 = extract<55:48>(v2058)
  t488 = extract<47:40>(v2058)
  t489 = extract<39:32>(v2058)
  t490 = extract<31:24>(v2058)
  t491 = extract<23:16>(v2058)
  t492 = extract<15:8>(v2058)
  t493 = extract<63:56>(v2056)
  t494 = extract<55:48>(v2056)
  t495 = extract<47:40>(v2056)
  t496 = extract<39:32>(v2056)
  t497 = extract<31:24>(v2056)
  t498 = extract<23:16>(v2056)
  t499 = extract<15:8>(v2056)
  t500 = extract<63:56>(v2051)
  t501 = extract<55:48>(v2051)
  t502 = extract<47:40>(v2051)
  t503 = extract<39:32>(v2051)
  t504 = extract<31:24>(v2051)
  t505 = extract<23:16>(v2051)
  t506 = extract<15:8>(v2051)
  t507 = extract<63:56>(v2053)
  t508 = extract<55:48>(v2053)
  t509 = extract<47:40>(v2053)
  t510 = extract<39:32>(v2053)
  t511 = extract<31:24>(v2053)
  t512 = extract<23:16>(v2053)
  t513 = extract<15:8>(v2053)
  t514 = extract<63:56>(v2055)
  t515 = extract<55:48>(v2055)
  t516 = extract<47:40>(v2055)
  t517 = extract<39:32>(v2055)
  t518 = extract<31:24>(v2055)
  t519 = extract<23:16>(v2055)
  t520 = extract<15:8>(v2055)
  t521 = extract<63:56>(v2057)
  t522 = extract<55:48>(v2057)
  t523 = extract<47:40>(v2057)
  t524 = extract<39:32>(v2057)
  t525 = extract<31:24>(v2057)
  t526 = extract<23:16>(v2057)
  t527 = extract<15:8>(v2057)
  t528 = extract<63:56>(v2403)
  t529 = extract<55:48>(v2403)
  t530 = extract<47:40>(v2403)
  t531 = extract<39:32>(v2403)
  t532 = extract<31:24>(v2403)
  t533 = extract<23:16>(v2403)
  t534 = extract<15:8>(v2403)
  t535 = extract<63:56>(v2059)
  t536 = extract<55:48>(v2059)
  t537 = extract<47:40>(v2059)
  t538 = extract<39:32>(v2059)
  t539 = extract<31:24>(v2059)
  t540 = extract<23:16>(v2059)
  t541 = extract<15:8>(v2059)
  t542 = extract<63:56>(v2049)
  t543 = extract<55:48>(v2049)
  t544 = extract<47:40>(v2049)
  t545 = extract<39:32>(v2049)
  t546 = extract<31:24>(v2049)
  t547 = extract<23:16>(v2049)
  t548 = extract<15:8>(v2049)
  t549 = extract<31:0>(v2805)
  t550 = (v2809 & 0x1fffff)
  t551 = extract<31:0>((0x10 + v2805))
  t552 = (v2820 & 0x1fffff)
  t553 = extract<31:0>(v2835)
  t554 = (v2842 & 0x1fffff)
  t555 = (v2823 - v2812)
  t556 = (extract<31:0>(v2835) + zext<?>(v2855))
  t557 = (v2861 & 0x1fffff)
  t558 = extract<63:56>(v2833)
  t559 = extract<55:48>(v2833)
  t560 = extract<47:40>(v2833)
  t561 = extract<39:32>(v2833)
  t562 = extract<31:24>(v2833)
  t563 = extract<23:16>(v2833)
  t564 = extract<15:8>(v2833)
  t565 = extract<31:0>(v2909)
  t566 = (v2916 & 0x1fffff)
  t567 = (v2872 - v2845)
  t568 = (extract<31:0>(v2909) + zext<?>(v2929))
  t569 = (v2935 & 0x1fffff)
  t570 = (v2919 - v2959)
  t571 = ((((~(v3001) & ~(v3005)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v2992))
  t572 = zext<?>(v3016)
  t573 = extract<63:56>(v3445)
  t574 = extract<55:48>(v3445)
  t575 = extract<47:40>(v3445)
  t576 = extract<39:32>(v3445)
  t577 = extract<31:24>(v3445)
  t578 = extract<23:16>(v3445)
  t579 = extract<15:8>(v3445)
  t580 = extract<63:56>(v3458)
  t581 = extract<55:48>(v3458)
  t582 = extract<47:40>(v3458)
  t583 = extract<39:32>(v3458)
  t584 = extract<31:24>(v3458)
  t585 = extract<23:16>(v3458)
  t586 = extract<15:8>(v3458)
  t587 = extract<63:56>(v3484)
  t588 = extract<55:48>(v3484)
  t589 = extract<47:40>(v3484)
  t590 = extract<39:32>(v3484)
  t591 = extract<31:24>(v3484)
  t592 = extract<23:16>(v3484)
  t593 = extract<15:8>(v3484)
  t594 = extract<63:56>(v3523)
  t595 = extract<55:48>(v3523)
  t596 = extract<47:40>(v3523)
  t597 = extract<39:32>(v3523)
  t598 = extract<31:24>(v3523)
  t599 = extract<23:16>(v3523)
  t600 = extract<15:8>(v3523)
  t601 = extract<63:56>(v3536)
  t602 = extract<55:48>(v3536)
  t603 = extract<47:40>(v3536)
  t604 = extract<39:32>(v3536)
  t605 = extract<31:24>(v3536)
  t606 = extract<23:16>(v3536)
  t607 = extract<15:8>(v3536)
  t608 = extract<63:56>(v3549)
  t609 = extract<55:48>(v3549)
  t610 = extract<47:40>(v3549)
  t611 = extract<39:32>(v3549)
  t612 = extract<31:24>(v3549)
  t613 = extract<23:16>(v3549)
  t614 = extract<15:8>(v3549)
  t615 = extract<63:56>(v3562)
  t616 = extract<55:48>(v3562)
  t617 = extract<47:40>(v3562)
  t618 = extract<39:32>(v3562)
  t619 = extract<31:24>(v3562)
  t620 = extract<23:16>(v3562)
  t621 = extract<15:8>(v3562)
  t622 = extract<63:56>(v3575)
  t623 = extract<55:48>(v3575)
  t624 = extract<47:40>(v3575)
  t625 = extract<39:32>(v3575)
  t626 = extract<31:24>(v3575)
  t627 = extract<23:16>(v3575)
  t628 = extract<15:8>(v3575)
  t629 = extract<63:56>(v3588)
  t630 = extract<55:48>(v3588)
  t631 = extract<47:40>(v3588)
  t632 = extract<39:32>(v3588)
  t633 = extract<31:24>(v3588)
  t634 = extract<23:16>(v3588)
  t635 = extract<15:8>(v3588)
  t636 = extract<63:56>(v3601)
  t637 = extract<55:48>(v3601)
  t638 = extract<47:40>(v3601)
  t639 = extract<39:32>(v3601)
  t640 = extract<31:24>(v3601)
  t641 = extract<23:16>(v3601)
  t642 = extract<15:8>(v3601)
  t643 = extract<31:0>(v4769)
  t644 = (v4771 & 0x3fffffff)
  t645 = extract<31:0>((0xe0 + v4769))
  t646 = (v4782 & 0x3fffffff)
  t647 = extract<31:0>(v4797)
  t648 = (v4804 & 0x3fffffff)
  t649 = (v4785 - v4774)
  t650 = (extract<31:0>(v4797) + zext<?>(v4817))
  t651 = (v4823 & 0x3fffffff)
  t652 = (v4848 - v4807)
  t653 = (extract<7:0>(v4856) + zext<?>(v4865))
  t654 = zext<?>(v4894)
  t655 = (extract<31:0>(v4949) >> 0x1f)
  t656 = extract<63:56>(v5427)
  t657 = extract<55:48>(v5427)
  t658 = extract<47:40>(v5427)
  t659 = extract<39:32>(v5427)
  t660 = extract<31:24>(v4951)
  t661 = extract<23:16>(v4951)
  t662 = extract<15:8>(v4951)
  t663 = extract<63:56>(v5513)
  t664 = extract<55:48>(v5513)
  t665 = extract<47:40>(v5513)
  t666 = extract<39:32>(v5513)
  t667 = extract<31:24>(v5513)
  t668 = extract<23:16>(v5513)
  t669 = extract<15:8>(v5513)
  t670 = (v5888 - v5895)
  t671 = (extract<31:0>(v5914) & extract<31:0>(v5835))
  t672 = extract<63:56>(v5957)
  t673 = extract<55:48>(v5957)
  t674 = extract<47:40>(v5957)
  t675 = extract<39:32>(v5957)
  t676 = extract<31:24>(v5956)
  t677 = extract<23:16>(v5956)
  t678 = extract<15:8>(v5956)
  t679 = extract<63:56>(v5988)
  t680 = extract<55:48>(v5988)
  t681 = extract<47:40>(v5988)
  t682 = extract<39:32>(v5988)
  t683 = extract<31:24>(v5988)
  t684 = extract<23:16>(v5988)
  t685 = extract<15:8>(v5988)
  t686 = extract<63:56>(v6370)
  t687 = extract<55:48>(v6370)
  t688 = extract<47:40>(v6370)
  t689 = extract<39:32>(v6370)
  t690 = extract<31:24>(v6370)
  t691 = extract<23:16>(v6370)
  t692 = extract<15:8>(v6370)
  t693 = (extract<31:0>(v6470) & 0x1)
  t694 = extract<63:56>(v6473)
  t695 = extract<55:48>(v6473)
  t696 = extract<47:40>(v6473)
  t697 = extract<39:32>(v6473)
  t698 = extract<31:24>(v6472)
  t699 = extract<23:16>(v6472)
  t700 = extract<15:8>(v6472)
  t701 = extract<63:56>(v6728)
  t702 = extract<55:48>(v6728)
  t703 = extract<47:40>(v6728)
  t704 = extract<39:32>(v6728)
  t705 = extract<31:24>(v6728)
  t706 = extract<23:16>(v6728)
  t707 = extract<15:8>(v6728)
  t708 = (v4951 & 0x1)
  t709 = extract<63:56>(v6996)
  t710 = extract<55:48>(v6996)
  t711 = extract<47:40>(v6996)
  t712 = extract<39:32>(v6996)
  t713 = extract<31:24>(v6995)
  t714 = extract<23:16>(v6995)
  t715 = extract<15:8>(v6995)
  t716 = extract<63:56>(v7121)
  t717 = extract<55:48>(v7121)
  t718 = extract<47:40>(v7121)
  t719 = extract<39:32>(v7121)
  t720 = extract<31:24>(v7121)
  t721 = extract<23:16>(v7121)
  t722 = extract<15:8>(v7121)
  t723 = extract<63:56>(v7180)
  t724 = extract<55:48>(v7180)
  t725 = extract<47:40>(v7180)
  t726 = extract<39:32>(v7180)
  t727 = extract<31:24>(v7180)
  t728 = extract<23:16>(v7180)
  t729 = extract<15:8>(v7180)
  t730 = extract<63:56>(v7214)
  t731 = extract<55:48>(v7214)
  t732 = extract<47:40>(v7214)
  t733 = extract<39:32>(v7214)
  t734 = extract<31:24>(v7214)
  t735 = extract<23:16>(v7214)
  t736 = extract<15:8>(v7214)
  t737 = extract<63:56>(v7422)
  t738 = extract<55:48>(v7422)
  t739 = extract<47:40>(v7422)
  t740 = extract<39:32>(v7422)
  t741 = extract<63:56>(v7444)
  t742 = extract<55:48>(v7444)
  t743 = extract<47:40>(v7444)
  t744 = extract<39:32>(v7444)
  t745 = extract<31:24>(v7444)
  t746 = extract<23:16>(v7444)
  t747 = extract<15:8>(v7444)
  t748 = extract<31:0>(v7463)
  t749 = (v7465 & extract<31:0>(v7468))
  t750 = (v7470 + v7470)
  t751 = extract<31:0>((v7463 + v7468))
  t752 = (v7487 - v7478)
  t753 = (extract<31:0>(v7505) & extract<31:0>(v7514))
  t754 = extract<31:0>(v7468)
  t755 = (v7529 & 0x1fffff)
  t756 = (v7487 & 0x1fffff)
  t757 = (v7494 & 0x1fffff)
  t758 = extract<31:0>((v7560 + v7569))
  t759 = (extract<31:0>(v7569) & 0x1fffff)
  t760 = (v7534 - v7542)
  t761 = (v7550 - v7542)
  t762 = (v7576 + extract<31:0>(v7602))
  t763 = (v7621 - v7521)
  t764 = (v7632 - extract<31:0>(v7619))
  t765 = (extract<31:0>(v7668) & extract<31:0>(v7677))
  t766 = extract<63:56>(v7685)
  t767 = extract<55:48>(v7685)
  t768 = extract<47:40>(v7685)
  t769 = extract<39:32>(v7685)
  t770 = extract<31:24>(v7684)
  t771 = extract<23:16>(v7684)
  t772 = extract<15:8>(v7684)
  t773 = (v7621 & 0x1fffff)
  t774 = (v7641 & 0x1fffff)
  t775 = extract<63:56>(v7734)
  t776 = extract<55:48>(v7734)
  t777 = extract<47:40>(v7734)
  t778 = extract<39:32>(v7734)
  t779 = extract<31:24>(v7734)
  t780 = extract<23:16>(v7734)
  t781 = extract<15:8>(v7734)
  t782 = (extract<31:0>(v7734) + extract<31:0>(v7725))
  t783 = (extract<31:0>(v7725) & 0x1fffff)
  t784 = (v7579 - v7707)
  t785 = (((~(v7596) & ~(v7600)) == 1) ? 0x1 : 0x0)
  t786 = extract<31:0>(v7602)
  t787 = (extract<31:0>(v7560) + extract<31:0>(v7602))
  t788 = (v7793 & 0x1fffff)
  t789 = extract<31:0>(v7816)
  t790 = (v7818 & extract<31:0>(v7602))
  t791 = (v7821 | extract<31:0>(v7784))
  t792 = (v7715 - v7707)
  t793 = (((~(v7613) & ~(v7617)) == 1) ? 0x1 : 0x0)
  t794 = extract<31:0>(v7619)
  t795 = (v7521 + extract<31:0>(v7619))
  t796 = -(v7861)
  t797 = (v7870 & 0x1fffff)
  t798 = extract<31:0>(v7893)
  t799 = (v7895 & extract<31:0>(v7619))
  t800 = (v7898 | extract<31:0>(v7852))
  t801 = (v7752 + v7829)
  t802 = (v7914 - v7684)
  t803 = (v7925 - v7906)
  t804 = (extract<31:0>(v7970) ^ extract<31:0>(v7981))
  t805 = (extract<31:0>(v7996) & extract<31:0>(v8003))
  t806 = (v8010 ^ v7988)
  t807 = (v7914 & 0x1fffff)
  t808 = (v7934 & 0x1fffff)
  t809 = (v7761 - v8028)
  t810 = (v7829 + extract<31:0>(v7734))
  t811 = (v8068 & 0x1fffff)
  t812 = (v8036 - v8028)
  t813 = (v7906 + v7684)
  t814 = -(v8131)
  t815 = (v8140 & 0x1fffff)
  t816 = (((((v8154 == 1) ? 0x1 : 0x0) & ((((~(v7846) & ~(v7850)) == 1) ? 0x1 : 0x0) | (((v7891 == 1) ? 0x1 : 0x0) & v7858))) | (((~(v8109) & ~(v8113)) == 1) ? 0x1 : 0x0)) ^ (((((v8082 == 1) ? 0x1 : 0x0) & ((((~(v7778) & ~(v7782)) == 1) ? 0x1 : 0x0) | (((v7814 == 1) ? 0x1 : 0x0) & v7790))) | (((~(v8046) & ~(v8050)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8018)))
  t817 = zext<?>(v8179)
  t818 = extract<63:56>(v8249)
  t819 = extract<55:48>(v8249)
  t820 = extract<47:40>(v8249)
  t821 = extract<39:32>(v8249)
  t822 = extract<31:24>(v8249)
  t823 = extract<23:16>(v8249)
  t824 = extract<15:8>(v8249)
  t825 = extract<63:56>(v8233)
  t826 = extract<55:48>(v8233)
  t827 = extract<47:40>(v8233)
  t828 = extract<39:32>(v8233)
  t829 = extract<31:24>(v8233)
  t830 = extract<23:16>(v8233)
  t831 = extract<15:8>(v8233)
  t832 = extract<63:56>(v8284)
  t833 = extract<55:48>(v8284)
  t834 = extract<47:40>(v8284)
  t835 = extract<39:32>(v8284)
  t836 = extract<31:24>(v8284)
  t837 = extract<23:16>(v8284)
  t838 = extract<15:8>(v8284)
  t839 = extract<63:56>(v8346)
  t840 = extract<55:48>(v8346)
  t841 = extract<47:40>(v8346)
  t842 = extract<39:32>(v8346)
  t843 = extract<31:24>(v8346)
  t844 = extract<23:16>(v8346)
  t845 = extract<15:8>(v8346)
  t846 = extract<31:0>(v8369)
  t847 = (v8379 & 0x1fffff)
  t848 = extract<31:0>(v8422)
  t849 = -(v8403)
  t850 = (v8449 + extract<31:0>(v8475))
  t851 = extract<31:0>(v8475)
  t852 = (v8494 - v8452)
  t853 = (v8508 - extract<31:0>(v8492))
  t854 = (v8494 & 0x1fffff)
  t855 = (v8517 & 0x1fffff)
  t856 = extract<31:0>(v8560)
  t857 = -(v8544)
  t858 = (((~(v8469) & ~(v8473)) == 1) ? 0x1 : 0x0)
  t859 = (extract<31:0>(v8422) + v8503)
  t860 = (v8629 & 0x1fffff)
  t861 = extract<31:0>(v8652)
  t862 = (v8654 & v8503)
  t863 = (v8657 | extract<31:0>(v8618))
  t864 = (v8552 - v8544)
  t865 = extract<31:0>(v8492)
  t866 = (v8452 + extract<31:0>(v8492))
  t867 = -(v8697)
  t868 = (v8706 & 0x1fffff)
  t869 = extract<31:0>(v8729)
  t870 = (v8731 & extract<31:0>(v8492))
  t871 = (v8734 | extract<31:0>(v8688))
  t872 = (v8592 + v8665)
  t873 = (v8750 - v8595)
  t874 = (v8761 - v8742)
  t875 = extract<31:0>(v8815)
  t876 = (v8750 & 0x1fffff)
  t877 = (v8770 & 0x1fffff)
  t878 = -(v8848)
  t879 = (v8665 + extract<31:0>(v8560))
  t880 = (v8888 & 0x1fffff)
  t881 = (v8856 - v8848)
  t882 = (v8742 + v8595)
  t883 = -(v8951)
  t884 = (v8960 & 0x1fffff)
  t885 = (((((v8974 == 1) ? 0x1 : 0x0) & ((((~(v8682) & ~(v8686)) == 1) ? 0x1 : 0x0) | (((v8727 == 1) ? 0x1 : 0x0) & v8694))) | (((~(v8929) & ~(v8933)) == 1) ? 0x1 : 0x0)) ^ (((((v8902 == 1) ? 0x1 : 0x0) & ((((~(v8612) & ~(v8616)) == 1) ? 0x1 : 0x0) | (((v8650 == 1) ? 0x1 : 0x0) & v8626))) | (((~(v8866) & ~(v8870)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8832) ^ extract<7:0>(v8815))))
  t886 = zext<?>(v8999)
  t887 = extract<63:56>(v9036)
  t888 = extract<55:48>(v9036)
  t889 = extract<47:40>(v9036)
  t890 = extract<39:32>(v9036)
  t891 = extract<31:24>(v9036)
  t892 = extract<23:16>(v9036)
  t893 = extract<15:8>(v9036)
  t894 = extract<63:56>(v9102)
  t895 = extract<55:48>(v9102)
  t896 = extract<47:40>(v9102)
  t897 = extract<39:32>(v9102)
  t898 = extract<31:24>(v9102)
  t899 = extract<23:16>(v9102)
  t900 = extract<15:8>(v9102)
  t901 = extract<63:56>(v9223)
  t902 = extract<55:48>(v9223)
  t903 = extract<47:40>(v9223)
  t904 = extract<39:32>(v9223)
  t905 = extract<31:24>(v9223)
  t906 = extract<23:16>(v9223)
  t907 = extract<15:8>(v9223)
  t908 = extract<63:56>(v9427)
  t909 = extract<55:48>(v9427)
  t910 = extract<47:40>(v9427)
  t911 = extract<39:32>(v9427)
  t912 = extract<31:24>(v9427)
  t913 = extract<23:16>(v9427)
  t914 = extract<15:8>(v9427)
  t915 = extract<31:0>(v9452)
  t916 = (v9454 & 0x3fffffff)
  t917 = (v9467 & 0xa927505)
  t918 = (v9470 + v9470)
  t919 = extract<31:0>((0x2a927505 + v9452))
  t920 = (v9487 & 0x3fffffff)
  t921 = -(v9478)
  t922 = extract<31:0>((v9452 + v9499))
  t923 = (v9507 + 0x2a927505)
  t924 = (v9510 & 0x3fffffff)
  t925 = extract<31:0>(v9529)
  t926 = (v9536 & 0x3fffffff)
  t927 = (extract<31:0>(v9551) & 0x1c352e07)
  t928 = (v9519 - v9490)
  t929 = (v9490 - v9459)
  t930 = ((extract<31:0>(v9529) + 0xe1a9703) + zext<?>(v9585))
  t931 = (v9591 - v9558)
  t932 = (v9619 - extract<31:0>(v9581))
  t933 = (v9628 & 0x3fffffff)
  t934 = (v9591 & 0x3fffffff)
  t935 = (v9653 - v9661)
  t936 = (v9558 + extract<31:0>(v9581))
  t937 = -(v9702)
  t938 = (v9711 & 0x3fffffff)
  t939 = (v9661 - v9539)
  t940 = extract<63:56>(v9760)
  t941 = extract<55:48>(v9760)
  t942 = extract<47:40>(v9760)
  t943 = extract<39:32>(v9760)
  t944 = extract<31:24>(v9760)
  t945 = extract<23:16>(v9760)
  t946 = extract<15:8>(v9760)
  t947 = extract<63:56>(v9773)
  t948 = extract<55:48>(v9773)
  t949 = extract<47:40>(v9773)
  t950 = extract<39:32>(v9773)
  t951 = extract<31:24>(v9773)
  t952 = extract<23:16>(v9773)
  t953 = extract<15:8>(v9773)
  t954 = extract<63:56>(v9786)
  t955 = extract<55:48>(v9786)
  t956 = extract<47:40>(v9786)
  t957 = extract<39:32>(v9786)
  t958 = extract<31:24>(v9786)
  t959 = extract<23:16>(v9786)
  t960 = extract<15:8>(v9786)
  t961 = extract<63:56>(v9799)
  t962 = extract<55:48>(v9799)
  t963 = extract<47:40>(v9799)
  t964 = extract<39:32>(v9799)
  t965 = extract<31:24>(v9799)
  t966 = extract<23:16>(v9799)
  t967 = extract<15:8>(v9799)
  t968 = extract<63:56>(v9812)
  t969 = extract<55:48>(v9812)
  t970 = extract<47:40>(v9812)
  t971 = extract<39:32>(v9812)
  t972 = extract<31:24>(v9812)
  t973 = extract<23:16>(v9812)
  t974 = extract<15:8>(v9812)
  t975 = extract<63:56>(v9825)
  t976 = extract<55:48>(v9825)
  t977 = extract<47:40>(v9825)
  t978 = extract<39:32>(v9825)
  t979 = extract<31:24>(v9825)
  t980 = extract<23:16>(v9825)
  t981 = extract<15:8>(v9825)
  t982 = extract<63:56>(v9838)
  t983 = extract<55:48>(v9838)
  t984 = extract<47:40>(v9838)
  t985 = extract<39:32>(v9838)
  t986 = extract<31:24>(v9838)
  t987 = extract<23:16>(v9838)
  t988 = extract<15:8>(v9838)
  t989 = extract<63:56>(v9364)
  t990 = extract<55:48>(v9364)
  t991 = extract<47:40>(v9364)
  t992 = extract<39:32>(v9364)
  t993 = extract<31:24>(v9364)
  t994 = extract<23:16>(v9364)
  t995 = extract<15:8>(v9364)
  t996 = extract<63:56>(v9415)
  t997 = extract<55:48>(v9415)
  t998 = extract<47:40>(v9415)
  t999 = extract<39:32>(v9415)
  t1000 = extract<31:24>(v9415)
  t1001 = extract<23:16>(v9415)
  t1002 = extract<15:8>(v9415)
  t1003 = (((extract<7:0>(v9671) + zext<?>(v9752)) - ((((((~(v9575) & ~(v9579)) == 1) ? 0x1 : 0x0) & ((v9725 == 1) ? 0x1 : 0x0)) | (((~(v9694) & ~(v9698)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9678) & 0x2))) + 0x9)
  t1004 = zext<?>(v9908)
  t1005 = extract<63:56>(v9983)
  t1006 = extract<55:48>(v9983)
  t1007 = extract<47:40>(v9983)
  t1008 = extract<39:32>(v9983)
  t1009 = extract<31:24>(v9983)
  t1010 = extract<23:16>(v9983)
  t1011 = extract<15:8>(v9983)
  t1012 = extract<63:56>(v10116)
  t1013 = extract<55:48>(v10116)
  t1014 = extract<47:40>(v10116)
  t1015 = extract<39:32>(v10116)
  t1016 = extract<31:24>(v10116)
  t1017 = extract<23:16>(v10116)
  t1018 = extract<15:8>(v10116)
  t1019 = extract<63:56>(v10395)
  t1020 = extract<55:48>(v10395)
  t1021 = extract<47:40>(v10395)
  t1022 = extract<39:32>(v10395)
  t1023 = extract<31:24>(v10395)
  t1024 = extract<23:16>(v10395)
  t1025 = extract<15:8>(v10395)
  t1026 = extract<63:56>(v10371)
  t1027 = extract<55:48>(v10371)
  t1028 = extract<47:40>(v10371)
  t1029 = extract<39:32>(v10371)
  t1030 = extract<31:24>(v10371)
  t1031 = extract<23:16>(v10371)
  t1032 = extract<15:8>(v10371)
  t1033 = extract<63:56>(v10369)
  t1034 = extract<55:48>(v10369)
  t1035 = extract<47:40>(v10369)
  t1036 = extract<39:32>(v10369)
  t1037 = extract<31:24>(v10369)
  t1038 = extract<23:16>(v10369)
  t1039 = extract<15:8>(v10369)
  t1040 = extract<63:56>(v10379)
  t1041 = extract<55:48>(v10379)
  t1042 = extract<47:40>(v10379)
  t1043 = extract<39:32>(v10379)
  t1044 = extract<31:24>(v10379)
  t1045 = extract<23:16>(v10379)
  t1046 = extract<15:8>(v10379)
  t1047 = extract<63:56>(v10411)
  t1048 = extract<55:48>(v10411)
  t1049 = extract<47:40>(v10411)
  t1050 = extract<39:32>(v10411)
  t1051 = extract<31:24>(v10411)
  t1052 = extract<23:16>(v10411)
  t1053 = extract<15:8>(v10411)
  t1054 = extract<63:56>(v10409)
  t1055 = extract<55:48>(v10409)
  t1056 = extract<47:40>(v10409)
  t1057 = extract<39:32>(v10409)
  t1058 = extract<31:24>(v10409)
  t1059 = extract<23:16>(v10409)
  t1060 = extract<15:8>(v10409)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141579925: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14112e351: mov rbp, rsp
    rbp = v2783;

    // 0x14112e35b: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14112e369: mov eax, edx
    rax = t1;

    // 0x14112e36b: and eax, r9d
    rax = t2;

    // 0x14112e36e: lea esi, [rdx + 0x10]
    rsi = t3;

    // 0x14112e371: and esi, r9d
    rsi = t4;

    // 0x14112e374: mov rcx, rdx
    rcx = v2805;

    // 0x14112e377: mov rdi, rdx
    rdi = v2805;

    // 0x14112e37a: shr rcx, 0x15
    rcx = t5;

    // 0x14112e37e: mov edx, ecx
    rdx = t6;

    // 0x14112e380: and edx, r9d
    rdx = t7;

    // 0x14112e385: adc ecx, 0
    rcx = t8;

    // 0x14112e388: mov eax, ecx
    rax = t8;

    // 0x14112e38a: and eax, r9d
    rax = t9;

    // 0x14112e38d: shl rcx, 0x15
    rcx = t10;

    // 0x14112e391: or rsi, rcx
    rsi = t11;

    // 0x14112e394: mov rcx, rdi
    rcx = v2833;

    // 0x14112e397: mov r8, rdi
    r8 = v2833;

    // 0x14112e39e: shr rcx, 0x2a
    rcx = t12;

    // 0x14112e3a2: mov ebx, ecx
    rbx = t13;

    // 0x14112e3a4: and ebx, r9d
    rbx = t14;

    // 0x14112e3a9: adc ecx, 0
    rcx = t15;

    // 0x14112e3ac: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14112e3bb: mov eax, ecx
    rax = t15;

    // 0x14112e3bd: and eax, r9d
    rax = t16;

    // 0x14112e3c0: shl rcx, 0x2a
    rcx = t17;

    // 0x14112e3ce: and rsi, rdx
    rsi = t18;

    // 0x14112e3d1: or rsi, rcx
    rsi = t19;

    // 0x14112e3d4: mov rcx, r8
    rcx = v2896;

    // 0x14112e3d7: shr rcx, 0x3f
    rcx = t20;

    // 0x14112e3dd: seta al
    rax = t21;

    // 0x14112e3e0: xor al, cl
    rax = t22;

    // 0x14112e3e2: movzx eax, al
    rax = t23;

    // 0x14112e3e5: shl rax, 0x3f
    rax = t24;

    // 0x14112e3f7: mov r8, rcx
    r8 = v3027;

    // 0x14112e3fa: mov r9, rcx
    r9 = v3027;

    // 0x14112e3fd: xor r8, rdx
    r8 = v3029;

    // 0x14112e404: mov rcx, r8
    rcx = v3042;

    // 0x14112e40b: mov rdi, r8
    rdi = v3042;

    // 0x14112e415: btr rsi, 0x3f
    rsi = t25;

    // 0x14112e41a: or rsi, rax
    rsi = t26;

    // 0x14112e42e: mov r8, r9
    r8 = v3033;

    // 0x14112e431: xor r8, rdx
    r8 = v3092;

    // 0x14112e438: mov rcx, r8
    rcx = v3103;

    // 0x14112e43f: mov rax, r8
    rax = v3103;

    // 0x14112e45d: mov r8, r9
    r8 = v3033;

    // 0x14112e460: mov r11, r9
    r11 = v3033;

    // 0x14112e467: xor r8, rdx
    r8 = v3150;

    // 0x14112e46e: mov rcx, r8
    rcx = v3174;

    // 0x14112e475: mov r9, r8
    r9 = v3174;

    // 0x14112e496: mov rax, rcx
    rax = v3212;

    // 0x14112e499: mov r14, rcx
    r14 = v3212;

    // 0x14112e49c: sub rax, rsi
    rax = t27;

    // 0x14112e4b9: or rcx, r10
    rcx = v3205;

    // 0x14112e4c9: mov r8, r11
    r8 = v3154;

    // 0x14112e4cc: xor r8, rdx
    r8 = v3280;

    // 0x14112e4d3: mov rcx, r8
    rcx = v3291;

    // 0x14112e4da: mov r9, r8
    r9 = v3291;

    // 0x14112e4fb: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x14112e511: imul rax, rcx
    rax = v3225;

    // 0x14112e527: mov r8, rdx
    r8 = v3393;

    // 0x14112e535: sub rcx, rsi
    rcx = t28;

    // 0x14112e538: lea rdx, [rax + rsi]
    rdx = t29;

    // 0x14112e53c: sub rcx, rax
    rcx = t30;

    // 0x14112e53f: imul rcx, r8
    rcx = v3420;

    // 0x14112e543: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14112e54e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14112e55a: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14112e572: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14112e57e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14112e58a: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14112e599: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14112e5a8: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14112e5b7: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14112e5c6: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14112e5d5: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14112e5e4: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14112e5f0: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14112e5ff: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x14112e61c: mov rax, r10
    rax = v3627;

    // 0x14112e61f: xor rax, rdx
    rax = v3629;

    // 0x14112e626: mov rcx, rax
    rcx = v3640;

    // 0x14112e62d: mov rsi, rax
    rsi = v3640;

    // 0x14112e644: mov r9, r10
    r9 = v3627;

    // 0x14112e647: xor r9, r8
    r9 = v3676;

    // 0x14112e64e: mov rcx, r9
    rcx = v3687;

    // 0x14112e655: mov rax, r9
    rax = v3687;

    // 0x14112e677: mov r8, r10
    r8 = v3627;

    // 0x14112e67a: xor r8, rdx
    r8 = v3738;

    // 0x14112e681: mov rcx, r8
    rcx = v3749;

    // 0x14112e688: mov r9, r8
    r9 = v3749;

    // 0x14112e6c3: mov rsi, r10
    rsi = v3627;

    // 0x14112e6c6: xor rsi, rdx
    rsi = v3821;

    // 0x14112e6cd: mov rcx, rsi
    rcx = v3832;

    // 0x14112e6d4: mov r9, rsi
    r9 = v3832;

    // 0x14112e6db: shr r9, cl
    r9 = v3847;

    // 0x14112e725: mov rax, r10
    rax = v3627;

    // 0x14112e737: mov r13, r10
    r13 = v3627;

    // 0x14112e73e: mov r8, r10
    r8 = v3627;

    // 0x14112e8b1: or r10, qword ptr [rbp - 0x48]
    r10 = v3354;

    // 0x14112e8b5: mov r14, qword ptr [rbp - 8]
    r14 = v3919;

    // 0x14112e8bd: imul rax, r10
    rax = v4618;

    // 0x14112e8c8: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3510;

    // 0x14112e8d8: mov r15, qword ptr [rbp - 0x50]
    r15 = v3901;

    // 0x14112e8e2: mov rax, qword ptr [rbp - 0x10]
    rax = v3393;

    // 0x14112e8e6: imul r9, rax
    r9 = v4644;

    // 0x14112e8f7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3348;

    // 0x14112e90e: imul r14, r10
    r14 = v4705;

    // 0x14112e918: imul r8, rax
    r8 = v4725;

    // 0x14112e939: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2833;

    // 0x14112e93d: mov ecx, esi
    rcx = t31;

    // 0x14112e93f: and ecx, ebx
    rcx = t32;

    // 0x14112e941: lea eax, [rsi + 0xe0]
    rax = t33;

    // 0x14112e947: and eax, ebx
    rax = t34;

    // 0x14112e949: mov rdx, rsi
    rdx = v4769;

    // 0x14112e94c: mov r9, rsi
    r9 = v4769;

    // 0x14112e94f: shr rdx, 0x1e
    rdx = t35;

    // 0x14112e953: mov esi, edx
    rsi = t36;

    // 0x14112e955: and esi, ebx
    rsi = t37;

    // 0x14112e959: adc edx, 0
    rdx = t38;

    // 0x14112e95c: mov ecx, edx
    rcx = t38;

    // 0x14112e95e: shl rdx, 0x1e
    rdx = t39;

    // 0x14112e962: or rax, rdx
    rax = t40;

    // 0x14112e965: and ecx, ebx
    rcx = t41;

    // 0x14112e967: shr r9, 0x3c
    r9 = t42;

    // 0x14112e97f: adc r9b, 0
    r9 = t43;

    // 0x14112e983: movzx ecx, r9b
    rcx = t44;

    // 0x14112e987: shl rcx, 0x3c
    rcx = t45;

    // 0x14112e995: and rax, rdx
    rax = t46;

    // 0x14112e998: or rax, rcx
    rax = t47;

    // 0x14112e9a2: mov rcx, rbx
    rcx = v4921;

    // 0x14112e9a5: sub rcx, rax
    rcx = t48;

    // 0x14112e9ab: add r13, rax
    r13 = t49;

    // 0x14112e9ae: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3549;

    // 0x14112e9b5: shr esi, 0x1f
    rsi = t50;

    // 0x14112e9b8: imul rcx, rsi
    rcx = t51;

    // 0x14112e9bc: add r13, rcx
    r13 = t52;

    // 0x14112e9bf: sub r13, r14
    r13 = t53;

    // 0x14112e9c8: sub r13, r8
    r13 = t54;

    // 0x14112e9ce: imul r13, r11
    r13 = v4995;

    // 0x14112e9d2: add r12, r13
    r12 = t55;

    // 0x14112e9ed: mov rax, qword ptr [rbp - 0x40]
    rax = v3348;

    // 0x14112e9f4: mov r14, qword ptr [rbp - 0x58]
    r14 = v3497;

    // 0x14112ea0c: imul r13, r10
    r13 = v5058;

    // 0x14112ea34: mov rdx, rcx
    rdx = v5025;

    // 0x14112ea37: mov r10, rcx
    r10 = v5025;

    // 0x14112ea3a: xor rdx, rax
    rdx = v5091;

    // 0x14112ea41: mov rcx, rdx
    rcx = v5104;

    // 0x14112ea48: mov r9, rdx
    r9 = v5104;

    // 0x14112ea70: mov rbx, r10
    rbx = v5095;

    // 0x14112ea73: xor r10, rdx
    r10 = v5154;

    // 0x14112ea7a: mov rcx, r10
    rcx = v5165;

    // 0x14112ea81: mov rax, r10
    rax = v5165;

    // 0x14112ea88: shr rax, cl
    rax = v5180;

    // 0x14112eaac: mov r9, rbx
    r9 = v5156;

    // 0x14112eab6: xor r9, rdx
    r9 = v5221;

    // 0x14112eabd: mov rcx, r9
    rcx = v5243;

    // 0x14112eac4: mov r15, r9
    r15 = v5243;

    // 0x14112eadc: mov rcx, rax
    rcx = v5201;

    // 0x14112eaf2: mov r15, r14
    r15 = v5038;

    // 0x14112eaf8: imul rdi, qword ptr [rbp - 0x10]
    rdi = v5322;

    // 0x14112eb0f: xor rbx, r9
    rbx = v5350;

    // 0x14112eb16: mov rcx, rbx
    rcx = v5359;

    // 0x14112eb1d: mov r14, rbx
    r14 = v5359;

    // 0x14112eb48: or eax, esi
    rax = t50;

    // 0x14112eb51: imul r12, rax
    r12 = t56;

    // 0x14112eb58: add r11, r12
    r11 = t57;

    // 0x14112eb5b: sub r11, rdi
    r11 = t58;

    // 0x14112eb68: add rax, r11
    rax = t59;

    // 0x14112eb71: mov r10, qword ptr [rbp - 8]
    r10 = v4754;

    // 0x14112eb75: imul rax, r10
    rax = v5483;

    // 0x14112eb79: add r13, rax
    r13 = t60;

    // 0x14112eb8d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3348;

    // 0x14112ebc5: mov r8, rdx
    r8 = v5580;

    // 0x14112ebd2: mov r9, qword ptr [rbp - 0x70]
    r9 = v3588;

    // 0x14112ebd6: mov rdi, r9
    rdi = v5592;

    // 0x14112ebd9: xor rdi, rsi
    rdi = t61;

    // 0x14112ebdc: imul rdi, rsi
    rdi = t62;

    // 0x14112ebe0: mov rcx, rdi
    rcx = v5603;

    // 0x14112ebe3: shr rcx, 0x3c
    rcx = t63;

    // 0x14112ebe7: mov rdx, rdi
    rdx = v5603;

    // 0x14112ebea: shr rdx, 0x20
    rdx = t64;

    // 0x14112ebee: shr rdx, cl
    rdx = t65;

    // 0x14112ebf1: imul rax, r10
    rax = v5562;

    // 0x14112ebff: xor rdx, rdi
    rdx = t66;

    // 0x14112ec02: imul rdx, rsi
    rdx = t67;

    // 0x14112ec10: mov rdi, r9
    rdi = v5592;

    // 0x14112ec13: xor rdi, rsi
    rdi = t68;

    // 0x14112ec16: imul rdi, rsi
    rdi = t69;

    // 0x14112ec1a: mov rcx, rdi
    rcx = v5677;

    // 0x14112ec1d: shr rcx, 0x3c
    rcx = t70;

    // 0x14112ec21: mov rax, rdi
    rax = v5677;

    // 0x14112ec24: shr rax, 0x20
    rax = t71;

    // 0x14112ec28: shr rax, cl
    rax = t72;

    // 0x14112ec2b: xor rax, rdi
    rax = t73;

    // 0x14112ec2e: imul rax, rsi
    rax = t74;

    // 0x14112ec32: xor rax, rdx
    rax = t75;

    // 0x14112ec3f: mov rdi, r9
    rdi = v5592;

    // 0x14112ec42: xor rdi, rsi
    rdi = t76;

    // 0x14112ec45: imul rdi, rsi
    rdi = t77;

    // 0x14112ec49: mov rcx, rdi
    rcx = v5735;

    // 0x14112ec4c: shr rcx, 0x3c
    rcx = t78;

    // 0x14112ec50: mov r8, rdi
    r8 = v5735;

    // 0x14112ec53: shr r8, 0x20
    r8 = t79;

    // 0x14112ec57: shr r8, cl
    r8 = t80;

    // 0x14112ec64: xor rcx, rax
    rcx = t81;

    // 0x14112ec67: xor r8, rdi
    r8 = t82;

    // 0x14112ec6a: imul r8, rsi
    r8 = t83;

    // 0x14112ec6e: xor r8, rdx
    r8 = t84;

    // 0x14112ec7b: xor rsi, r8
    rsi = t85;

    // 0x14112ec88: mov r10, qword ptr [rbp - 0x38]
    r10 = v4596;

    // 0x14112ec8c: mov rdi, r10
    rdi = v5802;

    // 0x14112ec9c: or rsi, rcx
    rsi = t86;

    // 0x14112ec9f: sete al
    rax = t87;

    // 0x14112ecac: mov rdi, r9
    rdi = v5592;

    // 0x14112ecaf: xor rdi, rsi
    rdi = t88;

    // 0x14112ecb2: imul rdi, rsi
    rdi = t89;

    // 0x14112ecb6: mov rcx, rdi
    rcx = v5848;

    // 0x14112ecb9: shr rcx, 0x3c
    rcx = t90;

    // 0x14112ecbd: mov r8, rdi
    r8 = v5848;

    // 0x14112ecc0: shr r8, 0x20
    r8 = t91;

    // 0x14112ecc4: shr r8, cl
    r8 = t92;

    // 0x14112ecc7: xor r8, rdi
    r8 = t93;

    // 0x14112ecca: imul r8, rsi
    r8 = t94;

    // 0x14112ecce: xor r8, rdx
    r8 = t95;

    // 0x14112ece0: sete sil
    rsi = t96;

    // 0x14112ece4: mov r8, rsi
    r8 = v5912;

    // 0x14112ecf1: mov rdi, r9
    rdi = v5592;

    // 0x14112ecf4: xor rdi, rsi
    rdi = t97;

    // 0x14112ecf7: imul rdi, rsi
    rdi = t98;

    // 0x14112ecfb: mov rcx, rdi
    rcx = v5927;

    // 0x14112ecfe: shr rcx, 0x3c
    rcx = t99;

    // 0x14112ed02: mov r9, rdi
    r9 = v5927;

    // 0x14112ed05: shr r9, 0x20
    r9 = t100;

    // 0x14112ed09: shr r9, cl
    r9 = t101;

    // 0x14112ed0c: and r8d, eax
    r8 = t102;

    // 0x14112ed0f: mov r11, r8
    r11 = v5957;

    // 0x14112ed16: xor r9, rdi
    r9 = t103;

    // 0x14112ed19: imul r9, rsi
    r9 = t104;

    // 0x14112ed1d: xor r9, rdx
    r9 = t105;

    // 0x14112ed20: mov r12, r9
    r12 = v5988;

    // 0x14112ed34: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3033;

    // 0x14112ed38: xor rsi, rax
    rsi = v6008;

    // 0x14112ed3f: mov rcx, rsi
    rcx = v6019;

    // 0x14112ed46: mov rdx, rsi
    rdx = v6019;

    // 0x14112ed53: mov r9, rdx
    r9 = v6048;

    // 0x14112ed60: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3484;

    // 0x14112ed67: mov rdi, r14
    rdi = v6059;

    // 0x14112ed6a: xor rdi, rsi
    rdi = t106;

    // 0x14112ed6d: imul rdi, rsi
    rdi = t107;

    // 0x14112ed71: mov rcx, rdi
    rcx = v6070;

    // 0x14112ed74: shr rcx, 0x3c
    rcx = t108;

    // 0x14112ed78: mov rdx, rdi
    rdx = v6070;

    // 0x14112ed7b: shr rdx, 0x20
    rdx = t109;

    // 0x14112ed7f: shr rdx, cl
    rdx = t110;

    // 0x14112ed8a: mov r13, r9
    r13 = v6103;

    // 0x14112ed94: xor rdx, rdi
    rdx = t111;

    // 0x14112ed97: imul rdx, rsi
    rdx = t112;

    // 0x14112eda5: mov rdi, r14
    rdi = v6059;

    // 0x14112eda8: xor rdi, rsi
    rdi = t113;

    // 0x14112edab: imul rdi, rsi
    rdi = t114;

    // 0x14112edaf: mov rcx, rdi
    rcx = v6145;

    // 0x14112edb2: shr rcx, 0x3c
    rcx = t115;

    // 0x14112edb6: mov rax, rdi
    rax = v6145;

    // 0x14112edb9: shr rax, 0x20
    rax = t116;

    // 0x14112edbd: shr rax, cl
    rax = t117;

    // 0x14112edc0: xor rax, rdi
    rax = t118;

    // 0x14112edc3: imul rax, rsi
    rax = t119;

    // 0x14112edc7: xor rdx, rax
    rdx = t120;

    // 0x14112edd4: mov rdi, r14
    rdi = v6059;

    // 0x14112edd7: xor rdi, rsi
    rdi = t121;

    // 0x14112edda: imul rdi, rsi
    rdi = t122;

    // 0x14112edde: mov rcx, rdi
    rcx = v6203;

    // 0x14112ede1: shr rcx, 0x3c
    rcx = t123;

    // 0x14112ede5: mov r8, rdi
    r8 = v6203;

    // 0x14112ede8: shr r8, 0x20
    r8 = t124;

    // 0x14112edec: shr r8, cl
    r8 = t125;

    // 0x14112edf9: xor rcx, rdx
    rcx = t126;

    // 0x14112edfc: xor r8, rdi
    r8 = t127;

    // 0x14112edff: imul r8, rsi
    r8 = t128;

    // 0x14112ee03: xor r8, rax
    r8 = t129;

    // 0x14112ee10: xor rsi, r8
    rsi = t130;

    // 0x14112ee13: or rsi, rcx
    rsi = t131;

    // 0x14112ee20: mov rdi, r14
    rdi = v6059;

    // 0x14112ee23: xor rdi, rdx
    rdi = t132;

    // 0x14112ee26: imul rdi, rdx
    rdi = t133;

    // 0x14112ee2a: mov rcx, rdi
    rcx = v6286;

    // 0x14112ee2d: shr rcx, 0x3c
    rcx = t134;

    // 0x14112ee31: mov r8, rdi
    r8 = v6286;

    // 0x14112ee34: shr r8, 0x20
    r8 = t135;

    // 0x14112ee38: shr r8, cl
    r8 = t136;

    // 0x14112ee3b: xor r8, rdi
    r8 = t137;

    // 0x14112ee3e: imul r8, rdx
    r8 = t138;

    // 0x14112ee42: xor r8, rax
    r8 = t139;

    // 0x14112ee4f: xor rcx, r8
    rcx = t140;

    // 0x14112ee73: add rdx, r12
    rdx = t141;

    // 0x14112ee76: add rdx, r9
    rdx = v6354;

    // 0x14112ee79: imul rdx, r11
    rdx = t142;

    // 0x14112ee81: sub r9, rdx
    r9 = t143;

    // 0x14112ee91: add r15, r9
    r15 = t144;

    // 0x14112ee94: imul r15, qword ptr [rbp - 0x48]
    r15 = v6403;

    // 0x14112ee99: mov r10, rbx
    r10 = v5534;

    // 0x14112ee9f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3393;

    // 0x14112eea9: sub r9, r15
    r9 = t145;

    // 0x14112eeb6: add r13, r9
    r13 = t146;

    // 0x14112eeb9: imul r13, rdi
    r13 = v6449;

    // 0x14112eebd: or rcx, rsi
    rcx = t147;

    // 0x14112eec5: sete cl
    rcx = t148;

    // 0x14112eec8: and ecx, edx
    rcx = t149;

    // 0x14112eeca: mov rbx, rcx
    rbx = v6473;

    // 0x14112eedb: xor r14, rdi
    r14 = t150;

    // 0x14112eede: imul r14, rdi
    r14 = t151;

    // 0x14112eee2: mov rcx, r14
    rcx = v6502;

    // 0x14112eee5: shr rcx, 0x3c
    rcx = t152;

    // 0x14112eee9: mov rsi, r14
    rsi = v6502;

    // 0x14112eeec: shr rsi, 0x20
    rsi = t153;

    // 0x14112eef0: shr rsi, cl
    rsi = t154;

    // 0x14112eef3: xor rsi, r14
    rsi = t155;

    // 0x14112eef6: imul rsi, rdi
    rsi = t156;

    // 0x14112eefa: xor rsi, rax
    rsi = t157;

    // 0x14112eefd: add rsi, r9
    rsi = t158;

    // 0x14112ef00: sub rsi, r13
    rsi = t159;

    // 0x14112ef0d: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5156;

    // 0x14112ef14: mov r14, r8
    r14 = v6567;

    // 0x14112ef17: xor r14, rax
    r14 = v6565;

    // 0x14112ef1e: mov rcx, r14
    rcx = v6578;

    // 0x14112ef25: mov rdi, r14
    rdi = v6578;

    // 0x14112ef39: add r11, rsi
    r11 = t160;

    // 0x14112ef4d: mov r14, r8
    r14 = v6567;

    // 0x14112ef50: xor r14, rsi
    r14 = v6628;

    // 0x14112ef57: mov rcx, r14
    rcx = v6639;

    // 0x14112ef5e: mov rdx, r14
    rdx = v6639;

    // 0x14112ef7f: mov rax, qword ptr [rbp - 0x90]
    rax = v5279;

    // 0x14112ef96: imul r11, rbx
    r11 = t161;

    // 0x14112ef9d: mov r10, qword ptr [rbp - 8]
    r10 = v4754;

    // 0x14112efa4: lea rax, [r11 + r13]
    rax = t162;

    // 0x14112efac: mov rsi, r9
    rsi = v6439;

    // 0x14112efaf: sub rsi, rax
    rsi = t163;

    // 0x14112efbc: add rdi, rsi
    rdi = t164;

    // 0x14112efc6: imul rdi, rax
    rdi = v6753;

    // 0x14112efda: mov rax, r8
    rax = v6567;

    // 0x14112efdd: xor rax, r14
    rax = v6787;

    // 0x14112efe4: mov rcx, rax
    rcx = v6798;

    // 0x14112efeb: mov r12, rax
    r12 = v6798;

    // 0x14112eff2: shr r12, cl
    r12 = v6813;

    // 0x14112f014: mov r12, rcx
    r12 = v6869;

    // 0x14112f021: mov r14, r8
    r14 = v6567;

    // 0x14112f024: xor r14, r10
    r14 = v6873;

    // 0x14112f02b: mov rcx, r14
    rcx = v6884;

    // 0x14112f032: mov rax, r14
    rax = v6884;

    // 0x14112f053: add r9, rax
    r9 = t165;

    // 0x14112f056: sub r9, r13
    r9 = t166;

    // 0x14112f059: sub r9, r11
    r9 = t167;

    // 0x14112f05c: sub r9, rdi
    r9 = t168;

    // 0x14112f069: add rax, r9
    rax = t169;

    // 0x14112f06c: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5427;

    // 0x14112f070: and edx, dword ptr [rbp - 8]
    rdx = t170;

    // 0x14112f07e: sub rsi, rdi
    rsi = t171;

    // 0x14112f081: sub rsi, rax
    rsi = v7018;

    // 0x14112f08e: add rcx, rsi
    rcx = t172;

    // 0x14112f091: mov rsi, qword ptr [rbp - 0x88]
    rsi = v5806;

    // 0x14112f098: add rsi, qword ptr [rbp - 0x100]
    rsi = v3432;

    // 0x14112f09f: add rsi, qword ptr [rbp - 0x28]
    rsi = t173;

    // 0x14112f0a3: add rsi, r15
    rsi = t174;

    // 0x14112f0a6: add rsi, qword ptr [rbp - 0x80]
    rsi = t175;

    // 0x14112f0aa: add rsi, rdi
    rsi = t176;

    // 0x14112f0ad: add rsi, rax
    rsi = v7078;

    // 0x14112f0ba: add rax, rsi
    rax = t177;

    // 0x14112f0bd: imul rcx, rdx
    rcx = t178;

    // 0x14112f0c1: mov r11, rdx
    r11 = v6996;

    // 0x14112f0c8: add rax, rcx
    rax = t179;

    // 0x14112f0d2: mov rax, qword ptr [rbp - 0x40]
    rax = v3348;

    // 0x14112f0de: mov rax, qword ptr [rbp - 0x18]
    rax = v4873;

    // 0x14112f0e5: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3445;

    // 0x14112f0ec: sub r10, rax
    r10 = v7168;

    // 0x14112f0ef: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6473;

    // 0x14112f0f3: or rcx, qword ptr [rbp - 0x30]
    rcx = t180;

    // 0x14112f0fb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3354;

    // 0x14112f0ff: or rdx, qword ptr [rbp - 0x58]
    rdx = t181;

    // 0x14112f103: or rdx, rcx
    rdx = t182;

    // 0x14112f106: or rdx, qword ptr [rbp - 0x38]
    rdx = v7207;

    // 0x14112f10e: mov rcx, rdx
    rcx = v7214;

    // 0x14112f111: imul rcx, r10
    rcx = t183;

    // 0x14112f115: mov r9, r8
    r9 = v6567;

    // 0x14112f12e: mov rdi, r9
    rdi = v7238;

    // 0x14112f14e: mov rdi, r9
    rdi = v7238;

    // 0x14112f170: sub rdx, rax
    rdx = v7353;

    // 0x14112f176: add rax, rcx
    rax = v7234;

    // 0x14112f179: sub rdx, rcx
    rdx = t184;

    // 0x14112f17c: mov rsi, r10
    rsi = v7170;

    // 0x14112f17f: sub rsi, rcx
    rsi = t185;

    // 0x14112f182: imul rdx, qword ptr [rbp - 0x10]
    rdx = v7384;

    // 0x14112f187: add rax, rdx
    rax = t186;

    // 0x14112f18a: sub rsi, rdx
    rsi = t187;

    // 0x14112f18d: or r11, r12
    r11 = v7108;

    // 0x14112f194: imul rsi, r11
    rsi = t188;

    // 0x14112f198: add rsi, rax
    rsi = t189;

    // 0x14112f1a2: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3588;

    // 0x14112f1a6: mov ecx, edx
    rcx = t190;

    // 0x14112f1a8: mov r11, qword ptr [rbp - 0x98]
    r11 = v3575;

    // 0x14112f1af: and ecx, r11d
    rcx = t191;

    // 0x14112f1b2: add ecx, ecx
    rcx = t192;

    // 0x14112f1b4: lea r14d, [rdx + r11]
    r14 = t193;

    // 0x14112f1b8: mov r10, rdx
    r10 = v7463;

    // 0x14112f1bb: mov esi, r14d
    rsi = t193;

    // 0x14112f1be: sub r14d, ecx
    r14 = t194;

    // 0x14112f1c1: mov r8, rdx
    r8 = v7463;

    // 0x14112f1c4: shr r8, 0x14
    r8 = t195;

    // 0x14112f1c8: mov rcx, r11
    rcx = v7468;

    // 0x14112f1cb: shr rcx, 0x14
    rcx = t196;

    // 0x14112f1cf: and r8d, ecx
    r8 = t197;

    // 0x14112f1d2: mov edi, r11d
    rdi = t198;

    // 0x14112f1da: and edi, ebx
    rdi = t199;

    // 0x14112f1dc: and esi, ebx
    rsi = t200;

    // 0x14112f1de: and r14d, ebx
    r14 = t201;

    // 0x14112f1e1: mov rcx, rdx
    rcx = v7463;

    // 0x14112f1e4: shr rcx, 0x15
    rcx = t202;

    // 0x14112f1e8: mov rdx, r11
    rdx = v7468;

    // 0x14112f1eb: shr rdx, 0x15
    rdx = t203;

    // 0x14112f1ef: lea r9d, [rcx + rdx]
    r9 = t204;

    // 0x14112f1f3: and edx, ebx
    rdx = t205;

    // 0x14112f1f9: seta bl
    rbx = t206;

    // 0x14112f201: seta dil
    rdi = t207;

    // 0x14112f205: add r9d, ebx
    r9 = t208;

    // 0x14112f208: mov eax, r9d
    rax = t208;

    // 0x14112f20b: sub r9d, r8d
    r9 = t209;

    // 0x14112f20e: sub r9d, edi
    r9 = t210;

    // 0x14112f211: mov r15d, r9d
    r15 = t210;

    // 0x14112f214: shl r9, 0x15
    r9 = t211;

    // 0x14112f218: or r14, r9
    r14 = t212;

    // 0x14112f21b: mov r9, r10
    r9 = v7490;

    // 0x14112f21e: shr r9, 0x29
    r9 = t213;

    // 0x14112f222: mov rsi, r11
    rsi = v7468;

    // 0x14112f225: shr rsi, 0x29
    rsi = t214;

    // 0x14112f229: and r9d, esi
    r9 = t215;

    // 0x14112f22c: mov r13, r9
    r13 = v7685;

    // 0x14112f23c: and eax, r9d
    rax = t216;

    // 0x14112f23f: and r15d, r9d
    r15 = t217;

    // 0x14112f242: mov rsi, r11
    rsi = v7468;

    // 0x14112f245: shr rsi, 0x2a
    rsi = t218;

    // 0x14112f249: mov r12, r10
    r12 = v7490;

    // 0x14112f24c: shr r12, 0x2a
    r12 = t219;

    // 0x14112f254: add r12d, esi
    r12 = t220;

    // 0x14112f257: and esi, r9d
    rsi = t221;

    // 0x14112f25f: seta r10b
    r10 = t222;

    // 0x14112f269: add ecx, ebx
    rcx = t223;

    // 0x14112f273: sete dl
    rdx = t224;

    // 0x14112f276: mov ecx, edx
    rcx = t225;

    // 0x14112f278: and ecx, ebx
    rcx = t226;

    // 0x14112f27a: or ecx, r10d
    rcx = t227;

    // 0x14112f283: seta r9b
    r9 = t228;

    // 0x14112f28a: add r8d, edi
    r8 = t229;

    // 0x14112f28d: neg r8d
    r8 = t230;

    // 0x14112f29a: sete r15b
    r15 = t231;

    // 0x14112f29e: mov r8d, r15d
    r8 = t232;

    // 0x14112f2a1: and r8d, edi
    r8 = t233;

    // 0x14112f2a4: or r8d, r9d
    r8 = t234;

    // 0x14112f2a7: add r12d, ecx
    r12 = t235;

    // 0x14112f2aa: mov edi, r12d
    rdi = t235;

    // 0x14112f2ad: sub r12d, r13d
    r12 = t236;

    // 0x14112f2b0: sub r12d, r8d
    r12 = t237;

    // 0x14112f2b3: mov r13d, r12d
    r13 = t237;

    // 0x14112f2b6: shl r12, 0x2a
    r12 = t238;

    // 0x14112f2c4: and r14, rbx
    r14 = t239;

    // 0x14112f2c7: or r14, r12
    r14 = t240;

    // 0x14112f2ca: mov r12, r11
    r12 = v7468;

    // 0x14112f2cd: shr r12, 0x3f
    r12 = t241;

    // 0x14112f2d1: mov rax, qword ptr [rbp - 0x70]
    rax = v3588;

    // 0x14112f2d5: mov rbx, rax
    rbx = v7977;

    // 0x14112f2d8: shr rbx, 0x3f
    rbx = t242;

    // 0x14112f2dc: xor r12d, ebx
    r12 = t243;

    // 0x14112f2df: shr r11, 0x3e
    r11 = t244;

    // 0x14112f2e3: shr rax, 0x3e
    rax = t245;

    // 0x14112f2e7: and r11d, eax
    r11 = t246;

    // 0x14112f2ea: xor r11d, r12d
    r11 = t247;

    // 0x14112f2f2: and edi, eax
    rdi = t248;

    // 0x14112f2f4: and r13d, eax
    r13 = t249;

    // 0x14112f2f9: seta bl
    rbx = t250;

    // 0x14112f2fc: and dl, byte ptr [rbp - 0xdc]
    rdx = t251;

    // 0x14112f302: or r10b, dl
    r10 = t252;

    // 0x14112f305: add ecx, dword ptr [rbp - 0x78]
    rcx = t253;

    // 0x14112f30e: sete cl
    rcx = t254;

    // 0x14112f311: and cl, r10b
    rcx = t255;

    // 0x14112f314: or cl, bl
    rcx = t256;

    // 0x14112f316: xor cl, r11b
    rcx = t257;

    // 0x14112f31c: seta dl
    rdx = t258;

    // 0x14112f31f: and r15b, byte ptr [rbp - 0x1c]
    r15 = t259;

    // 0x14112f323: or r9b, r15b
    r9 = t260;

    // 0x14112f326: add r8d, dword ptr [rbp - 0x110]
    r8 = t261;

    // 0x14112f32d: neg r8d
    r8 = t262;

    // 0x14112f337: sete bl
    rbx = t263;

    // 0x14112f33a: and bl, r9b
    rbx = t264;

    // 0x14112f33d: or bl, dl
    rbx = t265;

    // 0x14112f33f: xor bl, cl
    rbx = t266;

    // 0x14112f341: movzx ecx, bl
    rcx = t267;

    // 0x14112f344: shl rcx, 0x3f
    rcx = t268;

    // 0x14112f348: btr r14, 0x3f
    r14 = t269;

    // 0x14112f34d: or r14, rcx
    r14 = t270;

    // 0x14112f350: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6421;

    // 0x14112f358: or rdx, qword ptr [rbp - 0x68]
    rdx = t271;

    // 0x14112f35c: mov rax, qword ptr [rbp - 0xc0]
    rax = v3458;

    // 0x14112f363: sub rax, r14
    rax = t272;

    // 0x14112f366: or rdx, qword ptr [rbp - 0x48]
    rdx = t273;

    // 0x14112f36a: or rdx, qword ptr [rbp - 8]
    rdx = t274;

    // 0x14112f36e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5957;

    // 0x14112f372: or rcx, qword ptr [rbp - 0x38]
    rcx = v8240;

    // 0x14112f376: or rcx, rdx
    rcx = t275;

    // 0x14112f380: mov rsi, rdx
    rsi = v8233;

    // 0x14112f387: imul rax, rcx
    rax = t276;

    // 0x14112f38b: add rax, r14
    rax = t277;

    // 0x14112f3a3: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3471;

    // 0x14112f3c7: imul rcx, rsi
    rcx = t278;

    // 0x14112f3cb: add rdx, rcx
    rdx = t279;

    // 0x14112f3d2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4873;

    // 0x14112f3d8: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3484;

    // 0x14112f3df: or eax, r14d
    rax = t280;

    // 0x14112f3e2: lea edx, [rsi + r14]
    rdx = t281;

    // 0x14112f3e6: mov edi, edx
    rdi = t281;

    // 0x14112f3f3: and edi, ecx
    rdi = t282;

    // 0x14112f3fc: mov rcx, r14
    rcx = v8369;

    // 0x14112f3ff: shr rcx, 0x15
    rcx = t283;

    // 0x14112f403: mov r13, rsi
    r13 = v8365;

    // 0x14112f406: mov r10, rsi
    r10 = v8365;

    // 0x14112f412: lea r8d, [rcx + r13]
    r8 = t284;

    // 0x14112f416: or r13d, ecx
    r13 = t285;

    // 0x14112f41d: seta bl
    rbx = t286;

    // 0x14112f425: seta r9b
    r9 = t287;

    // 0x14112f429: add r8d, ebx
    r8 = t288;

    // 0x14112f42c: mov edi, ebx
    rdi = t289;

    // 0x14112f42e: mov r12d, r8d
    r12 = t288;

    // 0x14112f431: sub r8d, r13d
    r8 = t290;

    // 0x14112f434: sub r8d, r9d
    r8 = t291;

    // 0x14112f437: mov ebx, r8d
    rbx = t291;

    // 0x14112f43a: shl r8, 0x15
    r8 = t292;

    // 0x14112f43e: or rdx, r8
    rdx = v8528;

    // 0x14112f446: and r12d, eax
    r12 = t293;

    // 0x14112f449: and ebx, eax
    rbx = t294;

    // 0x14112f44b: shr r14, 0x2a
    r14 = t295;

    // 0x14112f44f: mov r8, r10
    r8 = v8431;

    // 0x14112f463: lea eax, [r8 + r14]
    rax = t296;

    // 0x14112f467: or r8d, r14d
    r8 = t297;

    // 0x14112f470: seta r15b
    r15 = t298;

    // 0x14112f474: mov r10d, edi
    r10 = t289;

    // 0x14112f47a: add ecx, edi
    rcx = t299;

    // 0x14112f484: sete dil
    rdi = t300;

    // 0x14112f488: mov esi, edi
    rsi = t301;

    // 0x14112f48a: and esi, r10d
    rsi = t302;

    // 0x14112f48d: or esi, r15d
    rsi = t303;

    // 0x14112f496: seta r11b
    r11 = t304;

    // 0x14112f49e: add r13d, r9d
    r13 = t305;

    // 0x14112f4a1: neg r13d
    r13 = t306;

    // 0x14112f4ad: sete bl
    rbx = t307;

    // 0x14112f4b0: mov r13d, ebx
    r13 = t308;

    // 0x14112f4b3: and r13d, r9d
    r13 = t309;

    // 0x14112f4b6: or r13d, r11d
    r13 = t310;

    // 0x14112f4b9: add eax, esi
    rax = t311;

    // 0x14112f4bb: mov r9d, eax
    r9 = t311;

    // 0x14112f4be: sub eax, r8d
    rax = t312;

    // 0x14112f4c1: sub eax, r13d
    rax = t313;

    // 0x14112f4c4: mov r10d, eax
    r10 = t313;

    // 0x14112f4c7: shl rax, 0x2a
    rax = t314;

    // 0x14112f4d5: and rdx, r12
    rdx = t315;

    // 0x14112f4d8: or rdx, rax
    rdx = t316;

    // 0x14112f4db: mov rax, qword ptr [rbp - 0x18]
    rax = v4873;

    // 0x14112f4e3: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3484;

    // 0x14112f4ea: shr r12, 0x3f
    r12 = t317;

    // 0x14112f4ee: mov ecx, r12d
    rcx = t318;

    // 0x14112f4f1: xor cl, al
    rcx = t319;

    // 0x14112f4f3: or r12b, al
    r12 = v8815;

    // 0x14112f4f6: xor r12b, cl
    r12 = t320;

    // 0x14112f4fe: and r9d, eax
    r9 = t321;

    // 0x14112f501: and r10d, eax
    r10 = t322;

    // 0x14112f50b: seta al
    rax = t323;

    // 0x14112f50e: and dil, byte ptr [rbp - 0x1c]
    rdi = t324;

    // 0x14112f512: or r15b, dil
    r15 = t325;

    // 0x14112f515: add esi, r14d
    rsi = t326;

    // 0x14112f51e: sete cl
    rcx = t327;

    // 0x14112f521: and cl, r15b
    rcx = t328;

    // 0x14112f524: or cl, al
    rcx = t329;

    // 0x14112f526: xor cl, r12b
    rcx = t330;

    // 0x14112f52c: seta al
    rax = t331;

    // 0x14112f52f: and bl, byte ptr [rbp - 0x78]
    rbx = t332;

    // 0x14112f532: or r11b, bl
    r11 = t333;

    // 0x14112f535: add r13d, r8d
    r13 = t334;

    // 0x14112f538: neg r13d
    r13 = t335;

    // 0x14112f542: sete bl
    rbx = t336;

    // 0x14112f545: and bl, r11b
    rbx = t337;

    // 0x14112f548: or bl, al
    rbx = t338;

    // 0x14112f54a: xor bl, cl
    rbx = t339;

    // 0x14112f54c: movzx eax, bl
    rax = t340;

    // 0x14112f54f: shl rax, 0x3f
    rax = t341;

    // 0x14112f553: btr rdx, 0x3f
    rdx = t342;

    // 0x14112f558: or rdx, rax
    rdx = t343;

    // 0x14112f55b: mov rax, qword ptr [rbp - 0xc8]
    rax = v3523;

    // 0x14112f562: sub rax, rdx
    rax = t344;

    // 0x14112f565: mov rdi, qword ptr [rbp - 0x98]
    rdi = v8249;

    // 0x14112f56c: imul rax, rdi
    rax = t345;

    // 0x14112f570: add rax, rdx
    rax = t346;

    // 0x14112f584: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3348;

    // 0x14112f58b: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2944;

    // 0x14112f5af: imul rcx, rdi
    rcx = t347;

    // 0x14112f5b3: mov rdx, rdi
    rdx = v9030;

    // 0x14112f5b6: add r8, rcx
    r8 = t348;

    // 0x14112f5bd: mov rax, qword ptr [rbp - 0x140]
    rax = v4430;

    // 0x14112f5c8: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4402;

    // 0x14112f5df: mov rax, qword ptr [rbp - 0x148]
    rax = v4493;

    // 0x14112f607: btr rcx, 0x3f
    rcx = v9166;

    // 0x14112f60c: or rcx, rax
    rcx = v9200;

    // 0x14112f60f: mov rax, qword ptr [rbp - 0xd0]
    rax = v3536;

    // 0x14112f616: sub rax, rcx
    rax = t349;

    // 0x14112f619: imul rax, rdx
    rax = t350;

    // 0x14112f61d: add rax, rcx
    rax = t351;

    // 0x14112f634: mov r8, rsi
    r8 = v9057;

    // 0x14112f637: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3549;

    // 0x14112f63e: sub rdx, rax
    rdx = t352;

    // 0x14112f64b: add rdx, rcx
    rdx = t353;

    // 0x14112f64e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3354;

    // 0x14112f652: imul rdi, rdx
    rdi = v9265;

    // 0x14112f656: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3614;

    // 0x14112f65d: sub rsi, rdi
    rsi = t354;

    // 0x14112f660: sub rsi, rax
    rsi = t355;

    // 0x14112f663: add rsi, rcx
    rsi = t356;

    // 0x14112f666: imul rsi, qword ptr [rbp - 0x28]
    rsi = t357;

    // 0x14112f66b: mov rcx, qword ptr [rbp - 8]
    rcx = v7422;

    // 0x14112f66f: or rcx, qword ptr [rbp - 0x10]
    rcx = t358;

    // 0x14112f673: sub rdx, rdi
    rdx = t359;

    // 0x14112f676: sub rdx, rsi
    rdx = t360;

    // 0x14112f679: imul rdx, rcx
    rdx = t361;

    // 0x14112f67d: add rdi, rax
    rdi = t362;

    // 0x14112f680: add rdi, rsi
    rdi = t363;

    // 0x14112f68d: add rsi, rdi
    rsi = t364;

    // 0x14112f690: add rsi, rdx
    rsi = t365;

    // 0x14112f6a0: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3562;

    // 0x14112f6a7: sub rdx, rax
    rdx = t366;

    // 0x14112f6b4: add rcx, rdx
    rcx = t367;

    // 0x14112f6b7: imul rcx, qword ptr [rbp - 0x30]
    rcx = t368;

    // 0x14112f6c9: add r8, rcx
    r8 = t369;

    // 0x14112f6cc: mov rax, qword ptr [rbp - 0xd8]
    rax = v3601;

    // 0x14112f6d3: mov r12, qword ptr [rbp - 0xe8]
    r12 = v5156;

    // 0x14112f6da: sub rax, r12
    rax = v9423;

    // 0x14112f6e4: mov r14, qword ptr [rbp - 0x80]
    r14 = v7214;

    // 0x14112f6e8: imul r14, rax
    r14 = t370;

    // 0x14112f6ec: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3588;

    // 0x14112f6f0: mov r10d, edx
    r10 = t371;

    // 0x14112f6f9: and r10d, r9d
    r10 = t372;

    // 0x14112f6fc: mov eax, edx
    rax = t373;

    // 0x14112f6fe: and eax, 0xa927505
    rax = t374;

    // 0x14112f703: add eax, eax
    rax = t375;

    // 0x14112f705: lea r11d, [rdx + 0x2a927505]
    r11 = t376;

    // 0x14112f70c: and r11d, r9d
    r11 = t377;

    // 0x14112f70f: neg eax
    rax = t378;

    // 0x14112f711: lea edi, [rdx + rax]
    rdi = t379;

    // 0x14112f714: add edi, 0x2a927505
    rdi = t380;

    // 0x14112f71a: and edi, r9d
    rdi = t381;

    // 0x14112f71d: mov rcx, rdx
    rcx = v9452;

    // 0x14112f720: shr rcx, 0x1e
    rcx = t382;

    // 0x14112f724: mov ebx, ecx
    rbx = t383;

    // 0x14112f726: and ebx, r9d
    rbx = t384;

    // 0x14112f72f: mov r9, rdx
    r9 = v9452;

    // 0x14112f732: shr r9, 0x1d
    r9 = t385;

    // 0x14112f736: and r9d, 0x1c352e07
    r9 = t386;

    // 0x14112f742: seta al
    rax = t387;

    // 0x14112f748: adc ecx, 0xe1a9703
    rcx = t388;

    // 0x14112f758: mov r11, qword ptr [rbp - 0x138]
    r11 = v5513;

    // 0x14112f75f: mov r13, qword ptr [rbp - 0x130]
    r13 = v5636;

    // 0x14112f76a: mov r10d, ecx
    r10 = t388;

    // 0x14112f76d: sub r10d, r9d
    r10 = t389;

    // 0x14112f770: sub r10d, eax
    r10 = t390;

    // 0x14112f773: mov r11d, r10d
    r11 = t390;

    // 0x14112f776: shl r10, 0x1e
    r10 = t391;

    // 0x14112f77a: or rdi, r10
    rdi = t392;

    // 0x14112f77d: and r11d, r15d
    r11 = t393;

    // 0x14112f780: and ecx, r15d
    rcx = t394;

    // 0x14112f783: mov r10, rdx
    r10 = v9452;

    // 0x14112f786: shr r10, 0x3c
    r10 = t395;

    // 0x14112f78a: shr rdx, 0x3b
    rdx = t396;

    // 0x14112f78e: and dl, 2
    rdx = t397;

    // 0x14112f794: seta r11b
    r11 = t398;

    // 0x14112f798: add r9d, eax
    r9 = t399;

    // 0x14112f79b: neg r9d
    r9 = t400;

    // 0x14112f7a5: sete r9b
    r9 = t401;

    // 0x14112f7a9: and al, r9b
    rax = t402;

    // 0x14112f7ac: or al, r11b
    rax = t403;

    // 0x14112f7af: or al, dl
    rax = t404;

    // 0x14112f7b3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v2673;

    // 0x14112f7ba: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7121;

    // 0x14112f7c4: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7444;

    // 0x14112f7cf: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8284;

    // 0x14112f7da: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8346;

    // 0x14112f7e2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v9036;

    // 0x14112f7f0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9102;

    // 0x14112f7fb: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9223;

    // 0x14112f817: mov r8, rcx
    r8 = v9758;

    // 0x14112f81a: adc r10b, 0
    r10 = t405;

    // 0x14112f81e: sub r10b, al
    r10 = t406;

    // 0x14112f82b: and rdi, rax
    rdi = t407;

    // 0x14112f82e: add r10b, 9
    r10 = t408;

    // 0x14112f832: movzx eax, r10b
    rax = t409;

    // 0x14112f836: shl rax, 0x3c
    rax = t410;

    // 0x14112f83a: sub rdi, r12
    rdi = v9893;

    // 0x14112f83d: add rdi, rax
    rdi = t411;

    // 0x14112f840: lea rax, [r14 + r12]
    rax = v9448;

    // 0x14112f844: sub rdi, r14
    rdi = t412;

    // 0x14112f847: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9427;

    // 0x14112f84e: sub rcx, r14
    rcx = t413;

    // 0x14112f851: mov r11, qword ptr [rbp - 0x10]
    r11 = v6761;

    // 0x14112f855: imul rdi, r11
    rdi = v9937;

    // 0x14112f859: add rax, rdi
    rax = t414;

    // 0x14112f85c: sub rcx, rdi
    rcx = t415;

    // 0x14112f85f: mov r14, qword ptr [rbp - 8]
    r14 = v7422;

    // 0x14112f863: imul rcx, r14
    rcx = t416;

    // 0x14112f867: add rcx, rax
    rcx = t417;

    // 0x14112f87b: add rax, qword ptr [rbp - 0x128]
    rax = t418;

    // 0x14112f882: mov r9, qword ptr [rbp - 0x58]
    r9 = v5957;

    // 0x14112f886: imul rax, r9
    rax = t419;

    // 0x14112f88a: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6103;

    // 0x14112f891: sub rdx, rax
    rdx = t420;

    // 0x14112f89e: add rcx, rdx
    rcx = t421;

    // 0x14112f8a1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3354;

    // 0x14112f8a5: imul rcx, rsi
    rcx = v10030;

    // 0x14112f8a9: add rcx, rax
    rcx = t422;

    // 0x14112f8ac: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6933;

    // 0x14112f8b3: sub rdx, rcx
    rdx = t423;

    // 0x14112f8c0: add rax, rdx
    rax = t424;

    // 0x14112f8cb: add rax, rcx
    rax = v10044;

    // 0x14112f8d8: sub rcx, rax
    rcx = t425;

    // 0x14112f8db: imul rcx, qword ptr [rbp - 0x50]
    rcx = t426;

    // 0x14112f8e0: add rax, qword ptr [rbp - 0x100]
    rax = t427;

    // 0x14112f8f1: add rdx, rax
    rdx = t428;

    // 0x14112f8f4: add rdx, rcx
    rdx = t429;

    // 0x14112f910: mov rax, qword ptr [rbp - 0x38]
    rax = v4596;

    // 0x14112f930: add rax, rdi
    rax = v10159;

    // 0x14112f933: imul rax, r9
    rax = t430;

    // 0x14112f937: sub rdi, rax
    rdi = t431;

    // 0x14112f944: add rcx, rdi
    rcx = t432;

    // 0x14112f947: imul rcx, rsi
    rcx = v10183;

    // 0x14112f94b: sub rdi, rcx
    rdi = t433;

    // 0x14112f958: add rdx, rdi
    rdx = t434;

    // 0x14112f95b: imul rdx, qword ptr [rbp - 0x28]
    rdx = t435;

    // 0x14112f960: sub rdi, rdx
    rdi = t436;

    // 0x14112f96d: add rsi, rdi
    rsi = t437;

    // 0x14112f970: imul rsi, r11
    rsi = v10227;

    // 0x14112f974: sub rdi, rsi
    rdi = t438;

    // 0x14112f977: mov r9, rdi
    r9 = v10239;

    // 0x14112f984: add rdi, r9
    rdi = t439;

    // 0x14112f987: imul rdi, r14
    rdi = t440;

    // 0x14112f98b: mov r9, r10
    r9 = v10151;

    // 0x14112f98e: add r9, qword ptr [rbp - 0xb8]
    r9 = v3510;

    // 0x14112f995: add r9, rax
    r9 = t441;

    // 0x14112f998: add r9, rcx
    r9 = t442;

    // 0x14112f99b: add r9, rdx
    r9 = t443;

    // 0x14112f99e: add r9, rsi
    r9 = t444;

    // 0x14112f9a1: add r9, rdi
    r9 = t445;

    // 0x14112f9ae: add rax, r9
    rax = t446;

    // 0x14112f9b1: add rax, rbx
    rax = t447;

    // 0x14112f9b4: mov r12, r8
    r12 = v9873;

    // 0x14112f9be: pop rbp
    rbp = v2057;

    // 0x140450966: mov rsp, r12
    rsp = v10331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9773;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9786;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9799;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9812;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9825;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9838;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9364;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9415;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9983;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400ea8fb: mov rdi, rcx
    rdi = v10359;

    // 0x1400ea908: mov r15, rdx
    r15 = v10415;

    // 0x1400ea90b: imul r15, rax
    r15 = t448;

    // 0x1400ea90f: mov r8, r15
    r8 = v10523;

    // 0x1400ea912: shr r8, 0x20
    r8 = t449;

    // 0x1400ea916: mov rcx, r15
    rcx = v10523;

    // 0x1400ea919: shr rcx, 0x3c
    rcx = t450;

    // 0x1400ea91d: shr r8, cl
    r8 = t451;

    // 0x1400ea933: xor r15, r8
    r15 = t452;

    // 0x1400ea936: imul r15, rax
    r15 = t453;

    // 0x1400ea93a: xor r15, rdx
    r15 = t454;

    // 0x1400ea947: movabs rsi, 0xffffffffffff
    rsi = 0xffffffffffff;

    // 0x1400ea951: lea r14, [rdi + 0x48]
    r14 = t455;

    // 0x1400ea95f: imul rax, r15
    rax = t456;

    // 0x1400ea96a: neg rax
    rax = t457;

    // 0x1400ea97b: imul rax, r15
    rax = t458;

    // 0x1400ea986: neg rax
    rax = t459;

    // 0x1400ea989: mov rax, qword ptr [r8 + rax]
    rax = 0x0;

    // 0x1400ea997: imul r8, r15
    r8 = t460;

    // 0x1400ea9a5: xor rbx, rdx
    rbx = t461;

    // 0x1400ea9a8: xor rbx, r8
    rbx = t462;

    // 0x1400ea9ab: mov r9, rcx
    r9 = v10609;

    // 0x1400ea9ae: and r9, rsi
    r9 = 0x0;

    // 0x1400ea9b1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400ea9b5: imul r12, r15
    r12 = t463;

    // 0x1400ea9c0: sub r10, r12
    r10 = t464;

    // 0x1400ea9c3: mov rdx, rax
    rdx = v10627;

    // 0x1400ea9c6: mov r8, rbx
    r8 = v10644;

    // 0x1400ea9c9: call r10
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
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
    *(uint8_t*)0x7fff001fee77 = t472;
    *(uint8_t*)0x7fff001fee76 = t473;
    *(uint8_t*)0x7fff001fee75 = t474;
    *(uint8_t*)0x7fff001fee74 = t475;
    *(uint8_t*)0x7fff001fee73 = t476;
    *(uint8_t*)0x7fff001fee72 = t477;
    *(uint8_t*)0x7fff001fee71 = t478;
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
    *(uint8_t*)0x7fff001fee97 = t479;
    *(uint8_t*)0x7fff001fee96 = t480;
    *(uint8_t*)0x7fff001fee95 = t481;
    *(uint8_t*)0x7fff001fee94 = t482;
    *(uint8_t*)0x7fff001fee93 = t483;
    *(uint8_t*)0x7fff001fee92 = t484;
    *(uint8_t*)0x7fff001fee91 = t485;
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
    *(uint8_t*)0x7fff001feecf = t486;
    *(uint8_t*)0x7fff001feece = t487;
    *(uint8_t*)0x7fff001feecd = t488;
    *(uint8_t*)0x7fff001feecc = t489;
    *(uint8_t*)0x7fff001feecb = t490;
    *(uint8_t*)0x7fff001feeca = t491;
    *(uint8_t*)0x7fff001feec9 = t492;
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
    *(uint8_t*)0x7fff001fee27 = t493;
    *(uint8_t*)0x7fff001fee26 = t494;
    *(uint8_t*)0x7fff001fee25 = t495;
    *(uint8_t*)0x7fff001fee24 = t496;
    *(uint8_t*)0x7fff001fee23 = t497;
    *(uint8_t*)0x7fff001fee22 = t498;
    *(uint8_t*)0x7fff001fee21 = t499;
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
    *(uint8_t*)0x7fff001fef2f = t500;
    *(uint8_t*)0x7fff001fef2e = t501;
    *(uint8_t*)0x7fff001fef2d = t502;
    *(uint8_t*)0x7fff001fef2c = t503;
    *(uint8_t*)0x7fff001fef2b = t504;
    *(uint8_t*)0x7fff001fef2a = t505;
    *(uint8_t*)0x7fff001fef29 = t506;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t507;
    *(uint8_t*)0x7fff001fef3e = t508;
    *(uint8_t*)0x7fff001fef3d = t509;
    *(uint8_t*)0x7fff001fef3c = t510;
    *(uint8_t*)0x7fff001fef3b = t511;
    *(uint8_t*)0x7fff001fef3a = t512;
    *(uint8_t*)0x7fff001fef39 = t513;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t514;
    *(uint8_t*)0x7fff001fef46 = t515;
    *(uint8_t*)0x7fff001fef45 = t516;
    *(uint8_t*)0x7fff001fef44 = t517;
    *(uint8_t*)0x7fff001fef43 = t518;
    *(uint8_t*)0x7fff001fef42 = t519;
    *(uint8_t*)0x7fff001fef41 = t520;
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
    *(uint8_t*)0x7fff001fef67 = t521;
    *(uint8_t*)0x7fff001fef66 = t522;
    *(uint8_t*)0x7fff001fef65 = t523;
    *(uint8_t*)0x7fff001fef64 = t524;
    *(uint8_t*)0x7fff001fef63 = t525;
    *(uint8_t*)0x7fff001fef62 = t526;
    *(uint8_t*)0x7fff001fef61 = t527;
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
    *(uint8_t*)0x7fff001fef97 = t528;
    *(uint8_t*)0x7fff001fef96 = t529;
    *(uint8_t*)0x7fff001fef95 = t530;
    *(uint8_t*)0x7fff001fef94 = t531;
    *(uint8_t*)0x7fff001fef93 = t532;
    *(uint8_t*)0x7fff001fef92 = t533;
    *(uint8_t*)0x7fff001fef91 = t534;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t535;
    *(uint8_t*)0x7fff001fef9e = t536;
    *(uint8_t*)0x7fff001fef9d = t537;
    *(uint8_t*)0x7fff001fef9c = t538;
    *(uint8_t*)0x7fff001fef9b = t539;
    *(uint8_t*)0x7fff001fef9a = t540;
    *(uint8_t*)0x7fff001fef99 = t541;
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
    *(uint8_t*)0x7fff001fefb7 = t542;
    *(uint8_t*)0x7fff001fefb6 = t543;
    *(uint8_t*)0x7fff001fefb5 = t544;
    *(uint8_t*)0x7fff001fefb4 = t545;
    *(uint8_t*)0x7fff001fefb3 = t546;
    *(uint8_t*)0x7fff001fefb2 = t547;
    *(uint8_t*)0x7fff001fefb1 = t548;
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
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140426010: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141579936: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141579944: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141579959: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14112e350: push rbp
    *(uint8_t*)0x7fff001fee37 = t521;
    *(uint8_t*)0x7fff001fee36 = t522;
    *(uint8_t*)0x7fff001fee35 = t523;
    *(uint8_t*)0x7fff001fee34 = t524;
    *(uint8_t*)0x7fff001fee33 = t525;
    *(uint8_t*)0x7fff001fee32 = t526;
    *(uint8_t*)0x7fff001fee31 = t527;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14112e369: mov eax, edx
    *(bytes<0>*)<sym> = t549;

    // 0x14112e36b: and eax, r9d
    *(bytes<0>*)<sym> = t550;

    // 0x14112e36e: lea esi, [rdx + 0x10]
    *(bytes<0>*)<sym> = t551;

    // 0x14112e371: and esi, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x14112e37e: mov edx, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x14112e380: and edx, r9d
    *(bytes<0>*)<sym> = t554;

    // 0x14112e383: cmp esi, eax
    *(bytes<0>*)<sym> = t555;

    // 0x14112e385: adc ecx, 0
    *(bytes<0>*)<sym> = t556;

    // 0x14112e38a: and eax, r9d
    *(bytes<0>*)<sym> = t557;

    // 0x14112e39a: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t558;
    *(uint8_t*)0x7fff001fee1e = t559;
    *(uint8_t*)0x7fff001fee1d = t560;
    *(uint8_t*)0x7fff001fee1c = t561;
    *(uint8_t*)0x7fff001fee1b = t562;
    *(uint8_t*)0x7fff001fee1a = t563;
    *(uint8_t*)0x7fff001fee19 = t564;
    *(uint64_t*)0x7fff001fee18 = v2833;

    // 0x14112e3a2: mov ebx, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x14112e3a4: and ebx, r9d
    *(bytes<0>*)<sym> = t566;

    // 0x14112e3a7: cmp eax, edx
    *(bytes<0>*)<sym> = t567;

    // 0x14112e3a9: adc ecx, 0
    *(bytes<0>*)<sym> = t568;

    // 0x14112e3b4: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2944;

    // 0x14112e3bd: and eax, r9d
    *(bytes<0>*)<sym> = t569;

    // 0x14112e3db: cmp ebx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x14112e3e2: movzx eax, al
    *(bytes<0>*)<sym> = t571;
    *(bytes<0>*)<sym> = t572;

    // 0x14112e463: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3033;

    // 0x14112e4a6: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3088;

    // 0x14112e4f8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112e50d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3354;

    // 0x14112e521: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x51372494d3708cce;

    // 0x14112e52a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3393;

    // 0x14112e547: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x8d;
    *(uint8_t*)0x7fff001fed36 = 0xcd;
    *(uint8_t*)0x7fff001fed35 = 0x44;
    *(uint8_t*)0x7fff001fed34 = 0x29;
    *(uint8_t*)0x7fff001fed33 = 0x8;
    *(uint8_t*)0x7fff001fed32 = 0xfe;
    *(uint8_t*)0x7fff001fed31 = 0x90;
    *(uint64_t*)0x7fff001fed30 = v3432;

    // 0x14112e553: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t573;
    *(uint8_t*)0x7fff001fed86 = t574;
    *(uint8_t*)0x7fff001fed85 = t575;
    *(uint8_t*)0x7fff001fed84 = t576;
    *(uint8_t*)0x7fff001fed83 = t577;
    *(uint8_t*)0x7fff001fed82 = t578;
    *(uint8_t*)0x7fff001fed81 = t579;
    *(uint64_t*)0x7fff001fed80 = v3445;

    // 0x14112e55f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t580;
    *(uint8_t*)0x7fff001fed76 = t581;
    *(uint8_t*)0x7fff001fed75 = t582;
    *(uint8_t*)0x7fff001fed74 = t583;
    *(uint8_t*)0x7fff001fed73 = t584;
    *(uint8_t*)0x7fff001fed72 = t585;
    *(uint8_t*)0x7fff001fed71 = t586;
    *(uint64_t*)0x7fff001fed70 = v3458;

    // 0x14112e56b: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3471;

    // 0x14112e577: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t587;
    *(uint8_t*)0x7fff001fed8e = t588;
    *(uint8_t*)0x7fff001fed8d = t589;
    *(uint8_t*)0x7fff001fed8c = t590;
    *(uint8_t*)0x7fff001fed8b = t591;
    *(uint8_t*)0x7fff001fed8a = t592;
    *(uint8_t*)0x7fff001fed89 = t593;
    *(uint64_t*)0x7fff001fed88 = v3484;

    // 0x14112e586: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3497;

    // 0x14112e592: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3510;

    // 0x14112e5a1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t594;
    *(uint8_t*)0x7fff001fed6e = t595;
    *(uint8_t*)0x7fff001fed6d = t596;
    *(uint8_t*)0x7fff001fed6c = t597;
    *(uint8_t*)0x7fff001fed6b = t598;
    *(uint8_t*)0x7fff001fed6a = t599;
    *(uint8_t*)0x7fff001fed69 = t600;
    *(uint64_t*)0x7fff001fed68 = v3523;

    // 0x14112e5b0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t601;
    *(uint8_t*)0x7fff001fed66 = t602;
    *(uint8_t*)0x7fff001fed65 = t603;
    *(uint8_t*)0x7fff001fed64 = t604;
    *(uint8_t*)0x7fff001fed63 = t605;
    *(uint8_t*)0x7fff001fed62 = t606;
    *(uint8_t*)0x7fff001fed61 = t607;
    *(uint64_t*)0x7fff001fed60 = v3536;

    // 0x14112e5bf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t608;
    *(uint8_t*)0x7fff001fed3e = t609;
    *(uint8_t*)0x7fff001fed3d = t610;
    *(uint8_t*)0x7fff001fed3c = t611;
    *(uint8_t*)0x7fff001fed3b = t612;
    *(uint8_t*)0x7fff001fed3a = t613;
    *(uint8_t*)0x7fff001fed39 = t614;
    *(uint64_t*)0x7fff001fed38 = v3549;

    // 0x14112e5ce: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t615;
    *(uint8_t*)0x7fff001fecce = t616;
    *(uint8_t*)0x7fff001feccd = t617;
    *(uint8_t*)0x7fff001feccc = t618;
    *(uint8_t*)0x7fff001feccb = t619;
    *(uint8_t*)0x7fff001fecca = t620;
    *(uint8_t*)0x7fff001fecc9 = t621;
    *(uint64_t*)0x7fff001fecc8 = v3562;

    // 0x14112e5dd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t622;
    *(uint8_t*)0x7fff001fed9e = t623;
    *(uint8_t*)0x7fff001fed9d = t624;
    *(uint8_t*)0x7fff001fed9c = t625;
    *(uint8_t*)0x7fff001fed9b = t626;
    *(uint8_t*)0x7fff001fed9a = t627;
    *(uint8_t*)0x7fff001fed99 = t628;
    *(uint64_t*)0x7fff001fed98 = v3575;

    // 0x14112e5ec: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t629;
    *(uint8_t*)0x7fff001fedc6 = t630;
    *(uint8_t*)0x7fff001fedc5 = t631;
    *(uint8_t*)0x7fff001fedc4 = t632;
    *(uint8_t*)0x7fff001fedc3 = t633;
    *(uint8_t*)0x7fff001fedc2 = t634;
    *(uint8_t*)0x7fff001fedc1 = t635;
    *(uint64_t*)0x7fff001fedc0 = v3588;

    // 0x14112e5f8: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t636;
    *(uint8_t*)0x7fff001fed5e = t637;
    *(uint8_t*)0x7fff001fed5d = t638;
    *(uint8_t*)0x7fff001fed5c = t639;
    *(uint8_t*)0x7fff001fed5b = t640;
    *(uint8_t*)0x7fff001fed5a = t641;
    *(uint8_t*)0x7fff001fed59 = t642;
    *(uint64_t*)0x7fff001fed58 = v3601;

    // 0x14112e607: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xdd;
    *(uint8_t*)0x7fff001fecd6 = 0x9b;
    *(uint8_t*)0x7fff001fecd5 = 0x4d;
    *(uint8_t*)0x7fff001fecd4 = 0xda;
    *(uint8_t*)0x7fff001fecd3 = 0x55;
    *(uint8_t*)0x7fff001fecd2 = 0x8b;
    *(uint8_t*)0x7fff001fecd1 = 0x2c;
    *(uint64_t*)0x7fff001fecd0 = v3614;

    // 0x14112e6ff: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xfe;
    *(uint8_t*)0x7fff001fedf6 = 0x83;
    *(uint8_t*)0x7fff001fedf5 = 0xca;
    *(uint8_t*)0x7fff001fedf4 = 0xf8;
    *(uint8_t*)0x7fff001fedf3 = 0x33;
    *(uint8_t*)0x7fff001fedf2 = 0xf8;
    *(uint8_t*)0x7fff001fedf1 = 0xfc;
    *(uint64_t*)0x7fff001fedf0 = v3348;

    // 0x14112e706: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3901;

    // 0x14112e70d: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3919;

    // 0x14112e72c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3961;

    // 0x14112e74c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112e763: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112e784: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112e78c: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x14112e7aa: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x14112e7ca: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112e7d8: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112e7f2: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112e80a: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112e815: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112e83c: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1b;
    *(uint8_t*)0x7fff001fece1 = 0xed;
    *(uint64_t*)0x7fff001fece0 = v4402;

    // 0x14112e843: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x1bedfb;

    // 0x14112e84f: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1;
    *(uint8_t*)0x7fff001fecf1 = 0x9d;
    *(uint64_t*)0x7fff001fecf0 = v4430;

    // 0x14112e856: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x1bedfd;

    // 0x14112e86c: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x19d39;

    // 0x14112e878: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x13;
    *(uint8_t*)0x7fff001fece9 = 0x8c;
    *(uint64_t*)0x7fff001fece8 = v4493;

    // 0x14112e87f: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x19d39;

    // 0x14112e88c: cmp dword ptr [rbp - 0x5c], r13d
    *(bytes<0>*)<sym> = 0xffec730f;

    // 0x14112e8ad: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4596;

    // 0x14112e929: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe83a6e0a89194d4;

    // 0x14112e930: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v4754;

    // 0x14112e93d: mov ecx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x14112e93f: and ecx, ebx
    *(bytes<0>*)<sym> = t644;

    // 0x14112e941: lea eax, [rsi + 0xe0]
    *(bytes<0>*)<sym> = t645;

    // 0x14112e947: and eax, ebx
    *(bytes<0>*)<sym> = t646;

    // 0x14112e953: mov esi, edx
    *(bytes<0>*)<sym> = t647;

    // 0x14112e955: and esi, ebx
    *(bytes<0>*)<sym> = t648;

    // 0x14112e957: cmp eax, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x14112e959: adc edx, 0
    *(bytes<0>*)<sym> = t650;

    // 0x14112e965: and ecx, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x14112e96b: cmp ecx, esi
    *(bytes<0>*)<sym> = t652;

    // 0x14112e97b: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4873;

    // 0x14112e983: movzx ecx, r9b
    *(bytes<0>*)<sym> = t653;
    *(bytes<0>*)<sym> = t654;

    // 0x14112e9b5: shr esi, 0x1f
    *(bytes<0>*)<sym> = t655;

    // 0x14112eaaf: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5156;

    // 0x14112ead5: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v5279;

    // 0x14112eb3b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9038dc3ab2296679;

    // 0x14112eb4a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t656;
    *(uint8_t*)0x7fff001fede6 = t657;
    *(uint8_t*)0x7fff001fede5 = t658;
    *(uint8_t*)0x7fff001fede4 = t659;
    *(uint8_t*)0x7fff001fede3 = t660;
    *(uint8_t*)0x7fff001fede2 = t661;
    *(uint8_t*)0x7fff001fede1 = t662;
    *(uint64_t*)0x7fff001fede0 = v5427;

    // 0x14112eb7c: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001fecff = t663;
    *(uint8_t*)0x7fff001fecfe = t664;
    *(uint8_t*)0x7fff001fecfd = t665;
    *(uint8_t*)0x7fff001fecfc = t666;
    *(uint8_t*)0x7fff001fecfb = t667;
    *(uint8_t*)0x7fff001fecfa = t668;
    *(uint8_t*)0x7fff001fecf9 = t669;
    *(uint64_t*)0x7fff001fecf8 = v5513;

    // 0x14112ebf8: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0xe;
    *(uint8_t*)0x7fff001fed01 = 0xa8;
    *(uint64_t*)0x7fff001fed00 = v5636;

    // 0x14112ec93: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v5806;

    // 0x14112ecdd: cmp r8, rcx
    *(bytes<0>*)<sym> = t670;

    // 0x14112ed0c: and r8d, eax
    *(bytes<0>*)<sym> = t671;

    // 0x14112ed12: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t672;
    *(uint8_t*)0x7fff001fedde = t673;
    *(uint8_t*)0x7fff001feddd = t674;
    *(uint8_t*)0x7fff001feddc = t675;
    *(uint8_t*)0x7fff001feddb = t676;
    *(uint8_t*)0x7fff001fedda = t677;
    *(uint8_t*)0x7fff001fedd9 = t678;
    *(uint64_t*)0x7fff001fedd8 = v5957;

    // 0x14112ed23: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t679;
    *(uint8_t*)0x7fff001fed0e = t680;
    *(uint8_t*)0x7fff001fed0d = t681;
    *(uint8_t*)0x7fff001fed0c = t682;
    *(uint8_t*)0x7fff001fed0b = t683;
    *(uint8_t*)0x7fff001fed0a = t684;
    *(uint8_t*)0x7fff001fed09 = t685;
    *(uint64_t*)0x7fff001fed08 = v5988;

    // 0x14112ed8d: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x4f;
    *(uint8_t*)0x7fff001fed16 = 0xf1;
    *(uint8_t*)0x7fff001fed15 = 0x14;
    *(uint8_t*)0x7fff001fed14 = 0x1a;
    *(uint8_t*)0x7fff001fed13 = 0x5;
    *(uint8_t*)0x7fff001fed12 = 0xb8;
    *(uint8_t*)0x7fff001fed11 = 0x67;
    *(uint64_t*)0x7fff001fed10 = v6103;

    // 0x14112ee7d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t686;
    *(uint8_t*)0x7fff001fee0e = t687;
    *(uint8_t*)0x7fff001fee0d = t688;
    *(uint8_t*)0x7fff001fee0c = t689;
    *(uint8_t*)0x7fff001fee0b = t690;
    *(uint8_t*)0x7fff001fee0a = t691;
    *(uint8_t*)0x7fff001fee09 = t692;
    *(uint64_t*)0x7fff001fee08 = v6370;

    // 0x14112eea5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6421;

    // 0x14112eec8: and ecx, edx
    *(bytes<0>*)<sym> = t693;

    // 0x14112eecd: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t694;
    *(uint8_t*)0x7fff001fedce = t695;
    *(uint8_t*)0x7fff001fedcd = t696;
    *(uint8_t*)0x7fff001fedcc = t697;
    *(uint8_t*)0x7fff001fedcb = t698;
    *(uint8_t*)0x7fff001fedca = t699;
    *(uint8_t*)0x7fff001fedc9 = t700;
    *(uint64_t*)0x7fff001fedc8 = v6473;

    // 0x14112efa8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t701;
    *(uint8_t*)0x7fff001fedb6 = t702;
    *(uint8_t*)0x7fff001fedb5 = t703;
    *(uint8_t*)0x7fff001fedb4 = t704;
    *(uint8_t*)0x7fff001fedb3 = t705;
    *(uint8_t*)0x7fff001fedb2 = t706;
    *(uint8_t*)0x7fff001fedb1 = t707;
    *(uint64_t*)0x7fff001fedb0 = v6728;

    // 0x14112efc2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6761;

    // 0x14112f00e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xf3cd7ff3731146ec;

    // 0x14112f04c: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xca;
    *(uint8_t*)0x7fff001feda6 = 0x30;
    *(uint8_t*)0x7fff001feda5 = 0xf4;
    *(uint8_t*)0x7fff001feda4 = 0x76;
    *(uint8_t*)0x7fff001feda3 = 0x26;
    *(uint8_t*)0x7fff001feda2 = 0x7a;
    *(uint8_t*)0x7fff001feda1 = 0x51;
    *(uint64_t*)0x7fff001feda0 = v6933;

    // 0x14112f070: and edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t708;

    // 0x14112f077: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6915;

    // 0x14112f0c4: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t709;
    *(uint8_t*)0x7fff001fede6 = t710;
    *(uint8_t*)0x7fff001fede5 = t711;
    *(uint8_t*)0x7fff001fede4 = t712;
    *(uint8_t*)0x7fff001fede3 = t713;
    *(uint8_t*)0x7fff001fede2 = t714;
    *(uint8_t*)0x7fff001fede1 = t715;
    *(uint64_t*)0x7fff001fede0 = v6996;

    // 0x14112f0cb: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t716;
    *(uint8_t*)0x7fff001fedae = t717;
    *(uint8_t*)0x7fff001fedad = t718;
    *(uint8_t*)0x7fff001fedac = t719;
    *(uint8_t*)0x7fff001fedab = t720;
    *(uint8_t*)0x7fff001fedaa = t721;
    *(uint8_t*)0x7fff001feda9 = t722;
    *(uint64_t*)0x7fff001feda8 = v7121;

    // 0x14112f0f7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t723;
    *(uint8_t*)0x7fff001fee0e = t724;
    *(uint8_t*)0x7fff001fee0d = t725;
    *(uint8_t*)0x7fff001fee0c = t726;
    *(uint8_t*)0x7fff001fee0b = t727;
    *(uint8_t*)0x7fff001fee0a = t728;
    *(uint8_t*)0x7fff001fee09 = t729;
    *(uint64_t*)0x7fff001fee08 = v7180;

    // 0x14112f10a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t730;
    *(uint8_t*)0x7fff001fedb6 = t731;
    *(uint8_t*)0x7fff001fedb5 = t732;
    *(uint8_t*)0x7fff001fedb4 = t733;
    *(uint8_t*)0x7fff001fedb3 = t734;
    *(uint8_t*)0x7fff001fedb2 = t735;
    *(uint8_t*)0x7fff001fedb1 = t736;
    *(uint64_t*)0x7fff001fedb0 = v7214;

    // 0x14112f13a: cmp edx, esi
    *(bytes<0>*)<sym> = 0x15b49fa4;

    // 0x14112f155: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x2be806c1;

    // 0x14112f190: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t737;
    *(uint8_t*)0x7fff001fee2e = t738;
    *(uint8_t*)0x7fff001fee2d = t739;
    *(uint8_t*)0x7fff001fee2c = t740;
    *(uint8_t*)0x7fff001fee2b = t713;
    *(uint8_t*)0x7fff001fee2a = t714;
    *(uint8_t*)0x7fff001fee29 = t715;
    *(uint64_t*)0x7fff001fee28 = v7422;

    // 0x14112f19b: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t741;
    *(uint8_t*)0x7fff001fed86 = t742;
    *(uint8_t*)0x7fff001fed85 = t743;
    *(uint8_t*)0x7fff001fed84 = t744;
    *(uint8_t*)0x7fff001fed83 = t745;
    *(uint8_t*)0x7fff001fed82 = t746;
    *(uint8_t*)0x7fff001fed81 = t747;
    *(uint64_t*)0x7fff001fed80 = v7444;

    // 0x14112f1a6: mov ecx, edx
    *(bytes<0>*)<sym> = t748;

    // 0x14112f1af: and ecx, r11d
    *(bytes<0>*)<sym> = t749;

    // 0x14112f1b2: add ecx, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x14112f1b4: lea r14d, [rdx + r11]
    *(bytes<0>*)<sym> = t751;

    // 0x14112f1be: sub r14d, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x14112f1cf: and r8d, ecx
    *(bytes<0>*)<sym> = t753;

    // 0x14112f1d2: mov edi, r11d
    *(bytes<0>*)<sym> = t754;

    // 0x14112f1da: and edi, ebx
    *(bytes<0>*)<sym> = t755;

    // 0x14112f1dc: and esi, ebx
    *(bytes<0>*)<sym> = t756;

    // 0x14112f1de: and r14d, ebx
    *(bytes<0>*)<sym> = t757;

    // 0x14112f1ef: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t758;

    // 0x14112f1f3: and edx, ebx
    *(bytes<0>*)<sym> = t759;

    // 0x14112f1f7: cmp edi, esi
    *(bytes<0>*)<sym> = t760;

    // 0x14112f1fe: cmp r14d, esi
    *(bytes<0>*)<sym> = t761;

    // 0x14112f205: add r9d, ebx
    *(bytes<0>*)<sym> = t762;

    // 0x14112f20b: sub r9d, r8d
    *(bytes<0>*)<sym> = t763;

    // 0x14112f20e: sub r9d, edi
    *(bytes<0>*)<sym> = t764;

    // 0x14112f229: and r9d, esi
    *(bytes<0>*)<sym> = t765;

    // 0x14112f22f: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t766;
    *(uint8_t*)0x7fff001fed26 = t767;
    *(uint8_t*)0x7fff001fed25 = t768;
    *(uint8_t*)0x7fff001fed24 = t769;
    *(uint8_t*)0x7fff001fed23 = t770;
    *(uint8_t*)0x7fff001fed22 = t771;
    *(uint8_t*)0x7fff001fed21 = t772;
    *(uint64_t*)0x7fff001fed20 = v7685;

    // 0x14112f23c: and eax, r9d
    *(bytes<0>*)<sym> = t773;

    // 0x14112f23f: and r15d, r9d
    *(bytes<0>*)<sym> = t774;

    // 0x14112f250: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = t775;
    *(uint8_t*)0x7fff001fedbe = t776;
    *(uint8_t*)0x7fff001fedbd = t777;
    *(uint8_t*)0x7fff001fedbc = t778;
    *(uint8_t*)0x7fff001fedbb = t779;
    *(uint8_t*)0x7fff001fedba = t780;
    *(uint8_t*)0x7fff001fedb9 = t781;
    *(uint64_t*)0x7fff001fedb8 = v7734;

    // 0x14112f254: add r12d, esi
    *(bytes<0>*)<sym> = t782;

    // 0x14112f257: and esi, r9d
    *(bytes<0>*)<sym> = t783;

    // 0x14112f25d: cmp edx, eax
    *(bytes<0>*)<sym> = t784;

    // 0x14112f263: mov dword ptr [rbp - 0xdc], ebx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = t785;
    *(uint32_t*)0x7fff001fed54 = t786;

    // 0x14112f269: add ecx, ebx
    *(bytes<0>*)<sym> = t787;

    // 0x14112f26d: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t788;

    // 0x14112f276: mov ecx, edx
    *(bytes<0>*)<sym> = t789;

    // 0x14112f278: and ecx, ebx
    *(bytes<0>*)<sym> = t790;

    // 0x14112f27a: or ecx, r10d
    *(bytes<0>*)<sym> = t791;

    // 0x14112f280: cmp r15d, eax
    *(bytes<0>*)<sym> = t792;

    // 0x14112f287: mov dword ptr [rbp - 0x1c], edi
    *(uint8_t*)0x7fff001fee14 = t793;
    *(uint32_t*)0x7fff001fee14 = t794;

    // 0x14112f28a: add r8d, edi
    *(bytes<0>*)<sym> = t795;

    // 0x14112f28d: neg r8d
    *(bytes<0>*)<sym> = t796;

    // 0x14112f293: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t797;

    // 0x14112f29e: mov r8d, r15d
    *(bytes<0>*)<sym> = t798;

    // 0x14112f2a1: and r8d, edi
    *(bytes<0>*)<sym> = t799;

    // 0x14112f2a4: or r8d, r9d
    *(bytes<0>*)<sym> = t800;

    // 0x14112f2a7: add r12d, ecx
    *(bytes<0>*)<sym> = t801;

    // 0x14112f2ad: sub r12d, r13d
    *(bytes<0>*)<sym> = t802;

    // 0x14112f2b0: sub r12d, r8d
    *(bytes<0>*)<sym> = t803;

    // 0x14112f2dc: xor r12d, ebx
    *(bytes<0>*)<sym> = t804;

    // 0x14112f2e7: and r11d, eax
    *(bytes<0>*)<sym> = t805;

    // 0x14112f2ea: xor r11d, r12d
    *(bytes<0>*)<sym> = t806;

    // 0x14112f2f2: and edi, eax
    *(bytes<0>*)<sym> = t807;

    // 0x14112f2f4: and r13d, eax
    *(bytes<0>*)<sym> = t808;

    // 0x14112f2f7: cmp esi, edi
    *(bytes<0>*)<sym> = t809;

    // 0x14112f305: add ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t810;

    // 0x14112f308: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t811;

    // 0x14112f319: cmp r13d, edi
    *(bytes<0>*)<sym> = t812;

    // 0x14112f326: add r8d, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t813;

    // 0x14112f32d: neg r8d
    *(bytes<0>*)<sym> = t814;

    // 0x14112f330: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t815;

    // 0x14112f341: movzx ecx, bl
    *(bytes<0>*)<sym> = t816;
    *(bytes<0>*)<sym> = t817;

    // 0x14112f379: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t818;
    *(uint8_t*)0x7fff001fed9e = t819;
    *(uint8_t*)0x7fff001fed9d = t820;
    *(uint8_t*)0x7fff001fed9c = t821;
    *(uint8_t*)0x7fff001fed9b = t822;
    *(uint8_t*)0x7fff001fed9a = t823;
    *(uint8_t*)0x7fff001fed99 = t824;
    *(uint64_t*)0x7fff001fed98 = v8249;

    // 0x14112f383: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t825;
    *(uint8_t*)0x7fff001fee06 = t826;
    *(uint8_t*)0x7fff001fee05 = t827;
    *(uint8_t*)0x7fff001fee04 = t828;
    *(uint8_t*)0x7fff001fee03 = t829;
    *(uint8_t*)0x7fff001fee02 = t830;
    *(uint8_t*)0x7fff001fee01 = t831;
    *(uint64_t*)0x7fff001fee00 = v8233;

    // 0x14112f38e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t832;
    *(uint8_t*)0x7fff001fed76 = t833;
    *(uint8_t*)0x7fff001fed75 = t834;
    *(uint8_t*)0x7fff001fed74 = t835;
    *(uint8_t*)0x7fff001fed73 = t836;
    *(uint8_t*)0x7fff001fed72 = t837;
    *(uint8_t*)0x7fff001fed71 = t838;
    *(uint64_t*)0x7fff001fed70 = v8284;

    // 0x14112f3ce: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t839;
    *(uint8_t*)0x7fff001fedce = t840;
    *(uint8_t*)0x7fff001fedcd = t841;
    *(uint8_t*)0x7fff001fedcc = t842;
    *(uint8_t*)0x7fff001fedcb = t843;
    *(uint8_t*)0x7fff001fedca = t844;
    *(uint8_t*)0x7fff001fedc9 = t845;
    *(uint64_t*)0x7fff001fedc8 = v8346;

    // 0x14112f3df: or eax, r14d
    *(bytes<0>*)<sym> = t846;

    // 0x14112f3e2: lea edx, [rsi + r14]
    *(bytes<0>*)<sym> = t846;

    // 0x14112f3f3: and edi, ecx
    *(bytes<0>*)<sym> = t847;

    // 0x14112f412: lea r8d, [rcx + r13]
    *(bytes<0>*)<sym> = t848;

    // 0x14112f416: or r13d, ecx
    *(bytes<0>*)<sym> = t848;

    // 0x14112f41b: cmp eax, edi
    *(bytes<0>*)<sym> = t849;

    // 0x14112f423: cmp edx, edi
    *(bytes<0>*)<sym> = t849;

    // 0x14112f429: add r8d, ebx
    *(bytes<0>*)<sym> = t850;

    // 0x14112f42c: mov edi, ebx
    *(bytes<0>*)<sym> = t851;

    // 0x14112f431: sub r8d, r13d
    *(bytes<0>*)<sym> = t852;

    // 0x14112f434: sub r8d, r9d
    *(bytes<0>*)<sym> = t853;

    // 0x14112f446: and r12d, eax
    *(bytes<0>*)<sym> = t854;

    // 0x14112f449: and ebx, eax
    *(bytes<0>*)<sym> = t855;

    // 0x14112f45c: mov dword ptr [rbp - 0xa0], r10d
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x14112f463: lea eax, [r8 + r14]
    *(bytes<0>*)<sym> = t856;

    // 0x14112f467: or r8d, r14d
    *(bytes<0>*)<sym> = t856;

    // 0x14112f46d: cmp esi, r12d
    *(bytes<0>*)<sym> = t857;

    // 0x14112f477: mov dword ptr [rbp - 0x1c], edi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = t858;
    *(uint32_t*)0x7fff001fee14 = v8503;

    // 0x14112f47a: add ecx, edi
    *(bytes<0>*)<sym> = t859;

    // 0x14112f47e: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t860;

    // 0x14112f488: mov esi, edi
    *(bytes<0>*)<sym> = t861;

    // 0x14112f48a: and esi, r10d
    *(bytes<0>*)<sym> = t862;

    // 0x14112f48d: or esi, r15d
    *(bytes<0>*)<sym> = t863;

    // 0x14112f493: cmp ebx, r12d
    *(bytes<0>*)<sym> = t864;

    // 0x14112f49a: mov dword ptr [rbp - 0x78], r9d
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t865;

    // 0x14112f49e: add r13d, r9d
    *(bytes<0>*)<sym> = t866;

    // 0x14112f4a1: neg r13d
    *(bytes<0>*)<sym> = t867;

    // 0x14112f4a6: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t868;

    // 0x14112f4b0: mov r13d, ebx
    *(bytes<0>*)<sym> = t869;

    // 0x14112f4b3: and r13d, r9d
    *(bytes<0>*)<sym> = t870;

    // 0x14112f4b6: or r13d, r11d
    *(bytes<0>*)<sym> = t871;

    // 0x14112f4b9: add eax, esi
    *(bytes<0>*)<sym> = t872;

    // 0x14112f4be: sub eax, r8d
    *(bytes<0>*)<sym> = t873;

    // 0x14112f4c1: sub eax, r13d
    *(bytes<0>*)<sym> = t874;

    // 0x14112f4ee: mov ecx, r12d
    *(bytes<0>*)<sym> = t875;

    // 0x14112f4fe: and r9d, eax
    *(bytes<0>*)<sym> = t876;

    // 0x14112f501: and r10d, eax
    *(bytes<0>*)<sym> = t877;

    // 0x14112f504: cmp dword ptr [rbp - 0xa0], r9d
    *(bytes<0>*)<sym> = t878;

    // 0x14112f515: add esi, r14d
    *(bytes<0>*)<sym> = t879;

    // 0x14112f518: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t880;

    // 0x14112f529: cmp r10d, r9d
    *(bytes<0>*)<sym> = t881;

    // 0x14112f535: add r13d, r8d
    *(bytes<0>*)<sym> = t882;

    // 0x14112f538: neg r13d
    *(bytes<0>*)<sym> = t883;

    // 0x14112f53b: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t884;

    // 0x14112f54c: movzx eax, bl
    *(bytes<0>*)<sym> = t885;
    *(bytes<0>*)<sym> = t886;

    // 0x14112f573: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t887;
    *(uint8_t*)0x7fff001fed6e = t888;
    *(uint8_t*)0x7fff001fed6d = t889;
    *(uint8_t*)0x7fff001fed6c = t890;
    *(uint8_t*)0x7fff001fed6b = t891;
    *(uint8_t*)0x7fff001fed6a = t892;
    *(uint8_t*)0x7fff001fed69 = t893;
    *(uint64_t*)0x7fff001fed68 = v9036;

    // 0x14112f5b9: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t894;
    *(uint8_t*)0x7fff001fee1e = t895;
    *(uint8_t*)0x7fff001fee1d = t896;
    *(uint8_t*)0x7fff001fee1c = t897;
    *(uint8_t*)0x7fff001fee1b = t898;
    *(uint8_t*)0x7fff001fee1a = t899;
    *(uint8_t*)0x7fff001fee19 = t900;
    *(uint64_t*)0x7fff001fee18 = v9102;

    // 0x14112f5f4: cmp dword ptr [rbp - 0x5c], edi
    *(bytes<0>*)<sym> = 0xffec730f;

    // 0x14112f620: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t901;
    *(uint8_t*)0x7fff001fed66 = t902;
    *(uint8_t*)0x7fff001fed65 = t903;
    *(uint8_t*)0x7fff001fed64 = t904;
    *(uint8_t*)0x7fff001fed63 = t905;
    *(uint8_t*)0x7fff001fed62 = t906;
    *(uint8_t*)0x7fff001fed61 = t907;
    *(uint64_t*)0x7fff001fed60 = v9223;

    // 0x14112f6dd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t908;
    *(uint8_t*)0x7fff001fed5e = t909;
    *(uint8_t*)0x7fff001fed5d = t910;
    *(uint8_t*)0x7fff001fed5c = t911;
    *(uint8_t*)0x7fff001fed5b = t912;
    *(uint8_t*)0x7fff001fed5a = t913;
    *(uint8_t*)0x7fff001fed59 = t914;
    *(uint64_t*)0x7fff001fed58 = v9427;

    // 0x14112f6f0: mov r10d, edx
    *(bytes<0>*)<sym> = t915;

    // 0x14112f6f9: and r10d, r9d
    *(bytes<0>*)<sym> = t916;

    // 0x14112f6fc: mov eax, edx
    *(bytes<0>*)<sym> = t915;

    // 0x14112f6fe: and eax, 0xa927505
    *(bytes<0>*)<sym> = t917;

    // 0x14112f703: add eax, eax
    *(bytes<0>*)<sym> = t918;

    // 0x14112f705: lea r11d, [rdx + 0x2a927505]
    *(bytes<0>*)<sym> = t919;

    // 0x14112f70c: and r11d, r9d
    *(bytes<0>*)<sym> = t920;

    // 0x14112f70f: neg eax
    *(bytes<0>*)<sym> = t921;

    // 0x14112f711: lea edi, [rdx + rax]
    *(bytes<0>*)<sym> = t922;

    // 0x14112f714: add edi, 0x2a927505
    *(bytes<0>*)<sym> = t923;

    // 0x14112f71a: and edi, r9d
    *(bytes<0>*)<sym> = t924;

    // 0x14112f724: mov ebx, ecx
    *(bytes<0>*)<sym> = t925;

    // 0x14112f726: and ebx, r9d
    *(bytes<0>*)<sym> = t926;

    // 0x14112f736: and r9d, 0x1c352e07
    *(bytes<0>*)<sym> = t927;

    // 0x14112f73f: cmp edi, r11d
    *(bytes<0>*)<sym> = t928;

    // 0x14112f745: cmp r11d, r10d
    *(bytes<0>*)<sym> = t929;

    // 0x14112f748: adc ecx, 0xe1a9703
    *(bytes<0>*)<sym> = t930;

    // 0x14112f766: mov qword ptr [r10 + r11], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xe;
    *(uint8_t*)0x7fff001ff009 = 0xa8;
    *(uint64_t*)0x7fff001ff008 = v9604;

    // 0x14112f76d: sub r10d, r9d
    *(bytes<0>*)<sym> = t931;

    // 0x14112f770: sub r10d, eax
    *(bytes<0>*)<sym> = t932;

    // 0x14112f77d: and r11d, r15d
    *(bytes<0>*)<sym> = t933;

    // 0x14112f780: and ecx, r15d
    *(bytes<0>*)<sym> = t934;

    // 0x14112f791: cmp r11d, ecx
    *(bytes<0>*)<sym> = t935;

    // 0x14112f798: add r9d, eax
    *(bytes<0>*)<sym> = t936;

    // 0x14112f79b: neg r9d
    *(bytes<0>*)<sym> = t937;

    // 0x14112f79e: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t938;

    // 0x14112f7b1: cmp ecx, ebx
    *(bytes<0>*)<sym> = t939;

    // 0x14112f7c1: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t940;
    *(uint8_t*)0x7fff001fee46 = t941;
    *(uint8_t*)0x7fff001fee45 = t942;
    *(uint8_t*)0x7fff001fee44 = t943;
    *(uint8_t*)0x7fff001fee43 = t944;
    *(uint8_t*)0x7fff001fee42 = t945;
    *(uint8_t*)0x7fff001fee41 = t946;
    *(uint64_t*)0x7fff001fee40 = v9760;

    // 0x14112f7cb: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t947;
    *(uint8_t*)0x7fff001fee4e = t948;
    *(uint8_t*)0x7fff001fee4d = t949;
    *(uint8_t*)0x7fff001fee4c = t950;
    *(uint8_t*)0x7fff001fee4b = t951;
    *(uint8_t*)0x7fff001fee4a = t952;
    *(uint8_t*)0x7fff001fee49 = t953;
    *(uint64_t*)0x7fff001fee48 = v9773;

    // 0x14112f7d6: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t954;
    *(uint8_t*)0x7fff001fee76 = t955;
    *(uint8_t*)0x7fff001fee75 = t956;
    *(uint8_t*)0x7fff001fee74 = t957;
    *(uint8_t*)0x7fff001fee73 = t958;
    *(uint8_t*)0x7fff001fee72 = t959;
    *(uint8_t*)0x7fff001fee71 = t960;
    *(uint64_t*)0x7fff001fee70 = v9786;

    // 0x14112f7de: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t961;
    *(uint8_t*)0x7fff001fee8e = t962;
    *(uint8_t*)0x7fff001fee8d = t963;
    *(uint8_t*)0x7fff001fee8c = t964;
    *(uint8_t*)0x7fff001fee8b = t965;
    *(uint8_t*)0x7fff001fee8a = t966;
    *(uint8_t*)0x7fff001fee89 = t967;
    *(uint64_t*)0x7fff001fee88 = v9799;

    // 0x14112f7e9: mov qword ptr [rcx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t968;
    *(uint8_t*)0x7fff001fef2e = t969;
    *(uint8_t*)0x7fff001fef2d = t970;
    *(uint8_t*)0x7fff001fef2c = t971;
    *(uint8_t*)0x7fff001fef2b = t972;
    *(uint8_t*)0x7fff001fef2a = t973;
    *(uint8_t*)0x7fff001fef29 = t974;
    *(uint64_t*)0x7fff001fef28 = v9812;

    // 0x14112f7f4: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t975;
    *(uint8_t*)0x7fff001fef36 = t976;
    *(uint8_t*)0x7fff001fef35 = t977;
    *(uint8_t*)0x7fff001fef34 = t978;
    *(uint8_t*)0x7fff001fef33 = t979;
    *(uint8_t*)0x7fff001fef32 = t980;
    *(uint8_t*)0x7fff001fef31 = t981;
    *(uint64_t*)0x7fff001fef30 = v9825;

    // 0x14112f802: mov qword ptr [rcx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t982;
    *(uint8_t*)0x7fff001fef3e = t983;
    *(uint8_t*)0x7fff001fef3d = t984;
    *(uint8_t*)0x7fff001fef3c = t985;
    *(uint8_t*)0x7fff001fef3b = t986;
    *(uint8_t*)0x7fff001fef3a = t987;
    *(uint8_t*)0x7fff001fef39 = t988;
    *(uint64_t*)0x7fff001fef38 = v9838;

    // 0x14112f809: mov qword ptr [rcx + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t989;
    *(uint8_t*)0x7fff001fef46 = t990;
    *(uint8_t*)0x7fff001fef45 = t991;
    *(uint8_t*)0x7fff001fef44 = t992;
    *(uint8_t*)0x7fff001fef43 = t993;
    *(uint8_t*)0x7fff001fef42 = t994;
    *(uint8_t*)0x7fff001fef41 = t995;
    *(uint64_t*)0x7fff001fef40 = v9364;

    // 0x14112f810: mov qword ptr [rcx + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t996;
    *(uint8_t*)0x7fff001fef66 = t997;
    *(uint8_t*)0x7fff001fef65 = t998;
    *(uint8_t*)0x7fff001fef64 = t999;
    *(uint8_t*)0x7fff001fef63 = t1000;
    *(uint8_t*)0x7fff001fef62 = t1001;
    *(uint8_t*)0x7fff001fef61 = t1002;
    *(uint64_t*)0x7fff001fef60 = v9415;

    // 0x14112f832: movzx eax, r10b
    *(bytes<0>*)<sym> = t1003;
    *(bytes<0>*)<sym> = t1004;

    // 0x14112f86a: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1005;
    *(uint8_t*)0x7fff001fefb6 = t1006;
    *(uint8_t*)0x7fff001fefb5 = t1007;
    *(uint8_t*)0x7fff001fefb4 = t1008;
    *(uint8_t*)0x7fff001fefb3 = t1009;
    *(uint8_t*)0x7fff001fefb2 = t1010;
    *(uint8_t*)0x7fff001fefb1 = t1011;
    *(uint64_t*)0x7fff001fefb0 = v9983;

    // 0x14112f8f7: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1012;
    *(uint8_t*)0x7fff001fefde = t1013;
    *(uint8_t*)0x7fff001fefdd = t1014;
    *(uint8_t*)0x7fff001fefdc = t1015;
    *(uint8_t*)0x7fff001fefdb = t1016;
    *(uint8_t*)0x7fff001fefda = t1017;
    *(uint8_t*)0x7fff001fefd9 = t1018;
    *(uint64_t*)0x7fff001fefd8 = v10116;

    // 0x140450969: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x14045096e;

    // 0x140450976: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x14045097a;

    // 0x1400ea8ee: push r15
    *(uint8_t*)0x7fff001feff7 = t1019;
    *(uint8_t*)0x7fff001feff6 = t1020;
    *(uint8_t*)0x7fff001feff5 = t1021;
    *(uint8_t*)0x7fff001feff4 = t1022;
    *(uint8_t*)0x7fff001feff3 = t1023;
    *(uint8_t*)0x7fff001feff2 = t1024;
    *(uint8_t*)0x7fff001feff1 = t1025;
    *(uint64_t*)0x7fff001feff0 = v10395;

    // 0x1400ea8f0: push r14
    *(uint8_t*)0x7fff001fefef = t1026;
    *(uint8_t*)0x7fff001fefee = t1027;
    *(uint8_t*)0x7fff001fefed = t1028;
    *(uint8_t*)0x7fff001fefec = t1029;
    *(uint8_t*)0x7fff001fefeb = t1030;
    *(uint8_t*)0x7fff001fefea = t1031;
    *(uint8_t*)0x7fff001fefe9 = t1032;
    *(uint64_t*)0x7fff001fefe8 = v10371;

    // 0x1400ea8f2: push r12
    *(uint8_t*)0x7fff001fefe7 = t1033;
    *(uint8_t*)0x7fff001fefe6 = t1034;
    *(uint8_t*)0x7fff001fefe5 = t1035;
    *(uint8_t*)0x7fff001fefe4 = t1036;
    *(uint8_t*)0x7fff001fefe3 = t1037;
    *(uint8_t*)0x7fff001fefe2 = t1038;
    *(uint8_t*)0x7fff001fefe1 = t1039;
    *(uint64_t*)0x7fff001fefe0 = v10369;

    // 0x1400ea8f4: push rsi
    *(uint8_t*)0x7fff001fefdf = t1040;
    *(uint8_t*)0x7fff001fefde = t1041;
    *(uint8_t*)0x7fff001fefdd = t1042;
    *(uint8_t*)0x7fff001fefdc = t1043;
    *(uint8_t*)0x7fff001fefdb = t1044;
    *(uint8_t*)0x7fff001fefda = t1045;
    *(uint8_t*)0x7fff001fefd9 = t1046;
    *(uint64_t*)0x7fff001fefd8 = v10379;

    // 0x1400ea8f5: push rdi
    *(uint8_t*)0x7fff001fefd7 = t1047;
    *(uint8_t*)0x7fff001fefd6 = t1048;
    *(uint8_t*)0x7fff001fefd5 = t1049;
    *(uint8_t*)0x7fff001fefd4 = t1050;
    *(uint8_t*)0x7fff001fefd3 = t1051;
    *(uint8_t*)0x7fff001fefd2 = t1052;
    *(uint8_t*)0x7fff001fefd1 = t1053;
    *(uint64_t*)0x7fff001fefd0 = v10411;

    // 0x1400ea8f6: push rbx
    *(uint8_t*)0x7fff001fefcf = t1054;
    *(uint8_t*)0x7fff001fefce = t1055;
    *(uint8_t*)0x7fff001fefcd = t1056;
    *(uint8_t*)0x7fff001fefcc = t1057;
    *(uint8_t*)0x7fff001fefcb = t1058;
    *(uint8_t*)0x7fff001fefca = t1059;
    *(uint8_t*)0x7fff001fefc9 = t1060;
    *(uint64_t*)0x7fff001fefc8 = v10409;

    // 0x1400ea920: test rdi, rdi
    *(bytes<0>*)<sym> = v10517;

    // 0x1400ea929: cmp byte ptr [rdi + 0x60], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400ea9c9: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0xe;
    *(uint8_t*)0x7fff001fef99 = 0xa9;
    *(uint64_t*)0x7fff001fef98 = 0x1400ea9cc;

    // 0x8d36cc4ebeafd911: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
