# Devirtualized pseudocode — chain bdll_1803ce758

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ce758` |
| seed | `0x10ff1bd6f29132a4` |
| insns_emulated | `4000` |
| expected_insns | `1592` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb86b692da1ac56c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1506 |
| raw mem_writes | 6333 |
| stmts after lifting | 7839 |
| constant-only writes before fold | 6506 |
| constant-only writes after fold  | 6506 |
| byte-stores coalesced | 175 |
| stmts killed by DCE | 5719 |
| CSE duplicate RHS avoided | 24 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xff28137e8d481730
   rdx = 0x7fd7dfe2210d3d2e
   r12 = 0x0
   r13 = 0x7fff001ff02c
   rsp = 0x7fff001fef68
   rip = 0xb86b692da1ac56ca
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4325)
    t2 = zext<?>(v4328)
    t3 = (v4336 * v3010)
    t4 = zext<?>(v4342)
    t5 = zext<?>(v4345)
    t6 = zext<?>(v4360)
    t7 = zext<?>(v4365)
    t8 = (v4373 >> 0x1e)
    t9 = zext<?>(v4384)
   t10 = zext<?>(v4387)
   t11 = (v4395 >> 0x1e)
   t12 = zext<?>(v4417)
   t13 = zext<?>(v4431)
   t14 = concat(0x0, (((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v4463)
   t16 = zext<?>(v4466)
   t17 = (v4467 << 0x1e)
   t18 = (v4366 | v4477)
   t19 = zext<?>(v4491)
   t20 = (v4499 >> 0x3c)
   t21 = (v4508 >> 0x3c)
   t22 = concat(extract<63:8>(v4501), (extract<7:0>(v4501) + extract<7:0>(v4510)))
   t23 = concat(extract<63:8>(v4388), (((~(v4538) & ~(v4542)) == 1) ? 0x1 : 0x0))
   t24 = concat(extract<63:8>(v4464), ((v4551 == 1) ? 0x1 : 0x0))
   t25 = concat(0x0, ((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) & ((v4551 == 1) ? 0x1 : 0x0)))
   t26 = concat(0x0, (((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) & ((v4551 == 1) ? 0x1 : 0x0)) | (((~(v4538) & ~(v4542)) == 1) ? 0x1 : 0x0)))
   t27 = concat(0x0, ((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) & ((v4551 == 1) ? 0x1 : 0x0)) | (((~(v4538) & ~(v4542)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4501) + extract<7:0>(v4510))))
   t28 = zext<?>(v4578)
   t29 = (v4579 << 0x3c)
   t30 = (v4484 & v4588)
   t31 = (v4590 + v4581)
   t32 = (v4597 + v4616)
   t33 = zext<?>(v5654)
   t34 = zext<?>(v5657)
   t35 = zext<?>(v5668)
   t36 = zext<?>(v5678)
   t37 = zext<?>(v5687)
   t38 = concat(0x0, (((~(v5713) & ~(v5717)) == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v5733 == 0) ? 0x1 : 0x0))
   t40 = zext<?>(v5739)
   t41 = zext<?>(v5750)
   t42 = zext<?>(v5759)
   t43 = (v5760 << 0x1e)
   t44 = (v5688 | v5770)
   t45 = zext<?>(v5784)
   t46 = zext<?>(v5795)
   t47 = zext<?>(v5803)
   t48 = concat(0x3fffff, (((~(v5820) & ~(v5824)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5828)
   t50 = concat(extract<63:8>(v5829), ((v5842 == 1) ? 0x1 : 0x0))
   t51 = concat(0x0, ((((~(v5713) & ~(v5717)) == 1) ? 0x1 : 0x0) & ((v5842 == 1) ? 0x1 : 0x0)))
   t52 = concat(0x0, (((((~(v5713) & ~(v5717)) == 1) ? 0x1 : 0x0) & ((v5842 == 1) ? 0x1 : 0x0)) | (((~(v5820) & ~(v5824)) == 1) ? 0x1 : 0x0)))
   t53 = concat(extract<63:8>(v5829), ((v5865 == 0) ? 0x1 : 0x0))
   t54 = concat(extract<63:8>(v5796), ((v5865 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, (((v5733 == 0) ? 0x1 : 0x0) & ((v5865 == 1) ? 0x1 : 0x0)))
   t56 = concat(0x0, ((((v5733 == 0) ? 0x1 : 0x0) & ((v5865 == 1) ? 0x1 : 0x0)) | ((v5865 == 0) ? 0x1 : 0x0)))
   t57 = concat(0x0, (((((v5733 == 0) ? 0x1 : 0x0) & ((v5865 == 1) ? 0x1 : 0x0)) | ((v5865 == 0) ? 0x1 : 0x0)) + v4525))
   t58 = concat(0x0, -((((((v5733 == 0) ? 0x1 : 0x0) & ((v5865 == 1) ? 0x1 : 0x0)) | ((v5865 == 0) ? 0x1 : 0x0)) + v4525)))
   t59 = concat(0x0, (-((((((v5733 == 0) ? 0x1 : 0x0) & ((v5865 == 1) ? 0x1 : 0x0)) | ((v5865 == 0) ? 0x1 : 0x0)) + v4525)) + (((((~(v5713) & ~(v5717)) == 1) ? 0x1 : 0x0) & ((v5842 == 1) ? 0x1 : 0x0)) | (((~(v5820) & ~(v5824)) == 1) ? 0x1 : 0x0))))
   t60 = zext<?>(v5910)
   t61 = (v5911 << 0x3c)
   t62 = (v5777 & v5920)
   t63 = (v5922 | v5913)
   t64 = (v5938 ^ v5936)
   t65 = (v5940 * v5936)
   t66 = (v5951 >> 0x3c)
   t67 = (v5960 >> 0x20)
   t68 = (v5962 >> (zext<64>(extract<7:0>(v5953)) & 0x3f))
   t69 = (v5969 ^ v5947)
   t70 = (v5976 * v5936)
   t71 = (v5989 ^ v5987)
   t72 = (v5991 * v5987)
   t73 = (v6002 >> 0x3c)
   t74 = (v6011 >> 0x20)
   t75 = (v6013 >> (zext<64>(extract<7:0>(v6004)) & 0x3f))
   t76 = (v6020 ^ v5998)
   t77 = (v6027 * v5987)
   t78 = (v5983 ^ v6034)
   t79 = (v6045 ^ v6038)
   t80 = concat(0x0, ((v6059 == 0) ? 0x1 : 0x0))
   t81 = (v6076 ^ v6074)
   t82 = (v6078 * v6074)
   t83 = (v6089 >> 0x3c)
   t84 = (v6098 >> 0x20)
   t85 = (v6100 >> (zext<64>(extract<7:0>(v6091)) & 0x3f))
   t86 = (v6107 ^ v6085)
   t87 = (v6114 * v6074)
   t88 = (v6121 ^ v6034)
   t89 = (v6132 ^ v6125)
   t90 = concat(0x0, ((v6146 == 0) ? 0x1 : 0x0))
   t91 = (v6141 | v6054)
   t92 = concat(extract<63:8>(v6085), ((v6166 == 1) ? 0x1 : 0x0))
   t93 = (v6172 ^ v6170)
   t94 = (v6185 * v6170)
   t95 = (v6196 >> 0x3c)
   t96 = (v6205 >> 0x20)
   t97 = (v6207 >> (zext<64>(extract<7:0>(v6198)) & 0x3f))
   t98 = (v6214 ^ v6192)
   t99 = (v6229 * v6170)
  t100 = concat(extract<63:8>(v6085), 0x0)
  t101 = (v6236 ^ v6034)
  t102 = concat(0x0, ((v6276 == 0) ? 0x1 : 0x0))
  t103 = concat(0x0, ((v6276 == 1) ? 0x1 : 0x0))
  t104 = (v6297 ^ v6295)
  t105 = (v6299 * v6295)
  t106 = (v6310 >> 0x3c)
  t107 = (v6319 >> 0x20)
  t108 = (v6321 >> (zext<64>(extract<7:0>(v6312)) & 0x3f))
  t109 = (v6328 ^ v6306)
  t110 = (v6357 * v6295)
  t111 = (v6364 ^ v6034)
  t112 = (v6394 - v6386)
  t113 = (v6408 ^ v6404)
  t114 = (v6410 * v6404)
  t115 = (v6421 >> 0x3c)
  t116 = (v6430 >> 0x20)
  t117 = (v6432 >> (zext<64>(extract<7:0>(v6423)) & 0x3f))
  t118 = (v6446 + v6396)
  t119 = (v6439 ^ v6417)
  t120 = (v6456 * v6404)
  t121 = (v6469 ^ v6467)
  t122 = (v6473 * v6467)
  t123 = (v6484 >> 0x3c)
  t124 = (v6493 >> 0x20)
  t125 = (v6495 >> (zext<64>(extract<7:0>(v6486)) & 0x3f))
  t126 = (v6502 ^ v6480)
  t127 = (v6509 * v6467)
  t128 = (v6516 ^ v6463)
  t129 = (v6529 ^ v6527)
  t130 = (v6531 * v6527)
  t131 = (v6542 >> 0x3c)
  t132 = (v6551 >> 0x20)
  t133 = (v6553 >> (zext<64>(extract<7:0>(v6544)) & 0x3f))
  t134 = (v6567 ^ v6520)
  t135 = (v6560 ^ v6538)
  t136 = (v6576 * v6527)
  t137 = (v6583 ^ v6463)
  t138 = (v6594 ^ v6587)
  t139 = (v6596 | v6569)
  t140 = (v6612 ^ v6610)
  t141 = (v6614 * v6610)
  t142 = (v6625 >> 0x3c)
  t143 = (v6634 >> 0x20)
  t144 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
  t145 = (v6643 ^ v6621)
  t146 = (v6650 * v6610)
  t147 = (v6657 ^ v6463)
  t148 = (v6668 ^ v6661)
  t149 = (v6670 | v6603)
  t150 = concat(0x0, ((v6693 == 1) ? 0x1 : 0x0))
  t151 = (v6701 ^ v6699)
  t152 = (v6703 * v6699)
  t153 = (v6714 >> 0x3c)
  t154 = (v6723 >> 0x20)
  t155 = (v6725 >> (zext<64>(extract<7:0>(v6716)) & 0x3f))
  t156 = (v6732 ^ v6710)
  t157 = (v6770 * v6699)
  t158 = (v6777 ^ v6463)
  t159 = (v6807 - v6799)
  t160 = (v6817 + v6809)
  t161 = (v6864 ^ v6862)
  t162 = (v6866 * v6862)
  t163 = (v6877 >> 0x3c)
  t164 = (v6886 >> 0x20)
  t165 = (v6888 >> (zext<64>(extract<7:0>(v6879)) & 0x3f))
  t166 = (v6895 ^ v6873)
  t167 = (v6926 * v6862)
  t168 = (v6939 ^ v6937)
  t169 = (v6941 * v6937)
  t170 = (v6952 >> 0x3c)
  t171 = (v6961 >> 0x20)
  t172 = (v6963 >> (zext<64>(extract<7:0>(v6954)) & 0x3f))
  t173 = (v6970 ^ v6948)
  t174 = (v6977 * v6937)
  t175 = (v6984 ^ v6933)
  t176 = (v6995 ^ v6988)
  t177 = (v7006 ^ v7004)
  t178 = (v7008 * v7004)
  t179 = (v7019 >> 0x3c)
  t180 = (v7028 >> 0x20)
  t181 = (v7030 >> (zext<64>(extract<7:0>(v7021)) & 0x3f))
  t182 = (v7037 ^ v7015)
  t183 = (v7044 * v7004)
  t184 = (v7051 ^ v6933)
  t185 = (v7064 ^ v7062)
  t186 = (v7068 * v7062)
  t187 = (v7079 >> 0x3c)
  t188 = (v7088 >> 0x20)
  t189 = (v7090 >> (zext<64>(extract<7:0>(v7081)) & 0x3f))
  t190 = (v7104 ^ v7055)
  t191 = (v7106 | v6997)
  t192 = (v7097 ^ v7075)
  t193 = (v7120 * v7062)
  t194 = (v7127 ^ v6933)
  t195 = (v7138 ^ v7131)
  t196 = (v7140 | v7113)
  t197 = concat(0x0, ((v7208 == 1) ? 0x1 : 0x0))
  t198 = (v7214 ^ v7212)
  t199 = (v7216 * v7212)
  t200 = (v7227 >> 0x3c)
  t201 = (v7236 >> 0x20)
  t202 = (v7238 >> (zext<64>(extract<7:0>(v7229)) & 0x3f))
  t203 = (v7245 ^ v7223)
  t204 = (v7279 * v7212)
  t205 = (v7286 ^ v6933)
  t206 = (v7308 - v6831)
  t207 = (v7334 + v7326)
  t208 = (v7454 * v7434)
  t209 = (v7567 * v7569)
  t210 = (v7569 - v7575)
  t211 = (v7571 - v7575)
  t212 = zext<?>(v7825)
  t213 = zext<?>(v7830)
  t214 = zext<?>(v7848)
  t215 = (v7849 << 0x1e)
  t216 = (v7831 | v7859)
  t217 = zext<?>(v7873)
  t218 = concat(extract<63:8>(v7889), (extract<7:0>(v7889) + zext<?>(v7883)))
  t219 = (v7866 & v7899)
  t220 = zext<?>(v7909)
  t221 = (v7910 << 0x3c)
  t222 = (v7901 | v7912)
  t223 = (v7926 * v7919)
  t224 = (v7978 - v7980)
  t225 = (v8125 ^ v8121)
  t226 = (v8127 * v8121)
  t227 = (v8138 >> 0x3c)
  t228 = (v8147 >> 0x20)
  t229 = (v8149 >> (zext<64>(extract<7:0>(v8140)) & 0x3f))
  t230 = (v8156 ^ v8134)
  t231 = (v8163 * v8121)
  t232 = (v8123 ^ v8174)
  t233 = (v8176 * v8174)
  t234 = (v8187 >> 0x3c)
  t235 = (v8196 >> 0x20)
  t236 = (v8198 >> (zext<64>(extract<7:0>(v8189)) & 0x3f))
  t237 = (v8205 ^ v8183)
  t238 = (v8212 * v8174)
  t239 = (v8223 ^ v8170)
  t240 = zext<?>(v8232)
  t241 = (v8240 ^ v8225)
  t242 = (v8249 + v8242)
  t243 = zext<?>(v8261)
  t244 = zext<?>(v8271)
  t245 = zext<?>(v8311)
  t246 = zext<?>(v8359)
  t247 = zext<?>(v8362)
  t248 = concat(extract<63:8>(v8360), (extract<7:0>(v8225) ^ 0x6d))
  t249 = concat(extract<63:8>(v8360), ((extract<7:0>(v8225) ^ 0x6d) + 0x4d))
  t250 = zext<?>(v8380)
  t251 = concat(extract<63:8>(v8381), (((extract<7:0>(v8225) ^ 0x6d) + 0x4d) & 0x1f))
  t252 = concat(extract<63:8>(v8363), (extract<7:0>(v8225) ^ 0x13))
  t253 = concat(extract<63:8>(v8363), ((extract<7:0>(v8225) ^ 0x13) + 0x59))
  t254 = zext<?>(v8409)
  t255 = zext<?>(v8417)
  t256 = zext<?>(v8422)
  t257 = zext<?>(v8437)
  t258 = zext<?>(v8470)
  t259 = zext<?>(v8508)
  t260 = concat(0x0, (((~(v8532) & ~(v8536)) == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v8540)
  t262 = zext<?>(v8557)
  t263 = concat(0x0, (((~(v8574) & ~(v8578)) == 1) ? 0x1 : 0x0))
  t264 = concat(0x0, ((v8594 == 1) ? 0x1 : 0x0))
  t265 = zext<?>(v8598)
  t266 = zext<?>(v8606)
  t267 = (v8251 >> 0x1e)
  t268 = zext<?>(v8765)
  t269 = zext<?>(v8776)
  t270 = zext<?>(v8784)
  t271 = concat(extract<63:8>(v8785), (extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)))
  t272 = zext<?>(v8800)
  t273 = zext<?>(v8803)
  t274 = concat(extract<63:8>(v8785), ((extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)) | ((extract<7:0>(v8225) ^ 0x13) + 0x59)))
  t275 = concat(extract<63:8>(v8804), (extract<7:0>((v8792 + v8401)) - ((extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)) | ((extract<7:0>(v8225) ^ 0x13) + 0x59))))
  t276 = concat(extract<63:8>(v8801), ((extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)) & 0x1f))
  t277 = concat(extract<63:8>(v8813), (extract<7:0>((v8792 + v8401)) & 0x1f))
  t278 = concat(extract<63:8>(v8363), (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5))
  t279 = concat(extract<63:8>(v8360), (((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5))
  t280 = concat(extract<63:8>(v8360), ((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)))
  t281 = zext<?>(v8867)
  t282 = concat(extract<63:8>(v8868), (((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) | (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)))
  t283 = concat(extract<63:8>(v8360), ((((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) + (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)) + zext<?>(v8879)))
  t284 = concat(extract<63:8>(v8804), ((extract<7:0>((v8792 + v8401)) - ((extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)) | ((extract<7:0>(v8225) ^ 0x13) + 0x59))) & 0x1f))
  t285 = concat(extract<63:8>(v8360), (((((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) + (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)) + zext<?>(v8879)) - ((((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) | (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)) + zext<?>(v8902))))
  t286 = concat(extract<63:8>(v8360), ((((((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) + (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)) + zext<?>(v8879)) - ((((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) | (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)) + zext<?>(v8902))) << 0x5))
  t287 = concat(extract<63:8>(v8360), (((((((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) + (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)) + zext<?>(v8879)) - ((((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) | (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)) + zext<?>(v8902))) << 0x5) | ((extract<7:0>((v8792 + v8401)) - ((extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)) | ((extract<7:0>(v8225) ^ 0x13) + 0x59))) & 0x1f)))
  t288 = zext<?>(v8930)
  t289 = zext<?>(v8938)
  t290 = zext<?>(v8949)
  t291 = zext<?>(v8957)
  t292 = zext<?>(v8965)
  t293 = (v8984 | v6061)
  t294 = zext<?>(v9004)
  t295 = zext<?>(v9007)
  t296 = (v8995 | v6278)
  t297 = (v9015 | v8986)
  t298 = (v9029 * v9008)
  t299 = (v9035 * v9008)
  t300 = (v9065 * v9049)
  t301 = (v9031 + v9067)
  t302 = (v9057 - v9067)
  t303 = (v9049 - v9067)
  t304 = (v9202 * v9204)
  t305 = (v9204 - v3223)
  t306 = (v9210 + v9218)
  t307 = (v9230 + v9206)
  t308 = (v10116 * v8966)
  t309 = (v10428 + v10420)
  t310 = (v10592 + v10584)
  t311 = (v10892 + v10801)
  t312 = (v10920 + v10918)
  t313 = extract<63:56>(v2059)
  t314 = extract<55:48>(v2059)
  t315 = extract<47:40>(v2059)
  t316 = extract<39:32>(v2059)
  t317 = extract<31:24>(v2059)
  t318 = extract<23:16>(v2059)
  t319 = extract<15:8>(v2059)
  t320 = extract<63:56>(v2050)
  t321 = extract<55:48>(v2050)
  t322 = extract<47:40>(v2050)
  t323 = extract<39:32>(v2050)
  t324 = extract<31:24>(v2050)
  t325 = extract<23:16>(v2050)
  t326 = extract<15:8>(v2050)
  t327 = extract<63:56>(v2056)
  t328 = extract<55:48>(v2056)
  t329 = extract<47:40>(v2056)
  t330 = extract<39:32>(v2056)
  t331 = extract<31:24>(v2056)
  t332 = extract<23:16>(v2056)
  t333 = extract<15:8>(v2056)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v2055)
  t349 = extract<55:48>(v2055)
  t350 = extract<47:40>(v2055)
  t351 = extract<39:32>(v2055)
  t352 = extract<31:24>(v2055)
  t353 = extract<23:16>(v2055)
  t354 = extract<15:8>(v2055)
  t355 = extract<63:56>(v2054)
  t356 = extract<55:48>(v2054)
  t357 = extract<47:40>(v2054)
  t358 = extract<39:32>(v2054)
  t359 = extract<31:24>(v2054)
  t360 = extract<23:16>(v2054)
  t361 = extract<15:8>(v2054)
  t362 = extract<63:56>(v2051)
  t363 = extract<55:48>(v2051)
  t364 = extract<47:40>(v2051)
  t365 = extract<39:32>(v2051)
  t366 = extract<31:24>(v2051)
  t367 = extract<23:16>(v2051)
  t368 = extract<15:8>(v2051)
  t369 = extract<63:56>(v2247)
  t370 = extract<55:48>(v2247)
  t371 = extract<47:40>(v2247)
  t372 = extract<39:32>(v2247)
  t373 = extract<31:24>(v2247)
  t374 = extract<23:16>(v2247)
  t375 = extract<15:8>(v2247)
  t376 = extract<63:56>(v2058)
  t377 = extract<55:48>(v2058)
  t378 = extract<47:40>(v2058)
  t379 = extract<39:32>(v2058)
  t380 = extract<31:24>(v2058)
  t381 = extract<23:16>(v2058)
  t382 = extract<15:8>(v2058)
  t383 = extract<63:56>(v2053)
  t384 = extract<55:48>(v2053)
  t385 = extract<47:40>(v2053)
  t386 = extract<39:32>(v2053)
  t387 = extract<31:24>(v2053)
  t388 = extract<23:16>(v2053)
  t389 = extract<15:8>(v2053)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2844)
  t398 = extract<55:48>(v2844)
  t399 = extract<47:40>(v2844)
  t400 = extract<39:32>(v2844)
  t401 = extract<31:24>(v2844)
  t402 = extract<23:16>(v2844)
  t403 = extract<15:8>(v2844)
  t404 = extract<63:56>(v2857)
  t405 = extract<55:48>(v2857)
  t406 = extract<47:40>(v2857)
  t407 = extract<39:32>(v2857)
  t408 = extract<31:24>(v2857)
  t409 = extract<23:16>(v2857)
  t410 = extract<15:8>(v2857)
  t411 = extract<63:56>(v2997)
  t412 = extract<55:48>(v2997)
  t413 = extract<47:40>(v2997)
  t414 = extract<39:32>(v2997)
  t415 = extract<31:24>(v2997)
  t416 = extract<23:16>(v2997)
  t417 = extract<15:8>(v2997)
  t418 = extract<63:56>(v3010)
  t419 = extract<55:48>(v3010)
  t420 = extract<47:40>(v3010)
  t421 = extract<39:32>(v3010)
  t422 = extract<31:24>(v3010)
  t423 = extract<23:16>(v3010)
  t424 = extract<15:8>(v3010)
  t425 = extract<63:56>(v3036)
  t426 = extract<55:48>(v3036)
  t427 = extract<47:40>(v3036)
  t428 = extract<39:32>(v3036)
  t429 = extract<31:24>(v3036)
  t430 = extract<23:16>(v3036)
  t431 = extract<15:8>(v3036)
  t432 = extract<63:56>(v3049)
  t433 = extract<55:48>(v3049)
  t434 = extract<47:40>(v3049)
  t435 = extract<39:32>(v3049)
  t436 = extract<31:24>(v3049)
  t437 = extract<23:16>(v3049)
  t438 = extract<15:8>(v3049)
  t439 = extract<63:56>(v3062)
  t440 = extract<55:48>(v3062)
  t441 = extract<47:40>(v3062)
  t442 = extract<39:32>(v3062)
  t443 = extract<31:24>(v3062)
  t444 = extract<23:16>(v3062)
  t445 = extract<15:8>(v3062)
  t446 = extract<31:0>(v4323)
  t447 = (v4325 & 0x3fffffff)
  t448 = extract<31:0>(v4338)
  t449 = (v4342 & 0x3fffffff)
  t450 = extract<31:24>(v4345)
  t451 = extract<23:16>(v4345)
  t452 = extract<15:8>(v4345)
  t453 = extract<7:0>(v4345)
  t454 = extract<31:0>((v4323 + v4338))
  t455 = (v4360 & 0x3fffffff)
  t456 = extract<31:0>(v4377)
  t457 = (v4384 & 0x3fffffff)
  t458 = extract<63:56>(v4363)
  t459 = extract<55:48>(v4363)
  t460 = extract<47:40>(v4363)
  t461 = extract<39:32>(v4363)
  t462 = extract<31:24>(v4363)
  t463 = extract<23:16>(v4363)
  t464 = extract<15:8>(v4363)
  t465 = extract<31:0>(v4410)
  t466 = extract<63:56>(v4410)
  t467 = extract<55:48>(v4410)
  t468 = extract<47:40>(v4410)
  t469 = extract<39:32>(v4410)
  t470 = extract<31:24>(v4410)
  t471 = extract<23:16>(v4410)
  t472 = extract<15:8>(v4410)
  t473 = (v4417 & 0x3fffffff)
  t474 = extract<31:24>(v4431)
  t475 = extract<23:16>(v4431)
  t476 = extract<15:8>(v4431)
  t477 = extract<7:0>(v4431)
  t478 = (v4328 - v4365)
  t479 = extract<31:0>((v4461 + v4410))
  t480 = (extract<31:0>(v4377) + v4463)
  t481 = (v4466 & 0x3fffffff)
  t482 = extract<63:56>(v4510)
  t483 = extract<55:48>(v4510)
  t484 = extract<47:40>(v4510)
  t485 = extract<39:32>(v4510)
  t486 = extract<31:24>(v4510)
  t487 = extract<23:16>(v4510)
  t488 = extract<15:8>(v4510)
  t489 = (v4387 - v4491)
  t490 = (v4463 & 0x3fffffff)
  t491 = ((((((~(v4455) & ~(v4459)) == 1) ? 0x1 : 0x0) & ((v4551 == 1) ? 0x1 : 0x0)) | (((~(v4538) & ~(v4542)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v4501) + extract<7:0>(v4510)))
  t492 = zext<?>(v4577)
  t493 = extract<31:0>(v5652)
  t494 = -(v5654)
  t495 = (v5657 & 0x3fffffff)
  t496 = -(extract<31:0>(v5652))
  t497 = (v5678 & 0x3fffffff)
  t498 = (v5668 - v5687)
  t499 = (extract<31:0>(v5737) + extract<31:0>(v5735))
  t500 = -(v5739)
  t501 = (v5750 + extract<31:0>(v5719))
  t502 = (v5784 & 0x3fffffff)
  t503 = (v5759 & 0x3fffffff)
  t504 = (v5795 - v5803)
  t505 = extract<31:0>(v5719)
  t506 = (v5828 & 0x3fffffff)
  t507 = (-((((((v5733 == 0) ? 0x1 : 0x0) & ((v5865 == 1) ? 0x1 : 0x0)) | ((v5865 == 0) ? 0x1 : 0x0)) + v4525)) + (((((~(v5713) & ~(v5717)) == 1) ? 0x1 : 0x0) & ((v5842 == 1) ? 0x1 : 0x0)) | (((~(v5820) & ~(v5824)) == 1) ? 0x1 : 0x0)))
  t508 = zext<?>(v5909)
  t509 = extract<63:56>(v5929)
  t510 = extract<55:48>(v5929)
  t511 = extract<47:40>(v5929)
  t512 = extract<39:32>(v5929)
  t513 = extract<31:24>(v5929)
  t514 = extract<23:16>(v5929)
  t515 = extract<15:8>(v5929)
  t516 = (v6247 - v6254)
  t517 = extract<63:56>(v6368)
  t518 = extract<55:48>(v6368)
  t519 = extract<47:40>(v6368)
  t520 = extract<39:32>(v6368)
  t521 = extract<31:24>(v6368)
  t522 = extract<23:16>(v6368)
  t523 = extract<15:8>(v6368)
  t524 = extract<63:56>(v6781)
  t525 = extract<55:48>(v6781)
  t526 = extract<47:40>(v6781)
  t527 = extract<39:32>(v6781)
  t528 = extract<31:24>(v6781)
  t529 = extract<23:16>(v6781)
  t530 = extract<15:8>(v6781)
  t531 = extract<63:56>(v7290)
  t532 = extract<55:48>(v7290)
  t533 = extract<47:40>(v7290)
  t534 = extract<39:32>(v7290)
  t535 = extract<31:24>(v7290)
  t536 = extract<23:16>(v7290)
  t537 = extract<15:8>(v7290)
  t538 = extract<63:56>(v7539)
  t539 = extract<55:48>(v7539)
  t540 = extract<47:40>(v7539)
  t541 = extract<39:32>(v7539)
  t542 = extract<31:24>(v7539)
  t543 = extract<23:16>(v7539)
  t544 = extract<15:8>(v7539)
  t545 = extract<63:56>(v7748)
  t546 = extract<55:48>(v7748)
  t547 = extract<47:40>(v7748)
  t548 = extract<39:32>(v7748)
  t549 = extract<31:24>(v7748)
  t550 = extract<23:16>(v7748)
  t551 = extract<15:8>(v7748)
  t552 = extract<31:0>((0x1 + v7823))
  t553 = (v7825 & 0x3fffffff)
  t554 = (v7830 - v4345)
  t555 = (extract<31:0>(v7846) + zext<?>(v7840))
  t556 = (v7848 & 0x3fffffff)
  t557 = (v7873 - v4431)
  t558 = (extract<7:0>(v7889) + zext<?>(v7883))
  t559 = zext<?>(v7908)
  t560 = (extract<31:0>(v8219) ^ extract<31:0>(v8170))
  t561 = (0x3fff8000 & extract<31:0>(v8251))
  t562 = (0x7fff & extract<31:0>(v8251))
  t563 = (v8261 >> 0xf)
  t564 = extract<31:24>(v8311)
  t565 = extract<23:16>(v8311)
  t566 = extract<15:8>(v8311)
  t567 = extract<31:0>(v8225)
  t568 = extract<31:0>(v8372)
  t569 = (v8232 ^ 0x9d8c42df)
  t570 = extract<31:0>((0x7533a2cb + v8410))
  t571 = (v8417 >> 0x16)
  t572 = extract<31:24>(v8422)
  t573 = extract<23:16>(v8422)
  t574 = extract<15:8>(v8422)
  t575 = (v8417 >> 0xb)
  t576 = (v8409 + 0x7533a2cb)
  t577 = (v8470 & 0x7ff)
  t578 = extract<31:24>(v8508)
  t579 = extract<23:16>(v8508)
  t580 = extract<15:8>(v8508)
  t581 = -(extract<15:0>(v8508))
  t582 = (v8437 + extract<31:0>(v8538))
  t583 = (0x7ff & v8540)
  t584 = -(extract<15:0>(v8557))
  t585 = (v8540 & 0x7ff)
  t586 = (extract<31:0>(v8596) & extract<31:0>(v8538))
  t587 = (v8598 | extract<31:0>(v8580))
  t588 = (v8422 + v8606)
  t589 = (v8765 >> 0x6)
  t590 = (v8776 & 0xf)
  t591 = extract<31:0>(v8792)
  t592 = extract<31:0>((v8792 + v8401))
  t593 = (((extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)) & 0x1f) - (((extract<7:0>(v8225) ^ 0x6d) + 0x4d) & 0x1f))
  t594 = extract<31:0>(v8859)
  t595 = ((extract<7:0>((v8792 + v8401)) & 0x1f) - ((extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)) & 0x1f))
  t596 = ((extract<7:0>((v8792 + v8401)) & 0x1f) - ((extract<7:0>((v8792 + v8401)) - ((extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)) | ((extract<7:0>(v8225) ^ 0x13) + 0x59))) & 0x1f))
  t597 = (v8540 << 0xb)
  t598 = (v8930 + v8508)
  t599 = (v8938 & 0x3fffff)
  t600 = (v8765 << 0x16)
  t601 = (v8949 | v8957)
  t602 = extract<63:56>(v8966)
  t603 = extract<55:48>(v8966)
  t604 = extract<47:40>(v8966)
  t605 = extract<39:32>(v8966)
  t606 = extract<31:24>(v8965)
  t607 = extract<23:16>(v8965)
  t608 = extract<15:8>(v8965)
  t609 = extract<31:0>(v8923)
  t610 = (v8965 >> (zext<32>((((((((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) + (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)) + zext<?>(v8879)) - ((((((extract<7:0>(v8225) ^ 0x6d) + 0x4d) >> 0x5) + zext<?>(v8853)) | (((extract<7:0>(v8225) ^ 0x13) + 0x59) >> 0x5)) + zext<?>(v8902))) << 0x5) | ((extract<7:0>((v8792 + v8401)) - ((extract<7:0>(v8784) + ((extract<7:0>(v8225) ^ 0x6d) + 0x4d)) | ((extract<7:0>(v8225) ^ 0x13) + 0x59))) & 0x1f))) & 0x1f))
  t611 = extract<63:56>(v9123)
  t612 = extract<55:48>(v9123)
  t613 = extract<47:40>(v9123)
  t614 = extract<39:32>(v9123)
  t615 = extract<31:24>(v9123)
  t616 = extract<23:16>(v9123)
  t617 = extract<15:8>(v9123)
  t618 = extract<63:56>(v9187)
  t619 = extract<55:48>(v9187)
  t620 = extract<47:40>(v9187)
  t621 = extract<39:32>(v9187)
  t622 = extract<31:24>(v9187)
  t623 = extract<23:16>(v9187)
  t624 = extract<15:8>(v9187)
  t625 = extract<63:56>(v9980)
  t626 = extract<55:48>(v9980)
  t627 = extract<47:40>(v9980)
  t628 = extract<39:32>(v9980)
  t629 = extract<31:24>(v9980)
  t630 = extract<23:16>(v9980)
  t631 = extract<15:8>(v9980)
  t632 = extract<63:56>(v9993)
  t633 = extract<55:48>(v9993)
  t634 = extract<47:40>(v9993)
  t635 = extract<39:32>(v9993)
  t636 = extract<31:24>(v9993)
  t637 = extract<23:16>(v9993)
  t638 = extract<15:8>(v9993)
  t639 = extract<63:56>(v10032)
  t640 = extract<55:48>(v10032)
  t641 = extract<47:40>(v10032)
  t642 = extract<39:32>(v10032)
  t643 = extract<31:24>(v10032)
  t644 = extract<23:16>(v10032)
  t645 = extract<15:8>(v10032)
  t646 = extract<63:56>(v10045)
  t647 = extract<55:48>(v10045)
  t648 = extract<47:40>(v10045)
  t649 = extract<39:32>(v10045)
  t650 = extract<31:24>(v10045)
  t651 = extract<23:16>(v10045)
  t652 = extract<15:8>(v10045)
  t653 = extract<63:56>(v11213)
  t654 = extract<55:48>(v11213)
  t655 = extract<47:40>(v11213)
  t656 = extract<39:32>(v11213)
  t657 = extract<31:24>(v11213)
  t658 = extract<23:16>(v11213)
  t659 = extract<15:8>(v11213)
  t660 = extract<63:56>(v11217)
  t661 = extract<55:48>(v11217)
  t662 = extract<47:40>(v11217)
  t663 = extract<39:32>(v11217)
  t664 = extract<31:24>(v11217)
  t665 = extract<23:16>(v11217)
  t666 = extract<15:8>(v11217)
  t667 = extract<63:56>(v11237)
  t668 = extract<55:48>(v11237)
  t669 = extract<47:40>(v11237)
  t670 = extract<39:32>(v11237)
  t671 = extract<31:24>(v11237)
  t672 = extract<23:16>(v11237)
  t673 = extract<15:8>(v11237)
  t674 = extract<63:56>(v11233)
  t675 = extract<55:48>(v11233)
  t676 = extract<47:40>(v11233)
  t677 = extract<39:32>(v11233)
  t678 = extract<31:24>(v11233)
  t679 = extract<23:16>(v11233)
  t680 = extract<15:8>(v11233)
  t681 = extract<63:56>(v11191)
  t682 = extract<55:48>(v11191)
  t683 = extract<47:40>(v11191)
  t684 = extract<39:32>(v11191)
  t685 = extract<31:24>(v11191)
  t686 = extract<23:16>(v11191)
  t687 = extract<15:8>(v11191)
  t688 = extract<63:56>(v11247)
  t689 = extract<55:48>(v11247)
  t690 = extract<47:40>(v11247)
  t691 = extract<39:32>(v11247)
  t692 = extract<31:24>(v11247)
  t693 = extract<23:16>(v11247)
  t694 = extract<15:8>(v11247)
  t695 = extract<63:56>(v11225)
  t696 = extract<55:48>(v11225)
  t697 = extract<47:40>(v11225)
  t698 = extract<39:32>(v11225)
  t699 = extract<31:24>(v11225)
  t700 = extract<23:16>(v11225)
  t701 = extract<15:8>(v11225)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810cd114: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1816bf10f: mov rbp, rsp
    rbp = v2809;

    // 0x1816bf119: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1816bf124: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1816bf130: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1816bf13c: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1816bf144: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v2770;

    // 0x1816bf186: mov r15, rsi
    r15 = v2930;

    // 0x1816bf193: mov rdx, rax
    rdx = v2936;

    // 0x1816bf1a6: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1816bf1b9: add rcx, rsi
    rcx = v2981;

    // 0x1816bf1bc: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x1816bf1c8: mov r11, qword ptr [r12 + 0x80]
    r11 = v2049;

    // 0x1816bf1e6: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x1816bf1f2: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1816bf201: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1816bf210: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1816bf22e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x1816bf23d: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x1816bf271: mov rdx, rax
    rdx = v2936;

    // 0x1816bf28b: add rcx, rsi
    rcx = v3173;

    // 0x1816bf2da: mov r9, rdx
    r9 = v3256;

    // 0x1816bf305: mov r10, r8
    r10 = v2872;

    // 0x1816bf30f: mov r8, rax
    r8 = v2936;

    // 0x1816bf334: add rcx, rdx
    rcx = v3387;

    // 0x1816bf34b: mov rax, r8
    rax = v3341;

    // 0x1816bf3b9: mov r15, r10
    r15 = v3487;

    // 0x1816bf3cd: sub r8, r10
    r8 = v3581;

    // 0x1816bf3ec: mov rsi, r10
    rsi = v3487;

    // 0x1816bf3ef: mov r13, r10
    r13 = v3487;

    // 0x1816bf3f8: mov r9, rsi
    r9 = v3647;

    // 0x1816bf409: mov rdx, rax
    rdx = v3491;

    // 0x1816bf434: or r14, r9
    r14 = v3749;

    // 0x1816bf43a: mov r9, r13
    r9 = v3645;

    // 0x1816bf495: mov rcx, r14
    rcx = v3756;

    // 0x1816bf49b: or rcx, rax
    rcx = v3915;

    // 0x1816bf4a8: mov rdx, rcx
    rdx = v3933;

    // 0x1816bf4ab: mov rdi, rcx
    rdi = v3933;

    // 0x1816bf4ae: xor rdx, rax
    rdx = v3940;

    // 0x1816bf4b5: mov rcx, rdx
    rcx = v3953;

    // 0x1816bf4bc: mov rsi, rdx
    rsi = v3953;

    // 0x1816bf4c9: mov r9, rsi
    r9 = v3982;

    // 0x1816bf4d6: mov rsi, rdi
    rsi = v3944;

    // 0x1816bf4d9: xor rsi, rdx
    rsi = v3991;

    // 0x1816bf4e0: mov rcx, rsi
    rcx = v4002;

    // 0x1816bf4e7: mov r10, rsi
    r10 = v4002;

    // 0x1816bf522: mov rsi, rdi
    rsi = v3944;

    // 0x1816bf52c: xor rsi, rax
    rsi = v4082;

    // 0x1816bf533: mov rcx, rsi
    rcx = v4104;

    // 0x1816bf53a: mov r10, rsi
    r10 = v4104;

    // 0x1816bf570: or rcx, rdx
    rcx = v4062;

    // 0x1816bf580: mov rsi, rdi
    rsi = v3944;

    // 0x1816bf583: xor rsi, rdx
    rsi = v4207;

    // 0x1816bf58a: mov rcx, rsi
    rcx = v4218;

    // 0x1816bf591: mov r10, rsi
    r10 = v4218;

    // 0x1816bf5cf: imul r8, rcx
    r8 = v3583;

    // 0x1816bf5d8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3036;

    // 0x1816bf5dc: mov esi, ecx
    rsi = t1;

    // 0x1816bf5de: and esi, ebx
    rsi = t2;

    // 0x1816bf5ea: imul rdx, r11
    rdx = t3;

    // 0x1816bf5ee: mov eax, edx
    rax = t4;

    // 0x1816bf5f0: and eax, ebx
    rax = t5;

    // 0x1816bf5f8: lea eax, [rcx + rdx]
    rax = t6;

    // 0x1816bf5fb: mov r11, rdx
    r11 = v4338;

    // 0x1816bf5fe: and eax, ebx
    rax = t7;

    // 0x1816bf600: mov r10, rcx
    r10 = v4323;

    // 0x1816bf603: mov r9, rcx
    r9 = v4323;

    // 0x1816bf606: shr r10, 0x1e
    r10 = t8;

    // 0x1816bf60a: mov edx, r10d
    rdx = t9;

    // 0x1816bf60d: and edx, ebx
    rdx = t10;

    // 0x1816bf60f: mov rdi, r11
    rdi = v4363;

    // 0x1816bf612: mov r14, r11
    r14 = v4363;

    // 0x1816bf619: shr rdi, 0x1e
    rdi = t11;

    // 0x1816bf61d: mov ecx, edi
    rcx = t12;

    // 0x1816bf623: and ecx, ebx
    rcx = t13;

    // 0x1816bf62f: seta cl
    rcx = t14;

    // 0x1816bf632: lea esi, [rcx + rdi]
    rsi = t15;

    // 0x1816bf635: add r10d, esi
    r10 = t16;

    // 0x1816bf638: mov r11d, r10d
    r11 = t16;

    // 0x1816bf63b: shl r10, 0x1e
    r10 = t17;

    // 0x1816bf63f: or rax, r10
    rax = t18;

    // 0x1816bf642: and r11d, ebx
    r11 = t19;

    // 0x1816bf645: mov r10, r9
    r10 = v4375;

    // 0x1816bf648: shr r10, 0x3c
    r10 = t20;

    // 0x1816bf64c: mov rdi, r14
    rdi = v4397;

    // 0x1816bf64f: shr rdi, 0x3c
    rdi = t21;

    // 0x1816bf65a: add r10b, dil
    r10 = t22;

    // 0x1816bf660: seta dl
    rdx = t23;

    // 0x1816bf669: sete sil
    rsi = t24;

    // 0x1816bf66d: and cl, sil
    rcx = t25;

    // 0x1816bf670: or cl, dl
    rcx = t26;

    // 0x1816bf672: add cl, r10b
    rcx = t27;

    // 0x1816bf675: movzx ecx, cl
    rcx = t28;

    // 0x1816bf678: shl rcx, 0x3c
    rcx = t29;

    // 0x1816bf686: and rax, rdx
    rax = t30;

    // 0x1816bf689: add rax, rcx
    rax = t31;

    // 0x1816bf696: add rax, r15
    rax = t32;

    // 0x1816bf6a8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2872;

    // 0x1816bf6d3: sub r15, rax
    r15 = v4684;

    // 0x1816bf6d6: add r8, r13
    r8 = v4317;

    // 0x1816bf6d9: add r8, rax
    r8 = v4700;

    // 0x1816bf83f: mov r11, qword ptr [rbp - 0x30]
    r11 = v2932;

    // 0x1816bf853: mov rsi, rdx
    rsi = v5281;

    // 0x1816bf856: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2870;

    // 0x1816bf874: mov r15, qword ptr [rbp - 0x110]
    r15 = v4299;

    // 0x1816bf87b: imul rsi, r15
    rsi = v5305;

    // 0x1816bf87f: mov rax, qword ptr [rbp - 0x18]
    rax = v3435;

    // 0x1816bf895: mov rax, qword ptr [rbp - 0x98]
    rax = v3645;

    // 0x1816bf8ac: mov rax, qword ptr [rbp - 0x70]
    rax = v3647;

    // 0x1816bf8b9: or r10, rax
    r10 = v5358;

    // 0x1816bf8bf: mov rax, qword ptr [rbp - 0x48]
    rax = v3783;

    // 0x1816bf8d9: or r10, rax
    r10 = v5424;

    // 0x1816bf8e6: mov r9, qword ptr [rbp - 0x10]
    r9 = v2872;

    // 0x1816bf8f0: mov rbx, rdx
    rbx = v5281;

    // 0x1816bf90d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3944;

    // 0x1816bf914: xor rdx, rax
    rdx = v5486;

    // 0x1816bf91b: mov rcx, rdx
    rcx = v5497;

    // 0x1816bf922: mov rdi, rdx
    rdi = v5497;

    // 0x1816bf947: imul r14, r15
    r14 = v5478;

    // 0x1816bf95c: mov r13, r11
    r13 = v5265;

    // 0x1816bf967: imul r8, r15
    r8 = v5546;

    // 0x1816bf99f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4363;

    // 0x1816bf9a3: mov r11d, edi
    r11 = t33;

    // 0x1816bf9a6: neg r11d
    r11 = t34;

    // 0x1816bf9ae: and r11d, ebx
    r11 = t35;

    // 0x1816bf9b3: sub eax, edi
    rax = t36;

    // 0x1816bf9b5: and eax, ebx
    rax = t37;

    // 0x1816bf9b7: mov r9, rcx
    r9 = v5648;

    // 0x1816bf9c3: seta bl
    rbx = t38;

    // 0x1816bf9cb: setne dil
    rdi = t39;

    // 0x1816bf9cf: mov r11, qword ptr [rbp - 0x20]
    r11 = v4410;

    // 0x1816bf9d3: add r11d, edi
    r11 = t40;

    // 0x1816bf9d9: sub r14d, r11d
    r14 = t41;

    // 0x1816bf9dc: add r14d, ebx
    r14 = t42;

    // 0x1816bf9df: mov r15d, r14d
    r15 = t42;

    // 0x1816bf9e2: shl r14, 0x1e
    r14 = t43;

    // 0x1816bf9e6: or rax, r14
    rax = t44;

    // 0x1816bf9e9: neg r11d
    r11 = t45;

    // 0x1816bf9f2: and r11d, r14d
    r11 = t46;

    // 0x1816bf9f5: and r15d, r14d
    r15 = t47;

    // 0x1816bf9ff: seta r14b
    r14 = t48;

    // 0x1816bfa03: add r9d, ebx
    r9 = t49;

    // 0x1816bfa0d: sete r9b
    r9 = t50;

    // 0x1816bfa11: and bl, r9b
    rbx = t51;

    // 0x1816bfa14: or bl, r14b
    rbx = t52;

    // 0x1816bfa1a: setne r9b
    r9 = t53;

    // 0x1816bfa1e: sete r11b
    r11 = t54;

    // 0x1816bfa22: and dil, r11b
    rdi = t55;

    // 0x1816bfa25: or dil, r9b
    rdi = t56;

    // 0x1816bfa28: add dil, byte ptr [rbp - 0xa0]
    rdi = t57;

    // 0x1816bfa2f: sub cl, dil
    rcx = t58;

    // 0x1816bfa32: add cl, bl
    rcx = t59;

    // 0x1816bfa34: movzx ecx, cl
    rcx = t60;

    // 0x1816bfa37: shl rcx, 0x3c
    rcx = t61;

    // 0x1816bfa45: and rax, rdi
    rax = t62;

    // 0x1816bfa48: or rax, rcx
    rax = t63;

    // 0x1816bfa55: mov r11, rax
    r11 = v5929;

    // 0x1816bfa58: xor r11, r9
    r11 = t64;

    // 0x1816bfa5b: imul r11, r9
    r11 = t65;

    // 0x1816bfa5f: mov rcx, r11
    rcx = v5947;

    // 0x1816bfa62: shr rcx, 0x3c
    rcx = t66;

    // 0x1816bfa66: mov rdi, r11
    rdi = v5947;

    // 0x1816bfa69: shr rdi, 0x20
    rdi = t67;

    // 0x1816bfa6d: shr rdi, cl
    rdi = t68;

    // 0x1816bfa70: xor rdi, r11
    rdi = t69;

    // 0x1816bfa73: imul rdi, r9
    rdi = t70;

    // 0x1816bfa81: mov rbx, rax
    rbx = v5929;

    // 0x1816bfa84: xor rbx, r9
    rbx = t71;

    // 0x1816bfa87: imul rbx, r9
    rbx = t72;

    // 0x1816bfa8b: mov rcx, rbx
    rcx = v5998;

    // 0x1816bfa8e: shr rcx, 0x3c
    rcx = t73;

    // 0x1816bfa92: mov r11, rbx
    r11 = v5998;

    // 0x1816bfa95: shr r11, 0x20
    r11 = t74;

    // 0x1816bfa99: shr r11, cl
    r11 = t75;

    // 0x1816bfa9c: xor r11, rbx
    r11 = t76;

    // 0x1816bfa9f: imul r11, r9
    r11 = t77;

    // 0x1816bfaa3: xor rdi, r11
    rdi = t78;

    // 0x1816bfab2: xor r9, rdi
    r9 = t79;

    // 0x1816bfab5: setne cl
    rcx = t80;

    // 0x1816bfac9: mov rbx, rax
    rbx = v5929;

    // 0x1816bfacc: xor rbx, rdi
    rbx = t81;

    // 0x1816bfacf: imul rbx, rdi
    rbx = t82;

    // 0x1816bfad3: mov rcx, rbx
    rcx = v6085;

    // 0x1816bfad6: shr rcx, 0x3c
    rcx = t83;

    // 0x1816bfada: mov r14, rbx
    r14 = v6085;

    // 0x1816bfadd: shr r14, 0x20
    r14 = t84;

    // 0x1816bfae1: shr r14, cl
    r14 = t85;

    // 0x1816bfae4: xor r14, rbx
    r14 = t86;

    // 0x1816bfae7: imul r14, rdi
    r14 = t87;

    // 0x1816bfaeb: xor r14, r11
    r14 = t88;

    // 0x1816bfafa: xor rcx, r14
    rcx = t89;

    // 0x1816bfafd: setne dil
    rdi = t90;

    // 0x1816bfb08: or rcx, r9
    rcx = t91;

    // 0x1816bfb0b: sete bl
    rbx = t92;

    // 0x1816bfb18: mov r9, rax
    r9 = v5929;

    // 0x1816bfb22: xor r9, rdi
    r9 = t93;

    // 0x1816bfb25: imul r9, rdi
    r9 = t94;

    // 0x1816bfb29: mov rcx, r9
    rcx = v6192;

    // 0x1816bfb2c: shr rcx, 0x3c
    rcx = t95;

    // 0x1816bfb30: mov r14, r9
    r14 = v6192;

    // 0x1816bfb33: shr r14, 0x20
    r14 = t96;

    // 0x1816bfb37: shr r14, cl
    r14 = t97;

    // 0x1816bfb3a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4708;

    // 0x1816bfb41: mov r15, qword ptr [rbp - 0xd8]
    r15 = v4727;

    // 0x1816bfb4c: xor r14, r9
    r14 = t98;

    // 0x1816bfb4f: imul r14, rdi
    r14 = t99;

    // 0x1816bfb53: and bl, r13b
    rbx = t100;

    // 0x1816bfb56: xor r14, r11
    r14 = t101;

    // 0x1816bfb6b: setne r9b
    r9 = t102;

    // 0x1816bfb76: sete dil
    rdi = t103;

    // 0x1816bfb7a: mov r14, rdi
    r14 = v6291;

    // 0x1816bfb87: mov r9, rax
    r9 = v5929;

    // 0x1816bfb8a: xor r9, rdi
    r9 = t104;

    // 0x1816bfb8d: imul r9, rdi
    r9 = t105;

    // 0x1816bfb91: mov rcx, r9
    rcx = v6306;

    // 0x1816bfb94: shr rcx, 0x3c
    rcx = t106;

    // 0x1816bfb98: mov r12, r9
    r12 = v6306;

    // 0x1816bfb9b: shr r12, 0x20
    r12 = t107;

    // 0x1816bfb9f: shr r12, cl
    r12 = t108;

    // 0x1816bfba8: mov rax, r14
    rax = v6337;

    // 0x1816bfbaf: xor r12, r9
    r12 = t109;

    // 0x1816bfbb2: imul r12, rdi
    r12 = t110;

    // 0x1816bfbb6: xor r12, r11
    r12 = t111;

    // 0x1816bfbc0: add rdx, r8
    rdx = v5604;

    // 0x1816bfbc3: mov rdi, r12
    rdi = v6368;

    // 0x1816bfbc6: sub rdi, rdx
    rdi = t112;

    // 0x1816bfbd3: mov r14, qword ptr [rbp - 0x58]
    r14 = v3036;

    // 0x1816bfbd7: mov rbx, r14
    rbx = v6406;

    // 0x1816bfbda: xor rbx, r11
    rbx = t113;

    // 0x1816bfbdd: imul rbx, r11
    rbx = t114;

    // 0x1816bfbe1: mov rcx, rbx
    rcx = v6417;

    // 0x1816bfbe4: shr rcx, 0x3c
    rcx = t115;

    // 0x1816bfbe8: mov r9, rbx
    r9 = v6417;

    // 0x1816bfbeb: shr r9, 0x20
    r9 = t116;

    // 0x1816bfbef: shr r9, cl
    r9 = t117;

    // 0x1816bfbfc: add r8, rdi
    r8 = t118;

    // 0x1816bfbff: xor r9, rbx
    r9 = t119;

    // 0x1816bfc02: imul r9, r11
    r9 = t120;

    // 0x1816bfc10: mov rbx, r14
    rbx = v6406;

    // 0x1816bfc13: mov r15, r14
    r15 = v6406;

    // 0x1816bfc16: xor rbx, r11
    rbx = t121;

    // 0x1816bfc19: imul rbx, r11
    rbx = t122;

    // 0x1816bfc1d: mov rcx, rbx
    rcx = v6480;

    // 0x1816bfc20: shr rcx, 0x3c
    rcx = t123;

    // 0x1816bfc24: mov rdi, rbx
    rdi = v6480;

    // 0x1816bfc27: shr rdi, 0x20
    rdi = t124;

    // 0x1816bfc2b: shr rdi, cl
    rdi = t125;

    // 0x1816bfc2e: xor rdi, rbx
    rdi = t126;

    // 0x1816bfc31: imul rdi, r11
    rdi = t127;

    // 0x1816bfc35: xor rdi, r9
    rdi = t128;

    // 0x1816bfc42: mov rbx, r14
    rbx = v6406;

    // 0x1816bfc45: xor rbx, r11
    rbx = t129;

    // 0x1816bfc48: imul rbx, r11
    rbx = t130;

    // 0x1816bfc4c: mov rcx, rbx
    rcx = v6538;

    // 0x1816bfc4f: shr rcx, 0x3c
    rcx = t131;

    // 0x1816bfc53: mov r14, rbx
    r14 = v6538;

    // 0x1816bfc56: shr r14, 0x20
    r14 = t132;

    // 0x1816bfc5a: shr r14, cl
    r14 = t133;

    // 0x1816bfc67: xor rcx, rdi
    rcx = t134;

    // 0x1816bfc6a: xor r14, rbx
    r14 = t135;

    // 0x1816bfc6d: imul r14, r11
    r14 = t136;

    // 0x1816bfc71: xor r14, r9
    r14 = t137;

    // 0x1816bfc7e: xor rdi, r14
    rdi = t138;

    // 0x1816bfc81: or rdi, rcx
    rdi = t139;

    // 0x1816bfc8e: mov rbx, r15
    rbx = v6471;

    // 0x1816bfc91: xor rbx, r11
    rbx = t140;

    // 0x1816bfc94: imul rbx, r11
    rbx = t141;

    // 0x1816bfc98: mov rcx, rbx
    rcx = v6621;

    // 0x1816bfc9b: shr rcx, 0x3c
    rcx = t142;

    // 0x1816bfc9f: mov r14, rbx
    r14 = v6621;

    // 0x1816bfca2: shr r14, 0x20
    r14 = t143;

    // 0x1816bfca6: shr r14, cl
    r14 = t144;

    // 0x1816bfca9: xor r14, rbx
    r14 = t145;

    // 0x1816bfcac: imul r14, r11
    r14 = t146;

    // 0x1816bfcb0: xor r14, r9
    r14 = t147;

    // 0x1816bfcbd: xor rcx, r14
    rcx = t148;

    // 0x1816bfcc7: or rcx, rdi
    rcx = t149;

    // 0x1816bfcca: sete r11b
    r11 = t150;

    // 0x1816bfcce: mov rbx, r11
    rbx = v6695;

    // 0x1816bfcdb: mov r11, r15
    r11 = v6471;

    // 0x1816bfcde: xor r11, rdi
    r11 = t151;

    // 0x1816bfce1: imul r11, rdi
    r11 = t152;

    // 0x1816bfce5: mov rcx, r11
    rcx = v6710;

    // 0x1816bfce8: shr rcx, 0x3c
    rcx = t153;

    // 0x1816bfcec: mov r14, r11
    r14 = v6710;

    // 0x1816bfcef: shr r14, 0x20
    r14 = t154;

    // 0x1816bfcf3: shr r14, cl
    r14 = t155;

    // 0x1816bfcf6: mov rax, qword ptr [rbp - 0x18]
    rax = v5337;

    // 0x1816bfd08: xor r14, r11
    r14 = t156;

    // 0x1816bfd0b: imul r14, rdi
    r14 = t157;

    // 0x1816bfd0f: xor r14, r9
    r14 = t158;

    // 0x1816bfd19: add r8, rdx
    r8 = v6386;

    // 0x1816bfd1c: mov rcx, r14
    rcx = v6781;

    // 0x1816bfd1f: sub rcx, r8
    rcx = t159;

    // 0x1816bfd2c: add r10, rcx
    r10 = t160;

    // 0x1816bfd33: add r10, r8
    r10 = v6799;

    // 0x1816bfd36: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2872;

    // 0x1816bfd3c: mov r12, qword ptr [rbp - 0x50]
    r12 = v4669;

    // 0x1816bfd5a: mov rdi, r15
    rdi = v6471;

    // 0x1816bfd5d: xor rdi, rsi
    rdi = t161;

    // 0x1816bfd60: imul rdi, rsi
    rdi = t162;

    // 0x1816bfd64: mov rcx, rdi
    rcx = v6873;

    // 0x1816bfd67: shr rcx, 0x3c
    rcx = t163;

    // 0x1816bfd6b: mov r9, rdi
    r9 = v6873;

    // 0x1816bfd6e: shr r9, 0x20
    r9 = t164;

    // 0x1816bfd72: shr r9, cl
    r9 = t165;

    // 0x1816bfd8a: sub r8, rdx
    r8 = v6910;

    // 0x1816bfd8d: xor r9, rdi
    r9 = t166;

    // 0x1816bfd90: imul r9, rsi
    r9 = t167;

    // 0x1816bfd9e: mov rdi, r15
    rdi = v6471;

    // 0x1816bfda1: xor rdi, rsi
    rdi = t168;

    // 0x1816bfda4: imul rdi, rsi
    rdi = t169;

    // 0x1816bfda8: mov rcx, rdi
    rcx = v6948;

    // 0x1816bfdab: shr rcx, 0x3c
    rcx = t170;

    // 0x1816bfdaf: mov r11, rdi
    r11 = v6948;

    // 0x1816bfdb2: shr r11, 0x20
    r11 = t171;

    // 0x1816bfdb6: shr r11, cl
    r11 = t172;

    // 0x1816bfdb9: xor r11, rdi
    r11 = t173;

    // 0x1816bfdbc: imul r11, rsi
    r11 = t174;

    // 0x1816bfdc0: xor r11, r9
    r11 = t175;

    // 0x1816bfdcd: xor rsi, r11
    rsi = t176;

    // 0x1816bfdda: mov rbx, r15
    rbx = v6471;

    // 0x1816bfddd: xor rbx, r11
    rbx = t177;

    // 0x1816bfde0: imul rbx, r11
    rbx = t178;

    // 0x1816bfde4: mov rcx, rbx
    rcx = v7015;

    // 0x1816bfde7: shr rcx, 0x3c
    rcx = t179;

    // 0x1816bfdeb: mov rdi, rbx
    rdi = v7015;

    // 0x1816bfdee: shr rdi, 0x20
    rdi = t180;

    // 0x1816bfdf2: shr rdi, cl
    rdi = t181;

    // 0x1816bfdf5: xor rdi, rbx
    rdi = t182;

    // 0x1816bfdf8: imul rdi, r11
    rdi = t183;

    // 0x1816bfdfc: xor rdi, r9
    rdi = t184;

    // 0x1816bfe09: mov rbx, r15
    rbx = v6471;

    // 0x1816bfe0c: mov rax, r15
    rax = v6471;

    // 0x1816bfe0f: xor rbx, r11
    rbx = t185;

    // 0x1816bfe12: imul rbx, r11
    rbx = t186;

    // 0x1816bfe16: mov rcx, rbx
    rcx = v7075;

    // 0x1816bfe19: shr rcx, 0x3c
    rcx = t187;

    // 0x1816bfe1d: mov r14, rbx
    r14 = v7075;

    // 0x1816bfe20: shr r14, 0x20
    r14 = t188;

    // 0x1816bfe24: shr r14, cl
    r14 = t189;

    // 0x1816bfe31: xor rcx, rdi
    rcx = t190;

    // 0x1816bfe34: or rcx, rsi
    rcx = t191;

    // 0x1816bfe37: xor r14, rbx
    r14 = t192;

    // 0x1816bfe3a: imul r14, r11
    r14 = t193;

    // 0x1816bfe3e: xor r14, r9
    r14 = t194;

    // 0x1816bfe4b: xor rsi, r14
    rsi = t195;

    // 0x1816bfe72: or rsi, rcx
    rsi = t196;

    // 0x1816bfe75: sete bl
    rbx = t197;

    // 0x1816bfe82: mov r11, rax
    r11 = v7066;

    // 0x1816bfe85: xor r11, rdi
    r11 = t198;

    // 0x1816bfe88: imul r11, rdi
    r11 = t199;

    // 0x1816bfe8c: mov rcx, r11
    rcx = v7223;

    // 0x1816bfe8f: shr rcx, 0x3c
    rcx = t200;

    // 0x1816bfe93: mov r14, r11
    r14 = v7223;

    // 0x1816bfe96: shr r14, 0x20
    r14 = t201;

    // 0x1816bfe9a: shr r14, cl
    r14 = t202;

    // 0x1816bfea4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5554;

    // 0x1816bfeab: mov rax, qword ptr [rbp - 0x28]
    rax = v5589;

    // 0x1816bfeba: xor r14, r11
    r14 = t203;

    // 0x1816bfebd: imul r14, rdi
    r14 = t204;

    // 0x1816bfec1: xor r14, r9
    r14 = t205;

    // 0x1816bfec8: mov rcx, r14
    rcx = v7290;

    // 0x1816bfecb: sub rcx, r10
    rcx = t206;

    // 0x1816bfece: sub rcx, rdx
    rcx = v7310;

    // 0x1816bfed1: sub rcx, r8
    rcx = v7318;

    // 0x1816bfede: add rdi, rcx
    rdi = t207;

    // 0x1816bfee8: add r10, rdx
    r10 = v7344;

    // 0x1816bfeeb: add r10, r8
    r10 = v7352;

    // 0x1816bfeee: mov rsi, rbx
    rsi = v7210;

    // 0x1816bff05: add r10, rdi
    r10 = v7383;

    // 0x1816bff0c: mov r14, qword ptr [rbp - 0x80]
    r14 = v6337;

    // 0x1816bff10: mov rdi, r14
    rdi = v7410;

    // 0x1816bff13: mov r12, qword ptr [rbp - 0x88]
    r12 = v6752;

    // 0x1816bff1a: or rdi, r12
    rdi = v7414;

    // 0x1816bff24: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2844;

    // 0x1816bff3d: add rdx, r8
    rdx = v7434;

    // 0x1816bff4a: imul r10, r8
    r10 = t208;

    // 0x1816bff5c: add r10, r8
    r10 = v7456;

    // 0x1816bff5f: mov rdi, r10
    rdi = v7466;

    // 0x1816bff6a: add rdx, rdi
    rdx = v7446;

    // 0x1816bff6d: sub r8, rdi
    r8 = v7462;

    // 0x1816bff70: sub r10, rdi
    r10 = v7466;

    // 0x1816bff77: add rdx, r8
    rdx = v7491;

    // 0x1816bff7a: sub r10, r8
    r10 = v7507;

    // 0x1816bff81: add r10, rdx
    r10 = v7519;

    // 0x1816bff8b: mov r11, qword ptr [rbp - 0x198]
    r11 = v4282;

    // 0x1816bff92: or r11, qword ptr [rbp - 0xc0]
    r11 = v4069;

    // 0x1816bffa3: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v2857;

    // 0x1816bffaa: imul rdx, rbx
    rdx = t209;

    // 0x1816bffae: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3062;

    // 0x1816bffb5: sub rbx, r8
    rbx = t210;

    // 0x1816bffb8: mov rdi, r12
    rdi = v7414;

    // 0x1816bffbb: or rdi, r13
    rdi = v6902;

    // 0x1816bffc5: mov r13, qword ptr [rbp - 0x70]
    r13 = v5627;

    // 0x1816bffc9: or rdi, r13
    rdi = v7605;

    // 0x1816bffcc: mov r9, r15
    r9 = v7190;

    // 0x1816bffcf: or r9, rsi
    r9 = v7370;

    // 0x1816bffd2: or r9, rdi
    r9 = v7607;

    // 0x1816bffd5: or rdi, r14
    rdi = v7410;

    // 0x1816bffd8: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v4178;

    // 0x1816bffdf: or rdi, r10
    rdi = v7637;

    // 0x1816bffe2: or rdi, r11
    rdi = v7560;

    // 0x1816bffed: sub rdx, r8
    rdx = t211;

    // 0x1816bfff0: add r8, rdi
    r8 = v7575;

    // 0x1816bfff3: sub rdx, rdi
    rdx = v7668;

    // 0x1816bfff6: sub rbx, rdi
    rbx = v7577;

    // 0x1816c0001: add r8, rdx
    r8 = v7676;

    // 0x1816c0004: sub rbx, rdx
    rbx = v7692;

    // 0x1816c000b: mov r12, rsi
    r12 = v7370;

    // 0x1816c0012: add rbx, r8
    rbx = v7715;

    // 0x1816c001c: or r9, r14
    r9 = v7410;

    // 0x1816c001f: or r9, r10
    r9 = v7637;

    // 0x1816c0022: or r9, r11
    r9 = v7560;

    // 0x1816c0025: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2997;

    // 0x1816c002c: mov rax, qword ptr [rbp - 0x170]
    rax = v7266;

    // 0x1816c0033: sub rdx, rax
    rdx = v7788;

    // 0x1816c003a: add r9, rax
    r9 = v7790;

    // 0x1816c0044: mov rax, qword ptr [rbp - 0x38]
    rax = v4363;

    // 0x1816c0048: lea edx, [rax + 1]
    rdx = t212;

    // 0x1816c0050: and edx, ebx
    rdx = t213;

    // 0x1816c0058: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4410;

    // 0x1816c005c: adc edi, 0
    rdi = t214;

    // 0x1816c005f: mov esi, edi
    rsi = t214;

    // 0x1816c0061: shl rdi, 0x1e
    rdi = t215;

    // 0x1816c0065: or rdx, rdi
    rdx = t216;

    // 0x1816c0068: and esi, ebx
    rsi = t217;

    // 0x1816c0070: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4510;

    // 0x1816c0077: adc sil, 0
    rsi = t218;

    // 0x1816c0085: and rdx, rdi
    rdx = t219;

    // 0x1816c0088: movzx esi, sil
    rsi = t220;

    // 0x1816c008c: shl rsi, 0x3c
    rsi = t221;

    // 0x1816c0090: or rdx, rsi
    rdx = t222;

    // 0x1816c009d: imul rsi, rdx
    rsi = t223;

    // 0x1816c00a1: mov r9, qword ptr [rbp - 0x98]
    r9 = v3645;

    // 0x1816c00a8: sub rsi, r9
    rsi = v7928;

    // 0x1816c00af: add r9, rsi
    r9 = v7942;

    // 0x1816c00b2: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v3562;

    // 0x1816c00b9: sub r8, rsi
    r8 = v7954;

    // 0x1816c00bc: add rax, r8
    rax = v7823;

    // 0x1816c00c7: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3010;

    // 0x1816c00ce: mov rdx, rdi
    rdx = v7976;

    // 0x1816c00d1: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3114;

    // 0x1816c00d8: sub rdx, rcx
    rdx = t224;

    // 0x1816c00e3: add rdx, rcx
    rdx = v7980;

    // 0x1816c00f4: add rcx, r8
    rcx = v8004;

    // 0x1816c00f7: add r8, rdi
    r8 = v7976;

    // 0x1816c00fa: sub rcx, rax
    rcx = v8008;

    // 0x1816c00fd: mov rdx, rcx
    rdx = v8024;

    // 0x1816c0105: sub r8, rdx
    r8 = v8016;

    // 0x1816c0108: sub r8, rax
    r8 = v8038;

    // 0x1816c010b: add rax, r9
    rax = v7946;

    // 0x1816c010e: sub rcx, rdx
    rcx = v8024;

    // 0x1816c0111: add rax, rdx
    rax = v8034;

    // 0x1816c0118: sub rcx, r8
    rcx = v8062;

    // 0x1816c011b: add rax, r8
    rax = v8078;

    // 0x1816c0122: add rax, rcx
    rax = v8098;

    // 0x1816c0133: mov rax, qword ptr [rbp - 0x180]
    rax = v5929;

    // 0x1816c013a: mov rdi, rax
    rdi = v8123;

    // 0x1816c013d: xor rdi, rsi
    rdi = t225;

    // 0x1816c0140: imul rdi, rsi
    rdi = t226;

    // 0x1816c0144: mov rcx, rdi
    rcx = v8134;

    // 0x1816c0147: shr rcx, 0x3c
    rcx = t227;

    // 0x1816c014b: mov rdx, rdi
    rdx = v8134;

    // 0x1816c014e: shr rdx, 0x20
    rdx = t228;

    // 0x1816c0152: shr rdx, cl
    rdx = t229;

    // 0x1816c0155: xor rdx, rdi
    rdx = t230;

    // 0x1816c0158: imul rdx, rsi
    rdx = t231;

    // 0x1816c0166: xor rax, rsi
    rax = t232;

    // 0x1816c0169: imul rax, rsi
    rax = t233;

    // 0x1816c016d: mov rcx, rax
    rcx = v8183;

    // 0x1816c0170: shr rcx, 0x3c
    rcx = t234;

    // 0x1816c0174: mov r9, rax
    r9 = v8183;

    // 0x1816c0177: shr r9, 0x20
    r9 = t235;

    // 0x1816c017b: shr r9, cl
    r9 = t236;

    // 0x1816c017e: xor r9, rax
    r9 = t237;

    // 0x1816c0181: imul r9, rsi
    r9 = t238;

    // 0x1816c0185: mov rax, r9
    rax = v8219;

    // 0x1816c0188: xor rax, rdx
    rax = t239;

    // 0x1816c018b: xor r9d, edx
    r9 = t240;

    // 0x1816c0198: xor rcx, rax
    rcx = t241;

    // 0x1816c01a5: add rsi, rcx
    rsi = t242;

    // 0x1816c01ad: and edx, esi
    rdx = t243;

    // 0x1816c01b5: and r15d, esi
    r15 = t244;

    // 0x1816c01b8: mov edi, r15d
    rdi = t244;

    // 0x1816c01bb: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4774;

    // 0x1816c01ce: mov r10d, r15d
    r10 = t244;

    // 0x1816c01df: shr edx, 0xf
    rdx = t245;

    // 0x1816c01e8: mov edi, edx
    rdi = t245;

    // 0x1816c01fe: mov ebx, eax
    rbx = t246;

    // 0x1816c0200: mov r14d, eax
    r14 = t247;

    // 0x1816c0203: xor bl, 0x6d
    rbx = t248;

    // 0x1816c0206: add bl, 0x4d
    rbx = t249;

    // 0x1816c0209: mov eax, ebx
    rax = t250;

    // 0x1816c020b: and al, 0x1f
    rax = t251;

    // 0x1816c0210: xor r14b, 0x13
    r14 = t252;

    // 0x1816c0214: add r14b, 0x59
    r14 = t253;

    // 0x1816c0218: xor r9d, 0x9d8c42df
    r9 = t254;

    // 0x1816c021f: lea r8d, [r9 + 0x7533a2cb]
    r8 = t255;

    // 0x1816c0226: mov eax, r8d
    rax = t255;

    // 0x1816c0229: shr eax, 0x16
    rax = t256;

    // 0x1816c0232: shr r8d, 0xb
    r8 = t257;

    // 0x1816c0247: lea eax, [r9 + r13]
    rax = t254;

    // 0x1816c024b: add eax, 0x7533a2cb
    rax = t258;

    // 0x1816c0269: and eax, r13d
    rax = t259;

    // 0x1816c0278: seta cl
    rcx = t260;

    // 0x1816c027b: add r8d, ecx
    r8 = t261;

    // 0x1816c027e: add r9d, r8d
    r9 = t261;

    // 0x1816c0281: and r13d, r9d
    r13 = t262;

    // 0x1816c028b: seta r11b
    r11 = t263;

    // 0x1816c0298: sete dl
    rdx = t264;

    // 0x1816c029b: and edx, ecx
    rdx = t265;

    // 0x1816c029d: or edx, r11d
    rdx = t266;

    // 0x1816c02a0: shr rsi, 0x1e
    rsi = t267;

    // 0x1816c02b6: mov eax, dword ptr [rbp - 0xe8]
    rax = t245;

    // 0x1816c02f8: add eax, dword ptr [rbp - 0x100]
    rax = t256;

    // 0x1816c0301: add eax, edi
    rax = t256;

    // 0x1816c0303: add eax, edx
    rax = t268;

    // 0x1816c0305: mov esi, eax
    rsi = t268;

    // 0x1816c0307: shr esi, 6
    rsi = t269;

    // 0x1816c030a: and esi, 0xf
    rsi = t270;

    // 0x1816c030d: add sil, bl
    rsi = t271;

    // 0x1816c0310: mov ecx, esi
    rcx = t272;

    // 0x1816c0312: lea edx, [rsi + r14]
    rdx = t273;

    // 0x1816c0316: or sil, r14b
    rsi = t274;

    // 0x1816c0319: mov edi, edx
    rdi = t273;

    // 0x1816c031b: sub dl, sil
    rdx = t275;

    // 0x1816c031e: and cl, 0x1f
    rcx = t276;

    // 0x1816c0321: and dil, 0x1f
    rdi = t277;

    // 0x1816c0325: shr r14b, 5
    r14 = t278;

    // 0x1816c0329: shr bl, 5
    rbx = t279;

    // 0x1816c032f: adc bl, 0
    rbx = t280;

    // 0x1816c0332: mov esi, ebx
    rsi = t281;

    // 0x1816c0334: or sil, r14b
    rsi = t282;

    // 0x1816c033a: adc bl, r14b
    rbx = t283;

    // 0x1816c033d: and dl, 0x1f
    rdx = t284;

    // 0x1816c0343: sbb bl, sil
    rbx = t285;

    // 0x1816c0346: shl bl, 5
    rbx = t286;

    // 0x1816c0349: or bl, dl
    rbx = t287;

    // 0x1816c034b: shl r9d, 0xb
    r9 = t288;

    // 0x1816c034f: add r9d, dword ptr [rbp - 0xa0]
    r9 = t289;

    // 0x1816c035b: and r9d, edx
    r9 = t290;

    // 0x1816c035e: shl eax, 0x16
    rax = t291;

    // 0x1816c0361: or r9d, eax
    r9 = t292;

    // 0x1816c036b: mov rax, qword ptr [rbp - 0x190]
    rax = v6148;

    // 0x1816c0372: or rax, qword ptr [rbp - 0xb8]
    rax = t293;

    // 0x1816c0379: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v2900;

    // 0x1816c0380: or rsi, qword ptr [rbp - 0xc0]
    rsi = v8993;

    // 0x1816c0387: mov edx, r9d
    rdx = t292;

    // 0x1816c038a: mov ecx, ebx
    rcx = t294;

    // 0x1816c038c: shr edx, cl
    rdx = t295;

    // 0x1816c038e: or rsi, qword ptr [rbp - 0x188]
    rsi = t296;

    // 0x1816c0395: or rsi, rax
    rsi = t297;

    // 0x1816c03a2: imul rax, rdx
    rax = t298;

    // 0x1816c03b0: imul rcx, rdx
    rcx = t299;

    // 0x1816c03be: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3023;

    // 0x1816c03c9: add rdi, rcx
    rdi = v9037;

    // 0x1816c03cc: add rdx, rcx
    rdx = v9037;

    // 0x1816c03cf: mov rcx, rsi
    rcx = v9022;

    // 0x1816c03d2: imul rcx, rdi
    rcx = t300;

    // 0x1816c03d6: add rax, rcx
    rax = t301;

    // 0x1816c03d9: sub rdx, rcx
    rdx = t302;

    // 0x1816c03dc: sub rdi, rcx
    rdi = t303;

    // 0x1816c03df: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7190;

    // 0x1816c03e7: add rax, rdx
    rax = v9071;

    // 0x1816c03ea: sub rdi, rdx
    rdi = v9087;

    // 0x1816c03ed: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7370;

    // 0x1816c03f5: add rdi, rax
    rdi = v9101;

    // 0x1816c040d: or rax, rcx
    rax = v9155;

    // 0x1816c0410: mov rdi, rcx
    rdi = v9117;

    // 0x1816c041d: imul rcx, rax
    rcx = v9171;

    // 0x1816c042e: imul rax, qword ptr [rbp - 0x58]
    rax = v3036;

    // 0x1816c0441: mov rcx, qword ptr [rbp - 0x1e0]
    rcx = v3049;

    // 0x1816c0448: imul rax, rcx
    rax = t304;

    // 0x1816c044c: sub rcx, qword ptr [rbp - 0x1c8]
    rcx = t305;

    // 0x1816c045d: add rcx, rdx
    rcx = t306;

    // 0x1816c0460: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3204;

    // 0x1816c046e: add rdx, rax
    rdx = t307;

    // 0x1816c0471: mov rax, qword ptr [rbp - 0x30]
    rax = v7646;

    // 0x1816c0479: sub rdx, rax
    rdx = v9238;

    // 0x1816c047c: sub rcx, rax
    rcx = v9220;

    // 0x1816c047f: add rax, qword ptr [rbp - 0x1d0]
    rax = v3256;

    // 0x1816c048a: sub rcx, rdx
    rcx = v9260;

    // 0x1816c048d: add rax, rdx
    rax = v9268;

    // 0x1816c0494: add rax, rcx
    rax = v9288;

    // 0x1816c049b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2872;

    // 0x1816c0512: mov r8, qword ptr [rbp - 0x140]
    r8 = v3944;

    // 0x1816c0519: mov rdx, r8
    rdx = v9468;

    // 0x1816c051c: xor rdx, rax
    rdx = v9466;

    // 0x1816c0523: mov rcx, rdx
    rcx = v9479;

    // 0x1816c052a: mov rdi, rdx
    rdi = v9479;

    // 0x1816c0540: mov rdi, r8
    rdi = v9468;

    // 0x1816c0543: xor rdi, r12
    rdi = v9515;

    // 0x1816c054a: mov rcx, rdi
    rcx = v9526;

    // 0x1816c054d: mov r8, rdi
    r8 = v9526;

    // 0x1816c0670: mov r13, qword ptr [rbp - 0x148]
    r13 = v2673;

    // 0x1816c0677: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7391;

    // 0x1816c067f: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7539;

    // 0x1816c068a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7748;

    // 0x1816c0695: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7804;

    // 0x1816c06a0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8102;

    // 0x1816c06ab: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9123;

    // 0x1816c06b9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9187;

    // 0x1816c06c4: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9300;

    // 0x1816c06fd: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t308;

    // 0x1816c0705: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3075;

    // 0x1816c070c: mov rcx, rsi
    rcx = v10122;

    // 0x1816c070f: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3101;

    // 0x1816c0721: add rcx, rdi
    rcx = v10126;

    // 0x1816c0738: add r12, r10
    r12 = v9462;

    // 0x1816c073b: mov r8, qword ptr [rbp - 0x110]
    r8 = v4299;

    // 0x1816c0746: sub r10, r12
    r10 = v9462;

    // 0x1816c0749: add rax, r10
    rax = v10112;

    // 0x1816c074c: mov r15, qword ptr [rbp - 0x70]
    r15 = v5627;

    // 0x1816c0754: sub r10, rax
    r10 = v10177;

    // 0x1816c0757: add rdx, r10
    rdx = v10118;

    // 0x1816c075a: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v4744;

    // 0x1816c0761: add rcx, r10
    rcx = v10199;

    // 0x1816c0764: add rdi, r10
    rdi = v10150;

    // 0x1816c0767: add r10, rsi
    r10 = v10122;

    // 0x1816c076a: add r12, qword ptr [rbp - 0x58]
    r12 = v9445;

    // 0x1816c076e: add r12, rax
    r12 = v10195;

    // 0x1816c0771: mov r11, qword ptr [rbp - 0x80]
    r11 = v6337;

    // 0x1816c0779: mov rax, rcx
    rax = v10217;

    // 0x1816c077c: sub rax, rdx
    rax = v10263;

    // 0x1816c077f: sub rdi, rdx
    rdi = v10225;

    // 0x1816c0782: sub r10, rdx
    r10 = v10233;

    // 0x1816c0785: add r12, rdx
    r12 = v10259;

    // 0x1816c0788: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6752;

    // 0x1816c0793: sub rdi, rax
    rdi = v10273;

    // 0x1816c0796: sub r10, rax
    r10 = v10281;

    // 0x1816c0799: add r12, rax
    r12 = v10299;

    // 0x1816c079c: mov rax, rdi
    rax = v10303;

    // 0x1816c079f: mov r14, qword ptr [rbp - 0x78]
    r14 = v6902;

    // 0x1816c07a7: sub r10, rax
    r10 = v10311;

    // 0x1816c07aa: sub rdi, rax
    rdi = v10303;

    // 0x1816c07ad: add r12, rax
    r12 = v10331;

    // 0x1816c07b5: sub rdi, r10
    rdi = v10343;

    // 0x1816c07b8: add r12, r10
    r12 = v10359;

    // 0x1816c07c0: add r12, rdi
    r12 = v10379;

    // 0x1816c07d4: mov r9, qword ptr [rbp - 0x118]
    r9 = v2831;

    // 0x1816c07e2: mov rax, qword ptr [rbp - 0xe0]
    rax = v6368;

    // 0x1816c07e9: sub rax, rdi
    rax = v10418;

    // 0x1816c07f6: add rdx, rax
    rdx = t309;

    // 0x1816c07f9: mov r12, rdx
    r12 = v10430;

    // 0x1816c0806: imul rdx, r8
    rdx = v10440;

    // 0x1816c0823: mov r8, r11
    r8 = v10257;

    // 0x1816c082e: sub rdx, rsi
    rdx = v10442;

    // 0x1816c0846: mov rax, qword ptr [rbp - 0x158]
    rax = v3088;

    // 0x1816c085f: add r11, rax
    r11 = v10512;

    // 0x1816c087e: add rax, r15
    rax = v10540;

    // 0x1816c0881: mov r8, rbx
    r8 = v10297;

    // 0x1816c0888: add r11, rax
    r11 = v10554;

    // 0x1816c088b: sub r15, rax
    r15 = v10540;

    // 0x1816c088e: add r12, rdi
    r12 = v10414;

    // 0x1816c0891: mov rax, qword ptr [rbp - 0xd8]
    rax = v6781;

    // 0x1816c0898: sub rax, r12
    rax = v10582;

    // 0x1816c08a5: add rbx, rax
    rbx = t310;

    // 0x1816c08ac: sub rdx, rcx
    rdx = v10479;

    // 0x1816c08c4: add r12, r9
    r12 = v10404;

    // 0x1816c08c7: add r12, rbx
    r12 = v10639;

    // 0x1816c08d4: mov r13, rax
    r13 = v10655;

    // 0x1816c08da: mov r10, r14
    r10 = v10329;

    // 0x1816c08f2: sub rdx, rcx
    rdx = v10606;

    // 0x1816c090a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7190;

    // 0x1816c090e: or r10, rcx
    r10 = v10720;

    // 0x1816c0911: mov r9, qword ptr [rbp - 0x18]
    r9 = v7370;

    // 0x1816c0915: or r10, r9
    r10 = v10729;

    // 0x1816c091c: add r15, r11
    r15 = v10558;

    // 0x1816c091f: mov r8, qword ptr [rbp - 0x148]
    r8 = v2673;

    // 0x1816c092d: add r12, r13
    r12 = v10647;

    // 0x1816c0941: add r12, r10
    r12 = v10763;

    // 0x1816c0947: mov r11, qword ptr [rbp - 0x118]
    r11 = v2831;

    // 0x1816c094e: add rdi, r11
    rdi = v10801;

    // 0x1816c0951: add rdi, qword ptr [rbp - 0x60]
    rdi = v10803;

    // 0x1816c0955: add rdi, rbx
    rdi = v10811;

    // 0x1816c0958: add rdi, r13
    rdi = v10819;

    // 0x1816c095b: add rdi, r10
    rdi = v10827;

    // 0x1816c096f: add r10, rax
    r10 = v10845;

    // 0x1816c0983: sub rax, r14
    rax = v10876;

    // 0x1816c098a: mov rbx, rcx
    rbx = v10720;

    // 0x1816c098d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7290;

    // 0x1816c0991: add rcx, r11
    rcx = t311;

    // 0x1816c0994: sub rcx, r14
    rcx = v10894;

    // 0x1816c0997: sub rcx, rax
    rcx = v10902;

    // 0x1816c099a: mov r10, rcx
    r10 = v10910;

    // 0x1816c09a7: add rcx, r10
    rcx = t312;

    // 0x1816c09aa: add rax, r14
    rax = v10683;

    // 0x1816c09b7: add r10, rax
    r10 = v10938;

    // 0x1816c09be: mov r12, r9
    r12 = v10729;

    // 0x1816c09c1: add r10, rcx
    r10 = v10940;

    // 0x1816c09e3: add rcx, rax
    rcx = v10979;

    // 0x1816c0a08: add rax, rcx
    rax = v11002;

    // 0x1816c0a12: mov rdi, r8
    rdi = v10750;

    // 0x1816c0a1f: imul rax, qword ptr [rbp - 0x110]
    rax = v11037;

    // 0x1816c0a2e: mov r8, qword ptr [rbp - 0x38]
    r8 = v10705;

    // 0x1816c0a32: sub rdx, r8
    rdx = v10687;

    // 0x1816c0a46: sub rdx, rcx
    rdx = v11053;

    // 0x1816c0a5a: add rsi, rax
    rsi = v11043;

    // 0x1816c0a5d: add rsi, qword ptr [rbp - 0x40]
    rsi = v11097;

    // 0x1816c0a61: add rsi, qword ptr [rbp - 0x10]
    rsi = v11105;

    // 0x1816c0a65: add rsi, r8
    rsi = v11113;

    // 0x1816c0a68: add rsi, rcx
    rsi = v11121;

    // 0x1816c0a6b: add rsi, rdx
    rsi = v11129;

    // 0x1816c0a7f: mov r12, rdi
    r12 = v11035;

    // 0x1816c0a89: pop rbp
    rbp = v2057;

    // 0x1803cf0c6: mov rsp, r12
    rsp = v11163;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9980;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9993;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10006;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10019;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v10032;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10045;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10058;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v10383;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10742;

    // 0x18000e5ca: mov r13, r9
    r13 = v11219;

    // 0x18000e5cd: mov rsi, r8
    rsi = v11197;

    // 0x18000e5d0: mov r14, rdx
    r14 = v11207;

    // 0x18000e5d3: mov rdi, rcx
    rdi = v11205;

    // 0x18000e5e0: mov rdx, rcx
    rdx = v11205;

    // 0x18000e5e7: mov r12, rdx
    r12 = v11385;

    // 0x18000e5ee: mov rcx, rdx
    rcx = v11385;

    // 0x18000e5f8: xor r12, rdx
    r12 = v11407;

    // 0x18000e5ff: xor r12, rdi
    r12 = v11421;

    // 0x18000e60e: sub r14, rax
    r14 = v11377;

    // 0x18000e611: sub rbx, rax
    rbx = v11434;

    // 0x18000e62c: xor rcx, rdx
    rcx = v11469;

    // 0x18000e62f: add rbx, rcx
    rbx = v11471;

    // 0x18000e636: sub rdx, rax
    rdx = v11486;

    // 0x18000e639: mov r15, rdx
    r15 = v11488;

    // 0x18000e657: xor rcx, rax
    rcx = v11511;

    // 0x18000e65a: mov rax, rcx
    rax = v11513;

    // 0x18000e65d: xor rax, r15
    rax = v11520;

    // 0x18000e660: add r15, rdx
    r15 = v11488;

    // 0x18000e666: cmovbe r15, rbx
    r15 = v11478;

    // 0x18000e66d: cmova r15, rcx
    r15 = v11545;

    // 0x18000e689: xor rcx, rdi
    rcx = v11563;

    // 0x18000e68c: xor rcx, rax
    rcx = v11565;

    // 0x18000e699: imul rax, r12
    rax = 0x0;

    // 0x18000e6a4: sub r8, rax
    r8 = v11585;

    // 0x18000e6a7: mov rdx, r15
    rdx = v11555;

    // 0x18000e6aa: call r8
    rsp = 0x7fff001fef68;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t313;
    *(uint8_t*)0x7fff001fee4e = t314;
    *(uint8_t*)0x7fff001fee4d = t315;
    *(uint8_t*)0x7fff001fee4c = t316;
    *(uint8_t*)0x7fff001fee4b = t317;
    *(uint8_t*)0x7fff001fee4a = t318;
    *(uint8_t*)0x7fff001fee49 = t319;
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
    *(uint8_t*)0x7fff001fee7f = t320;
    *(uint8_t*)0x7fff001fee7e = t321;
    *(uint8_t*)0x7fff001fee7d = t322;
    *(uint8_t*)0x7fff001fee7c = t323;
    *(uint8_t*)0x7fff001fee7b = t324;
    *(uint8_t*)0x7fff001fee7a = t325;
    *(uint8_t*)0x7fff001fee79 = t326;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t327;
    *(uint8_t*)0x7fff001fee26 = t328;
    *(uint8_t*)0x7fff001fee25 = t329;
    *(uint8_t*)0x7fff001fee24 = t330;
    *(uint8_t*)0x7fff001fee23 = t331;
    *(uint8_t*)0x7fff001fee22 = t332;
    *(uint8_t*)0x7fff001fee21 = t333;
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
    *(uint8_t*)0x7fff001feebf = t334;
    *(uint8_t*)0x7fff001feebe = t335;
    *(uint8_t*)0x7fff001feebd = t336;
    *(uint8_t*)0x7fff001feebc = t337;
    *(uint8_t*)0x7fff001feebb = t338;
    *(uint8_t*)0x7fff001feeba = t339;
    *(uint8_t*)0x7fff001feeb9 = t340;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t341;
    *(uint8_t*)0x7fff001feec6 = t342;
    *(uint8_t*)0x7fff001feec5 = t343;
    *(uint8_t*)0x7fff001feec4 = t344;
    *(uint8_t*)0x7fff001feec3 = t345;
    *(uint8_t*)0x7fff001feec2 = t346;
    *(uint8_t*)0x7fff001feec1 = t347;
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
    *(uint8_t*)0x7fff001feee7 = t348;
    *(uint8_t*)0x7fff001feee6 = t349;
    *(uint8_t*)0x7fff001feee5 = t350;
    *(uint8_t*)0x7fff001feee4 = t351;
    *(uint8_t*)0x7fff001feee3 = t352;
    *(uint8_t*)0x7fff001feee2 = t353;
    *(uint8_t*)0x7fff001feee1 = t354;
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
    *(uint8_t*)0x7fff001feeff = t355;
    *(uint8_t*)0x7fff001feefe = t356;
    *(uint8_t*)0x7fff001feefd = t357;
    *(uint8_t*)0x7fff001feefc = t358;
    *(uint8_t*)0x7fff001feefb = t359;
    *(uint8_t*)0x7fff001feefa = t360;
    *(uint8_t*)0x7fff001feef9 = t361;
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
    *(uint8_t*)0x7fff001fef0f = t362;
    *(uint8_t*)0x7fff001fef0e = t363;
    *(uint8_t*)0x7fff001fef0d = t364;
    *(uint8_t*)0x7fff001fef0c = t365;
    *(uint8_t*)0x7fff001fef0b = t366;
    *(uint8_t*)0x7fff001fef0a = t367;
    *(uint8_t*)0x7fff001fef09 = t368;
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
    *(uint8_t*)0x7fff001fef37 = t369;
    *(uint8_t*)0x7fff001fef36 = t370;
    *(uint8_t*)0x7fff001fef35 = t371;
    *(uint8_t*)0x7fff001fef34 = t372;
    *(uint8_t*)0x7fff001fef33 = t373;
    *(uint8_t*)0x7fff001fef32 = t374;
    *(uint8_t*)0x7fff001fef31 = t375;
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
    *(uint8_t*)0x7fff001fef67 = t376;
    *(uint8_t*)0x7fff001fef66 = t377;
    *(uint8_t*)0x7fff001fef65 = t378;
    *(uint8_t*)0x7fff001fef64 = t379;
    *(uint8_t*)0x7fff001fef63 = t380;
    *(uint8_t*)0x7fff001fef62 = t381;
    *(uint8_t*)0x7fff001fef61 = t382;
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
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t383;
    *(uint8_t*)0x7fff001fef7e = t384;
    *(uint8_t*)0x7fff001fef7d = t385;
    *(uint8_t*)0x7fff001fef7c = t386;
    *(uint8_t*)0x7fff001fef7b = t387;
    *(uint8_t*)0x7fff001fef7a = t388;
    *(uint8_t*)0x7fff001fef79 = t389;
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
    *(uint8_t*)0x7fff001fefbf = t390;
    *(uint8_t*)0x7fff001fefbe = t391;
    *(uint8_t*)0x7fff001fefbd = t392;
    *(uint8_t*)0x7fff001fefbc = t393;
    *(uint8_t*)0x7fff001fefbb = t394;
    *(uint8_t*)0x7fff001fefba = t395;
    *(uint8_t*)0x7fff001fefb9 = t396;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803ce76f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810cd125: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810cd133: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1810cd145: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1810cd157: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1810cd16c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1816bf10e: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1816bf11d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xa4;
    *(uint8_t*)0x7fff001fed1e = 0x9b;
    *(uint8_t*)0x7fff001fed1d = 0x53;
    *(uint8_t*)0x7fff001fed1c = 0xef;
    *(uint8_t*)0x7fff001fed1b = 0x7b;
    *(uint8_t*)0x7fff001fed1a = 0xf1;
    *(uint8_t*)0x7fff001fed19 = 0xad;
    *(uint64_t*)0x7fff001fed18 = v2831;

    // 0x1816bf129: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t397;
    *(uint8_t*)0x7fff001fed66 = t398;
    *(uint8_t*)0x7fff001fed65 = t399;
    *(uint8_t*)0x7fff001fed64 = t400;
    *(uint8_t*)0x7fff001fed63 = t401;
    *(uint8_t*)0x7fff001fed62 = t402;
    *(uint8_t*)0x7fff001fed61 = t403;
    *(uint64_t*)0x7fff001fed60 = v2844;

    // 0x1816bf135: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t404;
    *(uint8_t*)0x7fff001fed46 = t405;
    *(uint8_t*)0x7fff001fed45 = t406;
    *(uint8_t*)0x7fff001fed44 = t407;
    *(uint8_t*)0x7fff001fed43 = t408;
    *(uint8_t*)0x7fff001fed42 = t409;
    *(uint8_t*)0x7fff001fed41 = t410;
    *(uint64_t*)0x7fff001fed40 = v2857;

    // 0x1816bf165: cmp r8, rax
    *(bytes<0>*)<sym> = 0xec3190af7287a389;

    // 0x1816bf16c: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v2900;

    // 0x1816bf17f: cmp r8, rax
    *(bytes<0>*)<sym> = 0xec3190af7287a38a;

    // 0x1816bf1ab: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint8_t*)0x7fff001fec43 = 0x7f;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xb6;
    *(uint64_t*)0x7fff001fec40 = v2964;

    // 0x1816bf1c1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t411;
    *(uint8_t*)0x7fff001fed3e = t412;
    *(uint8_t*)0x7fff001fed3d = t413;
    *(uint8_t*)0x7fff001fed3c = t414;
    *(uint8_t*)0x7fff001fed3b = t415;
    *(uint8_t*)0x7fff001fed3a = t416;
    *(uint8_t*)0x7fff001fed39 = t417;
    *(uint64_t*)0x7fff001fed38 = v2997;

    // 0x1816bf1d0: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t418;
    *(uint8_t*)0x7fff001fed6e = t419;
    *(uint8_t*)0x7fff001fed6d = t420;
    *(uint8_t*)0x7fff001fed6c = t421;
    *(uint8_t*)0x7fff001fed6b = t422;
    *(uint8_t*)0x7fff001fed6a = t423;
    *(uint8_t*)0x7fff001fed69 = t424;
    *(uint64_t*)0x7fff001fed68 = v3010;

    // 0x1816bf1df: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3023;

    // 0x1816bf1ee: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t425;
    *(uint8_t*)0x7fff001fedde = t426;
    *(uint8_t*)0x7fff001feddd = t427;
    *(uint8_t*)0x7fff001feddc = t428;
    *(uint8_t*)0x7fff001feddb = t429;
    *(uint8_t*)0x7fff001fedda = t430;
    *(uint8_t*)0x7fff001fedd9 = t431;
    *(uint64_t*)0x7fff001fedd8 = v3036;

    // 0x1816bf1fa: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = t432;
    *(uint8_t*)0x7fff001fec56 = t433;
    *(uint8_t*)0x7fff001fec55 = t434;
    *(uint8_t*)0x7fff001fec54 = t435;
    *(uint8_t*)0x7fff001fec53 = t436;
    *(uint8_t*)0x7fff001fec52 = t437;
    *(uint8_t*)0x7fff001fec51 = t438;
    *(uint64_t*)0x7fff001fec50 = v3049;

    // 0x1816bf209: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t439;
    *(uint8_t*)0x7fff001fed4e = t440;
    *(uint8_t*)0x7fff001fed4d = t441;
    *(uint8_t*)0x7fff001fed4c = t442;
    *(uint8_t*)0x7fff001fed4b = t443;
    *(uint8_t*)0x7fff001fed4a = t444;
    *(uint8_t*)0x7fff001fed49 = t445;
    *(uint64_t*)0x7fff001fed48 = v3062;

    // 0x1816bf218: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3075;

    // 0x1816bf227: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3088;

    // 0x1816bf236: mov qword ptr [rbp - 0x1e8], rdx
    *(uint8_t*)0x7fff001fec4f = 0xa5;
    *(uint8_t*)0x7fff001fec4e = 0x6d;
    *(uint8_t*)0x7fff001fec4d = 0x5d;
    *(uint8_t*)0x7fff001fec4c = 0x3;
    *(uint8_t*)0x7fff001fec4b = 0x3b;
    *(uint8_t*)0x7fff001fec4a = 0xd6;
    *(uint8_t*)0x7fff001fec49 = 0x7a;
    *(uint64_t*)0x7fff001fec48 = v3101;

    // 0x1816bf245: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x60;
    *(uint8_t*)0x7fff001fed36 = 0xe4;
    *(uint8_t*)0x7fff001fed35 = 0xa;
    *(uint8_t*)0x7fff001fed34 = 0x9c;
    *(uint64_t*)0x7fff001fed30 = v3114;

    // 0x1816bf2b5: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xff;
    *(uint8_t*)0x7fff001fec5d = 0xff;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint64_t*)0x7fff001fec58 = v3204;

    // 0x1816bf2bf: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0xb0;
    *(uint8_t*)0x7fff001fec6e = 0x76;
    *(uint8_t*)0x7fff001fec6d = 0x5;
    *(uint8_t*)0x7fff001fec6c = 0x6a;
    *(uint8_t*)0x7fff001fec6b = 0x35;
    *(uint8_t*)0x7fff001fec6a = 0x33;
    *(uint8_t*)0x7fff001fec69 = 0xda;
    *(uint64_t*)0x7fff001fec68 = v3223;

    // 0x1816bf2dd: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xf0;
    *(uint64_t*)0x7fff001fec60 = v3256;

    // 0x1816bf2eb: mov dword ptr [rbp - 0x12c], edx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint32_t*)0x7fff001fed04 = 0x0;

    // 0x1816bf2f4: mov dword ptr [rbp - 0x28], edx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x1816bf2f7: mov byte ptr [rcx + r9], dl
    *(uint8_t*)0x7fff001ff02c = 0x0;

    // 0x1816bf308: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2872;

    // 0x1816bf322: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2932;

    // 0x1816bf32a: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v2870;

    // 0x1816bf344: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3405;

    // 0x1816bf35e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3435;

    // 0x1816bf376: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3468;

    // 0x1816bf39a: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1816bf3a2: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1816bf3b3: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x1816bf3bf: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3562;

    // 0x1816bf3da: mov dword ptr [rbp - 0x80], edx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1816bf3fb: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3647;

    // 0x1816bf401: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1816bf412: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf41b: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf43d: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3645;

    // 0x1816bf448: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3783;

    // 0x1816bf450: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf463: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf46d: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf511: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4069;

    // 0x1816bf525: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3944;

    // 0x1816bf54e: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4031;

    // 0x1816bf567: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4178;

    // 0x1816bf5b1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf5b7: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v4282;

    // 0x1816bf5c8: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4299;

    // 0x1816bf5dc: mov esi, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1816bf5de: and esi, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x1816bf5ee: mov eax, edx
    *(bytes<0>*)<sym> = t448;

    // 0x1816bf5f0: and eax, ebx
    *(bytes<0>*)<sym> = t449;

    // 0x1816bf5f2: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = t450;
    *(uint8_t*)0x7fff001fed12 = t451;
    *(uint8_t*)0x7fff001fed11 = t452;
    *(uint8_t*)0x7fff001fed10 = t453;
    *(uint32_t*)0x7fff001fed10 = v4345;

    // 0x1816bf5f8: lea eax, [rcx + rdx]
    *(bytes<0>*)<sym> = t454;

    // 0x1816bf5fe: and eax, ebx
    *(bytes<0>*)<sym> = t455;

    // 0x1816bf60a: mov edx, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x1816bf60d: and edx, ebx
    *(bytes<0>*)<sym> = t457;

    // 0x1816bf615: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t458;
    *(uint8_t*)0x7fff001fedfe = t459;
    *(uint8_t*)0x7fff001fedfd = t460;
    *(uint8_t*)0x7fff001fedfc = t461;
    *(uint8_t*)0x7fff001fedfb = t462;
    *(uint8_t*)0x7fff001fedfa = t463;
    *(uint8_t*)0x7fff001fedf9 = t464;
    *(uint64_t*)0x7fff001fedf8 = v4363;

    // 0x1816bf61d: mov ecx, edi
    *(bytes<0>*)<sym> = t465;

    // 0x1816bf61f: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t466;
    *(uint8_t*)0x7fff001fee16 = t467;
    *(uint8_t*)0x7fff001fee15 = t468;
    *(uint8_t*)0x7fff001fee14 = t469;
    *(uint8_t*)0x7fff001fee13 = t470;
    *(uint8_t*)0x7fff001fee12 = t471;
    *(uint8_t*)0x7fff001fee11 = t472;
    *(uint64_t*)0x7fff001fee10 = v4410;

    // 0x1816bf623: and ecx, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x1816bf625: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = t474;
    *(uint8_t*)0x7fff001fed16 = t475;
    *(uint8_t*)0x7fff001fed15 = t476;
    *(uint8_t*)0x7fff001fed14 = t477;
    *(uint32_t*)0x7fff001fed14 = v4431;

    // 0x1816bf62d: cmp esi, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1816bf632: lea esi, [rcx + rdi]
    *(bytes<0>*)<sym> = t479;

    // 0x1816bf635: add r10d, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1816bf642: and r11d, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x1816bf653: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t482;
    *(uint8_t*)0x7fff001fed96 = t483;
    *(uint8_t*)0x7fff001fed95 = t484;
    *(uint8_t*)0x7fff001fed94 = t485;
    *(uint8_t*)0x7fff001fed93 = t486;
    *(uint8_t*)0x7fff001fed92 = t487;
    *(uint8_t*)0x7fff001fed91 = t488;
    *(uint64_t*)0x7fff001fed90 = v4510;

    // 0x1816bf65d: cmp edx, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x1816bf663: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t490;

    // 0x1816bf675: movzx ecx, cl
    *(bytes<0>*)<sym> = t491;
    *(bytes<0>*)<sym> = t492;

    // 0x1816bf68c: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x1816bf6ac: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5467ea69d50dce27;

    // 0x1816bf6af: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1816bf6bf: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x5467ea69d50dce28;

    // 0x1816bf6c5: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4669;

    // 0x1816bf6dc: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v4708;

    // 0x1816bf6e7: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v4727;

    // 0x1816bf713: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4744;

    // 0x1816bf727: mov dword ptr [rbp - 0xb0], r15d
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1816bf73b: mov dword ptr [rbp - 0x108], eax
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1816bf77b: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf795: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf79d: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf7aa: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4774;

    // 0x1816bf7d2: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint32_t*)0x7fff001fed0c = 0x0;

    // 0x1816bf7eb: cmp dword ptr [rbp - 0x108], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf7fa: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf825: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x5f;
    *(uint8_t*)0x7fff001fed2a = 0xd;
    *(uint8_t*)0x7fff001fed29 = 0x54;
    *(uint64_t*)0x7fff001fed28 = v5206;

    // 0x1816bf891: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5337;

    // 0x1816bf8a8: cmp r10d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1816bf8bc: cmp edi, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816bf94b: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v5554;

    // 0x1816bf963: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5589;

    // 0x1816bf981: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5627;

    // 0x1816bf9a3: mov r11d, edi
    *(bytes<0>*)<sym> = t493;

    // 0x1816bf9a6: neg r11d
    *(bytes<0>*)<sym> = t494;

    // 0x1816bf9ae: and r11d, ebx
    *(bytes<0>*)<sym> = t495;

    // 0x1816bf9b3: sub eax, edi
    *(bytes<0>*)<sym> = t496;

    // 0x1816bf9b5: and eax, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x1816bf9c0: cmp r11d, eax
    *(bytes<0>*)<sym> = t498;

    // 0x1816bf9c8: test r11d, r11d
    *(bytes<0>*)<sym> = v5668;

    // 0x1816bf9d3: add r11d, edi
    *(bytes<0>*)<sym> = t499;

    // 0x1816bf9d9: sub r14d, r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1816bf9dc: add r14d, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x1816bf9e9: neg r11d
    *(bytes<0>*)<sym> = t500;

    // 0x1816bf9f2: and r11d, r14d
    *(bytes<0>*)<sym> = t502;

    // 0x1816bf9f5: and r15d, r14d
    *(bytes<0>*)<sym> = t503;

    // 0x1816bf9fc: cmp r11d, r15d
    *(bytes<0>*)<sym> = t504;

    // 0x1816bfa03: add r9d, ebx
    *(bytes<0>*)<sym> = t505;

    // 0x1816bfa06: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t506;

    // 0x1816bfa17: test r11d, r11d
    *(bytes<0>*)<sym> = v5795;

    // 0x1816bfa34: movzx ecx, cl
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x1816bfab8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6061;

    // 0x1816bfb01: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6148;

    // 0x1816bfb1b: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t509;
    *(uint8_t*)0x7fff001fecb6 = t510;
    *(uint8_t*)0x7fff001fecb5 = t511;
    *(uint8_t*)0x7fff001fecb4 = t512;
    *(uint8_t*)0x7fff001fecb3 = t513;
    *(uint8_t*)0x7fff001fecb2 = t514;
    *(uint8_t*)0x7fff001fecb1 = t515;
    *(uint64_t*)0x7fff001fecb0 = v5929;

    // 0x1816bfb68: cmp r14, rcx
    *(bytes<0>*)<sym> = t516;

    // 0x1816bfb6f: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v6278;

    // 0x1816bfbab: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6337;

    // 0x1816bfbb9: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t517;
    *(uint8_t*)0x7fff001fed56 = t518;
    *(uint8_t*)0x7fff001fed55 = t519;
    *(uint8_t*)0x7fff001fed54 = t520;
    *(uint8_t*)0x7fff001fed53 = t521;
    *(uint8_t*)0x7fff001fed52 = t522;
    *(uint8_t*)0x7fff001fed51 = t523;
    *(uint64_t*)0x7fff001fed50 = v6368;

    // 0x1816bfcfa: mov qword ptr [rax + rsi], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5440;

    // 0x1816bfd01: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6752;

    // 0x1816bfd12: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t524;
    *(uint8_t*)0x7fff001fed5e = t525;
    *(uint8_t*)0x7fff001fed5d = t526;
    *(uint8_t*)0x7fff001fed5c = t527;
    *(uint8_t*)0x7fff001fed5b = t528;
    *(uint8_t*)0x7fff001fed5a = t529;
    *(uint8_t*)0x7fff001fed59 = t530;
    *(uint64_t*)0x7fff001fed58 = v6781;

    // 0x1816bfe54: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = 0x1;
    *(uint8_t*)0x7fff001fee2e = 0xe8;
    *(uint8_t*)0x7fff001fee2d = 0x49;
    *(uint32_t*)0x7fff001fee2c = 0x1e84900;

    // 0x1816bfe5e: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7165;

    // 0x1816bfeb3: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7266;

    // 0x1816bfec4: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t531;
    *(uint8_t*)0x7fff001fedee = t532;
    *(uint8_t*)0x7fff001feded = t533;
    *(uint8_t*)0x7fff001fedec = t534;
    *(uint8_t*)0x7fff001fedeb = t535;
    *(uint8_t*)0x7fff001fedea = t536;
    *(uint8_t*)0x7fff001fede9 = t537;
    *(uint64_t*)0x7fff001fede8 = v7290;

    // 0x1816bff08: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xbd;
    *(uint8_t*)0x7fff001fee0e = 0xa9;
    *(uint8_t*)0x7fff001fee0d = 0x81;
    *(uint8_t*)0x7fff001fee0c = 0x64;
    *(uint8_t*)0x7fff001fee0b = 0x6e;
    *(uint8_t*)0x7fff001fee0a = 0x38;
    *(uint8_t*)0x7fff001fee09 = 0xb3;
    *(uint64_t*)0x7fff001fee08 = v7391;

    // 0x1816bff1d: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7416;

    // 0x1816bff62: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6902;

    // 0x1816bff84: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t538;
    *(uint8_t*)0x7fff001fed66 = t539;
    *(uint8_t*)0x7fff001fed65 = t540;
    *(uint8_t*)0x7fff001fed64 = t541;
    *(uint8_t*)0x7fff001fed63 = t542;
    *(uint8_t*)0x7fff001fed62 = t543;
    *(uint8_t*)0x7fff001fed61 = t544;
    *(uint64_t*)0x7fff001fed60 = v7539;

    // 0x1816bffbe: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7587;

    // 0x1816bffe5: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v7646;

    // 0x1816bfffd: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7190;

    // 0x1816c000e: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7370;

    // 0x1816c0015: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t545;
    *(uint8_t*)0x7fff001fed46 = t546;
    *(uint8_t*)0x7fff001fed45 = t547;
    *(uint8_t*)0x7fff001fed44 = t548;
    *(uint8_t*)0x7fff001fed43 = t549;
    *(uint8_t*)0x7fff001fed42 = t550;
    *(uint8_t*)0x7fff001fed41 = t551;
    *(uint64_t*)0x7fff001fed40 = v7748;

    // 0x1816c003d: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7804;

    // 0x1816c0048: lea edx, [rax + 1]
    *(bytes<0>*)<sym> = t552;

    // 0x1816c0050: and edx, ebx
    *(bytes<0>*)<sym> = t553;

    // 0x1816c0052: cmp edx, dword ptr [rbp - 0x120]
    *(bytes<0>*)<sym> = t554;

    // 0x1816c005c: adc edi, 0
    *(bytes<0>*)<sym> = t555;

    // 0x1816c0068: and esi, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x1816c006a: cmp esi, dword ptr [rbp - 0x11c]
    *(bytes<0>*)<sym> = t557;

    // 0x1816c0088: movzx esi, sil
    *(bytes<0>*)<sym> = t558;
    *(bytes<0>*)<sym> = t559;

    // 0x1816c0125: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8102;

    // 0x1816c018b: xor r9d, edx
    *(bytes<0>*)<sym> = t560;

    // 0x1816c01ad: and edx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x1816c01b5: and r15d, esi
    *(bytes<0>*)<sym> = t562;

    // 0x1816c01c8: mov dword ptr [rbp - 0x98], edi
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1816c01df: shr edx, 0xf
    *(bytes<0>*)<sym> = t563;

    // 0x1816c01e2: mov dword ptr [rbp - 0xe8], edx
    *(uint8_t*)0x7fff001fed4b = t564;
    *(uint8_t*)0x7fff001fed4a = t565;
    *(uint8_t*)0x7fff001fed49 = t566;
    *(uint32_t*)0x7fff001fed48 = v8311;

    // 0x1816c01fe: mov ebx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x1816c0200: mov r14d, eax
    *(bytes<0>*)<sym> = t567;

    // 0x1816c0209: mov eax, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x1816c0218: xor r9d, 0x9d8c42df
    *(bytes<0>*)<sym> = t569;

    // 0x1816c021f: lea r8d, [r9 + 0x7533a2cb]
    *(bytes<0>*)<sym> = t570;

    // 0x1816c0229: shr eax, 0x16
    *(bytes<0>*)<sym> = t571;

    // 0x1816c022c: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = t572;
    *(uint8_t*)0x7fff001fed32 = t573;
    *(uint8_t*)0x7fff001fed31 = t574;
    *(uint32_t*)0x7fff001fed30 = v8422;

    // 0x1816c0232: shr r8d, 0xb
    *(bytes<0>*)<sym> = t575;

    // 0x1816c0241: mov dword ptr [rbp - 0xc8], eax
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1816c024b: add eax, 0x7533a2cb
    *(bytes<0>*)<sym> = t576;

    // 0x1816c0269: and eax, r13d
    *(bytes<0>*)<sym> = t577;

    // 0x1816c026c: mov dword ptr [rbp - 0xa0], eax
    *(uint8_t*)0x7fff001fed93 = t578;
    *(uint8_t*)0x7fff001fed92 = t579;
    *(uint8_t*)0x7fff001fed91 = t580;
    *(uint32_t*)0x7fff001fed90 = v8508;

    // 0x1816c0274: cmp r11w, ax
    *(bytes<0>*)<sym> = t581;

    // 0x1816c027b: add r8d, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x1816c0281: and r13d, r9d
    *(bytes<0>*)<sym> = t583;

    // 0x1816c0287: cmp dx, r13w
    *(bytes<0>*)<sym> = t584;

    // 0x1816c0291: test r8d, 0x7ff
    *(bytes<0>*)<sym> = t585;

    // 0x1816c029b: and edx, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x1816c029d: or edx, r11d
    *(bytes<0>*)<sym> = t587;

    // 0x1816c02df: cmp dword ptr [rbp - 0x98], r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c02ef: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c0303: add eax, edx
    *(bytes<0>*)<sym> = t588;

    // 0x1816c0307: shr esi, 6
    *(bytes<0>*)<sym> = t589;

    // 0x1816c030a: and esi, 0xf
    *(bytes<0>*)<sym> = t590;

    // 0x1816c0310: mov ecx, esi
    *(bytes<0>*)<sym> = t591;

    // 0x1816c0312: lea edx, [rsi + r14]
    *(bytes<0>*)<sym> = t592;

    // 0x1816c032c: cmp cl, byte ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t593;

    // 0x1816c0332: mov esi, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x1816c0337: cmp dil, cl
    *(bytes<0>*)<sym> = t595;

    // 0x1816c0340: cmp dil, dl
    *(bytes<0>*)<sym> = t596;

    // 0x1816c034b: shl r9d, 0xb
    *(bytes<0>*)<sym> = t597;

    // 0x1816c034f: add r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t598;

    // 0x1816c035b: and r9d, edx
    *(bytes<0>*)<sym> = t599;

    // 0x1816c035e: shl eax, 0x16
    *(bytes<0>*)<sym> = t600;

    // 0x1816c0361: or r9d, eax
    *(bytes<0>*)<sym> = t601;

    // 0x1816c0364: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t602;
    *(uint8_t*)0x7fff001fed86 = t603;
    *(uint8_t*)0x7fff001fed85 = t604;
    *(uint8_t*)0x7fff001fed84 = t605;
    *(uint8_t*)0x7fff001fed83 = t606;
    *(uint8_t*)0x7fff001fed82 = t607;
    *(uint8_t*)0x7fff001fed81 = t608;
    *(uint64_t*)0x7fff001fed80 = v8966;

    // 0x1816c038a: mov ecx, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x1816c038c: shr edx, cl
    *(bytes<0>*)<sym> = t610;

    // 0x1816c03f8: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t611;
    *(uint8_t*)0x7fff001fed8e = t612;
    *(uint8_t*)0x7fff001fed8d = t613;
    *(uint8_t*)0x7fff001fed8c = t614;
    *(uint8_t*)0x7fff001fed8b = t615;
    *(uint8_t*)0x7fff001fed8a = t616;
    *(uint8_t*)0x7fff001fed89 = t617;
    *(uint64_t*)0x7fff001fed88 = v9123;

    // 0x1816c0433: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t618;
    *(uint8_t*)0x7fff001fee16 = t619;
    *(uint8_t*)0x7fff001fee15 = t620;
    *(uint8_t*)0x7fff001fee14 = t621;
    *(uint8_t*)0x7fff001fee13 = t622;
    *(uint8_t*)0x7fff001fee12 = t623;
    *(uint8_t*)0x7fff001fee11 = t624;
    *(uint64_t*)0x7fff001fee10 = v9187;

    // 0x1816c0497: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v9300;

    // 0x1816c04b9: cmp dword ptr [rbp - 0x128], 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1816c04d3: cmp edx, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c04f6: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9445;

    // 0x1816c05b1: mov dword ptr [rbp - 0x60], r9d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1816c05d7: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = 0x3;

    // 0x1816c05ee: mov dword ptr [rbp - 0x40], r9d
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1816c05f2: cmp r9d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c05ff: mov dword ptr [rbp - 0x10], r9d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1816c0646: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c066d: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816c067b: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = 0xbd;
    *(uint8_t*)0x7fff001fee46 = 0xa9;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0x64;
    *(uint8_t*)0x7fff001fee43 = 0x6e;
    *(uint8_t*)0x7fff001fee42 = 0x38;
    *(uint8_t*)0x7fff001fee41 = 0xb3;
    *(uint64_t*)0x7fff001fee40 = v9967;

    // 0x1816c0686: mov qword ptr [r13 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t625;
    *(uint8_t*)0x7fff001fee4e = t626;
    *(uint8_t*)0x7fff001fee4d = t627;
    *(uint8_t*)0x7fff001fee4c = t628;
    *(uint8_t*)0x7fff001fee4b = t629;
    *(uint8_t*)0x7fff001fee4a = t630;
    *(uint8_t*)0x7fff001fee49 = t631;
    *(uint64_t*)0x7fff001fee48 = v9980;

    // 0x1816c0691: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t632;
    *(uint8_t*)0x7fff001fee7e = t633;
    *(uint8_t*)0x7fff001fee7d = t634;
    *(uint8_t*)0x7fff001fee7c = t635;
    *(uint8_t*)0x7fff001fee7b = t636;
    *(uint8_t*)0x7fff001fee7a = t637;
    *(uint8_t*)0x7fff001fee79 = t638;
    *(uint64_t*)0x7fff001fee78 = v9993;

    // 0x1816c069c: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v10006;

    // 0x1816c06a4: mov qword ptr [r13 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v10019;

    // 0x1816c06b2: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t639;
    *(uint8_t*)0x7fff001feece = t640;
    *(uint8_t*)0x7fff001feecd = t641;
    *(uint8_t*)0x7fff001feecc = t642;
    *(uint8_t*)0x7fff001feecb = t643;
    *(uint8_t*)0x7fff001feeca = t644;
    *(uint8_t*)0x7fff001feec9 = t645;
    *(uint64_t*)0x7fff001feec8 = v10032;

    // 0x1816c06bd: mov qword ptr [r13 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t646;
    *(uint8_t*)0x7fff001feefe = t647;
    *(uint8_t*)0x7fff001feefd = t648;
    *(uint8_t*)0x7fff001feefc = t649;
    *(uint8_t*)0x7fff001feefb = t650;
    *(uint8_t*)0x7fff001feefa = t651;
    *(uint8_t*)0x7fff001feef9 = t652;
    *(uint64_t*)0x7fff001feef8 = v10045;

    // 0x1816c06c8: mov qword ptr [r13 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x7f;
    *(uint8_t*)0x7fff001fef0c = 0xff;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x1f;
    *(uint8_t*)0x7fff001fef09 = 0xf0;
    *(uint64_t*)0x7fff001fef08 = v10058;

    // 0x1816c07c3: mov qword ptr [r13 + 0x170], r12
    *(uint64_t*)0x7fff001fefb0 = v10383;

    // 0x1816c082a: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10464;

    // 0x1816c0842: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10497;

    // 0x1816c08c0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10624;

    // 0x1816c0906: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10705;

    // 0x1816c0926: mov qword ptr [r8 + 0x190], r15
    *(uint64_t*)0x7fff001fefd0 = v10742;

    // 0x1816c0972: mov qword ptr [r8 + 0x198], r10
    *(uint64_t*)0x7fff001fefd8 = v10857;

    // 0x1816c09c4: mov qword ptr [r8 + 0x1a0], r10
    *(uint64_t*)0x7fff001fefe0 = v10954;

    // 0x1816c09e6: mov qword ptr [r8 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10981;

    // 0x1816c0a0b: mov qword ptr [r8 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v11016;

    // 0x1803cf0c9: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1803cf0ce;

    // 0x1803cf0d6: call 0x18000e5ba
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x1803cf0db;

    // 0x18000e5ba: push r15
    *(uint8_t*)0x7fff001feff7 = t653;
    *(uint8_t*)0x7fff001feff6 = t654;
    *(uint8_t*)0x7fff001feff5 = t655;
    *(uint8_t*)0x7fff001feff4 = t656;
    *(uint8_t*)0x7fff001feff3 = t657;
    *(uint8_t*)0x7fff001feff2 = t658;
    *(uint8_t*)0x7fff001feff1 = t659;
    *(uint64_t*)0x7fff001feff0 = v11213;

    // 0x18000e5bc: push r14
    *(uint8_t*)0x7fff001fefef = t660;
    *(uint8_t*)0x7fff001fefee = t661;
    *(uint8_t*)0x7fff001fefed = t662;
    *(uint8_t*)0x7fff001fefec = t663;
    *(uint8_t*)0x7fff001fefeb = t664;
    *(uint8_t*)0x7fff001fefea = t665;
    *(uint8_t*)0x7fff001fefe9 = t666;
    *(uint64_t*)0x7fff001fefe8 = v11217;

    // 0x18000e5be: push r13
    *(uint8_t*)0x7fff001fefe7 = t667;
    *(uint8_t*)0x7fff001fefe6 = t668;
    *(uint8_t*)0x7fff001fefe5 = t669;
    *(uint8_t*)0x7fff001fefe4 = t670;
    *(uint8_t*)0x7fff001fefe3 = t671;
    *(uint8_t*)0x7fff001fefe2 = t672;
    *(uint8_t*)0x7fff001fefe1 = t673;
    *(uint64_t*)0x7fff001fefe0 = v11237;

    // 0x18000e5c0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11227;

    // 0x18000e5c2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t674;
    *(uint8_t*)0x7fff001fefd6 = t675;
    *(uint8_t*)0x7fff001fefd5 = t676;
    *(uint8_t*)0x7fff001fefd4 = t677;
    *(uint8_t*)0x7fff001fefd3 = t678;
    *(uint8_t*)0x7fff001fefd2 = t679;
    *(uint8_t*)0x7fff001fefd1 = t680;
    *(uint64_t*)0x7fff001fefd0 = v11233;

    // 0x18000e5c3: push rdi
    *(uint8_t*)0x7fff001fefcf = t681;
    *(uint8_t*)0x7fff001fefce = t682;
    *(uint8_t*)0x7fff001fefcd = t683;
    *(uint8_t*)0x7fff001fefcc = t684;
    *(uint8_t*)0x7fff001fefcb = t685;
    *(uint8_t*)0x7fff001fefca = t686;
    *(uint8_t*)0x7fff001fefc9 = t687;
    *(uint64_t*)0x7fff001fefc8 = v11191;

    // 0x18000e5c4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t688;
    *(uint8_t*)0x7fff001fefc6 = t689;
    *(uint8_t*)0x7fff001fefc5 = t690;
    *(uint8_t*)0x7fff001fefc4 = t691;
    *(uint8_t*)0x7fff001fefc3 = t692;
    *(uint8_t*)0x7fff001fefc2 = t693;
    *(uint8_t*)0x7fff001fefc1 = t694;
    *(uint64_t*)0x7fff001fefc0 = v11247;

    // 0x18000e5c5: push rbx
    *(uint8_t*)0x7fff001fefbf = t695;
    *(uint8_t*)0x7fff001fefbe = t696;
    *(uint8_t*)0x7fff001fefbd = t697;
    *(uint8_t*)0x7fff001fefbc = t698;
    *(uint8_t*)0x7fff001fefbb = t699;
    *(uint8_t*)0x7fff001fefba = t700;
    *(uint8_t*)0x7fff001fefb9 = t701;
    *(uint64_t*)0x7fff001fefb8 = v11225;

    // 0x18000e609: mov qword ptr [rsp + 0x40], r14
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11377;

    // 0x18000e663: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x8028201ddef2c2d2;

    // 0x18000e66a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc698d0a1a3b57bfe;

    // 0x18000e6aa: call r8
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x80;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0xe6;
    *(uint64_t*)0x7fff001fef68 = 0x18000e6ad;

    // 0xb86b692da1ac56c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
