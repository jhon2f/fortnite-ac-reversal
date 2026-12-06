# Devirtualized pseudocode — chain driver_1404074db

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404074db` |
| seed | `0x2b09d01c6ac881e` |
| insns_emulated | `4000` |
| expected_insns | `1689` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2575a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1595 |
| raw mem_writes | 6100 |
| stmts after lifting | 3351 |
| constant-only writes before fold | 1805 |
| constant-only writes after fold  | 1805 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 1037 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2575c
```

## CSE common sub-expressions

```
    t1 = (v6435 ^ v6431)
    t2 = (v6437 * v6431)
    t3 = (v6448 >> 0x3c)
    t4 = (v6457 >> 0x20)
    t5 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
    t6 = (v6466 ^ v6444)
    t7 = (v6482 ^ v6480)
    t8 = (v6484 * v6480)
    t9 = (v6495 >> 0x3c)
   t10 = (v6504 >> 0x20)
   t11 = (v6506 >> (zext<64>(extract<7:0>(v6497)) & 0x3f))
   t12 = (v6473 * v6431)
   t13 = (v6513 ^ v6491)
   t14 = (v6524 * v6480)
   t15 = (v6520 ^ v6531)
   t16 = (v6544 ^ v6542)
   t17 = (v6548 * v6542)
   t18 = (v6559 >> 0x3c)
   t19 = (v6568 >> 0x20)
   t20 = (v6570 >> (zext<64>(extract<7:0>(v6561)) & 0x3f))
   t21 = (v6584 ^ v6535)
   t22 = (v6577 ^ v6555)
   t23 = (v6606 * v6542)
   t24 = (v6613 ^ v6531)
   t25 = (v6624 ^ v6617)
   t26 = (v6648 ^ v6646)
   t27 = (v6652 * v6646)
   t28 = (v6663 >> 0x3c)
   t29 = (v6672 >> 0x20)
   t30 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
   t31 = (v6681 ^ v6659)
   t32 = (v6688 * v6646)
   t33 = (v6695 ^ v6531)
   t34 = (v6706 ^ v6699)
   t35 = (v6817 | v6593)
   t36 = (v6819 | v6715)
   t37 = concat(0x0, ((v6831 == 1) ? 0x1 : 0x0))
   t38 = (v6650 ^ v6855)
   t39 = (v6857 * v6855)
   t40 = (v6868 >> 0x3c)
   t41 = (v6877 >> 0x20)
   t42 = (v6879 >> (zext<64>(extract<7:0>(v6870)) & 0x3f))
   t43 = (v6886 ^ v6864)
   t44 = (v6893 * v6855)
   t45 = (v6900 ^ v6531)
   t46 = (v6922 - v6780)
   t47 = (v6960 ^ v6956)
   t48 = (v6962 * v6956)
   t49 = (v6973 >> 0x3c)
   t50 = (v6982 >> 0x20)
   t51 = (v6984 >> (zext<64>(extract<7:0>(v6975)) & 0x3f))
   t52 = (v6998 + v6948)
   t53 = (v6991 ^ v6969)
   t54 = (v7008 * v6956)
   t55 = (v7021 ^ v7019)
   t56 = (v7023 * v7019)
   t57 = (v7034 >> 0x3c)
   t58 = (v7043 >> 0x20)
   t59 = (v7045 >> (zext<64>(extract<7:0>(v7036)) & 0x3f))
   t60 = (v7052 ^ v7030)
   t61 = (v7059 * v7019)
   t62 = (v7066 ^ v7015)
   t63 = (v7077 ^ v7070)
   t64 = (v7088 ^ v7086)
   t65 = (v7090 * v7086)
   t66 = (v7101 >> 0x3c)
   t67 = (v7110 >> 0x20)
   t68 = (v7112 >> (zext<64>(extract<7:0>(v7103)) & 0x3f))
   t69 = (v7119 ^ v7097)
   t70 = (v7126 * v7086)
   t71 = (v7133 ^ v7015)
   t72 = (v7144 ^ v7137)
   t73 = (v7153 | v7079)
   t74 = concat(extract<63:8>(v7079), ((v7225 == 1) ? 0x1 : 0x0))
   t75 = (v7244 ^ v7240)
   t76 = (v7246 * v7240)
   t77 = (v7257 >> 0x3c)
   t78 = (v7266 >> 0x20)
   t79 = (v7268 >> (zext<64>(extract<7:0>(v7259)) & 0x3f))
   t80 = (v7275 ^ v7253)
   t81 = (v7282 * v7240)
   t82 = concat(extract<63:8>(v7079), 0x0)
   t83 = (v7289 ^ v7015)
   t84 = (v7307 ^ v7300)
   t85 = concat(0x0, ((v7321 == 1) ? 0x1 : 0x0))
   t86 = (v7338 ^ v7336)
   t87 = (v7340 * v7336)
   t88 = (v7351 >> 0x3c)
   t89 = (v7360 >> 0x20)
   t90 = (v7362 >> (zext<64>(extract<7:0>(v7353)) & 0x3f))
   t91 = (v7369 ^ v7347)
   t92 = (v7387 * v7336)
   t93 = (v7394 ^ v7015)
   t94 = (v7398 - v7405)
   t95 = (v7459 + v7451)
   t96 = (v8030 - v8028)
   t97 = zext<?>(v8094)
   t98 = zext<?>(v8099)
   t99 = zext<?>(v8107)
  t100 = zext<?>(v8116)
  t101 = zext<?>(v8123)
  t102 = (v8132 >> 0x14)
  t103 = (v8141 >> 0x14)
  t104 = zext<?>(v8150)
  t105 = zext<?>(v8160)
  t106 = zext<?>(v8163)
  t107 = zext<?>(v8171)
  t108 = zext<?>(v8179)
  t109 = (v8187 >> 0x15)
  t110 = (v8196 >> 0x15)
  t111 = zext<?>(v8205)
  t112 = zext<?>(v8208)
  t113 = zext<?>(v8216)
  t114 = concat(0x0, (((~(v8234) & ~(v8238)) == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, (((~(v8251) & ~(v8255)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v8259)
  t117 = zext<?>(v8270)
  t118 = zext<?>(v8279)
  t119 = (v8280 << 0x15)
  t120 = (v8180 | v8290)
  t121 = (v8304 >> 0x29)
  t122 = (v8313 >> 0x29)
  t123 = zext<?>(v8322)
  t124 = zext<?>(v8345)
  t125 = zext<?>(v8353)
  t126 = (v8361 >> 0x2a)
  t127 = (v8381 >> 0x2a)
  t128 = zext<?>(v8390)
  t129 = zext<?>(v8393)
  t130 = zext<?>(v8408)
  t131 = concat(0x0, (((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v8434)
  t133 = concat(0x0, ((v8455 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v8459)
  t135 = zext<?>(v8462)
  t136 = zext<?>(v8470)
  t137 = concat(0x0, (((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0))
  t138 = zext<?>(v8502)
  t139 = zext<?>(v8511)
  t140 = concat(0x0, ((v8532 == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v8536)
  t142 = zext<?>(v8539)
  t143 = zext<?>(v8547)
  t144 = zext<?>(v8555)
  t145 = zext<?>(v8566)
  t146 = zext<?>(v8575)
  t147 = (v8576 << 0x2a)
  t148 = (v8297 & v8593)
  t149 = (v8595 | v8586)
  t150 = (v8609 >> 0x3f)
  t151 = (v8620 >> 0x3f)
  t152 = zext<?>(v8629)
  t153 = (v8637 >> 0x3e)
  t154 = (v8092 >> 0x3e)
  t155 = zext<?>(v8653)
  t156 = zext<?>(v8661)
  t157 = zext<?>(v8671)
  t158 = zext<?>(v8679)
  t159 = concat(0x1fff, (((~(v8689) & ~(v8693)) == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, (((v8455 == 1) ? 0x1 : 0x0) & (((~(v8234) & ~(v8238)) == 1) ? 0x1 : 0x0)))
  t161 = concat(0x0, ((((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & (((~(v8234) & ~(v8238)) == 1) ? 0x1 : 0x0))))
  t162 = zext<?>(v8711)
  t163 = concat(0x0, ((v8725 == 1) ? 0x1 : 0x0))
  t164 = concat(0x0, (((v8725 == 1) ? 0x1 : 0x0) & ((((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & (((~(v8234) & ~(v8238)) == 1) ? 0x1 : 0x0)))))
  t165 = concat(0x0, ((((v8725 == 1) ? 0x1 : 0x0) & ((((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & (((~(v8234) & ~(v8238)) == 1) ? 0x1 : 0x0)))) | (((~(v8689) & ~(v8693)) == 1) ? 0x1 : 0x0)))
  t166 = concat(0x0, (((((v8725 == 1) ? 0x1 : 0x0) & ((((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & (((~(v8234) & ~(v8238)) == 1) ? 0x1 : 0x0)))) | (((~(v8689) & ~(v8693)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8661)))
  t167 = concat(0x1fff, (((~(v8752) & ~(v8756)) == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, (((v8532 == 1) ? 0x1 : 0x0) & v8499))
  t169 = concat(0x0, ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499)))
  t170 = zext<?>(v8774)
  t171 = zext<?>(v8783)
  t172 = concat(extract<63:8>(v8662), ((v8797 == 1) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v8662), (((v8797 == 1) ? 0x1 : 0x0) & ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499))))
  t174 = concat(extract<63:8>(v8662), ((((v8797 == 1) ? 0x1 : 0x0) & ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499))) | (((~(v8752) & ~(v8756)) == 1) ? 0x1 : 0x0)))
  t175 = concat(extract<63:8>(v8662), (((((v8797 == 1) ? 0x1 : 0x0) & ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499))) | (((~(v8752) & ~(v8756)) == 1) ? 0x1 : 0x0)) ^ (((((v8725 == 1) ? 0x1 : 0x0) & ((((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & (((~(v8234) & ~(v8238)) == 1) ? 0x1 : 0x0)))) | (((~(v8689) & ~(v8693)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8661))))
  t176 = zext<?>(v8823)
  t177 = (v8824 << 0x3f)
  t178 = ((extract<0:0>((v8602 >> 0x3f)) == 0) ? v8602 : (v8602 & (v8602 - 0x8000000000000000)))
  t179 = (v8834 | v8826)
  t180 = (v8843 * v8836)
  t181 = (v8836 - v8618)
  t182 = (v8845 - v8849)
  t183 = zext<?>(v8981)
  t184 = zext<?>(v8989)
  t185 = zext<?>(v9039)
  t186 = (v9054 >> 0x1c)
  t187 = zext<?>(v9083)
  t188 = zext<?>(v9086)
  t189 = concat(0x0, (((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((~(v9120) & ~(v9124)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v9128)
  t192 = zext<?>(v9139)
  t193 = zext<?>(v9147)
  t194 = zext<?>(v9156)
  t195 = zext<?>(v9165)
  t196 = (v9157 << 0x1c)
  t197 = (v9056 >> 0x38)
  t198 = concat(0x0, extract<7:0>(v9196))
  t199 = concat(0x0, (((~(v9214) & ~(v9218)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v9222)
  t201 = concat(extract<63:8>(v9223), ((v9236 == 1) ? 0x1 : 0x0))
  t202 = concat(0x0, ((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0)))
  t203 = concat(0x0, (((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0)) | (((~(v9214) & ~(v9218)) == 1) ? 0x1 : 0x0)))
  t204 = concat(extract<63:8>(v9166), (((~(v9256) & ~(v9260)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v9264)
  t206 = zext<?>(v9273)
  t207 = concat(0x0, ((v9287 == 1) ? 0x1 : 0x0))
  t208 = concat(0x0, (extract<7:0>(v9196) + (((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0)) | (((~(v9214) & ~(v9218)) == 1) ? 0x1 : 0x0))))
  t209 = concat(0x0, ((((~(v9120) & ~(v9124)) == 1) ? 0x1 : 0x0) & ((v9287 == 1) ? 0x1 : 0x0)))
  t210 = concat(0x0, (((((~(v9120) & ~(v9124)) == 1) ? 0x1 : 0x0) & ((v9287 == 1) ? 0x1 : 0x0)) | (((~(v9256) & ~(v9260)) == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((((~(v9120) & ~(v9124)) == 1) ? 0x1 : 0x0) & ((v9287 == 1) ? 0x1 : 0x0)) | (((~(v9256) & ~(v9260)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9196)))
  t212 = concat(0x0, ((extract<7:0>(v9196) + (((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0)) | (((~(v9214) & ~(v9218)) == 1) ? 0x1 : 0x0))) - ((((((~(v9120) & ~(v9124)) == 1) ? 0x1 : 0x0) & ((v9287 == 1) ? 0x1 : 0x0)) | (((~(v9256) & ~(v9260)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9196))))
  t213 = (v9337 & v9180)
  t214 = zext<?>(v9347)
  t215 = (v9348 << 0x38)
  t216 = (v9339 | v9350)
  t217 = (v9364 - v9357)
  t218 = zext<?>(v9414)
  t219 = (v9435 >> 0x1e)
  t220 = zext<?>(v9464)
  t221 = zext<?>(v9467)
  t222 = concat(0x0, (((~(v9484) & ~(v9488)) == 1) ? 0x1 : 0x0))
  t223 = concat(0x0, (((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v9509)
  t225 = zext<?>(v9520)
  t226 = zext<?>(v9528)
  t227 = zext<?>(v9537)
  t228 = zext<?>(v9546)
  t229 = (v9538 << 0x1e)
  t230 = (v9577 >> 0x3c)
  t231 = concat(0x0, extract<7:0>(v9579))
  t232 = concat(0x0, (((~(v9597) & ~(v9601)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v9605)
  t234 = concat(extract<63:8>(v9606), ((v9619 == 1) ? 0x1 : 0x0))
  t235 = concat(0x0, ((((~(v9484) & ~(v9488)) == 1) ? 0x1 : 0x0) & ((v9619 == 1) ? 0x1 : 0x0)))
  t236 = concat(0x0, (((((~(v9484) & ~(v9488)) == 1) ? 0x1 : 0x0) & ((v9619 == 1) ? 0x1 : 0x0)) | (((~(v9597) & ~(v9601)) == 1) ? 0x1 : 0x0)))
  t237 = concat(0x0, (((~(v9639) & ~(v9643)) == 1) ? 0x1 : 0x0))
  t238 = zext<?>(v9647)
  t239 = zext<?>(v9656)
  t240 = concat(extract<63:8>(v9657), ((v9670 == 1) ? 0x1 : 0x0))
  t241 = concat(0x0, (extract<7:0>(v9579) + (((((~(v9484) & ~(v9488)) == 1) ? 0x1 : 0x0) & ((v9619 == 1) ? 0x1 : 0x0)) | (((~(v9597) & ~(v9601)) == 1) ? 0x1 : 0x0))))
  t242 = concat(0x0, ((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9670 == 1) ? 0x1 : 0x0)))
  t243 = concat(0x0, (((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9670 == 1) ? 0x1 : 0x0)) | (((~(v9639) & ~(v9643)) == 1) ? 0x1 : 0x0)))
  t244 = concat(0x0, ((((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9670 == 1) ? 0x1 : 0x0)) | (((~(v9639) & ~(v9643)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9579)))
  t245 = concat(0x0, ((extract<7:0>(v9579) + (((((~(v9484) & ~(v9488)) == 1) ? 0x1 : 0x0) & ((v9619 == 1) ? 0x1 : 0x0)) | (((~(v9597) & ~(v9601)) == 1) ? 0x1 : 0x0))) - ((((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9670 == 1) ? 0x1 : 0x0)) | (((~(v9639) & ~(v9643)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9579))))
  t246 = (v9561 & v9720)
  t247 = zext<?>(v9730)
  t248 = (v9731 << 0x3c)
  t249 = (v9722 - v9391)
  t250 = (v9751 + v9733)
  t251 = zext<?>(v9825)
  t252 = zext<?>(v9830)
  t253 = zext<?>(v9840)
  t254 = (v9857 >> 0x15)
  t255 = zext<?>(v9866)
  t256 = zext<?>(v9869)
  t257 = zext<?>(v9888)
  t258 = zext<?>(v9891)
  t259 = concat(0x0, (((~(v9927) & ~(v9931)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v9960)
  t261 = (v9961 << 0x15)
  t262 = zext<?>(v9987)
  t263 = zext<?>(v9995)
  t264 = (v10010 >> 0x2a)
  t265 = zext<?>(v10019)
  t266 = zext<?>(v10022)
  t267 = zext<?>(v10037)
  t268 = zext<?>(v10040)
  t269 = concat(0x0, (((~(v10114) & ~(v10118)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v10156)
  t271 = zext<?>(v10159)
  t272 = zext<?>(v10168)
  t273 = concat(0x0, ((v10189 == 1) ? 0x1 : 0x0))
  t274 = (v9978 & v10193)
  t275 = zext<?>(v10202)
  t276 = zext<?>(v10205)
  t277 = zext<?>(v10213)
  t278 = zext<?>(v10233)
  t279 = zext<?>(v10249)
  t280 = zext<?>(v10258)
  t281 = (v10250 << 0x2a)
  t282 = (v10195 | v10273)
  t283 = (v10307 >> 0x3f)
  t284 = zext<?>(v10316)
  t285 = concat(extract<63:8>(v10317), extract<7:0>(v10309))
  t286 = concat(extract<63:8>(v10326), (extract<7:0>(v10326) ^ extract<7:0>(v10309)))
  t287 = concat(extract<63:8>(v10326), 0x0)
  t288 = concat(0x0, (extract<7:0>(v10326) ^ extract<7:0>(v10309)))
  t289 = concat(extract<63:8>(v10326), (((~(v10406) & ~(v10410)) == 1) ? 0x1 : 0x0))
  t290 = concat(0x0, (((v10189 == 1) ? 0x1 : 0x0) & v9939))
  t291 = concat(0x0, ((((~(v10114) & ~(v10118)) == 1) ? 0x1 : 0x0) | (((v10189 == 1) ? 0x1 : 0x0) & v9939)))
  t292 = zext<?>(v10428)
  t293 = zext<?>(v10437)
  t294 = concat(extract<63:8>(v10438), ((v10451 == 1) ? 0x1 : 0x0))
  t295 = concat(extract<63:8>(v10438), (((v10451 == 1) ? 0x1 : 0x0) & ((((~(v10114) & ~(v10118)) == 1) ? 0x1 : 0x0) | (((v10189 == 1) ? 0x1 : 0x0) & v9939))))
  t296 = ((extract<0:0>((v10462 >> 0x3f)) == 0) ? v10462 : (v10462 & (v10462 - 0x8000000000000000)))
  t297 = (v10465 - v9391)
  t298 = concat(extract<63:8>(v10438), ((((v10451 == 1) ? 0x1 : 0x0) & ((((~(v10114) & ~(v10118)) == 1) ? 0x1 : 0x0) | (((v10189 == 1) ? 0x1 : 0x0) & v9939))) | (((~(v10406) & ~(v10410)) == 1) ? 0x1 : 0x0)))
  t299 = concat(extract<63:8>(v10438), (((((v10451 == 1) ? 0x1 : 0x0) & ((((~(v10114) & ~(v10118)) == 1) ? 0x1 : 0x0) | (((v10189 == 1) ? 0x1 : 0x0) & v9939))) | (((~(v10406) & ~(v10410)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v10326) ^ extract<7:0>(v10309))))
  t300 = zext<?>(v10490)
  t301 = (v10491 << 0x3f)
  t302 = (v10467 + v10493)
  t303 = -(v10883)
  t304 = (v10895 | v7220)
  t305 = concat(extract<63:8>(v10897), ((v10902 == 0) ? 0x1 : 0x0))
  t306 = (v10906 | v6586)
  t307 = concat(extract<63:8>(v10897), (((v10902 == 0) ? 0x1 : 0x0) | 0x1))
  t308 = (v10908 | v6626)
  t309 = concat(0x0, ((v10927 == 0) ? 0x1 : 0x0))
  t310 = concat(0x0, (((v10927 == 0) ? 0x1 : 0x0) | 0x1))
  t311 = concat(0x0, ((((v10927 == 0) ? 0x1 : 0x0) | 0x1) & 0x51))
  t312 = concat(0x0, (((((v10927 == 0) ? 0x1 : 0x0) | 0x1) & 0x51) & (((v10902 == 0) ? 0x1 : 0x0) | 0x1)))
  t313 = zext<?>(v11069)
  t314 = zext<?>(v11072)
  t315 = (v11080 * v10887)
  t316 = (v11087 + v10883)
  t317 = (v11292 + v6904)
  t318 = (v11330 + v11322)
  t319 = (v11773 * v11771)
  t320 = (v11779 >> 0x20)
  t321 = (v11788 >> 0x3c)
  t322 = (v11781 >> (zext<64>(extract<7:0>(v11790)) & 0x3f))
  t323 = (v11797 ^ v11775)
  t324 = (v11806 * v11771)
  t325 = (v11813 ^ v11767)
  t326 = (v11838 * v11817)
  t327 = -(v11840)
  t328 = (v11856 * v11817)
  t329 = (v11862 ^ v11767)
  t330 = (v11864 ^ v11858)
  t331 = (v11878 * v11817)
  t332 = (v11884 - v11880)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<63:56>(v3118)
  t418 = extract<55:48>(v3118)
  t419 = extract<47:40>(v3118)
  t420 = extract<39:32>(v3118)
  t421 = extract<31:24>(v3118)
  t422 = extract<23:16>(v3118)
  t423 = extract<15:8>(v3118)
  t424 = extract<63:56>(v3131)
  t425 = extract<55:48>(v3131)
  t426 = extract<47:40>(v3131)
  t427 = extract<39:32>(v3131)
  t428 = extract<31:24>(v3131)
  t429 = extract<23:16>(v3131)
  t430 = extract<15:8>(v3131)
  t431 = extract<63:56>(v3144)
  t432 = extract<55:48>(v3144)
  t433 = extract<47:40>(v3144)
  t434 = extract<39:32>(v3144)
  t435 = extract<31:24>(v3144)
  t436 = extract<23:16>(v3144)
  t437 = extract<15:8>(v3144)
  t438 = extract<63:56>(v3170)
  t439 = extract<55:48>(v3170)
  t440 = extract<47:40>(v3170)
  t441 = extract<39:32>(v3170)
  t442 = extract<31:24>(v3170)
  t443 = extract<23:16>(v3170)
  t444 = extract<15:8>(v3170)
  t445 = extract<63:56>(v3196)
  t446 = extract<55:48>(v3196)
  t447 = extract<47:40>(v3196)
  t448 = extract<39:32>(v3196)
  t449 = extract<31:24>(v3196)
  t450 = extract<23:16>(v3196)
  t451 = extract<15:8>(v3196)
  t452 = extract<63:56>(v3209)
  t453 = extract<55:48>(v3209)
  t454 = extract<47:40>(v3209)
  t455 = extract<39:32>(v3209)
  t456 = extract<31:24>(v3209)
  t457 = extract<23:16>(v3209)
  t458 = extract<15:8>(v3209)
  t459 = extract<63:56>(v3222)
  t460 = extract<55:48>(v3222)
  t461 = extract<47:40>(v3222)
  t462 = extract<39:32>(v3222)
  t463 = extract<31:24>(v3222)
  t464 = extract<23:16>(v3222)
  t465 = extract<15:8>(v3222)
  t466 = extract<63:56>(v5096)
  t467 = extract<55:48>(v5096)
  t468 = extract<47:40>(v5096)
  t469 = extract<39:32>(v5096)
  t470 = extract<31:24>(v5096)
  t471 = extract<23:16>(v5096)
  t472 = extract<15:8>(v5096)
  t473 = extract<63:56>(v6586)
  t474 = extract<55:48>(v6586)
  t475 = extract<47:40>(v6586)
  t476 = extract<39:32>(v6586)
  t477 = extract<31:24>(v6586)
  t478 = extract<23:16>(v6586)
  t479 = extract<15:8>(v6586)
  t480 = extract<63:56>(v6626)
  t481 = extract<55:48>(v6626)
  t482 = extract<47:40>(v6626)
  t483 = extract<39:32>(v6626)
  t484 = extract<31:24>(v6626)
  t485 = extract<23:16>(v6626)
  t486 = extract<15:8>(v6626)
  t487 = extract<63:56>(v6708)
  t488 = extract<55:48>(v6708)
  t489 = extract<47:40>(v6708)
  t490 = extract<39:32>(v6708)
  t491 = extract<31:24>(v6708)
  t492 = extract<23:16>(v6708)
  t493 = extract<15:8>(v6708)
  t494 = extract<63:56>(v6904)
  t495 = extract<55:48>(v6904)
  t496 = extract<47:40>(v6904)
  t497 = extract<39:32>(v6904)
  t498 = extract<31:24>(v6904)
  t499 = extract<23:16>(v6904)
  t500 = extract<15:8>(v6904)
  t501 = extract<63:56>(v7220)
  t502 = extract<55:48>(v7220)
  t503 = extract<47:40>(v7220)
  t504 = extract<39:32>(v7220)
  t505 = extract<31:24>(v7220)
  t506 = extract<23:16>(v7220)
  t507 = extract<15:8>(v7220)
  t508 = extract<63:56>(v7316)
  t509 = extract<55:48>(v7316)
  t510 = extract<47:40>(v7316)
  t511 = extract<39:32>(v7316)
  t512 = extract<31:24>(v7316)
  t513 = extract<23:16>(v7316)
  t514 = extract<15:8>(v7316)
  t515 = extract<31:0>(v8092)
  t516 = (v8094 & extract<31:0>(v8097))
  t517 = (v8099 + v8099)
  t518 = extract<31:0>((v8092 + v8028))
  t519 = (v8116 - v8107)
  t520 = (extract<31:0>(v8143) & extract<31:0>(v8134))
  t521 = (v8160 & 0x1fffff)
  t522 = (v8116 & 0x1fffff)
  t523 = (v8123 & 0x1fffff)
  t524 = extract<31:0>(v8198)
  t525 = (v8205 & 0x1fffff)
  t526 = (extract<31:0>(v8198) + extract<31:0>(v8189))
  t527 = (v8163 - v8171)
  t528 = (v8179 - v8171)
  t529 = (v8216 + extract<31:0>(v8240))
  t530 = (v8259 - v8150)
  t531 = (v8270 - extract<31:0>(v8257))
  t532 = (extract<31:0>(v8306) & extract<31:0>(v8315))
  t533 = extract<63:56>(v8323)
  t534 = extract<55:48>(v8323)
  t535 = extract<47:40>(v8323)
  t536 = extract<39:32>(v8323)
  t537 = extract<31:24>(v8322)
  t538 = extract<23:16>(v8322)
  t539 = extract<15:8>(v8322)
  t540 = (v8259 & 0x1fffff)
  t541 = (v8279 & 0x1fffff)
  t542 = extract<63:56>(v8363)
  t543 = extract<55:48>(v8363)
  t544 = extract<47:40>(v8363)
  t545 = extract<39:32>(v8363)
  t546 = extract<31:24>(v8363)
  t547 = extract<23:16>(v8363)
  t548 = extract<15:8>(v8363)
  t549 = extract<31:0>(v8383)
  t550 = (v8390 & 0x1fffff)
  t551 = extract<31:24>(v8393)
  t552 = extract<23:16>(v8393)
  t553 = extract<15:8>(v8393)
  t554 = (extract<31:0>(v8383) + extract<31:0>(v8363))
  t555 = (v8208 - v8345)
  t556 = (extract<31:0>(v8189) + extract<31:0>(v8240))
  t557 = (v8434 & 0x1fffff)
  t558 = extract<31:0>(v8457)
  t559 = (v8459 & extract<31:0>(v8240))
  t560 = (v8462 | extract<31:0>(v8432))
  t561 = (v8353 - v8345)
  t562 = extract<31:0>(v8257)
  t563 = (v8150 + extract<31:0>(v8257))
  t564 = -(v8502)
  t565 = (v8511 & 0x1fffff)
  t566 = extract<31:0>(v8534)
  t567 = (v8536 & extract<31:0>(v8257))
  t568 = (v8539 | extract<31:0>(v8493))
  t569 = (v8408 + v8470)
  t570 = (v8555 - v8322)
  t571 = (v8566 - v8547)
  t572 = (extract<31:0>(v8622) ^ extract<31:0>(v8611))
  t573 = (extract<31:0>(v8639) & extract<31:0>(v8646))
  t574 = (v8653 ^ v8629)
  t575 = (v8555 & 0x1fffff)
  t576 = (v8575 & 0x1fffff)
  t577 = (v8393 - v8671)
  t578 = (v8470 + extract<31:0>(v8363))
  t579 = (v8711 & 0x1fffff)
  t580 = (v8679 - v8671)
  t581 = (v8547 + v8322)
  t582 = -(v8774)
  t583 = (v8783 & 0x1fffff)
  t584 = (((((v8797 == 1) ? 0x1 : 0x0) & ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499))) | (((~(v8752) & ~(v8756)) == 1) ? 0x1 : 0x0)) ^ (((((v8725 == 1) ? 0x1 : 0x0) & ((((~(v8426) & ~(v8430)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & (((~(v8234) & ~(v8238)) == 1) ? 0x1 : 0x0)))) | (((~(v8689) & ~(v8693)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v8661)))
  t585 = zext<?>(v8822)
  t586 = extract<63:56>(v8885)
  t587 = extract<55:48>(v8885)
  t588 = extract<47:40>(v8885)
  t589 = extract<39:32>(v8885)
  t590 = extract<31:24>(v8885)
  t591 = extract<23:16>(v8885)
  t592 = extract<15:8>(v8885)
  t593 = extract<63:56>(v8956)
  t594 = extract<55:48>(v8956)
  t595 = extract<47:40>(v8956)
  t596 = extract<39:32>(v8956)
  t597 = extract<31:24>(v8956)
  t598 = extract<23:16>(v8956)
  t599 = extract<15:8>(v8956)
  t600 = extract<31:0>(v8979)
  t601 = extract<31:24>(v8979)
  t602 = extract<23:16>(v8979)
  t603 = extract<15:8>(v8979)
  t604 = (v8989 & 0xfffffff)
  t605 = extract<31:0>(v9058)
  t606 = -(v9039)
  t607 = (v9083 + extract<31:0>(v9109))
  t608 = (v9128 & 0xfffffff)
  t609 = (v9128 - v9086)
  t610 = (v9147 - extract<31:0>(v9126))
  t611 = (0xfffffff & v9156)
  t612 = -(v9139)
  t613 = (extract<31:0>(v9058) + extract<31:0>(v9109))
  t614 = (v9222 & 0xfffffff)
  t615 = (v9165 - v9139)
  t616 = (v9086 + extract<31:0>(v9126))
  t617 = -(v9264)
  t618 = (v9273 & 0xfffffff)
  t619 = ((extract<7:0>(v9196) + (((((~(v9103) & ~(v9107)) == 1) ? 0x1 : 0x0) & ((v9236 == 1) ? 0x1 : 0x0)) | (((~(v9214) & ~(v9218)) == 1) ? 0x1 : 0x0))) - ((((((~(v9120) & ~(v9124)) == 1) ? 0x1 : 0x0) & ((v9287 == 1) ? 0x1 : 0x0)) | (((~(v9256) & ~(v9260)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9196)))
  t620 = zext<?>(v9346)
  t621 = extract<63:56>(v9366)
  t622 = extract<55:48>(v9366)
  t623 = extract<47:40>(v9366)
  t624 = extract<39:32>(v9366)
  t625 = extract<31:24>(v9366)
  t626 = extract<23:16>(v9366)
  t627 = extract<15:8>(v9366)
  t628 = (v8989 & 0x3fffffff)
  t629 = extract<31:0>(v9437)
  t630 = -(v9414)
  t631 = (v9464 + extract<31:0>(v9490))
  t632 = (v9509 & 0x3fffffff)
  t633 = (v9509 - v9467)
  t634 = (v9528 - extract<31:0>(v9507))
  t635 = (0x3fffffff & v9537)
  t636 = -(v9520)
  t637 = (extract<31:0>(v9437) + extract<31:0>(v9490))
  t638 = (v9605 & 0x3fffffff)
  t639 = (v9546 - v9520)
  t640 = (v9467 + extract<31:0>(v9507))
  t641 = -(v9647)
  t642 = (v9656 & 0x3fffffff)
  t643 = ((extract<7:0>(v9579) + (((((~(v9484) & ~(v9488)) == 1) ? 0x1 : 0x0) & ((v9619 == 1) ? 0x1 : 0x0)) | (((~(v9597) & ~(v9601)) == 1) ? 0x1 : 0x0))) - ((((((~(v9501) & ~(v9505)) == 1) ? 0x1 : 0x0) & ((v9670 == 1) ? 0x1 : 0x0)) | (((~(v9639) & ~(v9643)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9579)))
  t644 = zext<?>(v9729)
  t645 = extract<63:56>(v9391)
  t646 = extract<55:48>(v9391)
  t647 = extract<47:40>(v9391)
  t648 = extract<39:32>(v9391)
  t649 = extract<31:24>(v9391)
  t650 = extract<23:16>(v9391)
  t651 = extract<15:8>(v9391)
  t652 = extract<63:56>(v9806)
  t653 = extract<55:48>(v9806)
  t654 = extract<47:40>(v9806)
  t655 = extract<39:32>(v9806)
  t656 = extract<31:24>(v9806)
  t657 = extract<23:16>(v9806)
  t658 = extract<15:8>(v9806)
  t659 = extract<31:0>(v9433)
  t660 = (v9825 & 0x1fffff)
  t661 = (v8989 & 0x1fffff)
  t662 = extract<31:0>(v9859)
  t663 = (v9866 & 0x1fffff)
  t664 = -(v9840)
  t665 = extract<31:0>(v9933)
  t666 = -(extract<31:0>(v9933))
  t667 = (v9888 & 0x1fffff)
  t668 = (v9960 & 0x1fffff)
  t669 = extract<31:0>(v10012)
  t670 = (v10019 & 0x1fffff)
  t671 = extract<31:24>(v10022)
  t672 = extract<23:16>(v10022)
  t673 = extract<15:8>(v10022)
  t674 = (v9995 - v9987)
  t675 = (v9891 + v10156)
  t676 = -(v10159)
  t677 = (v10168 & 0x1fffff)
  t678 = extract<31:0>(v10191)
  t679 = (v10202 & v10156)
  t680 = (v10205 | extract<31:0>(v10137))
  t681 = (v10037 & 0x1fffff)
  t682 = -(v10213)
  t683 = (0x1fffff & v10249)
  t684 = extract<31:24>(v10258)
  t685 = extract<23:16>(v10258)
  t686 = extract<15:8>(v10258)
  t687 = extract<63:56>(v10280)
  t688 = extract<55:48>(v10280)
  t689 = extract<47:40>(v10280)
  t690 = extract<39:32>(v10280)
  t691 = extract<31:24>(v10280)
  t692 = extract<23:16>(v10280)
  t693 = extract<15:8>(v10280)
  t694 = extract<31:0>(v10309)
  t695 = (v10258 - v10233)
  t696 = (v10213 + v10040)
  t697 = -(v10428)
  t698 = (v10437 & 0x1fffff)
  t699 = (((((v10451 == 1) ? 0x1 : 0x0) & ((((~(v10114) & ~(v10118)) == 1) ? 0x1 : 0x0) | (((v10189 == 1) ? 0x1 : 0x0) & v9939))) | (((~(v10406) & ~(v10410)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v10326) ^ extract<7:0>(v10309)))
  t700 = zext<?>(v10489)
  t701 = extract<63:56>(v10530)
  t702 = extract<55:48>(v10530)
  t703 = extract<47:40>(v10530)
  t704 = extract<39:32>(v10530)
  t705 = extract<31:24>(v10530)
  t706 = extract<23:16>(v10530)
  t707 = extract<15:8>(v10530)
  t708 = extract<63:56>(v10957)
  t709 = extract<55:48>(v10957)
  t710 = extract<47:40>(v10957)
  t711 = extract<39:32>(v10957)
  t712 = extract<31:24>(v10957)
  t713 = extract<23:16>(v10957)
  t714 = extract<15:8>(v10957)
  t715 = extract<63:56>(v10970)
  t716 = extract<55:48>(v10970)
  t717 = extract<47:40>(v10970)
  t718 = extract<39:32>(v10970)
  t719 = extract<31:24>(v10970)
  t720 = extract<23:16>(v10970)
  t721 = extract<15:8>(v10970)
  t722 = extract<63:56>(v10983)
  t723 = extract<55:48>(v10983)
  t724 = extract<47:40>(v10983)
  t725 = extract<39:32>(v10983)
  t726 = extract<31:24>(v10983)
  t727 = extract<23:16>(v10983)
  t728 = extract<15:8>(v10983)
  t729 = (((((v10927 == 0) ? 0x1 : 0x0) | 0x1) & 0x51) & (((v10902 == 0) ? 0x1 : 0x0) | 0x1))
  t730 = zext<?>(v11068)
  t731 = (v11069 & 0x1)
  t732 = extract<63:56>(v11091)
  t733 = extract<55:48>(v11091)
  t734 = extract<47:40>(v11091)
  t735 = extract<39:32>(v11091)
  t736 = extract<31:24>(v11091)
  t737 = extract<23:16>(v11091)
  t738 = extract<15:8>(v11091)
  t739 = extract<63:56>(v11645)
  t740 = extract<55:48>(v11645)
  t741 = extract<47:40>(v11645)
  t742 = extract<39:32>(v11645)
  t743 = extract<31:24>(v11645)
  t744 = extract<23:16>(v11645)
  t745 = extract<15:8>(v11645)
  t746 = extract<63:56>(v11653)
  t747 = extract<55:48>(v11653)
  t748 = extract<47:40>(v11653)
  t749 = extract<39:32>(v11653)
  t750 = extract<31:24>(v11653)
  t751 = extract<23:16>(v11653)
  t752 = extract<15:8>(v11653)
  t753 = extract<63:56>(v11685)
  t754 = extract<55:48>(v11685)
  t755 = extract<47:40>(v11685)
  t756 = extract<39:32>(v11685)
  t757 = extract<31:24>(v11685)
  t758 = extract<23:16>(v11685)
  t759 = extract<15:8>(v11685)
  t760 = extract<7:0>(v11831)
  t761 = (0x2 * extract<7:0>(v11831))
  t762 = (0x3 * extract<7:0>(v11831))
  t763 = (0x4 * extract<7:0>(v11831))
  t764 = (0x5 * extract<7:0>(v11831))
  t765 = (0x6 * extract<7:0>(v11831))
  t766 = (0x7 * extract<7:0>(v11831))
  t767 = (0x8 * extract<7:0>(v11831))
  t768 = (0x9 * extract<7:0>(v11831))
  t769 = (0xa * extract<7:0>(v11831))
  t770 = (0xb * extract<7:0>(v11831))
  t771 = (0xc * extract<7:0>(v11831))
  t772 = (0xd * extract<7:0>(v11831))
  t773 = (0xe * extract<7:0>(v11831))
  t774 = (0xf * extract<7:0>(v11831))
  t775 = (0x10 * extract<7:0>(v11831))
  t776 = (0x11 * extract<7:0>(v11831))
  t777 = (0x12 * extract<7:0>(v11831))
  t778 = (0x13 * extract<7:0>(v11831))
  t779 = (0x14 * extract<7:0>(v11831))
  t780 = (0x15 * extract<7:0>(v11831))
  t781 = (0x16 * extract<7:0>(v11831))
  t782 = (0x17 * extract<7:0>(v11831))
  t783 = (0x18 * extract<7:0>(v11831))
  t784 = (0x19 * extract<7:0>(v11831))
  t785 = (0x1a * extract<7:0>(v11831))
  t786 = (0x1b * extract<7:0>(v11831))
  t787 = (0x1c * extract<7:0>(v11831))
  t788 = (0x1d * extract<7:0>(v11831))
  t789 = (0x1e * extract<7:0>(v11831))
  t790 = (0x1f * extract<7:0>(v11831))
  t791 = (0x20 * extract<7:0>(v11831))
  t792 = (0x21 * extract<7:0>(v11831))
  t793 = (0x22 * extract<7:0>(v11831))
  t794 = (0x23 * extract<7:0>(v11831))
  t795 = (0x24 * extract<7:0>(v11831))
  t796 = (0x25 * extract<7:0>(v11831))
  t797 = (0x26 * extract<7:0>(v11831))
  t798 = (0x27 * extract<7:0>(v11831))
  t799 = (0x28 * extract<7:0>(v11831))
  t800 = (0x29 * extract<7:0>(v11831))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141185d45: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421d2755: mov rbp, rsp
    rbp = v2770;

    // 0x1421d275f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1421d2767: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1421d27ae: mov r8, r12
    r8 = v2673;

    // 0x1421d27bb: mov r12, rdx
    r12 = v2792;

    // 0x1421d27be: mov rsi, rcx
    rsi = v2867;

    // 0x1421d27f9: mov r10, rdi
    r10 = v2932;

    // 0x1421d2810: sub rsi, rdx
    rsi = v2956;

    // 0x1421d2827: add rax, rdx
    rax = v2986;

    // 0x1421d282a: add rax, rdi
    rax = v2994;

    // 0x1421d286a: mov rsi, r11
    rsi = v2794;

    // 0x1421d2878: mov rcx, qword ptr [r8]
    rcx = v2710;

    // 0x1421d2889: mov rcx, qword ptr [r8 + 8]
    rcx = v2048;

    // 0x1421d2891: mov rcx, qword ptr [r8 + 0x30]
    rcx = v2050;

    // 0x1421d2899: mov rcx, qword ptr [r8 + 0x88]
    rcx = v2058;

    // 0x1421d28a7: mov rcx, qword ptr [r8 + 0xa8]
    rcx = v2315;

    // 0x1421d28b2: mov rcx, qword ptr [r8 + 0xe8]
    rcx = v2051;

    // 0x1421d28c0: mov rcx, qword ptr [r8 + 0xf0]
    rcx = v2406;

    // 0x1421d28ce: mov rcx, qword ptr [r8 + 0x150]
    rcx = v2403;

    // 0x1421d28dc: mov rcx, qword ptr [r8 + 0x158]
    rcx = v2059;

    // 0x1421d28ea: mov rcx, qword ptr [r8 + 0x170]
    rcx = v2049;

    // 0x1421d2912: imul rdi, rax
    rdi = v3029;

    // 0x1421d2931: mov rdi, rcx
    rdi = v3294;

    // 0x1421d2940: mov r11, rcx
    r11 = v3294;

    // 0x1421d295b: mov r9, r8
    r9 = v3339;

    // 0x1421d2967: mov r9, r11
    r9 = v3309;

    // 0x1421d29a4: and rdx, rax
    rdx = v3357;

    // 0x1421d29db: mov r8, r11
    r8 = v3309;

    // 0x1421d29de: xor r8, rdi
    r8 = v3484;

    // 0x1421d29e5: mov rcx, r8
    rcx = v3495;

    // 0x1421d29ec: mov rax, r8
    rax = v3495;

    // 0x1421d2a00: mov r15, r11
    r15 = v3309;

    // 0x1421d2a03: xor r15, r9
    r15 = v3524;

    // 0x1421d2a0a: mov rcx, r15
    rcx = v3535;

    // 0x1421d2a11: mov r13, r15
    r13 = v3535;

    // 0x1421d2a2c: mov rbx, rax
    rbx = v3571;

    // 0x1421d2a58: mov r9, r11
    r9 = v3309;

    // 0x1421d2a5b: xor r9, r8
    r9 = v3630;

    // 0x1421d2a62: mov rcx, r9
    rcx = v3652;

    // 0x1421d2a69: mov r15, r9
    r15 = v3652;

    // 0x1421d2a70: shr r15, cl
    r15 = v3667;

    // 0x1421d2aad: mov r9, r11
    r9 = v3309;

    // 0x1421d2ab0: xor r9, r8
    r9 = v3747;

    // 0x1421d2ab7: mov rcx, r9
    rcx = v3758;

    // 0x1421d2abe: mov r15, r9
    r15 = v3758;

    // 0x1421d2b27: sub r13, rsi
    r13 = v3886;

    // 0x1421d2b2a: mov r11, rsi
    r11 = v3878;

    // 0x1421d2b2d: imul r13, qword ptr [rbp - 0x38]
    r13 = v3905;

    // 0x1421d2b3c: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2794;

    // 0x1421d2b50: mov r15, r14
    r15 = v3237;

    // 0x1421d2b53: xor r15, r8
    r15 = v3938;

    // 0x1421d2b5a: mov rcx, r15
    rcx = v3949;

    // 0x1421d2b61: mov rax, r15
    rax = v3949;

    // 0x1421d2b89: mov r15, r14
    r15 = v3237;

    // 0x1421d2b8c: xor r15, rsi
    r15 = v3999;

    // 0x1421d2b93: mov rcx, r15
    rcx = v4010;

    // 0x1421d2b9a: mov r8, r15
    r8 = v4010;

    // 0x1421d2bab: add r11, r9
    r11 = v3884;

    // 0x1421d2bb5: mov r9, rax
    r9 = v3995;

    // 0x1421d2bdb: mov rax, r14
    rax = v3237;

    // 0x1421d2bde: xor rax, rsi
    rax = v4107;

    // 0x1421d2be5: mov rcx, rax
    rcx = v4118;

    // 0x1421d2bec: mov r8, rax
    r8 = v4118;

    // 0x1421d2c2d: or rcx, r15
    rcx = v4087;

    // 0x1421d2c3d: mov rsi, r14
    rsi = v3237;

    // 0x1421d2c40: xor rsi, rdx
    rsi = v4234;

    // 0x1421d2c47: mov rcx, rsi
    rcx = v4245;

    // 0x1421d2c4e: mov r8, rsi
    r8 = v4245;

    // 0x1421d2ca9: imul rdi, rcx
    rdi = v3980;

    // 0x1421d2cad: mov r9, qword ptr [rbp - 0x100]
    r9 = v3860;

    // 0x1421d2cc0: add rdx, rdi
    rdx = v4371;

    // 0x1421d2cea: mov rsi, r14
    rsi = v3237;

    // 0x1421d2ced: xor rsi, rax
    rsi = v4428;

    // 0x1421d2cf4: mov rcx, rsi
    rcx = v4439;

    // 0x1421d2cfb: mov rdi, rsi
    rdi = v4439;

    // 0x1421d2d0f: mov r15, r14
    r15 = v3237;

    // 0x1421d2d12: xor r15, r10
    r15 = v4468;

    // 0x1421d2d19: mov rcx, r15
    rcx = v4479;

    // 0x1421d2d20: mov r11, r15
    r11 = v4479;

    // 0x1421d2d52: mov rdi, r14
    rdi = v3237;

    // 0x1421d2d55: xor rdi, rsi
    rdi = v4546;

    // 0x1421d2d5c: mov rcx, rdi
    rcx = v4557;

    // 0x1421d2d63: mov r10, rdi
    r10 = v4557;

    // 0x1421d2d8b: mov r15, qword ptr [rbp - 0x50]
    r15 = v3886;

    // 0x1421d2da2: add rbx, r15
    rbx = v4640;

    // 0x1421d2da7: or rcx, rax
    rcx = v4539;

    // 0x1421d2db8: mov rax, r14
    rax = v3237;

    // 0x1421d2dbb: xor rax, rdi
    rax = v4672;

    // 0x1421d2dc2: mov rcx, rax
    rcx = v4683;

    // 0x1421d2dc9: mov r10, rax
    r10 = v4683;

    // 0x1421d2df4: imul r8, rax
    r8 = v4420;

    // 0x1421d2df8: mov r11, rax
    r11 = v4744;

    // 0x1421d2dfe: sub r8, r15
    r8 = v4757;

    // 0x1421d2e0b: mov rsi, r14
    rsi = v3237;

    // 0x1421d2e0e: xor rsi, rax
    rsi = v4773;

    // 0x1421d2e15: mov rcx, rsi
    rcx = v4784;

    // 0x1421d2e1c: mov rdx, rsi
    rdx = v4784;

    // 0x1421d2e33: mov r10, r14
    r10 = v3237;

    // 0x1421d2e36: xor r10, rdi
    r10 = v4820;

    // 0x1421d2e3d: mov rcx, r10
    rcx = v4831;

    // 0x1421d2e44: mov rsi, r10
    rsi = v4831;

    // 0x1421d2e66: mov rdi, r14
    rdi = v3237;

    // 0x1421d2e69: xor rdi, rax
    rdi = v4882;

    // 0x1421d2e70: mov rcx, rdi
    rcx = v4893;

    // 0x1421d2e77: mov r10, rdi
    r10 = v4893;

    // 0x1421d2ebc: mov rdi, r14
    rdi = v3237;

    // 0x1421d2ebf: xor rdi, rsi
    rdi = v4978;

    // 0x1421d2ec6: mov rcx, rdi
    rcx = v4989;

    // 0x1421d2ecd: mov r10, rdi
    r10 = v4989;

    // 0x1421d2f15: mov rax, r10
    rax = v5073;

    // 0x1421d2f1c: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3196;

    // 0x1421d2f23: lea r15, [rax + rcx]
    r15 = v5094;

    // 0x1421d2f2e: mov rcx, rax
    rcx = v5090;

    // 0x1421d2f31: mov rax, rsi
    rax = v5055;

    // 0x1421d2f3f: sub rdi, rax
    rdi = v5124;

    // 0x1421d2f42: mov r10, qword ptr [rbp - 0x110]
    r10 = v4326;

    // 0x1421d2f4d: add rdi, rax
    rdi = v5113;

    // 0x1421d2f57: sub rcx, rdi
    rcx = v5109;

    // 0x1421d2f5a: mov rax, qword ptr [rbp - 0x30]
    rax = v4050;

    // 0x1421d2f5e: add rcx, qword ptr [r13 + rax]
    rcx = v3440;

    // 0x1421d2f7c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2794;

    // 0x1421d2fb0: imul rcx, r10
    rcx = v5224;

    // 0x1421d2fbb: mov r13, qword ptr [rbp - 0x48]
    r13 = v2850;

    // 0x1421d2fc3: add rax, rcx
    rax = v5259;

    // 0x1421d2fe3: mov r15, qword ptr [rbp - 0x50]
    r15 = v3886;

    // 0x1421d2fe7: mov rcx, r15
    rcx = v5316;

    // 0x1421d2fed: mov r8, r11
    r8 = v4755;

    // 0x1421d2ff4: imul rsi, r11
    rsi = v5308;

    // 0x1421d3004: mov r12, qword ptr [rbp - 0x18]
    r12 = v3105;

    // 0x1421d300c: add rax, rcx
    rax = v5361;

    // 0x1421d3016: sub rsi, rcx
    rsi = v5345;

    // 0x1421d3020: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3157;

    // 0x1421d306c: imul rcx, r10
    rcx = v5444;

    // 0x1421d3070: mov r11, r10
    r11 = v5136;

    // 0x1421d307a: add rax, rcx
    rax = v5483;

    // 0x1421d309a: mov rcx, r15
    rcx = v5316;

    // 0x1421d30a0: imul rsi, r8
    rsi = v5528;

    // 0x1421d30b4: add rax, rcx
    rax = v5566;

    // 0x1421d30be: sub rsi, rcx
    rsi = v5550;

    // 0x1421d30c1: mov r15, rsi
    r15 = v5597;

    // 0x1421d30ff: mov r12, rdi
    r12 = v5205;

    // 0x1421d3105: sub rcx, rsi
    rcx = v5658;

    // 0x1421d311c: add rax, rsi
    rax = v5684;

    // 0x1421d312c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2932;

    // 0x1421d3134: add rcx, rdi
    rcx = v5702;

    // 0x1421d314f: mov rsi, r14
    rsi = v3237;

    // 0x1421d3152: xor rsi, rax
    rsi = v5735;

    // 0x1421d3159: mov rcx, rsi
    rcx = v5757;

    // 0x1421d3160: mov rdi, rsi
    rdi = v5757;

    // 0x1421d316d: mov r10, rdi
    r10 = v5786;

    // 0x1421d317a: xor r14, rsi
    r14 = v5795;

    // 0x1421d3181: mov rcx, r14
    rcx = v5804;

    // 0x1421d3188: mov r8, r14
    r8 = v5804;

    // 0x1421d31c3: sub r8, rsi
    r8 = v5866;

    // 0x1421d31d3: imul rax, r11
    rax = v5897;

    // 0x1421d31d7: mov r11, rax
    r11 = v5905;

    // 0x1421d31e4: mov rax, qword ptr [rbp - 0x30]
    rax = v5190;

    // 0x1421d31e8: mov r8, rax
    r8 = v5913;

    // 0x1421d31eb: xor r8, rdi
    r8 = v5911;

    // 0x1421d31f2: mov rcx, r8
    rcx = v5924;

    // 0x1421d31f9: mov rdx, r8
    rdx = v5924;

    // 0x1421d3203: add r11, rsi
    r11 = v5909;

    // 0x1421d3217: mov rdi, rax
    rdi = v5913;

    // 0x1421d321a: mov r9, rax
    r9 = v5913;

    // 0x1421d321d: xor rdi, rsi
    rdi = v5972;

    // 0x1421d3224: mov rcx, rdi
    rcx = v5985;

    // 0x1421d322b: mov r8, rdi
    r8 = v5985;

    // 0x1421d324c: mov r10, rax
    r10 = v6034;

    // 0x1421d3260: mov r8, r9
    r8 = v5976;

    // 0x1421d3263: xor r8, rdi
    r8 = v6054;

    // 0x1421d326a: mov rcx, r8
    rcx = v6065;

    // 0x1421d3271: mov rsi, r8
    rsi = v6065;

    // 0x1421d328f: mov r8, r9
    r8 = v5976;

    // 0x1421d3292: xor r8, rdi
    r8 = v6112;

    // 0x1421d3299: mov rcx, r8
    rcx = v6123;

    // 0x1421d32a0: mov r9, r8
    r9 = v6123;

    // 0x1421d32b7: mov rsi, rax
    rsi = v6154;

    // 0x1421d32d8: mov rdi, rax
    rdi = v6194;

    // 0x1421d32e2: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5394;

    // 0x1421d3302: mov rdx, r13
    rdx = v5275;

    // 0x1421d330f: mov r13, r11
    r13 = v5953;

    // 0x1421d3319: mov rcx, rsi
    rcx = v6161;

    // 0x1421d332c: mov rcx, rdx
    rcx = v6248;

    // 0x1421d334c: mov rax, qword ptr [rbp - 0x80]
    rax = v3309;

    // 0x1421d3350: xor rax, rsi
    rax = v6347;

    // 0x1421d3357: mov rcx, rax
    rcx = v6358;

    // 0x1421d335e: mov r9, rax
    r9 = v6358;

    // 0x1421d3379: sub r9, r13
    r9 = v6405;

    // 0x1421d3393: mov rax, qword ptr [rbp - 0x78]
    rax = v3118;

    // 0x1421d3397: mov r10, rax
    r10 = v6433;

    // 0x1421d339a: xor r10, r9
    r10 = t1;

    // 0x1421d339d: imul r10, r9
    r10 = t2;

    // 0x1421d33a1: mov rcx, r10
    rcx = v6444;

    // 0x1421d33a4: shr rcx, 0x3c
    rcx = t3;

    // 0x1421d33a8: mov rsi, r10
    rsi = v6444;

    // 0x1421d33ab: shr rsi, 0x20
    rsi = t4;

    // 0x1421d33af: shr rsi, cl
    rsi = t5;

    // 0x1421d33b2: xor rsi, r10
    rsi = t6;

    // 0x1421d33bf: mov rbx, rax
    rbx = v6433;

    // 0x1421d33c2: xor rbx, r11
    rbx = t7;

    // 0x1421d33c5: imul rbx, r11
    rbx = t8;

    // 0x1421d33c9: mov rcx, rbx
    rcx = v6491;

    // 0x1421d33cc: shr rcx, 0x3c
    rcx = t9;

    // 0x1421d33d0: mov r10, rbx
    r10 = v6491;

    // 0x1421d33d3: shr r10, 0x20
    r10 = t10;

    // 0x1421d33d7: shr r10, cl
    r10 = t11;

    // 0x1421d33da: imul rsi, r9
    rsi = t12;

    // 0x1421d33de: xor r10, rbx
    r10 = t13;

    // 0x1421d33e1: imul r10, r11
    r10 = t14;

    // 0x1421d33e5: xor rsi, r10
    rsi = t15;

    // 0x1421d33f2: mov r11, rax
    r11 = v6433;

    // 0x1421d33f5: mov rdi, rax
    rdi = v6433;

    // 0x1421d33f8: xor r11, r9
    r11 = t16;

    // 0x1421d33fb: imul r11, r9
    r11 = t17;

    // 0x1421d33ff: mov rcx, r11
    rcx = v6555;

    // 0x1421d3402: shr rcx, 0x3c
    rcx = t18;

    // 0x1421d3406: mov rbx, r11
    rbx = v6555;

    // 0x1421d3409: shr rbx, 0x20
    rbx = t19;

    // 0x1421d340d: shr rbx, cl
    rbx = t20;

    // 0x1421d341a: xor rax, rsi
    rax = t21;

    // 0x1421d341d: mov r14, rax
    r14 = v6586;

    // 0x1421d3427: xor rbx, r11
    rbx = t22;

    // 0x1421d342a: imul rbx, r9
    rbx = t23;

    // 0x1421d342e: xor rbx, r10
    rbx = t24;

    // 0x1421d343b: xor rax, rbx
    rax = t25;

    // 0x1421d343e: mov r15, rax
    r15 = v6626;

    // 0x1421d3452: mov r9, rdi
    r9 = v6546;

    // 0x1421d3455: mov rbx, rdi
    rbx = v6546;

    // 0x1421d3458: xor r9, rsi
    r9 = t26;

    // 0x1421d345b: imul r9, rsi
    r9 = t27;

    // 0x1421d345f: mov rcx, r9
    rcx = v6659;

    // 0x1421d3462: shr rcx, 0x3c
    rcx = t28;

    // 0x1421d3466: mov r11, r9
    r11 = v6659;

    // 0x1421d3469: shr r11, 0x20
    r11 = t29;

    // 0x1421d346d: shr r11, cl
    r11 = t30;

    // 0x1421d3470: xor r11, r9
    r11 = t31;

    // 0x1421d3473: imul r11, rsi
    r11 = t32;

    // 0x1421d3477: xor r11, r10
    r11 = t33;

    // 0x1421d3484: xor rax, r11
    rax = t34;

    // 0x1421d3487: mov rdi, rax
    rdi = v6708;

    // 0x1421d3495: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2794;

    // 0x1421d3499: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3105;

    // 0x1421d349f: mov r12, r13
    r12 = v6289;

    // 0x1421d34bb: mov r13, qword ptr [rbp - 0x28]
    r13 = v5953;

    // 0x1421d34bf: add rsi, r13
    rsi = v6780;

    // 0x1421d34dd: mov rcx, r15
    rcx = v6633;

    // 0x1421d34e0: or rcx, r14
    rcx = t35;

    // 0x1421d34e3: or rcx, rdi
    rcx = t36;

    // 0x1421d34eb: sete al
    rax = t37;

    // 0x1421d34fe: xor rbx, r9
    rbx = t38;

    // 0x1421d3501: imul rbx, r9
    rbx = t39;

    // 0x1421d3505: mov rcx, rbx
    rcx = v6864;

    // 0x1421d3508: shr rcx, 0x3c
    rcx = t40;

    // 0x1421d350c: mov rax, rbx
    rax = v6864;

    // 0x1421d350f: shr rax, 0x20
    rax = t41;

    // 0x1421d3513: shr rax, cl
    rax = t42;

    // 0x1421d3516: xor rax, rbx
    rax = t43;

    // 0x1421d3519: imul rax, r9
    rax = t44;

    // 0x1421d351d: xor rax, r10
    rax = t45;

    // 0x1421d3527: mov r9, rax
    r9 = v6904;

    // 0x1421d352a: sub r9, r13
    r9 = t46;

    // 0x1421d352d: sub r9, r12
    r9 = v6924;

    // 0x1421d3530: sub r9, r8
    r9 = v6932;

    // 0x1421d3533: sub r9, r11
    r9 = v6940;

    // 0x1421d3540: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3209;

    // 0x1421d3547: mov r12, rdx
    r12 = v6958;

    // 0x1421d354a: xor r12, r15
    r12 = t47;

    // 0x1421d354d: imul r12, r15
    r12 = t48;

    // 0x1421d3551: mov rcx, r12
    rcx = v6969;

    // 0x1421d3554: shr rcx, 0x3c
    rcx = t49;

    // 0x1421d3558: mov r10, r12
    r10 = v6969;

    // 0x1421d355b: shr r10, 0x20
    r10 = t50;

    // 0x1421d355f: shr r10, cl
    r10 = t51;

    // 0x1421d356c: add r14, r9
    r14 = t52;

    // 0x1421d356f: xor r10, r12
    r10 = t53;

    // 0x1421d3572: imul r10, r15
    r10 = t54;

    // 0x1421d3580: mov r15, rdx
    r15 = v6958;

    // 0x1421d3583: xor r15, r9
    r15 = t55;

    // 0x1421d3586: imul r15, r9
    r15 = t56;

    // 0x1421d358a: mov rcx, r15
    rcx = v7030;

    // 0x1421d358d: shr rcx, 0x3c
    rcx = t57;

    // 0x1421d3591: mov r12, r15
    r12 = v7030;

    // 0x1421d3594: shr r12, 0x20
    r12 = t58;

    // 0x1421d3598: shr r12, cl
    r12 = t59;

    // 0x1421d359b: xor r12, r15
    r12 = t60;

    // 0x1421d359e: imul r12, r9
    r12 = t61;

    // 0x1421d35a2: xor r12, r10
    r12 = t62;

    // 0x1421d35af: xor r9, r12
    r9 = t63;

    // 0x1421d35bc: mov r12, rdx
    r12 = v6958;

    // 0x1421d35bf: xor r12, r15
    r12 = t64;

    // 0x1421d35c2: imul r12, r15
    r12 = t65;

    // 0x1421d35c6: mov rcx, r12
    rcx = v7097;

    // 0x1421d35c9: shr rcx, 0x3c
    rcx = t66;

    // 0x1421d35cd: mov r13, r12
    r13 = v7097;

    // 0x1421d35d0: shr r13, 0x20
    r13 = t67;

    // 0x1421d35d4: shr r13, cl
    r13 = t68;

    // 0x1421d35d7: xor r13, r12
    r13 = t69;

    // 0x1421d35da: imul r13, r15
    r13 = t70;

    // 0x1421d35de: xor r13, r10
    r13 = t71;

    // 0x1421d35eb: xor rax, r13
    rax = t72;

    // 0x1421d35ee: mov rdi, rax
    rdi = v7146;

    // 0x1421d35f6: mov rax, qword ptr [rbp - 0x58]
    rax = v2794;

    // 0x1421d35fc: mov r12, qword ptr [rbp - 0x10]
    r12 = v2932;

    // 0x1421d360e: mov rbx, r11
    rbx = v6813;

    // 0x1421d3611: add rsi, rax
    rsi = v6782;

    // 0x1421d3622: or rdi, r9
    rdi = t73;

    // 0x1421d362c: sete r9b
    r9 = t74;

    // 0x1421d363a: mov rdi, rdx
    rdi = v6958;

    // 0x1421d363d: mov rax, rdx
    rax = v6958;

    // 0x1421d3640: xor rax, r15
    rax = t75;

    // 0x1421d3643: imul rax, r15
    rax = t76;

    // 0x1421d3647: mov rcx, rax
    rcx = v7253;

    // 0x1421d364a: shr rcx, 0x3c
    rcx = t77;

    // 0x1421d364e: mov r13, rax
    r13 = v7253;

    // 0x1421d3651: shr r13, 0x20
    r13 = t78;

    // 0x1421d3655: shr r13, cl
    r13 = t79;

    // 0x1421d3658: xor r13, rax
    r13 = t80;

    // 0x1421d365b: imul r13, r15
    r13 = t81;

    // 0x1421d365f: and r9b, r12b
    r9 = t82;

    // 0x1421d3662: xor r13, r10
    r13 = t83;

    // 0x1421d3671: xor rcx, r13
    rcx = t84;

    // 0x1421d367b: sete al
    rax = t85;

    // 0x1421d3688: mov r15, rdi
    r15 = v7242;

    // 0x1421d368b: xor r15, rdx
    r15 = t86;

    // 0x1421d368e: imul r15, rdx
    r15 = t87;

    // 0x1421d3692: mov rcx, r15
    rcx = v7347;

    // 0x1421d3695: shr rcx, 0x3c
    rcx = t88;

    // 0x1421d3699: mov r13, r15
    r13 = v7347;

    // 0x1421d369c: shr r13, 0x20
    r13 = t89;

    // 0x1421d36a0: shr r13, cl
    r13 = t90;

    // 0x1421d36a9: mov rdi, rax
    rdi = v7378;

    // 0x1421d36ac: xor r13, r15
    r13 = t91;

    // 0x1421d36af: imul r13, rdx
    r13 = t92;

    // 0x1421d36b3: xor r13, r10
    r13 = t93;

    // 0x1421d36b6: mov r8, qword ptr [rbp - 0x28]
    r8 = v5953;

    // 0x1421d36ba: sub r13, r8
    r13 = t94;

    // 0x1421d36bd: mov rdx, qword ptr [rbp - 0x148]
    rdx = v6289;

    // 0x1421d36c4: sub r13, rdx
    r13 = v7407;

    // 0x1421d36c7: mov r11, qword ptr [rbp - 0x140]
    r11 = v6728;

    // 0x1421d36ce: sub r13, r11
    r13 = v7417;

    // 0x1421d36d1: sub r13, rbx
    r13 = v7427;

    // 0x1421d36d4: sub r13, r14
    r13 = v7435;

    // 0x1421d36d7: sub r13, rsi
    r13 = v7443;

    // 0x1421d36e4: add r9, r13
    r9 = t95;

    // 0x1421d36f1: mov r15, qword ptr [rbp - 0x118]
    r15 = v3237;

    // 0x1421d36f8: xor r15, rax
    r15 = v7469;

    // 0x1421d36ff: mov rcx, r15
    rcx = v7480;

    // 0x1421d3706: mov r10, r15
    r10 = v7480;

    // 0x1421d3710: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4755;

    // 0x1421d3728: sub r10, rdx
    r10 = v7536;

    // 0x1421d372b: sub r10, r11
    r10 = v7544;

    // 0x1421d372e: sub r10, rbx
    r10 = v7552;

    // 0x1421d3731: sub r10, r14
    r10 = v7560;

    // 0x1421d3734: mov rdx, rdi
    rdx = v7385;

    // 0x1421d3742: sub r10, rsi
    r10 = v7568;

    // 0x1421d3745: sub r10, r9
    r10 = v7593;

    // 0x1421d375c: add r8, qword ptr [rbp - 0x150]
    r8 = v7619;

    // 0x1421d3763: add r8, qword ptr [rbp - 0x138]
    r8 = v7627;

    // 0x1421d376a: add r8, rsi
    r8 = v7635;

    // 0x1421d376d: add r8, r9
    r8 = v7643;

    // 0x1421d3781: mov r14, rcx
    r14 = v7511;

    // 0x1421d3788: add rsi, rax
    rsi = v7661;

    // 0x1421d3792: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4205;

    // 0x1421d3796: or rdi, qword ptr [rbp - 0xd8]
    rdi = v4309;

    // 0x1421d379d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2794;

    // 0x1421d37a9: mov r9, qword ptr [rbp - 0x30]
    r9 = v5190;

    // 0x1421d37ad: mov rax, r9
    rax = v7733;

    // 0x1421d37b3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4094;

    // 0x1421d37ba: or rcx, qword ptr [rbp - 0x50]
    rcx = v6250;

    // 0x1421d37be: or rdi, rcx
    rdi = v7746;

    // 0x1421d37c1: mov rbx, rdi
    rbx = v7753;

    // 0x1421d37c4: mov r8, qword ptr [rbp - 0x78]
    r8 = v3118;

    // 0x1421d37c8: sub r8, rax
    r8 = v7762;

    // 0x1421d37cd: mov r10, rsi
    r10 = v7714;

    // 0x1421d37d6: mov rsi, r9
    rsi = v7733;

    // 0x1421d37e4: add rax, rdi
    rax = v7811;

    // 0x1421d37e7: sub rsi, rax
    rsi = v7793;

    // 0x1421d3801: add rdi, rsi
    rdi = v7831;

    // 0x1421d3804: sub r8, rdi
    r8 = v7764;

    // 0x1421d3807: sub r9, rax
    r9 = v7855;

    // 0x1421d380a: add rax, rsi
    rax = v7831;

    // 0x1421d380d: sub r9, rsi
    r9 = v7878;

    // 0x1421d3810: mov r11, qword ptr [rbp - 0x80]
    r11 = v6837;

    // 0x1421d3814: or r11, qword ptr [rbp - 0xb0]
    r11 = v6800;

    // 0x1421d381f: or r11, qword ptr [rbp - 0x18]
    r11 = v7203;

    // 0x1421d3823: or r11, rdx
    r11 = v7576;

    // 0x1421d3826: mov rcx, r8
    rcx = v7870;

    // 0x1421d3831: add rax, rcx
    rax = v7938;

    // 0x1421d3834: sub r9, rcx
    r9 = v7894;

    // 0x1421d383b: add r9, rax
    r9 = v7953;

    // 0x1421d3858: mov rdi, qword ptr [rbp - 0x158]
    rdi = v6194;

    // 0x1421d3866: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3144;

    // 0x1421d386d: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3131;

    // 0x1421d3871: sub rcx, rsi
    rcx = t96;

    // 0x1421d3884: or rbx, r11
    rbx = v7929;

    // 0x1421d388f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3196;

    // 0x1421d3896: mov ecx, r10d
    rcx = t97;

    // 0x1421d3899: mov rax, rsi
    rax = v8028;

    // 0x1421d389c: and ecx, eax
    rcx = t98;

    // 0x1421d389e: add ecx, ecx
    rcx = t99;

    // 0x1421d38a0: lea r11d, [r10 + rsi]
    r11 = t100;

    // 0x1421d38a4: mov rbx, rsi
    rbx = v8028;

    // 0x1421d38a7: mov eax, r11d
    rax = t100;

    // 0x1421d38aa: sub r11d, ecx
    r11 = t101;

    // 0x1421d38ad: mov rcx, rsi
    rcx = v8028;

    // 0x1421d38b0: shr rcx, 0x14
    rcx = t102;

    // 0x1421d38b4: mov r9, r10
    r9 = v8092;

    // 0x1421d38b7: shr r9, 0x14
    r9 = t103;

    // 0x1421d38bb: and r9d, ecx
    r9 = t104;

    // 0x1421d38c3: mov esi, r10d
    rsi = t105;

    // 0x1421d38c6: and esi, edx
    rsi = t106;

    // 0x1421d38c8: and eax, edx
    rax = t107;

    // 0x1421d38ca: and r11d, edx
    r11 = t108;

    // 0x1421d38cd: mov rdi, rbx
    rdi = v8119;

    // 0x1421d38d0: shr rdi, 0x15
    rdi = t109;

    // 0x1421d38d4: mov rcx, r10
    rcx = v8092;

    // 0x1421d38d7: shr rcx, 0x15
    rcx = t110;

    // 0x1421d38db: mov r15d, ecx
    r15 = t111;

    // 0x1421d38de: and r15d, edx
    r15 = t112;

    // 0x1421d38e1: add ecx, edi
    rcx = t113;

    // 0x1421d38e8: seta r8b
    r8 = t114;

    // 0x1421d38f1: seta sil
    rsi = t115;

    // 0x1421d38f5: add ecx, r8d
    rcx = t116;

    // 0x1421d38f8: mov r14d, ecx
    r14 = t116;

    // 0x1421d38fb: sub ecx, r9d
    rcx = t117;

    // 0x1421d38fe: sub ecx, esi
    rcx = t118;

    // 0x1421d3900: mov r13d, ecx
    r13 = t118;

    // 0x1421d3903: shl rcx, 0x15
    rcx = t119;

    // 0x1421d3907: or r11, rcx
    r11 = t120;

    // 0x1421d390a: mov rcx, r10
    rcx = v8092;

    // 0x1421d390d: shr rcx, 0x29
    rcx = t121;

    // 0x1421d3911: mov rax, rbx
    rax = v8119;

    // 0x1421d3914: shr rax, 0x29
    rax = t122;

    // 0x1421d3918: and ecx, eax
    rcx = t123;

    // 0x1421d391a: mov rdx, rcx
    rdx = v8323;

    // 0x1421d3926: and r14d, ecx
    r14 = t124;

    // 0x1421d3929: and r13d, ecx
    r13 = t125;

    // 0x1421d392c: mov r12, rbx
    r12 = v8119;

    // 0x1421d392f: shr r12, 0x2a
    r12 = t126;

    // 0x1421d3937: mov rax, r10
    rax = v8092;

    // 0x1421d393a: shr rax, 0x2a
    rax = t127;

    // 0x1421d393e: mov ebx, eax
    rbx = t128;

    // 0x1421d3940: and ebx, ecx
    rbx = t129;

    // 0x1421d3945: add eax, r12d
    rax = t130;

    // 0x1421d394d: seta bl
    rbx = t131;

    // 0x1421d3950: add edi, r8d
    rdi = t132;

    // 0x1421d395c: sete r15b
    r15 = t133;

    // 0x1421d3960: mov r12d, r15d
    r12 = t134;

    // 0x1421d3963: and r12d, r8d
    r12 = t135;

    // 0x1421d3966: or r12d, ebx
    r12 = t136;

    // 0x1421d396e: seta dil
    rdi = t137;

    // 0x1421d3975: add r9d, esi
    r9 = t138;

    // 0x1421d3978: neg r9d
    r9 = t139;

    // 0x1421d3985: sete r14b
    r14 = t140;

    // 0x1421d3989: mov r9d, r14d
    r9 = t141;

    // 0x1421d398c: and r9d, esi
    r9 = t142;

    // 0x1421d398f: or r9d, edi
    r9 = t143;

    // 0x1421d3992: add eax, r12d
    rax = t144;

    // 0x1421d3995: mov r13d, eax
    r13 = t144;

    // 0x1421d3998: sub eax, edx
    rax = t145;

    // 0x1421d399a: sub eax, r9d
    rax = t146;

    // 0x1421d399d: mov esi, eax
    rsi = t146;

    // 0x1421d399f: shl rax, 0x2a
    rax = t147;

    // 0x1421d39ad: and r11, rcx
    r11 = t148;

    // 0x1421d39b0: or r11, rax
    r11 = t149;

    // 0x1421d39b3: mov rcx, r10
    rcx = v8092;

    // 0x1421d39b6: shr rcx, 0x3f
    rcx = t150;

    // 0x1421d39ba: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3144;

    // 0x1421d39c1: mov rax, rdx
    rax = v8618;

    // 0x1421d39c4: shr rax, 0x3f
    rax = t151;

    // 0x1421d39c8: xor eax, ecx
    rax = t152;

    // 0x1421d39ca: mov rcx, rdx
    rcx = v8618;

    // 0x1421d39cd: shr rcx, 0x3e
    rcx = t153;

    // 0x1421d39d1: shr r10, 0x3e
    r10 = t154;

    // 0x1421d39d5: and ecx, r10d
    rcx = t155;

    // 0x1421d39d8: xor ecx, eax
    rcx = t156;

    // 0x1421d39df: and r13d, eax
    r13 = t157;

    // 0x1421d39e2: and esi, eax
    rsi = t158;

    // 0x1421d39e8: seta al
    rax = t159;

    // 0x1421d39eb: and r15b, r8b
    r15 = t160;

    // 0x1421d39ee: or bl, r15b
    rbx = t161;

    // 0x1421d39f1: add r12d, dword ptr [rbp - 0x70]
    r12 = t162;

    // 0x1421d39fc: sete r8b
    r8 = t163;

    // 0x1421d3a00: and r8b, bl
    r8 = t164;

    // 0x1421d3a03: or r8b, al
    r8 = t165;

    // 0x1421d3a06: xor r8b, cl
    r8 = t166;

    // 0x1421d3a0c: seta al
    rax = t167;

    // 0x1421d3a0f: and r14b, byte ptr [rbp - 0x60]
    r14 = t168;

    // 0x1421d3a13: or dil, r14b
    rdi = t169;

    // 0x1421d3a16: add r9d, dword ptr [rbp - 0x20]
    r9 = t170;

    // 0x1421d3a1a: neg r9d
    r9 = t171;

    // 0x1421d3a24: sete cl
    rcx = t172;

    // 0x1421d3a27: and cl, dil
    rcx = t173;

    // 0x1421d3a2a: or cl, al
    rcx = t174;

    // 0x1421d3a2c: xor cl, r8b
    rcx = t175;

    // 0x1421d3a2f: movzx eax, cl
    rax = t176;

    // 0x1421d3a32: shl rax, 0x3f
    rax = t177;

    // 0x1421d3a36: btr r11, 0x3f
    r11 = t178;

    // 0x1421d3a3b: or r11, rax
    r11 = t179;

    // 0x1421d3a48: imul rax, r11
    rax = t180;

    // 0x1421d3a4c: mov rsi, rdx
    rsi = v8618;

    // 0x1421d3a4f: sub r11, rdx
    r11 = t181;

    // 0x1421d3a52: mov rdi, r11
    rdi = v8851;

    // 0x1421d3a55: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8077;

    // 0x1421d3a59: sub rdi, rcx
    rdi = v8859;

    // 0x1421d3a5c: add rcx, rdx
    rcx = v8618;

    // 0x1421d3a5f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7511;

    // 0x1421d3a67: add rdi, rcx
    rdi = v8871;

    // 0x1421d3a71: sub rax, rsi
    rax = t182;

    // 0x1421d3a79: add rsi, rax
    rsi = v8849;

    // 0x1421d3a7c: sub r11, rax
    r11 = v8851;

    // 0x1421d3a7f: mov rax, rdx
    rax = v8879;

    // 0x1421d3a82: or rax, qword ptr [rbp - 0xa8]
    rax = v7385;

    // 0x1421d3a91: add r11, rsi
    r11 = v8916;

    // 0x1421d3a9b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5190;

    // 0x1421d3aa1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3209;

    // 0x1421d3aa8: or eax, ecx
    rax = t183;

    // 0x1421d3aaa: lea esi, [rdx + rcx]
    rsi = t184;

    // 0x1421d3aad: mov r11, rcx
    r11 = v8979;

    // 0x1421d3ab0: mov ecx, esi
    rcx = t184;

    // 0x1421d3abf: mov r13, rdx
    r13 = v8975;

    // 0x1421d3ac4: mov r10d, esi
    r10 = t184;

    // 0x1421d3ac7: mov r15d, esi
    r15 = t184;

    // 0x1421d3acd: and r10d, eax
    r10 = t185;

    // 0x1421d3ad2: mov r9, r11
    r9 = v8992;

    // 0x1421d3ad5: mov r12, r11
    r12 = v8992;

    // 0x1421d3ad8: shr r9, 0x1c
    r9 = t186;

    // 0x1421d3adc: mov r8, rdx
    r8 = v8975;

    // 0x1421d3ae8: lea r11d, [r8 + r9]
    r11 = t187;

    // 0x1421d3aec: or r8d, r9d
    r8 = t188;

    // 0x1421d3af4: seta sil
    rsi = t189;

    // 0x1421d3afd: seta dil
    rdi = t190;

    // 0x1421d3b01: add r11d, esi
    r11 = t191;

    // 0x1421d3b04: mov r14d, r11d
    r14 = t191;

    // 0x1421d3b07: and r14d, eax
    r14 = t192;

    // 0x1421d3b0a: sub r11d, r8d
    r11 = t193;

    // 0x1421d3b0d: sub r11d, edi
    r11 = t194;

    // 0x1421d3b10: and eax, r11d
    rax = t195;

    // 0x1421d3b13: shl r11, 0x1c
    r11 = t196;

    // 0x1421d3b17: or rcx, r11
    rcx = v9173;

    // 0x1421d3b1a: mov r10, rdx
    r10 = v8975;

    // 0x1421d3b21: shr r12, 0x38
    r12 = t197;

    // 0x1421d3b28: or r11b, r12b
    r11 = t198;

    // 0x1421d3b2e: seta bl
    rbx = t199;

    // 0x1421d3b31: add r9d, esi
    r9 = t200;

    // 0x1421d3b3b: sete r9b
    r9 = t201;

    // 0x1421d3b3f: and sil, r9b
    rsi = t202;

    // 0x1421d3b42: or sil, bl
    rsi = t203;

    // 0x1421d3b48: seta al
    rax = t204;

    // 0x1421d3b4b: add r8d, edi
    r8 = t205;

    // 0x1421d3b4e: neg r8d
    r8 = t206;

    // 0x1421d3b58: sete bl
    rbx = t207;

    // 0x1421d3b5b: add r10b, r12b
    r10 = t198;

    // 0x1421d3b5e: add r10b, sil
    r10 = t208;

    // 0x1421d3b61: and dil, bl
    rdi = t209;

    // 0x1421d3b64: or dil, al
    rdi = t210;

    // 0x1421d3b67: add dil, r11b
    rdi = t211;

    // 0x1421d3b6a: sub r10b, dil
    r10 = t212;

    // 0x1421d3b77: and r12, rcx
    r12 = t213;

    // 0x1421d3b7a: movzx eax, r10b
    rax = t214;

    // 0x1421d3b7e: shl rax, 0x38
    rax = t215;

    // 0x1421d3b82: or r12, rax
    r12 = t216;

    // 0x1421d3b85: mov rax, qword ptr [rbp - 0x90]
    rax = v3170;

    // 0x1421d3b8c: sub rax, r12
    rax = t217;

    // 0x1421d3b96: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7753;

    // 0x1421d3b9e: add r12, rdx
    r12 = v9357;

    // 0x1421d3ba1: mov r9, r13
    r9 = v9019;

    // 0x1421d3bae: mov r8d, r15d
    r8 = t184;

    // 0x1421d3bb1: and r8d, eax
    r8 = t218;

    // 0x1421d3bb4: mov r15, qword ptr [rbp - 0x10]
    r15 = v8996;

    // 0x1421d3bc1: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3209;

    // 0x1421d3bc8: mov rdi, r14
    rdi = v9433;

    // 0x1421d3bcb: shr rdi, 0x1e
    rdi = t219;

    // 0x1421d3bcf: mov rsi, r9
    rsi = v9399;

    // 0x1421d3bd2: mov r11, r9
    r11 = v9399;

    // 0x1421d3bde: lea r9d, [rsi + rdi]
    r9 = t220;

    // 0x1421d3be2: or esi, edi
    rsi = t221;

    // 0x1421d3be9: seta al
    rax = t222;

    // 0x1421d3bf1: seta cl
    rcx = t223;

    // 0x1421d3bf4: add r9d, eax
    r9 = t224;

    // 0x1421d3bf7: mov r10d, r9d
    r10 = t224;

    // 0x1421d3bfa: and r10d, r13d
    r10 = t225;

    // 0x1421d3bfd: sub r9d, esi
    r9 = t226;

    // 0x1421d3c00: sub r9d, ecx
    r9 = t227;

    // 0x1421d3c03: and r13d, r9d
    r13 = t228;

    // 0x1421d3c06: shl r9, 0x1e
    r9 = t229;

    // 0x1421d3c0a: or r15, r9
    r15 = v9554;

    // 0x1421d3c0d: mov r8, r11
    r8 = v9446;

    // 0x1421d3c14: mov r11, r14
    r11 = v9433;

    // 0x1421d3c17: shr r11, 0x3c
    r11 = t230;

    // 0x1421d3c1e: or r9b, r11b
    r9 = t231;

    // 0x1421d3c24: seta bl
    rbx = t232;

    // 0x1421d3c27: add edi, eax
    rdi = t233;

    // 0x1421d3c2f: sete dil
    rdi = t234;

    // 0x1421d3c33: and al, dil
    rax = t235;

    // 0x1421d3c36: or al, bl
    rax = t236;

    // 0x1421d3c3b: seta bl
    rbx = t237;

    // 0x1421d3c3e: add esi, ecx
    rsi = t238;

    // 0x1421d3c40: neg esi
    rsi = t239;

    // 0x1421d3c48: sete sil
    rsi = t240;

    // 0x1421d3c4c: add r8b, r11b
    r8 = t231;

    // 0x1421d3c4f: add r8b, al
    r8 = t241;

    // 0x1421d3c52: and cl, sil
    rcx = t242;

    // 0x1421d3c55: or cl, bl
    rcx = t243;

    // 0x1421d3c57: add cl, r9b
    rcx = t244;

    // 0x1421d3c5a: sub r8b, cl
    r8 = t245;

    // 0x1421d3c67: and r15, rax
    r15 = t246;

    // 0x1421d3c6a: movzx eax, r8b
    rax = t247;

    // 0x1421d3c6e: shl rax, 0x3c
    rax = t248;

    // 0x1421d3c76: sub r15, r12
    r15 = t249;

    // 0x1421d3c79: add r15, rax
    r15 = t250;

    // 0x1421d3c81: add rdx, r15
    rdx = v9767;

    // 0x1421d3c84: mov rax, qword ptr [rbp - 0x90]
    rax = v9366;

    // 0x1421d3c8b: sub rax, rdx
    rax = v9779;

    // 0x1421d3c9a: lea rcx, [r12 + r15]
    rcx = v9391;

    // 0x1421d3c9e: add rcx, rax
    rcx = v9804;

    // 0x1421d3ca5: mov eax, r14d
    rax = t251;

    // 0x1421d3cad: and eax, edx
    rax = t252;

    // 0x1421d3caf: mov edi, dword ptr [rbp - 0x20]
    rdi = t184;

    // 0x1421d3cb2: and edi, edx
    rdi = t253;

    // 0x1421d3cb4: mov r9, qword ptr [rbp - 0x10]
    r9 = v8996;

    // 0x1421d3cbb: mov rcx, r14
    rcx = v9433;

    // 0x1421d3cbe: shr rcx, 0x15
    rcx = t254;

    // 0x1421d3cc2: mov ebx, ecx
    rbx = t255;

    // 0x1421d3cc4: and ebx, edx
    rbx = t256;

    // 0x1421d3cc6: mov r12, qword ptr [rbp - 0x30]
    r12 = v5190;

    // 0x1421d3cca: mov rsi, r12
    rsi = v9877;

    // 0x1421d3cd1: lea r8d, [rsi + rcx]
    r8 = t257;

    // 0x1421d3cd5: or ecx, esi
    rcx = t258;

    // 0x1421d3ce2: mov rdx, r9
    rdx = v9850;

    // 0x1421d3ce7: seta al
    rax = t259;

    // 0x1421d3ced: add r8d, r13d
    r8 = t257;

    // 0x1421d3cf0: mov edi, r8d
    rdi = t257;

    // 0x1421d3cf6: sub r8d, eax
    r8 = t260;

    // 0x1421d3cf9: mov r9d, r8d
    r9 = t260;

    // 0x1421d3cfc: shl r8, 0x15
    r8 = t261;

    // 0x1421d3d00: or rdx, r8
    rdx = v9971;

    // 0x1421d3d08: and edi, eax
    rdi = t262;

    // 0x1421d3d0a: and r9d, eax
    r9 = t263;

    // 0x1421d3d11: mov r10, r14
    r10 = v9433;

    // 0x1421d3d14: shr r10, 0x2a
    r10 = t264;

    // 0x1421d3d18: mov r8d, r10d
    r8 = t265;

    // 0x1421d3d1b: and r8d, eax
    r8 = t266;

    // 0x1421d3d22: lea eax, [r12 + r10]
    rax = t267;

    // 0x1421d3d26: or r10d, r12d
    r10 = t268;

    // 0x1421d3d51: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5375;

    // 0x1421d3d58: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6216;

    // 0x1421d3d6a: seta r14b
    r14 = t269;

    // 0x1421d3d6e: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v5578;

    // 0x1421d3d75: mov rdi, qword ptr [rbp - 0x198]
    rdi = v5716;

    // 0x1421d3d7c: mov r9, qword ptr [rbp - 0x180]
    r9 = v6231;

    // 0x1421d3d87: mov edi, dword ptr [rbp - 0x40]
    rdi = t270;

    // 0x1421d3d8a: add ecx, edi
    rcx = t271;

    // 0x1421d3d8c: neg ecx
    rcx = t272;

    // 0x1421d3d96: sete sil
    rsi = t273;

    // 0x1421d3da4: and rdx, rcx
    rdx = t274;

    // 0x1421d3da7: mov ecx, esi
    rcx = t275;

    // 0x1421d3da9: and ecx, edi
    rcx = t276;

    // 0x1421d3dab: or ecx, r14d
    rcx = t277;

    // 0x1421d3dae: add eax, ebx
    rax = t267;

    // 0x1421d3db0: mov edi, eax
    rdi = t267;

    // 0x1421d3db8: and edi, r9d
    rdi = t278;

    // 0x1421d3dbe: sub eax, ecx
    rax = t279;

    // 0x1421d3dc0: and r9d, eax
    r9 = t280;

    // 0x1421d3dca: shl rax, 0x2a
    rax = t281;

    // 0x1421d3dce: or rdx, rax
    rdx = t282;

    // 0x1421d3dd5: mov rax, qword ptr [rbp - 0x30]
    rax = v5190;

    // 0x1421d3ddd: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3209;

    // 0x1421d3de4: shr r9, 0x3f
    r9 = t283;

    // 0x1421d3de8: mov edx, r9d
    rdx = t284;

    // 0x1421d3deb: xor dl, al
    rdx = t285;

    // 0x1421d3ded: or r9b, al
    r9 = v10309;

    // 0x1421d3df0: xor r9b, dl
    r9 = t286;

    // 0x1421d3df3: mov rdx, r9
    rdx = v10333;

    // 0x1421d3df9: seta r9b
    r9 = t287;

    // 0x1421d3e15: xor al, dl
    rax = t288;

    // 0x1421d3e1d: seta dl
    rdx = t289;

    // 0x1421d3e20: and sil, byte ptr [rbp - 0x40]
    rsi = t290;

    // 0x1421d3e24: or r14b, sil
    r14 = t291;

    // 0x1421d3e27: add ecx, r10d
    rcx = t292;

    // 0x1421d3e2a: neg ecx
    rcx = t293;

    // 0x1421d3e32: sete cl
    rcx = t294;

    // 0x1421d3e35: and cl, r14b
    rcx = t295;

    // 0x1421d3e38: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10280;

    // 0x1421d3e3c: btr rsi, 0x3f
    rsi = t296;

    // 0x1421d3e41: sub rsi, qword ptr [rbp - 0x60]
    rsi = t297;

    // 0x1421d3e45: or cl, dl
    rcx = t298;

    // 0x1421d3e47: xor cl, al
    rcx = t299;

    // 0x1421d3e49: movzx eax, cl
    rax = t300;

    // 0x1421d3e4c: shl rax, 0x3f
    rax = t301;

    // 0x1421d3e50: add rsi, rax
    rsi = t302;

    // 0x1421d3e53: sub rsi, r15
    rsi = v10500;

    // 0x1421d3e56: sub rsi, qword ptr [rbp - 0x90]
    rsi = v10508;

    // 0x1421d3e5d: mov r10, qword ptr [rbp - 0x38]
    r10 = v7511;

    // 0x1421d3e65: add rsi, qword ptr [rbp - 0x68]
    rsi = v9806;

    // 0x1421d3e6d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3183;

    // 0x1421d3e74: mov rdx, rcx
    rdx = v10549;

    // 0x1421d3e7e: add rdx, qword ptr [rbp - 0x118]
    rdx = v3237;

    // 0x1421d3e8f: mov rsi, rdx
    rsi = v10560;

    // 0x1421d3e96: add rsi, rcx
    rsi = v10549;

    // 0x1421d3ea7: mov rdi, qword ptr [rbp - 0x108]
    rdi = v5055;

    // 0x1421d3eb2: add rcx, rdi
    rcx = v10592;

    // 0x1421d3ebc: sub rax, rdi
    rax = v10611;

    // 0x1421d3ebf: mov r8, rax
    r8 = v10615;

    // 0x1421d3ec2: mov r15, qword ptr [rbp - 0x110]
    r15 = v4326;

    // 0x1421d3ecd: mov r9, qword ptr [rbp - 0x78]
    r9 = v7904;

    // 0x1421d3ed1: mov r11, qword ptr [rbp - 0x50]
    r11 = v6250;

    // 0x1421d3ed5: or r9, r11
    r9 = v10633;

    // 0x1421d3ed8: mov r13, qword ptr [rbp - 0x48]
    r13 = v6329;

    // 0x1421d3edc: or r9, r13
    r9 = v10642;

    // 0x1421d3edf: add rdi, r8
    rdi = v10627;

    // 0x1421d3ee2: sub rsi, rdi
    rsi = v10576;

    // 0x1421d3ef7: sub r9, rdi
    r9 = v10673;

    // 0x1421d3efa: add r8, rsi
    r8 = v10667;

    // 0x1421d3efd: sub r9, rsi
    r9 = v10677;

    // 0x1421d3f00: add rcx, r8
    rcx = v10685;

    // 0x1421d3f03: sub rax, r8
    rax = v10615;

    // 0x1421d3f0b: add rcx, r9
    rcx = v10717;

    // 0x1421d3f0e: sub rax, r9
    rax = v10709;

    // 0x1421d3f16: add rax, rcx
    rax = v10721;

    // 0x1421d3f2b: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v5142;

    // 0x1421d3f32: add rcx, rdx
    rcx = v10755;

    // 0x1421d3f35: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v5096;

    // 0x1421d3f3c: sub rsi, rdx
    rsi = v10765;

    // 0x1421d3f3f: mov rdx, rsi
    rdx = v10767;

    // 0x1421d3f46: add rcx, rdx
    rcx = v10777;

    // 0x1421d3f49: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v5171;

    // 0x1421d3f50: sub rdi, rdx
    rdi = v10789;

    // 0x1421d3f53: sub rsi, rdx
    rsi = v10767;

    // 0x1421d3f56: mov rdx, rdi
    rdx = v10791;

    // 0x1421d3f5d: add rcx, rdx
    rcx = v10809;

    // 0x1421d3f60: sub rsi, rdx
    rsi = v10799;

    // 0x1421d3f63: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7929;

    // 0x1421d3f67: mov r11, r10
    r11 = v10524;

    // 0x1421d3f6a: or rdx, r10
    rdx = v10524;

    // 0x1421d3f71: add rsi, rcx
    rsi = v10813;

    // 0x1421d3f74: mov r14, qword ptr [rbp - 0xe0]
    r14 = v7835;

    // 0x1421d3f8f: mov r10, qword ptr [rbp - 0x1c8]
    r10 = v3222;

    // 0x1421d3f96: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10124;

    // 0x1421d3f9d: sub rdi, r10
    rdi = t303;

    // 0x1421d3fa0: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7316;

    // 0x1421d3fa7: or rdx, qword ptr [rbp - 0x178]
    rdx = t304;

    // 0x1421d3fae: setne dl
    rdx = t305;

    // 0x1421d3fb1: mov r9, qword ptr [rbp - 0x188]
    r9 = v6708;

    // 0x1421d3fb8: or r9, qword ptr [rbp - 0x190]
    r9 = t306;

    // 0x1421d3fbf: or dl, bl
    rdx = t307;

    // 0x1421d3fc1: or r9, qword ptr [rbp - 0xe8]
    r9 = t308;

    // 0x1421d3fc8: mov r12, qword ptr [rbp - 0x1d0]
    r12 = v2863;

    // 0x1421d3fcf: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v7686;

    // 0x1421d3fda: mov r9, qword ptr [rbp - 0xd8]
    r9 = v7973;

    // 0x1421d3fe6: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8885;

    // 0x1421d3ff2: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8956;

    // 0x1421d4001: mov r9, qword ptr [rbp - 0x10]
    r9 = v10530;

    // 0x1421d401d: setne al
    rax = t309;

    // 0x1421d4029: or al, r8b
    rax = t310;

    // 0x1421d402c: and al, cl
    rax = t311;

    // 0x1421d402e: and al, dl
    rax = t312;

    // 0x1421d4037: mov r9, r15
    r9 = v10625;

    // 0x1421d403d: movzx eax, al
    rax = t313;

    // 0x1421d4040: and eax, ecx
    rax = t314;

    // 0x1421d4042: or eax, r11d
    rax = t314;

    // 0x1421d4045: imul rax, rdi
    rax = t315;

    // 0x1421d4049: add rax, r10
    rax = t316;

    // 0x1421d406c: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3092;

    // 0x1421d4076: mov r8, qword ptr [rbp - 0x108]
    r8 = v5055;

    // 0x1421d408b: sub rax, rdx
    rax = v11137;

    // 0x1421d408e: mov r14, qword ptr [rbp - 0x50]
    r14 = v6250;

    // 0x1421d4096: add rax, rdx
    rax = v11133;

    // 0x1421d40a6: mov rcx, rax
    rcx = v11153;

    // 0x1421d40ac: mov rsi, rcx
    rsi = v11173;

    // 0x1421d40b5: mov r15, qword ptr [rbp - 0x78]
    r15 = v7904;

    // 0x1421d40bd: sub rcx, rdx
    rcx = v11173;

    // 0x1421d40ca: add rsi, rcx
    rsi = v11213;

    // 0x1421d40cd: add rax, rdi
    rax = v11121;

    // 0x1421d40d0: add rax, rdx
    rax = v11223;

    // 0x1421d40e0: mov r11, qword ptr [rbp - 0x18]
    r11 = v7203;

    // 0x1421d40e8: add rcx, rsi
    rcx = v11241;

    // 0x1421d4101: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2875;

    // 0x1421d4108: add rax, rcx
    rax = v11280;

    // 0x1421d410b: mov r10, qword ptr [rbp - 0x100]
    r10 = v5837;

    // 0x1421d412a: add rcx, qword ptr [rbp - 0xf0]
    rcx = t317;

    // 0x1421d4131: sub rcx, rdx
    rcx = v11314;

    // 0x1421d413e: add rsi, rcx
    rsi = t318;

    // 0x1421d4146: mov rcx, r10
    rcx = v11290;

    // 0x1421d414c: add rcx, rdx
    rcx = v11346;

    // 0x1421d414f: mov rdx, rcx
    rdx = v11354;

    // 0x1421d415f: add rcx, rsi
    rcx = v11366;

    // 0x1421d4182: add rdx, rcx
    rdx = v11399;

    // 0x1421d4185: imul rdx, r9
    rdx = v11401;

    // 0x1421d418c: mov rsi, r14
    rsi = v11147;

    // 0x1421d4193: sub rcx, rsi
    rcx = v11413;

    // 0x1421d4196: mov r10, rsi
    r10 = v11423;

    // 0x1421d41aa: sub rcx, rsi
    rcx = v11427;

    // 0x1421d41be: sub rcx, rdi
    rcx = v11451;

    // 0x1421d41c1: mov r8, r11
    r8 = v11249;

    // 0x1421d41c8: sub rcx, r8
    rcx = v11473;

    // 0x1421d41cb: mov r11, r8
    r11 = v11483;

    // 0x1421d41e3: sub rcx, r8
    rcx = v11487;

    // 0x1421d41fb: add rax, r10
    rax = v11533;

    // 0x1421d41fe: add rax, rsi
    rax = v11541;

    // 0x1421d4201: add rax, rdi
    rax = v11549;

    // 0x1421d4204: add rax, r11
    rax = v11557;

    // 0x1421d4207: add rax, r8
    rax = v11565;

    // 0x1421d420a: add rax, r9
    rax = v11573;

    // 0x1421d4224: pop rbp
    rbp = v2057;

    // 0x14040f19b: mov rsp, r12
    rsp = v10929;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10944;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10957;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v10970;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10983;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10741;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10844;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11091;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11639;

    // 0x14014ff7b: mov rax, rcx
    rax = v11633;

    // 0x14014ff88: mov r10, rsi
    r10 = v11767;

    // 0x14014ff8b: imul r10, r8
    r10 = t319;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11775;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t320;

    // 0x14014ff96: mov rcx, r10
    rcx = v11775;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t321;

    // 0x14014ff9d: shr rbx, cl
    rbx = t322;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11689;

    // 0x14014ffa3: xor rbx, r10
    rbx = t323;

    // 0x14014ffa6: imul rbx, r8
    rbx = t324;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t325;

    // 0x14014ffb1: or rax, r9
    rax = v11663;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t326;

    // 0x14014ffc9: neg rcx
    rcx = t327;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t328;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t329;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t330;

    // 0x14014fff8: imul rdx, rbx
    rdx = t331;

    // 0x140150003: sub r9, rdx
    r9 = t332;

    // 0x140150006: mov rdx, rax
    rdx = v11831;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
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
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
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
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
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
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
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

    // 0x1404074f2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141185d56: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141185d67: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421d2754: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421d2788: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeef358cb5797b5bf;

    // 0x1421d2791: mov dword ptr [rbp - 0x9c], edi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint32_t*)0x7fff001fed94 = 0x1;

    // 0x1421d27a3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeef358cb5797b5c0;

    // 0x1421d27aa: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2850;

    // 0x1421d27df: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x6c8034cdcec3985b;

    // 0x1421d27e2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1421d27f2: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x6c8034cdcec3985c;

    // 0x1421d27fc: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x1421d2854: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x84ac0d2410b0f643;

    // 0x1421d2857: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1421d2867: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x84ac0d2410b0f644;

    // 0x1421d286d: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x2c;
    *(uint8_t*)0x7fff001fedde = 0x66;
    *(uint8_t*)0x7fff001feddd = 0xdb;
    *(uint8_t*)0x7fff001feddc = 0xfa;
    *(uint8_t*)0x7fff001feddb = 0x20;
    *(uint8_t*)0x7fff001fedda = 0x9f;
    *(uint8_t*)0x7fff001fedd9 = 0x60;
    *(uint64_t*)0x7fff001fedd8 = v2794;

    // 0x1421d2871: mov qword ptr [rbp - 0x1d0], r8
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xee;
    *(uint64_t*)0x7fff001fec60 = v2863;

    // 0x1421d287b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x94;
    *(uint8_t*)0x7fff001fed0e = 0xdf;
    *(uint8_t*)0x7fff001fed0d = 0xcf;
    *(uint8_t*)0x7fff001fed0c = 0xa0;
    *(uint8_t*)0x7fff001fed0b = 0x65;
    *(uint8_t*)0x7fff001fed0a = 0xc1;
    *(uint8_t*)0x7fff001fed09 = 0xde;
    *(uint64_t*)0x7fff001fed08 = v3092;

    // 0x1421d2885: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3105;

    // 0x1421d288d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t417;
    *(uint8_t*)0x7fff001fedbe = t418;
    *(uint8_t*)0x7fff001fedbd = t419;
    *(uint8_t*)0x7fff001fedbc = t420;
    *(uint8_t*)0x7fff001fedbb = t421;
    *(uint8_t*)0x7fff001fedba = t422;
    *(uint8_t*)0x7fff001fedb9 = t423;
    *(uint64_t*)0x7fff001fedb8 = v3118;

    // 0x1421d2895: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t424;
    *(uint8_t*)0x7fff001fedc6 = t425;
    *(uint8_t*)0x7fff001fedc5 = t426;
    *(uint8_t*)0x7fff001fedc4 = t427;
    *(uint8_t*)0x7fff001fedc3 = t428;
    *(uint8_t*)0x7fff001fedc2 = t429;
    *(uint8_t*)0x7fff001fedc1 = t430;
    *(uint64_t*)0x7fff001fedc0 = v3131;

    // 0x1421d28a0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t431;
    *(uint8_t*)0x7fff001fed7e = t432;
    *(uint8_t*)0x7fff001fed7d = t433;
    *(uint8_t*)0x7fff001fed7c = t434;
    *(uint8_t*)0x7fff001fed7b = t435;
    *(uint8_t*)0x7fff001fed7a = t436;
    *(uint8_t*)0x7fff001fed79 = t437;
    *(uint64_t*)0x7fff001fed78 = v3144;

    // 0x1421d28ae: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3157;

    // 0x1421d28b9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t438;
    *(uint8_t*)0x7fff001feda6 = t439;
    *(uint8_t*)0x7fff001feda5 = t440;
    *(uint8_t*)0x7fff001feda4 = t441;
    *(uint8_t*)0x7fff001feda3 = t442;
    *(uint8_t*)0x7fff001feda2 = t443;
    *(uint8_t*)0x7fff001feda1 = t444;
    *(uint64_t*)0x7fff001feda0 = v3170;

    // 0x1421d28c7: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3183;

    // 0x1421d28d5: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t445;
    *(uint8_t*)0x7fff001fed76 = t446;
    *(uint8_t*)0x7fff001fed75 = t447;
    *(uint8_t*)0x7fff001fed74 = t448;
    *(uint8_t*)0x7fff001fed73 = t449;
    *(uint8_t*)0x7fff001fed72 = t450;
    *(uint8_t*)0x7fff001fed71 = t451;
    *(uint64_t*)0x7fff001fed70 = v3196;

    // 0x1421d28e3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t452;
    *(uint8_t*)0x7fff001fed6e = t453;
    *(uint8_t*)0x7fff001fed6d = t454;
    *(uint8_t*)0x7fff001fed6c = t455;
    *(uint8_t*)0x7fff001fed6b = t456;
    *(uint8_t*)0x7fff001fed6a = t457;
    *(uint8_t*)0x7fff001fed69 = t458;
    *(uint64_t*)0x7fff001fed68 = v3209;

    // 0x1421d28f1: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = t459;
    *(uint8_t*)0x7fff001fec6e = t460;
    *(uint8_t*)0x7fff001fec6d = t461;
    *(uint8_t*)0x7fff001fec6c = t462;
    *(uint8_t*)0x7fff001fec6b = t463;
    *(uint8_t*)0x7fff001fec6a = t464;
    *(uint8_t*)0x7fff001fec69 = t465;
    *(uint64_t*)0x7fff001fec68 = v3222;

    // 0x1421d290e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3248;

    // 0x1421d2919: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v2875;

    // 0x1421d294b: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d296e: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d297e: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d2a3d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4e991c9e7aa26495;

    // 0x1421d2a54: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v3309;

    // 0x1421d2a7a: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v3593;

    // 0x1421d2a93: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x481abfdde89268dc;

    // 0x1421d2ace: mov dword ptr [rbp - 0xa8], r11d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1421d2aeb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x46c90cba51072e34;

    // 0x1421d2afc: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1421d2b07: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3860;

    // 0x1421d2b23: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3886;

    // 0x1421d2bae: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4050;

    // 0x1421d2bca: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4094;

    // 0x1421d2c00: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x7fff001fec5f = 0xff;
    *(uint8_t*)0x7fff001fec5e = 0xff;
    *(uint8_t*)0x7fff001fec5d = 0xff;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0xff;
    *(uint8_t*)0x7fff001fec5a = 0xff;
    *(uint8_t*)0x7fff001fec59 = 0xff;
    *(uint64_t*)0x7fff001fec58 = v3440;

    // 0x1421d2c0e: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v4076;

    // 0x1421d2c27: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4205;

    // 0x1421d2c6e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d2c74: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v4309;

    // 0x1421d2c85: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4326;

    // 0x1421d2d77: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4526;

    // 0x1421d2de7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d2eed: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4e8ed9d9089c220e;

    // 0x1421d2ef6: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5055;

    // 0x1421d2f04: mov qword ptr [rbp - 0x1b8], r10
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v5073;

    // 0x1421d2f27: mov qword ptr [rbp - 0x1c0], r15
    *(uint8_t*)0x7fff001fec77 = t466;
    *(uint8_t*)0x7fff001fec76 = t467;
    *(uint8_t*)0x7fff001fec75 = t468;
    *(uint8_t*)0x7fff001fec74 = t469;
    *(uint8_t*)0x7fff001fec73 = t470;
    *(uint8_t*)0x7fff001fec72 = t471;
    *(uint8_t*)0x7fff001fec71 = t472;
    *(uint64_t*)0x7fff001fec70 = v5096;

    // 0x1421d2f50: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v5142;

    // 0x1421d2f63: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xff;
    *(uint8_t*)0x7fff001fec86 = 0xff;
    *(uint8_t*)0x7fff001fec85 = 0xff;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0xff;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xff;
    *(uint64_t*)0x7fff001fec80 = v5171;

    // 0x1421d2f6e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5190;

    // 0x1421d2ff0: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4755;

    // 0x1421d300f: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint64_t*)0x7fff001fed38 = v5375;

    // 0x1421d3019: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v5394;

    // 0x1421d30b7: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xf0;
    *(uint64_t*)0x7fff001fec90 = v5578;

    // 0x1421d3137: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x14;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint64_t*)0x7fff001fec98 = v5716;

    // 0x1421d3148: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3237;

    // 0x1421d3199: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x38;
    *(uint8_t*)0x7fff001fed36 = 0x45;
    *(uint8_t*)0x7fff001fed35 = 0xdb;
    *(uint8_t*)0x7fff001fed34 = 0x82;
    *(uint8_t*)0x7fff001fed33 = 0x10;
    *(uint8_t*)0x7fff001fed32 = 0x5f;
    *(uint8_t*)0x7fff001fed31 = 0xa9;
    *(uint64_t*)0x7fff001fed30 = v5837;

    // 0x1421d324f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x35;
    *(uint8_t*)0x7fff001fecce = 0x13;
    *(uint8_t*)0x7fff001feccd = 0x10;
    *(uint8_t*)0x7fff001feccc = 0xe1;
    *(uint8_t*)0x7fff001feccb = 0x3a;
    *(uint8_t*)0x7fff001fecca = 0xb3;
    *(uint8_t*)0x7fff001fecc9 = 0x20;
    *(uint64_t*)0x7fff001fecc8 = v6034;

    // 0x1421d32ba: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0xa3;
    *(uint8_t*)0x7fff001fecd6 = 0x54;
    *(uint8_t*)0x7fff001fecd5 = 0xbc;
    *(uint8_t*)0x7fff001fecd4 = 0x86;
    *(uint8_t*)0x7fff001fecd3 = 0x65;
    *(uint8_t*)0x7fff001fecd2 = 0xe7;
    *(uint8_t*)0x7fff001fecd1 = 0xbb;
    *(uint64_t*)0x7fff001fecd0 = v6154;

    // 0x1421d32db: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xec;
    *(uint8_t*)0x7fff001fecde = 0x74;
    *(uint8_t*)0x7fff001fecdd = 0xa0;
    *(uint8_t*)0x7fff001fecdc = 0x43;
    *(uint8_t*)0x7fff001fecdb = 0x93;
    *(uint8_t*)0x7fff001fecda = 0xbc;
    *(uint8_t*)0x7fff001fecd9 = 0x9e;
    *(uint64_t*)0x7fff001fecd8 = v6194;

    // 0x1421d32ed: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6216;

    // 0x1421d32f8: mov qword ptr [rbp - 0x180], r15
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6231;

    // 0x1421d3307: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6250;

    // 0x1421d330b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v5953;

    // 0x1421d333e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6329;

    // 0x1421d3420: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t473;
    *(uint8_t*)0x7fff001feca6 = t474;
    *(uint8_t*)0x7fff001feca5 = t475;
    *(uint8_t*)0x7fff001feca4 = t476;
    *(uint8_t*)0x7fff001feca3 = t477;
    *(uint8_t*)0x7fff001feca2 = t478;
    *(uint8_t*)0x7fff001feca1 = t479;
    *(uint64_t*)0x7fff001feca0 = v6586;

    // 0x1421d3441: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t480;
    *(uint8_t*)0x7fff001fed4e = t481;
    *(uint8_t*)0x7fff001fed4d = t482;
    *(uint8_t*)0x7fff001fed4c = t483;
    *(uint8_t*)0x7fff001fed4b = t484;
    *(uint8_t*)0x7fff001fed4a = t485;
    *(uint8_t*)0x7fff001fed49 = t486;
    *(uint64_t*)0x7fff001fed48 = v6626;

    // 0x1421d348a: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t487;
    *(uint8_t*)0x7fff001fecae = t488;
    *(uint8_t*)0x7fff001fecad = t489;
    *(uint8_t*)0x7fff001fecac = t490;
    *(uint8_t*)0x7fff001fecab = t491;
    *(uint8_t*)0x7fff001fecaa = t492;
    *(uint8_t*)0x7fff001feca9 = t493;
    *(uint64_t*)0x7fff001feca8 = v6708;

    // 0x1421d34a2: mov qword ptr [rbp - 0x148], r13
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6289;

    // 0x1421d34ad: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6756;

    // 0x1421d34b4: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6728;

    // 0x1421d34d2: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6800;

    // 0x1421d34f0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6837;

    // 0x1421d3520: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t494;
    *(uint8_t*)0x7fff001fed46 = t495;
    *(uint8_t*)0x7fff001fed45 = t496;
    *(uint8_t*)0x7fff001fed44 = t497;
    *(uint8_t*)0x7fff001fed43 = t498;
    *(uint8_t*)0x7fff001fed42 = t499;
    *(uint8_t*)0x7fff001fed41 = t500;
    *(uint64_t*)0x7fff001fed40 = v6904;

    // 0x1421d3607: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7172;

    // 0x1421d361a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7203;

    // 0x1421d3625: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t501;
    *(uint8_t*)0x7fff001fecbe = t502;
    *(uint8_t*)0x7fff001fecbd = t503;
    *(uint8_t*)0x7fff001fecbc = t504;
    *(uint8_t*)0x7fff001fecbb = t505;
    *(uint8_t*)0x7fff001fecba = t506;
    *(uint8_t*)0x7fff001fecb9 = t507;
    *(uint64_t*)0x7fff001fecb8 = v7220;

    // 0x1421d3674: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t508;
    *(uint8_t*)0x7fff001fecc6 = t509;
    *(uint8_t*)0x7fff001fecc5 = t510;
    *(uint8_t*)0x7fff001fecc4 = t511;
    *(uint8_t*)0x7fff001fecc3 = t512;
    *(uint8_t*)0x7fff001fecc2 = t513;
    *(uint8_t*)0x7fff001fecc1 = t514;
    *(uint64_t*)0x7fff001fecc0 = v7316;

    // 0x1421d3737: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7385;

    // 0x1421d3784: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7511;

    // 0x1421d378b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x57;
    *(uint8_t*)0x7fff001fed66 = 0x5c;
    *(uint8_t*)0x7fff001fed65 = 0xa;
    *(uint8_t*)0x7fff001fed64 = 0x80;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0x55;
    *(uint8_t*)0x7fff001fed61 = 0xa3;
    *(uint64_t*)0x7fff001fed60 = v7686;

    // 0x1421d37dc: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7753;

    // 0x1421d37f3: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x2c;
    *(uint8_t*)0x7fff001fed56 = 0x66;
    *(uint8_t*)0x7fff001fed55 = 0xdb;
    *(uint8_t*)0x7fff001fed54 = 0xfa;
    *(uint8_t*)0x7fff001fed53 = 0x20;
    *(uint8_t*)0x7fff001fed52 = 0x9f;
    *(uint8_t*)0x7fff001fed51 = 0x60;
    *(uint64_t*)0x7fff001fed50 = v7835;

    // 0x1421d381b: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7904;

    // 0x1421d382d: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7929;

    // 0x1421d383e: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7973;

    // 0x1421d388b: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8077;

    // 0x1421d3896: mov ecx, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x1421d389c: and ecx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1421d389e: add ecx, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1421d38a0: lea r11d, [r10 + rsi]
    *(bytes<0>*)<sym> = t518;

    // 0x1421d38aa: sub r11d, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x1421d38bb: and r9d, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x1421d38c3: mov esi, r10d
    *(bytes<0>*)<sym> = t515;

    // 0x1421d38c6: and esi, edx
    *(bytes<0>*)<sym> = t521;

    // 0x1421d38c8: and eax, edx
    *(bytes<0>*)<sym> = t522;

    // 0x1421d38ca: and r11d, edx
    *(bytes<0>*)<sym> = t523;

    // 0x1421d38db: mov r15d, ecx
    *(bytes<0>*)<sym> = t524;

    // 0x1421d38de: and r15d, edx
    *(bytes<0>*)<sym> = t525;

    // 0x1421d38e1: add ecx, edi
    *(bytes<0>*)<sym> = t526;

    // 0x1421d38e6: cmp esi, eax
    *(bytes<0>*)<sym> = t527;

    // 0x1421d38ee: cmp r11d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x1421d38f5: add ecx, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x1421d38fb: sub ecx, r9d
    *(bytes<0>*)<sym> = t530;

    // 0x1421d38fe: sub ecx, esi
    *(bytes<0>*)<sym> = t531;

    // 0x1421d3918: and ecx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x1421d391d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t533;
    *(uint8_t*)0x7fff001fee16 = t534;
    *(uint8_t*)0x7fff001fee15 = t535;
    *(uint8_t*)0x7fff001fee14 = t536;
    *(uint8_t*)0x7fff001fee13 = t537;
    *(uint8_t*)0x7fff001fee12 = t538;
    *(uint8_t*)0x7fff001fee11 = t539;
    *(uint64_t*)0x7fff001fee10 = v8323;

    // 0x1421d3926: and r14d, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x1421d3929: and r13d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x1421d3933: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t542;
    *(uint8_t*)0x7fff001fedc6 = t543;
    *(uint8_t*)0x7fff001fedc5 = t544;
    *(uint8_t*)0x7fff001fedc4 = t545;
    *(uint8_t*)0x7fff001fedc3 = t546;
    *(uint8_t*)0x7fff001fedc2 = t547;
    *(uint8_t*)0x7fff001fedc1 = t548;
    *(uint64_t*)0x7fff001fedc0 = v8363;

    // 0x1421d393e: mov ebx, eax
    *(bytes<0>*)<sym> = t549;

    // 0x1421d3940: and ebx, ecx
    *(bytes<0>*)<sym> = t550;

    // 0x1421d3942: mov dword ptr [rbp - 0x68], ebx
    *(uint8_t*)0x7fff001fedcb = t551;
    *(uint8_t*)0x7fff001fedca = t552;
    *(uint8_t*)0x7fff001fedc9 = t553;
    *(uint32_t*)0x7fff001fedc8 = v8393;

    // 0x1421d3945: add eax, r12d
    *(bytes<0>*)<sym> = t554;

    // 0x1421d394a: cmp r15d, r14d
    *(bytes<0>*)<sym> = t555;

    // 0x1421d3950: add edi, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x1421d3956: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t557;

    // 0x1421d3960: mov r12d, r15d
    *(bytes<0>*)<sym> = t558;

    // 0x1421d3963: and r12d, r8d
    *(bytes<0>*)<sym> = t559;

    // 0x1421d3966: or r12d, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x1421d396b: cmp r13d, r14d
    *(bytes<0>*)<sym> = t561;

    // 0x1421d3972: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = t562;

    // 0x1421d3975: add r9d, esi
    *(bytes<0>*)<sym> = t563;

    // 0x1421d3978: neg r9d
    *(bytes<0>*)<sym> = t564;

    // 0x1421d397e: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t565;

    // 0x1421d3989: mov r9d, r14d
    *(bytes<0>*)<sym> = t566;

    // 0x1421d398c: and r9d, esi
    *(bytes<0>*)<sym> = t567;

    // 0x1421d398f: or r9d, edi
    *(bytes<0>*)<sym> = t568;

    // 0x1421d3992: add eax, r12d
    *(bytes<0>*)<sym> = t569;

    // 0x1421d3998: sub eax, edx
    *(bytes<0>*)<sym> = t570;

    // 0x1421d399a: sub eax, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x1421d39c8: xor eax, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x1421d39d5: and ecx, r10d
    *(bytes<0>*)<sym> = t573;

    // 0x1421d39d8: xor ecx, eax
    *(bytes<0>*)<sym> = t574;

    // 0x1421d39df: and r13d, eax
    *(bytes<0>*)<sym> = t575;

    // 0x1421d39e2: and esi, eax
    *(bytes<0>*)<sym> = t576;

    // 0x1421d39e4: cmp dword ptr [rbp - 0x68], r13d
    *(bytes<0>*)<sym> = t577;

    // 0x1421d39f1: add r12d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t578;

    // 0x1421d39f5: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t579;

    // 0x1421d3a09: cmp esi, r13d
    *(bytes<0>*)<sym> = t580;

    // 0x1421d3a16: add r9d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t581;

    // 0x1421d3a1a: neg r9d
    *(bytes<0>*)<sym> = t582;

    // 0x1421d3a1d: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t583;

    // 0x1421d3a2f: movzx eax, cl
    *(bytes<0>*)<sym> = t584;
    *(bytes<0>*)<sym> = t585;

    // 0x1421d3a6a: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t586;
    *(uint8_t*)0x7fff001fed76 = t587;
    *(uint8_t*)0x7fff001fed75 = t588;
    *(uint8_t*)0x7fff001fed74 = t589;
    *(uint8_t*)0x7fff001fed73 = t590;
    *(uint8_t*)0x7fff001fed72 = t591;
    *(uint8_t*)0x7fff001fed71 = t592;
    *(uint64_t*)0x7fff001fed70 = v8885;

    // 0x1421d3a89: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8934;

    // 0x1421d3a94: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t593;
    *(uint8_t*)0x7fff001fed7e = t594;
    *(uint8_t*)0x7fff001fed7d = t595;
    *(uint8_t*)0x7fff001fed7c = t596;
    *(uint8_t*)0x7fff001fed7b = t597;
    *(uint8_t*)0x7fff001fed7a = t598;
    *(uint8_t*)0x7fff001fed79 = t599;
    *(uint64_t*)0x7fff001fed78 = v8956;

    // 0x1421d3aa8: or eax, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x1421d3aaa: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t600;

    // 0x1421d3ab4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8996;

    // 0x1421d3aca: mov dword ptr [rbp - 0x20], esi
    *(uint8_t*)0x7fff001fee13 = t601;
    *(uint8_t*)0x7fff001fee12 = t602;
    *(uint8_t*)0x7fff001fee11 = t603;
    *(uint32_t*)0x7fff001fee10 = v8989;

    // 0x1421d3acd: and r10d, eax
    *(bytes<0>*)<sym> = t604;

    // 0x1421d3ae8: lea r11d, [r8 + r9]
    *(bytes<0>*)<sym> = t605;

    // 0x1421d3aec: or r8d, r9d
    *(bytes<0>*)<sym> = t605;

    // 0x1421d3af1: cmp edi, r10d
    *(bytes<0>*)<sym> = t606;

    // 0x1421d3afa: cmp ecx, r10d
    *(bytes<0>*)<sym> = t606;

    // 0x1421d3b01: add r11d, esi
    *(bytes<0>*)<sym> = t607;

    // 0x1421d3b07: and r14d, eax
    *(bytes<0>*)<sym> = t608;

    // 0x1421d3b0a: sub r11d, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x1421d3b0d: sub r11d, edi
    *(bytes<0>*)<sym> = t610;

    // 0x1421d3b10: and eax, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x1421d3b2b: cmp ebx, r14d
    *(bytes<0>*)<sym> = t612;

    // 0x1421d3b31: add r9d, esi
    *(bytes<0>*)<sym> = t613;

    // 0x1421d3b34: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = t614;

    // 0x1421d3b45: cmp eax, r14d
    *(bytes<0>*)<sym> = t615;

    // 0x1421d3b4b: add r8d, edi
    *(bytes<0>*)<sym> = t616;

    // 0x1421d3b4e: neg r8d
    *(bytes<0>*)<sym> = t617;

    // 0x1421d3b51: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t618;

    // 0x1421d3b7a: movzx eax, r10b
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1421d3b8f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t621;
    *(uint8_t*)0x7fff001feda6 = t622;
    *(uint8_t*)0x7fff001feda5 = t623;
    *(uint8_t*)0x7fff001feda4 = t624;
    *(uint8_t*)0x7fff001feda3 = t625;
    *(uint8_t*)0x7fff001feda2 = t626;
    *(uint8_t*)0x7fff001feda1 = t627;
    *(uint64_t*)0x7fff001feda0 = v9366;

    // 0x1421d3bb1: and r8d, eax
    *(bytes<0>*)<sym> = t628;

    // 0x1421d3bde: lea r9d, [rsi + rdi]
    *(bytes<0>*)<sym> = t629;

    // 0x1421d3be2: or esi, edi
    *(bytes<0>*)<sym> = t629;

    // 0x1421d3be6: cmp ecx, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x1421d3bee: cmp r15d, r8d
    *(bytes<0>*)<sym> = t630;

    // 0x1421d3bf4: add r9d, eax
    *(bytes<0>*)<sym> = t631;

    // 0x1421d3bfa: and r10d, r13d
    *(bytes<0>*)<sym> = t632;

    // 0x1421d3bfd: sub r9d, esi
    *(bytes<0>*)<sym> = t633;

    // 0x1421d3c00: sub r9d, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x1421d3c03: and r13d, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x1421d3c21: cmp ebx, r10d
    *(bytes<0>*)<sym> = t636;

    // 0x1421d3c27: add edi, eax
    *(bytes<0>*)<sym> = t637;

    // 0x1421d3c29: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t638;

    // 0x1421d3c38: cmp r13d, r10d
    *(bytes<0>*)<sym> = t639;

    // 0x1421d3c3e: add esi, ecx
    *(bytes<0>*)<sym> = t640;

    // 0x1421d3c40: neg esi
    *(bytes<0>*)<sym> = t641;

    // 0x1421d3c42: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t642;

    // 0x1421d3c6a: movzx eax, r8b
    *(bytes<0>*)<sym> = t643;
    *(bytes<0>*)<sym> = t644;

    // 0x1421d3c72: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t645;
    *(uint8_t*)0x7fff001fedd6 = t646;
    *(uint8_t*)0x7fff001fedd5 = t647;
    *(uint8_t*)0x7fff001fedd4 = t648;
    *(uint8_t*)0x7fff001fedd3 = t649;
    *(uint8_t*)0x7fff001fedd2 = t650;
    *(uint8_t*)0x7fff001fedd1 = t651;
    *(uint64_t*)0x7fff001fedd0 = v9391;

    // 0x1421d3c93: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9789;

    // 0x1421d3ca1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t652;
    *(uint8_t*)0x7fff001fedce = t653;
    *(uint8_t*)0x7fff001fedcd = t654;
    *(uint8_t*)0x7fff001fedcc = t655;
    *(uint8_t*)0x7fff001fedcb = t656;
    *(uint8_t*)0x7fff001fedca = t657;
    *(uint8_t*)0x7fff001fedc9 = t658;
    *(uint64_t*)0x7fff001fedc8 = v9806;

    // 0x1421d3ca5: mov eax, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x1421d3cad: and eax, edx
    *(bytes<0>*)<sym> = t660;

    // 0x1421d3cb2: and edi, edx
    *(bytes<0>*)<sym> = t661;

    // 0x1421d3cc2: mov ebx, ecx
    *(bytes<0>*)<sym> = t662;

    // 0x1421d3cc4: and ebx, edx
    *(bytes<0>*)<sym> = t663;

    // 0x1421d3cd1: lea r8d, [rsi + rcx]
    *(bytes<0>*)<sym> = t662;

    // 0x1421d3cd5: or ecx, esi
    *(bytes<0>*)<sym> = t662;

    // 0x1421d3cda: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3ce5: cmp edx, edi
    *(bytes<0>*)<sym> = t664;

    // 0x1421d3cea: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = t665;

    // 0x1421d3cf6: sub r8d, eax
    *(bytes<0>*)<sym> = t666;

    // 0x1421d3d08: and edi, eax
    *(bytes<0>*)<sym> = t667;

    // 0x1421d3d0a: and r9d, eax
    *(bytes<0>*)<sym> = t668;

    // 0x1421d3d18: mov r8d, r10d
    *(bytes<0>*)<sym> = t669;

    // 0x1421d3d1b: and r8d, eax
    *(bytes<0>*)<sym> = t670;

    // 0x1421d3d1e: mov dword ptr [rbp - 0x20], r8d
    *(uint8_t*)0x7fff001fee13 = t671;
    *(uint8_t*)0x7fff001fee12 = t672;
    *(uint8_t*)0x7fff001fee11 = t673;
    *(uint32_t*)0x7fff001fee10 = v10022;

    // 0x1421d3d22: lea eax, [r12 + r10]
    *(bytes<0>*)<sym> = t669;

    // 0x1421d3d26: or r10d, r12d
    *(bytes<0>*)<sym> = t669;

    // 0x1421d3d2c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3d38: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3d4e: cmp r9d, edi
    *(bytes<0>*)<sym> = t674;

    // 0x1421d3d63: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10124;

    // 0x1421d3d83: mov qword ptr [r9 + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10141;

    // 0x1421d3d87: mov edi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t665;

    // 0x1421d3d8a: add ecx, edi
    *(bytes<0>*)<sym> = t675;

    // 0x1421d3d8c: neg ecx
    *(bytes<0>*)<sym> = t676;

    // 0x1421d3d90: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t677;

    // 0x1421d3da7: mov ecx, esi
    *(bytes<0>*)<sym> = t678;

    // 0x1421d3da9: and ecx, edi
    *(bytes<0>*)<sym> = t679;

    // 0x1421d3dab: or ecx, r14d
    *(bytes<0>*)<sym> = t680;

    // 0x1421d3db8: and edi, r9d
    *(bytes<0>*)<sym> = t681;

    // 0x1421d3dbe: sub eax, ecx
    *(bytes<0>*)<sym> = t682;

    // 0x1421d3dc0: and r9d, eax
    *(bytes<0>*)<sym> = t683;

    // 0x1421d3dc3: mov dword ptr [rbp - 0xf8], r9d
    *(uint8_t*)0x7fff001fed3b = t684;
    *(uint8_t*)0x7fff001fed3a = t685;
    *(uint8_t*)0x7fff001fed39 = t686;
    *(uint32_t*)0x7fff001fed38 = v10258;

    // 0x1421d3dd1: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t687;
    *(uint8_t*)0x7fff001fee26 = t688;
    *(uint8_t*)0x7fff001fee25 = t689;
    *(uint8_t*)0x7fff001fee24 = t690;
    *(uint8_t*)0x7fff001fee23 = t691;
    *(uint8_t*)0x7fff001fee22 = t692;
    *(uint8_t*)0x7fff001fee21 = t693;
    *(uint64_t*)0x7fff001fee20 = v10280;

    // 0x1421d3de8: mov edx, r9d
    *(bytes<0>*)<sym> = t694;

    // 0x1421d3df6: cmp dword ptr [rbp - 0x20], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3e06: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d3e17: cmp dword ptr [rbp - 0xf8], edi
    *(bytes<0>*)<sym> = t695;

    // 0x1421d3e27: add ecx, r10d
    *(bytes<0>*)<sym> = t696;

    // 0x1421d3e2a: neg ecx
    *(bytes<0>*)<sym> = t697;

    // 0x1421d3e2c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t698;

    // 0x1421d3e49: movzx eax, cl
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x1421d3e69: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t701;
    *(uint8_t*)0x7fff001fee26 = t702;
    *(uint8_t*)0x7fff001fee25 = t703;
    *(uint8_t*)0x7fff001fee24 = t704;
    *(uint8_t*)0x7fff001fee23 = t705;
    *(uint8_t*)0x7fff001fee22 = t706;
    *(uint8_t*)0x7fff001fee21 = t707;
    *(uint64_t*)0x7fff001fee20 = v10530;

    // 0x1421d3fd6: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x57;
    *(uint8_t*)0x7fff001fee46 = 0x5c;
    *(uint8_t*)0x7fff001fee45 = 0xa;
    *(uint8_t*)0x7fff001fee44 = 0x80;
    *(uint8_t*)0x7fff001fee43 = 0xff;
    *(uint8_t*)0x7fff001fee42 = 0x55;
    *(uint8_t*)0x7fff001fee41 = 0xa3;
    *(uint64_t*)0x7fff001fee40 = v10931;

    // 0x1421d3fe1: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v10944;

    // 0x1421d3fed: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t708;
    *(uint8_t*)0x7fff001fee76 = t709;
    *(uint8_t*)0x7fff001fee75 = t710;
    *(uint8_t*)0x7fff001fee74 = t711;
    *(uint8_t*)0x7fff001fee73 = t712;
    *(uint8_t*)0x7fff001fee72 = t713;
    *(uint8_t*)0x7fff001fee71 = t714;
    *(uint64_t*)0x7fff001fee70 = v10957;

    // 0x1421d3ff9: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t715;
    *(uint8_t*)0x7fff001feece = t716;
    *(uint8_t*)0x7fff001feecd = t717;
    *(uint8_t*)0x7fff001feecc = t718;
    *(uint8_t*)0x7fff001feecb = t719;
    *(uint8_t*)0x7fff001feeca = t720;
    *(uint8_t*)0x7fff001feec9 = t721;
    *(uint64_t*)0x7fff001feec8 = v10970;

    // 0x1421d4005: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t722;
    *(uint8_t*)0x7fff001fef2e = t723;
    *(uint8_t*)0x7fff001fef2d = t724;
    *(uint8_t*)0x7fff001fef2c = t725;
    *(uint8_t*)0x7fff001fef2b = t726;
    *(uint8_t*)0x7fff001fef2a = t727;
    *(uint8_t*)0x7fff001fef29 = t728;
    *(uint64_t*)0x7fff001fef28 = v10983;

    // 0x1421d400d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10741;

    // 0x1421d4015: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v10844;

    // 0x1421d403d: movzx eax, al
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x1421d4040: and eax, ecx
    *(bytes<0>*)<sym> = t731;

    // 0x1421d404c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v11091;

    // 0x1421d40eb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11255;

    // 0x1421d4162: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v11374;

    // 0x14040f19e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xf1;
    *(uint64_t*)0x7fff001fee38 = 0x14040f1a3;

    // 0x14040f1ab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xf1;
    *(uint64_t*)0x7fff001feff8 = 0x14040f1af;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t739;
    *(uint8_t*)0x7fff001feff6 = t740;
    *(uint8_t*)0x7fff001feff5 = t741;
    *(uint8_t*)0x7fff001feff4 = t742;
    *(uint8_t*)0x7fff001feff3 = t743;
    *(uint8_t*)0x7fff001feff2 = t744;
    *(uint8_t*)0x7fff001feff1 = t745;
    *(uint64_t*)0x7fff001feff0 = v11645;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t746;
    *(uint8_t*)0x7fff001fefee = t747;
    *(uint8_t*)0x7fff001fefed = t748;
    *(uint8_t*)0x7fff001fefec = t749;
    *(uint8_t*)0x7fff001fefeb = t750;
    *(uint8_t*)0x7fff001fefea = t751;
    *(uint8_t*)0x7fff001fefe9 = t752;
    *(uint64_t*)0x7fff001fefe8 = v11653;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t753;
    *(uint8_t*)0x7fff001fefe6 = t754;
    *(uint8_t*)0x7fff001fefe5 = t755;
    *(uint8_t*)0x7fff001fefe4 = t756;
    *(uint8_t*)0x7fff001fefe3 = t757;
    *(uint8_t*)0x7fff001fefe2 = t758;
    *(uint8_t*)0x7fff001fefe1 = t759;
    *(uint64_t*)0x7fff001fefe0 = v11685;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v11683;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;
```
