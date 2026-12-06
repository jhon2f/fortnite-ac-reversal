# Devirtualized pseudocode — chain driver_14049058c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049058c` |
| seed | `0xbd53d948cd953276` |
| insns_emulated | `4000` |
| expected_insns | `1413` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60ceeac` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1333 |
| raw mem_writes | 6514 |
| stmts after lifting | 2941 |
| constant-only writes before fold | 1343 |
| constant-only writes after fold  | 1343 |
| byte-stores coalesced | 145 |
| stmts killed by DCE | 771 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.80 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60ceeae
```

## CSE common sub-expressions

```
    t1 = (v2809 - v2792)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = zext<?>(v2986)
    t4 = concat(extract<63:8>(v2987), 0x1)
    t5 = (v3706 - v3488)
    t6 = (v3710 + v3699)
    t7 = (v3718 - v3728)
    t8 = (v3745 + v3737)
    t9 = (v3805 + v3797)
   t10 = (v5304 ^ v5300)
   t11 = (v5306 * v5300)
   t12 = (v5317 >> 0x3c)
   t13 = (v5326 >> 0x20)
   t14 = (v5328 >> (zext<64>(extract<7:0>(v5319)) & 0x3f))
   t15 = (v5335 ^ v5313)
   t16 = (v5360 * v5300)
   t17 = (v5373 ^ v5371)
   t18 = (v5375 * v5371)
   t19 = (v5386 >> 0x3c)
   t20 = (v5395 >> 0x20)
   t21 = (v5397 >> (zext<64>(extract<7:0>(v5388)) & 0x3f))
   t22 = (v5404 ^ v5382)
   t23 = (v5411 * v5371)
   t24 = (v5418 ^ v5367)
   t25 = (v5471 ^ v5464)
   t26 = (v5486 ^ v5484)
   t27 = (v5490 * v5484)
   t28 = (v5501 >> 0x3c)
   t29 = (v5510 >> 0x20)
   t30 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
   t31 = (v5519 ^ v5497)
   t32 = (v5526 * v5484)
   t33 = (v5533 ^ v5367)
   t34 = (v5544 ^ v5537)
   t35 = (v5559 ^ v5557)
   t36 = (v5563 * v5557)
   t37 = (v5574 >> 0x3c)
   t38 = (v5583 >> 0x20)
   t39 = (v5585 >> (zext<64>(extract<7:0>(v5576)) & 0x3f))
   t40 = (v5592 ^ v5570)
   t41 = (v5599 * v5557)
   t42 = (v5606 ^ v5367)
   t43 = (v5617 ^ v5610)
   t44 = (v5546 | v5473)
   t45 = (v5630 | v5619)
   t46 = concat(0x0, ((v5649 == 1) ? 0x1 : 0x0))
   t47 = (v5657 ^ v5655)
   t48 = (v5659 * v5655)
   t49 = (v5670 >> 0x3c)
   t50 = (v5679 >> 0x20)
   t51 = (v5681 >> (zext<64>(extract<7:0>(v5672)) & 0x3f))
   t52 = zext<?>(v5695)
   t53 = (v5688 ^ v5666)
   t54 = (v5714 * v5655)
   t55 = (v5721 ^ v5367)
   t56 = (v5751 - v5743)
   t57 = (v5765 ^ v5761)
   t58 = (v5767 * v5761)
   t59 = (v5778 >> 0x3c)
   t60 = (v5787 >> 0x20)
   t61 = (v5789 >> (zext<64>(extract<7:0>(v5780)) & 0x3f))
   t62 = (v5803 + v5753)
   t63 = (v5796 ^ v5774)
   t64 = (v5813 * v5761)
   t65 = (v5826 ^ v5824)
   t66 = (v5830 * v5824)
   t67 = (v5841 >> 0x3c)
   t68 = (v5850 >> 0x20)
   t69 = (v5852 >> (zext<64>(extract<7:0>(v5843)) & 0x3f))
   t70 = (v5859 ^ v5837)
   t71 = (v5866 * v5824)
   t72 = (v5805 * v5696)
   t73 = (v5820 ^ v5873)
   t74 = (v5888 ^ v5881)
   t75 = concat(0x0, ((v5902 == 1) ? 0x1 : 0x0))
   t76 = (v5763 ^ v5917)
   t77 = (v5919 * v5917)
   t78 = (v5930 >> 0x3c)
   t79 = (v5939 >> 0x20)
   t80 = (v5941 >> (zext<64>(extract<7:0>(v5932)) & 0x3f))
   t81 = (v5948 ^ v5926)
   t82 = (v5955 * v5917)
   t83 = (v5962 ^ v5873)
   t84 = (v5975 ^ v5973)
   t85 = (v5977 * v5973)
   t86 = (v5988 >> 0x3c)
   t87 = (v5997 >> 0x20)
   t88 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
   t89 = (v6013 ^ v5966)
   t90 = (v6006 ^ v5984)
   t91 = (v6022 * v5973)
   t92 = (v6029 ^ v5873)
   t93 = (v6040 ^ v6033)
   t94 = (v6042 | v6015)
   t95 = (v5897 | v6049)
   t96 = concat(0x6891b5aaaa3631, ((v6072 == 0) ? 0x1 : 0x0))
   t97 = (v5877 + v5743)
   t98 = zext<?>(v6084)
   t99 = (v6089 ^ v6087)
  t100 = (v6091 * v6087)
  t101 = (v6102 >> 0x3c)
  t102 = (v6111 >> 0x20)
  t103 = (v6113 >> (zext<64>(extract<7:0>(v6104)) & 0x3f))
  t104 = (v6129 ^ v6127)
  t105 = (v6131 * v6127)
  t106 = (v6142 >> 0x3c)
  t107 = (v6151 >> 0x20)
  t108 = (v6153 >> (zext<64>(extract<7:0>(v6144)) & 0x3f))
  t109 = (v6120 ^ v6098)
  t110 = (v6167 * v6087)
  t111 = (v6160 ^ v6138)
  t112 = (v6178 * v6127)
  t113 = (v6185 ^ v6174)
  t114 = (v6196 ^ v6189)
  t115 = (v6207 ^ v6205)
  t116 = (v6209 * v6205)
  t117 = (v6220 >> 0x3c)
  t118 = (v6229 >> 0x20)
  t119 = (v6231 >> (zext<64>(extract<7:0>(v6222)) & 0x3f))
  t120 = (v6238 ^ v6216)
  t121 = (v6245 * v6205)
  t122 = (v6252 ^ v6174)
  t123 = (v6263 ^ v6256)
  t124 = (v6274 ^ v6272)
  t125 = (v6276 * v6272)
  t126 = (v6287 >> 0x3c)
  t127 = (v6296 >> 0x20)
  t128 = (v6298 >> (zext<64>(extract<7:0>(v6289)) & 0x3f))
  t129 = (v6265 | v6198)
  t130 = (v6305 ^ v6283)
  t131 = (v6319 * v6272)
  t132 = (v6326 ^ v6174)
  t133 = (v6337 ^ v6330)
  t134 = concat(0x6891b5aaaa3631, (((v6072 == 0) ? 0x1 : 0x0) & 0x1))
  t135 = -(v6355)
  t136 = zext<?>(v6366)
  t137 = (v6380 * v6367)
  t138 = (v6339 | v6312)
  t139 = concat(0x0, ((v6398 == 1) ? 0x1 : 0x0))
  t140 = (v6085 ^ v6419)
  t141 = (v6421 * v6419)
  t142 = (v6432 >> 0x3c)
  t143 = (v6441 >> 0x20)
  t144 = (v6443 >> (zext<64>(extract<7:0>(v6434)) & 0x3f))
  t145 = zext<?>(v6472)
  t146 = (v6450 ^ v6428)
  t147 = (v6493 * v6419)
  t148 = (v6500 ^ v6174)
  t149 = (v6522 - v6076)
  t150 = (v6524 - v6382)
  t151 = (v6582 + v6532)
  t152 = (v6584 * v6480)
  t153 = (v6382 + v6654)
  t154 = (v6357 - v6903)
  t155 = (v6913 + v6905)
  t156 = (v6994 - v6076)
  t157 = (v7001 - v6382)
  t158 = (v7009 - v6654)
  t159 = (v7017 - v7025)
  t160 = (v7050 + v7042)
  t161 = (v6076 + v3520)
  t162 = (v7060 + v6903)
  t163 = (v7068 + v7025)
  t164 = (v7076 + v7101)
  t165 = (v7103 + v7084)
  t166 = zext<?>(v7132)
  t167 = zext<?>(v7137)
  t168 = zext<?>(v7154)
  t169 = zext<?>(v7157)
  t170 = (v7165 >> 0x15)
  t171 = zext<?>(v7176)
  t172 = zext<?>(v7179)
  t173 = concat(0x0, ((v7205 == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v7213)
  t175 = (v7216 << 0x15)
  t176 = (v7158 | v7218)
  t177 = (v7232 >> 0x2a)
  t178 = zext<?>(v7241)
  t179 = zext<?>(v7244)
  t180 = concat(0x0, ((v7271 == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7275)
  t182 = zext<?>(v7283)
  t183 = zext<?>(v7292)
  t184 = (v7284 << 0x2a)
  t185 = (v7225 & v7307)
  t186 = (v7309 | v7300)
  t187 = (v7323 >> 0x3f)
  t188 = concat(extract<63:8>(v7111), ((v7339 == 1) ? 0x1 : 0x0))
  t189 = concat(0x0, (((v7205 == 1) ? 0x1 : 0x0) & ((v7339 == 1) ? 0x1 : 0x0)))
  t190 = concat(0x0, ((((v7205 == 1) ? 0x1 : 0x0) & ((v7339 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7327)))
  t191 = zext<?>(v7369)
  t192 = (v7370 << 0x3f)
  t193 = ((extract<0:0>((v7316 >> 0x3f)) == 0) ? v7316 : (v7316 & (v7316 - 0x8000000000000000)))
  t194 = (v7380 | v7372)
  t195 = concat(extract<63:8>(v7389), v6365)
  t196 = zext<?>(v7420)
  t197 = (v7413 | v7421)
  t198 = (v7029 | v7434)
  t199 = (v7470 | v7472)
  t200 = (v7492 - v7382)
  t201 = (v7494 * v7474)
  t202 = -(v7382)
  t203 = (v7382 + v7502)
  t204 = (v7508 - v7502)
  t205 = (v7532 + v7516)
  t206 = zext<?>(v7636)
  t207 = zext<?>(v7655)
  t208 = zext<?>(v7664)
  t209 = zext<?>(v7672)
  t210 = concat(0x0, (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v7753)
  t212 = zext<?>(v7758)
  t213 = zext<?>(v7774)
  t214 = (v7775 << 0x15)
  t215 = (v7673 | v7785)
  t216 = zext<?>(v7799)
  t217 = concat(0x0, (((~(v7816) & ~(v7820)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7831)
  t219 = concat(0x0, ((v7838 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v7842)
  t221 = zext<?>(v7845)
  t222 = zext<?>(v7853)
  t223 = zext<?>(v7861)
  t224 = zext<?>(v7864)
  t225 = zext<?>(v7882)
  t226 = (v7883 << 0x2a)
  t227 = (v7792 & v7900)
  t228 = (v7902 | v7893)
  t229 = zext<?>(v7916)
  t230 = concat(extract<63:8>(v7893), (((~(v7926) & ~(v7930)) == 1) ? 0x1 : 0x0))
  t231 = concat(0x0, (((v7838 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)))
  t232 = concat(0x0, ((((~(v7816) & ~(v7820)) == 1) ? 0x1 : 0x0) | (((v7838 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))))
  t233 = concat(extract<63:8>(v7893), ((((~(v7926) & ~(v7930)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7327)))
  t234 = concat(0x0, ((v7960 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, (((v7960 == 1) ? 0x1 : 0x0) & ((((~(v7816) & ~(v7820)) == 1) ? 0x1 : 0x0) | (((v7838 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)))))
  t236 = concat(0x0, (((~(v7973) & ~(v7977)) == 1) ? 0x1 : 0x0))
  t237 = concat(0x0, ((((~(v7973) & ~(v7977)) == 1) ? 0x1 : 0x0) | (((v7960 == 1) ? 0x1 : 0x0) & ((((~(v7816) & ~(v7820)) == 1) ? 0x1 : 0x0) | (((v7838 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))))))
  t238 = concat(0x0, (((((~(v7973) & ~(v7977)) == 1) ? 0x1 : 0x0) | (((v7960 == 1) ? 0x1 : 0x0) & ((((~(v7816) & ~(v7820)) == 1) ? 0x1 : 0x0) | (((v7838 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7926) & ~(v7930)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7327))))
  t239 = zext<?>(v7996)
  t240 = (v7997 << 0x3f)
  t241 = ((extract<0:0>((v7909 >> 0x3f)) == 0) ? v7909 : (v7909 & (v7909 - 0x8000000000000000)))
  t242 = (v8007 | v7999)
  t243 = (v8018 | v7472)
  t244 = (v8038 | v8020)
  t245 = (v8058 - v8009)
  t246 = (v8060 * v8040)
  t247 = (v8068 + v8009)
  t248 = (v8093 - v8091)
  t249 = (v8178 << 0x1c)
  t250 = (v8180 * v8189)
  t251 = (v8150 + v8091)
  t252 = zext<?>(v8224)
  t253 = zext<?>(v8227)
  t254 = zext<?>(v8232)
  t255 = zext<?>(v8240)
  t256 = (v8250 >> 0x15)
  t257 = concat(0x0, (((~(v8268) & ~(v8272)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v8276)
  t259 = zext<?>(v8285)
  t260 = zext<?>(v8296)
  t261 = (v8304 >> 0x15)
  t262 = concat(0x0, (((~(v8315) & ~(v8319)) == 1) ? 0x1 : 0x0))
  t263 = zext<?>(v8332)
  t264 = zext<?>(v8341)
  t265 = (v8342 << 0x15)
  t266 = (v8241 | v8352)
  t267 = zext<?>(v8366)
  t268 = (v8220 >> 0x2a)
  t269 = zext<?>(v8381)
  t270 = (v8390 >> 0x2a)
  t271 = concat(0x0, (((~(v8419) & ~(v8423)) == 1) ? 0x1 : 0x0))
  t272 = concat(0x0, ((v8439 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v8443)
  t274 = zext<?>(v8446)
  t275 = zext<?>(v8454)
  t276 = concat(0x0, (((~(v8471) & ~(v8475)) == 1) ? 0x1 : 0x0))
  t277 = concat(0x0, ((v8508 == 1) ? 0x1 : 0x0))
  t278 = (v8359 & v8512)
  t279 = zext<?>(v8521)
  t280 = zext<?>(v8524)
  t281 = zext<?>(v8532)
  t282 = zext<?>(v8540)
  t283 = zext<?>(v8551)
  t284 = zext<?>(v8559)
  t285 = zext<?>(v8568)
  t286 = zext<?>(v8577)
  t287 = (v8569 << 0x2a)
  t288 = (v8514 | v8585)
  t289 = (v8599 >> 0x3f)
  t290 = zext<?>(v8608)
  t291 = (v8197 >> 0x3f)
  t292 = concat(extract<63:8>(v8616), (extract<7:0>(v8616) ^ extract<7:0>(v8608)))
  t293 = concat(0x1401b08, (((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0))
  t294 = concat(0x0, (((v8439 == 1) ? 0x1 : 0x0) & (((~(v8268) & ~(v8272)) == 1) ? 0x1 : 0x0)))
  t295 = concat(0x0, ((((~(v8419) & ~(v8423)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & (((~(v8268) & ~(v8272)) == 1) ? 0x1 : 0x0))))
  t296 = zext<?>(v8654)
  t297 = concat(0x0, ((v8668 == 1) ? 0x1 : 0x0))
  t298 = concat(0x0, (((v8668 == 1) ? 0x1 : 0x0) & ((((~(v8419) & ~(v8423)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & (((~(v8268) & ~(v8272)) == 1) ? 0x1 : 0x0)))))
  t299 = concat(0x0, ((((v8668 == 1) ? 0x1 : 0x0) & ((((~(v8419) & ~(v8423)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & (((~(v8268) & ~(v8272)) == 1) ? 0x1 : 0x0)))) | (((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0)))
  t300 = concat(0x0, (((((v8668 == 1) ? 0x1 : 0x0) & ((((~(v8419) & ~(v8423)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & (((~(v8268) & ~(v8272)) == 1) ? 0x1 : 0x0)))) | (((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8616) ^ extract<7:0>(v8608))))
  t301 = concat(0x1401b08, (((~(v8695) & ~(v8699)) == 1) ? 0x1 : 0x0))
  t302 = concat(0x0, (((v8508 == 1) ? 0x1 : 0x0) & v8329))
  t303 = concat(0x0, ((((~(v8471) & ~(v8475)) == 1) ? 0x1 : 0x0) | (((v8508 == 1) ? 0x1 : 0x0) & v8329)))
  t304 = zext<?>(v8771)
  t305 = concat(extract<63:8>(v8772), ((v8785 == 1) ? 0x1 : 0x0))
  t306 = concat(extract<63:8>(v8772), (((v8785 == 1) ? 0x1 : 0x0) & ((((~(v8471) & ~(v8475)) == 1) ? 0x1 : 0x0) | (((v8508 == 1) ? 0x1 : 0x0) & v8329))))
  t307 = concat(extract<63:8>(v8772), ((((v8785 == 1) ? 0x1 : 0x0) & ((((~(v8471) & ~(v8475)) == 1) ? 0x1 : 0x0) | (((v8508 == 1) ? 0x1 : 0x0) & v8329))) | (((~(v8695) & ~(v8699)) == 1) ? 0x1 : 0x0)))
  t308 = concat(extract<63:8>(v8772), (((((v8785 == 1) ? 0x1 : 0x0) & ((((~(v8471) & ~(v8475)) == 1) ? 0x1 : 0x0) | (((v8508 == 1) ? 0x1 : 0x0) & v8329))) | (((~(v8695) & ~(v8699)) == 1) ? 0x1 : 0x0)) ^ (((((v8668 == 1) ? 0x1 : 0x0) & ((((~(v8419) & ~(v8423)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & (((~(v8268) & ~(v8272)) == 1) ? 0x1 : 0x0)))) | (((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8616) ^ extract<7:0>(v8608)))))
  t309 = zext<?>(v8811)
  t310 = (v8812 << 0x3f)
  t311 = ((extract<0:0>((v8592 >> 0x3f)) == 0) ? v8592 : (v8592 & (v8592 - 0x8000000000000000)))
  t312 = (v8822 | v8814)
  t313 = (v8831 * v8824)
  t314 = concat(0x0, ((v8850 == 1) ? 0x1 : 0x0))
  t315 = zext<?>(v8856)
  t316 = (v8871 * v8824)
  t317 = (v8864 | v8877)
  t318 = (v8886 + v8873)
  t319 = (v8879 * v8888)
  t320 = (v8833 + v8896)
  t321 = (v8908 - v8896)
  t322 = (v8888 - v8896)
  t323 = (v8900 + v8932)
  t324 = (v8924 - v8932)
  t325 = (v8952 + v8936)
  t326 = (v9045 * v9041)
  t327 = (v9051 * v9041)
  t328 = (v9047 + v9039)
  t329 = (v9065 * v9039)
  t330 = (v9067 + v9053)
  t331 = (v9071 * v9079)
  t332 = (v9057 + v9081)
  t333 = (v9053 - v9081)
  t334 = (v9101 * v9039)
  t335 = (v9107 * v9109)
  t336 = (v9085 + v9111)
  t337 = (v9103 + v9093)
  t338 = (v9123 - v9111)
  t339 = (v9093 - v9111)
  t340 = (v9131 * v8877)
  t341 = (v9115 + v9147)
  t342 = (v9139 - v9147)
  t343 = concat(extract<63:8>(v9147), ((v5624 == 0) ? 0x1 : 0x0))
  t344 = concat(extract<63:8>(v9147), (((v5624 == 0) ? 0x1 : 0x0) | ((v5551 == 0) ? 0x1 : 0x0)))
  t345 = concat(extract<63:8>(v9147), ((((v5624 == 0) ? 0x1 : 0x0) | ((v5551 == 0) ? 0x1 : 0x0)) | ((v5478 == 0) ? 0x1 : 0x0)))
  t346 = concat(extract<63:8>(v9183), (v6365 | ((((v5624 == 0) ? 0x1 : 0x0) | ((v5551 == 0) ? 0x1 : 0x0)) | ((v5478 == 0) ? 0x1 : 0x0))))
  t347 = zext<?>(v9193)
  t348 = (v9194 | v8020)
  t349 = (v9205 + v5725)
  t350 = (v9207 * v9079)
  t351 = (v9219 - v9215)
  t352 = (v9221 * v9109)
  t353 = (v9229 + v9215)
  t354 = (v9241 - v9233)
  t355 = (v9251 + v9243)
  t356 = (v9253 * v8877)
  t357 = (v9261 + v9233)
  t358 = (v9296 | v8877)
  t359 = (v9298 * v9277)
  t360 = -(v9305)
  t361 = -(v2792)
  t362 = (v9203 | v9338)
  t363 = (v9391 - v9265)
  t364 = (v9417 * v9079)
  t365 = (v9407 - v9425)
  t366 = (v9437 * v9109)
  t367 = (v9429 - v9439)
  t368 = (v9454 + v9462)
  t369 = (v9464 + 0x102c91)
  t370 = (v9466 * v8877)
  t371 = (v9454 - v9474)
  t372 = (v9497 + v9489)
  t373 = (v9520 + v9151)
  t374 = (v9556 - v9549)
  t375 = (v9566 + v9558)
  t376 = (v9568 * v8040)
  t377 = (v9582 + v9576)
  t378 = (v9621 * v5696)
  t379 = (v9642 - v9629)
  t380 = (v9658 + v9650)
  t381 = (v9660 * v6367)
  t382 = (v9513 | v6473)
  t383 = (v9613 + v9629)
  t384 = (v9629 + v9611)
  t385 = (v9679 + v9668)
  t386 = (v9687 + v9668)
  t387 = -(v9703)
  t388 = (v9711 * v9672)
  t389 = (v9719 + v9695)
  t390 = (v9756 - v9744)
  t391 = (v9748 + v9766)
  t392 = (v9758 - v9766)
  t393 = (v9784 + v9768)
  t394 = -(v9811)
  t395 = (v9811 + v9369)
  t396 = (v9813 - v9369)
  t397 = (v9837 + v9821)
  t398 = (v9860 * v9373)
  t399 = (v9866 + v9862)
  t400 = (v9868 * v3650)
  t401 = (v9895 * v7474)
  t402 = -(v9903)
  t403 = (v9931 + v9915)
  t404 = (v9265 + v3520)
  t405 = (v9962 + v9954)
  t406 = (v9964 + v9401)
  t407 = (v9489 - v9507)
  t408 = (v10005 + v9997)
  t409 = (v10027 + v9425)
  t410 = (v10035 + v9439)
  t411 = (v10043 + v9474)
  t412 = (v10051 + v9507)
  t413 = (v10059 + v10015)
  t414 = (v10067 + v7111)
  t415 = (v10083 + v10075)
  t416 = (v10249 * v10247)
  t417 = (v10255 >> 0x20)
  t418 = (v10264 >> 0x3c)
  t419 = (v10257 >> (zext<64>(extract<7:0>(v10266)) & 0x3f))
  t420 = (v10273 ^ v10251)
  t421 = (v10280 * v10247)
  t422 = (v10287 ^ v10245)
  t423 = (v10298 * v10291)
  t424 = (v10304 ^ v10245)
  t425 = (v10306 ^ v10300)
  t426 = (v10320 * v10291)
  t427 = (v10326 ^ v10322)
  t428 = (v10335 * v10291)
  t429 = (v10341 - v10337)
  t430 = extract<63:56>(v2048)
  t431 = extract<55:48>(v2048)
  t432 = extract<47:40>(v2048)
  t433 = extract<39:32>(v2048)
  t434 = extract<31:24>(v2048)
  t435 = extract<23:16>(v2048)
  t436 = extract<15:8>(v2048)
  t437 = extract<63:56>(v2050)
  t438 = extract<55:48>(v2050)
  t439 = extract<47:40>(v2050)
  t440 = extract<39:32>(v2050)
  t441 = extract<31:24>(v2050)
  t442 = extract<23:16>(v2050)
  t443 = extract<15:8>(v2050)
  t444 = extract<63:56>(v2054)
  t445 = extract<55:48>(v2054)
  t446 = extract<47:40>(v2054)
  t447 = extract<39:32>(v2054)
  t448 = extract<31:24>(v2054)
  t449 = extract<23:16>(v2054)
  t450 = extract<15:8>(v2054)
  t451 = extract<63:56>(v2058)
  t452 = extract<55:48>(v2058)
  t453 = extract<47:40>(v2058)
  t454 = extract<39:32>(v2058)
  t455 = extract<31:24>(v2058)
  t456 = extract<23:16>(v2058)
  t457 = extract<15:8>(v2058)
  t458 = extract<63:56>(v2056)
  t459 = extract<55:48>(v2056)
  t460 = extract<47:40>(v2056)
  t461 = extract<39:32>(v2056)
  t462 = extract<31:24>(v2056)
  t463 = extract<23:16>(v2056)
  t464 = extract<15:8>(v2056)
  t465 = extract<63:56>(v2051)
  t466 = extract<55:48>(v2051)
  t467 = extract<47:40>(v2051)
  t468 = extract<39:32>(v2051)
  t469 = extract<31:24>(v2051)
  t470 = extract<23:16>(v2051)
  t471 = extract<15:8>(v2051)
  t472 = extract<63:56>(v2053)
  t473 = extract<55:48>(v2053)
  t474 = extract<47:40>(v2053)
  t475 = extract<39:32>(v2053)
  t476 = extract<31:24>(v2053)
  t477 = extract<23:16>(v2053)
  t478 = extract<15:8>(v2053)
  t479 = extract<63:56>(v2055)
  t480 = extract<55:48>(v2055)
  t481 = extract<47:40>(v2055)
  t482 = extract<39:32>(v2055)
  t483 = extract<31:24>(v2055)
  t484 = extract<23:16>(v2055)
  t485 = extract<15:8>(v2055)
  t486 = extract<63:56>(v2057)
  t487 = extract<55:48>(v2057)
  t488 = extract<47:40>(v2057)
  t489 = extract<39:32>(v2057)
  t490 = extract<31:24>(v2057)
  t491 = extract<23:16>(v2057)
  t492 = extract<15:8>(v2057)
  t493 = extract<63:56>(v2403)
  t494 = extract<55:48>(v2403)
  t495 = extract<47:40>(v2403)
  t496 = extract<39:32>(v2403)
  t497 = extract<31:24>(v2403)
  t498 = extract<23:16>(v2403)
  t499 = extract<15:8>(v2403)
  t500 = extract<63:56>(v2059)
  t501 = extract<55:48>(v2059)
  t502 = extract<47:40>(v2059)
  t503 = extract<39:32>(v2059)
  t504 = extract<31:24>(v2059)
  t505 = extract<23:16>(v2059)
  t506 = extract<15:8>(v2059)
  t507 = extract<63:56>(v2049)
  t508 = extract<55:48>(v2049)
  t509 = extract<47:40>(v2049)
  t510 = extract<39:32>(v2049)
  t511 = extract<31:24>(v2049)
  t512 = extract<23:16>(v2049)
  t513 = extract<15:8>(v2049)
  t514 = extract<63:56>(v2792)
  t515 = extract<55:48>(v2792)
  t516 = extract<47:40>(v2792)
  t517 = extract<39:32>(v2792)
  t518 = extract<31:24>(v2792)
  t519 = extract<23:16>(v2792)
  t520 = extract<15:8>(v2792)
  t521 = extract<31:0>(v2921)
  t522 = extract<63:56>(v3533)
  t523 = extract<55:48>(v3533)
  t524 = extract<47:40>(v3533)
  t525 = extract<39:32>(v3533)
  t526 = extract<31:24>(v3533)
  t527 = extract<23:16>(v3533)
  t528 = extract<15:8>(v3533)
  t529 = extract<63:56>(v3546)
  t530 = extract<55:48>(v3546)
  t531 = extract<47:40>(v3546)
  t532 = extract<39:32>(v3546)
  t533 = extract<31:24>(v3546)
  t534 = extract<23:16>(v3546)
  t535 = extract<15:8>(v3546)
  t536 = extract<63:56>(v3572)
  t537 = extract<55:48>(v3572)
  t538 = extract<47:40>(v3572)
  t539 = extract<39:32>(v3572)
  t540 = extract<31:24>(v3572)
  t541 = extract<23:16>(v3572)
  t542 = extract<15:8>(v3572)
  t543 = extract<63:56>(v3585)
  t544 = extract<55:48>(v3585)
  t545 = extract<47:40>(v3585)
  t546 = extract<39:32>(v3585)
  t547 = extract<31:24>(v3585)
  t548 = extract<23:16>(v3585)
  t549 = extract<15:8>(v3585)
  t550 = extract<63:56>(v3611)
  t551 = extract<55:48>(v3611)
  t552 = extract<47:40>(v3611)
  t553 = extract<39:32>(v3611)
  t554 = extract<31:24>(v3611)
  t555 = extract<23:16>(v3611)
  t556 = extract<15:8>(v3611)
  t557 = extract<63:56>(v3624)
  t558 = extract<55:48>(v3624)
  t559 = extract<47:40>(v3624)
  t560 = extract<39:32>(v3624)
  t561 = extract<31:24>(v3624)
  t562 = extract<23:16>(v3624)
  t563 = extract<15:8>(v3624)
  t564 = extract<63:56>(v3637)
  t565 = extract<55:48>(v3637)
  t566 = extract<47:40>(v3637)
  t567 = extract<39:32>(v3637)
  t568 = extract<31:24>(v3637)
  t569 = extract<23:16>(v3637)
  t570 = extract<15:8>(v3637)
  t571 = extract<63:56>(v3650)
  t572 = extract<55:48>(v3650)
  t573 = extract<47:40>(v3650)
  t574 = extract<39:32>(v3650)
  t575 = extract<31:24>(v3650)
  t576 = extract<23:16>(v3650)
  t577 = extract<15:8>(v3650)
  t578 = extract<63:56>(v3663)
  t579 = extract<55:48>(v3663)
  t580 = extract<47:40>(v3663)
  t581 = extract<39:32>(v3663)
  t582 = extract<31:24>(v3663)
  t583 = extract<23:16>(v3663)
  t584 = extract<15:8>(v3663)
  t585 = extract<63:56>(v3973)
  t586 = extract<55:48>(v3973)
  t587 = extract<47:40>(v3973)
  t588 = extract<39:32>(v3973)
  t589 = extract<31:24>(v3973)
  t590 = extract<23:16>(v3973)
  t591 = extract<15:8>(v3973)
  t592 = ((v5478 == 0) ? 0x1 : 0x0)
  t593 = ((v5551 == 0) ? 0x1 : 0x0)
  t594 = ((v5624 == 0) ? 0x1 : 0x0)
  t595 = (extract<31:0>(v5653) & 0x1)
  t596 = extract<63:56>(v5696)
  t597 = extract<55:48>(v5696)
  t598 = extract<47:40>(v5696)
  t599 = extract<39:32>(v5696)
  t600 = extract<31:24>(v5695)
  t601 = extract<23:16>(v5695)
  t602 = extract<15:8>(v5695)
  t603 = extract<63:56>(v5725)
  t604 = extract<55:48>(v5725)
  t605 = extract<47:40>(v5725)
  t606 = extract<39:32>(v5725)
  t607 = extract<31:24>(v5725)
  t608 = extract<23:16>(v5725)
  t609 = extract<15:8>(v5725)
  t610 = extract<63:56>(v6049)
  t611 = extract<55:48>(v6049)
  t612 = extract<47:40>(v6049)
  t613 = extract<39:32>(v6049)
  t614 = extract<31:24>(v6049)
  t615 = extract<23:16>(v6049)
  t616 = extract<15:8>(v6049)
  t617 = extract<31:0>(v5828)
  t618 = (((v6072 == 0) ? 0x1 : 0x0) & 0x1)
  t619 = zext<?>(v6365)
  t620 = extract<63:56>(v6367)
  t621 = extract<55:48>(v6367)
  t622 = extract<47:40>(v6367)
  t623 = extract<39:32>(v6367)
  t624 = extract<31:24>(v6366)
  t625 = extract<23:16>(v6366)
  t626 = extract<15:8>(v6366)
  t627 = (0x1 & extract<31:0>(v6417))
  t628 = extract<63:56>(v6473)
  t629 = extract<55:48>(v6473)
  t630 = extract<47:40>(v6473)
  t631 = extract<39:32>(v6473)
  t632 = extract<31:24>(v6472)
  t633 = extract<23:16>(v6472)
  t634 = extract<15:8>(v6472)
  t635 = extract<63:56>(v6504)
  t636 = extract<55:48>(v6504)
  t637 = extract<47:40>(v6504)
  t638 = extract<39:32>(v6504)
  t639 = extract<31:24>(v6504)
  t640 = extract<23:16>(v6504)
  t641 = extract<15:8>(v6504)
  t642 = extract<63:56>(v7111)
  t643 = extract<55:48>(v7111)
  t644 = extract<47:40>(v7111)
  t645 = extract<39:32>(v7111)
  t646 = extract<31:24>(v7111)
  t647 = extract<23:16>(v7111)
  t648 = extract<15:8>(v7111)
  t649 = extract<31:0>(v7130)
  t650 = (v7132 & 0x1fffff)
  t651 = extract<31:24>(v7137)
  t652 = extract<23:16>(v7137)
  t653 = extract<15:8>(v7137)
  t654 = extract<7:0>(v7137)
  t655 = extract<31:0>((0x8 + v7130))
  t656 = (v7154 & 0x1fffff)
  t657 = extract<31:0>(v7169)
  t658 = (v7176 & 0x1fffff)
  t659 = extract<31:24>(v7179)
  t660 = extract<23:16>(v7179)
  t661 = extract<15:8>(v7179)
  t662 = (v7157 - 0x8)
  t663 = extract<31:0>((v7211 + v7169))
  t664 = extract<31:0>(v7234)
  t665 = (v7241 & 0x1fffff)
  t666 = extract<31:24>(v7244)
  t667 = extract<23:16>(v7244)
  t668 = extract<15:8>(v7244)
  t669 = (v7213 & 0x1fffff)
  t670 = (extract<31:0>(v7273) & extract<31:0>(v7211))
  t671 = (v7275 + extract<31:0>(v7234))
  t672 = (v7213 | v7283)
  t673 = (v7292 & 0x1fffff)
  t674 = extract<63:56>(v7327)
  t675 = extract<55:48>(v7327)
  t676 = extract<47:40>(v7327)
  t677 = extract<39:32>(v7327)
  t678 = extract<31:24>(v7327)
  t679 = extract<23:16>(v7327)
  t680 = extract<15:8>(v7327)
  t681 = ((((v7205 == 1) ? 0x1 : 0x0) & ((v7339 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v7327))
  t682 = zext<?>(v7368)
  t683 = extract<63:56>(v7421)
  t684 = extract<55:48>(v7421)
  t685 = extract<47:40>(v7421)
  t686 = extract<39:32>(v7421)
  t687 = extract<31:24>(v7420)
  t688 = extract<23:16>(v7420)
  t689 = extract<15:8>(v7420)
  t690 = extract<63:56>(v7434)
  t691 = extract<55:48>(v7434)
  t692 = extract<47:40>(v7434)
  t693 = extract<39:32>(v7434)
  t694 = extract<31:24>(v7434)
  t695 = extract<23:16>(v7434)
  t696 = extract<15:8>(v7434)
  t697 = extract<63:56>(v7452)
  t698 = extract<55:48>(v7452)
  t699 = extract<47:40>(v7452)
  t700 = extract<39:32>(v7452)
  t701 = extract<31:24>(v7452)
  t702 = extract<23:16>(v7452)
  t703 = extract<15:8>(v7452)
  t704 = extract<63:56>(v7474)
  t705 = extract<55:48>(v7474)
  t706 = extract<47:40>(v7474)
  t707 = extract<39:32>(v7474)
  t708 = extract<31:24>(v7474)
  t709 = extract<23:16>(v7474)
  t710 = extract<15:8>(v7474)
  t711 = extract<63:56>(v7536)
  t712 = extract<55:48>(v7536)
  t713 = extract<47:40>(v7536)
  t714 = extract<39:32>(v7536)
  t715 = extract<31:24>(v7536)
  t716 = extract<23:16>(v7536)
  t717 = extract<15:8>(v7536)
  t718 = extract<31:0>(v7325)
  t719 = (v7636 + 0x8)
  t720 = (v7636 & 0x1fffff)
  t721 = (v7655 & 0x1fffff)
  t722 = (v7137 - v7664)
  t723 = extract<31:0>((v7695 + v7169))
  t724 = (v7753 & 0x1fffff)
  t725 = (v7672 - v7664)
  t726 = (v7753 + zext<?>(v7768))
  t727 = (v7774 & 0x1fffff)
  t728 = (v7179 - v7758)
  t729 = extract<31:0>(v7695)
  t730 = extract<31:0>(v7840)
  t731 = (v7842 & extract<31:0>(v7695))
  t732 = (v7845 | extract<31:0>(v7822))
  t733 = extract<31:0>((v7854 + v7234))
  t734 = (v7861 & 0x1fffff)
  t735 = (v7799 - v7758)
  t736 = ((v7853 + extract<31:0>(v7234)) + zext<?>(v7874))
  t737 = (v7882 & 0x1fffff)
  t738 = (v7864 - v7916)
  t739 = (v7244 - v7864)
  t740 = (((((~(v7973) & ~(v7977)) == 1) ? 0x1 : 0x0) | (((v7960 == 1) ? 0x1 : 0x0) & ((((~(v7816) & ~(v7820)) == 1) ? 0x1 : 0x0) | (((v7838 == 1) ? 0x1 : 0x0) & (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v7926) & ~(v7930)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v7327)))
  t741 = zext<?>(v7995)
  t742 = extract<63:56>(v8020)
  t743 = extract<55:48>(v8020)
  t744 = extract<47:40>(v8020)
  t745 = extract<39:32>(v8020)
  t746 = extract<31:24>(v8020)
  t747 = extract<23:16>(v8020)
  t748 = extract<15:8>(v8020)
  t749 = extract<63:56>(v8040)
  t750 = extract<55:48>(v8040)
  t751 = extract<47:40>(v8040)
  t752 = extract<39:32>(v8040)
  t753 = extract<31:24>(v8040)
  t754 = extract<23:16>(v8040)
  t755 = extract<15:8>(v8040)
  t756 = extract<63:56>(v8072)
  t757 = extract<55:48>(v8072)
  t758 = extract<47:40>(v8072)
  t759 = extract<39:32>(v8072)
  t760 = extract<31:24>(v8072)
  t761 = extract<23:16>(v8072)
  t762 = extract<15:8>(v8072)
  t763 = extract<63:56>(v8201)
  t764 = extract<55:48>(v8201)
  t765 = extract<47:40>(v8201)
  t766 = extract<39:32>(v8201)
  t767 = extract<31:24>(v8201)
  t768 = extract<23:16>(v8201)
  t769 = extract<15:8>(v8201)
  t770 = extract<31:0>((v8220 + v8222))
  t771 = extract<31:0>((v8197 + v8225))
  t772 = (v8224 & 0x1fffff)
  t773 = (v8227 & 0x1fffff)
  t774 = (v7137 - v8232)
  t775 = (extract<31:0>(v8252) + extract<31:0>(v8274))
  t776 = (extract<31:0>(v7169) + v8276)
  t777 = (v8285 & 0x1fffff)
  t778 = (v8232 - v8240)
  t779 = extract<31:0>(v8323)
  t780 = (extract<31:0>(v8306) + extract<31:0>(v8323))
  t781 = (v8285 + v8332)
  t782 = (v8341 & 0x1fffff)
  t783 = (extract<31:0>(v7234) + extract<31:0>(v8374))
  t784 = extract<63:56>(v8392)
  t785 = extract<55:48>(v8392)
  t786 = extract<47:40>(v8392)
  t787 = extract<39:32>(v8392)
  t788 = extract<31:24>(v8392)
  t789 = extract<23:16>(v8392)
  t790 = extract<15:8>(v8392)
  t791 = (v7179 - v8296)
  t792 = (v8276 & 0x1fffff)
  t793 = extract<31:0>(v8441)
  t794 = (v8443 & extract<31:0>(v8274))
  t795 = (v8446 | extract<31:0>(v8425))
  t796 = (v8296 - v8366)
  t797 = (v8332 & 0x1fffff)
  t798 = extract<31:0>(v8510)
  t799 = (v8521 & extract<31:0>(v8323))
  t800 = (v8524 | extract<31:0>(v8477))
  t801 = (v8381 + v8454)
  t802 = (v8540 & 0x1fffff)
  t803 = (v8540 + extract<31:0>(v8392))
  t804 = (v8559 + v8532)
  t805 = (0x1fffff & v8568)
  t806 = (extract<31:0>(v8601) ^ extract<31:0>(v7327))
  t807 = (v7244 - v8551)
  t808 = (v8454 + extract<31:0>(v8374))
  t809 = (v8654 & 0x1fffff)
  t810 = (v8551 - v8577)
  t811 = extract<63:56>(v8703)
  t812 = extract<55:48>(v8703)
  t813 = extract<47:40>(v8703)
  t814 = extract<39:32>(v8703)
  t815 = extract<31:24>(v8703)
  t816 = extract<23:16>(v8703)
  t817 = extract<15:8>(v8703)
  t818 = extract<63:56>(v8716)
  t819 = extract<55:48>(v8716)
  t820 = extract<47:40>(v8716)
  t821 = extract<39:32>(v8716)
  t822 = extract<31:24>(v8716)
  t823 = extract<23:16>(v8716)
  t824 = extract<15:8>(v8716)
  t825 = extract<63:56>(v8729)
  t826 = extract<55:48>(v8729)
  t827 = extract<47:40>(v8729)
  t828 = extract<39:32>(v8729)
  t829 = extract<31:24>(v8729)
  t830 = extract<23:16>(v8729)
  t831 = extract<15:8>(v8729)
  t832 = extract<63:56>(v8742)
  t833 = extract<55:48>(v8742)
  t834 = extract<47:40>(v8742)
  t835 = extract<39:32>(v8742)
  t836 = extract<31:24>(v8742)
  t837 = extract<23:16>(v8742)
  t838 = extract<15:8>(v8742)
  t839 = (v8532 + extract<31:0>(v8392))
  t840 = (v8771 & 0x1fffff)
  t841 = (((((v8785 == 1) ? 0x1 : 0x0) & ((((~(v8471) & ~(v8475)) == 1) ? 0x1 : 0x0) | (((v8508 == 1) ? 0x1 : 0x0) & v8329))) | (((~(v8695) & ~(v8699)) == 1) ? 0x1 : 0x0)) ^ (((((v8668 == 1) ? 0x1 : 0x0) & ((((~(v8419) & ~(v8423)) == 1) ? 0x1 : 0x0) | (((v8439 == 1) ? 0x1 : 0x0) & (((~(v8268) & ~(v8272)) == 1) ? 0x1 : 0x0)))) | (((~(v8632) & ~(v8636)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8616) ^ extract<7:0>(v8608))))
  t842 = zext<?>(v8810)
  t843 = (extract<31:0>(v8854) & extract<31:0>(v8852))
  t844 = extract<63:56>(v8956)
  t845 = extract<55:48>(v8956)
  t846 = extract<47:40>(v8956)
  t847 = extract<39:32>(v8956)
  t848 = extract<31:24>(v8956)
  t849 = extract<23:16>(v8956)
  t850 = extract<15:8>(v8956)
  t851 = (v6365 | ((((v5624 == 0) ? 0x1 : 0x0) | ((v5551 == 0) ? 0x1 : 0x0)) | ((v5478 == 0) ? 0x1 : 0x0)))
  t852 = zext<?>(v9192)
  t853 = extract<63:56>(v9277)
  t854 = extract<55:48>(v9277)
  t855 = extract<47:40>(v9277)
  t856 = extract<39:32>(v9277)
  t857 = extract<31:24>(v9277)
  t858 = extract<23:16>(v9277)
  t859 = extract<15:8>(v9277)
  t860 = extract<63:56>(v9305)
  t861 = extract<55:48>(v9305)
  t862 = extract<47:40>(v9305)
  t863 = extract<39:32>(v9305)
  t864 = extract<31:24>(v9305)
  t865 = extract<23:16>(v9305)
  t866 = extract<15:8>(v9305)
  t867 = extract<63:56>(v9340)
  t868 = extract<55:48>(v9340)
  t869 = extract<47:40>(v9340)
  t870 = extract<39:32>(v9340)
  t871 = extract<31:24>(v9340)
  t872 = extract<23:16>(v9340)
  t873 = extract<15:8>(v9340)
  t874 = extract<63:56>(v9373)
  t875 = extract<55:48>(v9373)
  t876 = extract<47:40>(v9373)
  t877 = extract<39:32>(v9373)
  t878 = extract<31:24>(v9373)
  t879 = extract<23:16>(v9373)
  t880 = extract<15:8>(v9373)
  t881 = extract<63:56>(v9439)
  t882 = extract<55:48>(v9439)
  t883 = extract<47:40>(v9439)
  t884 = extract<39:32>(v9439)
  t885 = extract<31:24>(v9439)
  t886 = extract<23:16>(v9439)
  t887 = extract<15:8>(v9439)
  t888 = extract<63:56>(v9474)
  t889 = extract<55:48>(v9474)
  t890 = extract<47:40>(v9474)
  t891 = extract<39:32>(v9474)
  t892 = extract<31:24>(v9474)
  t893 = extract<23:16>(v9474)
  t894 = extract<15:8>(v9474)
  t895 = extract<63:56>(v9524)
  t896 = extract<55:48>(v9524)
  t897 = extract<47:40>(v9524)
  t898 = extract<39:32>(v9524)
  t899 = extract<31:24>(v9524)
  t900 = extract<23:16>(v9524)
  t901 = extract<15:8>(v9524)
  t902 = extract<63:56>(v9590)
  t903 = extract<55:48>(v9590)
  t904 = extract<47:40>(v9590)
  t905 = extract<39:32>(v9590)
  t906 = extract<31:24>(v9590)
  t907 = extract<23:16>(v9590)
  t908 = extract<15:8>(v9590)
  t909 = extract<63:56>(v9723)
  t910 = extract<55:48>(v9723)
  t911 = extract<47:40>(v9723)
  t912 = extract<39:32>(v9723)
  t913 = extract<31:24>(v9723)
  t914 = extract<23:16>(v9723)
  t915 = extract<15:8>(v9723)
  t916 = extract<63:56>(v9788)
  t917 = extract<55:48>(v9788)
  t918 = extract<47:40>(v9788)
  t919 = extract<39:32>(v9788)
  t920 = extract<31:24>(v9788)
  t921 = extract<23:16>(v9788)
  t922 = extract<15:8>(v9788)
  t923 = extract<63:56>(v9841)
  t924 = extract<55:48>(v9841)
  t925 = extract<47:40>(v9841)
  t926 = extract<39:32>(v9841)
  t927 = extract<31:24>(v9841)
  t928 = extract<23:16>(v9841)
  t929 = extract<15:8>(v9841)
  t930 = extract<63:56>(v9876)
  t931 = extract<55:48>(v9876)
  t932 = extract<47:40>(v9876)
  t933 = extract<39:32>(v9876)
  t934 = extract<31:24>(v9876)
  t935 = extract<23:16>(v9876)
  t936 = extract<15:8>(v9876)
  t937 = extract<63:56>(v9935)
  t938 = extract<55:48>(v9935)
  t939 = extract<47:40>(v9935)
  t940 = extract<39:32>(v9935)
  t941 = extract<31:24>(v9935)
  t942 = extract<23:16>(v9935)
  t943 = extract<15:8>(v9935)
  t944 = extract<63:56>(v9972)
  t945 = extract<55:48>(v9972)
  t946 = extract<47:40>(v9972)
  t947 = extract<39:32>(v9972)
  t948 = extract<31:24>(v9972)
  t949 = extract<23:16>(v9972)
  t950 = extract<15:8>(v9972)
  t951 = extract<63:56>(v10141)
  t952 = extract<55:48>(v10141)
  t953 = extract<47:40>(v10141)
  t954 = extract<39:32>(v10141)
  t955 = extract<31:24>(v10141)
  t956 = extract<23:16>(v10141)
  t957 = extract<15:8>(v10141)
  t958 = extract<63:56>(v10173)
  t959 = extract<55:48>(v10173)
  t960 = extract<47:40>(v10173)
  t961 = extract<39:32>(v10173)
  t962 = extract<31:24>(v10173)
  t963 = extract<23:16>(v10173)
  t964 = extract<15:8>(v10173)
  t965 = extract<63:56>(v10171)
  t966 = extract<55:48>(v10171)
  t967 = extract<47:40>(v10171)
  t968 = extract<39:32>(v10171)
  t969 = extract<31:24>(v10171)
  t970 = extract<23:16>(v10171)
  t971 = extract<15:8>(v10171)
  t972 = extract<7:0>(v10337)
  t973 = (0x2 * extract<7:0>(v10337))
  t974 = (0x3 * extract<7:0>(v10337))
  t975 = (0x4 * extract<7:0>(v10337))
  t976 = (0x5 * extract<7:0>(v10337))
  t977 = (0x6 * extract<7:0>(v10337))
  t978 = (0x7 * extract<7:0>(v10337))
  t979 = (0x8 * extract<7:0>(v10337))
  t980 = (0x9 * extract<7:0>(v10337))
  t981 = (0xa * extract<7:0>(v10337))
  t982 = (0xb * extract<7:0>(v10337))
  t983 = (0xc * extract<7:0>(v10337))
  t984 = (0xd * extract<7:0>(v10337))
  t985 = (0xe * extract<7:0>(v10337))
  t986 = (0xf * extract<7:0>(v10337))
  t987 = (0x10 * extract<7:0>(v10337))
  t988 = (0x11 * extract<7:0>(v10337))
  t989 = (0x12 * extract<7:0>(v10337))
  t990 = (0x13 * extract<7:0>(v10337))
  t991 = (0x14 * extract<7:0>(v10337))
  t992 = (0x15 * extract<7:0>(v10337))
  t993 = (0x16 * extract<7:0>(v10337))
  t994 = (0x17 * extract<7:0>(v10337))
  t995 = (0x18 * extract<7:0>(v10337))
  t996 = (0x19 * extract<7:0>(v10337))
  t997 = (0x1a * extract<7:0>(v10337))
  t998 = (0x1b * extract<7:0>(v10337))
  t999 = (0x1c * extract<7:0>(v10337))
  t1000 = (0x1d * extract<7:0>(v10337))
  t1001 = (0x1e * extract<7:0>(v10337))
  t1002 = (0x1f * extract<7:0>(v10337))
  t1003 = (0x20 * extract<7:0>(v10337))
  t1004 = (0x21 * extract<7:0>(v10337))
  t1005 = (0x22 * extract<7:0>(v10337))
  t1006 = (0x23 * extract<7:0>(v10337))
  t1007 = (0x24 * extract<7:0>(v10337))
  t1008 = (0x25 * extract<7:0>(v10337))
  t1009 = (0x26 * extract<7:0>(v10337))
  t1010 = (0x27 * extract<7:0>(v10337))
  t1011 = (0x28 * extract<7:0>(v10337))
  t1012 = (0x29 * extract<7:0>(v10337))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142556b18: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a07e15: mov rbp, rsp
    rbp = v2770;

    // 0x142a07e1f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142a07e2b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142a07e3a: mov rax, rsi
    rax = v2807;

    // 0x142a07e3d: mov r8, rsi
    r8 = v2807;

    // 0x142a07e40: sub rax, rcx
    rax = t1;

    // 0x142a07e70: mov rdi, rsi
    rdi = v2868;

    // 0x142a07e8d: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x142a07ea2: setb bl
    rbx = t2;

    // 0x142a07eb8: mov rcx, r8
    rcx = v2811;

    // 0x142a07ed6: mov ecx, ebx
    rcx = t3;

    // 0x142a07ed8: or cl, dil
    rcx = t4;

    // 0x142a07ee2: imul rax, rcx
    rax = v2813;

    // 0x142a07ee6: imul rsi, rcx
    rsi = v2978;

    // 0x142a07f36: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142a07f52: mov r15, rdi
    r15 = v3128;

    // 0x142a07f55: mov r14, rdi
    r14 = v3128;

    // 0x142a07f58: xor r15, rbx
    r15 = v3130;

    // 0x142a07f5f: mov rcx, r15
    rcx = v3143;

    // 0x142a07f66: mov rdi, r15
    rdi = v3143;

    // 0x142a07f8e: mov rbx, r14
    rbx = v3134;

    // 0x142a07f91: xor rbx, r8
    rbx = v3193;

    // 0x142a07f98: mov rcx, rbx
    rcx = v3204;

    // 0x142a07f9f: mov r15, rbx
    r15 = v3204;

    // 0x142a07fb3: mov r13, r15
    r13 = v3240;

    // 0x142a07fcd: mov rbx, r14
    rbx = v3134;

    // 0x142a07fd4: xor rbx, rdi
    rbx = v3262;

    // 0x142a07fdb: mov rcx, rbx
    rcx = v3284;

    // 0x142a07fe2: mov r15, rbx
    r15 = v3284;

    // 0x142a0800c: or rcx, r8
    rcx = v3255;

    // 0x142a0801d: mov rbx, r14
    rbx = v3134;

    // 0x142a08020: xor rbx, r8
    rbx = v3367;

    // 0x142a08027: mov rcx, rbx
    rcx = v3378;

    // 0x142a0802e: mov r15, rbx
    r15 = v3378;

    // 0x142a08059: mov rdi, rcx
    rdi = v3439;

    // 0x142a0806f: imul r10, rdi
    r10 = v3174;

    // 0x142a08073: mov r8, rdi
    r8 = v3446;

    // 0x142a08079: mov r9, qword ptr [rbp - 0x50]
    r9 = v2909;

    // 0x142a08083: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3064;

    // 0x142a08087: imul rcx, rbx
    rcx = v3480;

    // 0x142a0808e: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142a08099: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x142a080a5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x142a080b7: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x142a080c0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x142a080cf: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142a080de: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x142a080ed: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142a080fc: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142a0810b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142a0811a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142a08129: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x142a0814f: mov rdx, r11
    rdx = v2805;

    // 0x142a08155: mov rcx, rsi
    rcx = v3637;

    // 0x142a08158: mov r11, r9
    r11 = v3488;

    // 0x142a0815b: sub rcx, r9
    rcx = t5;

    // 0x142a0815e: add rcx, rax
    rcx = t6;

    // 0x142a0816e: mov rsi, rdx
    rsi = v3697;

    // 0x142a08171: sub rcx, rax
    rcx = t7;

    // 0x142a0817e: add rdx, rcx
    rdx = t8;

    // 0x142a08195: mov r10, r8
    r10 = v3478;

    // 0x142a0819c: imul rdx, r8
    rdx = v3747;

    // 0x142a081a0: mov rax, rcx
    rax = v3765;

    // 0x142a081ad: add rax, rdx
    rax = t9;

    // 0x142a081b0: mov r9, rax
    r9 = v3813;

    // 0x142a081c7: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2938;

    // 0x142a081e8: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3088;

    // 0x142a081fc: imul rax, qword ptr [rbp - 0x30]
    rax = v3855;

    // 0x142a08214: imul rsi, r10
    rsi = v3884;

    // 0x142a08221: imul rdx, rbx
    rdx = v3926;

    // 0x142a0822f: imul r9, rbx
    r9 = v3821;

    // 0x142a0823f: mov rsi, rdi
    rsi = v3693;

    // 0x142a08262: mov rax, rdi
    rax = v3693;

    // 0x142a08270: mov r12, rdi
    r12 = v3693;

    // 0x142a082b3: mov r10, rsi
    r10 = v3990;

    // 0x142a082ba: mov r8, rsi
    r8 = v3990;

    // 0x142a08338: mov rax, qword ptr [rbp - 0x68]
    rax = v3990;

    // 0x142a08379: btr r9, 0x3f
    r9 = v4363;

    // 0x142a0837e: or r9, rax
    r9 = v4515;

    // 0x142a0838b: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3735;

    // 0x142a08398: mov rbx, r9
    rbx = v4517;

    // 0x142a083af: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3765;

    // 0x142a083bd: mov r11, qword ptr [rbp - 0x50]
    r11 = v2909;

    // 0x142a083c1: mov rax, r11
    rax = v4578;

    // 0x142a083d1: mov r15, qword ptr [rbp - 0x48]
    r15 = v3478;

    // 0x142a083d5: imul rdx, r15
    rdx = v4570;

    // 0x142a083dc: mov r10, rdx
    r10 = v4606;

    // 0x142a08423: mov r9, rdi
    r9 = v4654;

    // 0x142a08426: mov rdi, r11
    rdi = v4578;

    // 0x142a0843f: mov rdi, r15
    rdi = v4600;

    // 0x142a08442: imul rsi, r15
    rsi = v4644;

    // 0x142a08449: mov r15, rdx
    r15 = v4715;

    // 0x142a0844c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2938;

    // 0x142a08453: imul rdx, qword ptr [rbp - 0x30]
    rdx = v4727;

    // 0x142a08458: mov rsi, rdx
    rsi = v4735;

    // 0x142a0847c: imul rdx, rdi
    rdx = v4760;

    // 0x142a08489: mov r13, qword ptr [rbp - 0x20]
    r13 = v3064;

    // 0x142a0848d: imul rcx, r13
    rcx = v4788;

    // 0x142a084d9: imul rdx, r13
    rdx = v4857;

    // 0x142a084f1: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3115;

    // 0x142a084f8: mov rsi, r8
    rsi = v4908;

    // 0x142a084fb: xor rsi, rdx
    rsi = v4906;

    // 0x142a08502: mov rcx, rsi
    rcx = v4919;

    // 0x142a08509: mov rax, rsi
    rax = v4919;

    // 0x142a0851d: mov r9, r8
    r9 = v4908;

    // 0x142a08520: mov r11, r8
    r11 = v4908;

    // 0x142a08523: xor r9, rdi
    r9 = v4948;

    // 0x142a0852a: mov rcx, r9
    rcx = v4961;

    // 0x142a08531: mov r8, r9
    r8 = v4961;

    // 0x142a08538: shr r8, cl
    r8 = v4976;

    // 0x142a08563: mov rdx, r11
    rdx = v4952;

    // 0x142a08566: xor rdx, rax
    rdx = v5029;

    // 0x142a0856d: mov rcx, rdx
    rcx = v5040;

    // 0x142a08574: mov rsi, rdx
    rsi = v5040;

    // 0x142a0857b: shr rsi, cl
    rsi = v5055;

    // 0x142a0859f: mov rsi, r11
    rsi = v4952;

    // 0x142a085a2: xor rsi, rax
    rsi = v5096;

    // 0x142a085a9: mov rcx, rsi
    rcx = v5107;

    // 0x142a085b0: mov r9, rsi
    r9 = v5107;

    // 0x142a085d1: imul r12, r13
    r12 = v4558;

    // 0x142a085d8: imul r10, r13
    r10 = v4614;

    // 0x142a085e0: imul r15, r13
    r15 = v4723;

    // 0x142a085fa: mov rsi, r11
    rsi = v4952;

    // 0x142a085fd: xor rsi, rdx
    rsi = v5221;

    // 0x142a08604: mov rcx, rsi
    rcx = v5232;

    // 0x142a0860b: mov r9, rsi
    r9 = v5232;

    // 0x142a08631: mov r8, rdx
    r8 = v5296;

    // 0x142a0863e: mov r11, qword ptr [rbp - 0x40]
    r11 = v3572;

    // 0x142a08642: mov rsi, r11
    rsi = v5302;

    // 0x142a08645: xor rsi, rdx
    rsi = t10;

    // 0x142a08648: imul rsi, rdx
    rsi = t11;

    // 0x142a0864c: mov rcx, rsi
    rcx = v5313;

    // 0x142a0864f: shr rcx, 0x3c
    rcx = t12;

    // 0x142a08653: mov r9, rsi
    r9 = v5313;

    // 0x142a08656: shr r9, 0x20
    r9 = t13;

    // 0x142a0865a: shr r9, cl
    r9 = t14;

    // 0x142a08664: xor r9, rsi
    r9 = t15;

    // 0x142a08667: imul r9, rdx
    r9 = t16;

    // 0x142a08675: mov rdx, r11
    rdx = v5302;

    // 0x142a08678: xor rdx, rax
    rdx = t17;

    // 0x142a0867b: imul rdx, rax
    rdx = t18;

    // 0x142a0867f: mov rcx, rdx
    rcx = v5382;

    // 0x142a08682: shr rcx, 0x3c
    rcx = t19;

    // 0x142a08686: mov rsi, rdx
    rsi = v5382;

    // 0x142a08689: shr rsi, 0x20
    rsi = t20;

    // 0x142a0868d: shr rsi, cl
    rsi = t21;

    // 0x142a08690: xor rsi, rdx
    rsi = t22;

    // 0x142a08693: imul rsi, rax
    rsi = t23;

    // 0x142a086b9: sub r8, rdi
    r8 = v5450;

    // 0x142a086bc: imul r8, rax
    r8 = v5452;

    // 0x142a086c0: xor rsi, r9
    rsi = t24;

    // 0x142a086cd: xor rax, rsi
    rax = t25;

    // 0x142a086de: mov rsi, r11
    rsi = v5302;

    // 0x142a086e1: mov rbx, r11
    rbx = v5302;

    // 0x142a086e4: xor rsi, rdx
    rsi = t26;

    // 0x142a086e7: imul rsi, rdx
    rsi = t27;

    // 0x142a086eb: mov rcx, rsi
    rcx = v5497;

    // 0x142a086ee: shr rcx, 0x3c
    rcx = t28;

    // 0x142a086f2: mov r11, rsi
    r11 = v5497;

    // 0x142a086f5: shr r11, 0x20
    r11 = t29;

    // 0x142a086f9: shr r11, cl
    r11 = t30;

    // 0x142a086fc: xor r11, rsi
    r11 = t31;

    // 0x142a086ff: imul r11, rdx
    r11 = t32;

    // 0x142a08703: xor r11, r9
    r11 = t33;

    // 0x142a08710: xor rdx, r11
    rdx = t34;

    // 0x142a08721: mov r11, rbx
    r11 = v5488;

    // 0x142a08724: mov r14, rbx
    r14 = v5488;

    // 0x142a08727: xor r11, rsi
    r11 = t35;

    // 0x142a0872a: imul r11, rsi
    r11 = t36;

    // 0x142a0872e: mov rcx, r11
    rcx = v5570;

    // 0x142a08731: shr rcx, 0x3c
    rcx = t37;

    // 0x142a08735: mov rbx, r11
    rbx = v5570;

    // 0x142a08738: shr rbx, 0x20
    rbx = t38;

    // 0x142a0873c: shr rbx, cl
    rbx = t39;

    // 0x142a0873f: xor rbx, r11
    rbx = t40;

    // 0x142a08742: imul rbx, rsi
    rbx = t41;

    // 0x142a08746: xor rbx, r9
    rbx = t42;

    // 0x142a08753: xor rcx, rbx
    rcx = t43;

    // 0x142a0875a: or rdx, rax
    rdx = t44;

    // 0x142a0875f: or rdx, rcx
    rdx = t45;

    // 0x142a08762: sete al
    rax = t46;

    // 0x142a08765: mov r11, rax
    r11 = v5651;

    // 0x142a08772: mov rdx, r14
    rdx = v5561;

    // 0x142a08775: xor rdx, rax
    rdx = t47;

    // 0x142a08778: imul rdx, rax
    rdx = t48;

    // 0x142a0877c: mov rcx, rdx
    rcx = v5666;

    // 0x142a0877f: shr rcx, 0x3c
    rcx = t49;

    // 0x142a08783: mov rsi, rdx
    rsi = v5666;

    // 0x142a08786: shr rsi, 0x20
    rsi = t50;

    // 0x142a0878a: shr rsi, cl
    rsi = t51;

    // 0x142a0878d: and r11d, r10d
    r11 = t52;

    // 0x142a08794: xor rsi, rdx
    rsi = t53;

    // 0x142a08797: imul rsi, rax
    rsi = t54;

    // 0x142a0879b: xor rsi, r9
    rsi = t55;

    // 0x142a087a5: add r8, rdi
    r8 = v5460;

    // 0x142a087a8: mov rax, rsi
    rax = v5725;

    // 0x142a087ab: sub rax, r8
    rax = t56;

    // 0x142a087b8: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3585;

    // 0x142a087bf: mov rdi, r9
    rdi = v5763;

    // 0x142a087c2: xor rdi, rdx
    rdi = t57;

    // 0x142a087c5: imul rdi, rdx
    rdi = t58;

    // 0x142a087c9: mov rcx, rdi
    rcx = v5774;

    // 0x142a087cc: shr rcx, 0x3c
    rcx = t59;

    // 0x142a087d0: mov rsi, rdi
    rsi = v5774;

    // 0x142a087d3: shr rsi, 0x20
    rsi = t60;

    // 0x142a087d7: shr rsi, cl
    rsi = t61;

    // 0x142a087e4: add rbx, rax
    rbx = t62;

    // 0x142a087e7: xor rsi, rdi
    rsi = t63;

    // 0x142a087ea: imul rsi, rdx
    rsi = t64;

    // 0x142a087f8: mov rdi, r9
    rdi = v5763;

    // 0x142a087fb: mov r14, r9
    r14 = v5763;

    // 0x142a087fe: xor rdi, rdx
    rdi = t65;

    // 0x142a08801: imul rdi, rdx
    rdi = t66;

    // 0x142a08805: mov rcx, rdi
    rcx = v5837;

    // 0x142a08808: shr rcx, 0x3c
    rcx = t67;

    // 0x142a0880c: mov rax, rdi
    rax = v5837;

    // 0x142a0880f: shr rax, 0x20
    rax = t68;

    // 0x142a08813: shr rax, cl
    rax = t69;

    // 0x142a08816: xor rax, rdi
    rax = t70;

    // 0x142a08819: imul rax, rdx
    rax = t71;

    // 0x142a0881d: imul rbx, r11
    rbx = t72;

    // 0x142a08821: xor rsi, rax
    rsi = t73;

    // 0x142a08830: xor rdx, rsi
    rdx = t74;

    // 0x142a08833: sete cl
    rcx = t75;

    // 0x142a08847: xor r9, rdi
    r9 = t76;

    // 0x142a0884a: imul r9, rdi
    r9 = t77;

    // 0x142a0884e: mov rcx, r9
    rcx = v5926;

    // 0x142a08851: shr rcx, 0x3c
    rcx = t78;

    // 0x142a08855: mov rsi, r9
    rsi = v5926;

    // 0x142a08858: shr rsi, 0x20
    rsi = t79;

    // 0x142a0885c: shr rsi, cl
    rsi = t80;

    // 0x142a0885f: xor rsi, r9
    rsi = t81;

    // 0x142a08862: imul rsi, rdi
    rsi = t82;

    // 0x142a08866: xor rsi, rax
    rsi = t83;

    // 0x142a08873: mov r9, r14
    r9 = v5828;

    // 0x142a08876: xor r9, rdi
    r9 = t84;

    // 0x142a08879: imul r9, rdi
    r9 = t85;

    // 0x142a0887d: mov rcx, r9
    rcx = v5984;

    // 0x142a08880: shr rcx, 0x3c
    rcx = t86;

    // 0x142a08884: mov r11, r9
    r11 = v5984;

    // 0x142a08887: shr r11, 0x20
    r11 = t87;

    // 0x142a0888b: shr r11, cl
    r11 = t88;

    // 0x142a08898: xor rcx, rsi
    rcx = t89;

    // 0x142a0889b: xor r11, r9
    r11 = t90;

    // 0x142a0889e: imul r11, rdi
    r11 = t91;

    // 0x142a088a2: xor r11, rax
    r11 = t92;

    // 0x142a088af: xor rax, r11
    rax = t93;

    // 0x142a088b2: or rax, rcx
    rax = t94;

    // 0x142a088bc: or rdx, rax
    rdx = t95;

    // 0x142a088bf: setne dil
    rdi = t96;

    // 0x142a088c3: add rbx, r8
    rbx = t97;

    // 0x142a088c6: mov r8d, r14d
    r8 = t98;

    // 0x142a088d3: mov rdx, r8
    rdx = v6085;

    // 0x142a088d6: xor rdx, rax
    rdx = t99;

    // 0x142a088d9: imul rdx, rax
    rdx = t100;

    // 0x142a088dd: mov rcx, rdx
    rcx = v6098;

    // 0x142a088e0: shr rcx, 0x3c
    rcx = t101;

    // 0x142a088e4: mov r14, rdx
    r14 = v6098;

    // 0x142a088e7: shr r14, 0x20
    r14 = t102;

    // 0x142a088eb: shr r14, cl
    r14 = t103;

    // 0x142a088f8: mov r9, r8
    r9 = v6085;

    // 0x142a088fb: xor r9, rsi
    r9 = t104;

    // 0x142a088fe: imul r9, rsi
    r9 = t105;

    // 0x142a08902: mov rcx, r9
    rcx = v6138;

    // 0x142a08905: shr rcx, 0x3c
    rcx = t106;

    // 0x142a08909: mov r11, r9
    r11 = v6138;

    // 0x142a0890c: shr r11, 0x20
    r11 = t107;

    // 0x142a08910: shr r11, cl
    r11 = t108;

    // 0x142a08913: xor r14, rdx
    r14 = t109;

    // 0x142a08916: imul r14, rax
    r14 = t110;

    // 0x142a0891a: xor r11, r9
    r11 = t111;

    // 0x142a0891d: imul r11, rsi
    r11 = t112;

    // 0x142a08921: xor r11, r14
    r11 = t113;

    // 0x142a0892e: xor rax, r11
    rax = t114;

    // 0x142a0893b: mov rsi, r8
    rsi = v6085;

    // 0x142a0893e: xor rsi, rdx
    rsi = t115;

    // 0x142a08941: imul rsi, rdx
    rsi = t116;

    // 0x142a08945: mov rcx, rsi
    rcx = v6216;

    // 0x142a08948: shr rcx, 0x3c
    rcx = t117;

    // 0x142a0894c: mov r9, rsi
    r9 = v6216;

    // 0x142a0894f: shr r9, 0x20
    r9 = t118;

    // 0x142a08953: shr r9, cl
    r9 = t119;

    // 0x142a08956: xor r9, rsi
    r9 = t120;

    // 0x142a08959: imul r9, rdx
    r9 = t121;

    // 0x142a0895d: xor r9, r14
    r9 = t122;

    // 0x142a0896a: xor rdx, r9
    rdx = t123;

    // 0x142a08977: mov r9, r8
    r9 = v6085;

    // 0x142a0897a: xor r9, rsi
    r9 = t124;

    // 0x142a0897d: imul r9, rsi
    r9 = t125;

    // 0x142a08981: mov rcx, r9
    rcx = v6283;

    // 0x142a08984: shr rcx, 0x3c
    rcx = t126;

    // 0x142a08988: mov r11, r9
    r11 = v6283;

    // 0x142a0898b: shr r11, 0x20
    r11 = t127;

    // 0x142a0898f: shr r11, cl
    r11 = t128;

    // 0x142a08992: or rdx, rax
    rdx = t129;

    // 0x142a08995: xor r11, r9
    r11 = t130;

    // 0x142a08998: imul r11, rsi
    r11 = t131;

    // 0x142a0899c: xor r11, r14
    r11 = t132;

    // 0x142a089a9: xor rax, r11
    rax = t133;

    // 0x142a089ac: mov r9, qword ptr [rbp - 0x70]
    r9 = v2868;

    // 0x142a089b0: and dil, r9b
    rdi = t134;

    // 0x142a089b3: mov r13, rbx
    r13 = v6076;

    // 0x142a089b6: neg r13
    r13 = t135;

    // 0x142a089b9: movzx ecx, dil
    rcx = t136;

    // 0x142a089c1: mov rdi, r13
    rdi = v6357;

    // 0x142a089c4: imul rdi, rcx
    rdi = t137;

    // 0x142a089ca: or rax, rdx
    rax = t138;

    // 0x142a089cd: mov rax, qword ptr [rbp - 0xa0]
    rax = v3973;

    // 0x142a089e6: sete sil
    rsi = t139;

    // 0x142a089f4: xor r8, rax
    r8 = t140;

    // 0x142a089f7: imul r8, rax
    r8 = t141;

    // 0x142a089fb: mov rcx, r8
    rcx = v6428;

    // 0x142a089fe: shr rcx, 0x3c
    rcx = t142;

    // 0x142a08a02: mov rdx, r8
    rdx = v6428;

    // 0x142a08a05: shr rdx, 0x20
    rdx = t143;

    // 0x142a08a09: shr rdx, cl
    rdx = t144;

    // 0x142a08a16: mov r11, qword ptr [rbp - 0x90]
    r11 = v3954;

    // 0x142a08a21: and r9d, esi
    r9 = t145;

    // 0x142a08a24: mov r12, r9
    r12 = v6473;

    // 0x142a08a2b: xor rdx, r8
    rdx = t146;

    // 0x142a08a2e: imul rdx, rax
    rdx = t147;

    // 0x142a08a32: xor rdx, r14
    rdx = t148;

    // 0x142a08a3c: mov rax, rdx
    rax = v6504;

    // 0x142a08a3f: sub rax, rbx
    rax = t149;

    // 0x142a08a42: sub rax, rdi
    rax = t150;

    // 0x142a08a4f: mov r11, qword ptr [rbp - 0x68]
    r11 = v3990;

    // 0x142a08a53: mov r9, r11
    r9 = v6542;

    // 0x142a08a56: xor r9, r8
    r9 = v6540;

    // 0x142a08a5d: mov rcx, r9
    rcx = v6553;

    // 0x142a08a64: mov rsi, r9
    rsi = v6553;

    // 0x142a08a78: add rdx, rax
    rdx = t151;

    // 0x142a08a8c: mov r8, r11
    r8 = v6542;

    // 0x142a08a8f: xor r8, rax
    r8 = v6603;

    // 0x142a08a96: mov rcx, r8
    rcx = v6614;

    // 0x142a08a9d: mov r9, r8
    r9 = v6614;

    // 0x142a08aae: imul rdx, r12
    rdx = t152;

    // 0x142a08ad8: mov r9, r11
    r9 = v6542;

    // 0x142a08adb: mov r14, r11
    r14 = v6542;

    // 0x142a08ade: xor r9, r8
    r9 = v6694;

    // 0x142a08ae5: mov rcx, r9
    rcx = v6707;

    // 0x142a08aec: mov r11, r9
    r11 = v6707;

    // 0x142a08af6: mov rcx, r15
    rcx = v6402;

    // 0x142a08af9: mov r15, qword ptr [rbp - 0x18]
    r15 = v5175;

    // 0x142a08b01: mov r10, qword ptr [rbp - 0x10]
    r10 = v5190;

    // 0x142a08b24: mov r11, rcx
    r11 = v6782;

    // 0x142a08b38: mov r9, r14
    r9 = v6698;

    // 0x142a08b3b: xor r9, r8
    r9 = v6802;

    // 0x142a08b42: mov rcx, r9
    rcx = v6813;

    // 0x142a08b49: mov r10, r9
    r10 = v6813;

    // 0x142a08b7c: lea rax, [rdi + rdx]
    rax = t153;

    // 0x142a08b80: sub r13, rax
    r13 = t154;

    // 0x142a08b8d: add rsi, r13
    rsi = t155;

    // 0x142a08b90: mov r14, qword ptr [rbp - 0x20]
    r14 = v3064;

    // 0x142a08b97: mov r8, rcx
    r8 = v6925;

    // 0x142a08ba4: mov r11, qword ptr [rbp - 0x28]
    r11 = v3134;

    // 0x142a08ba8: xor r11, r9
    r11 = v6934;

    // 0x142a08baf: mov rcx, r11
    rcx = v6945;

    // 0x142a08bb6: mov r10, r11
    r10 = v6945;

    // 0x142a08bc0: mov r15, qword ptr [rbp - 0x48]
    r15 = v3478;

    // 0x142a08bd5: sub r10, rbx
    r10 = t156;

    // 0x142a08bd8: sub r10, rdi
    r10 = t157;

    // 0x142a08bdb: sub r10, rdx
    r10 = t158;

    // 0x142a08bde: imul rsi, r8
    rsi = v6915;

    // 0x142a08be2: mov r11, r8
    r11 = v6932;

    // 0x142a08bec: sub r10, rsi
    r10 = t159;

    // 0x142a08bf9: add rcx, r10
    rcx = t160;

    // 0x142a08bfc: add rbx, qword ptr [rbp - 0xf8]
    rbx = t161;

    // 0x142a08c03: add rbx, rax
    rbx = t162;

    // 0x142a08c06: add rbx, rsi
    rbx = t163;

    // 0x142a08c09: imul rcx, r15
    rcx = v7052;

    // 0x142a08c0d: mov r13, r15
    r13 = v6976;

    // 0x142a08c1e: add rbx, rax
    rbx = t164;

    // 0x142a08c21: add rbx, rcx
    rbx = t165;

    // 0x142a08c2b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x142a08c2f: mov eax, edx
    rax = t166;

    // 0x142a08c36: and eax, esi
    rax = t167;

    // 0x142a08c38: mov r14d, eax
    r14 = t167;

    // 0x142a08c41: lea ecx, [rdx + 8]
    rcx = t168;

    // 0x142a08c44: and ecx, esi
    rcx = t169;

    // 0x142a08c46: mov rax, rdx
    rax = v7130;

    // 0x142a08c49: mov r8, rdx
    r8 = v7130;

    // 0x142a08c4c: shr rax, 0x15
    rax = t170;

    // 0x142a08c50: mov edx, eax
    rdx = t171;

    // 0x142a08c52: and edx, esi
    rdx = t172;

    // 0x142a08c62: setb dl
    rdx = t173;

    // 0x142a08c65: lea esi, [rdx + rax]
    rsi = t174;

    // 0x142a08c68: mov rdi, rsi
    rdi = v7214;

    // 0x142a08c6b: shl rdi, 0x15
    rdi = t175;

    // 0x142a08c6f: or rcx, rdi
    rcx = t176;

    // 0x142a08c72: mov r9, r8
    r9 = v7167;

    // 0x142a08c75: shr r9, 0x2a
    r9 = t177;

    // 0x142a08c79: mov edi, r9d
    rdi = t178;

    // 0x142a08c7c: and edi, r12d
    rdi = t179;

    // 0x142a08c8a: sete dil
    rdi = t180;

    // 0x142a08c8e: and edi, edx
    rdi = t181;

    // 0x142a08c90: add edi, r9d
    rdi = t182;

    // 0x142a08c93: or esi, edi
    rsi = t183;

    // 0x142a08c95: shl rdi, 0x2a
    rdi = t184;

    // 0x142a08ca3: and rcx, r15
    rcx = t185;

    // 0x142a08ca6: or rcx, rdi
    rcx = t186;

    // 0x142a08ca9: mov r15, r8
    r15 = v7167;

    // 0x142a08cac: mov r10, r8
    r10 = v7167;

    // 0x142a08caf: shr r15, 0x3f
    r15 = t187;

    // 0x142a08cb9: sete bl
    rbx = t188;

    // 0x142a08cbc: and dl, bl
    rdx = t189;

    // 0x142a08cbe: xor dl, r15b
    rdx = t190;

    // 0x142a08cc8: movzx edx, dl
    rdx = t191;

    // 0x142a08ccb: shl rdx, 0x3f
    rdx = t192;

    // 0x142a08ccf: btr rcx, 0x3f
    rcx = t193;

    // 0x142a08cd4: or rcx, rdx
    rcx = t194;

    // 0x142a08cd7: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6367;

    // 0x142a08cdb: or dl, byte ptr [rbp - 0xc8]
    rdx = t195;

    // 0x142a08ce1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3735;

    // 0x142a08cf2: or rsi, qword ptr [rbp - 0x38]
    rsi = v5696;

    // 0x142a08cf6: movzx edx, dl
    rdx = t196;

    // 0x142a08d00: or rsi, rdx
    rsi = t197;

    // 0x142a08d07: or r11, rsi
    r11 = t198;

    // 0x142a08d0e: mov rsi, r11
    rsi = v7452;

    // 0x142a08d11: mov r8, qword ptr [rbp - 0x70]
    r8 = v6473;

    // 0x142a08d15: or rsi, r8
    rsi = t199;

    // 0x142a08d1f: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3533;

    // 0x142a08d26: sub rdx, rcx
    rdx = t200;

    // 0x142a08d29: imul rdx, rsi
    rdx = t201;

    // 0x142a08d2d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6749;

    // 0x142a08d31: sub rsi, rcx
    rsi = t202;

    // 0x142a08d34: add rcx, rdx
    rcx = t203;

    // 0x142a08d37: sub rsi, rdx
    rsi = t204;

    // 0x142a08d3a: imul rsi, r13
    rsi = v7524;

    // 0x142a08d3e: add rsi, rcx
    rsi = t205;

    // 0x142a08d48: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3678;

    // 0x142a08d83: add esi, r10d
    rsi = t206;

    // 0x142a08d86: lea edi, [rsi + rcx]
    rdi = t206;

    // 0x142a08d89: add ecx, esi
    rcx = t206;

    // 0x142a08d8b: add ecx, 8
    rcx = t207;

    // 0x142a08d8e: and edi, r12d
    rdi = t208;

    // 0x142a08d91: and ecx, r12d
    rcx = t209;

    // 0x142a08d99: seta sil
    rsi = t210;

    // 0x142a08dba: lea edx, [rsi + rax]
    rdx = t211;

    // 0x142a08dbd: lea ebx, [rdx + r10]
    rbx = t211;

    // 0x142a08dc1: and ebx, r12d
    rbx = t212;

    // 0x142a08dc6: adc edx, r10d
    rdx = t213;

    // 0x142a08dc9: mov r14d, edx
    r14 = t213;

    // 0x142a08dcc: shl rdx, 0x15
    rdx = t214;

    // 0x142a08dd0: or rcx, rdx
    rcx = t215;

    // 0x142a08dd3: and r14d, r12d
    r14 = t216;

    // 0x142a08ddb: seta dl
    rdx = t217;

    // 0x142a08de0: add r10d, esi
    r10 = t218;

    // 0x142a08de3: sete dil
    rdi = t219;

    // 0x142a08de7: mov r10d, edi
    r10 = t220;

    // 0x142a08dea: and r10d, esi
    r10 = t221;

    // 0x142a08ded: or r10d, edx
    r10 = t222;

    // 0x142a08df0: lea r11d, [r10 + r9]
    r11 = t223;

    // 0x142a08df4: and r11d, r12d
    r11 = t224;

    // 0x142a08dfa: mov ebx, r10d
    rbx = t222;

    // 0x142a08dfd: adc ebx, r9d
    rbx = t225;

    // 0x142a08e00: mov r14d, ebx
    r14 = t225;

    // 0x142a08e03: shl rbx, 0x2a
    rbx = t226;

    // 0x142a08e11: and rcx, r13
    rcx = t227;

    // 0x142a08e14: or rcx, rbx
    rcx = t228;

    // 0x142a08e17: and r14d, r12d
    r14 = t229;

    // 0x142a08e1d: seta bl
    rbx = t230;

    // 0x142a08e20: and dil, sil
    rdi = t231;

    // 0x142a08e23: or dl, dil
    rdx = t232;

    // 0x142a08e26: xor bl, r15b
    rbx = t233;

    // 0x142a08e2c: sete sil
    rsi = t234;

    // 0x142a08e30: and sil, dl
    rsi = t235;

    // 0x142a08e37: seta dl
    rdx = t236;

    // 0x142a08e3a: or dl, sil
    rdx = t237;

    // 0x142a08e3d: xor dl, bl
    rdx = t238;

    // 0x142a08e3f: movzx edx, dl
    rdx = t239;

    // 0x142a08e42: shl rdx, 0x3f
    rdx = t240;

    // 0x142a08e46: btr rcx, 0x3f
    rcx = t241;

    // 0x142a08e4b: or rcx, rdx
    rcx = t242;

    // 0x142a08e4e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6976;

    // 0x142a08e52: mov rdx, rdi
    rdx = v8016;

    // 0x142a08e55: or rdx, r8
    rdx = t243;

    // 0x142a08e5f: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7452;

    // 0x142a08e63: or rsi, rdx
    rsi = t244;

    // 0x142a08e6a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3546;

    // 0x142a08e6e: sub rdx, rcx
    rdx = t245;

    // 0x142a08e71: imul rdx, rsi
    rdx = t246;

    // 0x142a08e75: add rdx, rcx
    rdx = t247;

    // 0x142a08e7c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3624;

    // 0x142a08e83: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3559;

    // 0x142a08e87: sub rdx, rsi
    rdx = t248;

    // 0x142a08e8c: mov r8, qword ptr [rbp - 0x110]
    r8 = v6862;

    // 0x142a08e9d: mov r8, qword ptr [rbp - 0x128]
    r8 = v6681;

    // 0x142a08ea7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3034;

    // 0x142a08eab: or rcx, rdi
    rcx = v8016;

    // 0x142a08eae: or rcx, r8
    rcx = v8132;

    // 0x142a08eb1: imul rcx, rdx
    rcx = v8095;

    // 0x142a08eb5: mov rdi, rcx
    rdi = v8146;

    // 0x142a08ec2: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3735;

    // 0x142a08ed2: mov r15, qword ptr [rbp - 0x88]
    r15 = v3637;

    // 0x142a08ed9: shl r15, cl
    r15 = t249;

    // 0x142a08ee9: imul r15, rcx
    r15 = t250;

    // 0x142a08eed: add rdi, rsi
    rdi = t251;

    // 0x142a08ef4: mov r10, qword ptr [rbp - 0x40]
    r10 = v3572;

    // 0x142a08ef8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x142a08efc: lea edi, [r10 + rcx]
    rdi = t252;

    // 0x142a08f00: lea ecx, [r15 + rdi]
    rcx = t253;

    // 0x142a08f09: and edi, esi
    rdi = t254;

    // 0x142a08f0b: and ecx, esi
    rcx = t255;

    // 0x142a08f13: mov rsi, r10
    rsi = v8220;

    // 0x142a08f16: shr rsi, 0x15
    rsi = t256;

    // 0x142a08f23: seta r12b
    r12 = t257;

    // 0x142a08f27: add esi, r12d
    rsi = t258;

    // 0x142a08f2a: add eax, esi
    rax = t259;

    // 0x142a08f2c: mov ebx, eax
    rbx = t259;

    // 0x142a08f2e: and ebx, r11d
    rbx = t260;

    // 0x142a08f31: mov rdx, r15
    rdx = v8197;

    // 0x142a08f34: shr rdx, 0x15
    rdx = t261;

    // 0x142a08f3f: seta dil
    rdi = t262;

    // 0x142a08f49: add edx, edi
    rdx = t263;

    // 0x142a08f4b: add eax, edx
    rax = t264;

    // 0x142a08f4d: mov edi, eax
    rdi = t264;

    // 0x142a08f4f: shl rax, 0x15
    rax = t265;

    // 0x142a08f53: or rcx, rax
    rcx = t266;

    // 0x142a08f56: and edi, r11d
    rdi = t267;

    // 0x142a08f59: shr r10, 0x2a
    r10 = t268;

    // 0x142a08f5d: add r9d, r10d
    r9 = t269;

    // 0x142a08f60: mov rax, r15
    rax = v8197;

    // 0x142a08f63: shr rax, 0x2a
    rax = t270;

    // 0x142a08f71: seta r8b
    r8 = t271;

    // 0x142a08f7d: sete al
    rax = t272;

    // 0x142a08f80: mov r14d, eax
    r14 = t273;

    // 0x142a08f83: and r14d, r12d
    r14 = t274;

    // 0x142a08f86: or r14d, r8d
    r14 = t275;

    // 0x142a08f8e: seta r13b
    r13 = t276;

    // 0x142a08f9c: mov rdi, qword ptr [rbp - 0x158]
    rdi = v4810;

    // 0x142a08fa3: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4887;

    // 0x142a08fb6: sete sil
    rsi = t277;

    // 0x142a08fc4: and rcx, rdx
    rcx = t278;

    // 0x142a08fc7: mov edx, esi
    rdx = t279;

    // 0x142a08fc9: and edx, dword ptr [rbp - 0x88]
    rdx = t280;

    // 0x142a08fcf: or edx, r13d
    rdx = t281;

    // 0x142a08fd2: add r9d, r14d
    r9 = t282;

    // 0x142a08fd5: mov edi, r9d
    rdi = t282;

    // 0x142a08fd8: and edi, r11d
    rdi = t283;

    // 0x142a08fdb: add r9d, dword ptr [rbp - 0x80]
    r9 = t284;

    // 0x142a08fdf: add r9d, edx
    r9 = t285;

    // 0x142a08fe2: and r11d, r9d
    r11 = t286;

    // 0x142a08fe5: shl r9, 0x2a
    r9 = t287;

    // 0x142a08fe9: or rcx, r9
    rcx = t288;

    // 0x142a08fec: mov r9, qword ptr [rbp - 0x40]
    r9 = v3572;

    // 0x142a08ff0: shr r9, 0x3f
    r9 = t289;

    // 0x142a08ff4: xor r9d, dword ptr [rbp - 0x108]
    r9 = t290;

    // 0x142a08ffb: shr r15, 0x3f
    r15 = t291;

    // 0x142a08fff: xor r15b, r9b
    r15 = t292;

    // 0x142a09005: seta bl
    rbx = t293;

    // 0x142a09008: and al, r12b
    rax = t294;

    // 0x142a0900b: or r8b, al
    r8 = t295;

    // 0x142a0900e: add r14d, r10d
    r14 = t296;

    // 0x142a09018: sete al
    rax = t297;

    // 0x142a0901b: and al, r8b
    rax = t298;

    // 0x142a0901e: or al, bl
    rax = t299;

    // 0x142a09020: xor al, r15b
    rax = t300;

    // 0x142a09026: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2673;

    // 0x142a0902d: mov r8, qword ptr [rbp - 0x98]
    r8 = v7111;

    // 0x142a09037: mov r8, qword ptr [rbp - 0x120]
    r8 = v7536;

    // 0x142a09042: mov r8, qword ptr [rbp - 0x58]
    r8 = v8072;

    // 0x142a0904a: mov r8, qword ptr [rbp - 0x60]
    r8 = v8201;

    // 0x142a09052: seta bl
    rbx = t301;

    // 0x142a09055: and sil, byte ptr [rbp - 0x88]
    rsi = t302;

    // 0x142a0905c: or r13b, sil
    r13 = t303;

    // 0x142a0905f: add edx, dword ptr [rbp - 0x80]
    rdx = t304;

    // 0x142a09068: sete dl
    rdx = t305;

    // 0x142a0906b: and dl, r13b
    rdx = t306;

    // 0x142a0906e: or dl, bl
    rdx = t307;

    // 0x142a09070: xor dl, al
    rdx = t308;

    // 0x142a09072: movzx eax, dl
    rax = t309;

    // 0x142a09075: shl rax, 0x3f
    rax = t310;

    // 0x142a09079: btr rcx, 0x3f
    rcx = t311;

    // 0x142a0907e: or rcx, rax
    rcx = t312;

    // 0x142a0908b: imul rax, rcx
    rax = t313;

    // 0x142a09099: sete dl
    rdx = t314;

    // 0x142a0909c: mov rsi, qword ptr [rbp - 0x140]
    rsi = v5904;

    // 0x142a090a3: and esi, edx
    rsi = t315;

    // 0x142a090a5: or rsi, qword ptr [rbp - 0x178]
    rsi = v8857;

    // 0x142a090b6: imul rdx, rcx
    rdx = t316;

    // 0x142a090ba: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6473;

    // 0x142a090be: or rsi, rbx
    rsi = t317;

    // 0x142a090c1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3572;

    // 0x142a090c5: add rcx, rdx
    rcx = t318;

    // 0x142a090c8: imul rsi, rcx
    rsi = t319;

    // 0x142a090cc: add rax, rsi
    rax = t320;

    // 0x142a090cf: add rdx, qword ptr [rbp - 0x68]
    rdx = v8873;

    // 0x142a090d3: sub rdx, rsi
    rdx = t321;

    // 0x142a090d6: sub rcx, rsi
    rcx = t322;

    // 0x142a090d9: imul rdx, qword ptr [rbp - 0x90]
    rdx = v8916;

    // 0x142a090e1: add rax, rdx
    rax = t323;

    // 0x142a090e4: sub rcx, rdx
    rcx = t324;

    // 0x142a090e7: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8944;

    // 0x142a090ec: add rcx, rax
    rcx = t325;

    // 0x142a090fd: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4517;

    // 0x142a09108: sub rcx, qword ptr [rbp - 0xd8]
    rcx = v8977;

    // 0x142a0910f: mov rax, qword ptr [rbp - 0x160]
    rax = v5437;

    // 0x142a09116: imul rcx, rax
    rcx = v8983;

    // 0x142a09137: add r12, rsi
    r12 = v9014;

    // 0x142a0913a: imul r12, rax
    r12 = v9016;

    // 0x142a09142: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3585;

    // 0x142a09149: imul rax, rcx
    rax = v9039;

    // 0x142a09157: imul rdi, rax
    rdi = t326;

    // 0x142a09165: imul r9, rax
    r9 = t327;

    // 0x142a09169: add rdi, rcx
    rdi = t328;

    // 0x142a09176: imul rax, rcx
    rax = t329;

    // 0x142a0917a: add rax, r9
    rax = t330;

    // 0x142a0917d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5696;

    // 0x142a09181: imul rax, rdx
    rax = t331;

    // 0x142a09185: add rdi, rax
    rdi = t332;

    // 0x142a09188: sub r9, rax
    r9 = t333;

    // 0x142a09195: imul rax, rcx
    rax = t334;

    // 0x142a09199: mov rcx, r9
    rcx = v9093;

    // 0x142a0919c: mov r14, qword ptr [rbp - 0x30]
    r14 = v6367;

    // 0x142a091a0: imul rcx, r14
    rcx = t335;

    // 0x142a091a4: add rdi, rcx
    rdi = t336;

    // 0x142a091a7: add rax, r9
    rax = t337;

    // 0x142a091aa: sub rax, rcx
    rax = t338;

    // 0x142a091ad: sub r9, rcx
    r9 = t339;

    // 0x142a091b0: imul rax, rbx
    rax = t340;

    // 0x142a091b4: add rdi, rax
    rdi = t341;

    // 0x142a091b7: sub r9, rax
    r9 = t342;

    // 0x142a091ba: mov al, byte ptr [rbp - 1]
    rax = t343;

    // 0x142a091bd: or al, byte ptr [rbp - 2]
    rax = t344;

    // 0x142a091c0: or al, byte ptr [rbp - 3]
    rax = t345;

    // 0x142a091c3: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7421;

    // 0x142a091ca: or cl, al
    rcx = t346;

    // 0x142a091cc: movzx eax, cl
    rax = t347;

    // 0x142a091cf: or rax, qword ptr [rbp - 0xc0]
    rax = t348;

    // 0x142a091d6: mov r13, rax
    r13 = v9196;

    // 0x142a091e3: add rax, qword ptr [rbp - 0x170]
    rax = t349;

    // 0x142a091ea: imul rax, rdx
    rax = t350;

    // 0x142a091f8: sub rcx, rax
    rcx = t351;

    // 0x142a091fb: imul rcx, r14
    rcx = t352;

    // 0x142a091ff: add rcx, rax
    rcx = t353;

    // 0x142a09202: mov rax, qword ptr [rbp - 0x148]
    rax = v6504;

    // 0x142a09209: sub rax, rcx
    rax = t354;

    // 0x142a09216: add r11, rax
    r11 = t355;

    // 0x142a09219: imul r11, rbx
    r11 = t356;

    // 0x142a0921d: add r11, rcx
    r11 = t357;

    // 0x142a09220: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3624;

    // 0x142a09227: mov r8, qword ptr [rbp - 0x68]
    r8 = v3990;

    // 0x142a0922b: sub rcx, r8
    rcx = v9273;

    // 0x142a09235: mov r10, qword ptr [rbp - 0x20]
    r10 = v7434;

    // 0x142a09239: or r10, rbx
    r10 = t358;

    // 0x142a0923c: imul r10, rcx
    r10 = t359;

    // 0x142a09244: mov rax, qword ptr [rbp - 0x18]
    rax = v6749;

    // 0x142a09248: sub rax, r8
    rax = v9320;

    // 0x142a0924b: sub rax, r10
    rax = t360;

    // 0x142a0924e: mov r10, qword ptr [rbp - 0x90]
    r10 = v6932;

    // 0x142a09255: imul rax, r10
    rax = v9330;

    // 0x142a0926f: sub r8, qword ptr [rbp - 0x78]
    r8 = t361;

    // 0x142a09273: imul r8, r10
    r8 = v9361;

    // 0x142a09277: or r13, r10
    r13 = t362;

    // 0x142a09288: sub r13, r11
    r13 = t363;

    // 0x142a0928b: imul r13, r10
    r13 = v9393;

    // 0x142a0928f: mov rax, r10
    rax = v9338;

    // 0x142a092a2: imul r10, rdx
    r10 = t364;

    // 0x142a092a6: sub rsi, r10
    rsi = t365;

    // 0x142a092a9: mov rcx, rsi
    rcx = v9429;

    // 0x142a092ac: imul rcx, r14
    rcx = t366;

    // 0x142a092b4: sub rsi, rcx
    rsi = t367;

    // 0x142a092c1: lea rcx, [rsi + r14]
    rcx = t368;

    // 0x142a092c5: add rcx, 0x102c91
    rcx = t369;

    // 0x142a092cc: imul rcx, rbx
    rcx = t370;

    // 0x142a092d7: sub rsi, rcx
    rsi = t371;

    // 0x142a092e4: add r12, rsi
    r12 = t372;

    // 0x142a092e7: imul r12, rax
    r12 = v9499;

    // 0x142a092eb: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6976;

    // 0x142a092f2: imul r9, rax
    r9 = v9159;

    // 0x142a092f6: add r9, rdi
    r9 = t373;

    // 0x142a092f9: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v2673;

    // 0x142a09311: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3735;

    // 0x142a0931b: mov r14, qword ptr [rbp - 0x180]
    r14 = v3611;

    // 0x142a09322: sub r14, rdi
    r14 = t374;

    // 0x142a0932f: add r9, r14
    r9 = t375;

    // 0x142a09332: imul r9, qword ptr [rbp - 0x10]
    r9 = t376;

    // 0x142a09344: add r14, r9
    r14 = t377;

    // 0x142a0934e: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3115;

    // 0x142a09355: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8993;

    // 0x142a09359: add r14, rcx
    r14 = v9611;

    // 0x142a0935f: imul r15, qword ptr [rbp - 0x38]
    r15 = t378;

    // 0x142a09374: sub rdi, r15
    rdi = t379;

    // 0x142a09381: add r9, rdi
    r9 = t380;

    // 0x142a09384: imul r9, qword ptr [rbp - 0x30]
    r9 = t381;

    // 0x142a09389: or rax, qword ptr [rbp - 0x70]
    rax = t382;

    // 0x142a0938d: add r14, r15
    r14 = t383;

    // 0x142a09390: add r15, rcx
    r15 = t384;

    // 0x142a09393: add r14, r9
    r14 = t385;

    // 0x142a09396: add r15, r9
    r15 = t386;

    // 0x142a09399: neg r15
    r15 = t387;

    // 0x142a0939c: imul r15, rax
    r15 = t388;

    // 0x142a093a0: add r15, r14
    r15 = t389;

    // 0x142a093a3: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2673;

    // 0x142a093b1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9305;

    // 0x142a093b5: mov rax, qword ptr [rbp - 0x68]
    rax = v3990;

    // 0x142a093b9: add rax, rcx
    rax = v9744;

    // 0x142a093bc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9277;

    // 0x142a093c3: sub rdx, rcx
    rdx = t390;

    // 0x142a093c6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v9340;

    // 0x142a093ca: add rax, rcx
    rax = t391;

    // 0x142a093cd: sub rdx, rcx
    rdx = t392;

    // 0x142a093d0: imul rdx, rbx
    rdx = v9776;

    // 0x142a093d4: add rdx, rax
    rdx = t393;

    // 0x142a093de: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6404;

    // 0x142a093e5: mov rax, r9
    rax = v9807;

    // 0x142a093e8: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2792;

    // 0x142a093ec: sub rax, rdx
    rax = t394;

    // 0x142a093ef: add rdx, r8
    rdx = t395;

    // 0x142a093f2: sub rax, r8
    rax = t396;

    // 0x142a093f5: imul rax, rbx
    rax = v9829;

    // 0x142a093f9: add rax, rdx
    rax = t397;

    // 0x142a0940d: imul rax, qword ptr [rbp - 0x28]
    rax = t398;

    // 0x142a0941c: add rcx, rax
    rcx = t399;

    // 0x142a0941f: imul rcx, qword ptr [rbp - 0x188]
    rcx = t400;

    // 0x142a0942e: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3663;

    // 0x142a09435: mov rax, qword ptr [rbp - 0xf0]
    rax = v3678;

    // 0x142a0943c: sub rcx, rax
    rcx = v9891;

    // 0x142a0943f: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t401;

    // 0x142a09447: sub r9, rax
    r9 = v9807;

    // 0x142a0944a: add rax, rcx
    rax = v9903;

    // 0x142a0944d: sub r9, rcx
    r9 = t402;

    // 0x142a09450: imul r9, rbx
    r9 = v9923;

    // 0x142a09454: add r9, rax
    r9 = t403;

    // 0x142a0945e: add r11, qword ptr [rbp - 0xf8]
    r11 = t404;

    // 0x142a0946f: add rax, r11
    rax = t405;

    // 0x142a09472: add rax, r13
    rax = t406;

    // 0x142a0948b: sub rsi, r12
    rsi = t407;

    // 0x142a09498: add rcx, rsi
    rcx = t408;

    // 0x142a0949b: imul rcx, rbx
    rcx = v10007;

    // 0x142a0949f: add rax, qword ptr [rbp - 0x100]
    rax = v3598;

    // 0x142a094aa: add rax, r10
    rax = t409;

    // 0x142a094ad: add rax, qword ptr [rbp - 0x58]
    rax = t410;

    // 0x142a094b1: add rax, qword ptr [rbp - 0xa8]
    rax = t411;

    // 0x142a094b8: add rax, r12
    rax = t412;

    // 0x142a094bb: add rax, rcx
    rax = t413;

    // 0x142a094be: add rax, qword ptr [rbp - 0x98]
    rax = t414;

    // 0x142a094cf: add rcx, rax
    rcx = t415;

    // 0x142a094d2: mov r12, r14
    r12 = v9731;

    // 0x142a094dc: pop rbp
    rbp = v2057;

    // 0x140416b86: mov rsp, r12
    rsp = v10093;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8716;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8729;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8742;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8956;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9524;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9590;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9723;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9788;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9841;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9876;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9935;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10177;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10121;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10121;

    // 0x1401b0898: imul rdx, rax
    rdx = t416;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10251;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t417;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10251;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t418;

    // 0x1401b08aa: shr rbx, cl
    rbx = t419;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t420;

    // 0x1401b08b0: imul rbx, rax
    rbx = t421;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t422;

    // 0x1401b08c1: imul rax, rbx
    rax = t423;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t424;

    // 0x1401b08d2: xor rcx, rax
    rcx = t425;

    // 0x1401b08df: imul rax, rbx
    rax = t426;

    // 0x1401b08ed: xor r8, rax
    r8 = t427;

    // 0x1401b08fa: imul rax, rbx
    rax = t428;

    // 0x1401b0905: sub r9, rax
    r9 = t429;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t430;
    *(uint8_t*)0x7fff001fee4e = t431;
    *(uint8_t*)0x7fff001fee4d = t432;
    *(uint8_t*)0x7fff001fee4c = t433;
    *(uint8_t*)0x7fff001fee4b = t434;
    *(uint8_t*)0x7fff001fee4a = t435;
    *(uint8_t*)0x7fff001fee49 = t436;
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
    *(uint8_t*)0x7fff001fee77 = t437;
    *(uint8_t*)0x7fff001fee76 = t438;
    *(uint8_t*)0x7fff001fee75 = t439;
    *(uint8_t*)0x7fff001fee74 = t440;
    *(uint8_t*)0x7fff001fee73 = t441;
    *(uint8_t*)0x7fff001fee72 = t442;
    *(uint8_t*)0x7fff001fee71 = t443;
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
    *(uint8_t*)0x7fff001fee97 = t444;
    *(uint8_t*)0x7fff001fee96 = t445;
    *(uint8_t*)0x7fff001fee95 = t446;
    *(uint8_t*)0x7fff001fee94 = t447;
    *(uint8_t*)0x7fff001fee93 = t448;
    *(uint8_t*)0x7fff001fee92 = t449;
    *(uint8_t*)0x7fff001fee91 = t450;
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
    *(uint8_t*)0x7fff001feecf = t451;
    *(uint8_t*)0x7fff001feece = t452;
    *(uint8_t*)0x7fff001feecd = t453;
    *(uint8_t*)0x7fff001feecc = t454;
    *(uint8_t*)0x7fff001feecb = t455;
    *(uint8_t*)0x7fff001feeca = t456;
    *(uint8_t*)0x7fff001feec9 = t457;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t458;
    *(uint8_t*)0x7fff001fee26 = t459;
    *(uint8_t*)0x7fff001fee25 = t460;
    *(uint8_t*)0x7fff001fee24 = t461;
    *(uint8_t*)0x7fff001fee23 = t462;
    *(uint8_t*)0x7fff001fee22 = t463;
    *(uint8_t*)0x7fff001fee21 = t464;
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
    *(uint8_t*)0x7fff001fef2f = t465;
    *(uint8_t*)0x7fff001fef2e = t466;
    *(uint8_t*)0x7fff001fef2d = t467;
    *(uint8_t*)0x7fff001fef2c = t468;
    *(uint8_t*)0x7fff001fef2b = t469;
    *(uint8_t*)0x7fff001fef2a = t470;
    *(uint8_t*)0x7fff001fef29 = t471;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t472;
    *(uint8_t*)0x7fff001fef3e = t473;
    *(uint8_t*)0x7fff001fef3d = t474;
    *(uint8_t*)0x7fff001fef3c = t475;
    *(uint8_t*)0x7fff001fef3b = t476;
    *(uint8_t*)0x7fff001fef3a = t477;
    *(uint8_t*)0x7fff001fef39 = t478;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t479;
    *(uint8_t*)0x7fff001fef46 = t480;
    *(uint8_t*)0x7fff001fef45 = t481;
    *(uint8_t*)0x7fff001fef44 = t482;
    *(uint8_t*)0x7fff001fef43 = t483;
    *(uint8_t*)0x7fff001fef42 = t484;
    *(uint8_t*)0x7fff001fef41 = t485;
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
    *(uint8_t*)0x7fff001fef67 = t486;
    *(uint8_t*)0x7fff001fef66 = t487;
    *(uint8_t*)0x7fff001fef65 = t488;
    *(uint8_t*)0x7fff001fef64 = t489;
    *(uint8_t*)0x7fff001fef63 = t490;
    *(uint8_t*)0x7fff001fef62 = t491;
    *(uint8_t*)0x7fff001fef61 = t492;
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
    *(uint8_t*)0x7fff001fef97 = t493;
    *(uint8_t*)0x7fff001fef96 = t494;
    *(uint8_t*)0x7fff001fef95 = t495;
    *(uint8_t*)0x7fff001fef94 = t496;
    *(uint8_t*)0x7fff001fef93 = t497;
    *(uint8_t*)0x7fff001fef92 = t498;
    *(uint8_t*)0x7fff001fef91 = t499;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t500;
    *(uint8_t*)0x7fff001fef9e = t501;
    *(uint8_t*)0x7fff001fef9d = t502;
    *(uint8_t*)0x7fff001fef9c = t503;
    *(uint8_t*)0x7fff001fef9b = t504;
    *(uint8_t*)0x7fff001fef9a = t505;
    *(uint8_t*)0x7fff001fef99 = t506;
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
    *(uint8_t*)0x7fff001fefb7 = t507;
    *(uint8_t*)0x7fff001fefb6 = t508;
    *(uint8_t*)0x7fff001fefb5 = t509;
    *(uint8_t*)0x7fff001fefb4 = t510;
    *(uint8_t*)0x7fff001fefb3 = t511;
    *(uint8_t*)0x7fff001fefb2 = t512;
    *(uint8_t*)0x7fff001fefb1 = t513;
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

    // 0x1404905a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142556b29: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142556b3a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a07e14: push rbp
    *(uint8_t*)0x7fff001fee37 = t486;
    *(uint8_t*)0x7fff001fee36 = t487;
    *(uint8_t*)0x7fff001fee35 = t488;
    *(uint8_t*)0x7fff001fee34 = t489;
    *(uint8_t*)0x7fff001fee33 = t490;
    *(uint8_t*)0x7fff001fee32 = t491;
    *(uint8_t*)0x7fff001fee31 = t492;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a07e27: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t514;
    *(uint8_t*)0x7fff001fedbe = t515;
    *(uint8_t*)0x7fff001fedbd = t516;
    *(uint8_t*)0x7fff001fedbc = t517;
    *(uint8_t*)0x7fff001fedbb = t518;
    *(uint8_t*)0x7fff001fedba = t519;
    *(uint8_t*)0x7fff001fedb9 = t520;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x142a07e4f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x18b6666b0dd51525;

    // 0x142a07e56: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2838;

    // 0x142a07e69: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x18b6666b0dd51526;

    // 0x142a07e73: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2868;

    // 0x142a07e83: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5099c324fe415062;

    // 0x142a07e9f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5099c324fe415061;

    // 0x142a07ebe: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2909;

    // 0x142a07ec2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2938;

    // 0x142a07ed6: mov ecx, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x142a07ede: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2996;

    // 0x142a07ef6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcb6c422fd850ec3;

    // 0x142a07efd: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3034;

    // 0x142a07f0d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xcb6c422fd850ec4;

    // 0x142a07f14: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3064;

    // 0x142a07f2f: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3088;

    // 0x142a07f3e: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3115;

    // 0x142a07fd0: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3134;

    // 0x142a07ff3: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v3251;

    // 0x142a0804c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a08092: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xe7;
    *(uint8_t*)0x7fff001fed3e = 0xcc;
    *(uint8_t*)0x7fff001fed3d = 0xa6;
    *(uint8_t*)0x7fff001fed3c = 0xa8;
    *(uint8_t*)0x7fff001fed3b = 0xc5;
    *(uint8_t*)0x7fff001fed3a = 0xbd;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3520;

    // 0x142a0809e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t522;
    *(uint8_t*)0x7fff001fed76 = t523;
    *(uint8_t*)0x7fff001fed75 = t524;
    *(uint8_t*)0x7fff001fed74 = t525;
    *(uint8_t*)0x7fff001fed73 = t526;
    *(uint8_t*)0x7fff001fed72 = t527;
    *(uint8_t*)0x7fff001fed71 = t528;
    *(uint64_t*)0x7fff001fed70 = v3533;

    // 0x142a080aa: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t529;
    *(uint8_t*)0x7fff001fedde = t530;
    *(uint8_t*)0x7fff001feddd = t531;
    *(uint8_t*)0x7fff001feddc = t532;
    *(uint8_t*)0x7fff001feddb = t533;
    *(uint8_t*)0x7fff001fedda = t534;
    *(uint8_t*)0x7fff001fedd9 = t535;
    *(uint64_t*)0x7fff001fedd8 = v3546;

    // 0x142a080b3: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3559;

    // 0x142a080bc: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t536;
    *(uint8_t*)0x7fff001fedf6 = t537;
    *(uint8_t*)0x7fff001fedf5 = t538;
    *(uint8_t*)0x7fff001fedf4 = t539;
    *(uint8_t*)0x7fff001fedf3 = t540;
    *(uint8_t*)0x7fff001fedf2 = t541;
    *(uint8_t*)0x7fff001fedf1 = t542;
    *(uint64_t*)0x7fff001fedf0 = v3572;

    // 0x142a080c8: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t543;
    *(uint8_t*)0x7fff001fed8e = t544;
    *(uint8_t*)0x7fff001fed8d = t545;
    *(uint8_t*)0x7fff001fed8c = t546;
    *(uint8_t*)0x7fff001fed8b = t547;
    *(uint8_t*)0x7fff001fed8a = t548;
    *(uint8_t*)0x7fff001fed89 = t549;
    *(uint64_t*)0x7fff001fed88 = v3585;

    // 0x142a080d7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3598;

    // 0x142a080e6: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t550;
    *(uint8_t*)0x7fff001fecb6 = t551;
    *(uint8_t*)0x7fff001fecb5 = t552;
    *(uint8_t*)0x7fff001fecb4 = t553;
    *(uint8_t*)0x7fff001fecb3 = t554;
    *(uint8_t*)0x7fff001fecb2 = t555;
    *(uint8_t*)0x7fff001fecb1 = t556;
    *(uint64_t*)0x7fff001fecb0 = v3611;

    // 0x142a080f5: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t557;
    *(uint8_t*)0x7fff001fed7e = t558;
    *(uint8_t*)0x7fff001fed7d = t559;
    *(uint8_t*)0x7fff001fed7c = t560;
    *(uint8_t*)0x7fff001fed7b = t561;
    *(uint8_t*)0x7fff001fed7a = t562;
    *(uint8_t*)0x7fff001fed79 = t563;
    *(uint64_t*)0x7fff001fed78 = v3624;

    // 0x142a08104: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t564;
    *(uint8_t*)0x7fff001fedae = t565;
    *(uint8_t*)0x7fff001fedad = t566;
    *(uint8_t*)0x7fff001fedac = t567;
    *(uint8_t*)0x7fff001fedab = t568;
    *(uint8_t*)0x7fff001fedaa = t569;
    *(uint8_t*)0x7fff001feda9 = t570;
    *(uint64_t*)0x7fff001feda8 = v3637;

    // 0x142a08113: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t571;
    *(uint8_t*)0x7fff001fecae = t572;
    *(uint8_t*)0x7fff001fecad = t573;
    *(uint8_t*)0x7fff001fecac = t574;
    *(uint8_t*)0x7fff001fecab = t575;
    *(uint8_t*)0x7fff001fecaa = t576;
    *(uint8_t*)0x7fff001feca9 = t577;
    *(uint64_t*)0x7fff001feca8 = v3650;

    // 0x142a08122: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t578;
    *(uint8_t*)0x7fff001feca6 = t579;
    *(uint8_t*)0x7fff001feca5 = t580;
    *(uint8_t*)0x7fff001feca4 = t581;
    *(uint8_t*)0x7fff001feca3 = t582;
    *(uint8_t*)0x7fff001feca2 = t583;
    *(uint8_t*)0x7fff001feca1 = t584;
    *(uint64_t*)0x7fff001feca0 = v3663;

    // 0x142a08130: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3678;

    // 0x142a08191: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3765;

    // 0x142a08198: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3478;

    // 0x142a081bd: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xda;
    *(uint8_t*)0x7fff001fed86 = 0x6;
    *(uint8_t*)0x7fff001fed85 = 0x3f;
    *(uint8_t*)0x7fff001fed84 = 0x60;
    *(uint8_t*)0x7fff001fed83 = 0x78;
    *(uint8_t*)0x7fff001fed82 = 0x90;
    *(uint8_t*)0x7fff001fed81 = 0xa4;
    *(uint64_t*)0x7fff001fed80 = v3735;

    // 0x142a08228: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3954;

    // 0x142a08233: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t585;
    *(uint8_t*)0x7fff001fed96 = t586;
    *(uint8_t*)0x7fff001fed95 = t587;
    *(uint8_t*)0x7fff001fed94 = t588;
    *(uint8_t*)0x7fff001fed93 = t589;
    *(uint8_t*)0x7fff001fed92 = t590;
    *(uint8_t*)0x7fff001fed91 = t591;
    *(uint64_t*)0x7fff001fed90 = v3973;

    // 0x142a08269: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x142a08281: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a0828a: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a082b6: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3990;

    // 0x142a082ce: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a082d5: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a082f6: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a08340: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a08350: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a08368: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a0839b: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x7;
    *(uint8_t*)0x7fff001fecce = 0x45;
    *(uint8_t*)0x7fff001feccd = 0x18;
    *(uint8_t*)0x7fff001feccc = 0x3d;
    *(uint8_t*)0x7fff001feccb = 0xdc;
    *(uint8_t*)0x7fff001fecca = 0xc1;
    *(uint8_t*)0x7fff001fecc9 = 0x87;
    *(uint64_t*)0x7fff001fecc8 = v4517;

    // 0x142a08494: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0xa6;
    *(uint8_t*)0x7fff001fecde = 0x5c;
    *(uint8_t*)0x7fff001fecdd = 0x71;
    *(uint8_t*)0x7fff001fecdc = 0xc9;
    *(uint8_t*)0x7fff001fecdb = 0x6e;
    *(uint8_t*)0x7fff001fecda = 0x67;
    *(uint8_t*)0x7fff001fecd9 = 0x77;
    *(uint64_t*)0x7fff001fecd8 = v4810;

    // 0x142a084e0: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x1b;
    *(uint8_t*)0x7fff001fece1 = 0x8;
    *(uint64_t*)0x7fff001fece0 = v4887;

    // 0x142a085dc: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5175;

    // 0x142a085e4: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v5190;

    // 0x142a0862b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xcc2e94827fd33288;

    // 0x142a08660: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5342;

    // 0x142a086a8: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5437;

    // 0x142a086d0: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t592;
    *(uint8_t*)0x7fff001fee2d = t592;

    // 0x142a08713: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t593;
    *(uint8_t*)0x7fff001fee2e = t593;

    // 0x142a08756: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t594;
    *(uint8_t*)0x7fff001fee2f = t594;

    // 0x142a0878d: and r11d, r10d
    *(bytes<0>*)<sym> = t595;

    // 0x142a08790: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t596;
    *(uint8_t*)0x7fff001fedfe = t597;
    *(uint8_t*)0x7fff001fedfd = t598;
    *(uint8_t*)0x7fff001fedfc = t599;
    *(uint8_t*)0x7fff001fedfb = t600;
    *(uint8_t*)0x7fff001fedfa = t601;
    *(uint8_t*)0x7fff001fedf9 = t602;
    *(uint64_t*)0x7fff001fedf8 = v5696;

    // 0x142a0879e: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t603;
    *(uint8_t*)0x7fff001fecc6 = t604;
    *(uint8_t*)0x7fff001fecc5 = t605;
    *(uint8_t*)0x7fff001fecc4 = t606;
    *(uint8_t*)0x7fff001fecc3 = t607;
    *(uint8_t*)0x7fff001fecc2 = t608;
    *(uint8_t*)0x7fff001fecc1 = t609;
    *(uint64_t*)0x7fff001fecc0 = v5725;

    // 0x142a08836: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5904;

    // 0x142a088b5: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t610;
    *(uint8_t*)0x7fff001fecfe = t611;
    *(uint8_t*)0x7fff001fecfd = t612;
    *(uint8_t*)0x7fff001fecfc = t613;
    *(uint8_t*)0x7fff001fecfb = t614;
    *(uint8_t*)0x7fff001fecfa = t615;
    *(uint8_t*)0x7fff001fecf9 = t616;
    *(uint64_t*)0x7fff001fecf8 = v6049;

    // 0x142a088c6: mov r8d, r14d
    *(bytes<0>*)<sym> = t617;

    // 0x142a089b9: movzx ecx, dil
    *(bytes<0>*)<sym> = t618;
    *(bytes<0>*)<sym> = t619;

    // 0x142a089bd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t620;
    *(uint8_t*)0x7fff001fee06 = t621;
    *(uint8_t*)0x7fff001fee05 = t622;
    *(uint8_t*)0x7fff001fee04 = t623;
    *(uint8_t*)0x7fff001fee03 = t624;
    *(uint8_t*)0x7fff001fee02 = t625;
    *(uint8_t*)0x7fff001fee01 = t626;
    *(uint64_t*)0x7fff001fee00 = v6367;

    // 0x142a089df: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6404;

    // 0x142a08a1d: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5167;

    // 0x142a08a21: and r9d, esi
    *(bytes<0>*)<sym> = t627;

    // 0x142a08a27: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t628;
    *(uint8_t*)0x7fff001fedc6 = t629;
    *(uint8_t*)0x7fff001fedc5 = t630;
    *(uint8_t*)0x7fff001fedc4 = t631;
    *(uint8_t*)0x7fff001fedc3 = t632;
    *(uint8_t*)0x7fff001fedc2 = t633;
    *(uint8_t*)0x7fff001fedc1 = t634;
    *(uint64_t*)0x7fff001fedc0 = v6473;

    // 0x142a08a35: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t635;
    *(uint8_t*)0x7fff001fecee = t636;
    *(uint8_t*)0x7fff001feced = t637;
    *(uint8_t*)0x7fff001fecec = t638;
    *(uint8_t*)0x7fff001feceb = t639;
    *(uint8_t*)0x7fff001fecea = t640;
    *(uint8_t*)0x7fff001fece9 = t641;
    *(uint64_t*)0x7fff001fece8 = v6504;

    // 0x142a08ac7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6681;

    // 0x142a08afd: mov dword ptr [r15 + rcx], r10d
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint32_t*)0x7fff001ff044 = 0x0;

    // 0x142a08b09: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6749;

    // 0x142a08b27: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x57;
    *(uint8_t*)0x7fff001fed1e = 0x23;
    *(uint8_t*)0x7fff001fed1d = 0x52;
    *(uint8_t*)0x7fff001fed1c = 0xcb;
    *(uint8_t*)0x7fff001fed1b = 0x95;
    *(uint8_t*)0x7fff001fed1a = 0xb2;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v6782;

    // 0x142a08b6a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xa9;
    *(uint8_t*)0x7fff001fed26 = 0xd4;
    *(uint8_t*)0x7fff001fed25 = 0x23;
    *(uint8_t*)0x7fff001fed24 = 0x2a;
    *(uint8_t*)0x7fff001fed23 = 0x1a;
    *(uint8_t*)0x7fff001fed22 = 0xd7;
    *(uint8_t*)0x7fff001fed21 = 0x6;
    *(uint64_t*)0x7fff001fed20 = v6862;

    // 0x142a08be5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6932;

    // 0x142a08c10: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6976;

    // 0x142a08c24: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t642;
    *(uint8_t*)0x7fff001fed9e = t643;
    *(uint8_t*)0x7fff001fed9d = t644;
    *(uint8_t*)0x7fff001fed9c = t645;
    *(uint8_t*)0x7fff001fed9b = t646;
    *(uint8_t*)0x7fff001fed9a = t647;
    *(uint8_t*)0x7fff001fed99 = t648;
    *(uint64_t*)0x7fff001fed98 = v7111;

    // 0x142a08c2f: mov eax, edx
    *(bytes<0>*)<sym> = t649;

    // 0x142a08c36: and eax, esi
    *(bytes<0>*)<sym> = t650;

    // 0x142a08c3b: mov dword ptr [rbp - 0xe4], eax
    *(uint8_t*)0x7fff001fed4f = t651;
    *(uint8_t*)0x7fff001fed4e = t652;
    *(uint8_t*)0x7fff001fed4d = t653;
    *(uint8_t*)0x7fff001fed4c = t654;
    *(uint32_t*)0x7fff001fed4c = v7137;

    // 0x142a08c41: lea ecx, [rdx + 8]
    *(bytes<0>*)<sym> = t655;

    // 0x142a08c44: and ecx, esi
    *(bytes<0>*)<sym> = t656;

    // 0x142a08c50: mov edx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x142a08c52: and edx, esi
    *(bytes<0>*)<sym> = t658;

    // 0x142a08c54: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fee2b = t659;
    *(uint8_t*)0x7fff001fee2a = t660;
    *(uint8_t*)0x7fff001fee29 = t661;
    *(uint32_t*)0x7fff001fee28 = v7179;

    // 0x142a08c5f: cmp ecx, 8
    *(bytes<0>*)<sym> = t662;

    // 0x142a08c65: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t663;

    // 0x142a08c79: mov edi, r9d
    *(bytes<0>*)<sym> = t664;

    // 0x142a08c7c: and edi, r12d
    *(bytes<0>*)<sym> = t665;

    // 0x142a08c7f: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = t666;
    *(uint8_t*)0x7fff001fee0a = t667;
    *(uint8_t*)0x7fff001fee09 = t668;
    *(uint32_t*)0x7fff001fee08 = v7244;

    // 0x142a08c84: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t669;

    // 0x142a08c8e: and edi, edx
    *(bytes<0>*)<sym> = t670;

    // 0x142a08c90: add edi, r9d
    *(bytes<0>*)<sym> = t671;

    // 0x142a08c93: or esi, edi
    *(bytes<0>*)<sym> = t672;

    // 0x142a08cb3: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t673;

    // 0x142a08cc1: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t674;
    *(uint8_t*)0x7fff001fed2e = t675;
    *(uint8_t*)0x7fff001fed2d = t676;
    *(uint8_t*)0x7fff001fed2c = t677;
    *(uint8_t*)0x7fff001fed2b = t678;
    *(uint8_t*)0x7fff001fed2a = t679;
    *(uint8_t*)0x7fff001fed29 = t680;
    *(uint64_t*)0x7fff001fed28 = v7327;

    // 0x142a08cc8: movzx edx, dl
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x142a08cf6: movzx edx, dl
    *(bytes<0>*)<sym> = t619;

    // 0x142a08cf9: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t683;
    *(uint8_t*)0x7fff001fed06 = t684;
    *(uint8_t*)0x7fff001fed05 = t685;
    *(uint8_t*)0x7fff001fed04 = t686;
    *(uint8_t*)0x7fff001fed03 = t687;
    *(uint8_t*)0x7fff001fed02 = t688;
    *(uint8_t*)0x7fff001fed01 = t689;
    *(uint64_t*)0x7fff001fed00 = v7421;

    // 0x142a08d03: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t690;
    *(uint8_t*)0x7fff001fee16 = t691;
    *(uint8_t*)0x7fff001fee15 = t692;
    *(uint8_t*)0x7fff001fee14 = t693;
    *(uint8_t*)0x7fff001fee13 = t694;
    *(uint8_t*)0x7fff001fee12 = t695;
    *(uint8_t*)0x7fff001fee11 = t696;
    *(uint64_t*)0x7fff001fee10 = v7434;

    // 0x142a08d0a: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t697;
    *(uint8_t*)0x7fff001fee26 = t698;
    *(uint8_t*)0x7fff001fee25 = t699;
    *(uint8_t*)0x7fff001fee24 = t700;
    *(uint8_t*)0x7fff001fee23 = t701;
    *(uint8_t*)0x7fff001fee22 = t702;
    *(uint8_t*)0x7fff001fee21 = t703;
    *(uint64_t*)0x7fff001fee20 = v7452;

    // 0x142a08d18: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t704;
    *(uint8_t*)0x7fff001fed6e = t705;
    *(uint8_t*)0x7fff001fed6d = t706;
    *(uint8_t*)0x7fff001fed6c = t707;
    *(uint8_t*)0x7fff001fed6b = t708;
    *(uint8_t*)0x7fff001fed6a = t709;
    *(uint8_t*)0x7fff001fed69 = t710;
    *(uint64_t*)0x7fff001fed68 = v7474;

    // 0x142a08d41: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t711;
    *(uint8_t*)0x7fff001fed16 = t712;
    *(uint8_t*)0x7fff001fed15 = t713;
    *(uint8_t*)0x7fff001fed14 = t714;
    *(uint8_t*)0x7fff001fed13 = t715;
    *(uint8_t*)0x7fff001fed12 = t716;
    *(uint8_t*)0x7fff001fed11 = t717;
    *(uint64_t*)0x7fff001fed10 = v7536;

    // 0x142a08d79: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a08d83: add esi, r10d
    *(bytes<0>*)<sym> = t718;

    // 0x142a08d8b: add ecx, 8
    *(bytes<0>*)<sym> = t719;

    // 0x142a08d8e: and edi, r12d
    *(bytes<0>*)<sym> = t720;

    // 0x142a08d91: and ecx, r12d
    *(bytes<0>*)<sym> = t721;

    // 0x142a08d96: cmp r14d, edi
    *(bytes<0>*)<sym> = t722;

    // 0x142a08da6: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a08dad: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a08dba: lea edx, [rsi + rax]
    *(bytes<0>*)<sym> = t723;

    // 0x142a08dc1: and ebx, r12d
    *(bytes<0>*)<sym> = t724;

    // 0x142a08dc4: cmp ecx, edi
    *(bytes<0>*)<sym> = t725;

    // 0x142a08dc6: adc edx, r10d
    *(bytes<0>*)<sym> = t726;

    // 0x142a08dd3: and r14d, r12d
    *(bytes<0>*)<sym> = t727;

    // 0x142a08dd8: cmp dword ptr [rbp - 8], ebx
    *(bytes<0>*)<sym> = t728;

    // 0x142a08de0: add r10d, esi
    *(bytes<0>*)<sym> = t729;

    // 0x142a08de7: mov r10d, edi
    *(bytes<0>*)<sym> = t730;

    // 0x142a08dea: and r10d, esi
    *(bytes<0>*)<sym> = t731;

    // 0x142a08ded: or r10d, edx
    *(bytes<0>*)<sym> = t732;

    // 0x142a08df0: lea r11d, [r10 + r9]
    *(bytes<0>*)<sym> = t733;

    // 0x142a08df4: and r11d, r12d
    *(bytes<0>*)<sym> = t734;

    // 0x142a08df7: cmp r14d, ebx
    *(bytes<0>*)<sym> = t735;

    // 0x142a08dfd: adc ebx, r9d
    *(bytes<0>*)<sym> = t736;

    // 0x142a08e17: and r14d, r12d
    *(bytes<0>*)<sym> = t737;

    // 0x142a08e1a: cmp r11d, r14d
    *(bytes<0>*)<sym> = t738;

    // 0x142a08e29: test r10d, r10d
    *(bytes<0>*)<sym> = v7853;

    // 0x142a08e33: cmp dword ptr [rbp - 0x28], r11d
    *(bytes<0>*)<sym> = t739;

    // 0x142a08e3f: movzx edx, dl
    *(bytes<0>*)<sym> = t740;
    *(bytes<0>*)<sym> = t741;

    // 0x142a08e58: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t742;
    *(uint8_t*)0x7fff001fed76 = t743;
    *(uint8_t*)0x7fff001fed75 = t744;
    *(uint8_t*)0x7fff001fed74 = t745;
    *(uint8_t*)0x7fff001fed73 = t746;
    *(uint8_t*)0x7fff001fed72 = t747;
    *(uint8_t*)0x7fff001fed71 = t748;
    *(uint64_t*)0x7fff001fed70 = v8020;

    // 0x142a08e66: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t749;
    *(uint8_t*)0x7fff001fee26 = t750;
    *(uint8_t*)0x7fff001fee25 = t751;
    *(uint8_t*)0x7fff001fee24 = t752;
    *(uint8_t*)0x7fff001fee23 = t753;
    *(uint8_t*)0x7fff001fee22 = t754;
    *(uint8_t*)0x7fff001fee21 = t755;
    *(uint64_t*)0x7fff001fee20 = v8040;

    // 0x142a08e78: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t756;
    *(uint8_t*)0x7fff001fedde = t757;
    *(uint8_t*)0x7fff001feddd = t758;
    *(uint8_t*)0x7fff001feddc = t759;
    *(uint8_t*)0x7fff001feddb = t760;
    *(uint8_t*)0x7fff001fedda = t761;
    *(uint8_t*)0x7fff001fedd9 = t762;
    *(uint64_t*)0x7fff001fedd8 = v8072;

    // 0x142a08ef0: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t763;
    *(uint8_t*)0x7fff001fedd6 = t764;
    *(uint8_t*)0x7fff001fedd5 = t765;
    *(uint8_t*)0x7fff001fedd4 = t766;
    *(uint8_t*)0x7fff001fedd3 = t767;
    *(uint8_t*)0x7fff001fedd2 = t768;
    *(uint8_t*)0x7fff001fedd1 = t769;
    *(uint64_t*)0x7fff001fedd0 = v8201;

    // 0x142a08efc: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t770;

    // 0x142a08f00: lea ecx, [r15 + rdi]
    *(bytes<0>*)<sym> = t771;

    // 0x142a08f09: and edi, esi
    *(bytes<0>*)<sym> = t772;

    // 0x142a08f0b: and ecx, esi
    *(bytes<0>*)<sym> = t773;

    // 0x142a08f1d: cmp dword ptr [rbp - 0xe4], edi
    *(bytes<0>*)<sym> = t774;

    // 0x142a08f27: add esi, r12d
    *(bytes<0>*)<sym> = t775;

    // 0x142a08f2a: add eax, esi
    *(bytes<0>*)<sym> = t776;

    // 0x142a08f2e: and ebx, r11d
    *(bytes<0>*)<sym> = t777;

    // 0x142a08f38: cmp edi, ecx
    *(bytes<0>*)<sym> = t778;

    // 0x142a08f43: mov dword ptr [rbp - 0x88], edi
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = t779;

    // 0x142a08f49: add edx, edi
    *(bytes<0>*)<sym> = t780;

    // 0x142a08f4b: add eax, edx
    *(bytes<0>*)<sym> = t781;

    // 0x142a08f56: and edi, r11d
    *(bytes<0>*)<sym> = t782;

    // 0x142a08f5d: add r9d, r10d
    *(bytes<0>*)<sym> = t783;

    // 0x142a08f67: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t784;
    *(uint8_t*)0x7fff001fedb6 = t785;
    *(uint8_t*)0x7fff001fedb5 = t786;
    *(uint8_t*)0x7fff001fedb4 = t787;
    *(uint8_t*)0x7fff001fedb3 = t788;
    *(uint8_t*)0x7fff001fedb2 = t789;
    *(uint8_t*)0x7fff001fedb1 = t790;
    *(uint64_t*)0x7fff001fedb0 = v8392;

    // 0x142a08f6e: cmp dword ptr [rbp - 8], ebx
    *(bytes<0>*)<sym> = t791;

    // 0x142a08f77: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t792;

    // 0x142a08f80: mov r14d, eax
    *(bytes<0>*)<sym> = t793;

    // 0x142a08f83: and r14d, r12d
    *(bytes<0>*)<sym> = t794;

    // 0x142a08f86: or r14d, r8d
    *(bytes<0>*)<sym> = t795;

    // 0x142a08f8c: cmp ebx, edi
    *(bytes<0>*)<sym> = t796;

    // 0x142a08faa: mov qword ptr [rsi + rdi], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v8483;

    // 0x142a08fb0: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t797;

    // 0x142a08fc7: mov edx, esi
    *(bytes<0>*)<sym> = t798;

    // 0x142a08fc9: and edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t799;

    // 0x142a08fcf: or edx, r13d
    *(bytes<0>*)<sym> = t800;

    // 0x142a08fd2: add r9d, r14d
    *(bytes<0>*)<sym> = t801;

    // 0x142a08fd8: and edi, r11d
    *(bytes<0>*)<sym> = t802;

    // 0x142a08fdb: add r9d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t803;

    // 0x142a08fdf: add r9d, edx
    *(bytes<0>*)<sym> = t804;

    // 0x142a08fe2: and r11d, r9d
    *(bytes<0>*)<sym> = t805;

    // 0x142a08ff4: xor r9d, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t806;

    // 0x142a09002: cmp dword ptr [rbp - 0x28], edi
    *(bytes<0>*)<sym> = t807;

    // 0x142a0900e: add r14d, r10d
    *(bytes<0>*)<sym> = t808;

    // 0x142a09011: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t809;

    // 0x142a09023: cmp edi, r11d
    *(bytes<0>*)<sym> = t810;

    // 0x142a09034: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t811;
    *(uint8_t*)0x7fff001fee46 = t812;
    *(uint8_t*)0x7fff001fee45 = t813;
    *(uint8_t*)0x7fff001fee44 = t814;
    *(uint8_t*)0x7fff001fee43 = t815;
    *(uint8_t*)0x7fff001fee42 = t816;
    *(uint8_t*)0x7fff001fee41 = t817;
    *(uint64_t*)0x7fff001fee40 = v8703;

    // 0x142a0903e: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t818;
    *(uint8_t*)0x7fff001fee4e = t819;
    *(uint8_t*)0x7fff001fee4d = t820;
    *(uint8_t*)0x7fff001fee4c = t821;
    *(uint8_t*)0x7fff001fee4b = t822;
    *(uint8_t*)0x7fff001fee4a = t823;
    *(uint8_t*)0x7fff001fee49 = t824;
    *(uint64_t*)0x7fff001fee48 = v8716;

    // 0x142a09046: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t825;
    *(uint8_t*)0x7fff001fee76 = t826;
    *(uint8_t*)0x7fff001fee75 = t827;
    *(uint8_t*)0x7fff001fee74 = t828;
    *(uint8_t*)0x7fff001fee73 = t829;
    *(uint8_t*)0x7fff001fee72 = t830;
    *(uint8_t*)0x7fff001fee71 = t831;
    *(uint64_t*)0x7fff001fee70 = v8729;

    // 0x142a0904e: mov qword ptr [rdi + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t832;
    *(uint8_t*)0x7fff001fee8e = t833;
    *(uint8_t*)0x7fff001fee8d = t834;
    *(uint8_t*)0x7fff001fee8c = t835;
    *(uint8_t*)0x7fff001fee8b = t836;
    *(uint8_t*)0x7fff001fee8a = t837;
    *(uint8_t*)0x7fff001fee89 = t838;
    *(uint64_t*)0x7fff001fee88 = v8742;

    // 0x142a0905f: add edx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t839;

    // 0x142a09062: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t840;

    // 0x142a09072: movzx eax, dl
    *(bytes<0>*)<sym> = t841;
    *(bytes<0>*)<sym> = t842;

    // 0x142a09091: cmp qword ptr [rbp - 0x138], 0
    *(bytes<0>*)<sym> = v6049;

    // 0x142a090a3: and esi, edx
    *(bytes<0>*)<sym> = t843;

    // 0x142a090ef: mov qword ptr [rdi + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t844;
    *(uint8_t*)0x7fff001fee96 = t845;
    *(uint8_t*)0x7fff001fee95 = t846;
    *(uint8_t*)0x7fff001fee94 = t847;
    *(uint8_t*)0x7fff001fee93 = t848;
    *(uint8_t*)0x7fff001fee92 = t849;
    *(uint8_t*)0x7fff001fee91 = t850;
    *(uint64_t*)0x7fff001fee90 = v8956;

    // 0x142a0911a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x7;
    *(uint8_t*)0x7fff001fedf6 = 0x45;
    *(uint8_t*)0x7fff001fedf5 = 0x18;
    *(uint8_t*)0x7fff001fedf4 = 0x3d;
    *(uint8_t*)0x7fff001fedf3 = 0xdc;
    *(uint8_t*)0x7fff001fedf2 = 0xc1;
    *(uint8_t*)0x7fff001fedf1 = 0x87;
    *(uint64_t*)0x7fff001fedf0 = v8993;

    // 0x142a0913e: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0xde;
    *(uint8_t*)0x7fff001fedd6 = 0xc6;
    *(uint8_t*)0x7fff001fedd5 = 0xb7;
    *(uint8_t*)0x7fff001fedd4 = 0x2b;
    *(uint8_t*)0x7fff001fedd3 = 0x3a;
    *(uint8_t*)0x7fff001fedd2 = 0x33;
    *(uint8_t*)0x7fff001fedd1 = 0x35;
    *(uint64_t*)0x7fff001fedd0 = v9024;

    // 0x142a091cc: movzx eax, cl
    *(bytes<0>*)<sym> = t851;
    *(bytes<0>*)<sym> = t852;

    // 0x142a0922e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t853;
    *(uint8_t*)0x7fff001fed7e = t854;
    *(uint8_t*)0x7fff001fed7d = t855;
    *(uint8_t*)0x7fff001fed7c = t856;
    *(uint8_t*)0x7fff001fed7b = t857;
    *(uint8_t*)0x7fff001fed7a = t858;
    *(uint8_t*)0x7fff001fed79 = t859;
    *(uint64_t*)0x7fff001fed78 = v9277;

    // 0x142a09240: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t860;
    *(uint8_t*)0x7fff001fee16 = t861;
    *(uint8_t*)0x7fff001fee15 = t862;
    *(uint8_t*)0x7fff001fee14 = t863;
    *(uint8_t*)0x7fff001fee13 = t864;
    *(uint8_t*)0x7fff001fee12 = t865;
    *(uint8_t*)0x7fff001fee11 = t866;
    *(uint64_t*)0x7fff001fee10 = v9305;

    // 0x142a09259: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t867;
    *(uint8_t*)0x7fff001fee1e = t868;
    *(uint8_t*)0x7fff001fee1d = t869;
    *(uint8_t*)0x7fff001fee1c = t870;
    *(uint8_t*)0x7fff001fee1b = t871;
    *(uint8_t*)0x7fff001fee1a = t872;
    *(uint8_t*)0x7fff001fee19 = t873;
    *(uint64_t*)0x7fff001fee18 = v9340;

    // 0x142a0927a: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t874;
    *(uint8_t*)0x7fff001fee0e = t875;
    *(uint8_t*)0x7fff001fee0d = t876;
    *(uint8_t*)0x7fff001fee0c = t877;
    *(uint8_t*)0x7fff001fee0b = t878;
    *(uint8_t*)0x7fff001fee0a = t879;
    *(uint8_t*)0x7fff001fee09 = t880;
    *(uint64_t*)0x7fff001fee08 = v9373;

    // 0x142a092b0: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t881;
    *(uint8_t*)0x7fff001fedde = t882;
    *(uint8_t*)0x7fff001feddd = t883;
    *(uint8_t*)0x7fff001feddc = t884;
    *(uint8_t*)0x7fff001feddb = t885;
    *(uint8_t*)0x7fff001fedda = t886;
    *(uint8_t*)0x7fff001fedd9 = t887;
    *(uint64_t*)0x7fff001fedd8 = v9439;

    // 0x142a092d0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t888;
    *(uint8_t*)0x7fff001fed8e = t889;
    *(uint8_t*)0x7fff001fed8d = t890;
    *(uint8_t*)0x7fff001fed8c = t891;
    *(uint8_t*)0x7fff001fed8b = t892;
    *(uint8_t*)0x7fff001fed8a = t893;
    *(uint8_t*)0x7fff001fed89 = t894;
    *(uint64_t*)0x7fff001fed88 = v9474;

    // 0x142a09300: mov qword ptr [rcx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t895;
    *(uint8_t*)0x7fff001feece = t896;
    *(uint8_t*)0x7fff001feecd = t897;
    *(uint8_t*)0x7fff001feecc = t898;
    *(uint8_t*)0x7fff001feecb = t899;
    *(uint8_t*)0x7fff001feeca = t900;
    *(uint8_t*)0x7fff001feec9 = t901;
    *(uint64_t*)0x7fff001feec8 = v9524;

    // 0x142a09347: mov qword ptr [rcx + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t902;
    *(uint8_t*)0x7fff001fef2e = t903;
    *(uint8_t*)0x7fff001fef2d = t904;
    *(uint8_t*)0x7fff001fef2c = t905;
    *(uint8_t*)0x7fff001fef2b = t906;
    *(uint8_t*)0x7fff001fef2a = t907;
    *(uint8_t*)0x7fff001fef29 = t908;
    *(uint64_t*)0x7fff001fef28 = v9590;

    // 0x142a093aa: mov qword ptr [r14 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t909;
    *(uint8_t*)0x7fff001fef36 = t910;
    *(uint8_t*)0x7fff001fef35 = t911;
    *(uint8_t*)0x7fff001fef34 = t912;
    *(uint8_t*)0x7fff001fef33 = t913;
    *(uint8_t*)0x7fff001fef32 = t914;
    *(uint8_t*)0x7fff001fef31 = t915;
    *(uint64_t*)0x7fff001fef30 = v9723;

    // 0x142a093d7: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t916;
    *(uint8_t*)0x7fff001fef46 = t917;
    *(uint8_t*)0x7fff001fef45 = t918;
    *(uint8_t*)0x7fff001fef44 = t919;
    *(uint8_t*)0x7fff001fef43 = t920;
    *(uint8_t*)0x7fff001fef42 = t921;
    *(uint8_t*)0x7fff001fef41 = t922;
    *(uint64_t*)0x7fff001fef40 = v9788;

    // 0x142a093fc: mov qword ptr [r14 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t923;
    *(uint8_t*)0x7fff001fef66 = t924;
    *(uint8_t*)0x7fff001fef65 = t925;
    *(uint8_t*)0x7fff001fef64 = t926;
    *(uint8_t*)0x7fff001fef63 = t927;
    *(uint8_t*)0x7fff001fef62 = t928;
    *(uint8_t*)0x7fff001fef61 = t929;
    *(uint64_t*)0x7fff001fef60 = v9841;

    // 0x142a09427: mov qword ptr [r14 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t930;
    *(uint8_t*)0x7fff001fef9e = t931;
    *(uint8_t*)0x7fff001fef9d = t932;
    *(uint8_t*)0x7fff001fef9c = t933;
    *(uint8_t*)0x7fff001fef9b = t934;
    *(uint8_t*)0x7fff001fef9a = t935;
    *(uint8_t*)0x7fff001fef99 = t936;
    *(uint64_t*)0x7fff001fef98 = v9876;

    // 0x142a09457: mov qword ptr [r14 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t937;
    *(uint8_t*)0x7fff001fefb6 = t938;
    *(uint8_t*)0x7fff001fefb5 = t939;
    *(uint8_t*)0x7fff001fefb4 = t940;
    *(uint8_t*)0x7fff001fefb3 = t941;
    *(uint8_t*)0x7fff001fefb2 = t942;
    *(uint8_t*)0x7fff001fefb1 = t943;
    *(uint64_t*)0x7fff001fefb0 = v9935;

    // 0x142a09475: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t944;
    *(uint8_t*)0x7fff001fefde = t945;
    *(uint8_t*)0x7fff001fefdd = t946;
    *(uint8_t*)0x7fff001fefdc = t947;
    *(uint8_t*)0x7fff001fefdb = t948;
    *(uint8_t*)0x7fff001fefda = t949;
    *(uint8_t*)0x7fff001fefd9 = t950;
    *(uint64_t*)0x7fff001fefd8 = v9972;

    // 0x140416b89: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x6b;
    *(uint64_t*)0x7fff001fee38 = 0x140416b8e;

    // 0x140416b96: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x6b;
    *(uint64_t*)0x7fff001feff8 = 0x140416b9a;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t951;
    *(uint8_t*)0x7fff001feff6 = t952;
    *(uint8_t*)0x7fff001feff5 = t953;
    *(uint8_t*)0x7fff001feff4 = t954;
    *(uint8_t*)0x7fff001feff3 = t955;
    *(uint8_t*)0x7fff001feff2 = t956;
    *(uint8_t*)0x7fff001feff1 = t957;
    *(uint64_t*)0x7fff001feff0 = v10141;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t958;
    *(uint8_t*)0x7fff001fefee = t959;
    *(uint8_t*)0x7fff001fefed = t960;
    *(uint8_t*)0x7fff001fefec = t961;
    *(uint8_t*)0x7fff001fefeb = t962;
    *(uint8_t*)0x7fff001fefea = t963;
    *(uint8_t*)0x7fff001fefe9 = t964;
    *(uint64_t*)0x7fff001fefe8 = v10173;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t965;
    *(uint8_t*)0x7fff001fefe6 = t966;
    *(uint8_t*)0x7fff001fefe5 = t967;
    *(uint8_t*)0x7fff001fefe4 = t968;
    *(uint8_t*)0x7fff001fefe3 = t969;
    *(uint8_t*)0x7fff001fefe2 = t970;
    *(uint8_t*)0x7fff001fefe1 = t971;
    *(uint64_t*)0x7fff001fefe0 = v10171;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;
```
