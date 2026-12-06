# Devirtualized pseudocode — chain driver_14042a1df

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042a1df` |
| seed | `0xcff7fb8eca9da969` |
| insns_emulated | `4000` |
| expected_insns | `1390` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x801ab45c9e3cd1ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1326 |
| raw mem_writes | 6433 |
| stmts after lifting | 2805 |
| constant-only writes before fold | 1458 |
| constant-only writes after fold  | 1458 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 874 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x801ab45c9e3cbe40
   rcx = 0xf38590e8aa055b4b
   rdx = 0x93ac86566e213664
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x801ab45c9e3cd1ec
```

## CSE common sub-expressions

```
    t1 = (v5648 ^ v5644)
    t2 = (v5650 * v5644)
    t3 = (v5661 >> 0x3c)
    t4 = (v5670 >> 0x20)
    t5 = (v5672 >> (zext<64>(extract<7:0>(v5663)) & 0x3f))
    t6 = (v5688 ^ v5686)
    t7 = (v5690 * v5686)
    t8 = (v5701 >> 0x3c)
    t9 = (v5710 >> 0x20)
   t10 = (v5712 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
   t11 = (v5679 ^ v5657)
   t12 = (v5726 * v5644)
   t13 = (v5719 ^ v5697)
   t14 = (v5737 * v5686)
   t15 = (v5744 ^ v5733)
   t16 = (v5755 ^ v5748)
   t17 = (v5766 ^ v5764)
   t18 = (v5768 * v5764)
   t19 = (v5779 >> 0x3c)
   t20 = (v5788 >> 0x20)
   t21 = (v5790 >> (zext<64>(extract<7:0>(v5781)) & 0x3f))
   t22 = (v5797 ^ v5775)
   t23 = (v5804 * v5764)
   t24 = (v5811 ^ v5733)
   t25 = (v5822 ^ v5815)
   t26 = (v5833 ^ v5831)
   t27 = (v5835 * v5831)
   t28 = (v5846 >> 0x3c)
   t29 = (v5855 >> 0x20)
   t30 = (v5857 >> (zext<64>(extract<7:0>(v5848)) & 0x3f))
   t31 = (v5824 | v5757)
   t32 = (v5864 ^ v5842)
   t33 = (v5878 * v5831)
   t34 = (v5885 ^ v5733)
   t35 = (v5896 ^ v5889)
   t36 = (v5898 | v5871)
   t37 = concat(0x0, ((v5940 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5963)
   t39 = (v5646 ^ v5984)
   t40 = (v5986 * v5984)
   t41 = (v5997 >> 0x3c)
   t42 = (v6006 >> 0x20)
   t43 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
   t44 = (v6015 ^ v5993)
   t45 = (v6022 * v5984)
   t46 = (v6029 ^ v5733)
   t47 = (v6033 - v5474)
   t48 = (v6040 - v5590)
   t49 = (v6048 - v5931)
   t50 = (v6072 + v6064)
   t51 = (v6074 * v5971)
   t52 = (v6116 + v6124)
   t53 = (v6229 - v6221)
   t54 = (v6259 + v6213)
   t55 = zext<?>(v6284)
   t56 = zext<?>(v6289)
   t57 = zext<?>(v6297)
   t58 = zext<?>(v6306)
   t59 = zext<?>(v6315)
   t60 = (v6335 >> 0x14)
   t61 = zext<?>(v6344)
   t62 = zext<?>(v6363)
   t63 = zext<?>(v6371)
   t64 = (v6388 >> 0x15)
   t65 = zext<?>(v6397)
   t66 = concat(0x0, (((~(v6416) & ~(v6420)) == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v6443)
   t69 = zext<?>(v6454)
   t70 = zext<?>(v6463)
   t71 = (v6464 << 0x15)
   t72 = (v6439 | v6474)
   t73 = (v6488 >> 0x29)
   t74 = zext<?>(v6506)
   t75 = zext<?>(v6527)
   t76 = zext<?>(v6535)
   t77 = (v6543 >> 0x2a)
   t78 = zext<?>(v6572)
   t79 = concat(0x0, (((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v6605)
   t81 = zext<?>(v6615)
   t82 = concat(0x0, ((v6636 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v6640)
   t84 = zext<?>(v6643)
   t85 = zext<?>(v6651)
   t86 = concat(0x0, (((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v6683)
   t88 = zext<?>(v6692)
   t89 = concat(0x0, ((v6713 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v6717)
   t91 = zext<?>(v6720)
   t92 = zext<?>(v6728)
   t93 = zext<?>(v6736)
   t94 = zext<?>(v6747)
   t95 = zext<?>(v6756)
   t96 = (v6757 << 0x2a)
   t97 = (v6481 & v6774)
   t98 = (v6776 | v6767)
   t99 = (v6803 >> 0x3f)
  t100 = zext<?>(v6823)
  t101 = (v6831 >> 0x3e)
  t102 = zext<?>(v6863)
  t103 = zext<?>(v6871)
  t104 = concat(0x1fff, (((~(v6881) & ~(v6885)) == 1) ? 0x1 : 0x0))
  t105 = concat(0x0, (((v6636 == 1) ? 0x1 : 0x0) & v6612))
  t106 = concat(0x0, ((((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0) | (((v6636 == 1) ? 0x1 : 0x0) & v6612)))
  t107 = zext<?>(v6903)
  t108 = concat(extract<63:8>(v6833), ((v6917 == 1) ? 0x1 : 0x0))
  t109 = concat(extract<63:8>(v6833), (((v6917 == 1) ? 0x1 : 0x0) & ((((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0) | (((v6636 == 1) ? 0x1 : 0x0) & v6612))))
  t110 = concat(extract<63:8>(v6833), ((((v6917 == 1) ? 0x1 : 0x0) & ((((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0) | (((v6636 == 1) ? 0x1 : 0x0) & v6612))) | (((~(v6881) & ~(v6885)) == 1) ? 0x1 : 0x0)))
  t111 = concat(extract<63:8>(v6833), (((((v6917 == 1) ? 0x1 : 0x0) & ((((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0) | (((v6636 == 1) ? 0x1 : 0x0) & v6612))) | (((~(v6881) & ~(v6885)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6805)))
  t112 = concat(0x1fff, (((~(v6944) & ~(v6948)) == 1) ? 0x1 : 0x0))
  t113 = concat(0x0, (((v6713 == 1) ? 0x1 : 0x0) & v6680))
  t114 = concat(0x0, ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) | (((v6713 == 1) ? 0x1 : 0x0) & v6680)))
  t115 = zext<?>(v6966)
  t116 = zext<?>(v6975)
  t117 = concat(extract<63:8>(v6805), ((v6989 == 1) ? 0x1 : 0x0))
  t118 = concat(extract<63:8>(v6805), (((v6989 == 1) ? 0x1 : 0x0) & ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) | (((v6713 == 1) ? 0x1 : 0x0) & v6680))))
  t119 = concat(extract<63:8>(v6805), ((((v6989 == 1) ? 0x1 : 0x0) & ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) | (((v6713 == 1) ? 0x1 : 0x0) & v6680))) | (((~(v6944) & ~(v6948)) == 1) ? 0x1 : 0x0)))
  t120 = concat(extract<63:8>(v6805), (((((v6989 == 1) ? 0x1 : 0x0) & ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) | (((v6713 == 1) ? 0x1 : 0x0) & v6680))) | (((~(v6944) & ~(v6948)) == 1) ? 0x1 : 0x0)) ^ (((((v6917 == 1) ? 0x1 : 0x0) & ((((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0) | (((v6636 == 1) ? 0x1 : 0x0) & v6612))) | (((~(v6881) & ~(v6885)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6805))))
  t121 = zext<?>(v7015)
  t122 = (v7016 << 0x3f)
  t123 = ((extract<0:0>((v7025 >> 0x3f)) == 0) ? v7025 : (v7025 & (v7025 - 0x8000000000000000)))
  t124 = (v7028 - v6263)
  t125 = (v7030 + v7018)
  t126 = (v7050 | v5918)
  t127 = zext<?>(v7070)
  t128 = zext<?>(v7073)
  t129 = zext<?>(v7081)
  t130 = zext<?>(v7090)
  t131 = zext<?>(v7095)
  t132 = zext<?>(v7103)
  t133 = zext<?>(v7112)
  t134 = zext<?>(v7115)
  t135 = zext<?>(v7124)
  t136 = (v7132 >> 0x18)
  t137 = (v7141 >> 0x17)
  t138 = zext<?>(v7152)
  t139 = concat(0x0, ((v7169 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, (((~(v7186) & ~(v7190)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v7194)
  t142 = zext<?>(v7205)
  t143 = zext<?>(v7210)
  t144 = zext<?>(v7219)
  t145 = (v7220 << 0x18)
  t146 = (v7125 | v7230)
  t147 = zext<?>(v7246)
  t148 = zext<?>(v7254)
  t149 = (v7262 >> 0x30)
  t150 = (v7143 >> 0x2f)
  t151 = zext<?>(v7278)
  t152 = concat(0x0, ((v7321 == 1) ? 0x1 : 0x0))
  t153 = concat(0x0, ((v7341 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v7345)
  t155 = zext<?>(v7353)
  t156 = zext<?>(v7361)
  t157 = zext<?>(v7370)
  t158 = concat(0x0, ((v7391 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v7395)
  t160 = concat(0x0, (((~(v7412) & ~(v7416)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v7420)
  t162 = zext<?>(v7428)
  t163 = zext<?>(v7436)
  t164 = zext<?>(v7445)
  t165 = zext<?>(v7450)
  t166 = zext<?>(v7459)
  t167 = (v7460 << 0x30)
  t168 = (v7237 & v7475)
  t169 = (v7477 - v7484)
  t170 = (v7486 + v7468)
  t171 = (v7502 * v7052)
  t172 = (v7510 + v7484)
  t173 = (v7541 - v7543)
  t174 = (v7545 - v7615)
  t175 = (v8013 - v7642)
  t176 = (v8021 * v7052)
  t177 = (v8029 + v7607)
  t178 = (v8033 + v7642)
  t179 = (v8112 | v5964)
  t180 = (v8119 | v6241)
  t181 = (v8133 * v8082)
  t182 = (v8148 + v8140)
  t183 = zext<?>(v8181)
  t184 = zext<?>(v8189)
  t185 = zext<?>(v8213)
  t186 = (v8246 >> 0x15)
  t187 = zext<?>(v8255)
  t188 = zext<?>(v8258)
  t189 = concat(0x0, (((~(v8275) & ~(v8279)) == 1) ? 0x1 : 0x0))
  t190 = concat(0x0, (((~(v8292) & ~(v8296)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v8300)
  t192 = zext<?>(v8311)
  t193 = zext<?>(v8320)
  t194 = zext<?>(v8329)
  t195 = (v8321 << 0x15)
  t196 = zext<?>(v8350)
  t197 = zext<?>(v8358)
  t198 = (v8179 >> 0x2a)
  t199 = zext<?>(v8396)
  t200 = zext<?>(v8399)
  t201 = concat(0x0, (((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v8424)
  t203 = zext<?>(v8434)
  t204 = concat(0x0, ((v8455 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v8459)
  t206 = zext<?>(v8462)
  t207 = zext<?>(v8470)
  t208 = concat(0x0, (((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v8502)
  t210 = zext<?>(v8511)
  t211 = concat(0x0, ((v8532 == 1) ? 0x1 : 0x0))
  t212 = (v8341 & v8536)
  t213 = zext<?>(v8545)
  t214 = zext<?>(v8548)
  t215 = zext<?>(v8556)
  t216 = zext<?>(v8564)
  t217 = zext<?>(v8575)
  t218 = zext<?>(v8584)
  t219 = (v8585 << 0x2a)
  t220 = (v8538 | v8595)
  t221 = (v8609 >> 0x3f)
  t222 = zext<?>(v8627)
  t223 = concat(extract<63:8>(v8628), extract<7:0>(v8611))
  t224 = concat(extract<63:8>(v8637), (extract<7:0>(v8637) ^ extract<7:0>(v8611)))
  t225 = zext<?>(v8653)
  t226 = zext<?>(v8661)
  t227 = concat(extract<63:8>(v8628), (((~(v8671) & ~(v8675)) == 1) ? 0x1 : 0x0))
  t228 = concat(0x0, (((v8455 == 1) ? 0x1 : 0x0) & v8431))
  t229 = concat(0x0, ((((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & v8431)))
  t230 = zext<?>(v8693)
  t231 = concat(extract<63:8>(v8694), ((v8707 == 1) ? 0x1 : 0x0))
  t232 = concat(extract<63:8>(v8694), (((v8707 == 1) ? 0x1 : 0x0) & ((((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & v8431))))
  t233 = concat(extract<63:8>(v8694), ((((v8707 == 1) ? 0x1 : 0x0) & ((((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & v8431))) | (((~(v8671) & ~(v8675)) == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v8694), (((((v8707 == 1) ? 0x1 : 0x0) & ((((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & v8431))) | (((~(v8671) & ~(v8675)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8637) ^ extract<7:0>(v8611))))
  t235 = concat(0x1fff, (((~(v8734) & ~(v8738)) == 1) ? 0x1 : 0x0))
  t236 = concat(0x0, (((v8532 == 1) ? 0x1 : 0x0) & v8499))
  t237 = concat(0x0, ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499)))
  t238 = zext<?>(v8756)
  t239 = zext<?>(v8765)
  t240 = concat(extract<63:8>(v8637), ((v8779 == 1) ? 0x1 : 0x0))
  t241 = concat(extract<63:8>(v8637), (((v8779 == 1) ? 0x1 : 0x0) & ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499))))
  t242 = concat(extract<63:8>(v8637), ((((v8779 == 1) ? 0x1 : 0x0) & ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499))) | (((~(v8734) & ~(v8738)) == 1) ? 0x1 : 0x0)))
  t243 = concat(extract<63:8>(v8637), (((((v8779 == 1) ? 0x1 : 0x0) & ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499))) | (((~(v8734) & ~(v8738)) == 1) ? 0x1 : 0x0)) ^ (((((v8707 == 1) ? 0x1 : 0x0) & ((((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & v8431))) | (((~(v8671) & ~(v8675)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8637) ^ extract<7:0>(v8611)))))
  t244 = zext<?>(v8805)
  t245 = (v8806 << 0x3f)
  t246 = ((extract<0:0>((v8602 >> 0x3f)) == 0) ? v8602 : (v8602 & (v8602 - 0x8000000000000000)))
  t247 = (v8816 | v8808)
  t248 = (v8825 - v8818)
  t249 = (v8843 - v8818)
  t250 = (v8853 + v8871)
  t251 = (v8863 - v8871)
  t252 = (v8891 | v8893)
  t253 = (v8883 * v8902)
  t254 = (v8909 + v8875)
  t255 = (v9016 * v8946)
  t256 = (v9029 + v9023)
  t257 = concat(extract<63:8>(v9037), 0x0)
  t258 = (v9424 - v5946)
  t259 = (v9481 | v5964)
  t260 = (v9504 - v9506)
  t261 = (v9508 * v9497)
  t262 = (v9516 + v9506)
  t263 = (v9532 * v9497)
  t264 = (v9590 - v9592)
  t265 = (v9594 * v9602)
  t266 = (v9604 + v9592)
  t267 = (v9631 * v9497)
  t268 = (v9677 - v9675)
  t269 = (v9675 + v9687)
  t270 = (v9707 - v9699)
  t271 = (v9582 - v9699)
  t272 = (v9721 - v9673)
  t273 = (v9691 + v9717)
  t274 = (v9717 + v9699)
  t275 = (v9729 - v9745)
  t276 = -(v9747)
  t277 = (v9783 * v9602)
  t278 = (v9791 + v9775)
  t279 = (v9983 * v5964)
  t280 = (v10035 + v9991)
  t281 = (v10051 + v10043)
  t282 = (v10053 + v6128)
  t283 = (v10239 * v10237)
  t284 = (v10245 >> 0x20)
  t285 = (v10254 >> 0x3c)
  t286 = (v10247 >> (zext<64>(extract<7:0>(v10256)) & 0x3f))
  t287 = (v10263 ^ v10241)
  t288 = (v10270 * v10237)
  t289 = (v10277 ^ v10233)
  t290 = (v10301 * v10281)
  t291 = (v10307 ^ v10233)
  t292 = (v10309 ^ v10303)
  t293 = (v10281 * v10235)
  t294 = (v10327 - v10323)
  t295 = extract<63:56>(v2048)
  t296 = extract<55:48>(v2048)
  t297 = extract<47:40>(v2048)
  t298 = extract<39:32>(v2048)
  t299 = extract<31:24>(v2048)
  t300 = extract<23:16>(v2048)
  t301 = extract<15:8>(v2048)
  t302 = extract<63:56>(v2050)
  t303 = extract<55:48>(v2050)
  t304 = extract<47:40>(v2050)
  t305 = extract<39:32>(v2050)
  t306 = extract<31:24>(v2050)
  t307 = extract<23:16>(v2050)
  t308 = extract<15:8>(v2050)
  t309 = extract<63:56>(v2054)
  t310 = extract<55:48>(v2054)
  t311 = extract<47:40>(v2054)
  t312 = extract<39:32>(v2054)
  t313 = extract<31:24>(v2054)
  t314 = extract<23:16>(v2054)
  t315 = extract<15:8>(v2054)
  t316 = extract<63:56>(v2058)
  t317 = extract<55:48>(v2058)
  t318 = extract<47:40>(v2058)
  t319 = extract<39:32>(v2058)
  t320 = extract<31:24>(v2058)
  t321 = extract<23:16>(v2058)
  t322 = extract<15:8>(v2058)
  t323 = extract<63:56>(v2056)
  t324 = extract<55:48>(v2056)
  t325 = extract<47:40>(v2056)
  t326 = extract<39:32>(v2056)
  t327 = extract<31:24>(v2056)
  t328 = extract<23:16>(v2056)
  t329 = extract<15:8>(v2056)
  t330 = extract<63:56>(v2051)
  t331 = extract<55:48>(v2051)
  t332 = extract<47:40>(v2051)
  t333 = extract<39:32>(v2051)
  t334 = extract<31:24>(v2051)
  t335 = extract<23:16>(v2051)
  t336 = extract<15:8>(v2051)
  t337 = extract<63:56>(v2053)
  t338 = extract<55:48>(v2053)
  t339 = extract<47:40>(v2053)
  t340 = extract<39:32>(v2053)
  t341 = extract<31:24>(v2053)
  t342 = extract<23:16>(v2053)
  t343 = extract<15:8>(v2053)
  t344 = extract<63:56>(v2055)
  t345 = extract<55:48>(v2055)
  t346 = extract<47:40>(v2055)
  t347 = extract<39:32>(v2055)
  t348 = extract<31:24>(v2055)
  t349 = extract<23:16>(v2055)
  t350 = extract<15:8>(v2055)
  t351 = extract<63:56>(v2057)
  t352 = extract<55:48>(v2057)
  t353 = extract<47:40>(v2057)
  t354 = extract<39:32>(v2057)
  t355 = extract<31:24>(v2057)
  t356 = extract<23:16>(v2057)
  t357 = extract<15:8>(v2057)
  t358 = extract<63:56>(v2403)
  t359 = extract<55:48>(v2403)
  t360 = extract<47:40>(v2403)
  t361 = extract<39:32>(v2403)
  t362 = extract<31:24>(v2403)
  t363 = extract<23:16>(v2403)
  t364 = extract<15:8>(v2403)
  t365 = extract<63:56>(v2059)
  t366 = extract<55:48>(v2059)
  t367 = extract<47:40>(v2059)
  t368 = extract<39:32>(v2059)
  t369 = extract<31:24>(v2059)
  t370 = extract<23:16>(v2059)
  t371 = extract<15:8>(v2059)
  t372 = extract<63:56>(v2049)
  t373 = extract<55:48>(v2049)
  t374 = extract<47:40>(v2049)
  t375 = extract<39:32>(v2049)
  t376 = extract<31:24>(v2049)
  t377 = extract<23:16>(v2049)
  t378 = extract<15:8>(v2049)
  t379 = extract<63:56>(v3010)
  t380 = extract<55:48>(v3010)
  t381 = extract<47:40>(v3010)
  t382 = extract<39:32>(v3010)
  t383 = extract<31:24>(v3010)
  t384 = extract<23:16>(v3010)
  t385 = extract<15:8>(v3010)
  t386 = extract<63:56>(v3036)
  t387 = extract<55:48>(v3036)
  t388 = extract<47:40>(v3036)
  t389 = extract<39:32>(v3036)
  t390 = extract<31:24>(v3036)
  t391 = extract<23:16>(v3036)
  t392 = extract<15:8>(v3036)
  t393 = extract<63:56>(v3062)
  t394 = extract<55:48>(v3062)
  t395 = extract<47:40>(v3062)
  t396 = extract<39:32>(v3062)
  t397 = extract<31:24>(v3062)
  t398 = extract<23:16>(v3062)
  t399 = extract<15:8>(v3062)
  t400 = extract<63:56>(v3075)
  t401 = extract<55:48>(v3075)
  t402 = extract<47:40>(v3075)
  t403 = extract<39:32>(v3075)
  t404 = extract<31:24>(v3075)
  t405 = extract<23:16>(v3075)
  t406 = extract<15:8>(v3075)
  t407 = extract<63:56>(v3090)
  t408 = extract<55:48>(v3090)
  t409 = extract<47:40>(v3090)
  t410 = extract<39:32>(v3090)
  t411 = extract<31:24>(v3090)
  t412 = extract<23:16>(v3090)
  t413 = extract<15:8>(v3090)
  t414 = extract<63:56>(v3116)
  t415 = extract<55:48>(v3116)
  t416 = extract<47:40>(v3116)
  t417 = extract<39:32>(v3116)
  t418 = extract<31:24>(v3116)
  t419 = extract<23:16>(v3116)
  t420 = extract<15:8>(v3116)
  t421 = extract<63:56>(v3129)
  t422 = extract<55:48>(v3129)
  t423 = extract<47:40>(v3129)
  t424 = extract<39:32>(v3129)
  t425 = extract<31:24>(v3129)
  t426 = extract<23:16>(v3129)
  t427 = extract<15:8>(v3129)
  t428 = extract<63:56>(v3142)
  t429 = extract<55:48>(v3142)
  t430 = extract<47:40>(v3142)
  t431 = extract<39:32>(v3142)
  t432 = extract<31:24>(v3142)
  t433 = extract<23:16>(v3142)
  t434 = extract<15:8>(v3142)
  t435 = extract<63:56>(v3155)
  t436 = extract<55:48>(v3155)
  t437 = extract<47:40>(v3155)
  t438 = extract<39:32>(v3155)
  t439 = extract<31:24>(v3155)
  t440 = extract<23:16>(v3155)
  t441 = extract<15:8>(v3155)
  t442 = extract<63:56>(v3168)
  t443 = extract<55:48>(v3168)
  t444 = extract<47:40>(v3168)
  t445 = extract<39:32>(v3168)
  t446 = extract<31:24>(v3168)
  t447 = extract<23:16>(v3168)
  t448 = extract<15:8>(v3168)
  t449 = (extract<31:0>(v5961) & 0x1)
  t450 = extract<63:56>(v5964)
  t451 = extract<55:48>(v5964)
  t452 = extract<47:40>(v5964)
  t453 = extract<39:32>(v5964)
  t454 = extract<31:24>(v5963)
  t455 = extract<23:16>(v5963)
  t456 = extract<15:8>(v5963)
  t457 = extract<63:56>(v6128)
  t458 = extract<55:48>(v6128)
  t459 = extract<47:40>(v6128)
  t460 = extract<39:32>(v6128)
  t461 = extract<31:24>(v6128)
  t462 = extract<23:16>(v6128)
  t463 = extract<15:8>(v6128)
  t464 = extract<63:56>(v6263)
  t465 = extract<55:48>(v6263)
  t466 = extract<47:40>(v6263)
  t467 = extract<39:32>(v6263)
  t468 = extract<31:24>(v6263)
  t469 = extract<23:16>(v6263)
  t470 = extract<15:8>(v6263)
  t471 = extract<31:0>(v6282)
  t472 = (v6284 & 0x400)
  t473 = (v6289 + v6289)
  t474 = extract<31:0>((v6282 + v4415))
  t475 = (v6306 - v6297)
  t476 = (extract<31:0>(v6337) & 0x6000000)
  t477 = (v6306 & 0x1fffff)
  t478 = (v6315 & 0x1fffff)
  t479 = extract<31:0>((v6390 + v6381))
  t480 = (0x400 - v6363)
  t481 = (v6371 - v6363)
  t482 = (v6397 + extract<31:0>(v6422))
  t483 = (v6443 - v6344)
  t484 = (v6454 - extract<31:0>(v6441))
  t485 = (extract<31:0>(v6490) & 0x30)
  t486 = extract<63:56>(v6507)
  t487 = extract<55:48>(v6507)
  t488 = extract<47:40>(v6507)
  t489 = extract<39:32>(v6507)
  t490 = extract<31:24>(v6506)
  t491 = extract<23:16>(v6506)
  t492 = extract<15:8>(v6506)
  t493 = (v6443 & 0x1fffff)
  t494 = (v6463 & 0x1fffff)
  t495 = extract<63:56>(v6545)
  t496 = extract<55:48>(v6545)
  t497 = extract<47:40>(v6545)
  t498 = extract<39:32>(v6545)
  t499 = extract<31:24>(v6545)
  t500 = extract<23:16>(v6545)
  t501 = extract<15:8>(v6545)
  t502 = (extract<31:0>(v6545) + 0x18)
  t503 = -(v6527)
  t504 = extract<31:0>(v6422)
  t505 = (((~(v6416) & ~(v6420)) == 1) ? 0x1 : 0x0)
  t506 = (extract<31:0>(v6390) + extract<31:0>(v6422))
  t507 = (v6615 & 0x1fffff)
  t508 = extract<31:0>(v6638)
  t509 = (v6640 & v6605)
  t510 = (v6643 | extract<31:0>(v6603))
  t511 = (v6535 - v6527)
  t512 = (((~(v6433) & ~(v6437)) == 1) ? 0x1 : 0x0)
  t513 = extract<31:0>(v6441)
  t514 = (v6344 + extract<31:0>(v6441))
  t515 = -(v6683)
  t516 = (v6692 & 0x1fffff)
  t517 = extract<31:0>(v6715)
  t518 = (v6717 & extract<31:0>(v6441))
  t519 = (v6720 | extract<31:0>(v6674))
  t520 = (v6572 + v6651)
  t521 = (v6736 - v6506)
  t522 = (v6747 - v6728)
  t523 = extract<63:56>(v6783)
  t524 = extract<55:48>(v6783)
  t525 = extract<47:40>(v6783)
  t526 = extract<39:32>(v6783)
  t527 = extract<31:24>(v6783)
  t528 = extract<23:16>(v6783)
  t529 = extract<15:8>(v6783)
  t530 = extract<31:0>(v6805)
  t531 = (v6736 & 0x1fffff)
  t532 = (v6756 & 0x1fffff)
  t533 = (0x18 - v6863)
  t534 = (v6651 + extract<31:0>(v6545))
  t535 = (v6903 & 0x1fffff)
  t536 = (v6871 - v6863)
  t537 = (v6728 + v6506)
  t538 = -(v6966)
  t539 = (v6975 & 0x1fffff)
  t540 = (((((v6989 == 1) ? 0x1 : 0x0) & ((((~(v6668) & ~(v6672)) == 1) ? 0x1 : 0x0) | (((v6713 == 1) ? 0x1 : 0x0) & v6680))) | (((~(v6944) & ~(v6948)) == 1) ? 0x1 : 0x0)) ^ (((((v6917 == 1) ? 0x1 : 0x0) & ((((~(v6597) & ~(v6601)) == 1) ? 0x1 : 0x0) | (((v6636 == 1) ? 0x1 : 0x0) & v6612))) | (((~(v6881) & ~(v6885)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6805)))
  t541 = zext<?>(v7014)
  t542 = extract<63:56>(v7052)
  t543 = extract<55:48>(v7052)
  t544 = extract<47:40>(v7052)
  t545 = extract<39:32>(v7052)
  t546 = extract<31:24>(v7052)
  t547 = extract<23:16>(v7052)
  t548 = extract<15:8>(v7052)
  t549 = extract<31:0>(v6801)
  t550 = (v7070 & 0x7812a4)
  t551 = (v7073 + v7073)
  t552 = extract<31:0>((0xfffffffffff812a4 + v6801))
  t553 = (v7090 & 0xffffff)
  t554 = -(v7081)
  t555 = extract<31:0>((v6801 + v7104))
  t556 = (v7112 + 0xfff812a4)
  t557 = (v7115 & 0xffffff)
  t558 = (extract<31:0>(v7145) & 0xff91aaff)
  t559 = (v7095 - 0xf812a4)
  t560 = (v7124 - v7095)
  t561 = (extract<31:0>(v7134) + extract<31:0>(v7175))
  t562 = extract<31:0>((v7195 + v7203))
  t563 = (v7205 - v7152)
  t564 = (v7210 - extract<31:0>(v7192))
  t565 = (v7205 & 0xffffff)
  t566 = (v7219 & 0xffffff)
  t567 = (extract<31:0>(v7271) & 0x1ff12)
  t568 = (v7246 - 0x48d57f)
  t569 = (v7194 & 0xffffff)
  t570 = (extract<31:0>(v7343) & extract<31:0>(v7175))
  t571 = (v7345 | extract<31:0>(v7327))
  t572 = (v7152 + extract<31:0>(v7192))
  t573 = -(v7361)
  t574 = (v7370 & 0xffffff)
  t575 = (extract<31:0>(v7393) & extract<31:0>(v7192))
  t576 = (v7254 - v7246)
  t577 = (extract<31:0>(v7418) | v7395)
  t578 = (v7420 | v7278)
  t579 = (v7353 + extract<31:0>(v7264))
  t580 = (v7428 * 0xe2acffff)
  t581 = (v7445 + v7436)
  t582 = (v7450 + 0xffffff89)
  t583 = extract<63:56>(v7522)
  t584 = extract<55:48>(v7522)
  t585 = extract<47:40>(v7522)
  t586 = extract<39:32>(v7522)
  t587 = extract<31:24>(v7522)
  t588 = extract<23:16>(v7522)
  t589 = extract<15:8>(v7522)
  t590 = extract<63:56>(v8041)
  t591 = extract<55:48>(v8041)
  t592 = extract<47:40>(v8041)
  t593 = extract<39:32>(v8041)
  t594 = extract<31:24>(v8041)
  t595 = extract<23:16>(v8041)
  t596 = extract<15:8>(v8041)
  t597 = extract<63:56>(v8156)
  t598 = extract<55:48>(v8156)
  t599 = extract<47:40>(v8156)
  t600 = extract<39:32>(v8156)
  t601 = extract<31:24>(v8156)
  t602 = extract<23:16>(v8156)
  t603 = extract<15:8>(v8156)
  t604 = extract<31:0>(v8179)
  t605 = (v8189 & 0x1fffff)
  t606 = extract<31:0>(v8248)
  t607 = -(v8213)
  t608 = (v8255 + extract<31:0>(v8281))
  t609 = (v8300 - v8258)
  t610 = (v8311 - extract<31:0>(v8298))
  t611 = extract<31:0>(v8298)
  t612 = (v8300 & 0x1fffff)
  t613 = (v8320 & 0x1fffff)
  t614 = extract<31:0>(v8366)
  t615 = -(v8350)
  t616 = extract<31:0>(v8281)
  t617 = (extract<31:0>(v8248) + extract<31:0>(v8281))
  t618 = (v8434 & 0x1fffff)
  t619 = extract<31:0>(v8457)
  t620 = (v8459 & v8424)
  t621 = (v8462 | extract<31:0>(v8422))
  t622 = (v8358 - v8350)
  t623 = (v8258 + v8329)
  t624 = -(v8502)
  t625 = (v8511 & 0x1fffff)
  t626 = extract<31:0>(v8534)
  t627 = (v8545 & v8329)
  t628 = (v8548 | extract<31:0>(v8493))
  t629 = (v8396 + v8470)
  t630 = (v8564 - v8399)
  t631 = (v8575 - v8556)
  t632 = extract<31:0>(v8611)
  t633 = (v8564 & 0x1fffff)
  t634 = (v8584 & 0x1fffff)
  t635 = -(v8653)
  t636 = (v8470 + extract<31:0>(v8366))
  t637 = (v8693 & 0x1fffff)
  t638 = (v8661 - v8653)
  t639 = (v8556 + v8399)
  t640 = -(v8756)
  t641 = (v8765 & 0x1fffff)
  t642 = (((((v8779 == 1) ? 0x1 : 0x0) & ((((~(v8487) & ~(v8491)) == 1) ? 0x1 : 0x0) | (((v8532 == 1) ? 0x1 : 0x0) & v8499))) | (((~(v8734) & ~(v8738)) == 1) ? 0x1 : 0x0)) ^ (((((v8707 == 1) ? 0x1 : 0x0) & ((((~(v8416) & ~(v8420)) == 1) ? 0x1 : 0x0) | (((v8455 == 1) ? 0x1 : 0x0) & v8431))) | (((~(v8671) & ~(v8675)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v8637) ^ extract<7:0>(v8611))))
  t643 = zext<?>(v8804)
  t644 = extract<63:56>(v9309)
  t645 = extract<55:48>(v9309)
  t646 = extract<47:40>(v9309)
  t647 = extract<39:32>(v9309)
  t648 = extract<31:24>(v9309)
  t649 = extract<23:16>(v9309)
  t650 = extract<15:8>(v9309)
  t651 = extract<63:56>(v9322)
  t652 = extract<55:48>(v9322)
  t653 = extract<47:40>(v9322)
  t654 = extract<39:32>(v9322)
  t655 = extract<31:24>(v9322)
  t656 = extract<23:16>(v9322)
  t657 = extract<15:8>(v9322)
  t658 = extract<63:56>(v9335)
  t659 = extract<55:48>(v9335)
  t660 = extract<47:40>(v9335)
  t661 = extract<39:32>(v9335)
  t662 = extract<31:24>(v9335)
  t663 = extract<23:16>(v9335)
  t664 = extract<15:8>(v9335)
  t665 = extract<63:56>(v9348)
  t666 = extract<55:48>(v9348)
  t667 = extract<47:40>(v9348)
  t668 = extract<39:32>(v9348)
  t669 = extract<31:24>(v9348)
  t670 = extract<23:16>(v9348)
  t671 = extract<15:8>(v9348)
  t672 = extract<63:56>(v8921)
  t673 = extract<55:48>(v8921)
  t674 = extract<47:40>(v8921)
  t675 = extract<39:32>(v8921)
  t676 = extract<31:24>(v8921)
  t677 = extract<23:16>(v8921)
  t678 = extract<15:8>(v8921)
  t679 = extract<63:56>(v9037)
  t680 = extract<55:48>(v9037)
  t681 = extract<47:40>(v9037)
  t682 = extract<39:32>(v9037)
  t683 = extract<31:24>(v9037)
  t684 = extract<23:16>(v9037)
  t685 = extract<15:8>(v9037)
  t686 = extract<63:56>(v9426)
  t687 = extract<55:48>(v9426)
  t688 = extract<47:40>(v9426)
  t689 = extract<39:32>(v9426)
  t690 = extract<31:24>(v9426)
  t691 = extract<23:16>(v9426)
  t692 = extract<15:8>(v9426)
  t693 = extract<63:56>(v9544)
  t694 = extract<55:48>(v9544)
  t695 = extract<47:40>(v9544)
  t696 = extract<39:32>(v9544)
  t697 = extract<31:24>(v9544)
  t698 = extract<23:16>(v9544)
  t699 = extract<15:8>(v9544)
  t700 = extract<63:56>(v9608)
  t701 = extract<55:48>(v9608)
  t702 = extract<47:40>(v9608)
  t703 = extract<39:32>(v9608)
  t704 = extract<31:24>(v9608)
  t705 = extract<23:16>(v9608)
  t706 = extract<15:8>(v9608)
  t707 = extract<63:56>(v9643)
  t708 = extract<55:48>(v9643)
  t709 = extract<47:40>(v9643)
  t710 = extract<39:32>(v9643)
  t711 = extract<31:24>(v9643)
  t712 = extract<23:16>(v9643)
  t713 = extract<15:8>(v9643)
  t714 = extract<63:56>(v9528)
  t715 = extract<55:48>(v9528)
  t716 = extract<47:40>(v9528)
  t717 = extract<39:32>(v9528)
  t718 = extract<31:24>(v9528)
  t719 = extract<23:16>(v9528)
  t720 = extract<15:8>(v9528)
  t721 = extract<63:56>(v9795)
  t722 = extract<55:48>(v9795)
  t723 = extract<47:40>(v9795)
  t724 = extract<39:32>(v9795)
  t725 = extract<31:24>(v9795)
  t726 = extract<23:16>(v9795)
  t727 = extract<15:8>(v9795)
  t728 = extract<63:56>(v10109)
  t729 = extract<55:48>(v10109)
  t730 = extract<47:40>(v10109)
  t731 = extract<39:32>(v10109)
  t732 = extract<31:24>(v10109)
  t733 = extract<23:16>(v10109)
  t734 = extract<15:8>(v10109)
  t735 = extract<63:56>(v10117)
  t736 = extract<55:48>(v10117)
  t737 = extract<47:40>(v10117)
  t738 = extract<39:32>(v10117)
  t739 = extract<31:24>(v10117)
  t740 = extract<23:16>(v10117)
  t741 = extract<15:8>(v10117)
  t742 = extract<63:56>(v10149)
  t743 = extract<55:48>(v10149)
  t744 = extract<47:40>(v10149)
  t745 = extract<39:32>(v10149)
  t746 = extract<31:24>(v10149)
  t747 = extract<23:16>(v10149)
  t748 = extract<15:8>(v10149)
  t749 = extract<63:56>(v10147)
  t750 = extract<55:48>(v10147)
  t751 = extract<47:40>(v10147)
  t752 = extract<39:32>(v10147)
  t753 = extract<31:24>(v10147)
  t754 = extract<23:16>(v10147)
  t755 = extract<15:8>(v10147)
  t756 = extract<63:56>(v10103)
  t757 = extract<55:48>(v10103)
  t758 = extract<47:40>(v10103)
  t759 = extract<39:32>(v10103)
  t760 = extract<31:24>(v10103)
  t761 = extract<23:16>(v10103)
  t762 = extract<15:8>(v10103)
  t763 = extract<7:0>(v10329)
  t764 = (0x2 * extract<7:0>(v10329))
  t765 = (0x3 * extract<7:0>(v10329))
  t766 = (0x4 * extract<7:0>(v10329))
  t767 = (0x5 * extract<7:0>(v10329))
  t768 = (0x6 * extract<7:0>(v10329))
  t769 = (0x7 * extract<7:0>(v10329))
  t770 = (0x8 * extract<7:0>(v10329))
  t771 = (0x9 * extract<7:0>(v10329))
  t772 = (0xa * extract<7:0>(v10329))
  t773 = (0xb * extract<7:0>(v10329))
  t774 = (0xc * extract<7:0>(v10329))
  t775 = (0xd * extract<7:0>(v10329))
  t776 = (0xe * extract<7:0>(v10329))
  t777 = (0xf * extract<7:0>(v10329))
  t778 = (0x10 * extract<7:0>(v10329))
  t779 = (0x11 * extract<7:0>(v10329))
  t780 = (0x12 * extract<7:0>(v10329))
  t781 = (0x13 * extract<7:0>(v10329))
  t782 = (0x14 * extract<7:0>(v10329))
  t783 = (0x15 * extract<7:0>(v10329))
  t784 = (0x16 * extract<7:0>(v10329))
  t785 = (0x17 * extract<7:0>(v10329))
  t786 = (0x18 * extract<7:0>(v10329))
  t787 = (0x19 * extract<7:0>(v10329))
  t788 = (0x1a * extract<7:0>(v10329))
  t789 = (0x1b * extract<7:0>(v10329))
  t790 = (0x1c * extract<7:0>(v10329))
  t791 = (0x1d * extract<7:0>(v10329))
  t792 = (0x1e * extract<7:0>(v10329))
  t793 = (0x1f * extract<7:0>(v10329))
  t794 = (0x20 * extract<7:0>(v10329))
  t795 = (0x21 * extract<7:0>(v10329))
  t796 = (0x22 * extract<7:0>(v10329))
  t797 = (0x23 * extract<7:0>(v10329))
  t798 = (0x24 * extract<7:0>(v10329))
  t799 = (0x25 * extract<7:0>(v10329))
  t800 = (0x26 * extract<7:0>(v10329))
  t801 = (0x27 * extract<7:0>(v10329))
  t802 = (0x28 * extract<7:0>(v10329))
  t803 = (0x29 * extract<7:0>(v10329))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f9a6a1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ae3eac: mov rbp, rsp
    rbp = v2770;

    // 0x141ae3eb6: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x141ae3ebe: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141ae3f00: mov r8, rsi
    r8 = v2852;

    // 0x141ae3f0e: mov rcx, rax
    rcx = v2867;

    // 0x141ae3f28: imul rsi, r8
    rsi = v2900;

    // 0x141ae3f59: mov r8, rdi
    r8 = v2965;

    // 0x141ae3f60: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x141ae3f7a: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141ae3f8b: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141ae3f9d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141ae3fa6: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141ae3fb2: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141ae3fba: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141ae3fc9: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141ae3fd5: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141ae3fe4: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141ae3ff3: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141ae4002: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141ae4011: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141ae4053: mov rdx, rax
    rdx = v3224;

    // 0x141ae406e: imul rsi, rdx
    rsi = v3244;

    // 0x141ae40a2: mov rdi, rax
    rdi = v3224;

    // 0x141ae40b5: imul r8, rdx
    r8 = v3328;

    // 0x141ae40ea: imul rsi, rdx
    rsi = v3382;

    // 0x141ae4139: mov rax, r13
    rax = v3088;

    // 0x141ae417a: mov r12, r8
    r12 = v3412;

    // 0x141ae4184: mov rcx, r12
    rcx = v3543;

    // 0x141ae418b: mov rax, r12
    rax = v3543;

    // 0x141ae419f: mov r15, r8
    r15 = v3412;

    // 0x141ae41a9: mov rcx, r15
    rcx = v3583;

    // 0x141ae41b0: mov r11, r15
    r11 = v3583;

    // 0x141ae41cb: mov rsi, rax
    rsi = v3619;

    // 0x141ae41e9: mov r14, r8
    r14 = v3412;

    // 0x141ae41f3: mov rcx, r14
    rcx = v3674;

    // 0x141ae41fa: mov r15, r14
    r15 = v3674;

    // 0x141ae421f: mov r12, qword ptr [rbp - 0x70]
    r12 = v2852;

    // 0x141ae4223: imul rdx, r12
    rdx = v3476;

    // 0x141ae4249: mov rcx, r8
    rcx = v3783;

    // 0x141ae4250: mov r15, r8
    r15 = v3783;

    // 0x141ae4294: mov r14, rax
    r14 = v3854;

    // 0x141ae429f: mov r11, qword ptr [rbp - 0xd8]
    r11 = v2792;

    // 0x141ae42ac: add rax, rdi
    rax = v3900;

    // 0x141ae42ba: mov r15, qword ptr [rbp - 0x60]
    r15 = v3023;

    // 0x141ae42be: imul rax, r15
    rax = v3908;

    // 0x141ae42c8: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2965;

    // 0x141ae42cc: imul rcx, rdi
    rcx = v3946;

    // 0x141ae431e: mov rsi, r12
    rsi = v3741;

    // 0x141ae4321: imul r10, r12
    r10 = v4015;

    // 0x141ae432b: mov r8, qword ptr [rbp - 0x90]
    r8 = v3088;

    // 0x141ae4346: add rax, rdx
    rax = v4084;

    // 0x141ae4349: imul rax, r15
    rax = v4096;

    // 0x141ae434d: mov r12, r15
    r12 = v3940;

    // 0x141ae4376: imul rdx, rdi
    rdx = v4137;

    // 0x141ae438e: mov rbx, r9
    rbx = v2794;

    // 0x141ae43b1: imul rax, rsi
    rax = v4214;

    // 0x141ae43b5: mov r15, rsi
    r15 = v4050;

    // 0x141ae43d8: imul rdx, r12
    rdx = v4255;

    // 0x141ae4413: imul rsi, rdi
    rsi = v4305;

    // 0x141ae442b: mov r9, qword ptr [rbp - 0x20]
    r9 = v3049;

    // 0x141ae442f: mov rsi, r9
    rsi = v4364;

    // 0x141ae4439: mov rcx, rsi
    rcx = v4375;

    // 0x141ae4440: mov rdx, rsi
    rdx = v4375;

    // 0x141ae4447: shr rdx, cl
    rdx = v4390;

    // 0x141ae4457: mov r8, r9
    r8 = v4364;

    // 0x141ae445a: mov r13, r9
    r13 = v4364;

    // 0x141ae4464: mov rcx, r8
    rcx = v4424;

    // 0x141ae446b: mov rsi, r8
    rsi = v4424;

    // 0x141ae448d: mov r8, r9
    r8 = v4364;

    // 0x141ae4497: mov rcx, r8
    rcx = v4486;

    // 0x141ae449e: mov r10, r8
    r10 = v4486;

    // 0x141ae44d6: mov r8, r9
    r8 = v4364;

    // 0x141ae44e0: mov rcx, r8
    rcx = v4563;

    // 0x141ae44e7: mov r10, r8
    r10 = v4563;

    // 0x141ae451b: mov r8, r9
    r8 = v4364;

    // 0x141ae4525: mov rcx, r8
    rcx = v4646;

    // 0x141ae452c: mov r10, r8
    r10 = v4646;

    // 0x141ae4557: mov r9, rcx
    r9 = v4707;

    // 0x141ae456b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3103;

    // 0x141ae456f: mov rsi, r11
    rsi = v4729;

    // 0x141ae4572: xor rsi, rdi
    rsi = v4727;

    // 0x141ae4579: mov rcx, rsi
    rcx = v4740;

    // 0x141ae4580: mov rdx, rsi
    rdx = v4740;

    // 0x141ae4587: shr rdx, cl
    rdx = v4755;

    // 0x141ae4597: mov r10, r11
    r10 = v4729;

    // 0x141ae459a: mov r14, r11
    r14 = v4729;

    // 0x141ae459d: xor r10, r8
    r10 = v4776;

    // 0x141ae45a4: mov rcx, r10
    rcx = v4789;

    // 0x141ae45ab: mov rsi, r10
    rsi = v4789;

    // 0x141ae45cd: mov r8, r11
    r8 = v4729;

    // 0x141ae45d0: xor r8, rdi
    r8 = v4840;

    // 0x141ae45d7: mov rcx, r8
    rcx = v4851;

    // 0x141ae45de: mov r10, r8
    r10 = v4851;

    // 0x141ae4620: sub rdx, rax
    rdx = v4929;

    // 0x141ae462b: imul rdx, r8
    rdx = v4931;

    // 0x141ae4640: mov r10, r11
    r10 = v4729;

    // 0x141ae4643: xor r10, r8
    r10 = v4965;

    // 0x141ae464a: mov rcx, r10
    rcx = v4976;

    // 0x141ae4651: mov r11, r10
    r11 = v4976;

    // 0x141ae467c: mov r9, r8
    r9 = v5047;

    // 0x141ae4689: mov r10, r14
    r10 = v4780;

    // 0x141ae468c: xor r10, r8
    r10 = v5051;

    // 0x141ae4693: mov rcx, r10
    rcx = v5062;

    // 0x141ae469a: mov r11, r10
    r11 = v5062;

    // 0x141ae46c0: add rdx, rax
    rdx = v4952;

    // 0x141ae46c3: mov rdi, r11
    rdi = v5122;

    // 0x141ae46d3: mov r10, r14
    r10 = v4780;

    // 0x141ae46d6: xor r10, r8
    r10 = v5158;

    // 0x141ae46dd: mov rcx, r10
    rcx = v5169;

    // 0x141ae46e4: mov rsi, r10
    rsi = v5169;

    // 0x141ae470c: mov r8, r14
    r8 = v4780;

    // 0x141ae470f: xor r8, rdi
    r8 = v5219;

    // 0x141ae4716: mov rcx, r8
    rcx = v5230;

    // 0x141ae471d: mov r11, r8
    r11 = v5230;

    // 0x141ae4757: mov r8, r14
    r8 = v4780;

    // 0x141ae475a: xor r8, rdi
    r8 = v5306;

    // 0x141ae4761: mov rcx, r8
    rcx = v5317;

    // 0x141ae4768: mov r11, r8
    r11 = v5317;

    // 0x141ae4793: mov r11, r14
    r11 = v4780;

    // 0x141ae4796: xor r11, rdi
    r11 = v5373;

    // 0x141ae479d: mov rcx, r11
    rcx = v5384;

    // 0x141ae47a4: mov r14, r11
    r14 = v5384;

    // 0x141ae47d7: add rax, rdx
    rax = v5140;

    // 0x141ae47da: mov rdx, r12
    rdx = v4108;

    // 0x141ae47df: mov rsi, rcx
    rsi = v5484;

    // 0x141ae47e9: mov r9, qword ptr [rbp - 0x68]
    r9 = v3412;

    // 0x141ae47f4: mov rcx, r9
    rcx = v5513;

    // 0x141ae47fb: mov r8, r9
    r8 = v5513;

    // 0x141ae4805: mov r12, qword ptr [rbp - 0x40]
    r12 = v3854;

    // 0x141ae4828: imul rdx, rsi
    rdx = v5582;

    // 0x141ae4843: lea rcx, [rdx + rsi]
    rcx = v5590;

    // 0x141ae4861: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3062;

    // 0x141ae4865: mov r11, rbx
    r11 = v5646;

    // 0x141ae4868: xor r11, r10
    r11 = t1;

    // 0x141ae486b: imul r11, r10
    r11 = t2;

    // 0x141ae486f: mov rcx, r11
    rcx = v5657;

    // 0x141ae4872: shr rcx, 0x3c
    rcx = t3;

    // 0x141ae4876: mov rdi, r11
    rdi = v5657;

    // 0x141ae4879: shr rdi, 0x20
    rdi = t4;

    // 0x141ae487d: shr rdi, cl
    rdi = t5;

    // 0x141ae488a: mov r14, rbx
    r14 = v5646;

    // 0x141ae488d: xor r14, r9
    r14 = t6;

    // 0x141ae4890: imul r14, r9
    r14 = t7;

    // 0x141ae4894: mov rcx, r14
    rcx = v5697;

    // 0x141ae4897: shr rcx, 0x3c
    rcx = t8;

    // 0x141ae489b: mov r15, r14
    r15 = v5697;

    // 0x141ae489e: shr r15, 0x20
    r15 = t9;

    // 0x141ae48a2: shr r15, cl
    r15 = t10;

    // 0x141ae48a5: xor rdi, r11
    rdi = t11;

    // 0x141ae48a8: imul rdi, r10
    rdi = t12;

    // 0x141ae48ac: xor r15, r14
    r15 = t13;

    // 0x141ae48af: imul r15, r9
    r15 = t14;

    // 0x141ae48b3: xor r15, rdi
    r15 = t15;

    // 0x141ae48c0: xor r10, r15
    r10 = t16;

    // 0x141ae48cd: mov r11, rbx
    r11 = v5646;

    // 0x141ae48d0: xor r11, r9
    r11 = t17;

    // 0x141ae48d3: imul r11, r9
    r11 = t18;

    // 0x141ae48d7: mov rcx, r11
    rcx = v5775;

    // 0x141ae48da: shr rcx, 0x3c
    rcx = t19;

    // 0x141ae48de: mov r14, r11
    r14 = v5775;

    // 0x141ae48e1: shr r14, 0x20
    r14 = t20;

    // 0x141ae48e5: shr r14, cl
    r14 = t21;

    // 0x141ae48e8: xor r14, r11
    r14 = t22;

    // 0x141ae48eb: imul r14, r9
    r14 = t23;

    // 0x141ae48ef: xor r14, rdi
    r14 = t24;

    // 0x141ae48fc: xor r11, r14
    r11 = t25;

    // 0x141ae4909: mov r14, rbx
    r14 = v5646;

    // 0x141ae490c: xor r14, r9
    r14 = t26;

    // 0x141ae490f: imul r14, r9
    r14 = t27;

    // 0x141ae4913: mov rcx, r14
    rcx = v5842;

    // 0x141ae4916: shr rcx, 0x3c
    rcx = t28;

    // 0x141ae491a: mov r15, r14
    r15 = v5842;

    // 0x141ae491d: shr r15, 0x20
    r15 = t29;

    // 0x141ae4921: shr r15, cl
    r15 = t30;

    // 0x141ae4924: or r11, r10
    r11 = t31;

    // 0x141ae4927: xor r15, r14
    r15 = t32;

    // 0x141ae492a: imul r15, r9
    r15 = t33;

    // 0x141ae492e: xor r15, rdi
    r15 = t34;

    // 0x141ae493b: xor rcx, r15
    rcx = t35;

    // 0x141ae493e: mov r12, qword ptr [rbp - 0x50]
    r12 = v2794;

    // 0x141ae4945: mov r10, qword ptr [rbp - 0x18]
    r10 = v2965;

    // 0x141ae4954: imul r8, r9
    r8 = v5636;

    // 0x141ae4958: or rcx, r11
    rcx = t36;

    // 0x141ae4965: mov r9, qword ptr [rbp - 8]
    r9 = v3968;

    // 0x141ae4976: sete cl
    rcx = t37;

    // 0x141ae4979: and ecx, r10d
    rcx = t38;

    // 0x141ae497c: mov r11, rcx
    r11 = v5964;

    // 0x141ae498d: xor rbx, r9
    rbx = t39;

    // 0x141ae4990: imul rbx, r9
    rbx = t40;

    // 0x141ae4994: mov rcx, rbx
    rcx = v5993;

    // 0x141ae4997: shr rcx, 0x3c
    rcx = t41;

    // 0x141ae499b: mov r10, rbx
    r10 = v5993;

    // 0x141ae499e: shr r10, 0x20
    r10 = t42;

    // 0x141ae49a2: shr r10, cl
    r10 = t43;

    // 0x141ae49a5: xor r10, rbx
    r10 = t44;

    // 0x141ae49a8: imul r10, r9
    r10 = t45;

    // 0x141ae49ac: xor r10, rdi
    r10 = t46;

    // 0x141ae49af: sub r10, rax
    r10 = t47;

    // 0x141ae49b2: sub r10, rdx
    r10 = t48;

    // 0x141ae49b5: sub r10, r8
    r10 = t49;

    // 0x141ae49b8: sub r10, rsi
    r10 = v6056;

    // 0x141ae49c5: add rcx, r10
    rcx = t50;

    // 0x141ae49d2: add rax, rsi
    rax = v6090;

    // 0x141ae49e5: imul rcx, r11
    rcx = t51;

    // 0x141ae49e9: add rdx, rcx
    rdx = t52;

    // 0x141ae49f9: mov rax, qword ptr [rbp - 0xa0]
    rax = v3183;

    // 0x141ae4a03: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3010;

    // 0x141ae4a07: sub rdx, rax
    rdx = v6173;

    // 0x141ae4a0a: mov rcx, rdx
    rcx = v6175;

    // 0x141ae4a0d: mov rsi, rdx
    rsi = v6175;

    // 0x141ae4a18: add rax, rcx
    rax = v6187;

    // 0x141ae4a1b: mov rdx, r14
    rdx = v5946;

    // 0x141ae4a1e: sub rdx, rax
    rdx = v6199;

    // 0x141ae4a21: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6201;

    // 0x141ae4a26: add rax, rdx
    rax = v6209;

    // 0x141ae4a29: add rdx, rcx
    rdx = v6209;

    // 0x141ae4a2c: mov rcx, rsi
    rcx = v6185;

    // 0x141ae4a2f: sub rcx, rdx
    rcx = t53;

    // 0x141ae4a32: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5484;

    // 0x141ae4a39: or rbx, qword ptr [rbp - 0x70]
    rbx = v6239;

    // 0x141ae4a41: imul rcx, rbx
    rcx = v6231;

    // 0x141ae4a45: add rcx, rax
    rcx = t54;

    // 0x141ae4a4c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3075;

    // 0x141ae4a50: mov ecx, edx
    rcx = t55;

    // 0x141ae4a52: mov rax, r13
    rax = v4415;

    // 0x141ae4a55: and ecx, eax
    rcx = t56;

    // 0x141ae4a57: add ecx, ecx
    rcx = t57;

    // 0x141ae4a59: lea esi, [rdx + r13]
    rsi = t58;

    // 0x141ae4a5d: mov r9, rdx
    r9 = v6282;

    // 0x141ae4a60: mov rdx, r13
    rdx = v4415;

    // 0x141ae4a63: mov eax, esi
    rax = t58;

    // 0x141ae4a65: sub esi, ecx
    rsi = t59;

    // 0x141ae4a67: mov rbx, rsi
    rbx = v6316;

    // 0x141ae4a6a: mov rcx, r13
    rcx = v4415;

    // 0x141ae4a71: mov rdi, r9
    rdi = v6309;

    // 0x141ae4a74: shr rdi, 0x14
    rdi = t60;

    // 0x141ae4a78: and edi, ecx
    rdi = t61;

    // 0x141ae4a85: and eax, r10d
    rax = t62;

    // 0x141ae4a88: and ebx, r10d
    rbx = t63;

    // 0x141ae4a8b: mov r11, r13
    r11 = v4415;

    // 0x141ae4a92: mov r8, r9
    r8 = v6309;

    // 0x141ae4a95: shr r8, 0x15
    r8 = t64;

    // 0x141ae4a99: lea esi, [r8 + r11]
    rsi = t65;

    // 0x141ae4aa5: seta r15b
    r15 = t66;

    // 0x141ae4aae: mov rdx, rbx
    rdx = v6372;

    // 0x141ae4ab1: seta r14b
    r14 = t67;

    // 0x141ae4ab5: add esi, r15d
    rsi = t68;

    // 0x141ae4ab8: mov r12d, esi
    r12 = t68;

    // 0x141ae4abb: sub esi, edi
    rsi = t69;

    // 0x141ae4abd: sub esi, r14d
    rsi = t70;

    // 0x141ae4ac0: mov ecx, esi
    rcx = t70;

    // 0x141ae4ac2: shl rsi, 0x15
    rsi = t71;

    // 0x141ae4ac6: or rdx, rsi
    rdx = t72;

    // 0x141ae4ac9: mov rsi, r9
    rsi = v6309;

    // 0x141ae4acc: shr rsi, 0x29
    rsi = t73;

    // 0x141ae4ad0: mov rax, r13
    rax = v4415;

    // 0x141ae4ad7: and esi, eax
    rsi = t74;

    // 0x141ae4ae5: and r12d, ebx
    r12 = t75;

    // 0x141ae4ae8: and ecx, ebx
    rcx = t76;

    // 0x141ae4aea: mov rax, r9
    rax = v6309;

    // 0x141ae4aed: shr rax, 0x2a
    rax = t77;

    // 0x141ae4af5: mov r9, r13
    r9 = v4415;

    // 0x141ae4afc: add eax, r9d
    rax = t78;

    // 0x141ae4b08: seta r10b
    r10 = t79;

    // 0x141ae4b0c: mov ebx, r15d
    rbx = t80;

    // 0x141ae4b16: add r8d, r15d
    r8 = t81;

    // 0x141ae4b23: sete r15b
    r15 = t82;

    // 0x141ae4b27: mov r13d, r15d
    r13 = t83;

    // 0x141ae4b2a: and r13d, ebx
    r13 = t84;

    // 0x141ae4b2d: or r13d, r10d
    r13 = t85;

    // 0x141ae4b36: seta r8b
    r8 = t86;

    // 0x141ae4b41: add edi, r14d
    rdi = t87;

    // 0x141ae4b44: neg edi
    rdi = t88;

    // 0x141ae4b4e: sete bl
    rbx = t89;

    // 0x141ae4b51: mov r11d, ebx
    r11 = t90;

    // 0x141ae4b54: and r11d, r14d
    r11 = t91;

    // 0x141ae4b57: or r11d, r8d
    r11 = t92;

    // 0x141ae4b5a: add eax, r13d
    rax = t93;

    // 0x141ae4b5d: mov r12d, eax
    r12 = t93;

    // 0x141ae4b60: sub eax, esi
    rax = t94;

    // 0x141ae4b62: sub eax, r11d
    rax = t95;

    // 0x141ae4b65: mov r14d, eax
    r14 = t95;

    // 0x141ae4b68: shl rax, 0x2a
    rax = t96;

    // 0x141ae4b76: and rdx, rcx
    rdx = t97;

    // 0x141ae4b79: or rdx, rax
    rdx = t98;

    // 0x141ae4b80: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3075;

    // 0x141ae4b84: mov rcx, rdi
    rcx = v6801;

    // 0x141ae4b87: shr rcx, 0x3f
    rcx = t99;

    // 0x141ae4b8b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3049;

    // 0x141ae4b8f: mov rax, rsi
    rax = v6812;

    // 0x141ae4b96: xor eax, ecx
    rax = t100;

    // 0x141ae4b98: mov rdx, rdi
    rdx = v6801;

    // 0x141ae4b9b: shr rdx, 0x3e
    rdx = t101;

    // 0x141ae4ba5: xor esi, eax
    rsi = t100;

    // 0x141ae4bac: and r12d, eax
    r12 = t102;

    // 0x141ae4baf: and r14d, eax
    r14 = t103;

    // 0x141ae4bb5: seta al
    rax = t104;

    // 0x141ae4bb8: and r15b, byte ptr [rbp - 0xb4]
    r15 = t105;

    // 0x141ae4bbf: or r10b, r15b
    r10 = t106;

    // 0x141ae4bc2: add r13d, dword ptr [rbp - 8]
    r13 = t107;

    // 0x141ae4bcd: sete dl
    rdx = t108;

    // 0x141ae4bd0: and dl, r10b
    rdx = t109;

    // 0x141ae4bd3: or dl, al
    rdx = t110;

    // 0x141ae4bd5: xor dl, sil
    rdx = t111;

    // 0x141ae4bdb: seta al
    rax = t112;

    // 0x141ae4bde: and bl, byte ptr [rbp - 0xb8]
    rbx = t113;

    // 0x141ae4be4: or r8b, bl
    r8 = t114;

    // 0x141ae4be7: add r11d, dword ptr [rbp - 0xe8]
    r11 = t115;

    // 0x141ae4bee: neg r11d
    r11 = t116;

    // 0x141ae4bf8: sete cl
    rcx = t117;

    // 0x141ae4bfb: and cl, r8b
    rcx = t118;

    // 0x141ae4bfe: or cl, al
    rcx = t119;

    // 0x141ae4c00: xor cl, dl
    rcx = t120;

    // 0x141ae4c02: movzx eax, cl
    rax = t121;

    // 0x141ae4c05: shl rax, 0x3f
    rax = t122;

    // 0x141ae4c09: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6783;

    // 0x141ae4c0d: btr rbx, 0x3f
    rbx = t123;

    // 0x141ae4c12: sub rbx, qword ptr [rbp - 0x10]
    rbx = t124;

    // 0x141ae4c16: add rbx, rax
    rbx = t125;

    // 0x141ae4c1e: mov rax, qword ptr [rbp - 0x18]
    rax = v5964;

    // 0x141ae4c22: or rax, qword ptr [rbp - 0x30]
    rax = t126;

    // 0x141ae4c2a: mov eax, edi
    rax = t127;

    // 0x141ae4c2c: and eax, 0x7812a4
    rax = t128;

    // 0x141ae4c31: add eax, eax
    rax = t129;

    // 0x141ae4c33: lea r9d, [rdi - 0x7ed5c]
    r9 = t130;

    // 0x141ae4c3f: and r9d, ecx
    r9 = t131;

    // 0x141ae4c42: neg eax
    rax = t132;

    // 0x141ae4c44: lea r13d, [rdi + rax]
    r13 = t133;

    // 0x141ae4c48: add r13d, 0xfff812a4
    r13 = t134;

    // 0x141ae4c4f: and r13d, ecx
    r13 = t135;

    // 0x141ae4c52: mov rsi, rdi
    rsi = v6801;

    // 0x141ae4c55: shr rsi, 0x18
    rsi = t136;

    // 0x141ae4c59: mov rcx, rdi
    rcx = v6801;

    // 0x141ae4c5c: mov r12, rdi
    r12 = v6801;

    // 0x141ae4c5f: shr rcx, 0x17
    rcx = t137;

    // 0x141ae4c63: and ecx, 0xff91aaff
    rcx = t138;

    // 0x141ae4c73: setb r8b
    r8 = t139;

    // 0x141ae4c7c: seta dl
    rdx = t140;

    // 0x141ae4c7f: add esi, r8d
    rsi = t141;

    // 0x141ae4c88: lea eax, [rsi + r14]
    rax = t142;

    // 0x141ae4c8c: mov r9d, eax
    r9 = t142;

    // 0x141ae4c8f: sub eax, ecx
    rax = t143;

    // 0x141ae4c91: sub eax, edx
    rax = t144;

    // 0x141ae4c93: mov r11d, eax
    r11 = t144;

    // 0x141ae4c96: shl rax, 0x18
    rax = t145;

    // 0x141ae4c9a: or r13, rax
    r13 = t146;

    // 0x141ae4ca2: and r9d, eax
    r9 = t147;

    // 0x141ae4ca5: and r11d, eax
    r11 = t148;

    // 0x141ae4ca8: mov r10, rdi
    r10 = v6801;

    // 0x141ae4cab: shr r10, 0x30
    r10 = t149;

    // 0x141ae4caf: shr r12, 0x2f
    r12 = t150;

    // 0x141ae4cb3: and r12d, 0x1ff12
    r12 = t151;

    // 0x141ae4cba: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x141ae4cd3: setb r15b
    r15 = t152;

    // 0x141ae4ce0: sete r14b
    r14 = t153;

    // 0x141ae4ce4: and r14d, r8d
    r14 = t154;

    // 0x141ae4ce7: or r14d, r15d
    r14 = t155;

    // 0x141ae4cea: add ecx, edx
    rcx = t156;

    // 0x141ae4cec: neg ecx
    rcx = t157;

    // 0x141ae4cf6: sete sil
    rsi = t158;

    // 0x141ae4cfa: and esi, edx
    rsi = t159;

    // 0x141ae4d01: seta cl
    rcx = t160;

    // 0x141ae4d04: or ecx, esi
    rcx = t161;

    // 0x141ae4d06: or ecx, r12d
    rcx = t162;

    // 0x141ae4d09: add r14d, r10d
    r14 = t163;

    // 0x141ae4d0c: imul ecx, eax
    rcx = t164;

    // 0x141ae4d0f: add ecx, r14d
    rcx = t165;

    // 0x141ae4d12: add ecx, -0x77
    rcx = t166;

    // 0x141ae4d15: shl rcx, 0x30
    rcx = t167;

    // 0x141ae4d23: and r13, rax
    r13 = t168;

    // 0x141ae4d26: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6263;

    // 0x141ae4d2a: sub r13, rdx
    r13 = t169;

    // 0x141ae4d2d: add r13, rcx
    r13 = t170;

    // 0x141ae4d30: sub r13, rbx
    r13 = v7494;

    // 0x141ae4d33: imul r13, qword ptr [rbp - 8]
    r13 = t171;

    // 0x141ae4d38: add r13, rdx
    r13 = t172;

    // 0x141ae4d3b: add r13, rbx
    r13 = v7514;

    // 0x141ae4d42: mov r13, qword ptr [rbp - 0x80]
    r13 = v3036;

    // 0x141ae4d46: mov rax, qword ptr [rbp - 0x20]
    rax = v3049;

    // 0x141ae4d4a: sub r13, rax
    r13 = t173;

    // 0x141ae4d4d: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4707;

    // 0x141ae4d65: lea r10, [rcx + rax]
    r10 = v7543;

    // 0x141ae4d69: mov r12, qword ptr [rbp - 0x90]
    r12 = v3088;

    // 0x141ae4d88: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7595;

    // 0x141ae4d90: add rdx, rcx
    rdx = v7603;

    // 0x141ae4d93: sub r13, rdx
    r13 = t174;

    // 0x141ae4d96: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6241;

    // 0x141ae4d9a: mov r9, qword ptr [rbp - 0x40]
    r9 = v5544;

    // 0x141ae4d9e: or rcx, r9
    rcx = v7631;

    // 0x141ae4da1: imul r13, rcx
    r13 = v7623;

    // 0x141ae4da5: mov rax, qword ptr [rbp - 0x78]
    rax = v3103;

    // 0x141ae4da9: mov rcx, rax
    rcx = v7646;

    // 0x141ae4dd9: add r11, rdx
    r11 = v7659;

    // 0x141ae4e0a: mov rcx, r11
    rcx = v7678;

    // 0x141ae4e1a: mov rsi, r11
    rsi = v7678;

    // 0x141ae4e50: mov rdi, r11
    rdi = v7678;

    // 0x141ae4eb1: sub rdx, r13
    rdx = t175;

    // 0x141ae4eb4: imul rdx, qword ptr [rbp - 8]
    rdx = t176;

    // 0x141ae4eb9: add rdx, r10
    rdx = t177;

    // 0x141ae4ebc: add rdx, r13
    rdx = t178;

    // 0x141ae4ec3: mov rax, qword ptr [rbp - 0x20]
    rax = v3049;

    // 0x141ae4ecd: mov rcx, rax
    rcx = v8070;

    // 0x141ae4edd: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2794;

    // 0x141ae4ee9: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2822;

    // 0x141ae4ef0: or rdx, rcx
    rdx = v8096;

    // 0x141ae4ef3: or rdx, qword ptr [rbp - 0x30]
    rdx = v5918;

    // 0x141ae4ef7: or rdx, qword ptr [rbp - 0x18]
    rdx = t179;

    // 0x141ae4efb: or rdx, qword ptr [rbp - 0x28]
    rdx = t180;

    // 0x141ae4eff: or rdx, r9
    rdx = v8126;

    // 0x141ae4f02: imul rdx, rax
    rdx = t181;

    // 0x141ae4f06: mov rax, qword ptr [rbp - 0x10]
    rax = v7572;

    // 0x141ae4f17: add rax, rdx
    rax = t182;

    // 0x141ae4f1e: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3183;

    // 0x141ae4f28: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3116;

    // 0x141ae4f2f: or eax, r13d
    rax = t183;

    // 0x141ae4f32: lea esi, [r11 + r13]
    rsi = t184;

    // 0x141ae4f36: mov edi, esi
    rdi = t184;

    // 0x141ae4f46: and edi, r8d
    rdi = t185;

    // 0x141ae4f4c: mov rcx, r11
    rcx = v8175;

    // 0x141ae4f58: mov rdx, r13
    rdx = v8179;

    // 0x141ae4f5b: shr rdx, 0x15
    rdx = t186;

    // 0x141ae4f5f: lea r9d, [rcx + rdx]
    r9 = t187;

    // 0x141ae4f63: or ecx, edx
    rcx = t188;

    // 0x141ae4f6a: seta r8b
    r8 = t189;

    // 0x141ae4f72: seta al
    rax = t190;

    // 0x141ae4f75: add r9d, r8d
    r9 = t191;

    // 0x141ae4f78: mov edi, r9d
    rdi = t191;

    // 0x141ae4f7b: sub r9d, ecx
    r9 = t192;

    // 0x141ae4f7e: sub r9d, eax
    r9 = t193;

    // 0x141ae4f81: mov r14d, eax
    r14 = t194;

    // 0x141ae4f84: mov r10d, r9d
    r10 = t193;

    // 0x141ae4f87: shl r9, 0x15
    r9 = t195;

    // 0x141ae4f8b: or rsi, r9
    rsi = v8334;

    // 0x141ae4f93: and edi, eax
    rdi = t196;

    // 0x141ae4f95: and r10d, eax
    r10 = t197;

    // 0x141ae4f98: shr r13, 0x2a
    r13 = t198;

    // 0x141ae4faa: lea eax, [r11 + r13]
    rax = t199;

    // 0x141ae4fae: or r11d, r13d
    r11 = t200;

    // 0x141ae4fb6: seta r15b
    r15 = t201;

    // 0x141ae4fba: mov r9d, r8d
    r9 = t202;

    // 0x141ae4fc4: add edx, r8d
    rdx = t203;

    // 0x141ae4fd0: sete r8b
    r8 = t204;

    // 0x141ae4fd4: mov ebx, r8d
    rbx = t205;

    // 0x141ae4fd7: and ebx, r9d
    rbx = t206;

    // 0x141ae4fda: or ebx, r15d
    rbx = t207;

    // 0x141ae4fe3: seta r12b
    r12 = t208;

    // 0x141ae4feb: add ecx, r14d
    rcx = t209;

    // 0x141ae4fee: neg ecx
    rcx = t210;

    // 0x141ae4ff9: sete r10b
    r10 = t211;

    // 0x141ae5007: and rsi, rcx
    rsi = t212;

    // 0x141ae500a: mov r9d, r10d
    r9 = t213;

    // 0x141ae500d: and r9d, r14d
    r9 = t214;

    // 0x141ae5010: or r9d, r12d
    r9 = t215;

    // 0x141ae5013: add eax, ebx
    rax = t216;

    // 0x141ae5015: mov edi, eax
    rdi = t216;

    // 0x141ae5017: sub eax, r11d
    rax = t217;

    // 0x141ae501a: sub eax, r9d
    rax = t218;

    // 0x141ae501d: mov r14d, eax
    r14 = t218;

    // 0x141ae5020: shl rax, 0x2a
    rax = t219;

    // 0x141ae5024: or rsi, rax
    rsi = t220;

    // 0x141ae5027: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3116;

    // 0x141ae502e: shr rcx, 0x3f
    rcx = t221;

    // 0x141ae5032: mov rax, qword ptr [rbp - 0xa0]
    rax = v3183;

    // 0x141ae503d: mov edx, ecx
    rdx = t222;

    // 0x141ae503f: xor dl, al
    rdx = t223;

    // 0x141ae5041: or cl, al
    rcx = v8611;

    // 0x141ae5043: xor cl, dl
    rcx = t224;

    // 0x141ae504a: and edi, eax
    rdi = t225;

    // 0x141ae504c: and r14d, eax
    r14 = t226;

    // 0x141ae5052: seta dl
    rdx = t227;

    // 0x141ae5055: and r8b, byte ptr [rbp - 0x88]
    r8 = t228;

    // 0x141ae505c: or r15b, r8b
    r15 = t229;

    // 0x141ae505f: add ebx, r13d
    rbx = t230;

    // 0x141ae5068: sete bl
    rbx = t231;

    // 0x141ae506b: and bl, r15b
    rbx = t232;

    // 0x141ae506e: or bl, dl
    rbx = t233;

    // 0x141ae5070: xor bl, cl
    rbx = t234;

    // 0x141ae5075: seta al
    rax = t235;

    // 0x141ae5078: and r10b, byte ptr [rbp - 0x48]
    r10 = t236;

    // 0x141ae507c: or r12b, r10b
    r12 = t237;

    // 0x141ae507f: add r9d, r11d
    r9 = t238;

    // 0x141ae5082: neg r9d
    r9 = t239;

    // 0x141ae508c: sete cl
    rcx = t240;

    // 0x141ae508f: and cl, r12b
    rcx = t241;

    // 0x141ae5092: or cl, al
    rcx = t242;

    // 0x141ae5094: xor cl, bl
    rcx = t243;

    // 0x141ae5096: movzx eax, cl
    rax = t244;

    // 0x141ae5099: shl rax, 0x3f
    rax = t245;

    // 0x141ae509d: btr rsi, 0x3f
    rsi = t246;

    // 0x141ae50a2: or rsi, rax
    rsi = t247;

    // 0x141ae50a5: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3090;

    // 0x141ae50ac: sub rdi, rsi
    rdi = t248;

    // 0x141ae50af: mov rax, rdi
    rax = v8827;

    // 0x141ae50b2: mov r14, qword ptr [rbp - 0x98]
    r14 = v4707;

    // 0x141ae50bd: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3142;

    // 0x141ae50c4: sub rcx, rsi
    rcx = t249;

    // 0x141ae50c7: lea rdx, [rax + rsi]
    rdx = v8818;

    // 0x141ae50cb: sub rcx, rax
    rcx = v8845;

    // 0x141ae50ce: sub rdi, rax
    rdi = v8827;

    // 0x141ae50d1: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8855;

    // 0x141ae50d6: add rdx, rcx
    rdx = t250;

    // 0x141ae50d9: sub rdi, rcx
    rdi = t251;

    // 0x141ae50dc: mov rax, qword ptr [rbp - 0x28]
    rax = v6241;

    // 0x141ae50e0: mov r8, qword ptr [rbp - 8]
    r8 = v7052;

    // 0x141ae50e4: or rax, r8
    rax = t252;

    // 0x141ae50e7: or rax, qword ptr [rbp - 0x40]
    rax = v8895;

    // 0x141ae50eb: imul rdi, rax
    rdi = t253;

    // 0x141ae50ef: add rdi, rdx
    rdi = t254;

    // 0x141ae50f2: mov r11, rdi
    r11 = v8913;

    // 0x141ae5103: mov r9, qword ptr [rbp - 0x78]
    r9 = v3103;

    // 0x141ae5107: mov rdx, r9
    rdx = v8932;

    // 0x141ae5137: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3832;

    // 0x141ae5151: or rdx, r8
    rdx = v8893;

    // 0x141ae5154: imul rdx, rax
    rdx = t255;

    // 0x141ae5165: add rax, rdx
    rax = t256;

    // 0x141ae5168: mov rdi, r9
    rdi = v8932;

    // 0x141ae516b: mov rdx, r9
    rdx = v8932;

    // 0x141ae5196: mov r8, rdi
    r8 = v9045;

    // 0x141ae5199: mov r15, rdi
    r15 = v9045;

    // 0x141ae51d3: or rcx, r9
    rcx = v9192;

    // 0x141ae51e2: mov r9, r15
    r9 = v9126;

    // 0x141ae51fa: mov r15, qword ptr [rbp - 0x108]
    r15 = v4165;

    // 0x141ae5201: mov r12, qword ptr [rbp - 0x100]
    r12 = v4343;

    // 0x141ae5215: mov r13, qword ptr [rbp - 0x128]
    r13 = v2673;

    // 0x141ae521c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6128;

    // 0x141ae5224: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7522;

    // 0x141ae522c: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8041;

    // 0x141ae5234: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8156;

    // 0x141ae524a: seta al
    rax = t257;

    // 0x141ae5266: or rax, rcx
    rax = v9410;

    // 0x141ae5269: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3168;

    // 0x141ae5270: sub r12, qword ptr [rbp - 0x60]
    r12 = t258;

    // 0x141ae529b: mov rsi, r14
    rsi = v8837;

    // 0x141ae529e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4939;

    // 0x141ae52a2: or rsi, rbx
    rsi = v9463;

    // 0x141ae52a9: mov r9, qword ptr [rbp - 0x28]
    r9 = v6241;

    // 0x141ae52b0: or rsi, qword ptr [rbp - 0x18]
    rsi = t259;

    // 0x141ae52b4: mov r14, qword ptr [rbp - 0x40]
    r14 = v5544;

    // 0x141ae52b8: or rsi, r14
    rsi = v9488;

    // 0x141ae52bb: mov r8, qword ptr [rbp - 0x130]
    r8 = v3155;

    // 0x141ae52c2: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3116;

    // 0x141ae52c9: sub r8, r10
    r8 = t260;

    // 0x141ae52cc: imul r8, rsi
    r8 = t261;

    // 0x141ae52d0: add r8, r10
    r8 = t262;

    // 0x141ae52d3: mov r11, r8
    r11 = v9520;

    // 0x141ae52d6: mov r8, r10
    r8 = v9506;

    // 0x141ae52d9: sub r8, rax
    r8 = v9530;

    // 0x141ae52dc: imul r8, rsi
    r8 = t263;

    // 0x141ae52e0: add r8, rax
    r8 = v9540;

    // 0x141ae530c: mov r8, rax
    r8 = v9582;

    // 0x141ae530f: mov r10, qword ptr [rbp - 0x138]
    r10 = v3129;

    // 0x141ae5316: sub r8, r10
    r8 = t264;

    // 0x141ae5319: mov r15, qword ptr [rbp - 8]
    r15 = v7052;

    // 0x141ae531d: imul r8, r15
    r8 = t265;

    // 0x141ae5321: add r8, r10
    r8 = t266;

    // 0x141ae532b: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3142;

    // 0x141ae5332: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3103;

    // 0x141ae5336: sub r8, rdi
    r8 = v9627;

    // 0x141ae5339: imul r8, rsi
    r8 = t267;

    // 0x141ae533d: add r8, rdi
    r8 = v9639;

    // 0x141ae534e: mov r11, qword ptr [rbp - 0x60]
    r11 = v5946;

    // 0x141ae5352: lea rsi, [r12 + r11]
    rsi = v9673;

    // 0x141ae5356: mov r8, r10
    r8 = v9592;

    // 0x141ae5359: sub r8, rsi
    r8 = t268;

    // 0x141ae535c: imul r8, rbx
    r8 = v9679;

    // 0x141ae5360: add rsi, r8
    rsi = t269;

    // 0x141ae5363: add r8, r12
    r8 = v9687;

    // 0x141ae5366: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v9426;

    // 0x141ae536d: sub rdi, r8
    rdi = t270;

    // 0x141ae5370: imul rdi, r9
    rdi = v9709;

    // 0x141ae5374: sub rax, r8
    rax = t271;

    // 0x141ae5377: sub rax, r11
    rax = t272;

    // 0x141ae537a: add rsi, rdi
    rsi = t273;

    // 0x141ae537d: mov r9, rdi
    r9 = v9717;

    // 0x141ae5380: add rdi, r8
    rdi = t274;

    // 0x141ae5383: sub rax, r9
    rax = t275;

    // 0x141ae5386: neg rdi
    rdi = t276;

    // 0x141ae538d: add rsi, rdi
    rsi = v9737;

    // 0x141ae5390: sub rax, rdi
    rax = v9755;

    // 0x141ae5393: imul rax, r15
    rax = t277;

    // 0x141ae5397: add rax, rsi
    rax = t278;

    // 0x141ae53ab: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5122;

    // 0x141ae53bc: mov rdi, rsi
    rdi = v9826;

    // 0x141ae53cc: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5484;

    // 0x141ae53d3: imul rax, r8
    rax = v9818;

    // 0x141ae53eb: add rax, rdx
    rax = v9871;

    // 0x141ae53ee: imul rax, rbx
    rax = v9873;

    // 0x141ae5407: sub rdx, rsi
    rdx = v9885;

    // 0x141ae5417: imul rdi, r8
    rdi = v9917;

    // 0x141ae542f: sub rdx, r8
    rdx = v9929;

    // 0x141ae543f: imul r9, qword ptr [rbp - 0x30]
    r9 = v9961;

    // 0x141ae5454: imul r10, qword ptr [rbp - 0x18]
    r10 = t279;

    // 0x141ae5459: add rcx, qword ptr [rbp - 0xd8]
    rcx = v2792;

    // 0x141ae5463: add rcx, rsi
    rcx = v10003;

    // 0x141ae5469: add rcx, r8
    rcx = v10019;

    // 0x141ae546f: add rcx, r10
    rcx = t280;

    // 0x141ae547c: add rax, rcx
    rax = t281;

    // 0x141ae547f: add rax, qword ptr [rbp - 0x68]
    rax = t282;

    // 0x141ae5483: mov r12, r13
    r12 = v9307;

    // 0x141ae548d: pop rbp
    rbp = v2057;

    // 0x140484e58: mov rsp, r12
    rsp = v10069;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9322;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9335;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9348;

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
    r9 = v8921;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9037;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9544;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9608;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9643;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9528;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9795;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002569f: mov rsi, rdx
    rsi = v10153;

    // 0x1400256a2: mov rax, rcx
    rax = v10097;

    // 0x1400256a5: movabs rdx, 0x93ac86566e213664
    rdx = 0x93ac86566e213664;

    // 0x1400256af: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1400256b9: mov r10, rcx
    r10 = v10097;

    // 0x1400256bc: imul r10, r9
    r10 = t283;

    // 0x1400256c0: mov rbx, r10
    rbx = v10241;

    // 0x1400256c3: shr rbx, 0x20
    rbx = t284;

    // 0x1400256c7: mov rcx, r10
    rcx = v10241;

    // 0x1400256ca: shr rcx, 0x3c
    rcx = t285;

    // 0x1400256ce: shr rbx, cl
    rbx = t286;

    // 0x1400256d1: xor rbx, r10
    rbx = t287;

    // 0x1400256d4: imul rbx, r9
    rbx = t288;

    // 0x1400256d8: xor rbx, rax
    rbx = t289;

    // 0x1400256de: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400256f1: imul rcx, rbx
    rcx = t290;

    // 0x1400256ff: xor rdi, rax
    rdi = t291;

    // 0x140025702: xor rdi, rcx
    rdi = t292;

    // 0x140025705: imul rbx, rdx
    rbx = t293;

    // 0x140025710: sub rax, rbx
    rax = t294;

    // 0x140025713: mov rcx, rdi
    rcx = v10316;

    // 0x140025716: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t295;
    *(uint8_t*)0x7fff001fee4e = t296;
    *(uint8_t*)0x7fff001fee4d = t297;
    *(uint8_t*)0x7fff001fee4c = t298;
    *(uint8_t*)0x7fff001fee4b = t299;
    *(uint8_t*)0x7fff001fee4a = t300;
    *(uint8_t*)0x7fff001fee49 = t301;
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
    *(uint8_t*)0x7fff001fee77 = t302;
    *(uint8_t*)0x7fff001fee76 = t303;
    *(uint8_t*)0x7fff001fee75 = t304;
    *(uint8_t*)0x7fff001fee74 = t305;
    *(uint8_t*)0x7fff001fee73 = t306;
    *(uint8_t*)0x7fff001fee72 = t307;
    *(uint8_t*)0x7fff001fee71 = t308;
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
    *(uint8_t*)0x7fff001fee97 = t309;
    *(uint8_t*)0x7fff001fee96 = t310;
    *(uint8_t*)0x7fff001fee95 = t311;
    *(uint8_t*)0x7fff001fee94 = t312;
    *(uint8_t*)0x7fff001fee93 = t313;
    *(uint8_t*)0x7fff001fee92 = t314;
    *(uint8_t*)0x7fff001fee91 = t315;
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
    *(uint8_t*)0x7fff001feecf = t316;
    *(uint8_t*)0x7fff001feece = t317;
    *(uint8_t*)0x7fff001feecd = t318;
    *(uint8_t*)0x7fff001feecc = t319;
    *(uint8_t*)0x7fff001feecb = t320;
    *(uint8_t*)0x7fff001feeca = t321;
    *(uint8_t*)0x7fff001feec9 = t322;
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
    *(uint8_t*)0x7fff001fee27 = t323;
    *(uint8_t*)0x7fff001fee26 = t324;
    *(uint8_t*)0x7fff001fee25 = t325;
    *(uint8_t*)0x7fff001fee24 = t326;
    *(uint8_t*)0x7fff001fee23 = t327;
    *(uint8_t*)0x7fff001fee22 = t328;
    *(uint8_t*)0x7fff001fee21 = t329;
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
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t337;
    *(uint8_t*)0x7fff001fef3e = t338;
    *(uint8_t*)0x7fff001fef3d = t339;
    *(uint8_t*)0x7fff001fef3c = t340;
    *(uint8_t*)0x7fff001fef3b = t341;
    *(uint8_t*)0x7fff001fef3a = t342;
    *(uint8_t*)0x7fff001fef39 = t343;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t344;
    *(uint8_t*)0x7fff001fef46 = t345;
    *(uint8_t*)0x7fff001fef45 = t346;
    *(uint8_t*)0x7fff001fef44 = t347;
    *(uint8_t*)0x7fff001fef43 = t348;
    *(uint8_t*)0x7fff001fef42 = t349;
    *(uint8_t*)0x7fff001fef41 = t350;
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
    *(uint8_t*)0x7fff001fef67 = t351;
    *(uint8_t*)0x7fff001fef66 = t352;
    *(uint8_t*)0x7fff001fef65 = t353;
    *(uint8_t*)0x7fff001fef64 = t354;
    *(uint8_t*)0x7fff001fef63 = t355;
    *(uint8_t*)0x7fff001fef62 = t356;
    *(uint8_t*)0x7fff001fef61 = t357;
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
    *(uint8_t*)0x7fff001fef97 = t358;
    *(uint8_t*)0x7fff001fef96 = t359;
    *(uint8_t*)0x7fff001fef95 = t360;
    *(uint8_t*)0x7fff001fef94 = t361;
    *(uint8_t*)0x7fff001fef93 = t362;
    *(uint8_t*)0x7fff001fef92 = t363;
    *(uint8_t*)0x7fff001fef91 = t364;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t365;
    *(uint8_t*)0x7fff001fef9e = t366;
    *(uint8_t*)0x7fff001fef9d = t367;
    *(uint8_t*)0x7fff001fef9c = t368;
    *(uint8_t*)0x7fff001fef9b = t369;
    *(uint8_t*)0x7fff001fef9a = t370;
    *(uint8_t*)0x7fff001fef99 = t371;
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
    *(uint8_t*)0x7fff001fefb7 = t372;
    *(uint8_t*)0x7fff001fefb6 = t373;
    *(uint8_t*)0x7fff001fefb5 = t374;
    *(uint8_t*)0x7fff001fefb4 = t375;
    *(uint8_t*)0x7fff001fefb3 = t376;
    *(uint8_t*)0x7fff001fefb2 = t377;
    *(uint8_t*)0x7fff001fefb1 = t378;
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

    // 0x14042a1f6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f9a6b2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f9a6c3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ae3eab: push rbp
    *(uint8_t*)0x7fff001fee37 = t351;
    *(uint8_t*)0x7fff001fee36 = t352;
    *(uint8_t*)0x7fff001fee35 = t353;
    *(uint8_t*)0x7fff001fee34 = t354;
    *(uint8_t*)0x7fff001fee33 = t355;
    *(uint8_t*)0x7fff001fee32 = t356;
    *(uint8_t*)0x7fff001fee31 = t357;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ae3edf: cmp r9, rax
    *(bytes<0>*)<sym> = 0x790863a6e7b10bef;

    // 0x141ae3ee6: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2822;

    // 0x141ae3ef9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x790863a6e7b10bf0;

    // 0x141ae3f03: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2852;

    // 0x141ae3f14: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2871;

    // 0x141ae3f2f: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v2792;

    // 0x141ae3f52: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x64c04718eff661e;

    // 0x141ae3f5c: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2965;

    // 0x141ae3f64: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x63;
    *(uint8_t*)0x7fff001fed56 = 0x75;
    *(uint8_t*)0x7fff001fed55 = 0xdb;
    *(uint8_t*)0x7fff001fed54 = 0x53;
    *(uint8_t*)0x7fff001fed53 = 0xa5;
    *(uint8_t*)0x7fff001fed52 = 0x22;
    *(uint8_t*)0x7fff001fed51 = 0x66;
    *(uint64_t*)0x7fff001fed50 = v2980;

    // 0x141ae3f77: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x214eae66206b9694;

    // 0x141ae3f7f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t379;
    *(uint8_t*)0x7fff001fee26 = t380;
    *(uint8_t*)0x7fff001fee25 = t381;
    *(uint8_t*)0x7fff001fee24 = t382;
    *(uint8_t*)0x7fff001fee23 = t383;
    *(uint8_t*)0x7fff001fee22 = t384;
    *(uint8_t*)0x7fff001fee21 = t385;
    *(uint64_t*)0x7fff001fee20 = v3010;

    // 0x141ae3f87: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3023;

    // 0x141ae3f90: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t386;
    *(uint8_t*)0x7fff001fedb6 = t387;
    *(uint8_t*)0x7fff001fedb5 = t388;
    *(uint8_t*)0x7fff001fedb4 = t389;
    *(uint8_t*)0x7fff001fedb3 = t390;
    *(uint8_t*)0x7fff001fedb2 = t391;
    *(uint8_t*)0x7fff001fedb1 = t392;
    *(uint64_t*)0x7fff001fedb0 = v3036;

    // 0x141ae3f99: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v3049;

    // 0x141ae3fa2: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t393;
    *(uint8_t*)0x7fff001fee0e = t394;
    *(uint8_t*)0x7fff001fee0d = t395;
    *(uint8_t*)0x7fff001fee0c = t396;
    *(uint8_t*)0x7fff001fee0b = t397;
    *(uint8_t*)0x7fff001fee0a = t398;
    *(uint8_t*)0x7fff001fee09 = t399;
    *(uint64_t*)0x7fff001fee08 = v3062;

    // 0x141ae3fae: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
    *(uint64_t*)0x7fff001fedd8 = v3075;

    // 0x141ae3fc2: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t407;
    *(uint8_t*)0x7fff001fed16 = t408;
    *(uint8_t*)0x7fff001fed15 = t409;
    *(uint8_t*)0x7fff001fed14 = t410;
    *(uint8_t*)0x7fff001fed13 = t411;
    *(uint8_t*)0x7fff001fed12 = t412;
    *(uint8_t*)0x7fff001fed11 = t413;
    *(uint64_t*)0x7fff001fed10 = v3090;

    // 0x141ae3fd1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3103;

    // 0x141ae3fdd: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t414;
    *(uint8_t*)0x7fff001fed8e = t415;
    *(uint8_t*)0x7fff001fed8d = t416;
    *(uint8_t*)0x7fff001fed8c = t417;
    *(uint8_t*)0x7fff001fed8b = t418;
    *(uint8_t*)0x7fff001fed8a = t419;
    *(uint8_t*)0x7fff001fed89 = t420;
    *(uint64_t*)0x7fff001fed88 = v3116;

    // 0x141ae3fec: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t421;
    *(uint8_t*)0x7fff001fecfe = t422;
    *(uint8_t*)0x7fff001fecfd = t423;
    *(uint8_t*)0x7fff001fecfc = t424;
    *(uint8_t*)0x7fff001fecfb = t425;
    *(uint8_t*)0x7fff001fecfa = t426;
    *(uint8_t*)0x7fff001fecf9 = t427;
    *(uint64_t*)0x7fff001fecf8 = v3129;

    // 0x141ae3ffb: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t428;
    *(uint8_t*)0x7fff001fed66 = t429;
    *(uint8_t*)0x7fff001fed65 = t430;
    *(uint8_t*)0x7fff001fed64 = t431;
    *(uint8_t*)0x7fff001fed63 = t432;
    *(uint8_t*)0x7fff001fed62 = t433;
    *(uint8_t*)0x7fff001fed61 = t434;
    *(uint64_t*)0x7fff001fed60 = v3142;

    // 0x141ae400a: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t435;
    *(uint8_t*)0x7fff001fed06 = t436;
    *(uint8_t*)0x7fff001fed05 = t437;
    *(uint8_t*)0x7fff001fed04 = t438;
    *(uint8_t*)0x7fff001fed03 = t439;
    *(uint8_t*)0x7fff001fed02 = t440;
    *(uint8_t*)0x7fff001fed01 = t441;
    *(uint64_t*)0x7fff001fed00 = v3155;

    // 0x141ae4019: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t442;
    *(uint8_t*)0x7fff001fed86 = t443;
    *(uint8_t*)0x7fff001fed85 = t444;
    *(uint8_t*)0x7fff001fed84 = t445;
    *(uint8_t*)0x7fff001fed83 = t446;
    *(uint8_t*)0x7fff001fed82 = t447;
    *(uint8_t*)0x7fff001fed81 = t448;
    *(uint64_t*)0x7fff001fed80 = v3168;

    // 0x141ae402e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3183;

    // 0x141ae4041: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x214eae66206b9693;

    // 0x141ae404a: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x141ae40c9: mov word ptr [rdi + rcx], si
    *(uint8_t*)0x7fff001fece9 = 0xa4;
    *(uint8_t*)0x7fff001fece8 = 0xb0;
    *(uint16_t*)0x7fff001fece8 = 0xa4b0;

    // 0x141ae412e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3442;

    // 0x141ae4132: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3088;

    // 0x141ae4173: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141ae41e5: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3412;

    // 0x141ae420e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3641;

    // 0x141ae422d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x37;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xdd;
    *(uint8_t*)0x7fff001fed1c = 0x4e;
    *(uint8_t*)0x7fff001fed1b = 0xbe;
    *(uint8_t*)0x7fff001fed1a = 0x92;
    *(uint8_t*)0x7fff001fed19 = 0x7d;
    *(uint64_t*)0x7fff001fed18 = v3754;

    // 0x141ae4271: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x5d;
    *(uint8_t*)0x7fff001fed26 = 0x15;
    *(uint8_t*)0x7fff001fed25 = 0x4e;
    *(uint8_t*)0x7fff001fed24 = 0x40;
    *(uint8_t*)0x7fff001fed23 = 0x47;
    *(uint8_t*)0x7fff001fed22 = 0x66;
    *(uint8_t*)0x7fff001fed21 = 0x68;
    *(uint64_t*)0x7fff001fed20 = v3832;

    // 0x141ae4297: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3854;

    // 0x141ae42d3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3968;

    // 0x141ae437d: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xd7;
    *(uint8_t*)0x7fff001fed2e = 0x7c;
    *(uint8_t*)0x7fff001fed2d = 0x74;
    *(uint8_t*)0x7fff001fed2c = 0xbc;
    *(uint8_t*)0x7fff001fed2b = 0x7d;
    *(uint8_t*)0x7fff001fed2a = 0xd;
    *(uint8_t*)0x7fff001fed29 = 0x25;
    *(uint64_t*)0x7fff001fed28 = v4165;

    // 0x141ae43e9: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xe3;
    *(uint8_t*)0x7fff001fede6 = 0x5f;
    *(uint8_t*)0x7fff001fede5 = 0x37;
    *(uint8_t*)0x7fff001fede4 = 0xa1;
    *(uint8_t*)0x7fff001fede3 = 0xe2;
    *(uint8_t*)0x7fff001fede2 = 0xad;
    *(uint8_t*)0x7fff001fede1 = 0x3e;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x141ae441a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x2;
    *(uint8_t*)0x7fff001fed31 = 0x56;
    *(uint64_t*)0x7fff001fed30 = v4343;

    // 0x141ae454a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6ce20e4285f8ab8;

    // 0x141ae455a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4707;

    // 0x141ae4627: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4939;

    // 0x141ae4675: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x54b28b8f747dcfc6;

    // 0x141ae46ab: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5093;

    // 0x141ae46b9: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0xd0;
    *(uint8_t*)0x7fff001fed3e = 0xb7;
    *(uint8_t*)0x7fff001fed3d = 0xef;
    *(uint8_t*)0x7fff001fed3c = 0x1e;
    *(uint8_t*)0x7fff001fed3b = 0x39;
    *(uint8_t*)0x7fff001fed3a = 0x7f;
    *(uint8_t*)0x7fff001fed39 = 0xc9;
    *(uint64_t*)0x7fff001fed38 = v5122;

    // 0x141ae4747: mov dword ptr [rbp - 0xbc], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x141ae47c8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x7c;
    *(uint8_t*)0x7fff001fed46 = 0xc0;
    *(uint8_t*)0x7fff001fed45 = 0x75;
    *(uint8_t*)0x7fff001fed44 = 0x5c;
    *(uint8_t*)0x7fff001fed43 = 0x6f;
    *(uint8_t*)0x7fff001fed42 = 0xe6;
    *(uint8_t*)0x7fff001fed41 = 0x1b;
    *(uint64_t*)0x7fff001fed40 = v5440;

    // 0x141ae47e2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5484;

    // 0x141ae480c: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5544;

    // 0x141ae4950: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5918;

    // 0x141ae496d: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0xa4;
    *(uint64_t*)0x7fff001fedd0 = v5946;

    // 0x141ae4979: and ecx, r10d
    *(bytes<0>*)<sym> = t449;

    // 0x141ae497f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t450;
    *(uint8_t*)0x7fff001fee1e = t451;
    *(uint8_t*)0x7fff001fee1d = t452;
    *(uint8_t*)0x7fff001fee1c = t453;
    *(uint8_t*)0x7fff001fee1b = t454;
    *(uint8_t*)0x7fff001fee1a = t455;
    *(uint8_t*)0x7fff001fee19 = t456;
    *(uint64_t*)0x7fff001fee18 = v5964;

    // 0x141ae49ec: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t457;
    *(uint8_t*)0x7fff001fedce = t458;
    *(uint8_t*)0x7fff001fedcd = t459;
    *(uint8_t*)0x7fff001fedcc = t460;
    *(uint8_t*)0x7fff001fedcb = t461;
    *(uint8_t*)0x7fff001fedca = t462;
    *(uint8_t*)0x7fff001fedc9 = t463;
    *(uint64_t*)0x7fff001fedc8 = v6128;

    // 0x141ae4a3d: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6241;

    // 0x141ae4a48: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t464;
    *(uint8_t*)0x7fff001fee26 = t465;
    *(uint8_t*)0x7fff001fee25 = t466;
    *(uint8_t*)0x7fff001fee24 = t467;
    *(uint8_t*)0x7fff001fee23 = t468;
    *(uint8_t*)0x7fff001fee22 = t469;
    *(uint8_t*)0x7fff001fee21 = t470;
    *(uint64_t*)0x7fff001fee20 = v6263;

    // 0x141ae4a50: mov ecx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x141ae4a55: and ecx, eax
    *(bytes<0>*)<sym> = t472;

    // 0x141ae4a57: add ecx, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x141ae4a59: lea esi, [rdx + r13]
    *(bytes<0>*)<sym> = t474;

    // 0x141ae4a65: sub esi, ecx
    *(bytes<0>*)<sym> = t475;

    // 0x141ae4a78: and edi, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x141ae4a85: and eax, r10d
    *(bytes<0>*)<sym> = t477;

    // 0x141ae4a88: and ebx, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x141ae4a99: lea esi, [r8 + r11]
    *(bytes<0>*)<sym> = t479;

    // 0x141ae4aa3: cmp ecx, eax
    *(bytes<0>*)<sym> = t480;

    // 0x141ae4aac: cmp ebx, eax
    *(bytes<0>*)<sym> = t481;

    // 0x141ae4ab5: add esi, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x141ae4abb: sub esi, edi
    *(bytes<0>*)<sym> = t483;

    // 0x141ae4abd: sub esi, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x141ae4ad7: and esi, eax
    *(bytes<0>*)<sym> = t485;

    // 0x141ae4ad9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t486;
    *(uint8_t*)0x7fff001fed4e = t487;
    *(uint8_t*)0x7fff001fed4d = t488;
    *(uint8_t*)0x7fff001fed4c = t489;
    *(uint8_t*)0x7fff001fed4b = t490;
    *(uint8_t*)0x7fff001fed4a = t491;
    *(uint8_t*)0x7fff001fed49 = t492;
    *(uint64_t*)0x7fff001fed48 = v6507;

    // 0x141ae4ae5: and r12d, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x141ae4ae8: and ecx, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x141ae4af1: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t495;
    *(uint8_t*)0x7fff001fee2e = t496;
    *(uint8_t*)0x7fff001fee2d = t497;
    *(uint8_t*)0x7fff001fee2c = t498;
    *(uint8_t*)0x7fff001fee2b = t499;
    *(uint8_t*)0x7fff001fee2a = t500;
    *(uint8_t*)0x7fff001fee29 = t501;
    *(uint64_t*)0x7fff001fee28 = v6545;

    // 0x141ae4afc: add eax, r9d
    *(bytes<0>*)<sym> = t502;

    // 0x141ae4b05: cmp r11d, r12d
    *(bytes<0>*)<sym> = t503;

    // 0x141ae4b0c: mov ebx, r15d
    *(bytes<0>*)<sym> = t504;

    // 0x141ae4b0f: mov dword ptr [rbp - 0xb4], r15d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = t505;
    *(uint32_t*)0x7fff001fed7c = t504;

    // 0x141ae4b16: add r8d, r15d
    *(bytes<0>*)<sym> = t506;

    // 0x141ae4b1c: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t507;

    // 0x141ae4b27: mov r13d, r15d
    *(bytes<0>*)<sym> = t508;

    // 0x141ae4b2a: and r13d, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x141ae4b2d: or r13d, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x141ae4b33: cmp ecx, r12d
    *(bytes<0>*)<sym> = t511;

    // 0x141ae4b3a: mov dword ptr [rbp - 0xb8], r14d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = t512;
    *(uint32_t*)0x7fff001fed78 = t513;

    // 0x141ae4b41: add edi, r14d
    *(bytes<0>*)<sym> = t514;

    // 0x141ae4b44: neg edi
    *(bytes<0>*)<sym> = t515;

    // 0x141ae4b48: test edi, 0x1fffff
    *(bytes<0>*)<sym> = t516;

    // 0x141ae4b51: mov r11d, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x141ae4b54: and r11d, r14d
    *(bytes<0>*)<sym> = t518;

    // 0x141ae4b57: or r11d, r8d
    *(bytes<0>*)<sym> = t519;

    // 0x141ae4b5a: add eax, r13d
    *(bytes<0>*)<sym> = t520;

    // 0x141ae4b60: sub eax, esi
    *(bytes<0>*)<sym> = t521;

    // 0x141ae4b62: sub eax, r11d
    *(bytes<0>*)<sym> = t522;

    // 0x141ae4b7c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t523;
    *(uint8_t*)0x7fff001fedee = t524;
    *(uint8_t*)0x7fff001feded = t525;
    *(uint8_t*)0x7fff001fedec = t526;
    *(uint8_t*)0x7fff001fedeb = t527;
    *(uint8_t*)0x7fff001fedea = t528;
    *(uint8_t*)0x7fff001fede9 = t529;
    *(uint64_t*)0x7fff001fede8 = v6783;

    // 0x141ae4b96: xor eax, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x141ae4bac: and r12d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x141ae4baf: and r14d, eax
    *(bytes<0>*)<sym> = t532;

    // 0x141ae4bb2: cmp r9d, r12d
    *(bytes<0>*)<sym> = t533;

    // 0x141ae4bc2: add r13d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t534;

    // 0x141ae4bc6: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = t535;

    // 0x141ae4bd8: cmp r14d, r12d
    *(bytes<0>*)<sym> = t536;

    // 0x141ae4be7: add r11d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t537;

    // 0x141ae4bee: neg r11d
    *(bytes<0>*)<sym> = t538;

    // 0x141ae4bf1: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t539;

    // 0x141ae4c02: movzx eax, cl
    *(bytes<0>*)<sym> = t540;
    *(bytes<0>*)<sym> = t541;

    // 0x141ae4c26: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t542;
    *(uint8_t*)0x7fff001fee2e = t543;
    *(uint8_t*)0x7fff001fee2d = t544;
    *(uint8_t*)0x7fff001fee2c = t545;
    *(uint8_t*)0x7fff001fee2b = t546;
    *(uint8_t*)0x7fff001fee2a = t547;
    *(uint8_t*)0x7fff001fee29 = t548;
    *(uint64_t*)0x7fff001fee28 = v7052;

    // 0x141ae4c2a: mov eax, edi
    *(bytes<0>*)<sym> = t549;

    // 0x141ae4c2c: and eax, 0x7812a4
    *(bytes<0>*)<sym> = t550;

    // 0x141ae4c31: add eax, eax
    *(bytes<0>*)<sym> = t551;

    // 0x141ae4c33: lea r9d, [rdi - 0x7ed5c]
    *(bytes<0>*)<sym> = t552;

    // 0x141ae4c3f: and r9d, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x141ae4c42: neg eax
    *(bytes<0>*)<sym> = t554;

    // 0x141ae4c44: lea r13d, [rdi + rax]
    *(bytes<0>*)<sym> = t555;

    // 0x141ae4c48: add r13d, 0xfff812a4
    *(bytes<0>*)<sym> = t556;

    // 0x141ae4c4f: and r13d, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x141ae4c63: and ecx, 0xff91aaff
    *(bytes<0>*)<sym> = t558;

    // 0x141ae4c6c: cmp r9d, 0xf812a4
    *(bytes<0>*)<sym> = t559;

    // 0x141ae4c79: cmp r13d, r9d
    *(bytes<0>*)<sym> = t560;

    // 0x141ae4c7f: add esi, r8d
    *(bytes<0>*)<sym> = t561;

    // 0x141ae4c88: lea eax, [rsi + r14]
    *(bytes<0>*)<sym> = t562;

    // 0x141ae4c8f: sub eax, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x141ae4c91: sub eax, edx
    *(bytes<0>*)<sym> = t564;

    // 0x141ae4ca2: and r9d, eax
    *(bytes<0>*)<sym> = t565;

    // 0x141ae4ca5: and r11d, eax
    *(bytes<0>*)<sym> = t566;

    // 0x141ae4cb3: and r12d, 0x1ff12
    *(bytes<0>*)<sym> = t567;

    // 0x141ae4cd0: cmp r9d, r14d
    *(bytes<0>*)<sym> = t568;

    // 0x141ae4cda: test esi, 0xffffff
    *(bytes<0>*)<sym> = t569;

    // 0x141ae4ce4: and r14d, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x141ae4ce7: or r14d, r15d
    *(bytes<0>*)<sym> = t571;

    // 0x141ae4cea: add ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x141ae4cec: neg ecx
    *(bytes<0>*)<sym> = t573;

    // 0x141ae4cf0: test ecx, 0xffffff
    *(bytes<0>*)<sym> = t574;

    // 0x141ae4cfa: and esi, edx
    *(bytes<0>*)<sym> = t575;

    // 0x141ae4cfe: cmp r11d, r9d
    *(bytes<0>*)<sym> = t576;

    // 0x141ae4d04: or ecx, esi
    *(bytes<0>*)<sym> = t577;

    // 0x141ae4d06: or ecx, r12d
    *(bytes<0>*)<sym> = t578;

    // 0x141ae4d09: add r14d, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x141ae4d0c: imul ecx, eax
    *(bytes<0>*)<sym> = t580;

    // 0x141ae4d0f: add ecx, r14d
    *(bytes<0>*)<sym> = t581;

    // 0x141ae4d12: add ecx, -0x77
    *(bytes<0>*)<sym> = t582;

    // 0x141ae4d3e: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = t583;
    *(uint8_t*)0x7fff001fedde = t584;
    *(uint8_t*)0x7fff001feddd = t585;
    *(uint8_t*)0x7fff001feddc = t586;
    *(uint8_t*)0x7fff001feddb = t587;
    *(uint8_t*)0x7fff001fedda = t588;
    *(uint8_t*)0x7fff001fedd9 = t589;
    *(uint64_t*)0x7fff001fedd8 = v7522;

    // 0x141ae4d74: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7572;

    // 0x141ae4e29: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae4e2f: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0xa7568d;

    // 0x141ae4e65: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae4e73: test esi, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae4e8b: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xa84ba7;

    // 0x141ae4ebf: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t590;
    *(uint8_t*)0x7fff001fedb6 = t591;
    *(uint8_t*)0x7fff001fedb5 = t592;
    *(uint8_t*)0x7fff001fedb4 = t593;
    *(uint8_t*)0x7fff001fedb3 = t594;
    *(uint8_t*)0x7fff001fedb2 = t595;
    *(uint8_t*)0x7fff001fedb1 = t596;
    *(uint64_t*)0x7fff001fedb0 = v8041;

    // 0x141ae4f1a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t597;
    *(uint8_t*)0x7fff001fee26 = t598;
    *(uint8_t*)0x7fff001fee25 = t599;
    *(uint8_t*)0x7fff001fee24 = t600;
    *(uint8_t*)0x7fff001fee23 = t601;
    *(uint8_t*)0x7fff001fee22 = t602;
    *(uint8_t*)0x7fff001fee21 = t603;
    *(uint64_t*)0x7fff001fee20 = v8156;

    // 0x141ae4f2f: or eax, r13d
    *(bytes<0>*)<sym> = t604;

    // 0x141ae4f32: lea esi, [r11 + r13]
    *(bytes<0>*)<sym> = t604;

    // 0x141ae4f46: and edi, r8d
    *(bytes<0>*)<sym> = t605;

    // 0x141ae4f5f: lea r9d, [rcx + rdx]
    *(bytes<0>*)<sym> = t606;

    // 0x141ae4f63: or ecx, edx
    *(bytes<0>*)<sym> = t606;

    // 0x141ae4f68: cmp eax, edi
    *(bytes<0>*)<sym> = t607;

    // 0x141ae4f70: cmp esi, edi
    *(bytes<0>*)<sym> = t607;

    // 0x141ae4f75: add r9d, r8d
    *(bytes<0>*)<sym> = t608;

    // 0x141ae4f7b: sub r9d, ecx
    *(bytes<0>*)<sym> = t609;

    // 0x141ae4f7e: sub r9d, eax
    *(bytes<0>*)<sym> = t610;

    // 0x141ae4f81: mov r14d, eax
    *(bytes<0>*)<sym> = t611;

    // 0x141ae4f93: and edi, eax
    *(bytes<0>*)<sym> = t612;

    // 0x141ae4f95: and r10d, eax
    *(bytes<0>*)<sym> = t613;

    // 0x141ae4fa6: mov dword ptr [rbp - 0x20], r9d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141ae4faa: lea eax, [r11 + r13]
    *(bytes<0>*)<sym> = t614;

    // 0x141ae4fae: or r11d, r13d
    *(bytes<0>*)<sym> = t614;

    // 0x141ae4fb4: cmp ebx, edi
    *(bytes<0>*)<sym> = t615;

    // 0x141ae4fba: mov r9d, r8d
    *(bytes<0>*)<sym> = t616;

    // 0x141ae4fbd: mov dword ptr [rbp - 0x88], r8d
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = t616;

    // 0x141ae4fc4: add edx, r8d
    *(bytes<0>*)<sym> = t617;

    // 0x141ae4fca: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t618;

    // 0x141ae4fd4: mov ebx, r8d
    *(bytes<0>*)<sym> = t619;

    // 0x141ae4fd7: and ebx, r9d
    *(bytes<0>*)<sym> = t620;

    // 0x141ae4fda: or ebx, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x141ae4fe0: cmp r10d, edi
    *(bytes<0>*)<sym> = t622;

    // 0x141ae4fe7: mov dword ptr [rbp - 0x48], r14d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = v8329;

    // 0x141ae4feb: add ecx, r14d
    *(bytes<0>*)<sym> = t623;

    // 0x141ae4fee: neg ecx
    *(bytes<0>*)<sym> = t624;

    // 0x141ae4ff3: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t625;

    // 0x141ae500a: mov r9d, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x141ae500d: and r9d, r14d
    *(bytes<0>*)<sym> = t627;

    // 0x141ae5010: or r9d, r12d
    *(bytes<0>*)<sym> = t628;

    // 0x141ae5013: add eax, ebx
    *(bytes<0>*)<sym> = t629;

    // 0x141ae5017: sub eax, r11d
    *(bytes<0>*)<sym> = t630;

    // 0x141ae501a: sub eax, r9d
    *(bytes<0>*)<sym> = t631;

    // 0x141ae503d: mov edx, ecx
    *(bytes<0>*)<sym> = t632;

    // 0x141ae504a: and edi, eax
    *(bytes<0>*)<sym> = t633;

    // 0x141ae504c: and r14d, eax
    *(bytes<0>*)<sym> = t634;

    // 0x141ae504f: cmp dword ptr [rbp - 0x20], edi
    *(bytes<0>*)<sym> = t635;

    // 0x141ae505f: add ebx, r13d
    *(bytes<0>*)<sym> = t636;

    // 0x141ae5062: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = t637;

    // 0x141ae5072: cmp r14d, edi
    *(bytes<0>*)<sym> = t638;

    // 0x141ae507f: add r9d, r11d
    *(bytes<0>*)<sym> = t639;

    // 0x141ae5082: neg r9d
    *(bytes<0>*)<sym> = t640;

    // 0x141ae5085: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t641;

    // 0x141ae5096: movzx eax, cl
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x141ae511c: cmp qword ptr [rbp - 0xf0], 0
    *(bytes<0>*)<sym> = v5440;

    // 0x141ae51ad: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xffe00800;

    // 0x141ae51b5: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xffe00800;

    // 0x141ae51e9: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141ae5208: mov qword ptr [r10 + r15], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x56;
    *(uint64_t*)0x7fff001ff008 = v9272;

    // 0x141ae5212: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141ae5220: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t644;
    *(uint8_t*)0x7fff001fee46 = t645;
    *(uint8_t*)0x7fff001fee45 = t646;
    *(uint8_t*)0x7fff001fee44 = t647;
    *(uint8_t*)0x7fff001fee43 = t648;
    *(uint8_t*)0x7fff001fee42 = t649;
    *(uint8_t*)0x7fff001fee41 = t650;
    *(uint64_t*)0x7fff001fee40 = v9309;

    // 0x141ae5228: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t651;
    *(uint8_t*)0x7fff001fee4e = t652;
    *(uint8_t*)0x7fff001fee4d = t653;
    *(uint8_t*)0x7fff001fee4c = t654;
    *(uint8_t*)0x7fff001fee4b = t655;
    *(uint8_t*)0x7fff001fee4a = t656;
    *(uint8_t*)0x7fff001fee49 = t657;
    *(uint64_t*)0x7fff001fee48 = v9322;

    // 0x141ae5230: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t658;
    *(uint8_t*)0x7fff001fee76 = t659;
    *(uint8_t*)0x7fff001fee75 = t660;
    *(uint8_t*)0x7fff001fee74 = t661;
    *(uint8_t*)0x7fff001fee73 = t662;
    *(uint8_t*)0x7fff001fee72 = t663;
    *(uint8_t*)0x7fff001fee71 = t664;
    *(uint64_t*)0x7fff001fee70 = v9335;

    // 0x141ae5238: mov qword ptr [r13 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t665;
    *(uint8_t*)0x7fff001fee8e = t666;
    *(uint8_t*)0x7fff001fee8d = t667;
    *(uint8_t*)0x7fff001fee8c = t668;
    *(uint8_t*)0x7fff001fee8b = t669;
    *(uint8_t*)0x7fff001fee8a = t670;
    *(uint8_t*)0x7fff001fee89 = t671;
    *(uint64_t*)0x7fff001fee88 = v9348;

    // 0x141ae523c: mov qword ptr [r13 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t672;
    *(uint8_t*)0x7fff001fef2e = t673;
    *(uint8_t*)0x7fff001fef2d = t674;
    *(uint8_t*)0x7fff001fef2c = t675;
    *(uint8_t*)0x7fff001fef2b = t676;
    *(uint8_t*)0x7fff001fef2a = t677;
    *(uint8_t*)0x7fff001fef29 = t678;
    *(uint64_t*)0x7fff001fef28 = v8921;

    // 0x141ae5243: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t679;
    *(uint8_t*)0x7fff001fef36 = t680;
    *(uint8_t*)0x7fff001fef35 = t681;
    *(uint8_t*)0x7fff001fef34 = t682;
    *(uint8_t*)0x7fff001fef33 = t683;
    *(uint8_t*)0x7fff001fef32 = t684;
    *(uint8_t*)0x7fff001fef31 = t685;
    *(uint64_t*)0x7fff001fef30 = v9037;

    // 0x141ae5274: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = t686;
    *(uint8_t*)0x7fff001fed86 = t687;
    *(uint8_t*)0x7fff001fed85 = t688;
    *(uint8_t*)0x7fff001fed84 = t689;
    *(uint8_t*)0x7fff001fed83 = t690;
    *(uint8_t*)0x7fff001fed82 = t691;
    *(uint8_t*)0x7fff001fed81 = t692;
    *(uint64_t*)0x7fff001fed80 = v9426;

    // 0x141ae52e3: mov qword ptr [r13 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t693;
    *(uint8_t*)0x7fff001fef3e = t694;
    *(uint8_t*)0x7fff001fef3d = t695;
    *(uint8_t*)0x7fff001fef3c = t696;
    *(uint8_t*)0x7fff001fef3b = t697;
    *(uint8_t*)0x7fff001fef3a = t698;
    *(uint8_t*)0x7fff001fef39 = t699;
    *(uint64_t*)0x7fff001fef38 = v9544;

    // 0x141ae5324: mov qword ptr [r13 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t700;
    *(uint8_t*)0x7fff001fef46 = t701;
    *(uint8_t*)0x7fff001fef45 = t702;
    *(uint8_t*)0x7fff001fef44 = t703;
    *(uint8_t*)0x7fff001fef43 = t704;
    *(uint8_t*)0x7fff001fef42 = t705;
    *(uint8_t*)0x7fff001fef41 = t706;
    *(uint64_t*)0x7fff001fef40 = v9608;

    // 0x141ae5340: mov qword ptr [r13 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t707;
    *(uint8_t*)0x7fff001fef66 = t708;
    *(uint8_t*)0x7fff001fef65 = t709;
    *(uint8_t*)0x7fff001fef64 = t710;
    *(uint8_t*)0x7fff001fef63 = t711;
    *(uint8_t*)0x7fff001fef62 = t712;
    *(uint8_t*)0x7fff001fef61 = t713;
    *(uint64_t*)0x7fff001fef60 = v9643;

    // 0x141ae5347: mov qword ptr [r13 + 0x158], r11
    *(uint8_t*)0x7fff001fef9f = t714;
    *(uint8_t*)0x7fff001fef9e = t715;
    *(uint8_t*)0x7fff001fef9d = t716;
    *(uint8_t*)0x7fff001fef9c = t717;
    *(uint8_t*)0x7fff001fef9b = t718;
    *(uint8_t*)0x7fff001fef9a = t719;
    *(uint8_t*)0x7fff001fef99 = t720;
    *(uint64_t*)0x7fff001fef98 = v9528;

    // 0x141ae539a: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t721;
    *(uint8_t*)0x7fff001fefb6 = t722;
    *(uint8_t*)0x7fff001fefb5 = t723;
    *(uint8_t*)0x7fff001fefb4 = t724;
    *(uint8_t*)0x7fff001fefb3 = t725;
    *(uint8_t*)0x7fff001fefb2 = t726;
    *(uint8_t*)0x7fff001fefb1 = t727;
    *(uint64_t*)0x7fff001fefb0 = v9795;

    // 0x141ae53da: mov qword ptr [r13 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v9852;

    // 0x140484e5b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x140484e60;

    // 0x140484e68: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x140484e6c;

    // 0x140025696: push r14
    *(uint8_t*)0x7fff001feff7 = t728;
    *(uint8_t*)0x7fff001feff6 = t729;
    *(uint8_t*)0x7fff001feff5 = t730;
    *(uint8_t*)0x7fff001feff4 = t731;
    *(uint8_t*)0x7fff001feff3 = t732;
    *(uint8_t*)0x7fff001feff2 = t733;
    *(uint8_t*)0x7fff001feff1 = t734;
    *(uint64_t*)0x7fff001feff0 = v10109;

    // 0x140025698: push rsi
    *(uint8_t*)0x7fff001fefef = t735;
    *(uint8_t*)0x7fff001fefee = t736;
    *(uint8_t*)0x7fff001fefed = t737;
    *(uint8_t*)0x7fff001fefec = t738;
    *(uint8_t*)0x7fff001fefeb = t739;
    *(uint8_t*)0x7fff001fefea = t740;
    *(uint8_t*)0x7fff001fefe9 = t741;
    *(uint64_t*)0x7fff001fefe8 = v10117;

    // 0x140025699: push rdi
    *(uint8_t*)0x7fff001fefe7 = t742;
    *(uint8_t*)0x7fff001fefe6 = t743;
    *(uint8_t*)0x7fff001fefe5 = t744;
    *(uint8_t*)0x7fff001fefe4 = t745;
    *(uint8_t*)0x7fff001fefe3 = t746;
    *(uint8_t*)0x7fff001fefe2 = t747;
    *(uint8_t*)0x7fff001fefe1 = t748;
    *(uint64_t*)0x7fff001fefe0 = v10149;

    // 0x14002569a: push rbx
    *(uint8_t*)0x7fff001fefdf = t749;
    *(uint8_t*)0x7fff001fefde = t750;
    *(uint8_t*)0x7fff001fefdd = t751;
    *(uint8_t*)0x7fff001fefdc = t752;
    *(uint8_t*)0x7fff001fefdb = t753;
    *(uint8_t*)0x7fff001fefda = t754;
    *(uint8_t*)0x7fff001fefd9 = t755;
    *(uint64_t*)0x7fff001fefd8 = v10147;

    // 0x1400256db: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff097 = t756;
    *(uint8_t*)0x7fff001ff096 = t757;
    *(uint8_t*)0x7fff001ff095 = t758;
    *(uint8_t*)0x7fff001ff094 = t759;
    *(uint8_t*)0x7fff001ff093 = t760;
    *(uint8_t*)0x7fff001ff092 = t761;
    *(uint8_t*)0x7fff001ff091 = t762;
    *(uint64_t*)0x7fff001ff090 = v10103;

    // 0x140025716: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x57;
    *(uint64_t*)0x7fff001fefa8 = 0x140025718;

    // 0x801ab45c9e3cbe40: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t763;
    *(uint8_t*)0x801ab45c9e3cbe40 = t763;

    // 0x801ab45c9e3cbe42: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t764;
    *(uint8_t*)0x801ab45c9e3cbe40 = t764;

    // 0x801ab45c9e3cbe44: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t765;
    *(uint8_t*)0x801ab45c9e3cbe40 = t765;

    // 0x801ab45c9e3cbe46: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t766;
    *(uint8_t*)0x801ab45c9e3cbe40 = t766;

    // 0x801ab45c9e3cbe48: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t767;
    *(uint8_t*)0x801ab45c9e3cbe40 = t767;

    // 0x801ab45c9e3cbe4a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t768;
    *(uint8_t*)0x801ab45c9e3cbe40 = t768;

    // 0x801ab45c9e3cbe4c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t769;
    *(uint8_t*)0x801ab45c9e3cbe40 = t769;

    // 0x801ab45c9e3cbe4e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t770;
    *(uint8_t*)0x801ab45c9e3cbe40 = t770;

    // 0x801ab45c9e3cbe50: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t771;
    *(uint8_t*)0x801ab45c9e3cbe40 = t771;

    // 0x801ab45c9e3cbe52: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t772;
    *(uint8_t*)0x801ab45c9e3cbe40 = t772;

    // 0x801ab45c9e3cbe54: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t773;
    *(uint8_t*)0x801ab45c9e3cbe40 = t773;

    // 0x801ab45c9e3cbe56: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t774;
    *(uint8_t*)0x801ab45c9e3cbe40 = t774;

    // 0x801ab45c9e3cbe58: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t775;
    *(uint8_t*)0x801ab45c9e3cbe40 = t775;

    // 0x801ab45c9e3cbe5a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t776;
    *(uint8_t*)0x801ab45c9e3cbe40 = t776;

    // 0x801ab45c9e3cbe5c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t777;
    *(uint8_t*)0x801ab45c9e3cbe40 = t777;

    // 0x801ab45c9e3cbe5e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t778;
    *(uint8_t*)0x801ab45c9e3cbe40 = t778;

    // 0x801ab45c9e3cbe60: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t779;
    *(uint8_t*)0x801ab45c9e3cbe40 = t779;

    // 0x801ab45c9e3cbe62: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t780;
    *(uint8_t*)0x801ab45c9e3cbe40 = t780;

    // 0x801ab45c9e3cbe64: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t781;
    *(uint8_t*)0x801ab45c9e3cbe40 = t781;

    // 0x801ab45c9e3cbe66: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t782;
    *(uint8_t*)0x801ab45c9e3cbe40 = t782;

    // 0x801ab45c9e3cbe68: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t783;
    *(uint8_t*)0x801ab45c9e3cbe40 = t783;

    // 0x801ab45c9e3cbe6a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t784;
    *(uint8_t*)0x801ab45c9e3cbe40 = t784;

    // 0x801ab45c9e3cbe6c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t785;
    *(uint8_t*)0x801ab45c9e3cbe40 = t785;

    // 0x801ab45c9e3cbe6e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t786;
    *(uint8_t*)0x801ab45c9e3cbe40 = t786;

    // 0x801ab45c9e3cbe70: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t787;
    *(uint8_t*)0x801ab45c9e3cbe40 = t787;

    // 0x801ab45c9e3cbe72: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t788;
    *(uint8_t*)0x801ab45c9e3cbe40 = t788;

    // 0x801ab45c9e3cbe74: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t789;
    *(uint8_t*)0x801ab45c9e3cbe40 = t789;

    // 0x801ab45c9e3cbe76: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t790;
    *(uint8_t*)0x801ab45c9e3cbe40 = t790;

    // 0x801ab45c9e3cbe78: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t791;
    *(uint8_t*)0x801ab45c9e3cbe40 = t791;

    // 0x801ab45c9e3cbe7a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t792;
    *(uint8_t*)0x801ab45c9e3cbe40 = t792;

    // 0x801ab45c9e3cbe7c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t793;
    *(uint8_t*)0x801ab45c9e3cbe40 = t793;

    // 0x801ab45c9e3cbe7e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t794;
    *(uint8_t*)0x801ab45c9e3cbe40 = t794;

    // 0x801ab45c9e3cbe80: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t795;
    *(uint8_t*)0x801ab45c9e3cbe40 = t795;

    // 0x801ab45c9e3cbe82: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t796;
    *(uint8_t*)0x801ab45c9e3cbe40 = t796;

    // 0x801ab45c9e3cbe84: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t797;
    *(uint8_t*)0x801ab45c9e3cbe40 = t797;

    // 0x801ab45c9e3cbe86: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t798;
    *(uint8_t*)0x801ab45c9e3cbe40 = t798;

    // 0x801ab45c9e3cbe88: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t799;
    *(uint8_t*)0x801ab45c9e3cbe40 = t799;

    // 0x801ab45c9e3cbe8a: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t800;
    *(uint8_t*)0x801ab45c9e3cbe40 = t800;

    // 0x801ab45c9e3cbe8c: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t801;
    *(uint8_t*)0x801ab45c9e3cbe40 = t801;

    // 0x801ab45c9e3cbe8e: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t802;
    *(uint8_t*)0x801ab45c9e3cbe40 = t802;

    // 0x801ab45c9e3cbe90: add byte ptr [rax], al
    *(uint8_t*)0x801ab45c9e3cbe40 = t803;
    *(uint8_t*)0x801ab45c9e3cbe40 = t803;
```
