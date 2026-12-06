# Devirtualized pseudocode — chain driver_140413688

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140413688` |
| seed | `0xb2922c700dcf1e35` |
| insns_emulated | `4000` |
| expected_insns | `7250` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140784622` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3563 |
| raw mem_writes | 2948 |
| stmts after lifting | 6510 |
| constant-only writes before fold | 4283 |
| constant-only writes after fold  | 4283 |
| byte-stores coalesced | 298 |
| stmts killed by DCE | 3178 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feb20
   rip = 0x140784626
```

## CSE common sub-expressions

```
    t1 = (v5220 ^ v5216)
    t2 = (v5222 * v5216)
    t3 = (v5233 >> 0x3c)
    t4 = (v5242 >> 0x20)
    t5 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
    t6 = (v5251 ^ v5229)
    t7 = (v5268 * v5216)
    t8 = (v5281 ^ v5279)
    t9 = (v5283 * v5279)
   t10 = (v5294 >> 0x3c)
   t11 = (v5303 >> 0x20)
   t12 = (v5305 >> (zext<64>(extract<7:0>(v5296)) & 0x3f))
   t13 = (v5312 ^ v5290)
   t14 = (v5319 * v5279)
   t15 = (v5275 ^ v5326)
   t16 = (v5339 ^ v5337)
   t17 = (v5341 * v5337)
   t18 = (v5352 >> 0x3c)
   t19 = (v5361 >> 0x20)
   t20 = (v5363 >> (zext<64>(extract<7:0>(v5354)) & 0x3f))
   t21 = (v5377 ^ v5330)
   t22 = (v5370 ^ v5348)
   t23 = (v5386 * v5337)
   t24 = (v5393 ^ v5326)
   t25 = (v5404 ^ v5397)
   t26 = (v5406 | v5379)
   t27 = (v5422 ^ v5420)
   t28 = (v5424 * v5420)
   t29 = (v5435 >> 0x3c)
   t30 = (v5444 >> 0x20)
   t31 = (v5446 >> (zext<64>(extract<7:0>(v5437)) & 0x3f))
   t32 = (v5453 ^ v5431)
   t33 = (v5460 * v5420)
   t34 = (v5467 ^ v5326)
   t35 = (v5478 ^ v5471)
   t36 = (v5480 | v5413)
   t37 = concat(0x0, ((v5527 == 1) ? 0x1 : 0x0))
   t38 = (v5218 ^ v5538)
   t39 = (v5540 * v5538)
   t40 = (v5551 >> 0x3c)
   t41 = (v5560 >> 0x20)
   t42 = (v5562 >> (zext<64>(extract<7:0>(v5553)) & 0x3f))
   t43 = (v5569 ^ v5547)
   t44 = (v5576 * v5538)
   t45 = (v5583 ^ v5326)
   t46 = (v5638 + v5630)
   t47 = (v5901 + v5893)
   t48 = (v6330 * v6332)
   t49 = (v6377 * v6394)
   t50 = (v6539 * v6332)
   t51 = (v6332 * v6545)
   t52 = (v6664 * v2990)
   t53 = (v6695 * v6701)
   t54 = (v6766 * v3016)
   t55 = (v7011 * v3055)
   t56 = (v7042 * v7048)
   t57 = (v11546 * v10697)
   t58 = zext<?>(v11552)
   t59 = zext<?>(v11572)
   t60 = (v11607 >> 0x1d)
   t61 = zext<?>(v11638)
   t62 = zext<?>(v11648)
   t63 = (v11678 >> 0x1e)
   t64 = zext<?>(v11687)
   t65 = concat(0x0, (((~(v11706) & ~(v11710)) == 1) ? 0x1 : 0x0))
   t66 = (v11548 >> 0x3b)
   t67 = zext<?>(v11756)
   t68 = zext<?>(v11767)
   t69 = zext<?>(v11804)
   t70 = (v11819 << 0x1e)
   t71 = (v11731 >> 0x3c)
   t72 = concat(0x0, (((~(v11844) & ~(v11848)) == 1) ? 0x1 : 0x0))
   t73 = zext<?>(v11852)
   t74 = concat(extract<63:8>(v11853), ((v11866 == 1) ? 0x1 : 0x0))
   t75 = concat(0x0, ((((~(v11706) & ~(v11710)) == 1) ? 0x1 : 0x0) & ((v11866 == 1) ? 0x1 : 0x0)))
   t76 = concat(0x0, (((((~(v11706) & ~(v11710)) == 1) ? 0x1 : 0x0) & ((v11866 == 1) ? 0x1 : 0x0)) | (((~(v11844) & ~(v11848)) == 1) ? 0x1 : 0x0)))
   t77 = concat(extract<63:8>(v11853), 0x0)
   t78 = concat(extract<63:8>(v11941), (extract<7:0>(v11941) + (((((~(v11706) & ~(v11710)) == 1) ? 0x1 : 0x0) & ((v11866 == 1) ? 0x1 : 0x0)) | (((~(v11844) & ~(v11848)) == 1) ? 0x1 : 0x0))))
   t79 = (v11965 + v11821)
   t80 = zext<?>(v11970)
   t81 = (v11971 << 0x3c)
   t82 = (v11967 & v11991)
   t83 = (v11993 | v11984)
   t84 = (v14940 * v10632)
   t85 = zext<?>(v15713)
   t86 = (v15783 << 0x1e)
   t87 = (v15714 | v15793)
   t88 = zext<?>(v15836)
   t89 = concat(extract<63:8>(v15910), v11969)
   t90 = zext<?>(v15928)
   t91 = (v15929 << 0x3c)
   t92 = (v15938 & v15602)
   t93 = (v15940 | v15931)
   t94 = (v15956 ^ v15954)
   t95 = (v15960 * v15954)
   t96 = (v15971 >> 0x3c)
   t97 = (v15980 >> 0x20)
   t98 = (v15982 >> (zext<64>(extract<7:0>(v15973)) & 0x3f))
   t99 = (v15989 ^ v15967)
  t100 = (v16007 ^ v16005)
  t101 = (v16009 * v16005)
  t102 = (v16020 >> 0x3c)
  t103 = (v16029 >> 0x20)
  t104 = (v16031 >> (zext<64>(extract<7:0>(v16022)) & 0x3f))
  t105 = (v16003 * v15954)
  t106 = (v16038 ^ v16016)
  t107 = (v16049 * v16005)
  t108 = (v16056 ^ v16045)
  t109 = concat(0x0, ((v16082 == 1) ? 0x1 : 0x0))
  t110 = (v16088 ^ v16086)
  t111 = (v16101 * v16086)
  t112 = (v16112 >> 0x3c)
  t113 = (v16121 >> 0x20)
  t114 = (v16123 >> (zext<64>(extract<7:0>(v16114)) & 0x3f))
  t115 = (v16130 ^ v16108)
  t116 = (v16137 * v16086)
  t117 = (v16144 ^ v16045)
  t118 = concat(0x0, ((v16183 == 1) ? 0x1 : 0x0))
  t119 = (v16189 ^ v16187)
  t120 = (v16191 * v16187)
  t121 = (v16202 >> 0x3c)
  t122 = (v16211 >> 0x20)
  t123 = (v16213 >> (zext<64>(extract<7:0>(v16204)) & 0x3f))
  t124 = (v16220 ^ v16198)
  t125 = (v16227 * v16187)
  t126 = (v16234 ^ v16155)
  t127 = concat(0x0, ((v16260 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v16275)
  t129 = zext<?>(v16320)
  t130 = zext<?>(v16328)
  t131 = (v16347 * v16329)
  t132 = (v16310 + v16349)
  t133 = zext<?>(v17072)
  t134 = zext<?>(v17077)
  t135 = zext<?>(v17085)
  t136 = zext<?>(v17110)
  t137 = (v17118 >> 0x18)
  t138 = zext<?>(v17129)
  t139 = zext<?>(v17143)
  t140 = zext<?>(v17213)
  t141 = (v17214 << 0x18)
  t142 = (v17111 | v17218)
  t143 = zext<?>(v17240)
  t144 = (v17248 >> 0x30)
  t145 = zext<?>(v17371)
  t146 = (v17380 << 0x30)
  t147 = (v17225 & v17395)
  t148 = (v17397 | v17388)
  t149 = (v17413 ^ v17411)
  t150 = (v17417 * v17411)
  t151 = (v17428 >> 0x3c)
  t152 = (v17437 >> 0x20)
  t153 = (v17439 >> (zext<64>(extract<7:0>(v17430)) & 0x3f))
  t154 = (v17455 ^ v17453)
  t155 = (v17457 * v17453)
  t156 = (v17468 >> 0x3c)
  t157 = (v17477 >> 0x20)
  t158 = (v17479 >> (zext<64>(extract<7:0>(v17470)) & 0x3f))
  t159 = (v17446 ^ v17424)
  t160 = (v17493 * v17411)
  t161 = (v17486 ^ v17464)
  t162 = (v17550 * v17453)
  t163 = (v17500 ^ v17557)
  t164 = -(v17658)
  t165 = (v17681 - v17623)
  t166 = (v17902 ^ v17900)
  t167 = (v17904 * v17900)
  t168 = (v17915 >> 0x3c)
  t169 = (v17924 >> 0x20)
  t170 = (v17926 >> (zext<64>(extract<7:0>(v17917)) & 0x3f))
  t171 = (v17933 ^ v17911)
  t172 = (v17940 * v17900)
  t173 = (v17947 ^ v17557)
  t174 = (v17958 ^ v17951)
  t175 = concat(0x0, ((v17972 == 1) ? 0x1 : 0x0))
  t176 = (v17989 ^ v17987)
  t177 = (v18002 * v17987)
  t178 = (v18013 >> 0x3c)
  t179 = (v18022 >> 0x20)
  t180 = (v18024 >> (zext<64>(extract<7:0>(v18015)) & 0x3f))
  t181 = (v18031 ^ v18009)
  t182 = (v18038 * v17987)
  t183 = (v18045 ^ v17557)
  t184 = (v18058 ^ v18056)
  t185 = (v18060 * v18056)
  t186 = (v18071 >> 0x3c)
  t187 = (v18080 >> 0x20)
  t188 = (v18082 >> (zext<64>(extract<7:0>(v18073)) & 0x3f))
  t189 = (v18096 ^ v18049)
  t190 = (v18089 ^ v18067)
  t191 = (v18105 * v18056)
  t192 = (v18112 ^ v17557)
  t193 = (v18123 ^ v18116)
  t194 = (v18125 | v18098)
  t195 = (v17967 | v18132)
  t196 = concat(0x0, ((v18162 == 0) ? 0x1 : 0x0))
  t197 = zext<?>(v18166)
  t198 = (v17683 * v18529)
  t199 = (v18551 - v18547)
  t200 = (v18276 + v18553)
  t201 = (v18658 - v17623)
  t202 = (v18684 - v18547)
  t203 = (v18748 + v18694)
  t204 = (v19021 ^ v19019)
  t205 = (v19023 * v19019)
  t206 = (v19034 >> 0x3c)
  t207 = (v19043 >> 0x20)
  t208 = (v19045 >> (zext<64>(extract<7:0>(v19036)) & 0x3f))
  t209 = (v19052 ^ v19030)
  t210 = (v19059 * v19019)
  t211 = (v19066 ^ v16045)
  t212 = (v19151 + v19143)
  t213 = (v19178 + v19077)
  t214 = (v19194 + v19186)
  t215 = (v19229 + v19221)
  t216 = (v18547 + (v10541 + v17623))
  t217 = (v19279 + v19271)
  t218 = (v19314 - v19335)
  t219 = (v19370 + v19363)
  t220 = -(v19335)
  t221 = (v19438 ^ v19434)
  t222 = (v19440 * v19434)
  t223 = (v19451 >> 0x3c)
  t224 = (v19460 >> 0x20)
  t225 = (v19462 >> (zext<64>(extract<7:0>(v19453)) & 0x3f))
  t226 = (v19436 ^ v19484)
  t227 = (v19486 * v19484)
  t228 = (v19497 >> 0x3c)
  t229 = (v19506 >> 0x20)
  t230 = (v19508 >> (zext<64>(extract<7:0>(v19499)) & 0x3f))
  t231 = (v19469 ^ v19447)
  t232 = (v19522 * v19434)
  t233 = (v19515 ^ v19493)
  t234 = (v19533 * v19484)
  t235 = (v19540 ^ v19529)
  t236 = zext<?>(v19551)
  t237 = concat(extract<63:8>(v19552), (extract<7:0>(v19544) ^ 0xae))
  t238 = concat(extract<63:8>(v19552), ((extract<7:0>(v19544) ^ 0xae) + 0x96))
  t239 = (v19569 ^ v19544)
  t240 = (v19591 + v19571)
  t241 = (0x3 + zext<?>(v19595))
  t242 = zext<?>(v19622)
  t243 = (v19593 & v19657)
  t244 = (v19771 * v19773)
  t245 = (v19814 * v19773)
  t246 = (v19773 * v19792)
  t247 = (v19903 + v19921)
  t248 = (v19949 + v19941)
  t249 = zext<?>(v20049)
  t250 = concat(extract<63:8>(v20050), (extract<7:0>(v19578) ^ 0xe1))
  t251 = concat(extract<63:8>(v20050), ((extract<7:0>(v19578) ^ 0xe1) + 0x56))
  t252 = concat(0x0, ((extract<7:0>(v19578) ^ 0xe1) + 0x56))
  t253 = zext<?>(v20076)
  t254 = concat(extract<63:8>(v20077), 0x0)
  t255 = zext<?>(v20107)
  t256 = concat(extract<63:8>(v20108), (((extract<7:0>(v19578) ^ 0xe1) + 0x56) & 0x7))
  t257 = concat(extract<63:8>(v20079), (((extract<7:0>(v19578) ^ 0xe1) + 0x56) & 0x7))
  t258 = concat(extract<63:8>(v20050), (((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3))
  t259 = zext<?>(v20131)
  t260 = concat(extract<63:8>(v20132), ((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) & 0x7))
  t261 = concat(extract<63:8>(v19476), 0x0)
  t262 = zext<?>(v20160)
  t263 = zext<?>(v20163)
  t264 = concat(extract<63:8>(v20173), (extract<7:0>((v20124 + v20161)) & 0x7))
  t265 = concat(extract<63:8>(v20079), (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0))
  t266 = concat(extract<63:8>(v20050), ((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) + (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0)))
  t267 = concat(extract<63:8>(v20164), (extract<7:0>((v20124 + v20161)) - ((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) + (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0))))
  t268 = zext<?>(v20215)
  t269 = concat(extract<63:8>(v20164), ((extract<7:0>((v20124 + v20161)) - ((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) + (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0))) << 0x3))
  t270 = concat(extract<63:8>(v20216), ((extract<7:0>((v20124 + v20161)) - ((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) + (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0))) & 0x7))
  t271 = concat(extract<63:8>(v20077), (((~(v20241) & ~(v20245)) == 1) ? 0x1 : 0x0))
  t272 = concat(extract<63:8>(v20132), 0x1)
  t273 = concat(extract<63:8>(v20132), 0x0)
  t274 = concat(extract<63:8>(v20132), (((~(v20241) & ~(v20245)) == 1) ? 0x1 : 0x0))
  t275 = concat(extract<63:8>(v20173), (((~(v20274) & ~(v20278)) == 1) ? 0x1 : 0x0))
  t276 = concat(extract<63:8>(v20050), ((v20287 == 1) ? 0x1 : 0x0))
  t277 = concat(extract<63:8>(v20050), (((v20287 == 1) ? 0x1 : 0x0) & (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0)))
  t278 = concat(extract<63:8>(v20050), ((((v20287 == 1) ? 0x1 : 0x0) & (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0)) | (((~(v20274) & ~(v20278)) == 1) ? 0x1 : 0x0)))
  t279 = concat(extract<63:8>(v20132), ((((~(v20241) & ~(v20245)) == 1) ? 0x1 : 0x0) - ((((v20287 == 1) ? 0x1 : 0x0) & (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0)) | (((~(v20274) & ~(v20278)) == 1) ? 0x1 : 0x0))))
  t280 = concat(extract<63:8>(v20132), (((((~(v20241) & ~(v20245)) == 1) ? 0x1 : 0x0) - ((((v20287 == 1) ? 0x1 : 0x0) & (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0)) | (((~(v20274) & ~(v20278)) == 1) ? 0x1 : 0x0))) << 0x6))
  t281 = concat(extract<63:8>(v20164), (((extract<7:0>((v20124 + v20161)) - ((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) + (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0))) << 0x3) & 0x3f))
  t282 = concat(extract<63:8>(v20164), ((((extract<7:0>((v20124 + v20161)) - ((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) + (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0))) << 0x3) & 0x3f) | (((((~(v20241) & ~(v20245)) == 1) ? 0x1 : 0x0) - ((((v20287 == 1) ? 0x1 : 0x0) & (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0)) | (((~(v20274) & ~(v20278)) == 1) ? 0x1 : 0x0))) << 0x6)))
  t283 = concat(extract<63:8>(v20334), (extract<7:0>(v20334) ^ 0xb1))
  t284 = concat(extract<63:8>(v20334), ((extract<7:0>(v20334) ^ 0xb1) + 0x67))
  t285 = zext<?>(v20360)
  t286 = (v20945 * v10593)
  t287 = concat(0x0, ((v21017 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v21023)
  t289 = (v21050 ^ v21046)
  t290 = (v21052 * v21046)
  t291 = (v21063 >> 0x3c)
  t292 = (v21072 >> 0x20)
  t293 = (v21074 >> (zext<64>(extract<7:0>(v21065)) & 0x3f))
  t294 = (v21081 ^ v21059)
  t295 = (v21048 ^ v21095)
  t296 = (v21097 * v21095)
  t297 = (v21108 >> 0x3c)
  t298 = (v21117 >> 0x20)
  t299 = (v21119 >> (zext<64>(extract<7:0>(v21110)) & 0x3f))
  t300 = (v21088 * v21046)
  t301 = (v21126 ^ v21104)
  t302 = (v21148 * v21095)
  t303 = (v21133 ^ v21155)
  t304 = (v21188 ^ v21170)
  t305 = (v21197 + v21190)
  t306 = (v21224 >> 0x26)
  t307 = zext<?>(v21244)
  t308 = (v21199 & v21259)
  t309 = (v22401 ^ v21170)
  t310 = (v22410 + v22403)
  t311 = (v22420 >> 0x26)
  t312 = (v22458 & v22460)
  t313 = zext<?>(v22492)
  t314 = concat(extract<63:8>(v22500), (extract<7:0>(v22492) ^ 0x1e))
  t315 = concat(extract<63:8>(v22500), ((extract<7:0>(v22492) ^ 0x1e) + 0xd))
  t316 = concat(0x0, ((extract<7:0>(v22492) ^ 0x1e) + 0xd))
  t317 = zext<?>(v22550)
  t318 = concat(extract<63:8>(v22551), 0x0)
  t319 = zext<?>(v22595)
  t320 = concat(extract<63:8>(v22596), (((extract<7:0>(v22492) ^ 0x1e) + 0xd) & 0x1f))
  t321 = concat(extract<63:8>(v22553), (((extract<7:0>(v22492) ^ 0x1e) + 0xd) & 0x1f))
  t322 = concat(0x0, (((~(v22618) & ~(v22622)) == 1) ? 0x1 : 0x0))
  t323 = concat(0x0, ((((~(v22618) & ~(v22622)) == 1) ? 0x1 : 0x0) - zext<?>(v22635)))
  t324 = concat(0x0, (((((~(v22618) & ~(v22622)) == 1) ? 0x1 : 0x0) - zext<?>(v22635)) << 0x5))
  t325 = concat(extract<63:8>(v22663), (extract<7:0>(v22492) ^ 0xec))
  t326 = zext<?>(v22692)
  t327 = zext<?>(v23181)
  t328 = concat(extract<63:8>(v23182), 0x0)
  t329 = concat(extract<63:8>(v23191), (((extract<7:0>(v22492) ^ 0x1e) + 0xd) & 0x1f))
  t330 = concat(0xffff, -(zext<?>(v23260)))
  t331 = concat(0xffff, (-(zext<?>(v23260)) << 0x5))
  t332 = zext<?>(v23299)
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
  t417 = extract<63:56>(v2794)
  t418 = extract<55:48>(v2794)
  t419 = extract<47:40>(v2794)
  t420 = extract<39:32>(v2794)
  t421 = extract<31:24>(v2794)
  t422 = extract<23:16>(v2794)
  t423 = extract<15:8>(v2794)
  t424 = extract<63:56>(v2964)
  t425 = extract<55:48>(v2964)
  t426 = extract<47:40>(v2964)
  t427 = extract<39:32>(v2964)
  t428 = extract<31:24>(v2964)
  t429 = extract<23:16>(v2964)
  t430 = extract<15:8>(v2964)
  t431 = extract<63:56>(v2990)
  t432 = extract<55:48>(v2990)
  t433 = extract<47:40>(v2990)
  t434 = extract<39:32>(v2990)
  t435 = extract<31:24>(v2990)
  t436 = extract<23:16>(v2990)
  t437 = extract<15:8>(v2990)
  t438 = extract<63:56>(v3003)
  t439 = extract<55:48>(v3003)
  t440 = extract<47:40>(v3003)
  t441 = extract<39:32>(v3003)
  t442 = extract<31:24>(v3003)
  t443 = extract<23:16>(v3003)
  t444 = extract<15:8>(v3003)
  t445 = extract<63:56>(v3016)
  t446 = extract<55:48>(v3016)
  t447 = extract<47:40>(v3016)
  t448 = extract<39:32>(v3016)
  t449 = extract<31:24>(v3016)
  t450 = extract<23:16>(v3016)
  t451 = extract<15:8>(v3016)
  t452 = extract<63:56>(v3055)
  t453 = extract<55:48>(v3055)
  t454 = extract<47:40>(v3055)
  t455 = extract<39:32>(v3055)
  t456 = extract<31:24>(v3055)
  t457 = extract<23:16>(v3055)
  t458 = extract<15:8>(v3055)
  t459 = extract<63:56>(v3068)
  t460 = extract<55:48>(v3068)
  t461 = extract<47:40>(v3068)
  t462 = extract<39:32>(v3068)
  t463 = extract<31:24>(v3068)
  t464 = extract<23:16>(v3068)
  t465 = extract<15:8>(v3068)
  t466 = extract<63:56>(v3081)
  t467 = extract<55:48>(v3081)
  t468 = extract<47:40>(v3081)
  t469 = extract<39:32>(v3081)
  t470 = extract<31:24>(v3081)
  t471 = extract<23:16>(v3081)
  t472 = extract<15:8>(v3081)
  t473 = extract<63:56>(v6019)
  t474 = extract<55:48>(v6019)
  t475 = extract<47:40>(v6019)
  t476 = extract<39:32>(v6019)
  t477 = extract<31:24>(v6019)
  t478 = extract<23:16>(v6019)
  t479 = extract<15:8>(v6019)
  t480 = extract<63:56>(v6595)
  t481 = extract<55:48>(v6595)
  t482 = extract<47:40>(v6595)
  t483 = extract<39:32>(v6595)
  t484 = extract<31:24>(v6595)
  t485 = extract<23:16>(v6595)
  t486 = extract<15:8>(v6595)
  t487 = extract<63:56>(v6672)
  t488 = extract<55:48>(v6672)
  t489 = extract<47:40>(v6672)
  t490 = extract<39:32>(v6672)
  t491 = extract<31:24>(v6672)
  t492 = extract<23:16>(v6672)
  t493 = extract<15:8>(v6672)
  t494 = extract<63:56>(v7019)
  t495 = extract<55:48>(v7019)
  t496 = extract<47:40>(v7019)
  t497 = extract<39:32>(v7019)
  t498 = extract<31:24>(v7019)
  t499 = extract<23:16>(v7019)
  t500 = extract<15:8>(v7019)
  t501 = extract<63:56>(v7129)
  t502 = extract<55:48>(v7129)
  t503 = extract<47:40>(v7129)
  t504 = extract<39:32>(v7129)
  t505 = extract<31:24>(v7129)
  t506 = extract<23:16>(v7129)
  t507 = extract<15:8>(v7129)
  t508 = extract<63:56>(v7255)
  t509 = extract<55:48>(v7255)
  t510 = extract<47:40>(v7255)
  t511 = extract<39:32>(v7255)
  t512 = extract<31:24>(v7255)
  t513 = extract<23:16>(v7255)
  t514 = extract<15:8>(v7255)
  t515 = extract<63:56>(v10554)
  t516 = extract<55:48>(v10554)
  t517 = extract<47:40>(v10554)
  t518 = extract<39:32>(v10554)
  t519 = extract<31:24>(v10554)
  t520 = extract<23:16>(v10554)
  t521 = extract<15:8>(v10554)
  t522 = extract<63:56>(v10567)
  t523 = extract<55:48>(v10567)
  t524 = extract<47:40>(v10567)
  t525 = extract<39:32>(v10567)
  t526 = extract<31:24>(v10567)
  t527 = extract<23:16>(v10567)
  t528 = extract<15:8>(v10567)
  t529 = extract<63:56>(v10593)
  t530 = extract<55:48>(v10593)
  t531 = extract<47:40>(v10593)
  t532 = extract<39:32>(v10593)
  t533 = extract<31:24>(v10593)
  t534 = extract<23:16>(v10593)
  t535 = extract<15:8>(v10593)
  t536 = extract<63:56>(v10619)
  t537 = extract<55:48>(v10619)
  t538 = extract<47:40>(v10619)
  t539 = extract<39:32>(v10619)
  t540 = extract<31:24>(v10619)
  t541 = extract<23:16>(v10619)
  t542 = extract<15:8>(v10619)
  t543 = extract<63:56>(v10632)
  t544 = extract<55:48>(v10632)
  t545 = extract<47:40>(v10632)
  t546 = extract<39:32>(v10632)
  t547 = extract<31:24>(v10632)
  t548 = extract<23:16>(v10632)
  t549 = extract<15:8>(v10632)
  t550 = extract<63:56>(v10658)
  t551 = extract<55:48>(v10658)
  t552 = extract<47:40>(v10658)
  t553 = extract<39:32>(v10658)
  t554 = extract<31:24>(v10658)
  t555 = extract<23:16>(v10658)
  t556 = extract<15:8>(v10658)
  t557 = extract<63:56>(v10684)
  t558 = extract<55:48>(v10684)
  t559 = extract<47:40>(v10684)
  t560 = extract<39:32>(v10684)
  t561 = extract<31:24>(v10684)
  t562 = extract<23:16>(v10684)
  t563 = extract<15:8>(v10684)
  t564 = extract<63:56>(v10697)
  t565 = extract<55:48>(v10697)
  t566 = extract<47:40>(v10697)
  t567 = extract<39:32>(v10697)
  t568 = extract<31:24>(v10697)
  t569 = extract<23:16>(v10697)
  t570 = extract<15:8>(v10697)
  t571 = extract<31:0>(v11548)
  t572 = extract<63:56>(v11577)
  t573 = extract<55:48>(v11577)
  t574 = extract<47:40>(v11577)
  t575 = extract<39:32>(v11577)
  t576 = extract<31:24>(v11548)
  t577 = extract<23:16>(v11548)
  t578 = extract<15:8>(v11548)
  t579 = (v11572 & 0x3fffffff)
  t580 = extract<63:56>(v11649)
  t581 = extract<55:48>(v11649)
  t582 = extract<47:40>(v11649)
  t583 = extract<39:32>(v11649)
  t584 = extract<31:24>(v11648)
  t585 = extract<23:16>(v11648)
  t586 = extract<15:8>(v11648)
  t587 = extract<31:0>(v11680)
  t588 = -(v11638)
  t589 = (v11687 + extract<31:0>(v11712))
  t590 = (v11756 & 0x3fffffff)
  t591 = extract<63:56>(v11783)
  t592 = extract<55:48>(v11783)
  t593 = extract<47:40>(v11783)
  t594 = extract<39:32>(v11783)
  t595 = extract<31:24>(v11756)
  t596 = extract<23:16>(v11756)
  t597 = extract<15:8>(v11756)
  t598 = extract<31:24>(v11804)
  t599 = extract<23:16>(v11804)
  t600 = extract<15:8>(v11804)
  t601 = -(v11767)
  t602 = (extract<31:0>(v11680) + extract<31:0>(v11712))
  t603 = (v11852 & 0x3fffffff)
  t604 = (extract<7:0>(v11941) + (((((~(v11706) & ~(v11710)) == 1) ? 0x1 : 0x0) & ((v11866 == 1) ? 0x1 : 0x0)) | (((~(v11844) & ~(v11848)) == 1) ? 0x1 : 0x0)))
  t605 = zext<?>(v11969)
  t606 = extract<63:56>(v11971)
  t607 = extract<55:48>(v11971)
  t608 = extract<47:40>(v11971)
  t609 = extract<39:32>(v11971)
  t610 = extract<31:24>(v11970)
  t611 = extract<23:16>(v11970)
  t612 = extract<15:8>(v11970)
  t613 = extract<63:56>(v12000)
  t614 = extract<55:48>(v12000)
  t615 = extract<47:40>(v12000)
  t616 = extract<39:32>(v12000)
  t617 = extract<31:24>(v12000)
  t618 = extract<23:16>(v12000)
  t619 = extract<15:8>(v12000)
  t620 = extract<63:56>(v14942)
  t621 = extract<55:48>(v14942)
  t622 = extract<47:40>(v14942)
  t623 = extract<39:32>(v14942)
  t624 = extract<31:24>(v14942)
  t625 = extract<23:16>(v14942)
  t626 = extract<15:8>(v14942)
  t627 = (v16060 - v16067)
  t628 = extract<63:56>(v15958)
  t629 = extract<55:48>(v15958)
  t630 = extract<47:40>(v15958)
  t631 = extract<39:32>(v15958)
  t632 = extract<31:24>(v15958)
  t633 = extract<23:16>(v15958)
  t634 = extract<15:8>(v15958)
  t635 = extract<63:56>(v16045)
  t636 = extract<55:48>(v16045)
  t637 = extract<47:40>(v16045)
  t638 = extract<39:32>(v16045)
  t639 = extract<31:24>(v16045)
  t640 = extract<23:16>(v16045)
  t641 = extract<15:8>(v16045)
  t642 = (v16148 - v16168)
  t643 = (v16238 - v16245)
  t644 = (extract<31:0>(v16185) & extract<31:0>(v16084))
  t645 = extract<31:24>(v16275)
  t646 = extract<23:16>(v16275)
  t647 = extract<15:8>(v16275)
  t648 = (extract<31:0>(v16318) & extract<31:0>(v16262))
  t649 = (v16320 & v16275)
  t650 = extract<63:56>(v16329)
  t651 = extract<55:48>(v16329)
  t652 = extract<47:40>(v16329)
  t653 = extract<39:32>(v16329)
  t654 = extract<31:24>(v16328)
  t655 = extract<23:16>(v16328)
  t656 = extract<15:8>(v16328)
  t657 = extract<31:0>(v17070)
  t658 = (v17072 & 0xffffff)
  t659 = (v17085 & 0xffffff)
  t660 = extract<31:0>(v17122)
  t661 = extract<63:56>(v17122)
  t662 = extract<55:48>(v17122)
  t663 = extract<47:40>(v17122)
  t664 = extract<39:32>(v17122)
  t665 = extract<31:24>(v17122)
  t666 = extract<23:16>(v17122)
  t667 = extract<15:8>(v17122)
  t668 = (v17129 & 0xffffff)
  t669 = (v17213 & 0xffffff)
  t670 = extract<63:56>(v17250)
  t671 = extract<55:48>(v17250)
  t672 = extract<47:40>(v17250)
  t673 = extract<39:32>(v17250)
  t674 = extract<31:24>(v17250)
  t675 = extract<23:16>(v17250)
  t676 = extract<15:8>(v17250)
  t677 = extract<31:0>(v17250)
  t678 = extract<63:56>(v17623)
  t679 = extract<55:48>(v17623)
  t680 = extract<47:40>(v17623)
  t681 = extract<39:32>(v17623)
  t682 = extract<31:24>(v17623)
  t683 = extract<23:16>(v17623)
  t684 = extract<15:8>(v17623)
  t685 = extract<63:56>((v10541 + v17623))
  t686 = extract<55:48>((v10541 + v17623))
  t687 = extract<47:40>((v10541 + v17623))
  t688 = extract<39:32>((v10541 + v17623))
  t689 = extract<31:24>((v10541 + v17623))
  t690 = extract<23:16>((v10541 + v17623))
  t691 = extract<15:8>((v10541 + v17623))
  t692 = (v10541 + v17623)
  t693 = extract<63:56>(v17660)
  t694 = extract<55:48>(v17660)
  t695 = extract<47:40>(v17660)
  t696 = extract<39:32>(v17660)
  t697 = extract<31:24>(v17660)
  t698 = extract<23:16>(v17660)
  t699 = extract<15:8>(v17660)
  t700 = extract<63:56>(v17415)
  t701 = extract<55:48>(v17415)
  t702 = extract<47:40>(v17415)
  t703 = extract<39:32>(v17415)
  t704 = extract<31:24>(v17415)
  t705 = extract<23:16>(v17415)
  t706 = extract<15:8>(v17415)
  t707 = extract<63:56>(v18132)
  t708 = extract<55:48>(v18132)
  t709 = extract<47:40>(v18132)
  t710 = extract<39:32>(v18132)
  t711 = extract<31:24>(v18132)
  t712 = extract<23:16>(v18132)
  t713 = extract<15:8>(v18132)
  t714 = (0x1 & extract<31:0>(v18164))
  t715 = extract<63:56>(v18529)
  t716 = extract<55:48>(v18529)
  t717 = extract<47:40>(v18529)
  t718 = extract<39:32>(v18529)
  t719 = extract<31:24>(v18166)
  t720 = extract<23:16>(v18166)
  t721 = extract<15:8>(v18166)
  t722 = extract<63:56>(v18665)
  t723 = extract<55:48>(v18665)
  t724 = extract<47:40>(v18665)
  t725 = extract<39:32>(v18665)
  t726 = extract<31:24>(v18665)
  t727 = extract<23:16>(v18665)
  t728 = extract<15:8>(v18665)
  t729 = extract<63:56>(v19070)
  t730 = extract<55:48>(v19070)
  t731 = extract<47:40>(v19070)
  t732 = extract<39:32>(v19070)
  t733 = extract<31:24>(v19070)
  t734 = extract<23:16>(v19070)
  t735 = extract<15:8>(v19070)
  t736 = extract<63:56>(v19293)
  t737 = extract<55:48>(v19293)
  t738 = extract<47:40>(v19293)
  t739 = extract<39:32>(v19293)
  t740 = extract<31:24>(v19293)
  t741 = extract<23:16>(v19293)
  t742 = extract<15:8>(v19293)
  t743 = extract<31:0>(v19544)
  t744 = extract<63:56>(v19544)
  t745 = extract<55:48>(v19544)
  t746 = extract<47:40>(v19544)
  t747 = extract<39:32>(v19544)
  t748 = extract<31:24>(v19544)
  t749 = extract<23:16>(v19544)
  t750 = extract<15:8>(v19544)
  t751 = extract<63:56>(v19593)
  t752 = extract<55:48>(v19593)
  t753 = extract<47:40>(v19593)
  t754 = extract<39:32>(v19593)
  t755 = extract<31:24>(v19593)
  t756 = extract<23:16>(v19593)
  t757 = extract<15:8>(v19593)
  t758 = (extract<31:0>(v19614) & 0x3)
  t759 = extract<63:56>(v19659)
  t760 = extract<55:48>(v19659)
  t761 = extract<47:40>(v19659)
  t762 = extract<39:32>(v19659)
  t763 = extract<31:24>(v19659)
  t764 = extract<23:16>(v19659)
  t765 = extract<15:8>(v19659)
  t766 = extract<63:56>(v19750)
  t767 = extract<55:48>(v19750)
  t768 = extract<47:40>(v19750)
  t769 = extract<39:32>(v19750)
  t770 = extract<31:24>(v19750)
  t771 = extract<23:16>(v19750)
  t772 = extract<15:8>(v19750)
  t773 = extract<63:56>(v19979)
  t774 = extract<55:48>(v19979)
  t775 = extract<47:40>(v19979)
  t776 = extract<39:32>(v19979)
  t777 = extract<31:24>(v19979)
  t778 = extract<23:16>(v19979)
  t779 = extract<15:8>(v19979)
  t780 = extract<63:56>(v19998)
  t781 = extract<55:48>(v19998)
  t782 = extract<47:40>(v19998)
  t783 = extract<39:32>(v19998)
  t784 = extract<31:24>(v19998)
  t785 = extract<23:16>(v19998)
  t786 = extract<15:8>(v19998)
  t787 = extract<31:0>(v19578)
  t788 = extract<31:0>(v20059)
  t789 = extract<31:0>(v20124)
  t790 = extract<31:0>(v20158)
  t791 = extract<31:0>((v20124 + v20161))
  t792 = -((((extract<7:0>(v19578) ^ 0xe1) + 0x56) & 0x7))
  t793 = extract<31:0>(v20207)
  t794 = (((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) & 0x7) - (extract<7:0>((v20124 + v20161)) & 0x7))
  t795 = (((extract<7:0>((v20124 + v20161)) - ((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) + (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0))) & 0x7) - (extract<7:0>((v20124 + v20161)) & 0x7))
  t796 = (((((extract<7:0>(v19578) ^ 0xe1) + 0x56) >> 0x3) + (((~(v20191) & ~(v20195)) == 1) ? 0x1 : 0x0)) & 0x7)
  t797 = extract<31:0>(v20327)
  t798 = extract<63:56>(v20836)
  t799 = extract<55:48>(v20836)
  t800 = extract<47:40>(v20836)
  t801 = extract<39:32>(v20836)
  t802 = extract<31:24>(v20836)
  t803 = extract<23:16>(v20836)
  t804 = extract<15:8>(v20836)
  t805 = extract<63:56>(v20953)
  t806 = extract<55:48>(v20953)
  t807 = extract<47:40>(v20953)
  t808 = extract<39:32>(v20953)
  t809 = extract<31:24>(v20953)
  t810 = extract<23:16>(v20953)
  t811 = extract<15:8>(v20953)
  t812 = (extract<31:0>(v21021) & extract<31:0>(v21019))
  t813 = extract<63:56>(v21133)
  t814 = extract<55:48>(v21133)
  t815 = extract<47:40>(v21133)
  t816 = extract<39:32>(v21133)
  t817 = extract<31:24>(v21133)
  t818 = extract<23:16>(v21133)
  t819 = extract<15:8>(v21133)
  t820 = extract<63:56>(v21155)
  t821 = extract<55:48>(v21155)
  t822 = extract<47:40>(v21155)
  t823 = extract<39:32>(v21155)
  t824 = extract<31:24>(v21155)
  t825 = extract<23:16>(v21155)
  t826 = extract<15:8>(v21155)
  t827 = extract<63:56>(v21170)
  t828 = extract<55:48>(v21170)
  t829 = extract<47:40>(v21170)
  t830 = extract<39:32>(v21170)
  t831 = extract<31:24>(v21170)
  t832 = extract<23:16>(v21170)
  t833 = extract<15:8>(v21170)
  t834 = extract<63:56>(v21199)
  t835 = extract<55:48>(v21199)
  t836 = extract<47:40>(v21199)
  t837 = extract<39:32>(v21199)
  t838 = extract<31:24>(v21199)
  t839 = extract<23:16>(v21199)
  t840 = extract<15:8>(v21199)
  t841 = extract<63:56>(v21226)
  t842 = extract<55:48>(v21226)
  t843 = extract<47:40>(v21226)
  t844 = extract<39:32>(v21226)
  t845 = extract<31:24>(v21226)
  t846 = extract<23:16>(v21226)
  t847 = extract<15:8>(v21226)
  t848 = extract<31:0>(v21226)
  t849 = extract<63:56>(v21261)
  t850 = extract<55:48>(v21261)
  t851 = extract<47:40>(v21261)
  t852 = extract<39:32>(v21261)
  t853 = extract<31:24>(v21261)
  t854 = extract<23:16>(v21261)
  t855 = extract<15:8>(v21261)
  t856 = extract<63:56>(v21038)
  t857 = extract<55:48>(v21038)
  t858 = extract<47:40>(v21038)
  t859 = extract<39:32>(v21038)
  t860 = extract<31:24>(v21023)
  t861 = extract<23:16>(v21023)
  t862 = extract<15:8>(v21023)
  t863 = extract<63:56>(v22422)
  t864 = extract<55:48>(v22422)
  t865 = extract<47:40>(v22422)
  t866 = extract<39:32>(v22422)
  t867 = extract<31:24>(v22422)
  t868 = extract<23:16>(v22422)
  t869 = extract<15:8>(v22422)
  t870 = (extract<31:0>(v22490) ^ extract<31:0>(v21133))
  t871 = extract<63:56>(v22500)
  t872 = extract<55:48>(v22500)
  t873 = extract<47:40>(v22500)
  t874 = extract<39:32>(v22500)
  t875 = extract<31:24>(v22492)
  t876 = extract<23:16>(v22492)
  t877 = extract<15:8>(v22492)
  t878 = extract<31:0>(v22519)
  t879 = -((((extract<7:0>(v22492) ^ 0x1e) + 0xd) & 0x1f))
  t880 = (((extract<7:0>(v22492) ^ 0x1e) + 0xd) & 0x1f)
  t881 = extract<63:56>(v22663)
  t882 = extract<55:48>(v22663)
  t883 = extract<47:40>(v22663)
  t884 = extract<39:32>(v22663)
  t885 = extract<31:0>(v22656)
  t886 = extract<31:0>(v23179)
  t887 = extract<31:0>(v23281)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d38ff7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1408d5152: mov rbp, rsp
    rbp = v2770;

    // 0x1408d515c: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x1408d5160: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1408d516c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1408d5174: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1408d51bc: mov rsi, rdi
    rsi = v2871;

    // 0x1408d51d6: add rdx, r8
    rdx = v2903;

    // 0x1408d51f3: add rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1408d5202: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1408d521a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1408d5226: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1408d5235: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1408d5244: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1408d525f: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1408d526e: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1408d527d: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1408d52ae: mov rsi, rdi
    rsi = v2871;

    // 0x1408d52c8: add rdx, r8
    rdx = v3142;

    // 0x1408d52ed: mov rsi, rdi
    rsi = v2871;

    // 0x1408d5307: add rdx, r8
    rdx = v3206;

    // 0x1408d5332: mov rax, r10
    rax = v2809;

    // 0x1408d536e: mov r13, r11
    r13 = v3297;

    // 0x1408d5375: add rdx, rsi
    rdx = v3228;

    // 0x1408d5389: mov r14, r10
    r14 = v3322;

    // 0x1408d53b8: mov r14, rdi
    r14 = v2871;

    // 0x1408d53be: sub r14, rsi
    r14 = v3387;

    // 0x1408d53ce: add rsi, r11
    rsi = v3329;

    // 0x1408d53d9: add rsi, rdx
    rsi = v3413;

    // 0x1408d5400: imul r11, rdi
    r11 = v3463;

    // 0x1408d5425: mov rax, r15
    rax = v3224;

    // 0x1408d5428: mov r11, r15
    r11 = v3224;

    // 0x1408d542b: xor r11, r10
    r11 = v3521;

    // 0x1408d5432: mov rcx, r11
    rcx = v3534;

    // 0x1408d5439: mov r8, r11
    r8 = v3534;

    // 0x1408d544d: xor r15, r14
    r15 = v3563;

    // 0x1408d5454: mov rcx, r15
    rcx = v3572;

    // 0x1408d545b: mov rdi, r15
    rdi = v3572;

    // 0x1408d548d: mov r10, rax
    r10 = v3523;

    // 0x1408d5490: xor r10, r8
    r10 = v3640;

    // 0x1408d5497: mov rcx, r10
    rcx = v3651;

    // 0x1408d549e: mov r11, r10
    r11 = v3651;

    // 0x1408d54c9: mov r11, rax
    r11 = v3523;

    // 0x1408d54d0: xor r11, r8
    r11 = v3707;

    // 0x1408d54d7: mov rcx, r11
    rcx = v3729;

    // 0x1408d54de: mov r14, r11
    r14 = v3729;

    // 0x1408d5513: xor rax, r10
    rax = v3801;

    // 0x1408d551a: mov rcx, rax
    rcx = v3810;

    // 0x1408d5521: mov r14, rax
    r14 = v3810;

    // 0x1408d555b: mov r14, rcx
    r14 = v3875;

    // 0x1408d556f: mov r8, rax
    r8 = v3869;

    // 0x1408d5572: xor r8, rsi
    r8 = v3895;

    // 0x1408d5579: mov rcx, r8
    rcx = v3906;

    // 0x1408d5580: mov rdi, r8
    rdi = v3906;

    // 0x1408d5597: mov r10, rax
    r10 = v3869;

    // 0x1408d559a: xor r10, r8
    r10 = v3942;

    // 0x1408d55a1: mov rcx, r10
    rcx = v3953;

    // 0x1408d55a8: mov r11, r10
    r11 = v3953;

    // 0x1408d55c5: add r9, r15
    r9 = v2792;

    // 0x1408d55d9: sub r10, r15
    r10 = v4031;

    // 0x1408d560f: mov r11, rax
    r11 = v3869;

    // 0x1408d5612: xor r11, r8
    r11 = v4084;

    // 0x1408d5619: mov rcx, r11
    rcx = v4095;

    // 0x1408d5620: mov r14, r11
    r14 = v4095;

    // 0x1408d5659: mov r14, rax
    r14 = v3869;

    // 0x1408d565c: mov r8, rax
    r8 = v3869;

    // 0x1408d5663: xor r14, r11
    r14 = v4174;

    // 0x1408d566a: mov rcx, r14
    rcx = v4198;

    // 0x1408d5678: mov r12, r14
    r12 = v4198;

    // 0x1408d56b7: mov r9, qword ptr [rbp - 0x28]
    r9 = v3029;

    // 0x1408d56bb: mov r12, r9
    r12 = v4308;

    // 0x1408d56be: xor r12, r14
    r12 = v4306;

    // 0x1408d56c5: mov rcx, r12
    rcx = v4319;

    // 0x1408d56cc: mov r11, r12
    r11 = v4319;

    // 0x1408d56f5: mov r12, r9
    r12 = v4308;

    // 0x1408d56f8: xor r12, r14
    r12 = v4372;

    // 0x1408d56ff: mov rcx, r12
    rcx = v4383;

    // 0x1408d5706: mov rdx, r12
    rdx = v4383;

    // 0x1408d573a: mov r12, r9
    r12 = v4308;

    // 0x1408d573d: xor r12, r11
    r12 = v4459;

    // 0x1408d5744: mov rcx, r12
    rcx = v4470;

    // 0x1408d574b: mov r13, r12
    r13 = v4470;

    // 0x1408d577a: mov r12, r9
    r12 = v4308;

    // 0x1408d577d: xor r12, r11
    r12 = v4537;

    // 0x1408d5784: mov rcx, r12
    rcx = v4548;

    // 0x1408d578b: mov r13, r12
    r13 = v4548;

    // 0x1408d57ce: xor r8, rdx
    r8 = v4654;

    // 0x1408d57d5: mov rcx, r8
    rcx = v4663;

    // 0x1408d57dc: mov r15, r8
    r15 = v4663;

    // 0x1408d57e6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4293;

    // 0x1408d57fa: mov r9, qword ptr [rbp - 0x20]
    r9 = v3997;

    // 0x1408d57fe: sub r15, r9
    r15 = v4723;

    // 0x1408d5801: mov rax, r15
    rax = v4732;

    // 0x1408d5804: sub rax, r10
    rax = v4740;

    // 0x1408d5818: add r11, r10
    r11 = v4041;

    // 0x1408d5825: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2977;

    // 0x1408d582c: mov rsi, r8
    rsi = v4774;

    // 0x1408d5836: mov rcx, rsi
    rcx = v4785;

    // 0x1408d583d: mov rax, rsi
    rax = v4785;

    // 0x1408d5854: mov r10, r8
    r10 = v4774;

    // 0x1408d585e: mov rcx, r10
    rcx = v4832;

    // 0x1408d5865: mov rsi, r10
    rsi = v4832;

    // 0x1408d5887: mov rdi, r8
    rdi = v4774;

    // 0x1408d5891: mov rcx, rdi
    rcx = v4894;

    // 0x1408d5898: mov r10, rdi
    r10 = v4894;

    // 0x1408d58d3: mov rdi, r8
    rdi = v4774;

    // 0x1408d58d6: mov rbx, r8
    rbx = v4774;

    // 0x1408d58e0: mov rcx, rdi
    rcx = v4979;

    // 0x1408d58e7: mov r10, rdi
    r10 = v4979;

    // 0x1408d5908: mov r8, qword ptr [rbp - 0x10]
    r8 = v3297;

    // 0x1408d5913: mov rsi, r9
    rsi = v4730;

    // 0x1408d5924: sub r9, rdi
    r9 = v5050;

    // 0x1408d5941: mov r14, rcx
    r14 = v5088;

    // 0x1408d5952: mov r10, rbx
    r10 = v4970;

    // 0x1408d595c: mov rcx, r10
    rcx = v5119;

    // 0x1408d5963: mov r13, r10
    r13 = v5119;

    // 0x1408d5977: sub r13, rsi
    r13 = v5159;

    // 0x1408d597a: mov rax, r13
    rax = v5166;

    // 0x1408d597d: sub rax, r11
    rax = v5174;

    // 0x1408d5980: sub rax, r9
    rax = v5176;

    // 0x1408d5998: add rdi, r10
    rdi = v5206;

    // 0x1408d59a5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2990;

    // 0x1408d59ac: mov r12, rsi
    r12 = v5218;

    // 0x1408d59af: xor r12, rbx
    r12 = t1;

    // 0x1408d59b2: imul r12, rbx
    r12 = t2;

    // 0x1408d59b6: mov rcx, r12
    rcx = v5229;

    // 0x1408d59b9: shr rcx, 0x3c
    rcx = t3;

    // 0x1408d59bd: mov rdx, r12
    rdx = v5229;

    // 0x1408d59c0: shr rdx, 0x20
    rdx = t4;

    // 0x1408d59c4: shr rdx, cl
    rdx = t5;

    // 0x1408d59d1: sub r14, rdi
    r14 = v5258;

    // 0x1408d59d4: xor rdx, r12
    rdx = t6;

    // 0x1408d59d7: imul rdx, rbx
    rdx = t7;

    // 0x1408d59e5: mov r12, rsi
    r12 = v5218;

    // 0x1408d59e8: xor r12, rbx
    r12 = t8;

    // 0x1408d59eb: imul r12, rbx
    r12 = t9;

    // 0x1408d59ef: mov rcx, r12
    rcx = v5290;

    // 0x1408d59f2: shr rcx, 0x3c
    rcx = t10;

    // 0x1408d59f6: mov rdi, r12
    rdi = v5290;

    // 0x1408d59f9: shr rdi, 0x20
    rdi = t11;

    // 0x1408d59fd: shr rdi, cl
    rdi = t12;

    // 0x1408d5a00: xor rdi, r12
    rdi = t13;

    // 0x1408d5a03: imul rdi, rbx
    rdi = t14;

    // 0x1408d5a07: xor rdx, rdi
    rdx = t15;

    // 0x1408d5a14: mov rax, rsi
    rax = v5218;

    // 0x1408d5a17: xor rax, rbx
    rax = t16;

    // 0x1408d5a1a: imul rax, rbx
    rax = t17;

    // 0x1408d5a1e: mov rcx, rax
    rcx = v5348;

    // 0x1408d5a21: shr rcx, 0x3c
    rcx = t18;

    // 0x1408d5a25: mov r12, rax
    r12 = v5348;

    // 0x1408d5a28: shr r12, 0x20
    r12 = t19;

    // 0x1408d5a2c: shr r12, cl
    r12 = t20;

    // 0x1408d5a39: xor rcx, rdx
    rcx = t21;

    // 0x1408d5a3c: xor r12, rax
    r12 = t22;

    // 0x1408d5a3f: imul r12, rbx
    r12 = t23;

    // 0x1408d5a43: xor r12, rdi
    r12 = t24;

    // 0x1408d5a50: xor rax, r12
    rax = t25;

    // 0x1408d5a53: or rax, rcx
    rax = t26;

    // 0x1408d5a60: mov rbx, rsi
    rbx = v5218;

    // 0x1408d5a63: xor rbx, rdx
    rbx = t27;

    // 0x1408d5a66: imul rbx, rdx
    rbx = t28;

    // 0x1408d5a6a: mov rcx, rbx
    rcx = v5431;

    // 0x1408d5a6d: shr rcx, 0x3c
    rcx = t29;

    // 0x1408d5a71: mov r12, rbx
    r12 = v5431;

    // 0x1408d5a74: shr r12, 0x20
    r12 = t30;

    // 0x1408d5a78: shr r12, cl
    r12 = t31;

    // 0x1408d5a7b: xor r12, rbx
    r12 = t32;

    // 0x1408d5a7e: imul r12, rdx
    r12 = t33;

    // 0x1408d5a82: xor r12, rdi
    r12 = t34;

    // 0x1408d5a8f: xor rcx, r12
    rcx = t35;

    // 0x1408d5a92: mov rdx, qword ptr [rbp - 8]
    rdx = v3244;

    // 0x1408d5a96: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3383;

    // 0x1408d5aa9: or rcx, rax
    rcx = t36;

    // 0x1408d5aac: sete dl
    rdx = t37;

    // 0x1408d5abb: xor rsi, rbx
    rsi = t38;

    // 0x1408d5abe: imul rsi, rbx
    rsi = t39;

    // 0x1408d5ac2: mov rcx, rsi
    rcx = v5547;

    // 0x1408d5ac5: shr rcx, 0x3c
    rcx = t40;

    // 0x1408d5ac9: mov rax, rsi
    rax = v5547;

    // 0x1408d5acc: shr rax, 0x20
    rax = t41;

    // 0x1408d5ad0: shr rax, cl
    rax = t42;

    // 0x1408d5ad3: xor rax, rsi
    rax = t43;

    // 0x1408d5ad6: imul rax, rbx
    rax = t44;

    // 0x1408d5ada: xor rax, rdi
    rax = t45;

    // 0x1408d5add: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3997;

    // 0x1408d5ae1: sub rax, rbx
    rax = v5587;

    // 0x1408d5ae4: mov rcx, rax
    rcx = v5596;

    // 0x1408d5ae7: sub rcx, r11
    rcx = v5604;

    // 0x1408d5aea: sub rcx, r9
    rcx = v5606;

    // 0x1408d5aed: sub rcx, r8
    rcx = v5614;

    // 0x1408d5af0: sub rcx, r14
    rcx = v5622;

    // 0x1408d5afd: add rsi, rcx
    rsi = t46;

    // 0x1408d5b00: add r11, qword ptr [rbp - 0xc0]
    r11 = v4012;

    // 0x1408d5b07: add r11, r10
    r11 = v5648;

    // 0x1408d5b0a: add r11, r14
    r11 = v5656;

    // 0x1408d5b28: add r11, rsi
    r11 = v5688;

    // 0x1408d5b2b: mov r9, r11
    r9 = v5696;

    // 0x1408d5b37: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4597;

    // 0x1408d5b42: mov r8, qword ptr [rbp - 0x48]
    r8 = v4446;

    // 0x1408d5b53: sub rsi, rbx
    rsi = v5744;

    // 0x1408d5b56: mov rcx, rsi
    rcx = v5746;

    // 0x1408d5b59: mov r10, rsi
    r10 = v5746;

    // 0x1408d5b5c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2921;

    // 0x1408d5b67: sub r15, rcx
    r15 = v4732;

    // 0x1408d5b77: mov r11, qword ptr [rbp - 0x18]
    r11 = v4694;

    // 0x1408d5b7f: add rbx, rcx
    rbx = v5760;

    // 0x1408d5b82: sub r13, rbx
    r13 = v5166;

    // 0x1408d5b85: mov r15, rbx
    r15 = v5788;

    // 0x1408d5b99: mov r14, qword ptr [rbp - 0x10]
    r14 = v5088;

    // 0x1408d5ba5: sub r10, r15
    r10 = v5756;

    // 0x1408d5ba8: sub r10, rbx
    r10 = v5844;

    // 0x1408d5bab: mov rcx, qword ptr [rbp - 8]
    rcx = v5498;

    // 0x1408d5bb7: sub rax, r15
    rax = v5596;

    // 0x1408d5bba: sub rax, rbx
    rax = v5877;

    // 0x1408d5bbd: sub rax, r10
    rax = v5885;

    // 0x1408d5bca: add r10, rax
    r10 = t47;

    // 0x1408d5bd5: mov rax, rdx
    rax = v5531;

    // 0x1408d5bd8: or rax, rcx
    rax = v5860;

    // 0x1408d5bdb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2837;

    // 0x1408d5bdf: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5060;

    // 0x1408d5be3: or rcx, rbx
    rcx = v5935;

    // 0x1408d5be6: or rcx, r14
    rcx = v5939;

    // 0x1408d5be9: mov r10, r14
    r10 = v5827;

    // 0x1408d5bec: or rcx, rax
    rcx = v5946;

    // 0x1408d5bef: or rcx, r8
    rcx = v5955;

    // 0x1408d5bf2: or rcx, qword ptr [rbp - 0x70]
    rcx = v5962;

    // 0x1408d5bf6: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4069;

    // 0x1408d5bfd: or rdx, qword ptr [rbp - 0x60]
    rdx = v4280;

    // 0x1408d5c01: or rdx, rcx
    rdx = v5969;

    // 0x1408d5c15: imul rcx, rdx
    rcx = v6003;

    // 0x1408d5c26: imul rdx, qword ptr [rbp - 0x88]
    rdx = v2794;

    // 0x1408d5c2e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x1408d5c3c: mov r8, rsi
    r8 = v5758;

    // 0x1408d5c3f: mov rdx, rsi
    rdx = v5758;

    // 0x1408d5c42: mov r9, qword ptr [rbp - 0x28]
    r9 = v3029;

    // 0x1408d5c7d: add r15, r8
    r15 = v6084;

    // 0x1408d5c80: add r15, r14
    r15 = v6067;

    // 0x1408d5c83: add r14, qword ptr [rbp - 0x68]
    r14 = v3502;

    // 0x1408d5c8f: mov rsi, r10
    rsi = v5953;

    // 0x1408d5c92: or rsi, rbx
    rsi = v5937;

    // 0x1408d5c95: add r14, r8
    r14 = v6104;

    // 0x1408d5c98: sub r14, r15
    r14 = v6136;

    // 0x1408d5ca3: mov rcx, r9
    rcx = v6051;

    // 0x1408d5cb2: sub r8, r15
    r8 = v6084;

    // 0x1408d5cb5: add r8, rcx
    r8 = v6175;

    // 0x1408d5cb8: sub r8, r14
    r8 = v6187;

    // 0x1408d5cbf: or rax, r10
    rax = v5953;

    // 0x1408d5ccf: mov rcx, rdx
    rcx = v6049;

    // 0x1408d5ce0: add rdx, rsi
    rdx = v6230;

    // 0x1408d5ceb: sub rsi, rdx
    rsi = v6226;

    // 0x1408d5cf8: add r9, rsi
    r9 = v6263;

    // 0x1408d5d03: sub rsi, r9
    rsi = v6255;

    // 0x1408d5d06: add rsi, rdi
    rsi = v5676;

    // 0x1408d5d14: mov r12, rax
    r12 = v6207;

    // 0x1408d5d17: or r12, rbx
    r12 = v5937;

    // 0x1408d5d28: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2964;

    // 0x1408d5d2f: imul rbx, rdi
    rbx = t48;

    // 0x1408d5d33: mov rdx, r12
    rdx = v6321;

    // 0x1408d5d3a: or rdx, rcx
    rdx = v6224;

    // 0x1408d5d4b: mov rax, qword ptr [rbp - 0x78]
    rax = v3523;

    // 0x1408d5d65: mov rax, qword ptr [rbp - 0xc8]
    rax = v3016;

    // 0x1408d5d6c: imul rdx, rax
    rdx = t49;

    // 0x1408d5d70: add rdx, r10
    rdx = v6396;

    // 0x1408d5d73: mov r11, qword ptr [rbp - 0x98]
    r11 = v3875;

    // 0x1408d5d7e: sub r10, rdx
    r10 = v6373;

    // 0x1408d5d81: lea r15, [r10 + rax]
    r15 = v6394;

    // 0x1408d5d85: mov rax, r15
    rax = v6422;

    // 0x1408d5d9a: mov rax, qword ptr [rbp - 0x30]
    rax = v3869;

    // 0x1408d5db4: mov rax, qword ptr [rbp - 0xd0]
    rax = v3042;

    // 0x1408d5dbf: add rsi, r13
    rsi = v6445;

    // 0x1408d5dc6: sub r13, rsi
    r13 = v6445;

    // 0x1408d5dcd: mov r11, r9
    r11 = v6492;

    // 0x1408d5dd0: mov rax, rcx
    rax = v6224;

    // 0x1408d5de9: mov rcx, rax
    rcx = v6513;

    // 0x1408d5df0: add rcx, rbx
    rcx = v6334;

    // 0x1408d5e0b: imul rbx, rdi
    rbx = t50;

    // 0x1408d5e19: imul rdi, r11
    rdi = t51;

    // 0x1408d5e1d: add rbx, rax
    rbx = v6541;

    // 0x1408d5e20: add rdi, rax
    rdi = v6547;

    // 0x1408d5e23: mov rax, rdi
    rax = v6559;

    // 0x1408d5e26: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4694;

    // 0x1408d5e2e: add rcx, rbx
    rcx = v6525;

    // 0x1408d5e31: sub rax, rbx
    rax = v6567;

    // 0x1408d5e38: add rax, rcx
    rax = v6575;

    // 0x1408d5e3b: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x1408d5e47: mov r11, qword ptr [rbp - 0x10]
    r11 = v6351;

    // 0x1408d5e4b: or r11, rdi
    r11 = v6569;

    // 0x1408d5e66: add rcx, rax
    rcx = v6631;

    // 0x1408d5e8e: add rcx, rax
    rcx = v6662;

    // 0x1408d5e91: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t52;

    // 0x1408d5ea8: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3160;

    // 0x1408d5ec1: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3003;

    // 0x1408d5ec8: imul rbx, rdi
    rbx = t53;

    // 0x1408d5ecc: add rbx, rax
    rbx = v6703;

    // 0x1408d5ecf: add rax, rdi
    rax = v6701;

    // 0x1408d5eda: add rcx, rbx
    rcx = v6723;

    // 0x1408d5edd: sub rax, rbx
    rax = v6715;

    // 0x1408d5ee4: add rax, rcx
    rax = v6727;

    // 0x1408d5ef9: imul rax, qword ptr [rbp - 0xc8]
    rax = t54;

    // 0x1408d5f01: add rax, r10
    rax = v6768;

    // 0x1408d5f04: add rdx, qword ptr [rbp - 0x78]
    rdx = v6379;

    // 0x1408d5f08: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6426;

    // 0x1408d5f0c: sub rax, rcx
    rax = v6772;

    // 0x1408d5f0f: sub r15, rcx
    r15 = v6422;

    // 0x1408d5f12: add rdx, rcx
    rdx = v6788;

    // 0x1408d5f15: mov r10, qword ptr [rbp - 0x18]
    r10 = v4694;

    // 0x1408d5f1d: sub r15, rax
    r15 = v6798;

    // 0x1408d5f20: add rdx, rax
    rdx = v6816;

    // 0x1408d5f23: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6321;

    // 0x1408d5f2b: add rdx, r15
    rdx = v6838;

    // 0x1408d5f36: mov rax, qword ptr [rbp - 0x80]
    rax = v6053;

    // 0x1408d5f48: add rax, qword ptr [rbp - 0x70]
    rax = v6160;

    // 0x1408d5f4c: add rax, qword ptr [rbp - 0x68]
    rax = v6112;

    // 0x1408d5f50: add rax, r14
    rax = v6152;

    // 0x1408d5f53: add r8, rax
    r8 = v6885;

    // 0x1408d5f70: add rax, r13
    rax = v6484;

    // 0x1408d5f73: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6498;

    // 0x1408d5f77: sub rax, rcx
    rax = v6918;

    // 0x1408d5f7e: sub r9, rcx
    r9 = v6492;

    // 0x1408d5f81: sub r9, rax
    r9 = v6940;

    // 0x1408d5f88: add rsi, qword ptr [rbp - 0x30]
    rsi = v6451;

    // 0x1408d5f8c: add rsi, rcx
    rsi = v6926;

    // 0x1408d5f8f: add rsi, rax
    rsi = v6936;

    // 0x1408d5f92: add rsi, r9
    rsi = v6956;

    // 0x1408d5fb5: add rcx, rax
    rcx = v7009;

    // 0x1408d5fb8: imul rcx, qword ptr [rbp - 0x100]
    rcx = t55;

    // 0x1408d5fd2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3096;

    // 0x1408d5feb: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3068;

    // 0x1408d5ff2: imul rdx, rsi
    rdx = t56;

    // 0x1408d5ff6: add rdx, rax
    rdx = v7050;

    // 0x1408d6001: add rax, rsi
    rax = v7048;

    // 0x1408d6004: add rcx, rdx
    rcx = v7062;

    // 0x1408d6007: sub rax, rdx
    rax = v7066;

    // 0x1408d600e: add rax, rcx
    rax = v7074;

    // 0x1408d6023: imul rax, qword ptr [rbp - 0x90]
    rax = v7113;

    // 0x1408d6038: imul rcx, qword ptr [rbp - 0x110]
    rcx = v3081;

    // 0x1408d6048: mov rax, qword ptr [rbp - 0x20]
    rax = v5788;

    // 0x1408d604c: add rax, qword ptr [rbp - 0xc0]
    rax = v4012;

    // 0x1408d6053: add rax, qword ptr [rbp - 0x58]
    rax = v7146;

    // 0x1408d6057: add rax, qword ptr [rbp - 0x48]
    rax = v7154;

    // 0x1408d605b: mov rcx, rax
    rcx = v7162;

    // 0x1408d606b: add rax, qword ptr [rbp - 0x40]
    rax = v7174;

    // 0x1408d6077: mov rax, qword ptr [rbp - 0x28]
    rax = v6240;

    // 0x1408d607b: add rax, qword ptr [rbp - 0x118]
    rax = v2945;

    // 0x1408d6082: add rax, qword ptr [rbp - 8]
    rax = v7203;

    // 0x1408d6086: add rax, qword ptr [rbp - 0x88]
    rax = v7211;

    // 0x1408d608d: mov rcx, rax
    rcx = v7219;

    // 0x1408d60ab: pop rbp
    rbp = v2057;

    // 0x140781674: mov rbp, rsp
    rbp = v7260;

    // 0x140781677: sub rsp, 0x310
    rsp = 0x7fff001feb20;

    // 0x14078167e: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140781686: mov r9, qword ptr [r12 + 0x198]
    r9 = v7182;

    // 0x1407816c0: mov r11, rsi
    r11 = v7331;

    // 0x1407816dc: mov r10, rdx
    r10 = v7312;

    // 0x1407816f6: mov rax, rcx
    rax = v7399;

    // 0x1407816f9: mov rsi, rcx
    rsi = v7399;

    // 0x140781710: imul rcx, rdx
    rcx = v7432;

    // 0x14078175a: mov rbx, r9
    rbx = v7284;

    // 0x140781775: mov rax, rsi
    rax = v7409;

    // 0x14078177b: sub rax, rcx
    rax = v7567;

    // 0x14078178e: add rdx, rcx
    rdx = v7593;

    // 0x140781791: mov r8, rdx
    r8 = v7601;

    // 0x140781794: mov rax, qword ptr [r12 + 0x150]
    rax = v7094;

    // 0x1407817bb: mov r9, rdi
    r9 = v7626;

    // 0x1407817c8: mov rdx, rdi
    rdx = v7626;

    // 0x1407817e0: mov rcx, rdx
    rcx = v7654;

    // 0x1407817f5: add r9, rcx
    r9 = v7676;

    // 0x1407817fc: mov rdx, r9
    rdx = v7686;

    // 0x14078180e: mov r11, r9
    r11 = v7686;

    // 0x140781819: add r8, rsi
    r8 = v7609;

    // 0x140781831: mov rsi, r9
    rsi = v7686;

    // 0x140781838: mov rdx, r11
    rdx = v7739;

    // 0x140781850: mov r8, r9
    r8 = v7686;

    // 0x140781857: mov r13, r11
    r13 = v7739;

    // 0x140781892: or rcx, r13
    rcx = v7952;

    // 0x14078189b: mov r10, r11
    r10 = v7739;

    // 0x14078190a: or rcx, r9
    rcx = v8160;

    // 0x14078190d: mov rdx, rcx
    rdx = v8176;

    // 0x14078193d: add rdx, rcx
    rdx = v8194;

    // 0x140781949: mov r10, rdi
    r10 = v7626;

    // 0x140781965: mov rcx, rdi
    rcx = v7626;

    // 0x14078196c: mov rdi, rdx
    rdi = v8213;

    // 0x14078197a: mov r14, rcx
    r14 = v8281;

    // 0x140781984: mov r8, r10
    r8 = v8240;

    // 0x140781987: mov r11, r10
    r11 = v8240;

    // 0x140781995: mov rcx, rdx
    rcx = v8213;

    // 0x1407819c3: or rax, rdi
    rax = v8427;

    // 0x1407819d8: mov rdi, r11
    rdi = v8329;

    // 0x1407819df: mov r12, rdi
    r12 = v8470;

    // 0x1407819e9: mov rdi, rdx
    rdi = v8213;

    // 0x140781a54: or rax, rdi
    rax = v8681;

    // 0x140781a61: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7284;

    // 0x140781a68: sub rcx, rax
    rcx = v8706;

    // 0x140781a78: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7331;

    // 0x140781a80: add rsi, rax
    rsi = v8695;

    // 0x140781ac5: sub rax, rcx
    rax = v8805;

    // 0x140781ad9: add rsi, rcx
    rsi = v8831;

    // 0x140781ae1: add rsi, rdx
    rsi = v8839;

    // 0x140781aeb: mov rax, qword ptr [rbp - 0x218]
    rax = v6603;

    // 0x140781af2: mov rcx, qword ptr [rax + 0x88]
    rcx = v6747;

    // 0x140781b0e: mov r11, rax
    r11 = v8887;

    // 0x140781b1b: mov rcx, rax
    rcx = v8887;

    // 0x140781b45: add r11, rcx
    r11 = v8933;

    // 0x140781b54: mov rcx, r11
    rcx = v8943;

    // 0x140781b74: mov r14, r11
    r14 = v8943;

    // 0x140781b93: mov rsi, r11
    rsi = v8943;

    // 0x140781b9a: mov rdx, r14
    rdx = v9040;

    // 0x140781bb2: mov r8, r11
    r8 = v8943;

    // 0x140781bb9: mov r13, r14
    r13 = v9040;

    // 0x140781bed: or rcx, r13
    rcx = v9223;

    // 0x140781bfc: mov r9, r14
    r9 = v9040;

    // 0x140781c6b: or rcx, r11
    rcx = v9433;

    // 0x140781c6e: mov rdx, rcx
    rdx = v9449;

    // 0x140781c94: add rdx, rcx
    rdx = v9467;

    // 0x140781c99: mov r14, rax
    r14 = v8887;

    // 0x140781cb5: mov rsi, r14
    rsi = v9494;

    // 0x140781cbe: mov r9, rsi
    r9 = v9541;

    // 0x140781cd3: mov rdi, rdx
    rdi = v9484;

    // 0x140781cda: mov rsi, r14
    rsi = v9494;

    // 0x140781ce8: mov rcx, rdx
    rcx = v9484;

    // 0x140781d19: or r8, r9
    r8 = v9694;

    // 0x140781d2d: mov r9, r14
    r9 = v9494;

    // 0x140781d34: mov r12, r9
    r12 = v9737;

    // 0x140781d3e: mov r9, rdx
    r9 = v9484;

    // 0x140781da6: or r8, r9
    r8 = v9948;

    // 0x140781db3: mov r9, qword ptr [rbp - 0x10]
    r9 = v7284;

    // 0x140781dba: sub rcx, r8
    rcx = v9973;

    // 0x140781dca: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7331;

    // 0x140781dd2: mov r12, qword ptr [rbp - 0x218]
    r12 = v6603;

    // 0x140781dd9: mov rax, qword ptr [r12 + 0xf0]
    rax = v6893;

    // 0x140781dfd: sub rcx, r8
    rcx = v10021;

    // 0x140781e00: sub rcx, rdx
    rcx = v10036;

    // 0x140781e03: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7312;

    // 0x140781e0b: add rcx, rdx
    rcx = v10000;

    // 0x140781e0e: add rcx, r8
    rcx = v9962;

    // 0x140781e56: sub rax, rcx
    rax = v10134;

    // 0x140781e6a: add r8, rcx
    r8 = v10160;

    // 0x140781e71: add r8, rdx
    r8 = v10168;

    // 0x140781e78: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v6842;

    // 0x140781e95: mov rdx, rax
    rdx = v10214;

    // 0x140781eac: mov rcx, rax
    rcx = v10214;

    // 0x140781eaf: mov rsi, rax
    rsi = v10214;

    // 0x140781edc: mov rax, rdx
    rax = v10222;

    // 0x140781ee3: add rax, rcx
    rax = v10275;

    // 0x140781ef5: mov rcx, rax
    rcx = v10287;

    // 0x140781f15: mov r14, rax
    r14 = v10287;

    // 0x140781f32: mov rsi, rax
    rsi = v10287;

    // 0x140781f39: mov r11, r14
    r11 = v10384;

    // 0x140781f58: mov rsi, rax
    rsi = v10287;

    // 0x140781f5f: mov r9, r14
    r9 = v10384;

    // 0x140781f80: mov rdi, qword ptr [r12]
    rdi = v5704;

    // 0x140781f8b: mov rdi, qword ptr [r12 + 8]
    rdi = v6019;

    // 0x140781f97: mov rdi, qword ptr [r12 + 0x30]
    rdi = v6595;

    // 0x140781fa3: mov rdi, qword ptr [r12 + 0x48]
    rdi = v6641;

    // 0x140781faf: mov rdi, qword ptr [r12 + 0x50]
    rdi = v6672;

    // 0x140781fb8: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140781fc7: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x140781fd6: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x140781fe5: mov rdi, qword ptr [r12 + 0x108]
    rdi = v6984;

    // 0x140781ff4: mov rdi, qword ptr [r12 + 0x120]
    rdi = v7019;

    // 0x140782012: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140782021: mov rdi, qword ptr [r12 + 0x170]
    rdi = v7129;

    // 0x14078203a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7463;

    // 0x14078203e: mov r12, qword ptr [rbp - 0x78]
    r12 = v7493;

    // 0x140782059: or rcx, r9
    rcx = v10755;

    // 0x140782062: mov r9, r14
    r9 = v10384;

    // 0x140782086: mov r12, qword ptr [rbp - 0x18]
    r12 = v7746;

    // 0x14078208a: mov r15, qword ptr [rbp - 8]
    r15 = v8737;

    // 0x1407820e3: or rcx, rax
    rcx = v10980;

    // 0x1407820e6: mov rax, rcx
    rax = v10996;

    // 0x140782116: add rax, rcx
    rax = v11014;

    // 0x14078211b: mov r11, qword ptr [rbp - 0x88]
    r11 = v10214;

    // 0x14078213e: mov r14, r11
    r14 = v11043;

    // 0x140782150: mov rdi, rax
    rdi = v11033;

    // 0x140782165: mov r8, r11
    r8 = v11043;

    // 0x140782173: mov rdx, rax
    rdx = v11033;

    // 0x1407821a1: or rcx, rdi
    rcx = v11257;

    // 0x1407821af: mov r12, r11
    r12 = v11043;

    // 0x1407821bd: mov rdi, rax
    rdi = v11033;

    // 0x140782228: or rcx, rdi
    rcx = v11498;

    // 0x140782239: sub rdx, rcx
    rdx = v11521;

    // 0x140782253: imul rdx, qword ptr [rbp - 0x260]
    rdx = t57;

    // 0x14078225b: mov esi, edx
    rsi = t58;

    // 0x14078225d: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10021;

    // 0x140782269: lea edi, [rdx + r15]
    rdi = t59;

    // 0x14078226d: mov r9d, edi
    r9 = t59;

    // 0x140782270: sub edi, esi
    rdi = t59;

    // 0x140782272: mov r10, rdi
    r10 = v11577;

    // 0x140782279: mov rdi, r15
    rdi = v11555;

    // 0x140782280: mov rsi, rdx
    rsi = v11548;

    // 0x140782283: shr rsi, 0x1d
    rsi = t60;

    // 0x14078229a: and r9d, r14d
    r9 = t61;

    // 0x14078229d: mov edi, r10d
    rdi = t59;

    // 0x1407822a0: and edi, r14d
    rdi = t62;

    // 0x1407822a3: mov r11, rdi
    r11 = v11649;

    // 0x1407822aa: mov r10, r15
    r10 = v11555;

    // 0x1407822b1: mov rdi, rdx
    rdi = v11548;

    // 0x1407822b4: shr rdi, 0x1e
    rdi = t63;

    // 0x1407822b8: lea r12d, [rdi + r10]
    r12 = t64;

    // 0x1407822c4: seta bl
    rbx = t65;

    // 0x1407822d1: mov r11, rdx
    r11 = v11548;

    // 0x1407822d4: shr rdx, 0x3b
    rdx = t66;

    // 0x1407822d8: mov r9, r15
    r9 = v11555;

    // 0x1407822e2: add r12d, ebx
    r12 = t67;

    // 0x1407822e5: mov r15d, r12d
    r15 = t67;

    // 0x1407822e8: and r15d, r14d
    r15 = t68;

    // 0x1407822eb: sub r12d, esi
    r12 = t67;

    // 0x1407822ee: sub r12d, r8d
    r12 = t67;

    // 0x1407822f5: mov r13d, r12d
    r13 = t67;

    // 0x1407822f8: and r13d, r14d
    r13 = t69;

    // 0x1407822ff: mov r14, r12
    r14 = v11783;

    // 0x140782302: shl r14, 0x1e
    r14 = t70;

    // 0x14078230a: shr r11, 0x3c
    r11 = t71;

    // 0x140782311: seta r10b
    r10 = t72;

    // 0x140782315: add edi, ebx
    rdi = t73;

    // 0x14078231d: sete dil
    rdi = t74;

    // 0x140782321: and bl, dil
    rbx = t75;

    // 0x140782324: or bl, r10b
    rbx = t76;

    // 0x14078232a: seta dil
    rdi = t77;

    // 0x140782346: add r11b, r9b
    r11 = v11835;

    // 0x140782349: add r11b, bl
    r11 = t78;

    // 0x14078234c: sub r11b, r8b
    r11 = t78;

    // 0x14078234f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11649;

    // 0x140782353: lea r13, [rdx + r14]
    r13 = t79;

    // 0x140782357: movzx edx, r11b
    rdx = t80;

    // 0x140782362: shl rdx, 0x3c
    rdx = t81;

    // 0x140782370: and r13, rdi
    r13 = t82;

    // 0x140782373: or r13, rdx
    r13 = t83;

    // 0x14078237d: sub r13, rcx
    r13 = v12000;

    // 0x140782380: add rcx, rax
    rcx = v11623;

    // 0x140782383: sub r13, rax
    r13 = v12018;

    // 0x140782386: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7312;

    // 0x14078238e: add r13, rcx
    r13 = v12026;

    // 0x1407823a2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7284;

    // 0x1407823a9: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7399;

    // 0x1407823bd: imul rax, qword ptr [rbp - 0x50]
    rax = v12090;

    // 0x1407823c2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7282;

    // 0x14078240f: sub rax, rcx
    rax = v12180;

    // 0x140782422: add r8, rcx
    r8 = v12206;

    // 0x140782429: add r8, rdx
    r8 = v12214;

    // 0x140782442: mov rcx, rax
    rcx = v12247;

    // 0x140782459: mov rdx, rax
    rdx = v12247;

    // 0x14078245c: mov r13, rax
    r13 = v12247;

    // 0x140782474: mov rax, rdx
    rax = v12277;

    // 0x140782489: add rcx, rax
    rcx = v12299;

    // 0x140782497: mov rax, rcx
    rax = v12309;

    // 0x14078249a: mov rsi, rcx
    rsi = v12309;

    // 0x1407824bc: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v8851;

    // 0x1407824c3: mov r9, qword ptr [rbp - 0x90]
    r9 = v10066;

    // 0x1407824d3: mov rdi, rsi
    rdi = v12330;

    // 0x1407824ea: mov r12, rsi
    r12 = v12330;

    // 0x1407824f1: mov rax, r12
    rax = v12444;

    // 0x1407824f8: mov rcx, rdi
    rcx = v12418;

    // 0x140782510: mov rax, r12
    rax = v12444;

    // 0x140782517: mov r15, rdi
    r15 = v12418;

    // 0x14078254b: or rdx, r9
    rdx = v12588;

    // 0x140782554: mov rsi, r12
    rsi = v12444;

    // 0x140782562: mov r9, rdi
    r9 = v12418;

    // 0x1407825c6: or rdx, r9
    rdx = v12809;

    // 0x1407825c9: mov rcx, rdx
    rcx = v12825;

    // 0x1407825f9: add rcx, rdx
    rcx = v12843;

    // 0x1407825fe: mov rsi, r13
    rsi = v12275;

    // 0x140782609: mov r10, r13
    r10 = v12275;

    // 0x140782623: mov r15, r13
    r15 = v12275;

    // 0x14078262a: mov r8, rcx
    r8 = v12862;

    // 0x140782641: mov r9, r13
    r9 = v12275;

    // 0x14078264f: mov rdx, rcx
    rdx = v12862;

    // 0x14078267d: or rax, r8
    rax = v13074;

    // 0x140782693: mov r11, r13
    r11 = v12275;

    // 0x1407826a1: mov r8, rcx
    r8 = v12862;

    // 0x1407826ce: mov r12, qword ptr [rbp - 0x70]
    r12 = v10180;

    // 0x1407826d2: mov r13, qword ptr [rbp - 0xd0]
    r13 = v12048;

    // 0x140782706: mov r10, qword ptr [rbp - 0x50]
    r10 = v12112;

    // 0x14078270a: mov rsi, qword ptr [rsi + r10]
    rsi = v10714;

    // 0x140782742: or rax, r8
    rax = v13349;

    // 0x140782745: sub rsi, rax
    rsi = v13269;

    // 0x140782748: mov r9, qword ptr [rbp - 0x40]
    r9 = v7331;

    // 0x140782750: mov rcx, qword ptr [rbp - 0x258]
    rcx = v12000;

    // 0x140782757: sub rcx, rax
    rcx = v13386;

    // 0x14078275a: add rax, rsi
    rax = v13382;

    // 0x14078275d: sub rcx, rsi
    rcx = v13388;

    // 0x140782760: mov r8, qword ptr [rbp - 0x28]
    r8 = v7312;

    // 0x140782768: add rcx, rax
    rcx = v13396;

    // 0x140782775: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12226;

    // 0x140782787: mov rbx, qword ptr [rbp - 0x10]
    rbx = v7284;

    // 0x14078279b: mov rdx, qword ptr [rbp - 0x220]
    rdx = v10606;

    // 0x1407827a2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7282;

    // 0x1407827d3: sub rcx, rsi
    rcx = v13520;

    // 0x1407827e6: add rax, rsi
    rax = v13546;

    // 0x1407827ed: add rax, rdx
    rax = v13554;

    // 0x14078281c: mov r10, rdi
    r10 = v13463;

    // 0x14078283b: mov rax, rdx
    rax = v13576;

    // 0x14078283e: mov r8, rdx
    r8 = v13576;

    // 0x140782848: mov r9, rax
    r9 = v13656;

    // 0x140782856: sub rax, r9
    rax = v13676;

    // 0x140782859: sub rax, r9
    rax = v13683;

    // 0x14078285c: mov rcx, rdx
    rcx = v13576;

    // 0x140782871: add rcx, rax
    rcx = v13691;

    // 0x140782889: add rcx, rax
    rcx = v13745;

    // 0x140782893: mov rdx, rdi
    rdx = v13768;

    // 0x14078289a: add rdi, rcx
    rdi = v13760;

    // 0x1407828a4: mov rcx, rax
    rcx = v13789;

    // 0x1407828ab: add rax, rdi
    rax = v13781;

    // 0x1407828ce: add rcx, r8
    rcx = v13849;

    // 0x1407828d1: mov r10, rdx
    r10 = v13772;

    // 0x1407828d8: add r10, rcx
    r10 = v13853;

    // 0x1407828e8: mov rdx, r10
    rdx = v13870;

    // 0x1407828ee: mov r9, rdx
    r9 = v13889;

    // 0x140782906: mov rdx, r10
    rdx = v13870;

    // 0x140782935: mov rsi, r14
    rsi = v13971;

    // 0x140782943: or rsi, r9
    rsi = v13896;

    // 0x14078295e: mov r13, r9
    r13 = v13896;

    // 0x140782961: mov rdx, r9
    rdx = v13896;

    // 0x14078298f: mov r9, rsi
    r9 = v14059;

    // 0x1407829bd: or r15, r10
    r15 = v14218;

    // 0x1407829e5: mov r10, rdx
    r10 = v14294;

    // 0x140782a2b: mov rcx, r15
    rcx = v14225;

    // 0x140782a31: or rcx, rax
    rcx = v14405;

    // 0x140782a3e: mov r8, rcx
    r8 = v14423;

    // 0x140782a41: mov r9, rcx
    r9 = v14423;

    // 0x140782a44: xor r8, rdi
    r8 = v14430;

    // 0x140782a4b: mov rcx, r8
    rcx = v14443;

    // 0x140782a52: mov rax, r8
    rax = v14443;

    // 0x140782a6d: mov r8, r9
    r8 = v14434;

    // 0x140782a70: xor r8, rdi
    r8 = v14483;

    // 0x140782a77: mov rcx, r8
    rcx = v14494;

    // 0x140782a7e: mov r10, r8
    r10 = v14494;

    // 0x140782a92: mov rbx, r10
    rbx = v14530;

    // 0x140782aac: mov r8, r9
    r8 = v14434;

    // 0x140782aaf: mov r10, r9
    r10 = v14434;

    // 0x140782ab6: xor r8, rax
    r8 = v14552;

    // 0x140782abd: mov rcx, r8
    rcx = v14576;

    // 0x140782ac4: mov r9, r8
    r9 = v14576;

    // 0x140782aeb: or rcx, rdi
    rcx = v14545;

    // 0x140782afb: mov r8, r10
    r8 = v14556;

    // 0x140782afe: xor r8, rdi
    r8 = v14659;

    // 0x140782b05: mov rcx, r8
    rcx = v14670;

    // 0x140782b0c: mov r9, r8
    r9 = v14670;

    // 0x140782b4c: mov rax, qword ptr [rbp - 0x118]
    rax = v13620;

    // 0x140782b53: imul rax, rcx
    rax = v14767;

    // 0x140782b64: mov r8, qword ptr [rbp - 0x10]
    r8 = v7284;

    // 0x140782b72: mov rdi, qword ptr [rbp - 0x150]
    rdi = v13589;

    // 0x140782b7c: mov r12, qword ptr [rbp - 0x50]
    r12 = v13576;

    // 0x140782b80: mov rax, r12
    rax = v14813;

    // 0x140782b9b: mov rcx, rax
    rcx = v14837;

    // 0x140782b9e: mov r10, rdx
    r10 = v14838;

    // 0x140782bab: mov rax, r12
    rax = v14813;

    // 0x140782bc5: mov r15, rax
    r15 = v14870;

    // 0x140782bff: imul rax, qword ptr [rbp - 0x160]
    rax = t84;

    // 0x140782c0e: add r15, rcx
    r15 = v14842;

    // 0x140782c1e: mov r12, r15
    r12 = v14957;

    // 0x140782c2e: mov rax, r15
    rax = v14957;

    // 0x140782c89: mov rdi, r15
    rdi = v14957;

    // 0x140782ca3: mov rax, r15
    rax = v14957;

    // 0x140782caa: mov rdx, rdi
    rdx = v15214;

    // 0x140782cc0: mov r9, r15
    r9 = v14957;

    // 0x140782cc7: mov r14, rdi
    r14 = v15214;

    // 0x140782cf9: or rcx, r14
    rcx = v15397;

    // 0x140782d07: mov r10, rdi
    r10 = v15214;

    // 0x140782d74: or rcx, rax
    rcx = v15595;

    // 0x140782d77: mov r8, rcx
    r8 = v15611;

    // 0x140782d8b: mov rax, rcx
    rax = v15629;

    // 0x140782d9b: mov r9, rax
    r9 = v15640;

    // 0x140782d9e: mov rcx, rdx
    rcx = v15641;

    // 0x140782da5: mov rax, r8
    rax = v15622;

    // 0x140782db7: add rax, r9
    rax = v15645;

    // 0x140782dbf: mov r11, qword ptr [rbp - 8]
    r11 = v11577;

    // 0x140782dc3: sub r11d, eax
    r11 = t59;

    // 0x140782dd0: and r11d, r9d
    r11 = t85;

    // 0x140782dd3: mov rdi, rax
    rdi = v15668;

    // 0x140782df5: mov r14, qword ptr [rbp - 0x18]
    r14 = v11783;

    // 0x140782df9: add r14d, ebx
    r14 = t67;

    // 0x140782dfc: mov r8d, r14d
    r8 = t67;

    // 0x140782dff: shl r14, 0x1e
    r14 = t86;

    // 0x140782e03: or r11, r14
    r11 = t87;

    // 0x140782e11: and r8d, r9d
    r8 = t88;

    // 0x140782e3d: mov rax, qword ptr [rbp - 0xa8]
    rax = v11971;

    // 0x140782e44: add al, dl
    rax = t89;

    // 0x140782e46: sub al, sil
    rax = t89;

    // 0x140782e49: movzx eax, al
    rax = t90;

    // 0x140782e4c: shl rax, 0x3c
    rax = t91;

    // 0x140782e50: mov rcx, r11
    rcx = v15800;

    // 0x140782e53: and rcx, r10
    rcx = t92;

    // 0x140782e56: or rcx, rax
    rcx = t93;

    // 0x140782e63: mov rsi, rcx
    rsi = v15947;

    // 0x140782e66: mov rax, rcx
    rax = v15947;

    // 0x140782e69: xor rsi, rdx
    rsi = t94;

    // 0x140782e6c: imul rsi, rdx
    rsi = t95;

    // 0x140782e70: mov rcx, rsi
    rcx = v15967;

    // 0x140782e73: shr rcx, 0x3c
    rcx = t96;

    // 0x140782e77: mov rdi, rsi
    rdi = v15967;

    // 0x140782e7a: shr rdi, 0x20
    rdi = t97;

    // 0x140782e7e: shr rdi, cl
    rdi = t98;

    // 0x140782e81: xor rdi, rsi
    rdi = t99;

    // 0x140782e84: mov r9, rdi
    r9 = v15996;

    // 0x140782e91: mov rdi, rax
    rdi = v15958;

    // 0x140782e94: xor rdi, rsi
    rdi = t100;

    // 0x140782e97: imul rdi, rsi
    rdi = t101;

    // 0x140782e9b: mov rcx, rdi
    rcx = v16016;

    // 0x140782e9e: shr rcx, 0x3c
    rcx = t102;

    // 0x140782ea2: mov r8, rdi
    r8 = v16016;

    // 0x140782ea5: shr r8, 0x20
    r8 = t103;

    // 0x140782ea9: shr r8, cl
    r8 = t104;

    // 0x140782eac: imul r9, rdx
    r9 = t105;

    // 0x140782eb0: xor r8, rdi
    r8 = t106;

    // 0x140782eb3: imul r8, rsi
    r8 = t107;

    // 0x140782eb7: xor r8, r9
    r8 = t108;

    // 0x140782ec9: sete sil
    rsi = t109;

    // 0x140782ed7: mov rdi, rax
    rdi = v15958;

    // 0x140782ede: xor rdi, rdx
    rdi = t110;

    // 0x140782ee1: imul rdi, rdx
    rdi = t111;

    // 0x140782ee5: mov rcx, rdi
    rcx = v16108;

    // 0x140782ee8: shr rcx, 0x3c
    rcx = t112;

    // 0x140782eec: mov r8, rdi
    r8 = v16108;

    // 0x140782eef: shr r8, 0x20
    r8 = t113;

    // 0x140782ef3: shr r8, cl
    r8 = t114;

    // 0x140782ef6: xor r8, rdi
    r8 = t115;

    // 0x140782ef9: imul r8, rdx
    r8 = t116;

    // 0x140782efd: xor r8, r9
    r8 = t117;

    // 0x140782f00: mov r10, r9
    r10 = v16045;

    // 0x140782f19: sete dl
    rdx = t118;

    // 0x140782f26: mov r8, rax
    r8 = v15958;

    // 0x140782f29: xor r8, rdi
    r8 = t119;

    // 0x140782f2c: imul r8, rdi
    r8 = t120;

    // 0x140782f30: mov rcx, r8
    rcx = v16198;

    // 0x140782f33: shr rcx, 0x3c
    rcx = t121;

    // 0x140782f37: mov r9, r8
    r9 = v16198;

    // 0x140782f3a: shr r9, 0x20
    r9 = t122;

    // 0x140782f3e: shr r9, cl
    r9 = t123;

    // 0x140782f41: xor r9, r8
    r9 = t124;

    // 0x140782f44: imul r9, rdi
    r9 = t125;

    // 0x140782f48: xor r9, r10
    r9 = t126;

    // 0x140782f5a: sete al
    rax = t127;

    // 0x140782f64: and edx, esi
    rdx = t128;

    // 0x140782f6c: mov rcx, qword ptr [rbp - 0x198]
    rcx = v14785;

    // 0x140782f77: sub rcx, qword ptr [rbp - 0x188]
    rcx = v16292;

    // 0x140782f8b: mov rcx, qword ptr [rbp - 0x150]
    rcx = v14942;

    // 0x140782f92: and ecx, eax
    rcx = t129;

    // 0x140782f94: and ecx, edx
    rcx = t130;

    // 0x140782f9a: mov rax, qword ptr [rbp - 0x190]
    rax = v14879;

    // 0x140782fa1: imul rax, rcx
    rax = t131;

    // 0x140782fa5: add rsi, rax
    rsi = t132;

    // 0x140782fa8: mov rdi, rsi
    rdi = v16353;

    // 0x140782fab: mov rax, qword ptr [rbp - 0x140]
    rax = v14059;

    // 0x140782fb4: mov rdx, qword ptr [rbp - 0x200]
    rdx = v13870;

    // 0x140782fcb: mov rsi, rax
    rsi = v16363;

    // 0x140782fce: mov r9, rax
    r9 = v16363;

    // 0x140782fd7: mov r14, qword ptr [rbp - 0x28]
    r14 = v7312;

    // 0x140782ff0: mov r15, qword ptr [rbp - 0x1b0]
    r15 = v14169;

    // 0x140783025: or rcx, r13
    rcx = v16538;

    // 0x140783028: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v13896;

    // 0x140783033: mov r10, qword ptr [rbp - 0x1d0]
    r10 = v13971;

    // 0x140783056: mov rdx, r15
    rdx = v16454;

    // 0x140783090: mov rax, qword ptr [rbp - 0x1f0]
    rax = v14294;

    // 0x1407830b0: mov rsi, rax
    rsi = v16737;

    // 0x1407830b3: mov rdx, rax
    rdx = v16737;

    // 0x1407830ba: or rcx, rsi
    rcx = v16758;

    // 0x1407830bd: mov r11, rcx
    r11 = v16765;

    // 0x1407830cf: mov rbx, r8
    rbx = v16783;

    // 0x1407830e4: mov rsi, rdi
    rsi = v16810;

    // 0x1407830f2: add rsi, r10
    rsi = v16823;

    // 0x1407830f5: mov r9, rsi
    r9 = v16827;

    // 0x1407830f8: add rsi, rbx
    rsi = v16789;

    // 0x140783154: or rdi, rsi
    rdi = v16939;

    // 0x140783161: mov r12, qword ptr [rbp - 0x10]
    r12 = v7284;

    // 0x14078316f: sub rcx, rdi
    rcx = v17021;

    // 0x140783183: add rdx, rdi
    rdx = v17003;

    // 0x14078318d: mov rcx, qword ptr [rbp - 0x240]
    rcx = v10619;

    // 0x140783194: mov esi, ecx
    rsi = t133;

    // 0x14078319b: and esi, eax
    rsi = t134;

    // 0x14078319d: mov r15d, ecx
    r15 = t135;

    // 0x1407831a0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v13576;

    // 0x1407831a4: sub r15d, edx
    r15 = t135;

    // 0x1407831aa: mov r11, rdx
    r11 = v17088;

    // 0x1407831b0: and r15d, eax
    r15 = t136;

    // 0x1407831b3: mov rdx, rcx
    rdx = v17070;

    // 0x1407831b6: mov r10, rcx
    r10 = v17070;

    // 0x1407831b9: shr rdx, 0x18
    rdx = t137;

    // 0x1407831bd: mov edi, edx
    rdi = t138;

    // 0x1407831c6: and edi, eax
    rdi = t139;

    // 0x1407831c8: mov r8, r11
    r8 = v17100;

    // 0x1407831cb: mov r14, r11
    r14 = v17100;

    // 0x1407831ee: lea r9d, [rsi + rdx]
    r9 = t140;

    // 0x1407831f2: mov r11d, r9d
    r11 = t140;

    // 0x1407831f5: shl r9, 0x18
    r9 = t141;

    // 0x1407831f9: or r15, r9
    r15 = t142;

    // 0x1407831ff: and r11d, eax
    r11 = t143;

    // 0x140783202: mov rax, r10
    rax = v17120;

    // 0x140783205: shr rax, 0x30
    rax = t144;

    // 0x140783210: mov r9, r14
    r9 = v17153;

    // 0x14078324d: add edi, eax
    rdi = t145;

    // 0x14078324f: sub edi, r10d
    rdi = t145;

    // 0x140783252: shl rdi, 0x30
    rdi = t146;

    // 0x140783260: and r15, rax
    r15 = t147;

    // 0x140783263: or r15, rdi
    r15 = t148;

    // 0x140783270: mov r10, r15
    r10 = v17404;

    // 0x140783273: mov rax, r15
    rax = v17404;

    // 0x140783276: xor r10, r8
    r10 = t149;

    // 0x140783279: imul r10, r8
    r10 = t150;

    // 0x14078327d: mov rcx, r10
    rcx = v17424;

    // 0x140783280: shr rcx, 0x3c
    rcx = t151;

    // 0x140783284: mov r15, r10
    r15 = v17424;

    // 0x140783287: shr r15, 0x20
    r15 = t152;

    // 0x14078328b: shr r15, cl
    r15 = t153;

    // 0x140783298: mov rsi, rax
    rsi = v17415;

    // 0x14078329b: xor rsi, rdi
    rsi = t154;

    // 0x14078329e: imul rsi, rdi
    rsi = t155;

    // 0x1407832a2: mov rcx, rsi
    rcx = v17464;

    // 0x1407832a5: shr rcx, 0x3c
    rcx = t156;

    // 0x1407832a9: mov r9, rsi
    r9 = v17464;

    // 0x1407832ac: shr r9, 0x20
    r9 = t157;

    // 0x1407832b0: shr r9, cl
    r9 = t158;

    // 0x1407832b3: xor r15, r10
    r15 = t159;

    // 0x1407832b6: imul r15, r8
    r15 = t160;

    // 0x1407832d6: mov rbx, r10
    rbx = v17506;

    // 0x1407832d9: xor rbx, r8
    rbx = v17510;

    // 0x1407832e0: mov rcx, rbx
    rcx = v17521;

    // 0x1407832e7: mov r11, rbx
    r11 = v17521;

    // 0x1407832f1: xor r9, rsi
    r9 = t161;

    // 0x1407832f4: imul r9, rdi
    r9 = t162;

    // 0x140783309: mov rdi, r10
    rdi = v17506;

    // 0x14078330c: xor rdi, rsi
    rdi = v17572;

    // 0x140783313: mov rcx, rdi
    rcx = v17583;

    // 0x14078331a: mov r14, rdi
    r14 = v17583;

    // 0x14078332b: xor r15, r9
    r15 = t163;

    // 0x14078333c: mov rcx, r15
    rcx = v17623;

    // 0x14078333f: neg rcx
    rcx = t164;

    // 0x140783342: mov r13, rcx
    r13 = v17660;

    // 0x140783356: sub rdi, r15
    rdi = t165;

    // 0x140783359: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7331;

    // 0x140783388: mov r14, r10
    r14 = v17506;

    // 0x14078338b: xor r14, rsi
    r14 = v17734;

    // 0x140783392: mov rcx, r14
    rcx = v17745;

    // 0x140783399: mov r15, r14
    r15 = v17745;

    // 0x1407833c4: xor r10, r14
    r10 = v17801;

    // 0x1407833cb: mov rcx, r10
    rcx = v17810;

    // 0x1407833d2: mov r15, r10
    r15 = v17810;

    // 0x140783411: mov r10, rax
    r10 = v17415;

    // 0x140783414: xor r10, rsi
    r10 = t166;

    // 0x140783417: imul r10, rsi
    r10 = t167;

    // 0x14078341b: mov rcx, r10
    rcx = v17911;

    // 0x14078341e: shr rcx, 0x3c
    rcx = t168;

    // 0x140783422: mov r11, r10
    r11 = v17911;

    // 0x140783425: shr r11, 0x20
    r11 = t169;

    // 0x140783429: shr r11, cl
    r11 = t170;

    // 0x14078342c: xor r11, r10
    r11 = t171;

    // 0x14078342f: imul r11, rsi
    r11 = t172;

    // 0x140783433: xor r11, r9
    r11 = t173;

    // 0x140783442: xor r10, r11
    r10 = t174;

    // 0x140783445: sete cl
    rcx = t175;

    // 0x140783456: mov rbx, rax
    rbx = v17415;

    // 0x140783460: xor rbx, r11
    rbx = t176;

    // 0x140783463: imul rbx, r11
    rbx = t177;

    // 0x140783467: mov rcx, rbx
    rcx = v18009;

    // 0x14078346a: shr rcx, 0x3c
    rcx = t178;

    // 0x14078346e: mov rsi, rbx
    rsi = v18009;

    // 0x140783471: shr rsi, 0x20
    rsi = t179;

    // 0x140783475: shr rsi, cl
    rsi = t180;

    // 0x140783478: xor rsi, rbx
    rsi = t181;

    // 0x14078347b: imul rsi, r11
    rsi = t182;

    // 0x14078347f: xor rsi, r9
    rsi = t183;

    // 0x14078348c: mov rbx, rax
    rbx = v17415;

    // 0x14078348f: xor rbx, r11
    rbx = t184;

    // 0x140783492: imul rbx, r11
    rbx = t185;

    // 0x140783496: mov rcx, rbx
    rcx = v18067;

    // 0x140783499: shr rcx, 0x3c
    rcx = t186;

    // 0x14078349d: mov r14, rbx
    r14 = v18067;

    // 0x1407834a0: shr r14, 0x20
    r14 = t187;

    // 0x1407834a4: shr r14, cl
    r14 = t188;

    // 0x1407834b1: xor rcx, rsi
    rcx = t189;

    // 0x1407834b4: xor r14, rbx
    r14 = t190;

    // 0x1407834b7: imul r14, r11
    r14 = t191;

    // 0x1407834bb: xor r14, r9
    r14 = t192;

    // 0x1407834c8: xor rax, r14
    rax = t193;

    // 0x1407834cb: or rax, rcx
    rax = t194;

    // 0x1407834d7: or r10, rax
    r10 = t195;

    // 0x1407834da: setne cl
    rcx = t196;

    // 0x1407834dd: and r15d, ecx
    r15 = t197;

    // 0x1407834ea: mov r10, qword ptr [rbp - 0x68]
    r10 = v14434;

    // 0x1407834ee: xor r10, r9
    r10 = v18174;

    // 0x1407834f5: mov rcx, r10
    rcx = v18185;

    // 0x1407834fc: mov rsi, r10
    rsi = v18185;

    // 0x14078351b: mov rbx, qword ptr [rbp - 0x130]
    rbx = v8872;

    // 0x140783522: mov r11, rbx
    r11 = v18234;

    // 0x140783525: xor r11, r10
    r11 = v18232;

    // 0x14078352c: mov rcx, r11
    rcx = v18245;

    // 0x140783533: mov r9, r11
    r9 = v18245;

    // 0x140783562: mov r11, rbx
    r11 = v18234;

    // 0x140783565: mov r14, rbx
    r14 = v18234;

    // 0x140783568: xor r11, rsi
    r11 = v18306;

    // 0x14078356f: mov rcx, r11
    rcx = v18319;

    // 0x140783576: mov r10, r11
    r10 = v18319;

    // 0x1407835a1: xor rbx, r11
    rbx = v18375;

    // 0x1407835a8: mov rcx, rbx
    rcx = v18384;

    // 0x1407835af: mov r9, rbx
    r9 = v18384;

    // 0x1407835cd: mov rbx, r14
    rbx = v18310;

    // 0x1407835d0: mov r12, r14
    r12 = v18310;

    // 0x1407835d3: xor rbx, r11
    rbx = v18431;

    // 0x1407835da: mov rcx, rbx
    rcx = v18444;

    // 0x1407835e1: mov r14, rbx
    r14 = v18444;

    // 0x14078361a: or r15, r8
    r15 = v18167;

    // 0x140783624: imul rdi, r15
    rdi = t198;

    // 0x140783628: mov r9, r13
    r9 = v17668;

    // 0x14078362b: sub r9, rdi
    r9 = t199;

    // 0x14078362e: mov r11, qword ptr [rbp - 0x48]
    r11 = v14731;

    // 0x140783639: lea r8, [rax + r9]
    r8 = t200;

    // 0x14078364e: mov r13, rax
    r13 = v18598;

    // 0x14078365b: mov r11, r12
    r11 = v18435;

    // 0x14078365e: xor r11, rsi
    r11 = v18607;

    // 0x140783665: mov rcx, r11
    rcx = v18618;

    // 0x14078366c: mov rax, r11
    rax = v18618;

    // 0x140783680: sub rax, qword ptr [rbp - 0xd0]
    rax = t201;

    // 0x14078368e: mov rsi, rax
    rsi = v18665;

    // 0x140783691: sub rsi, rdi
    rsi = t202;

    // 0x140783694: sub rsi, r8
    rsi = v18686;

    // 0x1407836b3: mov r14, rax
    r14 = v18704;

    // 0x1407836b6: xor r14, rbx
    r14 = v18708;

    // 0x1407836bd: mov rcx, r14
    rcx = v18719;

    // 0x1407836c4: mov r11, r14
    r11 = v18719;

    // 0x1407836d8: add r10, rsi
    r10 = t203;

    // 0x1407836ec: mov r14, rax
    r14 = v18704;

    // 0x1407836ef: xor r14, rbx
    r14 = v18769;

    // 0x1407836f6: mov rcx, r14
    rcx = v18780;

    // 0x1407836fd: mov rsi, r14
    rsi = v18780;

    // 0x14078371b: mov r14, rax
    r14 = v18704;

    // 0x140783725: xor r14, rbx
    r14 = v18827;

    // 0x14078372c: mov rcx, r14
    rcx = v18849;

    // 0x140783733: mov r15, r14
    r15 = v18849;

    // 0x14078376e: mov r14, rax
    r14 = v18704;

    // 0x140783771: xor r14, rbx
    r14 = v18921;

    // 0x140783778: mov rcx, r14
    rcx = v18932;

    // 0x14078377f: mov r15, r14
    r15 = v18932;

    // 0x1407837ba: mov r11, qword ptr [rbp - 8]
    r11 = v15958;

    // 0x1407837be: xor r11, rsi
    r11 = t204;

    // 0x1407837c1: imul r11, rsi
    r11 = t205;

    // 0x1407837c5: mov rcx, r11
    rcx = v19030;

    // 0x1407837c8: shr rcx, 0x3c
    rcx = t206;

    // 0x1407837cc: mov rax, r11
    rax = v19030;

    // 0x1407837cf: shr rax, 0x20
    rax = t207;

    // 0x1407837d3: shr rax, cl
    rax = t208;

    // 0x1407837d6: xor rax, r11
    rax = t209;

    // 0x1407837d9: imul rax, rsi
    rax = t210;

    // 0x1407837dd: xor rax, qword ptr [rbp - 0x118]
    rax = t211;

    // 0x1407837e4: mov rcx, rax
    rcx = v19070;

    // 0x1407837ee: mov rax, qword ptr [rbp - 0x28]
    rax = v7312;

    // 0x1407837f2: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v16262;

    // 0x140783803: mov r11, qword ptr [rbp - 0x30]
    r11 = v16329;

    // 0x14078380e: sub r9, r8
    r9 = v18553;

    // 0x140783811: sub r9, r10
    r9 = v19135;

    // 0x14078381e: add rax, r9
    rax = t212;

    // 0x140783825: mov r12, rbx
    r12 = v19108;

    // 0x14078382f: sub r9, rax
    r9 = v19143;

    // 0x140783832: add r9, rcx
    r9 = t213;

    // 0x14078383f: add rcx, r9
    rcx = t214;

    // 0x140783846: mov r15, rdx
    r15 = v19101;

    // 0x140783850: sub r9, rcx
    r9 = v19186;

    // 0x14078385d: add rdx, r9
    rdx = t215;

    // 0x140783860: add rdi, qword ptr [rbp - 0x208]
    rdi = t216;

    // 0x140783867: add rdi, r8
    rdi = v19239;

    // 0x14078386a: add rdi, r10
    rdi = v19247;

    // 0x14078386d: add rdi, rax
    rdi = v19255;

    // 0x140783870: add rdi, rcx
    rdi = v19263;

    // 0x14078387d: add rax, rdi
    rax = t217;

    // 0x140783884: add rax, rdx
    rax = v19281;

    // 0x1407838a0: mov rbx, r13
    rbx = v18605;

    // 0x1407838a3: mov rcx, qword ptr [rbp - 0x148]
    rcx = v10554;

    // 0x1407838ca: add rbx, rcx
    rbx = v19335;

    // 0x1407838db: sub rax, rcx
    rax = t218;

    // 0x1407838de: add rax, r13
    rax = t219;

    // 0x1407838e1: add rax, r14
    rax = v19378;

    // 0x1407838e4: sub r14, rcx
    r14 = t220;

    // 0x1407838e7: mov rcx, r15
    rcx = v19208;

    // 0x1407838ea: or rcx, r12
    rcx = v19165;

    // 0x1407838f5: add rbx, rax
    rbx = v19353;

    // 0x140783902: mov r9, qword ptr [rbp - 8]
    r9 = v15958;

    // 0x140783906: mov rdi, r9
    rdi = v19436;

    // 0x140783909: xor rdi, rdx
    rdi = t221;

    // 0x14078390c: imul rdi, rdx
    rdi = t222;

    // 0x140783910: mov rcx, rdi
    rcx = v19447;

    // 0x140783913: shr rcx, 0x3c
    rcx = t223;

    // 0x140783917: mov rsi, rdi
    rsi = v19447;

    // 0x14078391a: shr rsi, 0x20
    rsi = t224;

    // 0x14078391e: shr rsi, cl
    rsi = t225;

    // 0x140783921: sub r14, rax
    r14 = v19394;

    // 0x14078392e: xor r9, rax
    r9 = t226;

    // 0x140783931: imul r9, rax
    r9 = t227;

    // 0x140783935: mov rcx, r9
    rcx = v19493;

    // 0x140783938: shr rcx, 0x3c
    rcx = t228;

    // 0x14078393c: mov r8, r9
    r8 = v19493;

    // 0x14078393f: shr r8, 0x20
    r8 = t229;

    // 0x140783943: shr r8, cl
    r8 = t230;

    // 0x140783946: xor rsi, rdi
    rsi = t231;

    // 0x140783949: imul rsi, rdx
    rsi = t232;

    // 0x14078394d: xor r8, r9
    r8 = t233;

    // 0x140783950: imul r8, rax
    r8 = t234;

    // 0x140783954: xor r8, rsi
    r8 = t235;

    // 0x140783957: mov ecx, r8d
    rcx = t236;

    // 0x14078395a: xor cl, 0xae
    rcx = t237;

    // 0x14078395d: add cl, 0x96
    rcx = t238;

    // 0x14078396a: xor rax, r8
    rax = t239;

    // 0x14078396d: mov r12, r8
    r12 = v19544;

    // 0x140783981: add rdx, rax
    rdx = t240;

    // 0x14078398e: adc r9, 3
    r9 = t241;

    // 0x140783992: and r9d, 3
    r9 = t242;

    // 0x14078399b: mov rax, r9
    rax = v19630;

    // 0x1407839a3: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v14817;

    // 0x1407839ae: add rsi, rax
    rsi = v19639;

    // 0x1407839bb: and rdx, rax
    rdx = t243;

    // 0x1407839c2: mov rax, rdx
    rax = v19659;

    // 0x1407839cc: mov r15, rdx
    r15 = v19680;

    // 0x1407839cf: mov r10, rsi
    r10 = v19649;

    // 0x1407839da: add r10, rax
    r10 = v19679;

    // 0x1407839e0: mov rax, r10
    rax = v19702;

    // 0x1407839ed: add r11, r14
    r11 = v19476;

    // 0x1407839f5: add r11, rbx
    r11 = v19426;

    // 0x140783a0d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v10567;

    // 0x140783a14: imul rdx, r11
    rdx = t244;

    // 0x140783a18: mov rax, qword ptr [rbp - 0x48]
    rax = v18563;

    // 0x140783a1c: or rax, qword ptr [rbp - 0x18]
    rax = v18516;

    // 0x140783a36: add rdi, rdx
    rdi = v19775;

    // 0x140783a39: mov r8, rdi
    r8 = v19800;

    // 0x140783a4a: imul rcx, r11
    rcx = t245;

    // 0x140783a4e: imul r11, rsi
    r11 = t246;

    // 0x140783a5c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7284;

    // 0x140783a70: mov rbx, qword ptr [rbp - 0x70]
    rbx = v19314;

    // 0x140783a9f: add rcx, rax
    rcx = v19816;

    // 0x140783aa2: mov rsi, r11
    rsi = v19820;

    // 0x140783aa5: add rsi, rax
    rsi = v19919;

    // 0x140783aad: add rdx, rsi
    rdx = t247;

    // 0x140783ab0: sub rdx, rcx
    rdx = v19933;

    // 0x140783abd: add rax, rdx
    rax = t248;

    // 0x140783ac0: add r8, rcx
    r8 = v19808;

    // 0x140783ac3: sub rsi, rcx
    rsi = v19921;

    // 0x140783acb: add r8, rax
    r8 = v19959;

    // 0x140783ad2: sub rsi, rax
    rsi = v19967;

    // 0x140783ae6: mov r11, r10
    r11 = v19702;

    // 0x140783af0: mov ecx, r12d
    rcx = t249;

    // 0x140783af3: xor cl, 0xe1
    rcx = t250;

    // 0x140783af6: add cl, 0x56
    rcx = t251;

    // 0x140783afc: or al, cl
    rax = t252;

    // 0x140783afe: lea esi, [r11 + rcx]
    rsi = t253;

    // 0x140783b02: mov r12d, esi
    r12 = t253;

    // 0x140783b05: sub sil, al
    rsi = t254;

    // 0x140783b18: mov eax, ecx
    rax = t255;

    // 0x140783b1a: and al, 7
    rax = t256;

    // 0x140783b1c: and r12b, 7
    r12 = t257;

    // 0x140783b20: shr cl, 3
    rcx = t258;

    // 0x140783b23: mov edi, ecx
    rdi = t259;

    // 0x140783b25: and dil, 7
    rdi = t260;

    // 0x140783b29: mov rdx, r10
    rdx = v19702;

    // 0x140783b33: seta r14b
    r14 = t261;

    // 0x140783b37: lea r13d, [r14 + rdx]
    r13 = t262;

    // 0x140783b3b: lea eax, [rcx + r13]
    rax = t263;

    // 0x140783b3f: or cl, dl
    rcx = t258;

    // 0x140783b41: mov edx, eax
    rdx = t263;

    // 0x140783b43: and dl, 7
    rdx = t264;

    // 0x140783b46: and sil, 7
    rsi = t254;

    // 0x140783b4d: seta r12b
    r12 = t265;

    // 0x140783b51: add cl, r12b
    rcx = t266;

    // 0x140783b54: sub al, cl
    rax = t267;

    // 0x140783b56: mov ebx, eax
    rbx = t268;

    // 0x140783b58: shl al, 3
    rax = t269;

    // 0x140783b5b: or al, sil
    rax = t269;

    // 0x140783b5e: and bl, 7
    rbx = t270;

    // 0x140783b64: seta sil
    rsi = t271;

    // 0x140783b6b: sete dil
    rdi = t272;

    // 0x140783b6f: and dil, r14b
    rdi = t273;

    // 0x140783b72: or dil, sil
    rdi = t274;

    // 0x140783b77: seta dl
    rdx = t275;

    // 0x140783b7d: sete cl
    rcx = t276;

    // 0x140783b80: and cl, r12b
    rcx = t277;

    // 0x140783b83: or cl, dl
    rcx = t278;

    // 0x140783b85: sub dil, cl
    rdi = t279;

    // 0x140783b88: shl dil, 6
    rdi = t280;

    // 0x140783b8c: and al, 0x3f
    rax = t281;

    // 0x140783b8e: or al, dil
    rax = t282;

    // 0x140783b91: mov rcx, qword ptr [rbp - 0x148]
    rcx = v19544;

    // 0x140783b98: xor cl, 0xb1
    rcx = t283;

    // 0x140783b9b: add cl, 0x67
    rcx = t284;

    // 0x140783b9e: mov r14, r10
    r14 = v19702;

    // 0x140783ba4: mov ecx, eax
    rcx = t285;

    // 0x140783bac: mov r8, r10
    r8 = v19702;

    // 0x140783bbc: mov rax, r10
    rax = v19702;

    // 0x140783bc3: mov rcx, r14
    rcx = v20363;

    // 0x140783bd5: mov rax, r10
    rax = v19702;

    // 0x140783be3: mov r13, r14
    r13 = v20363;

    // 0x140783c1d: or rsi, rdi
    rsi = v20556;

    // 0x140783c24: mov rdi, r8
    rdi = v20372;

    // 0x140783c2e: mov r8, r14
    r8 = v20363;

    // 0x140783c8d: or rcx, rax
    rcx = v20740;

    // 0x140783ca6: mov rdx, qword ptr [rbp - 0x28]
    rdx = v19593;

    // 0x140783cb8: add r9, rax
    r9 = v20772;

    // 0x140783cc9: add rcx, qword ptr [rbp - 0xb8]
    rcx = v19998;

    // 0x140783cd0: mov rax, qword ptr [rbp - 0x30]
    rax = v19117;

    // 0x140783cd8: add rcx, qword ptr [rbp - 8]
    rcx = v19979;

    // 0x140783ce3: mov r13, qword ptr [rbp - 0x18]
    r13 = v18516;

    // 0x140783ce7: mov rcx, r13
    rcx = v20855;

    // 0x140783cea: mov r12, qword ptr [rbp - 0x78]
    r12 = v18605;

    // 0x140783cee: or rcx, r12
    rcx = v20859;

    // 0x140783cf1: mov r15, qword ptr [rbp - 0x48]
    r15 = v18563;

    // 0x140783cf5: or rcx, r15
    rcx = v20868;

    // 0x140783cf8: mov rbx, qword ptr [rbp - 0x40]
    rbx = v19404;

    // 0x140783cfc: or rcx, rbx
    rcx = v20877;

    // 0x140783cff: or rcx, rax
    rcx = v20830;

    // 0x140783d10: mov rdx, rcx
    rdx = v20886;

    // 0x140783d24: add rcx, rax
    rcx = v20912;

    // 0x140783d4e: add rcx, rax
    rcx = v20943;

    // 0x140783d51: imul rcx, qword ptr [rbp - 0x60]
    rcx = t286;

    // 0x140783d67: mov rsi, qword ptr [rbp - 0x108]
    rsi = v12444;

    // 0x140783d6e: mov r10, rsi
    r10 = v20970;

    // 0x140783d94: sete al
    rax = t287;

    // 0x140783d97: mov rcx, qword ptr [rbp - 0x58]
    rcx = v17974;

    // 0x140783d9b: and ecx, eax
    rcx = t288;

    // 0x140783d9d: or ecx, edi
    rcx = t288;

    // 0x140783d9f: mov r11, rcx
    r11 = v21031;

    // 0x140783dba: mov r14, qword ptr [rbp - 0x278]
    r14 = v17415;

    // 0x140783dc1: mov rdi, r14
    rdi = v21048;

    // 0x140783dc4: xor rdi, r8
    rdi = t289;

    // 0x140783dc7: imul rdi, r8
    rdi = t290;

    // 0x140783dcb: mov rcx, rdi
    rcx = v21059;

    // 0x140783dce: shr rcx, 0x3c
    rcx = t291;

    // 0x140783dd2: mov rsi, rdi
    rsi = v21059;

    // 0x140783dd5: shr rsi, 0x20
    rsi = t292;

    // 0x140783dd9: shr rsi, cl
    rsi = t293;

    // 0x140783ddc: xor rsi, rdi
    rsi = t294;

    // 0x140783de9: xor r14, rdi
    r14 = t295;

    // 0x140783dec: imul r14, rdi
    r14 = t296;

    // 0x140783df0: mov rcx, r14
    rcx = v21104;

    // 0x140783df3: shr rcx, 0x3c
    rcx = t297;

    // 0x140783df7: mov rax, r14
    rax = v21104;

    // 0x140783dfa: shr rax, 0x20
    rax = t298;

    // 0x140783dfe: shr rax, cl
    rax = t299;

    // 0x140783e01: imul rsi, r8
    rsi = t300;

    // 0x140783e09: xor rax, r14
    rax = t301;

    // 0x140783e0c: imul rax, rdi
    rax = t302;

    // 0x140783e14: xor rsi, rax
    rsi = t303;

    // 0x140783e25: xor rcx, rsi
    rcx = t304;

    // 0x140783e32: add rax, rcx
    rax = t305;

    // 0x140783e3c: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v12277;

    // 0x140783e46: mov rsi, rax
    rsi = v21199;

    // 0x140783e49: shr rsi, 0x26
    rsi = t306;

    // 0x140783e54: mov edi, esi
    rdi = t307;

    // 0x140783e69: and rax, rsi
    rax = t308;

    // 0x140783e73: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v12255;

    // 0x140783e82: add rdi, rcx
    rdi = v21281;

    // 0x140783e97: add rdi, r9
    rdi = v21042;

    // 0x140783ea2: mov rsi, qword ptr [rbp - 0x130]
    rsi = v8872;

    // 0x140783ead: sub r9, rdi
    r9 = v21042;

    // 0x140783eb0: mov r14, rdi
    r14 = v21325;

    // 0x140783eb3: add rdx, r9
    rdx = v21346;

    // 0x140783eba: mov rdi, rsi
    rdi = v21340;

    // 0x140783ebd: add rcx, r9
    rcx = v21346;

    // 0x140783ece: add rdi, r9
    rdi = v21346;

    // 0x140783ed1: add rsi, r9
    rsi = v21346;

    // 0x140783ed4: add r14, r10
    r14 = v20974;

    // 0x140783edb: sub rcx, rdx
    rcx = v21370;

    // 0x140783ede: sub rdi, rdx
    rdi = v21384;

    // 0x140783ee1: sub rsi, rdx
    rsi = v21392;

    // 0x140783ee4: add r14, rdx
    r14 = v21408;

    // 0x140783eeb: sub rdi, rcx
    rdi = v21420;

    // 0x140783eee: sub rsi, rcx
    rsi = v21428;

    // 0x140783ef1: add r14, rcx
    r14 = v21444;

    // 0x140783ef8: sub rsi, rdi
    rsi = v21456;

    // 0x140783efb: add r14, rdi
    r14 = v21472;

    // 0x140783efe: or rbx, qword ptr [rbp - 0x30]
    rbx = v19117;

    // 0x140783f0d: add r14, rsi
    r14 = v21510;

    // 0x140783f33: mov r12, qword ptr [rbp - 0x50]
    r12 = v13576;

    // 0x140783f45: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v10199;

    // 0x140783f50: add r12, r9
    r12 = v21551;

    // 0x140783f61: mov rax, qword ptr [rbp - 0x68]
    rax = v14434;

    // 0x140783f65: mov r11, rax
    r11 = v21569;

    // 0x140783f68: xor r11, r10
    r11 = v21567;

    // 0x140783f6f: mov rcx, r11
    rcx = v21580;

    // 0x140783f76: mov rdi, r11
    rdi = v21580;

    // 0x140783f7d: shr rdi, cl
    rdi = v21595;

    // 0x140783f80: mov r15, r9
    r15 = v21551;

    // 0x140783f83: sub r15, r12
    r15 = v21609;

    // 0x140783f8a: add r15, rdx
    r15 = v21535;

    // 0x140783f9e: xor rax, rdx
    rax = v21649;

    // 0x140783fa5: mov rcx, rax
    rcx = v21658;

    // 0x140783fac: mov r10, rax
    r10 = v21658;

    // 0x140783fda: sub r9, r13
    r9 = v21551;

    // 0x140783ff3: mov r12, r10
    r12 = v21698;

    // 0x140784013: mov rdx, rbx
    rdx = v21777;

    // 0x140784027: mov r11, rdi
    r11 = v21813;

    // 0x14078402d: mov rdi, rdx
    rdi = v21806;

    // 0x140784030: mov r10, qword ptr [rbp - 0x178]
    r10 = v13738;

    // 0x14078403b: mov rax, qword ptr [rbp - 0x180]
    rax = v13701;

    // 0x140784046: add rax, rdi
    rax = v21833;

    // 0x140784049: mov r8, rax
    r8 = v21843;

    // 0x14078404c: mov rax, qword ptr [rbp - 0x170]
    rax = v13656;

    // 0x140784057: mov rdi, rdx
    rdi = v21855;

    // 0x14078405e: add rdi, r8
    rdi = v21851;

    // 0x140784065: add rdi, r11
    rdi = v21876;

    // 0x14078406c: mov r14, r10
    r14 = v21888;

    // 0x14078406f: mov r8, r10
    r8 = v21888;

    // 0x140784076: add r14, rdi
    r14 = v21880;

    // 0x140784081: add rdx, rbx
    rdx = v21911;

    // 0x140784084: mov rdi, rdx
    rdi = v21922;

    // 0x1407840a2: add r8, rdx
    r8 = v21922;

    // 0x1407840dd: or r10, r8
    r10 = v21973;

    // 0x140784103: add rsi, r9
    rsi = v21728;

    // 0x140784106: add rcx, r9
    rcx = v21728;

    // 0x140784113: mov r9, qword ptr [rbp - 0xa0]
    r9 = v10199;

    // 0x14078412c: sub rdx, r13
    rdx = v22162;

    // 0x14078412f: sub rdi, r13
    rdi = v22168;

    // 0x140784132: mov rax, qword ptr [rbp - 0x50]
    rax = v21563;

    // 0x140784136: add rax, qword ptr [rbp - 0x68]
    rax = v21707;

    // 0x14078413a: add rax, r15
    rax = v21722;

    // 0x140784142: sub rcx, rsi
    rcx = v22150;

    // 0x140784145: sub rdx, rsi
    rdx = v22172;

    // 0x140784148: sub rdi, rsi
    rdi = v22180;

    // 0x14078414b: add rax, rsi
    rax = v22206;

    // 0x140784153: sub rdx, rcx
    rdx = v22218;

    // 0x140784156: sub rdi, rcx
    rdi = v22226;

    // 0x140784159: add rax, rcx
    rax = v22242;

    // 0x140784161: sub rdi, rdx
    rdi = v22254;

    // 0x140784164: add rax, rdx
    rax = v22270;

    // 0x14078416c: add rax, rdi
    rax = v22290;

    // 0x14078417d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v10006;

    // 0x1407841a4: mov rax, qword ptr [rbp - 0xb0]
    rax = v12275;

    // 0x1407841ad: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10214;

    // 0x1407841be: mov r8, rax
    r8 = v22380;

    // 0x1407841cf: xor rcx, qword ptr [rbp - 0x20]
    rcx = t309;

    // 0x1407841dd: add r10, rcx
    r10 = t310;

    // 0x1407841e0: mov r9, r10
    r9 = v22412;

    // 0x1407841e3: shr r9, 0x26
    r9 = t311;

    // 0x1407841f2: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10255;

    // 0x140784200: mov r11, r10
    r11 = v22412;

    // 0x14078420d: and r11, rax
    r11 = t312;

    // 0x140784210: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10222;

    // 0x14078421f: add r9, rcx
    r9 = v22471;

    // 0x140784222: mov rax, qword ptr [rbp - 0x28]
    rax = v21155;

    // 0x140784226: xor eax, dword ptr [rbp - 8]
    rax = t313;

    // 0x140784229: mov ecx, eax
    rcx = t313;

    // 0x14078422b: mov rdi, rax
    rdi = v22493;

    // 0x14078422e: xor cl, 0x1e
    rcx = t314;

    // 0x140784231: add cl, 0xd
    rcx = t315;

    // 0x140784234: mov r14, rcx
    r14 = v22511;

    // 0x14078423b: mov rax, r9
    rax = v22482;

    // 0x140784244: or cl, r14b
    rcx = t316;

    // 0x140784247: lea esi, [rax + r14]
    rsi = t317;

    // 0x14078424b: mov ebx, esi
    rbx = t317;

    // 0x14078424d: sub sil, cl
    rsi = t318;

    // 0x140784268: mov ecx, r14d
    rcx = t319;

    // 0x14078426b: and cl, 0x1f
    rcx = t320;

    // 0x140784274: and bl, 0x1f
    rbx = t321;

    // 0x140784279: seta dl
    rdx = t322;

    // 0x14078427c: and sil, 0x1f
    rsi = t318;

    // 0x140784283: sbb dl, 0
    rdx = t323;

    // 0x140784286: shl dl, 5
    rdx = t324;

    // 0x140784289: or dl, sil
    rdx = t324;

    // 0x14078428c: mov rcx, rdi
    rcx = v22502;

    // 0x14078428f: xor cl, 0xec
    rcx = t325;

    // 0x140784296: mov r12, r9
    r12 = v22482;

    // 0x14078429c: mov ecx, edx
    rcx = t326;

    // 0x1407842b1: mov rax, r9
    rax = v22482;

    // 0x1407842b8: mov rdx, r12
    rdx = v22695;

    // 0x1407842d5: mov r14, r9
    r14 = v22482;

    // 0x1407842dc: mov rax, r12
    rax = v22695;

    // 0x14078430b: or rcx, rax
    rcx = v22880;

    // 0x140784318: mov r8, r12
    r8 = v22695;

    // 0x140784373: mov r13, rcx
    r13 = v22887;

    // 0x140784383: or r13, r9
    r13 = v23090;

    // 0x140784386: mov rax, r13
    rax = v23108;

    // 0x1407843b0: add r13, rax
    r13 = v23126;

    // 0x1407843b3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v21292;

    // 0x1407843b7: mov rax, rdi
    rax = v23168;

    // 0x1407843be: mov rdx, qword ptr [rbp - 8]
    rdx = v22511;

    // 0x1407843c2: lea ecx, [rax + rdx]
    rcx = t327;

    // 0x1407843c5: or al, dl
    rax = t316;

    // 0x1407843c7: mov esi, ecx
    rsi = t327;

    // 0x1407843c9: sub cl, al
    rcx = t328;

    // 0x1407843cb: mov rax, qword ptr [rbp - 0x68]
    rax = v22380;

    // 0x1407843e3: mov rax, rdi
    rax = v23168;

    // 0x1407843ea: and sil, 0x1f
    rsi = t329;

    // 0x1407843f8: and cl, 0x1f
    rcx = t328;

    // 0x1407843fe: sbb dl, 0
    rdx = t330;

    // 0x140784401: shl dl, 5
    rdx = t331;

    // 0x140784404: or dl, cl
    rdx = t331;

    // 0x140784406: mov r8, rdi
    r8 = v23168;

    // 0x140784409: mov rcx, qword ptr [rbp - 0x28]
    rcx = v22665;

    // 0x140784410: mov ecx, edx
    rcx = t332;

    // 0x140784424: mov rax, rdi
    rax = v23168;

    // 0x14078442b: mov rdx, r8
    rdx = v23302;

    // 0x140784443: mov r15, rdi
    r15 = v23168;

    // 0x14078444a: mov r11, r8
    r11 = v23302;

    // 0x140784478: or rcx, rax
    rcx = v23470;

    // 0x140784481: mov r10, r8
    r10 = v23302;

    // 0x140784488: mov rax, rdi
    rax = v23168;

    // 0x1407844d7: mov rdx, qword ptr [rbp - 0x60]
    rdx = v23516;

    // 0x1407844e6: mov rsi, rcx
    rsi = v23477;

    // 0x1407844f6: or rsi, rdx
    rsi = v23693;

    // 0x1407844f9: mov rax, rsi
    rax = v23711;

    // 0x140784529: add rsi, rax
    rsi = v23729;

    // 0x14078452c: mov rax, qword ptr [rbp - 0x68]
    rax = v22380;

    // 0x14078454d: mov r14, rsi
    r14 = v23763;

    // 0x14078455a: and r10d, eax
    r10 = 0x0;

    // 0x14078455d: and r12d, eax
    r12 = 0x0;

    // 0x140784560: and r9d, eax
    r9 = 0x0;

    // 0x140784563: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v11099;

    // 0x140784570: mov rax, qword ptr [rbp - 0x98]
    rax = v11161;

    // 0x1407845b9: mov rdx, rcx
    rdx = v23970;

    // 0x1407845c7: mov rdi, r13
    rdi = v23160;

    // 0x1407845ce: and edi, eax
    rdi = 0x0;

    // 0x1407845e1: and ebx, ecx
    rbx = 0x0;

    // 0x1407845e3: mov r8, r13
    r8 = v23160;

    // 0x1407845e6: shr r8, 0x18
    r8 = 0x0;

    // 0x1407845ea: mov r11, r14
    r11 = v23827;

    // 0x1407845f4: shr r11, 0x18
    r11 = 0x0;

    // 0x1407845ff: and eax, ecx
    rax = 0x0;

    // 0x140784609: mov ecx, dword ptr [rbp - 0x120]
    rcx = 0x0;

    // 0x140784612: seta sil
    rsi = 0x0;

    // 0x140784622: seta r15b
    r15 = 0x0;

    // 0x140413690: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x140413695;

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

    // 0x14041369f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d39008: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d39019: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1408d5151: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1408d5165: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t417;
    *(uint8_t*)0x7fff001fedae = t418;
    *(uint8_t*)0x7fff001fedad = t419;
    *(uint8_t*)0x7fff001fedac = t420;
    *(uint8_t*)0x7fff001fedab = t421;
    *(uint8_t*)0x7fff001fedaa = t422;
    *(uint8_t*)0x7fff001feda9 = t423;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x1408d5195: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdd61837b2faa4fcf;

    // 0x1408d519c: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2837;

    // 0x1408d51ac: cmp r10, rsi
    *(bytes<0>*)<sym> = 0xdd61837b2faa4fd0;

    // 0x1408d51de: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2921;

    // 0x1408d51fb: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v2945;

    // 0x1408d5207: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t424;
    *(uint8_t*)0x7fff001fed56 = t425;
    *(uint8_t*)0x7fff001fed55 = t426;
    *(uint8_t*)0x7fff001fed54 = t427;
    *(uint8_t*)0x7fff001fed53 = t428;
    *(uint8_t*)0x7fff001fed52 = t429;
    *(uint8_t*)0x7fff001fed51 = t430;
    *(uint64_t*)0x7fff001fed50 = v2964;

    // 0x1408d5213: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2977;

    // 0x1408d521f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t431;
    *(uint8_t*)0x7fff001fed96 = t432;
    *(uint8_t*)0x7fff001fed95 = t433;
    *(uint8_t*)0x7fff001fed94 = t434;
    *(uint8_t*)0x7fff001fed93 = t435;
    *(uint8_t*)0x7fff001fed92 = t436;
    *(uint8_t*)0x7fff001fed91 = t437;
    *(uint64_t*)0x7fff001fed90 = v2990;

    // 0x1408d522e: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t438;
    *(uint8_t*)0x7fff001fed46 = t439;
    *(uint8_t*)0x7fff001fed45 = t440;
    *(uint8_t*)0x7fff001fed44 = t441;
    *(uint8_t*)0x7fff001fed43 = t442;
    *(uint8_t*)0x7fff001fed42 = t443;
    *(uint8_t*)0x7fff001fed41 = t444;
    *(uint64_t*)0x7fff001fed40 = v3003;

    // 0x1408d523d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t445;
    *(uint8_t*)0x7fff001fed6e = t446;
    *(uint8_t*)0x7fff001fed6d = t447;
    *(uint8_t*)0x7fff001fed6c = t448;
    *(uint8_t*)0x7fff001fed6b = t449;
    *(uint8_t*)0x7fff001fed6a = t450;
    *(uint8_t*)0x7fff001fed69 = t451;
    *(uint64_t*)0x7fff001fed68 = v3016;

    // 0x1408d524c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3029;

    // 0x1408d5258: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3042;

    // 0x1408d5267: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t452;
    *(uint8_t*)0x7fff001fed36 = t453;
    *(uint8_t*)0x7fff001fed35 = t454;
    *(uint8_t*)0x7fff001fed34 = t455;
    *(uint8_t*)0x7fff001fed33 = t456;
    *(uint8_t*)0x7fff001fed32 = t457;
    *(uint8_t*)0x7fff001fed31 = t458;
    *(uint64_t*)0x7fff001fed30 = v3055;

    // 0x1408d5276: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t459;
    *(uint8_t*)0x7fff001fed2e = t460;
    *(uint8_t*)0x7fff001fed2d = t461;
    *(uint8_t*)0x7fff001fed2c = t462;
    *(uint8_t*)0x7fff001fed2b = t463;
    *(uint8_t*)0x7fff001fed2a = t464;
    *(uint8_t*)0x7fff001fed29 = t465;
    *(uint64_t*)0x7fff001fed28 = v3068;

    // 0x1408d5285: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t466;
    *(uint8_t*)0x7fff001fed26 = t467;
    *(uint8_t*)0x7fff001fed25 = t468;
    *(uint8_t*)0x7fff001fed24 = t469;
    *(uint8_t*)0x7fff001fed23 = t470;
    *(uint8_t*)0x7fff001fed22 = t471;
    *(uint8_t*)0x7fff001fed21 = t472;
    *(uint64_t*)0x7fff001fed20 = v3081;

    // 0x1408d529a: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v3096;

    // 0x1408d52d9: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3160;

    // 0x1408d5353: cmp r10, r8
    *(bytes<0>*)<sym> = 0xb58ec68bc1c5c6a3;

    // 0x1408d5367: cmp rax, r10
    *(bytes<0>*)<sym> = 0xb58ec68bc1c5c6a4;

    // 0x1408d5371: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3297;

    // 0x1408d53ad: cmp rax, r14
    *(bytes<0>*)<sym> = 0x8c1862222333697a;

    // 0x1408d53b0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3244;

    // 0x1408d53d1: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3383;

    // 0x1408d5417: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3502;

    // 0x1408d54cc: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3523;

    // 0x1408d553f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd925b565ee342527;

    // 0x1408d555e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3875;

    // 0x1408d55c1: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3997;

    // 0x1408d55c8: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v4012;

    // 0x1408d55f3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408d55fa: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4069;

    // 0x1408d5640: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408d5647: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4159;

    // 0x1408d565f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3869;

    // 0x1408d5671: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1408d569b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408d56a2: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4280;

    // 0x1408d56a9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4293;

    // 0x1408d56e0: mov qword ptr [rcx + rdx], r13
    *(uint64_t*)0x7fff001fed10 = v3502;

    // 0x1408d572c: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4446;

    // 0x1408d576c: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4519;

    // 0x1408d57ac: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4597;

    // 0x1408d57ec: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4694;

    // 0x1408d592b: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5060;

    // 0x1408d5944: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5088;

    // 0x1408d5a9f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5498;

    // 0x1408d5b2e: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v5696;

    // 0x1408d5b88: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v5788;

    // 0x1408d5ba1: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5829;

    // 0x1408d5bb3: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5862;

    // 0x1408d5bd1: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v5911;

    // 0x1408d5c04: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v5985;

    // 0x1408d5c35: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = 0x69;
    *(uint8_t*)0x7fff001fee46 = 0xf1;
    *(uint8_t*)0x7fff001fee45 = 0xcc;
    *(uint8_t*)0x7fff001fee44 = 0xee;
    *(uint8_t*)0x7fff001fee43 = 0xc0;
    *(uint8_t*)0x7fff001fee42 = 0xd;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v5704;

    // 0x1408d5c38: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
    *(uint64_t*)0x7fff001fee48 = v6019;

    // 0x1408d5c75: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6053;

    // 0x1408d5c8b: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v6112;

    // 0x1408d5caa: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6160;

    // 0x1408d5ce7: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6240;

    // 0x1408d5cff: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6273;

    // 0x1408d5d0d: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v6304;

    // 0x1408d5d36: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6321;

    // 0x1408d5d3d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6351;

    // 0x1408d5d61: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6379;

    // 0x1408d5d8c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6426;

    // 0x1408d5db0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6451;

    // 0x1408d5dd7: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v6498;

    // 0x1408d5e42: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
    *(uint64_t*)0x7fff001fee70 = v6595;

    // 0x1408d5e71: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = 0x51;
    *(uint8_t*)0x7fff001fee8e = 0xf3;
    *(uint8_t*)0x7fff001fee8d = 0xa7;
    *(uint8_t*)0x7fff001fee8c = 0x2b;
    *(uint8_t*)0x7fff001fee8b = 0x34;
    *(uint8_t*)0x7fff001fee8a = 0x47;
    *(uint8_t*)0x7fff001fee89 = 0x1c;
    *(uint64_t*)0x7fff001fee88 = v6641;

    // 0x1408d5e99: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t487;
    *(uint8_t*)0x7fff001fee96 = t488;
    *(uint8_t*)0x7fff001fee95 = t489;
    *(uint8_t*)0x7fff001fee94 = t490;
    *(uint8_t*)0x7fff001fee93 = t491;
    *(uint8_t*)0x7fff001fee92 = t492;
    *(uint8_t*)0x7fff001fee91 = t493;
    *(uint64_t*)0x7fff001fee90 = v6672;

    // 0x1408d5ee7: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v6747;

    // 0x1408d5f2e: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6842;

    // 0x1408d5f56: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6893;

    // 0x1408d5f95: mov qword ptr [r12 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6984;

    // 0x1408d5fc0: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t494;
    *(uint8_t*)0x7fff001fef66 = t495;
    *(uint8_t*)0x7fff001fef65 = t496;
    *(uint8_t*)0x7fff001fef64 = t497;
    *(uint8_t*)0x7fff001fef63 = t498;
    *(uint8_t*)0x7fff001fef62 = t499;
    *(uint8_t*)0x7fff001fef61 = t500;
    *(uint64_t*)0x7fff001fef60 = v7019;

    // 0x1408d6011: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7094;

    // 0x1408d6040: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t501;
    *(uint8_t*)0x7fff001fefb6 = t502;
    *(uint8_t*)0x7fff001fefb5 = t503;
    *(uint8_t*)0x7fff001fefb4 = t504;
    *(uint8_t*)0x7fff001fefb3 = t505;
    *(uint8_t*)0x7fff001fefb2 = t506;
    *(uint8_t*)0x7fff001fefb1 = t507;
    *(uint64_t*)0x7fff001fefb0 = v7129;

    // 0x1408d606f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x38;
    *(uint8_t*)0x7fff001fefde = 0x11;
    *(uint8_t*)0x7fff001fefdd = 0x9b;
    *(uint8_t*)0x7fff001fefdc = 0x4b;
    *(uint8_t*)0x7fff001fefdb = 0xd5;
    *(uint8_t*)0x7fff001fefda = 0x8e;
    *(uint8_t*)0x7fff001fefd9 = 0x2;
    *(uint64_t*)0x7fff001fefd8 = v7182;

    // 0x140781673: push rbp
    *(uint8_t*)0x7fff001fee37 = t508;
    *(uint8_t*)0x7fff001fee36 = t509;
    *(uint8_t*)0x7fff001fee35 = t510;
    *(uint8_t*)0x7fff001fee34 = t511;
    *(uint8_t*)0x7fff001fee33 = t512;
    *(uint8_t*)0x7fff001fee32 = t513;
    *(uint8_t*)0x7fff001fee31 = t514;
    *(uint64_t*)0x7fff001fee30 = v7255;

    // 0x1407816a7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x694530b3f7313daa;

    // 0x1407816b9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8f37a5bc3c5c21ec;

    // 0x1407816c3: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7331;

    // 0x1407816d1: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8f37a5bc3c5c21eb;

    // 0x1407816d7: mov byte ptr [rbp - 0x31], cl
    *(uint8_t*)0x7fff001fedff = 0x1;

    // 0x1407816df: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v7312;

    // 0x1407816e8: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7384;

    // 0x1407816fc: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7399;

    // 0x140781717: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7282;

    // 0x14078171e: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v7463;

    // 0x14078173c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7493;

    // 0x14078175d: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x38;
    *(uint8_t*)0x7fff001fee26 = 0x11;
    *(uint8_t*)0x7fff001fee25 = 0x9b;
    *(uint8_t*)0x7fff001fee24 = 0x4b;
    *(uint8_t*)0x7fff001fee23 = 0xd5;
    *(uint8_t*)0x7fff001fee22 = 0x8e;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v7284;

    // 0x14078179c: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v7611;

    // 0x1407817c1: mov qword ptr [rbp - 0x2f8], r9
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v7634;

    // 0x1407817cf: mov qword ptr [rbp - 0x2f0], rdx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v7654;

    // 0x14078181c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7746;

    // 0x140781869: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781871: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781884: mov qword ptr [rbp - 0x218], r12
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x7f;
    *(uint8_t*)0x7fff001fec1c = 0xff;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x1f;
    *(uint8_t*)0x7fff001fec19 = 0xee;
    *(uint64_t*)0x7fff001fec18 = v6603;

    // 0x1407818b0: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407818bd: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407818d0: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407818dd: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078197d: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v8281;

    // 0x14078198e: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8331;

    // 0x1407819a2: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407819ab: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407819d1: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8329;

    // 0x1407819e2: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v8470;

    // 0x1407819f4: mov qword ptr [rbp - 0x300], r11
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v8499;

    // 0x140781a05: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781a11: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781a24: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781a32: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781a83: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v8737;

    // 0x140781ae4: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v8851;

    // 0x140781af9: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v8872;

    // 0x140781b14: mov qword ptr [rbp - 0x2c8], r11
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v8893;

    // 0x140781b22: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v8913;

    // 0x140781b51: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x140781b62: cmp sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781b69: cmp sil, cl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140781bcb: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781bd3: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781c11: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781c1e: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781c31: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781c3e: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781cc1: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v9541;

    // 0x140781ccd: mov dword ptr [rbp - 0x234], ecx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x140781ce1: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v9590;

    // 0x140781cf3: cmp dword ptr [rbp - 0x7c], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781cfc: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781d26: mov qword ptr [rbp - 0x2b8], r14
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v9494;

    // 0x140781d37: mov qword ptr [rbp - 0x2e8], r9
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v9737;

    // 0x140781d49: mov qword ptr [rbp - 0x2e0], r14
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v9766;

    // 0x140781d5a: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781d66: test edi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781d78: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781d86: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781de1: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10006;

    // 0x140781df6: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v10021;

    // 0x140781e11: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v10066;

    // 0x140781e74: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v10180;

    // 0x140781e80: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v10199;

    // 0x140781ea5: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10222;

    // 0x140781eb2: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10214;

    // 0x140781ebd: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10255;

    // 0x140781f03: cmp sil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781f0a: cmp sil, cl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x140781f71: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781f7a: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140781f84: mov qword ptr [rbp - 0x208], rdi
    *(uint64_t*)0x7fff001fec28 = v10541;

    // 0x140781f90: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t515;
    *(uint8_t*)0x7fff001fecee = t516;
    *(uint8_t*)0x7fff001feced = t517;
    *(uint8_t*)0x7fff001fecec = t518;
    *(uint8_t*)0x7fff001feceb = t519;
    *(uint8_t*)0x7fff001fecea = t520;
    *(uint8_t*)0x7fff001fece9 = t521;
    *(uint64_t*)0x7fff001fece8 = v10554;

    // 0x140781f9c: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t522;
    *(uint8_t*)0x7fff001fed7e = t523;
    *(uint8_t*)0x7fff001fed7d = t524;
    *(uint8_t*)0x7fff001fed7c = t525;
    *(uint8_t*)0x7fff001fed7b = t526;
    *(uint8_t*)0x7fff001fed7a = t527;
    *(uint8_t*)0x7fff001fed79 = t528;
    *(uint64_t*)0x7fff001fed78 = v10567;

    // 0x140781fa8: mov qword ptr [rbp - 0x1b8], rdi
    *(uint64_t*)0x7fff001fec78 = v10580;

    // 0x140781fb4: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t529;
    *(uint8_t*)0x7fff001fedd6 = t530;
    *(uint8_t*)0x7fff001fedd5 = t531;
    *(uint8_t*)0x7fff001fedd4 = t532;
    *(uint8_t*)0x7fff001fedd3 = t533;
    *(uint8_t*)0x7fff001fedd2 = t534;
    *(uint8_t*)0x7fff001fedd1 = t535;
    *(uint64_t*)0x7fff001fedd0 = v10593;

    // 0x140781fc0: mov qword ptr [rbp - 0x220], rdi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x1;
    *(uint8_t*)0x7fff001fec13 = 0x40;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x3d;
    *(uint64_t*)0x7fff001fec10 = v10606;

    // 0x140781fcf: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = t536;
    *(uint8_t*)0x7fff001febf6 = t537;
    *(uint8_t*)0x7fff001febf5 = t538;
    *(uint8_t*)0x7fff001febf4 = t539;
    *(uint8_t*)0x7fff001febf3 = t540;
    *(uint8_t*)0x7fff001febf2 = t541;
    *(uint8_t*)0x7fff001febf1 = t542;
    *(uint64_t*)0x7fff001febf0 = v10619;

    // 0x140781fde: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t543;
    *(uint8_t*)0x7fff001fecd6 = t544;
    *(uint8_t*)0x7fff001fecd5 = t545;
    *(uint8_t*)0x7fff001fecd4 = t546;
    *(uint8_t*)0x7fff001fecd3 = t547;
    *(uint8_t*)0x7fff001fecd2 = t548;
    *(uint8_t*)0x7fff001fecd1 = t549;
    *(uint64_t*)0x7fff001fecd0 = v10632;

    // 0x140781fed: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10645;

    // 0x140781ffc: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t550;
    *(uint8_t*)0x7fff001fed56 = t551;
    *(uint8_t*)0x7fff001fed55 = t552;
    *(uint8_t*)0x7fff001fed54 = t553;
    *(uint8_t*)0x7fff001fed53 = t554;
    *(uint8_t*)0x7fff001fed52 = t555;
    *(uint8_t*)0x7fff001fed51 = t556;
    *(uint64_t*)0x7fff001fed50 = v10658;

    // 0x14078200b: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v10671;

    // 0x14078201a: mov qword ptr [rbp - 0x2b0], rdi
    *(uint8_t*)0x7fff001feb87 = t557;
    *(uint8_t*)0x7fff001feb86 = t558;
    *(uint8_t*)0x7fff001feb85 = t559;
    *(uint8_t*)0x7fff001feb84 = t560;
    *(uint8_t*)0x7fff001feb83 = t561;
    *(uint8_t*)0x7fff001feb82 = t562;
    *(uint8_t*)0x7fff001feb81 = t563;
    *(uint64_t*)0x7fff001feb80 = v10684;

    // 0x140782029: mov qword ptr [rbp - 0x260], rdi
    *(uint8_t*)0x7fff001febd7 = t564;
    *(uint8_t*)0x7fff001febd6 = t565;
    *(uint8_t*)0x7fff001febd5 = t566;
    *(uint8_t*)0x7fff001febd4 = t567;
    *(uint8_t*)0x7fff001febd3 = t568;
    *(uint8_t*)0x7fff001febd2 = t569;
    *(uint8_t*)0x7fff001febd1 = t570;
    *(uint64_t*)0x7fff001febd0 = v10697;

    // 0x140782042: mov qword ptr [rdi + rdx], r12
    *(uint8_t*)0x7fff001feb2f = 0xc0;
    *(uint8_t*)0x7fff001feb2e = 0x56;
    *(uint8_t*)0x7fff001feb2d = 0xc1;
    *(uint8_t*)0x7fff001feb2c = 0x21;
    *(uint8_t*)0x7fff001feb2b = 0x70;
    *(uint8_t*)0x7fff001feb2a = 0x5a;
    *(uint8_t*)0x7fff001feb29 = 0x9b;
    *(uint64_t*)0x7fff001feb28 = v10714;

    // 0x140782076: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078208e: mov qword ptr [r10 + r12], r15
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v10834;

    // 0x140782097: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407820a9: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407820b7: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078214a: mov dword ptr [rbp - 0x1f8], edi
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint8_t*)0x7fff001fec38 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x14078215e: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11099;

    // 0x14078216c: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v11161;

    // 0x140782180: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782189: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407821b6: mov qword ptr [rbp - 0x2a8], r12
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v11289;

    // 0x1407821c8: mov qword ptr [rbp - 0x2a0], r11
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v11316;

    // 0x1407821d9: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407821e5: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407821f8: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782206: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078225b: mov esi, edx
    *(bytes<0>*)<sym> = t571;

    // 0x140782269: lea edi, [rdx + r15]
    *(bytes<0>*)<sym> = t571;

    // 0x140782275: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t572;
    *(uint8_t*)0x7fff001fee2e = t573;
    *(uint8_t*)0x7fff001fee2d = t574;
    *(uint8_t*)0x7fff001fee2c = t575;
    *(uint8_t*)0x7fff001fee2b = t576;
    *(uint8_t*)0x7fff001fee2a = t577;
    *(uint8_t*)0x7fff001fee29 = t578;
    *(uint64_t*)0x7fff001fee28 = v11577;

    // 0x14078229a: and r9d, r14d
    *(bytes<0>*)<sym> = t579;

    // 0x1407822a0: and edi, r14d
    *(bytes<0>*)<sym> = t579;

    // 0x1407822a6: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t580;
    *(uint8_t*)0x7fff001fedde = t581;
    *(uint8_t*)0x7fff001feddd = t582;
    *(uint8_t*)0x7fff001feddc = t583;
    *(uint8_t*)0x7fff001feddb = t584;
    *(uint8_t*)0x7fff001fedda = t585;
    *(uint8_t*)0x7fff001fedd9 = t586;
    *(uint64_t*)0x7fff001fedd8 = v11649;

    // 0x1407822b8: lea r12d, [rdi + r10]
    *(bytes<0>*)<sym> = t587;

    // 0x1407822c1: cmp r8d, r9d
    *(bytes<0>*)<sym> = t588;

    // 0x1407822ca: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407822e2: add r12d, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x1407822e8: and r15d, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x1407822f1: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t591;
    *(uint8_t*)0x7fff001fee1e = t592;
    *(uint8_t*)0x7fff001fee1d = t593;
    *(uint8_t*)0x7fff001fee1c = t594;
    *(uint8_t*)0x7fff001fee1b = t595;
    *(uint8_t*)0x7fff001fee1a = t596;
    *(uint8_t*)0x7fff001fee19 = t597;
    *(uint64_t*)0x7fff001fee18 = v11783;

    // 0x1407822f8: and r13d, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x1407822fb: mov dword ptr [rbp - 0x78], r13d
    *(uint8_t*)0x7fff001fedbb = t598;
    *(uint8_t*)0x7fff001fedba = t599;
    *(uint8_t*)0x7fff001fedb9 = t600;
    *(uint32_t*)0x7fff001fedb8 = v11804;

    // 0x14078230e: cmp r10d, r15d
    *(bytes<0>*)<sym> = t601;

    // 0x140782315: add edi, ebx
    *(bytes<0>*)<sym> = t602;

    // 0x140782317: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t603;

    // 0x140782327: cmp r13d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782333: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782357: movzx edx, r11b
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x14078235b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t606;
    *(uint8_t*)0x7fff001fed8e = t607;
    *(uint8_t*)0x7fff001fed8d = t608;
    *(uint8_t*)0x7fff001fed8c = t609;
    *(uint8_t*)0x7fff001fed8b = t610;
    *(uint8_t*)0x7fff001fed8a = t611;
    *(uint8_t*)0x7fff001fed89 = t612;
    *(uint64_t*)0x7fff001fed88 = v11971;

    // 0x140782376: mov qword ptr [rbp - 0x258], r13
    *(uint8_t*)0x7fff001febdf = t613;
    *(uint8_t*)0x7fff001febde = t614;
    *(uint8_t*)0x7fff001febdd = t615;
    *(uint8_t*)0x7fff001febdc = t616;
    *(uint8_t*)0x7fff001febdb = t617;
    *(uint8_t*)0x7fff001febda = t618;
    *(uint8_t*)0x7fff001febd9 = t619;
    *(uint64_t*)0x7fff001febd8 = v12000;

    // 0x140782391: mov qword ptr [rbp - 0xd0], r13
    *(uint64_t*)0x7fff001fed60 = v12048;

    // 0x1407823cc: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v12112;

    // 0x14078242c: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v12226;

    // 0x140782452: mov qword ptr [rbp - 0x1a8], rcx
    *(uint64_t*)0x7fff001fec88 = v12255;

    // 0x140782463: mov qword ptr [rbp - 0x1a0], rdx
    *(uint64_t*)0x7fff001fec90 = v12277;

    // 0x1407824a7: cmp cl, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407824ad: cmp cl, al
    *(bytes<0>*)<sym> = 0x1f;

    // 0x1407824ca: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v12378;

    // 0x140782528: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782532: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782557: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v12444;

    // 0x140782572: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078257d: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078258e: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078259c: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078263a: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12932;

    // 0x140782648: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12978;

    // 0x14078265c: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782664: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078268c: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12275;

    // 0x14078269a: mov qword ptr [rbp - 0x248], r11
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v13117;

    // 0x1407826ac: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13144;

    // 0x1407826bd: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407826d9: mov qword ptr [rbx + r12], r13
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v13197;

    // 0x1407826e2: test r15d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407826f5: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782715: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782779: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v13418;

    // 0x140782815: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v13589;

    // 0x14078282f: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v13620;

    // 0x140782841: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v13576;

    // 0x14078284b: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v13656;

    // 0x140782863: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v13701;

    // 0x140782882: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13738;

    // 0x1407828b5: mov qword ptr [rbp - 0x250], r11
    *(uint64_t*)0x7fff001febe0 = v13810;

    // 0x1407828bf: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v13823;

    // 0x1407828fd: mov dword ptr [rbp - 0xd0], esi
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140782909: mov qword ptr [rbp - 0x200], r10
    *(uint64_t*)0x7fff001fec30 = v13870;

    // 0x140782918: cmp r8, rcx
    *(bytes<0>*)<sym> = v13849;

    // 0x14078291f: cmp r9, rcx
    *(bytes<0>*)<sym> = v13896;

    // 0x140782938: mov qword ptr [rbp - 0x1d0], r14
    *(uint64_t*)0x7fff001fec60 = v13971;

    // 0x140782946: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v14032;

    // 0x140782964: mov qword ptr [rbp - 0x1d8], r9
    *(uint64_t*)0x7fff001fec58 = v13896;

    // 0x140782975: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x14078297e: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782992: mov qword ptr [rbp - 0x140], rsi
    *(uint64_t*)0x7fff001fecf0 = v14059;

    // 0x14078299d: mov qword ptr [rbp - 0x1b0], r9
    *(uint64_t*)0x7fff001fec80 = v14169;

    // 0x1407829a6: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407829c8: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407829e8: mov qword ptr [rbp - 0x1f0], rdx
    *(uint64_t*)0x7fff001fec40 = v14294;

    // 0x1407829f3: mov qword ptr [rbp - 0x1e0], rsi
    *(uint64_t*)0x7fff001fec50 = v14314;

    // 0x1407829fd: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782a06: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782ab2: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v14434;

    // 0x140782ad8: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v14541;

    // 0x140782b2a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782b37: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v14731;

    // 0x140782b6b: mov qword ptr [rbp - 0x198], rax
    *(uint64_t*)0x7fff001fec98 = v14785;

    // 0x140782b87: mov qword ptr [rbp - 0x1c0], rax
    *(uint64_t*)0x7fff001fec70 = v14817;

    // 0x140782bb1: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v14850;

    // 0x140782bd5: mov qword ptr [rbp - 0x190], rax
    *(uint64_t*)0x7fff001feca0 = v14879;

    // 0x140782be7: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v14908;

    // 0x140782bee: add qword ptr [rbp - 0x250], rsi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xeb;
    *(uint64_t*)0x7fff001febe0 = v13810;

    // 0x140782c07: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t620;
    *(uint8_t*)0x7fff001fece6 = t621;
    *(uint8_t*)0x7fff001fece5 = t622;
    *(uint8_t*)0x7fff001fece4 = t623;
    *(uint8_t*)0x7fff001fece3 = t624;
    *(uint8_t*)0x7fff001fece2 = t625;
    *(uint8_t*)0x7fff001fece1 = t626;
    *(uint64_t*)0x7fff001fece0 = v14942;

    // 0x140782c3d: cmp dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782c45: cmp cl, dl
    *(bytes<0>*)<sym> = 0xf9;

    // 0x140782c5b: test al, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782c66: cmp al, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782c6d: cmp dil, al
    *(bytes<0>*)<sym> = 0xf9;

    // 0x140782cd9: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782ce1: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782d21: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782d2b: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782d3c: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782d46: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782dd0: and r11d, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x140782ddc: cmp dword ptr [rbp - 0x58], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782de5: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782e11: and r8d, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x140782e14: cmp dword ptr [rbp - 0x78], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782e1b: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782e28: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140782e49: movzx eax, al
    *(bytes<0>*)<sym> = t605;

    // 0x140782ec6: cmp r8, rcx
    *(bytes<0>*)<sym> = t627;

    // 0x140782eda: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t628;
    *(uint8_t*)0x7fff001fee2e = t629;
    *(uint8_t*)0x7fff001fee2d = t630;
    *(uint8_t*)0x7fff001fee2c = t631;
    *(uint8_t*)0x7fff001fee2b = t632;
    *(uint8_t*)0x7fff001fee2a = t633;
    *(uint8_t*)0x7fff001fee29 = t634;
    *(uint64_t*)0x7fff001fee28 = v15958;

    // 0x140782f03: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t635;
    *(uint8_t*)0x7fff001fed1e = t636;
    *(uint8_t*)0x7fff001fed1d = t637;
    *(uint8_t*)0x7fff001fed1c = t638;
    *(uint8_t*)0x7fff001fed1b = t639;
    *(uint8_t*)0x7fff001fed1a = t640;
    *(uint8_t*)0x7fff001fed19 = t641;
    *(uint64_t*)0x7fff001fed18 = v16045;

    // 0x140782f16: cmp r8, rcx
    *(bytes<0>*)<sym> = t642;

    // 0x140782f57: cmp r9, rcx
    *(bytes<0>*)<sym> = t643;

    // 0x140782f5d: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v16262;

    // 0x140782f64: and edx, esi
    *(bytes<0>*)<sym> = t644;

    // 0x140782f66: mov dword ptr [rbp - 0x1c8], edx
    *(uint8_t*)0x7fff001fec6b = t645;
    *(uint8_t*)0x7fff001fec6a = t646;
    *(uint8_t*)0x7fff001fec69 = t647;
    *(uint32_t*)0x7fff001fec68 = v16275;

    // 0x140782f92: and ecx, eax
    *(bytes<0>*)<sym> = t648;

    // 0x140782f94: and ecx, edx
    *(bytes<0>*)<sym> = t649;

    // 0x140782f96: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t650;
    *(uint8_t*)0x7fff001fee06 = t651;
    *(uint8_t*)0x7fff001fee05 = t652;
    *(uint8_t*)0x7fff001fee04 = t653;
    *(uint8_t*)0x7fff001fee03 = t654;
    *(uint8_t*)0x7fff001fee02 = t655;
    *(uint8_t*)0x7fff001fee01 = t656;
    *(uint64_t*)0x7fff001fee00 = v16329;

    // 0x140782fdf: mov qword ptr [rbp - 0x200], rdi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v16423;

    // 0x140782ffc: cmp dword ptr [rbp - 0xd0], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783008: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078304b: cmp dword ptr [rbp - 0x158], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078305e: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783070: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078307d: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078313d: cmp r10, r9
    *(bytes<0>*)<sym> = v16823;

    // 0x140783147: cmp r9, rsi
    *(bytes<0>*)<sym> = v16932;

    // 0x140783186: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v17051;

    // 0x140783194: mov esi, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x14078319b: and esi, eax
    *(bytes<0>*)<sym> = t658;

    // 0x14078319d: mov r15d, ecx
    *(bytes<0>*)<sym> = t657;

    // 0x1407831b0: and r15d, eax
    *(bytes<0>*)<sym> = t659;

    // 0x1407831bd: mov edi, edx
    *(bytes<0>*)<sym> = t660;

    // 0x1407831bf: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t661;
    *(uint8_t*)0x7fff001fec9e = t662;
    *(uint8_t*)0x7fff001fec9d = t663;
    *(uint8_t*)0x7fff001fec9c = t664;
    *(uint8_t*)0x7fff001fec9b = t665;
    *(uint8_t*)0x7fff001fec9a = t666;
    *(uint8_t*)0x7fff001fec99 = t667;
    *(uint64_t*)0x7fff001fec98 = v17122;

    // 0x1407831c6: and edi, eax
    *(bytes<0>*)<sym> = t668;

    // 0x1407831d4: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407831dc: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407831ee: lea r9d, [rsi + rdx]
    *(bytes<0>*)<sym> = t660;

    // 0x1407831ff: and r11d, eax
    *(bytes<0>*)<sym> = t669;

    // 0x140783209: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t670;
    *(uint8_t*)0x7fff001fecae = t671;
    *(uint8_t*)0x7fff001fecad = t672;
    *(uint8_t*)0x7fff001fecac = t673;
    *(uint8_t*)0x7fff001fecab = t674;
    *(uint8_t*)0x7fff001fecaa = t675;
    *(uint8_t*)0x7fff001feca9 = t676;
    *(uint64_t*)0x7fff001feca8 = v17250;

    // 0x14078321d: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783234: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078323c: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078324d: add edi, eax
    *(bytes<0>*)<sym> = t677;

    // 0x14078332e: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t678;
    *(uint8_t*)0x7fff001fed66 = t679;
    *(uint8_t*)0x7fff001fed65 = t680;
    *(uint8_t*)0x7fff001fed64 = t681;
    *(uint8_t*)0x7fff001fed63 = t682;
    *(uint8_t*)0x7fff001fed62 = t683;
    *(uint8_t*)0x7fff001fed61 = t684;
    *(uint64_t*)0x7fff001fed60 = v17623;

    // 0x140783335: add qword ptr [rbp - 0x208], r15
    *(uint8_t*)0x7fff001fec2f = t685;
    *(uint8_t*)0x7fff001fec2e = t686;
    *(uint8_t*)0x7fff001fec2d = t687;
    *(uint8_t*)0x7fff001fec2c = t688;
    *(uint8_t*)0x7fff001fec2b = t689;
    *(uint8_t*)0x7fff001fec2a = t690;
    *(uint8_t*)0x7fff001fec29 = t691;
    *(uint64_t*)0x7fff001fec28 = t692;

    // 0x140783345: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = t693;
    *(uint8_t*)0x7fff001fec56 = t694;
    *(uint8_t*)0x7fff001fec55 = t695;
    *(uint8_t*)0x7fff001fec54 = t696;
    *(uint8_t*)0x7fff001fec53 = t697;
    *(uint8_t*)0x7fff001fec52 = t698;
    *(uint8_t*)0x7fff001fec51 = t699;
    *(uint64_t*)0x7fff001fec50 = v17660;

    // 0x140783378: mov dword ptr [rbp - 0x100], ecx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x1407833f6: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v17866;

    // 0x140783448: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v17974;

    // 0x140783459: mov qword ptr [rbp - 0x278], rax
    *(uint8_t*)0x7fff001febbf = t700;
    *(uint8_t*)0x7fff001febbe = t701;
    *(uint8_t*)0x7fff001febbd = t702;
    *(uint8_t*)0x7fff001febbc = t703;
    *(uint8_t*)0x7fff001febbb = t704;
    *(uint8_t*)0x7fff001febba = t705;
    *(uint8_t*)0x7fff001febb9 = t706;
    *(uint64_t*)0x7fff001febb8 = v17415;

    // 0x1407834ce: mov qword ptr [rbp - 0x270], rax
    *(uint8_t*)0x7fff001febc7 = t707;
    *(uint8_t*)0x7fff001febc6 = t708;
    *(uint8_t*)0x7fff001febc5 = t709;
    *(uint8_t*)0x7fff001febc4 = t710;
    *(uint8_t*)0x7fff001febc3 = t711;
    *(uint8_t*)0x7fff001febc2 = t712;
    *(uint8_t*)0x7fff001febc1 = t713;
    *(uint64_t*)0x7fff001febc0 = v18132;

    // 0x1407834dd: and r15d, ecx
    *(bytes<0>*)<sym> = t714;

    // 0x14078354a: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x1f;
    *(uint8_t*)0x7fff001fec5e = 0x56;
    *(uint8_t*)0x7fff001fec5d = 0x2;
    *(uint8_t*)0x7fff001fec5c = 0x9f;
    *(uint8_t*)0x7fff001fec5b = 0xfb;
    *(uint8_t*)0x7fff001fec5a = 0x10;
    *(uint8_t*)0x7fff001fec59 = 0x8b;
    *(uint64_t*)0x7fff001fec58 = v18276;

    // 0x140783616: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v18516;

    // 0x14078361d: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = t715;
    *(uint8_t*)0x7fff001fecde = t716;
    *(uint8_t*)0x7fff001fecdd = t717;
    *(uint8_t*)0x7fff001fecdc = t718;
    *(uint8_t*)0x7fff001fecdb = t719;
    *(uint8_t*)0x7fff001fecda = t720;
    *(uint8_t*)0x7fff001fecd9 = t721;
    *(uint64_t*)0x7fff001fecd8 = v18529;

    // 0x140783635: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v18563;

    // 0x140783687: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t722;
    *(uint8_t*)0x7fff001fec66 = t723;
    *(uint8_t*)0x7fff001fec65 = t724;
    *(uint8_t*)0x7fff001fec64 = t725;
    *(uint8_t*)0x7fff001fec63 = t726;
    *(uint8_t*)0x7fff001fec62 = t727;
    *(uint8_t*)0x7fff001fec61 = t728;
    *(uint64_t*)0x7fff001fec60 = v18665;

    // 0x14078371e: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v18704;

    // 0x1407837a0: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v18605;

    // 0x1407837e7: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t729;
    *(uint8_t*)0x7fff001fed1e = t730;
    *(uint8_t*)0x7fff001fed1d = t731;
    *(uint8_t*)0x7fff001fed1c = t732;
    *(uint8_t*)0x7fff001fed1b = t733;
    *(uint8_t*)0x7fff001fed1a = t734;
    *(uint8_t*)0x7fff001fed19 = t735;
    *(uint64_t*)0x7fff001fed18 = v19070;

    // 0x14078380a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19117;

    // 0x140783828: mov qword ptr [rbp - 0x290], rbx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v19108;

    // 0x140783849: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19101;

    // 0x140783887: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t736;
    *(uint8_t*)0x7fff001fec6e = t737;
    *(uint8_t*)0x7fff001fec6d = t738;
    *(uint8_t*)0x7fff001fec6c = t739;
    *(uint8_t*)0x7fff001fec6b = t740;
    *(uint8_t*)0x7fff001fec6a = t741;
    *(uint8_t*)0x7fff001fec69 = t742;
    *(uint64_t*)0x7fff001fec68 = v19293;

    // 0x14078389c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v19314;

    // 0x1407838ed: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19404;

    // 0x140783957: mov ecx, r8d
    *(bytes<0>*)<sym> = t743;

    // 0x140783970: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t744;
    *(uint8_t*)0x7fff001fecee = t745;
    *(uint8_t*)0x7fff001feced = t746;
    *(uint8_t*)0x7fff001fecec = t747;
    *(uint8_t*)0x7fff001feceb = t748;
    *(uint8_t*)0x7fff001fecea = t749;
    *(uint8_t*)0x7fff001fece9 = t750;
    *(uint64_t*)0x7fff001fece8 = v19544;

    // 0x140783984: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t751;
    *(uint8_t*)0x7fff001fee0e = t752;
    *(uint8_t*)0x7fff001fee0d = t753;
    *(uint8_t*)0x7fff001fee0c = t754;
    *(uint8_t*)0x7fff001fee0b = t755;
    *(uint8_t*)0x7fff001fee0a = t756;
    *(uint8_t*)0x7fff001fee09 = t757;
    *(uint64_t*)0x7fff001fee08 = v19593;

    // 0x140783992: and r9d, 3
    *(bytes<0>*)<sym> = t758;

    // 0x1407839be: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t759;
    *(uint8_t*)0x7fff001fee16 = t760;
    *(uint8_t*)0x7fff001fee15 = t761;
    *(uint8_t*)0x7fff001fee14 = t762;
    *(uint8_t*)0x7fff001fee13 = t763;
    *(uint8_t*)0x7fff001fee12 = t764;
    *(uint8_t*)0x7fff001fee11 = t765;
    *(uint64_t*)0x7fff001fee10 = v19659;

    // 0x1407839f8: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = t766;
    *(uint8_t*)0x7fff001fec76 = t767;
    *(uint8_t*)0x7fff001fec75 = t768;
    *(uint8_t*)0x7fff001fec74 = t769;
    *(uint8_t*)0x7fff001fec73 = t770;
    *(uint8_t*)0x7fff001fec72 = t771;
    *(uint8_t*)0x7fff001fec71 = t772;
    *(uint64_t*)0x7fff001fec70 = v19750;

    // 0x140783a87: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x68;
    *(uint8_t*)0x7fff001fedc2 = 0x18;
    *(uint8_t*)0x7fff001fedc1 = 0x88;
    *(uint64_t*)0x7fff001fedc0 = v19872;

    // 0x140783ace: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t773;
    *(uint8_t*)0x7fff001fee2e = t774;
    *(uint8_t*)0x7fff001fee2d = t775;
    *(uint8_t*)0x7fff001fee2c = t776;
    *(uint8_t*)0x7fff001fee2b = t777;
    *(uint8_t*)0x7fff001fee2a = t778;
    *(uint8_t*)0x7fff001fee29 = t779;
    *(uint64_t*)0x7fff001fee28 = v19979;

    // 0x140783ad5: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t780;
    *(uint8_t*)0x7fff001fed7e = t781;
    *(uint8_t*)0x7fff001fed7d = t782;
    *(uint8_t*)0x7fff001fed7c = t783;
    *(uint8_t*)0x7fff001fed7b = t784;
    *(uint8_t*)0x7fff001fed7a = t785;
    *(uint8_t*)0x7fff001fed79 = t786;
    *(uint64_t*)0x7fff001fed78 = v19998;

    // 0x140783af0: mov ecx, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x140783afe: lea esi, [r11 + rcx]
    *(bytes<0>*)<sym> = t788;

    // 0x140783b12: mov dword ptr [rbp - 0x110], edx
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x140783b18: mov eax, ecx
    *(bytes<0>*)<sym> = t788;

    // 0x140783b23: mov edi, ecx
    *(bytes<0>*)<sym> = t789;

    // 0x140783b30: cmp al, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783b37: lea r13d, [r14 + rdx]
    *(bytes<0>*)<sym> = t790;

    // 0x140783b3b: lea eax, [rcx + r13]
    *(bytes<0>*)<sym> = t791;

    // 0x140783b4a: cmp sil, r12b
    *(bytes<0>*)<sym> = t792;

    // 0x140783b56: mov ebx, eax
    *(bytes<0>*)<sym> = t793;

    // 0x140783b61: cmp dil, dl
    *(bytes<0>*)<sym> = t794;

    // 0x140783b68: test r13b, r13b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783b75: cmp bl, dl
    *(bytes<0>*)<sym> = t795;

    // 0x140783b7a: test cl, 7
    *(bytes<0>*)<sym> = t796;

    // 0x140783ba4: mov ecx, eax
    *(bytes<0>*)<sym> = t797;

    // 0x140783bd8: mov qword ptr [rbp - 0x280], r10
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v19702;

    // 0x140783bf9: cmp dword ptr [rbp - 0x110], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783c05: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783c3c: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783c44: test r13d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783c55: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783c5f: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140783cdc: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t798;
    *(uint8_t*)0x7fff001fed26 = t799;
    *(uint8_t*)0x7fff001fed25 = t800;
    *(uint8_t*)0x7fff001fed24 = t801;
    *(uint8_t*)0x7fff001fed23 = t802;
    *(uint8_t*)0x7fff001fed22 = t803;
    *(uint8_t*)0x7fff001fed21 = t804;
    *(uint64_t*)0x7fff001fed20 = v20836;

    // 0x140783d13: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v20886;

    // 0x140783d2f: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x60;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x4;
    *(uint64_t*)0x7fff001fec78 = v20922;

    // 0x140783d56: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t805;
    *(uint8_t*)0x7fff001fec86 = t806;
    *(uint8_t*)0x7fff001fec85 = t807;
    *(uint8_t*)0x7fff001fec84 = t808;
    *(uint8_t*)0x7fff001fec83 = t809;
    *(uint8_t*)0x7fff001fec82 = t810;
    *(uint8_t*)0x7fff001fec81 = t811;
    *(uint64_t*)0x7fff001fec80 = v20953;

    // 0x140783d77: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v17866;

    // 0x140783d8c: cmp qword ptr [rbp - 0x270], 0
    *(bytes<0>*)<sym> = v18132;

    // 0x140783d9b: and ecx, eax
    *(bytes<0>*)<sym> = t812;

    // 0x140783e05: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t813;
    *(uint8_t*)0x7fff001fee2e = t814;
    *(uint8_t*)0x7fff001fee2d = t815;
    *(uint8_t*)0x7fff001fee2c = t816;
    *(uint8_t*)0x7fff001fee2b = t817;
    *(uint8_t*)0x7fff001fee2a = t818;
    *(uint8_t*)0x7fff001fee29 = t819;
    *(uint64_t*)0x7fff001fee28 = v21133;

    // 0x140783e10: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t820;
    *(uint8_t*)0x7fff001fee0e = t821;
    *(uint8_t*)0x7fff001fee0d = t822;
    *(uint8_t*)0x7fff001fee0c = t823;
    *(uint8_t*)0x7fff001fee0b = t824;
    *(uint8_t*)0x7fff001fee0a = t825;
    *(uint8_t*)0x7fff001fee09 = t826;
    *(uint64_t*)0x7fff001fee08 = v21155;

    // 0x140783e17: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t827;
    *(uint8_t*)0x7fff001fee16 = t828;
    *(uint8_t*)0x7fff001fee15 = t829;
    *(uint8_t*)0x7fff001fee14 = t830;
    *(uint8_t*)0x7fff001fee13 = t831;
    *(uint8_t*)0x7fff001fee12 = t832;
    *(uint8_t*)0x7fff001fee11 = t833;
    *(uint64_t*)0x7fff001fee10 = v21170;

    // 0x140783e35: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t834;
    *(uint8_t*)0x7fff001fed2e = t835;
    *(uint8_t*)0x7fff001fed2d = t836;
    *(uint8_t*)0x7fff001fed2c = t837;
    *(uint8_t*)0x7fff001fed2b = t838;
    *(uint8_t*)0x7fff001fed2a = t839;
    *(uint8_t*)0x7fff001fed29 = t840;
    *(uint64_t*)0x7fff001fed28 = v21199;

    // 0x140783e4d: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t841;
    *(uint8_t*)0x7fff001fed36 = t842;
    *(uint8_t*)0x7fff001fed35 = t843;
    *(uint8_t*)0x7fff001fed34 = t844;
    *(uint8_t*)0x7fff001fed33 = t845;
    *(uint8_t*)0x7fff001fed32 = t846;
    *(uint8_t*)0x7fff001fed31 = t847;
    *(uint64_t*)0x7fff001fed30 = v21226;

    // 0x140783e54: mov edi, esi
    *(bytes<0>*)<sym> = t848;

    // 0x140783e6c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t849;
    *(uint8_t*)0x7fff001fed3e = t850;
    *(uint8_t*)0x7fff001fed3d = t851;
    *(uint8_t*)0x7fff001fed3c = t852;
    *(uint8_t*)0x7fff001fed3b = t853;
    *(uint8_t*)0x7fff001fed3a = t854;
    *(uint8_t*)0x7fff001fed39 = t855;
    *(uint64_t*)0x7fff001fed38 = v21261;

    // 0x140783e85: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v21292;

    // 0x140783e9e: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t856;
    *(uint8_t*)0x7fff001fedde = t857;
    *(uint8_t*)0x7fff001feddd = t858;
    *(uint8_t*)0x7fff001feddc = t859;
    *(uint8_t*)0x7fff001feddb = t860;
    *(uint8_t*)0x7fff001fedda = t861;
    *(uint8_t*)0x7fff001fedd9 = t862;
    *(uint64_t*)0x7fff001fedd8 = v21038;

    // 0x140783f02: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v21492;

    // 0x140783f10: mov qword ptr [rbp - 0x1a8], r14
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v21514;

    // 0x140783f86: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v21563;

    // 0x140783fce: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v21707;

    // 0x140783ff6: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x5c;
    *(uint8_t*)0x7fff001fed7e = 0x57;
    *(uint8_t*)0x7fff001fed7d = 0x2e;
    *(uint8_t*)0x7fff001fed7c = 0x3c;
    *(uint8_t*)0x7fff001fed7b = 0x8e;
    *(uint8_t*)0x7fff001fed7a = 0xc5;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v21698;

    // 0x140784097: cmp rbx, rdi
    *(bytes<0>*)<sym> = v21911;

    // 0x1407840a8: cmp r8, rdi
    *(bytes<0>*)<sym> = v21973;

    // 0x1407840c4: cmp dl, bl
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1407840cd: cmp bl, dil
    *(bytes<0>*)<sym> = 0x1f;

    // 0x14078416f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22294;

    // 0x140784188: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v22317;

    // 0x14078419d: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v22334;

    // 0x1407841c1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v22380;

    // 0x1407841e7: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t863;
    *(uint8_t*)0x7fff001fed96 = t864;
    *(uint8_t*)0x7fff001fed95 = t865;
    *(uint8_t*)0x7fff001fed94 = t866;
    *(uint8_t*)0x7fff001fed93 = t867;
    *(uint8_t*)0x7fff001fed92 = t868;
    *(uint8_t*)0x7fff001fed91 = t869;
    *(uint64_t*)0x7fff001fed90 = v22422;

    // 0x140784226: xor eax, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t870;

    // 0x140784237: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t871;
    *(uint8_t*)0x7fff001fee2e = t872;
    *(uint8_t*)0x7fff001fee2d = t873;
    *(uint8_t*)0x7fff001fee2c = t874;
    *(uint8_t*)0x7fff001fee2b = t875;
    *(uint8_t*)0x7fff001fee2a = t876;
    *(uint8_t*)0x7fff001fee29 = t877;
    *(uint64_t*)0x7fff001fee28 = v22511;

    // 0x140784247: lea esi, [rax + r14]
    *(bytes<0>*)<sym> = t878;

    // 0x140784257: mov dword ptr [rbp - 0x128], edx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x140784262: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140784268: mov ecx, r14d
    *(bytes<0>*)<sym> = t878;

    // 0x140784277: cmp al, bl
    *(bytes<0>*)<sym> = t879;

    // 0x140784280: cmp bl, sil
    *(bytes<0>*)<sym> = t880;

    // 0x140784292: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t881;
    *(uint8_t*)0x7fff001fee0e = t882;
    *(uint8_t*)0x7fff001fee0d = t883;
    *(uint8_t*)0x7fff001fee0c = t884;
    *(uint8_t*)0x7fff001fee0b = t875;
    *(uint8_t*)0x7fff001fee0a = t876;
    *(uint8_t*)0x7fff001fee09 = t877;
    *(uint64_t*)0x7fff001fee08 = v22665;

    // 0x14078429c: mov ecx, edx
    *(bytes<0>*)<sym> = t885;

    // 0x1407842ee: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407842f6: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078432c: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140784337: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140784349: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140784355: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407843c2: lea ecx, [rax + rdx]
    *(bytes<0>*)<sym> = t886;

    // 0x1407843dd: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1407843ee: cmp byte ptr [rbp - 0x138], sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407843fb: cmp sil, cl
    *(bytes<0>*)<sym> = t880;

    // 0x140784410: mov ecx, edx
    *(bytes<0>*)<sym> = t887;

    // 0x14078445b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140784463: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140784492: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v23516;

    // 0x14078449c: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407844a8: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407844b9: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407844c6: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140784557: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14078457d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v23878;

    // 0x14078458c: cmp dword ptr [rbp - 0xc4], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140784595: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v23913;

    // 0x1407845a4: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1407845aa: mov dword ptr [rbp - 0x108], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x1407845d8: mov dword ptr [rbp - 0xf8], r8d
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1407845ed: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23827;

    // 0x1407845fb: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v24056;

    // 0x140784601: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x14078460f: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140784616: mov dword ptr [rbp - 0x178], esi
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint32_t*)0x7fff001fecb8 = 0x0;

    // 0x14078461f: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;
```
