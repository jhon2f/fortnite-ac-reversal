# Devirtualized pseudocode — chain bdll_1803cd2d7

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803cd2d7` |
| seed | `0x6635f1423d8a0d12` |
| insns_emulated | `4000` |
| expected_insns | `1938` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1806d2f23` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3613 |
| raw mem_writes | 2997 |
| stmts after lifting | 6608 |
| constant-only writes before fold | 4297 |
| constant-only writes after fold  | 4297 |
| byte-stores coalesced | 305 |
| stmts killed by DCE | 3577 |
| CSE duplicate RHS avoided | 23 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fec50
   rip = 0x1806d2f26
```

## CSE common sub-expressions

```
    t1 = (v4255 - v4257)
    t2 = (v4259 - v4164)
    t3 = (v4275 + v4267)
    t4 = (v4164 + v4257)
    t5 = (v4307 + v4311)
    t6 = (v4311 - v3257)
    t7 = (v4371 - v4327)
    t8 = (v4379 - v4367)
    t9 = (v4395 + v4387)
   t10 = concat(extract<63:8>(v6313), 0x0)
   t11 = concat(extract<63:8>(v6354), 0x0)
   t12 = (v6360 * v6358)
   t13 = (v6366 * v6358)
   t14 = (v6368 + v6352)
   t15 = (v6428 + v6362)
   t16 = (v6637 - v6641)
   t17 = (v6651 + v6643)
   t18 = (v6635 - v6641)
   t19 = (v6682 + v6663)
   t20 = (v6710 + v6702)
   t21 = (v6720 * v6641)
   t22 = (v11678 - v11558)
   t23 = (v11743 + v11688)
   t24 = (v11757 - v10727)
   t25 = (v11778 + v10727)
   t26 = (v11980 + v11972)
   t27 = (v12076 - v12001)
   t28 = (v12176 - v12141)
   t29 = (v12192 - v12186)
   t30 = (v12121 - v12149)
   t31 = (v12256 - v12186)
   t32 = (v12541 - v12295)
   t33 = (v12608 - v12606)
   t34 = (v12630 + v12606)
   t35 = (v12295 + v12141)
   t36 = (v17335 - v17215)
   t37 = (v17337 - v17331)
   t38 = (v17414 - v16384)
   t39 = (v17435 + v16384)
   t40 = (v17637 + v17629)
   t41 = (v17733 - v17658)
   t42 = (v17849 - v17843)
   t43 = (v17778 - v17806)
   t44 = (v17869 - v17829)
   t45 = -(v17843)
   t46 = (v17921 - v17865)
   t47 = (v17865 + v17843)
   t48 = (v18198 - v17952)
   t49 = (v18200 - v18208)
   t50 = (v18265 - v18263)
   t51 = (v18267 - v17829)
   t52 = (v18287 + v18263)
   t53 = (v18295 + v17829)
   t54 = (v18321 + v18329)
   t55 = (v18354 + v18208)
   t56 = zext<?>(v19107)
   t57 = zext<?>(v19110)
   t58 = concat(extract<63:8>(v19111), extract<7:0>(v19110))
   t59 = zext<?>(v19148)
   t60 = zext<?>(v19151)
   t61 = zext<?>(v19185)
   t62 = concat(extract<63:8>(v19186), extract<7:0>(v19135))
   t63 = zext<?>(v19198)
   t64 = concat(extract<63:8>(v19199), (extract<7:0>(v19135) & 0x7))
   t65 = concat(0x0, (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v19152), (extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)))
   t67 = zext<?>(v19235)
   t68 = concat(extract<63:8>(v19236), (extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)))
   t69 = zext<?>(v19254)
   t70 = concat(extract<63:8>(v19255), ((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) & 0x7))
   t71 = concat(extract<63:8>(v19186), (extract<7:0>(v19135) + 0x1))
   t72 = concat(extract<63:8>(v19186), ((extract<7:0>(v19135) + 0x1) & 0x7))
   t73 = zext<?>(v19286)
   t74 = concat(extract<63:8>(v19287), ((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) + zext<?>(v19280)))
   t75 = concat(extract<63:8>(v19287), (((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) + zext<?>(v19280)) & 0x7))
   t76 = concat(0x0, ((v19309 == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)))
   t78 = concat(extract<63:8>(v19152), (((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v19152), ((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))))
   t80 = concat(extract<63:8>(v19152), (((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)))
   t81 = zext<?>(v19409)
   t82 = concat(extract<63:8>(v19410), ((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)))
   t83 = concat(extract<63:8>(v19236), ((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) << 0x3))
   t84 = concat(extract<63:8>(v19236), (((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v19135) & 0x7)))
   t85 = concat(extract<63:8>(v19152), ((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) << 0x6))
   t86 = concat(extract<63:8>(v19236), ((((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v19135) & 0x7)) & 0x3f))
   t87 = concat(extract<63:8>(v19236), (((((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v19135) & 0x7)) & 0x3f) | ((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) << 0x6)))
   t88 = zext<?>(v19456)
   t89 = (v19461 ^ v19459)
   t90 = (v19463 * v19459)
   t91 = (v19474 >> 0x3c)
   t92 = (v19483 >> 0x20)
   t93 = (v19485 >> (zext<64>(extract<7:0>(v19476)) & 0x3f))
   t94 = (v19492 ^ v19470)
   t95 = (v19499 * v19459)
   t96 = (v19512 ^ v19510)
   t97 = (v19514 * v19510)
   t98 = (v19525 >> 0x3c)
   t99 = (v19534 >> 0x20)
  t100 = (v19536 >> (zext<64>(extract<7:0>(v19527)) & 0x3f))
  t101 = (v19543 ^ v19521)
  t102 = (v19550 * v19510)
  t103 = (v19557 ^ v19506)
  t104 = (v19568 ^ v19561)
  t105 = (v19579 ^ v19577)
  t106 = (v19581 * v19577)
  t107 = (v19592 >> 0x3c)
  t108 = (v19601 >> 0x20)
  t109 = (v19603 >> (zext<64>(extract<7:0>(v19594)) & 0x3f))
  t110 = (v19610 ^ v19588)
  t111 = (v19617 * v19577)
  t112 = (v19624 ^ v19506)
  t113 = (v19635 ^ v19628)
  t114 = (v19457 ^ v19644)
  t115 = (v19646 * v19644)
  t116 = (v19657 >> 0x3c)
  t117 = (v19666 >> 0x20)
  t118 = (v19668 >> (zext<64>(extract<7:0>(v19659)) & 0x3f))
  t119 = (v19637 | v19570)
  t120 = (v19675 ^ v19653)
  t121 = (v19689 * v19644)
  t122 = (v19696 ^ v19506)
  t123 = (v19707 ^ v19700)
  t124 = concat(extract<63:8>(v19410), (((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2))
  t125 = concat(extract<63:8>(v19410), ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1))
  t126 = concat(0xe017db, (0xf5 + extract<7:0>(v19750)))
  t127 = concat(0xe017db, ((0xf5 + extract<7:0>(v19750)) + 0xc))
  t128 = zext<?>(v19768)
  t129 = concat(extract<63:8>(v19769), (((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7))
  t130 = concat(0x0, (((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7))
  t131 = zext<?>(v19785)
  t132 = concat(extract<63:8>(v19786), ((((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1)))
  t133 = concat(extract<63:8>(v19786), (((((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1)) & (((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7)))
  t134 = concat(extract<63:8>(v19786), ((((((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1)) & (((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7)) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1)))
  t135 = (v19709 | v19682)
  t136 = concat(extract<63:8>(v19410), ((v19814 == 0) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v19786), ~(((((((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1)) & (((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7)) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1))))
  t138 = concat(extract<63:8>(v19410), (((v19814 == 0) ? 0x1 : 0x0) & ~(((((((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1)) & (((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7)) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1)))))
  t139 = concat(extract<63:8>(v19769), ((((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7) ^ (((v19814 == 0) ? 0x1 : 0x0) & ~(((((((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1)) & (((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7)) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1))))))
  t140 = concat(extract<63:8>(v19769), (((((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7) ^ (((v19814 == 0) ? 0x1 : 0x0) & ~(((((((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1)) & (((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7)) ^ ((((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) + zext<?>(v19403)) & 0x2) >> 0x1))))) & (((0xf5 + extract<7:0>(v19750)) + 0xc) >> 0x7)))
  t141 = zext<?>(v19868)
  t142 = (v19099 * v19869)
  t143 = (v19885 - v19871)
  t144 = (v19871 + v19059)
  t145 = (v19943 * v19869)
  t146 = (v19955 - v19951)
  t147 = (v19951 + v19059)
  t148 = (v19998 * v19869)
  t149 = (v20010 - v20006)
  t150 = (v20006 + v19059)
  t151 = (v20103 & 0xffffffffffffff00)
  t152 = zext<?>(v20113)
  t153 = (v20114 | v20105)
  t154 = (v20066 * v19869)
  t155 = (v20138 - v20134)
  t156 = (v20134 + v20028)
  t157 = (v20095 * v19869)
  t158 = (v20415 - v20409)
  t159 = (v20409 + v20425)
  t160 = (v20452 * v20116)
  t161 = (v20181 * v20396)
  t162 = (v20413 - v20488)
  t163 = (v20488 + v20425)
  t164 = (v20516 * v20396)
  t165 = (v20492 - v20518)
  t166 = (v20518 + v20502)
  t167 = (v20257 * v20396)
  t168 = concat(extract<63:8>(v20427), 0x0)
  t169 = -(v20553)
  t170 = (v20553 + v20846)
  t171 = (v20860 >> 0x22)
  t172 = (0x10 + v20858)
  t173 = (v20869 & v20871)
  t174 = zext<?>(v20888)
  t175 = (v20889 << 0x22)
  t176 = (v20873 - v20846)
  t177 = (v20904 + v20897)
  t178 = (v20912 - v20553)
  t179 = (v20969 * v19869)
  t180 = -(v21044)
  t181 = (v21044 + v20846)
  t182 = (v21816 - v21044)
  t183 = (v21865 * v21917)
  t184 = (v21923 + v21919)
  t185 = -(v21919)
  t186 = (v21909 - v21919)
  t187 = (v21988 + v21980)
  t188 = (v22004 ^ v22000)
  t189 = (v22006 * v22000)
  t190 = (v22017 >> 0x3c)
  t191 = (v22026 >> 0x20)
  t192 = (v22028 >> (zext<64>(extract<7:0>(v22019)) & 0x3f))
  t193 = (v22035 ^ v22013)
  t194 = (v22051 ^ v22049)
  t195 = (v22053 * v22049)
  t196 = (v22064 >> 0x3c)
  t197 = (v22073 >> 0x20)
  t198 = (v22075 >> (zext<64>(extract<7:0>(v22066)) & 0x3f))
  t199 = (v22042 * v22000)
  t200 = (v22082 ^ v22060)
  t201 = (v22093 * v22049)
  t202 = (v22138 * v22136)
  t203 = (v22089 ^ v22100)
  t204 = concat(0x0, ((v22170 == 1) ? 0x1 : 0x0))
  t205 = (v22180 ^ v22178)
  t206 = (v22182 * v22178)
  t207 = (v22193 >> 0x3c)
  t208 = (v22202 >> 0x20)
  t209 = (v22204 >> (zext<64>(extract<7:0>(v22195)) & 0x3f))
  t210 = (v22211 ^ v22189)
  t211 = (v22218 * v22178)
  t212 = (v22225 ^ v22100)
  t213 = concat(0x0, ((v22251 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v22255)
  t215 = (v22267 ^ v22265)
  t216 = (v22269 * v22265)
  t217 = (v22280 >> 0x3c)
  t218 = (v22289 >> 0x20)
  t219 = (v22291 >> (zext<64>(extract<7:0>(v22282)) & 0x3f))
  t220 = (v22298 ^ v22276)
  t221 = (v22305 * v22265)
  t222 = concat(extract<63:8>(v22316), (((v22251 == 1) ? 0x1 : 0x0) & ((v22170 == 1) ? 0x1 : 0x0)))
  t223 = (v22312 ^ v22100)
  t224 = concat(0x0, ((v22347 == 1) ? 0x1 : 0x0))
  t225 = zext<?>(v22351)
  t226 = (v22363 ^ v22361)
  t227 = (v22365 * v22361)
  t228 = (v22376 >> 0x3c)
  t229 = (v22385 >> 0x20)
  t230 = (v22387 >> (zext<64>(extract<7:0>(v22378)) & 0x3f))
  t231 = (v22394 ^ v22372)
  t232 = (v22401 * v22361)
  t233 = (v22408 ^ v22100)
  t234 = (v22459 + v22412)
  t235 = zext<?>(v22488)
  t236 = zext<?>(v22491)
  t237 = (v22514 * v21917)
  t238 = (v22461 + v22522)
  t239 = (v22526 * v22492)
  t240 = (v22522 - v22534)
  t241 = (v22566 + v22558)
  t242 = (v22480 + v22558)
  t243 = (v22596 + v22588)
  t244 = (v22695 + v22645)
  t245 = (v22558 + v23128)
  t246 = (v23178 + v23170)
  t247 = (v23188 + v18675)
  t248 = (v23190 + v22534)
  t249 = (v23243 + v23235)
  t250 = (v23245 + 0x1e167)
  t251 = concat(extract<63:8>(v23340), ~(v19867))
  t252 = zext<?>(v23345)
  t253 = zext<?>(v23348)
  t254 = (v23367 | v23327)
  t255 = (v23387 * v23369)
  t256 = (v23255 + v23243)
  t257 = -(v23435)
  t258 = -(v23449)
  t259 = -(v23756)
  t260 = (v23860 - v23864)
  t261 = (v23853 - v23880)
  t262 = (v23915 + v23908)
  t263 = (v23888 - v23880)
  t264 = (v23940 + v23933)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2247)
  t322 = extract<55:48>(v2247)
  t323 = extract<47:40>(v2247)
  t324 = extract<39:32>(v2247)
  t325 = extract<31:24>(v2247)
  t326 = extract<23:16>(v2247)
  t327 = extract<15:8>(v2247)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v3182)
  t350 = extract<55:48>(v3182)
  t351 = extract<47:40>(v3182)
  t352 = extract<39:32>(v3182)
  t353 = extract<31:24>(v3182)
  t354 = extract<23:16>(v3182)
  t355 = extract<15:8>(v3182)
  t356 = extract<63:56>(v3244)
  t357 = extract<55:48>(v3244)
  t358 = extract<47:40>(v3244)
  t359 = extract<39:32>(v3244)
  t360 = extract<31:24>(v3244)
  t361 = extract<23:16>(v3244)
  t362 = extract<15:8>(v3244)
  t363 = extract<63:56>(v3259)
  t364 = extract<55:48>(v3259)
  t365 = extract<47:40>(v3259)
  t366 = extract<39:32>(v3259)
  t367 = extract<31:24>(v3259)
  t368 = extract<23:16>(v3259)
  t369 = extract<15:8>(v3259)
  t370 = extract<63:56>(v3272)
  t371 = extract<55:48>(v3272)
  t372 = extract<47:40>(v3272)
  t373 = extract<39:32>(v3272)
  t374 = extract<31:24>(v3272)
  t375 = extract<23:16>(v3272)
  t376 = extract<15:8>(v3272)
  t377 = extract<63:56>(v6454)
  t378 = extract<55:48>(v6454)
  t379 = extract<47:40>(v6454)
  t380 = extract<39:32>(v6454)
  t381 = extract<31:24>(v6454)
  t382 = extract<23:16>(v6454)
  t383 = extract<15:8>(v6454)
  t384 = extract<63:56>(v6432)
  t385 = extract<55:48>(v6432)
  t386 = extract<47:40>(v6432)
  t387 = extract<39:32>(v6432)
  t388 = extract<31:24>(v6432)
  t389 = extract<23:16>(v6432)
  t390 = extract<15:8>(v6432)
  t391 = extract<63:56>(v6569)
  t392 = extract<55:48>(v6569)
  t393 = extract<47:40>(v6569)
  t394 = extract<39:32>(v6569)
  t395 = extract<31:24>(v6569)
  t396 = extract<23:16>(v6569)
  t397 = extract<15:8>(v6569)
  t398 = extract<63:56>(v6792)
  t399 = extract<55:48>(v6792)
  t400 = extract<47:40>(v6792)
  t401 = extract<39:32>(v6792)
  t402 = extract<31:24>(v6792)
  t403 = extract<23:16>(v6792)
  t404 = extract<15:8>(v6792)
  t405 = extract<63:56>(v7323)
  t406 = extract<55:48>(v7323)
  t407 = extract<47:40>(v7323)
  t408 = extract<39:32>(v7323)
  t409 = extract<31:24>(v7323)
  t410 = extract<23:16>(v7323)
  t411 = extract<15:8>(v7323)
  t412 = extract<63:56>(v7363)
  t413 = extract<55:48>(v7363)
  t414 = extract<47:40>(v7363)
  t415 = extract<39:32>(v7363)
  t416 = extract<31:24>(v7363)
  t417 = extract<23:16>(v7363)
  t418 = extract<15:8>(v7363)
  t419 = extract<63:56>(v7389)
  t420 = extract<55:48>(v7389)
  t421 = extract<47:40>(v7389)
  t422 = extract<39:32>(v7389)
  t423 = extract<31:24>(v7389)
  t424 = extract<23:16>(v7389)
  t425 = extract<15:8>(v7389)
  t426 = extract<63:56>(v7402)
  t427 = extract<55:48>(v7402)
  t428 = extract<47:40>(v7402)
  t429 = extract<39:32>(v7402)
  t430 = extract<31:24>(v7402)
  t431 = extract<23:16>(v7402)
  t432 = extract<15:8>(v7402)
  t433 = extract<63:56>(v7417)
  t434 = extract<55:48>(v7417)
  t435 = extract<47:40>(v7417)
  t436 = extract<39:32>(v7417)
  t437 = extract<31:24>(v7417)
  t438 = extract<23:16>(v7417)
  t439 = extract<15:8>(v7417)
  t440 = extract<63:56>(v11755)
  t441 = extract<55:48>(v11755)
  t442 = extract<47:40>(v11755)
  t443 = extract<39:32>(v11755)
  t444 = extract<31:24>(v11755)
  t445 = extract<23:16>(v11755)
  t446 = extract<15:8>(v11755)
  t447 = extract<63:56>(v11982)
  t448 = extract<55:48>(v11982)
  t449 = extract<47:40>(v11982)
  t450 = extract<39:32>(v11982)
  t451 = extract<31:24>(v11982)
  t452 = extract<23:16>(v11982)
  t453 = extract<15:8>(v11982)
  t454 = extract<63:56>(v11817)
  t455 = extract<55:48>(v11817)
  t456 = extract<47:40>(v11817)
  t457 = extract<39:32>(v11817)
  t458 = extract<31:24>(v11817)
  t459 = extract<23:16>(v11817)
  t460 = extract<15:8>(v11817)
  t461 = extract<63:56>(v12001)
  t462 = extract<55:48>(v12001)
  t463 = extract<47:40>(v12001)
  t464 = extract<39:32>(v12001)
  t465 = extract<31:24>(v12001)
  t466 = extract<23:16>(v12001)
  t467 = extract<15:8>(v12001)
  t468 = extract<63:56>(v12676)
  t469 = extract<55:48>(v12676)
  t470 = extract<47:40>(v12676)
  t471 = extract<39:32>(v12676)
  t472 = extract<31:24>(v12676)
  t473 = extract<23:16>(v12676)
  t474 = extract<15:8>(v12676)
  t475 = extract<63:56>(v12713)
  t476 = extract<55:48>(v12713)
  t477 = extract<47:40>(v12713)
  t478 = extract<39:32>(v12713)
  t479 = extract<31:24>(v12713)
  t480 = extract<23:16>(v12713)
  t481 = extract<15:8>(v12713)
  t482 = extract<63:56>(v12980)
  t483 = extract<55:48>(v12980)
  t484 = extract<47:40>(v12980)
  t485 = extract<39:32>(v12980)
  t486 = extract<31:24>(v12980)
  t487 = extract<23:16>(v12980)
  t488 = extract<15:8>(v12980)
  t489 = extract<63:56>(v13020)
  t490 = extract<55:48>(v13020)
  t491 = extract<47:40>(v13020)
  t492 = extract<39:32>(v13020)
  t493 = extract<31:24>(v13020)
  t494 = extract<23:16>(v13020)
  t495 = extract<15:8>(v13020)
  t496 = extract<63:56>(v13046)
  t497 = extract<55:48>(v13046)
  t498 = extract<47:40>(v13046)
  t499 = extract<39:32>(v13046)
  t500 = extract<31:24>(v13046)
  t501 = extract<23:16>(v13046)
  t502 = extract<15:8>(v13046)
  t503 = extract<63:56>(v13059)
  t504 = extract<55:48>(v13059)
  t505 = extract<47:40>(v13059)
  t506 = extract<39:32>(v13059)
  t507 = extract<31:24>(v13059)
  t508 = extract<23:16>(v13059)
  t509 = extract<15:8>(v13059)
  t510 = extract<63:56>(v13074)
  t511 = extract<55:48>(v13074)
  t512 = extract<47:40>(v13074)
  t513 = extract<39:32>(v13074)
  t514 = extract<31:24>(v13074)
  t515 = extract<23:16>(v13074)
  t516 = extract<15:8>(v13074)
  t517 = extract<63:56>(v17412)
  t518 = extract<55:48>(v17412)
  t519 = extract<47:40>(v17412)
  t520 = extract<39:32>(v17412)
  t521 = extract<31:24>(v17412)
  t522 = extract<23:16>(v17412)
  t523 = extract<15:8>(v17412)
  t524 = extract<63:56>(v17639)
  t525 = extract<55:48>(v17639)
  t526 = extract<47:40>(v17639)
  t527 = extract<39:32>(v17639)
  t528 = extract<31:24>(v17639)
  t529 = extract<23:16>(v17639)
  t530 = extract<15:8>(v17639)
  t531 = extract<63:56>(v17474)
  t532 = extract<55:48>(v17474)
  t533 = extract<47:40>(v17474)
  t534 = extract<39:32>(v17474)
  t535 = extract<31:24>(v17474)
  t536 = extract<23:16>(v17474)
  t537 = extract<15:8>(v17474)
  t538 = extract<63:56>(v17658)
  t539 = extract<55:48>(v17658)
  t540 = extract<47:40>(v17658)
  t541 = extract<39:32>(v17658)
  t542 = extract<31:24>(v17658)
  t543 = extract<23:16>(v17658)
  t544 = extract<15:8>(v17658)
  t545 = extract<63:56>(v17937)
  t546 = extract<55:48>(v17937)
  t547 = extract<47:40>(v17937)
  t548 = extract<39:32>(v17937)
  t549 = extract<31:24>(v17937)
  t550 = extract<23:16>(v17937)
  t551 = extract<15:8>(v17937)
  t552 = extract<63:56>(v18333)
  t553 = extract<55:48>(v18333)
  t554 = extract<47:40>(v18333)
  t555 = extract<39:32>(v18333)
  t556 = extract<31:24>(v18333)
  t557 = extract<23:16>(v18333)
  t558 = extract<15:8>(v18333)
  t559 = extract<63:56>(v18370)
  t560 = extract<55:48>(v18370)
  t561 = extract<47:40>(v18370)
  t562 = extract<39:32>(v18370)
  t563 = extract<31:24>(v18370)
  t564 = extract<23:16>(v18370)
  t565 = extract<15:8>(v18370)
  t566 = extract<63:56>(v18637)
  t567 = extract<55:48>(v18637)
  t568 = extract<47:40>(v18637)
  t569 = extract<39:32>(v18637)
  t570 = extract<31:24>(v18637)
  t571 = extract<23:16>(v18637)
  t572 = extract<15:8>(v18637)
  t573 = extract<63:56>(v18688)
  t574 = extract<55:48>(v18688)
  t575 = extract<47:40>(v18688)
  t576 = extract<39:32>(v18688)
  t577 = extract<31:24>(v18688)
  t578 = extract<23:16>(v18688)
  t579 = extract<15:8>(v18688)
  t580 = extract<63:56>(v18742)
  t581 = extract<55:48>(v18742)
  t582 = extract<47:40>(v18742)
  t583 = extract<39:32>(v18742)
  t584 = extract<31:24>(v18742)
  t585 = extract<23:16>(v18742)
  t586 = extract<15:8>(v18742)
  t587 = extract<63:56>(v18885)
  t588 = extract<55:48>(v18885)
  t589 = extract<47:40>(v18885)
  t590 = extract<39:32>(v18885)
  t591 = extract<31:24>(v18885)
  t592 = extract<23:16>(v18885)
  t593 = extract<15:8>(v18885)
  t594 = extract<63:56>(v18910)
  t595 = extract<55:48>(v18910)
  t596 = extract<47:40>(v18910)
  t597 = extract<39:32>(v18910)
  t598 = extract<31:24>(v18910)
  t599 = extract<23:16>(v18910)
  t600 = extract<15:8>(v18910)
  t601 = extract<63:56>(v18923)
  t602 = extract<55:48>(v18923)
  t603 = extract<47:40>(v18923)
  t604 = extract<39:32>(v18923)
  t605 = extract<31:24>(v18923)
  t606 = extract<23:16>(v18923)
  t607 = extract<15:8>(v18923)
  t608 = extract<63:56>(v18936)
  t609 = extract<55:48>(v18936)
  t610 = extract<47:40>(v18936)
  t611 = extract<39:32>(v18936)
  t612 = extract<31:24>(v18936)
  t613 = extract<23:16>(v18936)
  t614 = extract<15:8>(v18936)
  t615 = extract<63:56>(v18949)
  t616 = extract<55:48>(v18949)
  t617 = extract<47:40>(v18949)
  t618 = extract<39:32>(v18949)
  t619 = extract<31:24>(v18949)
  t620 = extract<23:16>(v18949)
  t621 = extract<15:8>(v18949)
  t622 = extract<63:56>(v18962)
  t623 = extract<55:48>(v18962)
  t624 = extract<47:40>(v18962)
  t625 = extract<39:32>(v18962)
  t626 = extract<31:24>(v18962)
  t627 = extract<23:16>(v18962)
  t628 = extract<15:8>(v18962)
  t629 = extract<63:56>(v18988)
  t630 = extract<55:48>(v18988)
  t631 = extract<47:40>(v18988)
  t632 = extract<39:32>(v18988)
  t633 = extract<31:24>(v18988)
  t634 = extract<23:16>(v18988)
  t635 = extract<15:8>(v18988)
  t636 = extract<63:56>(v19001)
  t637 = extract<55:48>(v19001)
  t638 = extract<47:40>(v19001)
  t639 = extract<39:32>(v19001)
  t640 = extract<31:24>(v19001)
  t641 = extract<23:16>(v19001)
  t642 = extract<15:8>(v19001)
  t643 = extract<31:0>(v19053)
  t644 = (v19107 >> 0x6)
  t645 = extract<63:56>(v19053)
  t646 = extract<55:48>(v19053)
  t647 = extract<47:40>(v19053)
  t648 = extract<39:32>(v19053)
  t649 = extract<31:24>(v19053)
  t650 = extract<23:16>(v19053)
  t651 = extract<15:8>(v19053)
  t652 = extract<31:0>(v19135)
  t653 = (v19148 >> 0x3)
  t654 = extract<31:0>(v19188)
  t655 = -((extract<7:0>(v19135) & 0x7))
  t656 = extract<31:0>(v19227)
  t657 = extract<31:0>(v19246)
  t658 = (((extract<7:0>(v19135) + 0x1) & 0x7) - (extract<7:0>(v19135) & 0x7))
  t659 = ((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) & 0x7)
  t660 = -(((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) & 0x7))
  t661 = ((((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) + zext<?>(v19280)) & 0x7) - ((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) & 0x7))
  t662 = extract<31:0>(v19393)
  t663 = (((((extract<7:0>(v19151) + (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0)) << 0x3) | (extract<7:0>(v19135) & 0x7)) & 0x3f) | ((((((~(v19345) & ~(v19349)) == 1) ? 0x1 : 0x0) | (((v19309 == 1) ? 0x1 : 0x0) & (((~(v19210) & ~(v19214)) == 1) ? 0x1 : 0x0))) + extract<7:0>(v19110)) << 0x6))
  t664 = zext<?>(v19455)
  t665 = extract<31:0>(v19760)
  t666 = extract<31:0>(v19771)
  t667 = zext<?>(v19867)
  t668 = ((0xf5 + extract<7:0>(v19750)) + 0xc)
  t669 = zext<?>(v20112)
  t670 = extract<63:56>(v20116)
  t671 = extract<55:48>(v20116)
  t672 = extract<47:40>(v20116)
  t673 = extract<39:32>(v20116)
  t674 = extract<31:24>(v20116)
  t675 = extract<23:16>(v20116)
  t676 = extract<15:8>(v20116)
  t677 = extract<63:56>(v19869)
  t678 = extract<55:48>(v19869)
  t679 = extract<47:40>(v19869)
  t680 = extract<39:32>(v19869)
  t681 = extract<31:24>(v19868)
  t682 = extract<23:16>(v19868)
  t683 = extract<15:8>(v19868)
  t684 = extract<63:56>(v20427)
  t685 = extract<55:48>(v20427)
  t686 = extract<47:40>(v20427)
  t687 = extract<39:32>(v20427)
  t688 = extract<31:24>(v20427)
  t689 = extract<23:16>(v20427)
  t690 = extract<15:8>(v20427)
  t691 = extract<63:56>(v20454)
  t692 = extract<55:48>(v20454)
  t693 = extract<47:40>(v20454)
  t694 = extract<39:32>(v20454)
  t695 = extract<31:24>(v20454)
  t696 = extract<23:16>(v20454)
  t697 = extract<15:8>(v20454)
  t698 = extract<63:56>(v20469)
  t699 = extract<55:48>(v20469)
  t700 = extract<47:40>(v20469)
  t701 = extract<39:32>(v20469)
  t702 = extract<31:24>(v20469)
  t703 = extract<23:16>(v20469)
  t704 = extract<15:8>(v20469)
  t705 = (v20873 - 0x10)
  t706 = (extract<31:0>(v20862) + zext<?>(v20882))
  t707 = extract<63:56>(v21066)
  t708 = extract<55:48>(v21066)
  t709 = extract<47:40>(v21066)
  t710 = extract<39:32>(v21066)
  t711 = extract<31:24>(v21066)
  t712 = extract<23:16>(v21066)
  t713 = extract<15:8>(v21066)
  t714 = extract<63:56>(v21961)
  t715 = extract<55:48>(v21961)
  t716 = extract<47:40>(v21961)
  t717 = extract<39:32>(v21961)
  t718 = extract<31:24>(v21961)
  t719 = extract<23:16>(v21961)
  t720 = extract<15:8>(v21961)
  t721 = extract<63:56>(v22140)
  t722 = extract<55:48>(v22140)
  t723 = extract<47:40>(v22140)
  t724 = extract<39:32>(v22140)
  t725 = extract<31:24>(v22140)
  t726 = extract<23:16>(v22140)
  t727 = extract<15:8>(v22140)
  t728 = (v22155 - v22162)
  t729 = ((v22170 == 1) ? 0x1 : 0x0)
  t730 = (v22229 - v22236)
  t731 = extract<31:0>(v22253)
  t732 = (v22325 - v22332)
  t733 = extract<31:0>(v22349)
  t734 = ((v22347 == 1) ? 0x1 : 0x0)
  t735 = (((v22251 == 1) ? 0x1 : 0x0) & ((v22170 == 1) ? 0x1 : 0x0))
  t736 = zext<?>(v22487)
  t737 = (v22488 & v22351)
  t738 = extract<63:56>(v22492)
  t739 = extract<55:48>(v22492)
  t740 = extract<47:40>(v22492)
  t741 = extract<39:32>(v22492)
  t742 = extract<31:24>(v22491)
  t743 = extract<23:16>(v22491)
  t744 = extract<15:8>(v22491)
  t745 = extract<63:56>(v23247)
  t746 = extract<55:48>(v23247)
  t747 = extract<47:40>(v23247)
  t748 = extract<39:32>(v23247)
  t749 = extract<31:24>(v23247)
  t750 = extract<23:16>(v23247)
  t751 = extract<15:8>(v23247)
  t752 = extract<63:56>(v23284)
  t753 = extract<55:48>(v23284)
  t754 = extract<47:40>(v23284)
  t755 = extract<39:32>(v23284)
  t756 = extract<63:56>(v23320)
  t757 = extract<55:48>(v23320)
  t758 = extract<47:40>(v23320)
  t759 = extract<39:32>(v23320)
  t760 = ~(v19867)
  t761 = zext<?>(v23344)
  t762 = (v23345 & 0x1)
  t763 = extract<63:56>(v23349)
  t764 = extract<55:48>(v23349)
  t765 = extract<47:40>(v23349)
  t766 = extract<39:32>(v23349)
  t767 = extract<31:24>(v23348)
  t768 = extract<23:16>(v23348)
  t769 = extract<15:8>(v23348)
  t770 = extract<63:56>(v23369)
  t771 = extract<55:48>(v23369)
  t772 = extract<47:40>(v23369)
  t773 = extract<39:32>(v23369)
  t774 = extract<31:24>(v23369)
  t775 = extract<23:16>(v23369)
  t776 = extract<15:8>(v23369)
  t777 = extract<63:56>(v23393)
  t778 = extract<55:48>(v23393)
  t779 = extract<47:40>(v23393)
  t780 = extract<39:32>(v23393)
  t781 = extract<31:24>(v23393)
  t782 = extract<23:16>(v23393)
  t783 = extract<15:8>(v23393)
  t784 = extract<63:56>(v23412)
  t785 = extract<55:48>(v23412)
  t786 = extract<47:40>(v23412)
  t787 = extract<39:32>(v23412)
  t788 = extract<31:24>(v23412)
  t789 = extract<23:16>(v23412)
  t790 = extract<15:8>(v23412)
  t791 = extract<63:56>(v23733)
  t792 = extract<55:48>(v23733)
  t793 = extract<47:40>(v23733)
  t794 = extract<39:32>(v23733)
  t795 = extract<31:24>(v23733)
  t796 = extract<23:16>(v23733)
  t797 = extract<15:8>(v23733)
  t798 = extract<63:56>(v23824)
  t799 = extract<55:48>(v23824)
  t800 = extract<47:40>(v23824)
  t801 = extract<39:32>(v23824)
  t802 = extract<31:24>(v23824)
  t803 = extract<23:16>(v23824)
  t804 = extract<15:8>(v23824)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d8fa15: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181144acb: mov rbp, rsp
    rbp = v2770;

    // 0x181144add: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x181144ae5: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x181144b18: mov rcx, rdx
    rcx = v2828;

    // 0x181144b2b: imul rdi, r9
    rdi = v2848;

    // 0x181144b3c: mov rax, r8
    rax = v2794;

    // 0x181144b3f: mov r11, r8
    r11 = v2794;

    // 0x181144b42: xor r11, r10
    r11 = v2868;

    // 0x181144b49: mov rcx, r11
    rcx = v2881;

    // 0x181144b50: mov r8, r11
    r8 = v2881;

    // 0x181144b6e: mov r10, rax
    r10 = v2870;

    // 0x181144b71: xor r10, rdi
    r10 = v2929;

    // 0x181144b78: mov rcx, r10
    rcx = v2940;

    // 0x181144b7f: mov r11, r10
    r11 = v2940;

    // 0x181144baa: mov r11, rax
    r11 = v2870;

    // 0x181144bb1: xor r11, rdi
    r11 = v2996;

    // 0x181144bb8: mov rcx, r11
    rcx = v3018;

    // 0x181144bbf: mov r14, r11
    r14 = v3018;

    // 0x181144bf7: mov r11, rax
    r11 = v2870;

    // 0x181144bfa: xor r11, r10
    r11 = v3101;

    // 0x181144c01: mov rcx, r11
    rcx = v3112;

    // 0x181144c08: mov r14, r11
    r14 = v3112;

    // 0x181144c29: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181144c31: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x181144c59: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181144c6e: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x181144c7d: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x181144c85: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x181144c91: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x181144cb8: mov rsi, rdx
    rsi = v2828;

    // 0x181144ccb: imul rdi, r9
    rdi = v3327;

    // 0x181144cf0: mov rsi, rdx
    rsi = v2828;

    // 0x181144d03: imul rdi, r9
    rdi = v3397;

    // 0x181144d2f: mov r8, rcx
    r8 = v3455;

    // 0x181144d35: mov rsi, r8
    rsi = v3459;

    // 0x181144d48: imul r10, r9
    r10 = v3479;

    // 0x181144d87: mov rdi, rdx
    rdi = v2828;

    // 0x181144d9a: imul r11, r9
    r11 = v3560;

    // 0x181144d9e: mov rax, r15
    rax = v2792;

    // 0x181144de0: mov r14, rdx
    r14 = v2828;

    // 0x181144df3: imul r15, r9
    r15 = v3654;

    // 0x181144e19: mov r14, r8
    r14 = v3459;

    // 0x181144e2c: imul r15, r9
    r15 = v3724;

    // 0x181144e51: mov r14, rdx
    r14 = v2828;

    // 0x181144e64: imul r15, r9
    r15 = v3786;

    // 0x181144e89: mov r14, rdx
    r14 = v2828;

    // 0x181144e9c: imul r15, r9
    r15 = v3848;

    // 0x181144ec9: mov r14, r8
    r14 = v3459;

    // 0x181144edc: imul r15, r9
    r15 = v3929;

    // 0x181144f01: mov r14, rdx
    r14 = v2828;

    // 0x181144f14: imul r15, r9
    r15 = v3991;

    // 0x181144f49: imul r14, r9
    r14 = v4051;

    // 0x181144f6f: mov r10, r8
    r10 = v3459;

    // 0x181144f82: imul r14, r9
    r14 = v4121;

    // 0x181144fcc: mov r15, r10
    r15 = v4202;

    // 0x181144ffe: mov rsi, rcx
    rsi = v3455;

    // 0x181145001: mov rax, qword ptr [rbp - 0x50]
    rax = v3272;

    // 0x181145005: sub rsi, rax
    rsi = t1;

    // 0x181145008: sub rsi, rdx
    rsi = t2;

    // 0x181145015: add r14, rsi
    r14 = t3;

    // 0x181145018: mov rsi, r10
    rsi = v4242;

    // 0x18114501b: or rsi, r15
    rsi = v4285;

    // 0x18114501e: mov rcx, r15
    rcx = v4204;

    // 0x181145025: imul r14, rsi
    r14 = v4277;

    // 0x181145029: lea r15, [rdx + rax]
    r15 = t4;

    // 0x18114502d: add r14, r15
    r14 = t5;

    // 0x18114503a: mov r10, qword ptr [rdx + r14]
    r10 = v3518;

    // 0x181145052: mov r12, r8
    r12 = v3459;

    // 0x181145065: mov r12, r14
    r12 = v4357;

    // 0x181145068: imul r12, r9
    r12 = v4365;

    // 0x18114506c: sub r15, rbx
    r15 = t6;

    // 0x18114506f: sub r15, rdx
    r15 = t7;

    // 0x181145072: sub r15, r12
    r15 = t8;

    // 0x18114507f: add rax, r15
    rax = t9;

    // 0x18114508b: mov rsi, r11
    rsi = v4223;

    // 0x181145092: sub r14, rax
    r14 = v4405;

    // 0x181145095: add rdx, rax
    rdx = v4421;

    // 0x18114509c: add rdx, r14
    rdx = v4443;

    // 0x1811450a9: mov r14, r10
    r14 = v4323;

    // 0x1811450b9: mov rax, r10
    rax = v4323;

    // 0x1811450e2: mov r14, rsi
    r14 = v4429;

    // 0x1811450e9: add r11, rdi
    r11 = v3612;

    // 0x181145107: mov rdx, r8
    rdx = v3459;

    // 0x18114511a: imul rdi, r9
    rdi = v4600;

    // 0x18114514f: imul rax, r9
    rax = v4668;

    // 0x18114519b: add rdx, rdi
    rdx = v4716;

    // 0x1811451a2: sub r11, rdi
    r11 = v4753;

    // 0x1811451af: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2870;

    // 0x1811451b3: mov r14, rbx
    r14 = v4794;

    // 0x1811451b6: xor r14, rax
    r14 = v4792;

    // 0x1811451bd: mov rcx, r14
    rcx = v4805;

    // 0x1811451c4: mov r15, r14
    r15 = v4805;

    // 0x1811451f0: mov r8, rbx
    r8 = v4794;

    // 0x1811451f3: xor r8, rax
    r8 = v4862;

    // 0x1811451fa: mov rcx, r8
    rcx = v4873;

    // 0x181145201: mov r11, r8
    r11 = v4873;

    // 0x181145229: mov r15, rbx
    r15 = v4794;

    // 0x18114522c: xor r15, rax
    r15 = v4923;

    // 0x181145233: mov rcx, r15
    rcx = v4934;

    // 0x18114523a: mov r8, r15
    r8 = v4934;

    // 0x181145258: mov r15, rbx
    r15 = v4794;

    // 0x18114525b: xor r15, rax
    r15 = v4981;

    // 0x181145262: mov rcx, r15
    rcx = v4992;

    // 0x181145269: mov r12, r15
    r12 = v4992;

    // 0x1811452b1: sub r8, r14
    r8 = v5074;

    // 0x1811452bc: imul r8, rdx
    r8 = v5076;

    // 0x1811452d1: mov rax, rbx
    rax = v4794;

    // 0x1811452d4: xor rax, rdx
    rax = v5110;

    // 0x1811452db: mov rcx, rax
    rcx = v5121;

    // 0x1811452e2: mov r12, rax
    r12 = v5121;

    // 0x181145318: mov rax, qword ptr [rbp - 0x10]
    rax = v4765;

    // 0x181145323: mov rdi, rcx
    rdi = v5204;

    // 0x181145330: mov rdx, rbx
    rdx = v4794;

    // 0x181145333: xor rdx, rax
    rdx = v5208;

    // 0x18114533a: mov rcx, rdx
    rcx = v5219;

    // 0x181145341: mov rsi, rdx
    rsi = v5219;

    // 0x181145351: mov r9, rdi
    r9 = v5250;

    // 0x181145362: add r8, r14
    r8 = v5097;

    // 0x18114537f: mov rsi, r10
    rsi = v4323;

    // 0x181145389: mov rcx, rsi
    rcx = v5325;

    // 0x181145390: mov rdx, rsi
    rdx = v5325;

    // 0x18114539e: add rdi, r8
    rdi = v5288;

    // 0x1811453b2: mov r8, r10
    r8 = v4323;

    // 0x1811453bc: mov rcx, r8
    rcx = v5388;

    // 0x1811453c3: mov rax, r8
    rax = v5388;

    // 0x1811453e1: mov r8, r10
    r8 = v4323;

    // 0x1811453eb: mov rcx, r8
    rcx = v5446;

    // 0x1811453f2: mov r9, r8
    r9 = v5446;

    // 0x181145409: mov r14, rcx
    r14 = v5477;

    // 0x181145427: mov rsi, rax
    rsi = v5517;

    // 0x18114543d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4429;

    // 0x181145443: mov r11, rdi
    r11 = v5358;

    // 0x181145461: mov rax, r14
    rax = v5484;

    // 0x181145476: mov r8, r10
    r8 = v4323;

    // 0x181145480: mov rcx, r8
    rcx = v5638;

    // 0x181145487: mov r14, r8
    r14 = v5638;

    // 0x1811454b5: mov r8, rcx
    r8 = v5700;

    // 0x1811454cd: mov rcx, r10
    rcx = v5729;

    // 0x1811454d4: mov r9, r10
    r9 = v5729;

    // 0x1811454ec: mov r10, r11
    r10 = v5574;

    // 0x1811454ef: sub r10, rbx
    r10 = v5787;

    // 0x181145506: sub r11, rbx
    r11 = v5574;

    // 0x181145509: sub r11, rsi
    r11 = v5819;

    // 0x181145516: mov r14, r12
    r14 = v5202;

    // 0x181145519: mov r13, r12
    r13 = v5202;

    // 0x18114551c: xor r13, rdx
    r13 = v5835;

    // 0x181145523: mov rcx, r13
    rcx = v5848;

    // 0x18114552a: mov rax, r13
    rax = v5848;

    // 0x181145552: mov r11, r12
    r11 = v5202;

    // 0x181145555: xor r11, rdx
    r11 = v5898;

    // 0x18114555c: mov rcx, r11
    rcx = v5909;

    // 0x181145563: mov r13, r11
    r13 = v5909;

    // 0x18114558e: xor r12, r11
    r12 = v5965;

    // 0x181145595: mov rcx, r12
    rcx = v5974;

    // 0x18114559c: mov r13, r12
    r13 = v5974;

    // 0x1811455a3: shr r13, cl
    r13 = v5989;

    // 0x1811455bd: mov r9, qword ptr [rbp - 0x40]
    r9 = v2796;

    // 0x1811455c4: mov r9, qword ptr [rbp - 0x18]
    r9 = v4204;

    // 0x1811455ea: mov r12, r14
    r12 = v5837;

    // 0x1811455ed: xor r12, r11
    r12 = v6076;

    // 0x1811455f4: mov rcx, r12
    rcx = v6087;

    // 0x1811455fb: mov r13, r12
    r13 = v6087;

    // 0x18114562d: mov r13, r14
    r13 = v5837;

    // 0x181145630: xor r13, r12
    r13 = v6153;

    // 0x181145637: mov rcx, r13
    rcx = v6164;

    // 0x18114563e: mov r11, r13
    r11 = v6164;

    // 0x18114565b: sub r10, r8
    r10 = v6220;

    // 0x18114565e: sub r10, rsi
    r10 = v6228;

    // 0x181145672: add rdi, rbx
    rdi = v6254;

    // 0x181145675: add rdi, rsi
    rdi = v6262;

    // 0x181145678: add rdi, r8
    rdi = v6270;

    // 0x18114567b: mov r10, r9
    r10 = v6195;

    // 0x181145682: add rdi, rax
    rdi = v6278;

    // 0x18114568e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3182;

    // 0x181145695: sub rcx, r14
    rcx = v6311;

    // 0x18114569e: or rsi, r9
    rsi = v6323;

    // 0x1811456a5: imul rsi, rcx
    rsi = v6313;

    // 0x1811456a9: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3244;

    // 0x1811456b0: mov rax, r8
    rax = v6352;

    // 0x1811456b3: mov cl, byte ptr [rbp - 2]
    rcx = t10;

    // 0x1811456b6: mov al, cl
    rax = t11;

    // 0x1811456c2: imul rcx, rax
    rcx = t12;

    // 0x1811456d0: imul rbx, rax
    rbx = t13;

    // 0x1811456d4: add rbx, r8
    rbx = t14;

    // 0x1811456d7: or r10, qword ptr [rbp - 0x20]
    r10 = v6043;

    // 0x1811456db: mov r8, qword ptr [rbp - 0x28]
    r8 = v5084;

    // 0x1811456df: mov r13, qword ptr [rbp - 0x68]
    r13 = v5592;

    // 0x1811456e3: or r8, r13
    r8 = v6387;

    // 0x1811456e6: or r8, qword ptr [rbp - 0x38]
    r8 = v6391;

    // 0x1811456ea: or r8, qword ptr [rbp - 0x10]
    r8 = v6398;

    // 0x1811456ee: mov r9, qword ptr [rbp - 0x60]
    r9 = v5700;

    // 0x1811456f2: or r8, r9
    r8 = v6405;

    // 0x1811456f5: or r8, r10
    r8 = v6414;

    // 0x1811456f8: imul r8, rbx
    r8 = v6372;

    // 0x1811456fc: add r8, rcx
    r8 = t15;

    // 0x181145706: add rsi, r14
    rsi = v6348;

    // 0x181145709: mov rax, qword ptr [rbp - 0x30]
    rax = v3259;

    // 0x18114570d: sub rax, r14
    rax = v6462;

    // 0x181145710: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4242;

    // 0x181145717: or rdx, rcx
    rdx = v6472;

    // 0x181145734: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x181145758: or rdi, r10
    rdi = v6551;

    // 0x18114575b: imul rdi, rax
    rdi = v6464;

    // 0x18114575f: add rdi, r14
    rdi = v6565;

    // 0x18114576a: or r10, r9
    r10 = v6412;

    // 0x18114576d: or rdx, r10
    rdx = v6474;

    // 0x18114577a: imul rsi, rdx
    rsi = v6602;

    // 0x18114578b: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v3572;

    // 0x1811457a5: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3257;

    // 0x1811457b0: mov rax, qword ptr [rbp - 0x50]
    rax = v3272;

    // 0x1811457b4: sub rdx, rax
    rdx = t16;

    // 0x1811457c1: add rdi, rdx
    rdi = t17;

    // 0x1811457ee: sub rbx, rax
    rbx = t18;

    // 0x1811457f1: add rbx, r8
    rbx = t19;

    // 0x1811457f8: sub rbx, rdi
    rbx = v6690;

    // 0x181145805: add r8, rbx
    r8 = t20;

    // 0x181145812: imul rbx, rax
    rbx = t21;

    // 0x181145816: lea r15, [rdi + rax]
    r15 = v6641;

    // 0x18114581e: mov r14, r9
    r14 = v6412;

    // 0x181145821: add rdi, r8
    rdi = v6728;

    // 0x181145824: add r8, r15
    r8 = v6726;

    // 0x181145827: sub rbx, rdi
    rbx = v6722;

    // 0x18114582a: mov r9, qword ptr [rbp - 0x20]
    r9 = v6043;

    // 0x181145832: add rdi, rbx
    rdi = v6760;

    // 0x181145835: add r8, rbx
    r8 = v6742;

    // 0x181145840: add r8, rdi
    r8 = v6772;

    // 0x181145855: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2870;

    // 0x181145867: add rbx, rdi
    rbx = v6819;

    // 0x18114586a: add r8, rdi
    r8 = v6819;

    // 0x18114587a: mov r15, qword ptr [rbp - 0x38]
    r15 = v3199;

    // 0x181145882: mov rax, qword ptr [rbp - 0x28]
    rax = v5084;

    // 0x181145886: or r15, rax
    r15 = v6853;

    // 0x181145889: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5250;

    // 0x18114588d: or r15, rcx
    r15 = v6855;

    // 0x181145890: imul r15, rbx
    r15 = v6837;

    // 0x18114589e: sub rbx, r8
    rbx = v6837;

    // 0x1811458ab: add r15, r8
    r15 = v6915;

    // 0x1811458bb: add rdx, rbx
    rdx = v6911;

    // 0x1811458d0: imul rdx, rax
    rdx = v6960;

    // 0x1811458e5: sub rdx, rsi
    rdx = v6962;

    // 0x1811458fd: sub rdx, r8
    rdx = v6980;

    // 0x181145910: mov r11, r9
    r11 = v6758;

    // 0x181145917: sub rdx, r10
    rdx = v7028;

    // 0x181145931: imul rdx, rax
    rdx = v7060;

    // 0x181145939: add rdx, rsi
    rdx = v7066;

    // 0x18114593c: add rdx, r8
    rdx = v7074;

    // 0x18114593f: add rdx, r10
    rdx = v7082;

    // 0x18114594f: mov r15, qword ptr [rbp - 0x18]
    r15 = v6195;

    // 0x181145957: add rsi, r9
    rsi = v7100;

    // 0x18114596c: add rdx, rdi
    rdx = v7133;

    // 0x18114596f: imul rdx, rax
    rdx = v7135;

    // 0x181145987: sub rdi, rsi
    rdi = v7147;

    // 0x18114599b: sub rdi, r8
    rdi = v7169;

    // 0x1811459b0: sub rdi, r9
    rdi = v7191;

    // 0x1811459c4: sub rdi, r10
    rdi = v7207;

    // 0x1811459d5: add rdx, rsi
    rdx = v7249;

    // 0x1811459d8: add rdx, r8
    rdx = v7257;

    // 0x1811459db: add rdx, r9
    rdx = v7265;

    // 0x1811459de: add rdx, r10
    rdx = v7273;

    // 0x1811459e1: add rdx, rdi
    rdx = v7281;

    // 0x1811459fc: pop rbp
    rbp = v2057;

    // 0x181231cf5: mov rbp, rsp
    rbp = v7328;

    // 0x181231cff: mov rax, qword ptr [r12]
    rax = v6490;

    // 0x181231d0a: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181231d13: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181231d1f: mov rax, qword ptr [r12 + 0x78]
    rax = v6454;

    // 0x181231d28: mov rax, qword ptr [r12 + 0x80]
    rax = v6432;

    // 0x181231d37: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x181231d3f: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x181231d4e: mov r15, qword ptr [r12 + 0x198]
    r15 = v7114;

    // 0x181231d94: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6941;

    // 0x181231daa: add rax, rdx
    rax = v7516;

    // 0x181231dee: mov rcx, r14
    rcx = v7534;

    // 0x181231df5: mov rsi, r14
    rsi = v7534;

    // 0x181231e0d: sub rdi, r14
    rdi = v7634;

    // 0x181231e29: mov rsi, r14
    rsi = v7534;

    // 0x181231e40: mov r9, r14
    r9 = v7534;

    // 0x181231e43: xor r9, r8
    r9 = v7730;

    // 0x181231e4a: mov rcx, r9
    rcx = v7741;

    // 0x181231e51: mov rdi, r9
    rdi = v7741;

    // 0x181231e68: mov r11, r14
    r11 = v7534;

    // 0x181231e6b: xor r11, r10
    r11 = v7777;

    // 0x181231e72: mov rcx, r11
    rcx = v7788;

    // 0x181231e79: mov r9, r11
    r9 = v7788;

    // 0x181231e9b: mov r10, r14
    r10 = v7534;

    // 0x181231e9e: xor r10, r8
    r10 = v7839;

    // 0x181231ea5: mov rcx, r10
    rcx = v7850;

    // 0x181231eac: mov r11, r10
    r11 = v7850;

    // 0x181231ee7: mov r10, r14
    r10 = v7534;

    // 0x181231eea: xor r10, r9
    r10 = v7922;

    // 0x181231ef1: mov rcx, r10
    rcx = v7933;

    // 0x181231ef8: mov r11, r10
    r11 = v7933;

    // 0x181231f32: imul rdx, rcx
    rdx = v7598;

    // 0x181231f61: add rax, rsi
    rax = v8086;

    // 0x181231f6e: mov rdx, qword ptr [rcx + rax]
    rdx = v3223;

    // 0x181231f76: mov rax, rdx
    rax = v8108;

    // 0x181231f96: mov rsi, rdx
    rsi = v8108;

    // 0x181231fa7: or rsi, rcx
    rsi = v8142;

    // 0x181231faa: mov rcx, rsi
    rcx = v8181;

    // 0x181231fbe: mov rax, r10
    rax = v8203;

    // 0x181231fc5: mov r8, rax
    r8 = v8212;

    // 0x181231fd9: mov rdi, r11
    rdi = v8234;

    // 0x181231fdc: add rax, rax
    rax = v8212;

    // 0x181231fdf: sub r11, rax
    r11 = v8234;

    // 0x181231fe5: mov rsi, r14
    rsi = v7534;

    // 0x181231fee: mov r15, rdx
    r15 = v8263;

    // 0x181231ff5: mov r14, r15
    r14 = v8272;

    // 0x181231ff8: sub r15, rdx
    r15 = v8272;

    // 0x181231ffb: sub r15, rdx
    r15 = v8281;

    // 0x18123200c: sub rdi, r8
    rdi = v8241;

    // 0x18123200f: sub r14, rdx
    r14 = v8279;

    // 0x181232012: mov rcx, r14
    rcx = v8326;

    // 0x181232019: mov rbx, rdi
    rbx = v8318;

    // 0x181232020: mov r9, rsi
    r9 = v8261;

    // 0x181232023: mov r8, rsi
    r8 = v8261;

    // 0x181232038: mov rax, r11
    rax = v8251;

    // 0x181232043: add r11, r15
    r11 = v8289;

    // 0x181232057: mov r12, r11
    r12 = v8397;

    // 0x18123206e: mov r15, r14
    r15 = v8326;

    // 0x181232075: add r15, r11
    r15 = v8397;

    // 0x181232078: add r14, rdi
    r14 = v8318;

    // 0x18123207b: add r14, rsi
    r14 = v8427;

    // 0x18123207e: add rbx, rcx
    rbx = v8336;

    // 0x181232081: add rbx, r14
    rbx = v8473;

    // 0x181232084: add rbx, rax
    rbx = v8383;

    // 0x181232087: mov rsi, r8
    rsi = v8354;

    // 0x181232094: sub rbx, rsi
    rbx = v8497;

    // 0x18123209b: sub rbx, rax
    rbx = v8521;

    // 0x1812320d3: mov rcx, rdi
    rcx = v8573;

    // 0x1812320ef: mov r10, qword ptr [rbp - 0x10]
    r10 = v8212;

    // 0x1812320f7: or r10, rdx
    r10 = v8642;

    // 0x181232169: mov r9, rdi
    r9 = v8573;

    // 0x18123216c: xor r9, rsi
    r9 = v8861;

    // 0x181232173: mov rcx, r9
    rcx = v8872;

    // 0x18123217a: mov rax, r9
    rax = v8872;

    // 0x18123218e: mov r14, rdi
    r14 = v8573;

    // 0x181232191: xor r14, r11
    r14 = v8901;

    // 0x181232198: mov rcx, r14
    rcx = v8912;

    // 0x18123219f: mov r8, r14
    r8 = v8912;

    // 0x1812321d1: mov r9, rdi
    r9 = v8573;

    // 0x1812321d4: xor r9, rax
    r9 = v8979;

    // 0x1812321db: mov rcx, r9
    rcx = v8990;

    // 0x1812321e2: mov r11, r9
    r11 = v8990;

    // 0x181232210: xor rdi, rsi
    rdi = v9053;

    // 0x181232217: mov rcx, rdi
    rcx = v9062;

    // 0x18123221e: mov r9, rdi
    r9 = v9062;

    // 0x181232250: mov r10, qword ptr [rbp - 0x38]
    r10 = v7430;

    // 0x181232257: mov r12, qword ptr [rbp - 8]
    r12 = v7558;

    // 0x18123225b: mov rax, r12
    rax = v9138;

    // 0x18123226b: mov r13, qword ptr [rbp - 0x40]
    r13 = v8108;

    // 0x18123226f: mov r14, r13
    r14 = v9152;

    // 0x181232279: mov rcx, r14
    rcx = v9163;

    // 0x181232280: mov r11, r14
    r11 = v9163;

    // 0x1812322a8: mov rsi, r13
    rsi = v9152;

    // 0x1812322b2: mov rcx, rsi
    rcx = v9224;

    // 0x1812322b9: mov r15, rsi
    r15 = v9224;

    // 0x1812322e4: mov rsi, r13
    rsi = v9152;

    // 0x1812322ee: mov rcx, rsi
    rcx = v9291;

    // 0x1812322f5: mov r15, rsi
    r15 = v9291;

    // 0x18123232f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8026;

    // 0x18123233d: mov r15, qword ptr [rbp - 0x20]
    r15 = v8299;

    // 0x181232341: imul r15, rax
    r15 = v9414;

    // 0x181232357: mov rsi, r13
    rsi = v9152;

    // 0x181232361: mov rcx, rsi
    rcx = v9447;

    // 0x181232368: mov r9, rsi
    r9 = v9447;

    // 0x18123239f: mov rax, qword ptr [rbp - 0x28]
    rax = v8181;

    // 0x1812323a6: add rdi, r8
    rdi = v9540;

    // 0x1812323c1: mov r9, qword ptr [rcx + rax]
    r9 = v3223;

    // 0x1812323df: mov rax, r12
    rax = v9138;

    // 0x1812323e5: imul rax, rbx
    rax = v9609;

    // 0x1812323ed: mov rcx, r13
    rcx = v9152;

    // 0x18123241b: or rdi, r8
    rdi = v9647;

    // 0x181232428: mov rsi, r9
    rsi = v9586;

    // 0x18123242b: mov rax, r9
    rax = v9586;

    // 0x181232438: mov r10, r13
    r10 = v9152;

    // 0x18123243e: mov r14, rsi
    r14 = v9696;

    // 0x181232445: mov r8, r10
    r8 = v9724;

    // 0x181232462: add r10, r9
    r10 = v9796;

    // 0x18123247a: mov r10, r13
    r10 = v9152;

    // 0x18123248d: mov rbx, r14
    rbx = v9862;

    // 0x1812324b1: or rsi, r8
    rsi = v9747;

    // 0x1812324c6: mov r15, rsi
    r15 = v9959;

    // 0x1812324c9: xor r15, r10
    r15 = v9982;

    // 0x1812324d0: mov rcx, r15
    rcx = v9993;

    // 0x1812324d7: mov r14, r15
    r14 = v9993;

    // 0x1812324fb: mov r15, rsi
    r15 = v9959;

    // 0x1812324fe: xor r15, r9
    r15 = v10049;

    // 0x181232505: mov rcx, r15
    rcx = v10060;

    // 0x18123250c: mov r10, r15
    r10 = v10060;

    // 0x18123252a: mov r13, rsi
    r13 = v9959;

    // 0x18123252d: xor r13, r15
    r13 = v10107;

    // 0x181232534: mov rcx, r13
    rcx = v10118;

    // 0x18123253b: mov r9, r13
    r9 = v10118;

    // 0x181232566: xor rsi, r10
    rsi = v10174;

    // 0x18123256d: mov rcx, rsi
    rcx = v10183;

    // 0x181232574: mov r15, rsi
    r15 = v10183;

    // 0x1812325b8: mov rax, rbx
    rax = v10287;

    // 0x1812325bb: mov r13, qword ptr [rbp - 0x20]
    r13 = v9508;

    // 0x1812325bf: or rax, r13
    rax = v10289;

    // 0x1812325c2: imul rax, r12
    rax = v9688;

    // 0x1812325c6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7415;

    // 0x1812325d0: mov rsi, qword ptr [rbp - 8]
    rsi = v9617;

    // 0x1812325e0: mov r15, qword ptr [rbp - 0x30]
    r15 = v7458;

    // 0x1812325f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8261;

    // 0x1812325f9: mov rsi, rdi
    rsi = v10364;

    // 0x1812325fc: xor rsi, rax
    rsi = v10362;

    // 0x181232603: mov rcx, rsi
    rcx = v10375;

    // 0x18123260a: mov r8, rsi
    r8 = v10375;

    // 0x181232614: add r11, rdx
    r11 = v10348;

    // 0x181232628: mov rdx, rdi
    rdx = v10364;

    // 0x18123262b: mov r9, rdi
    r9 = v10364;

    // 0x18123262e: xor rdx, rax
    rdx = v10423;

    // 0x181232635: mov rcx, rdx
    rcx = v10436;

    // 0x18123263c: mov rdi, rdx
    rdi = v10436;

    // 0x181232667: mov rdx, r9
    rdx = v10427;

    // 0x18123266a: mov r10, r9
    r10 = v10427;

    // 0x18123266d: xor rdx, rax
    rdx = v10492;

    // 0x181232674: mov rcx, rdx
    rcx = v10505;

    // 0x18123267b: mov rdi, rdx
    rdi = v10505;

    // 0x1812326ae: mov r9, qword ptr [rbp - 0x60]
    r9 = v8026;

    // 0x1812326b2: imul rcx, r9
    rcx = v10565;

    // 0x1812326cc: mov rsi, r10
    rsi = v10496;

    // 0x1812326cf: xor rsi, rax
    rsi = v10606;

    // 0x1812326d6: mov rcx, rsi
    rcx = v10617;

    // 0x1812326dd: mov rdi, rsi
    rdi = v10617;

    // 0x181232703: mov rdi, rcx
    rdi = v10681;

    // 0x181232710: mov rsi, r10
    rsi = v10496;

    // 0x181232713: xor rsi, rax
    rsi = v10685;

    // 0x18123271a: mov rcx, rsi
    rcx = v10696;

    // 0x181232721: mov r14, rsi
    r14 = v10696;

    // 0x181232735: mov r12, qword ptr [rcx + r11]
    r12 = v3223;

    // 0x18123273b: mov r10, rdi
    r10 = v10729;

    // 0x181232753: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8108;

    // 0x18123275e: mov rcx, rdx
    rcx = v10771;

    // 0x181232765: mov rdi, rdx
    rdi = v10771;

    // 0x18123278e: mov r11, r9
    r11 = v10573;

    // 0x181232791: imul r11, rax
    r11 = v10836;

    // 0x1812327a9: sub r11, r8
    r11 = v10840;

    // 0x1812327b9: mov rax, qword ptr [rbp - 0x38]
    rax = v7430;

    // 0x1812327bf: mov r9, r15
    r9 = v10356;

    // 0x1812327d6: or rax, rcx
    rax = v10890;

    // 0x1812327e5: sub rax, r10
    rax = v10950;

    // 0x1812327f2: mov r15, r12
    r15 = v10727;

    // 0x1812327fc: mov rcx, r15
    rcx = v10971;

    // 0x181232803: mov rdx, r15
    rdx = v10971;

    // 0x18123282b: mov rsi, r12
    rsi = v10727;

    // 0x181232835: mov rcx, rsi
    rcx = v11032;

    // 0x18123283c: mov r15, rsi
    r15 = v11032;

    // 0x18123284d: mov rax, r13
    rax = v10291;

    // 0x18123287a: mov rsi, r12
    rsi = v10727;

    // 0x181232884: mov rcx, rsi
    rcx = v11133;

    // 0x18123288b: mov r13, rsi
    r13 = v11133;

    // 0x1812328be: mov r9, r12
    r9 = v10727;

    // 0x1812328c8: mov rcx, r9
    rcx = v11217;

    // 0x1812328cf: mov r13, r9
    r13 = v11217;

    // 0x1812328d6: shr r13, cl
    r13 = v11232;

    // 0x18123290a: mov rsi, r12
    rsi = v10727;

    // 0x181232914: mov rcx, rsi
    rcx = v11303;

    // 0x18123291b: mov rax, rsi
    rax = v11303;

    // 0x181232932: sub r11, r10
    r11 = v11350;

    // 0x181232935: sub r11, rbx
    r11 = v11358;

    // 0x181232945: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10575;

    // 0x181232950: add rdx, r8
    rdx = v11386;

    // 0x181232953: add rdx, r10
    rdx = v11394;

    // 0x181232956: add rdx, rbx
    rdx = v11402;

    // 0x18123296e: add rdx, rcx
    rdx = v11435;

    // 0x181232971: mov r15, rdx
    r15 = v11443;

    // 0x181232980: mov rcx, rdx
    rcx = v11464;

    // 0x1812329b8: or rcx, r8
    rcx = v11551;

    // 0x1812329bb: mov r13, qword ptr [rbp - 0x40]
    r13 = v8108;

    // 0x1812329c2: mov rdx, r8
    rdx = v11567;

    // 0x1812329f0: or rdx, r9
    rdx = v11650;

    // 0x1812329f6: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v9381;

    // 0x181232a01: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7363;

    // 0x181232a05: sub rsi, rcx
    rsi = t22;

    // 0x181232a08: add rcx, rdx
    rcx = v11558;

    // 0x181232a0b: sub rsi, rdx
    rsi = v11680;

    // 0x181232a0e: mov r11, qword ptr [rbp - 0x60]
    r11 = v8026;

    // 0x181232a12: or r11, qword ptr [rbp - 8]
    r11 = v11704;

    // 0x181232a16: mov rdx, r11
    rdx = v11706;

    // 0x181232a19: or rdx, qword ptr [rbp - 0x98]
    rdx = v11713;

    // 0x181232a20: or rdx, qword ptr [rbp - 0x20]
    rdx = v11715;

    // 0x181232a24: or rdx, qword ptr [rbp - 0x48]
    rdx = v11722;

    // 0x181232a28: or rdx, r14
    rdx = v11729;

    // 0x181232a2b: imul rsi, rdx
    rsi = v11696;

    // 0x181232a2f: add rsi, rcx
    rsi = t23;

    // 0x181232a32: mov r8, rsi
    r8 = v11747;

    // 0x181232a35: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7389;

    // 0x181232a40: sub rsi, r12
    rsi = t24;

    // 0x181232a43: imul rsi, rdx
    rsi = v11770;

    // 0x181232a47: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8716;

    // 0x181232a4e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8666;

    // 0x181232a52: add rcx, rdx
    rcx = v11784;

    // 0x181232a5c: add rsi, r12
    rsi = t25;

    // 0x181232a5f: mov rdx, rsi
    rdx = v11809;

    // 0x181232a69: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6503;

    // 0x181232a73: mov r9, qword ptr [rbp - 0x78]
    r9 = v8782;

    // 0x181232a83: or r9, rcx
    r9 = v11802;

    // 0x181232a86: mov r10, r9
    r10 = v11868;

    // 0x181232a89: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8810;

    // 0x181232a91: add rcx, qword ptr [rbp - 0xf8]
    rcx = v8764;

    // 0x181232a98: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v9862;

    // 0x181232ab0: mov r9, rsi
    r9 = v11906;

    // 0x181232ab7: mov r8, r10
    r8 = v11875;

    // 0x181232ac4: imul rcx, rbx
    rcx = v11947;

    // 0x181232acc: mov r10, rbx
    r10 = v11672;

    // 0x181232ad2: mov rbx, qword ptr [rbp - 0x88]
    rbx = v7402;

    // 0x181232ad9: add rbx, r8
    rbx = t26;

    // 0x181232ae3: imul rbx, r11
    rbx = v11982;

    // 0x181232ae7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v9883;

    // 0x181232af1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9933;

    // 0x181232b04: or r15, r9
    r15 = v11913;

    // 0x181232b0b: or rsi, rcx
    rsi = v12005;

    // 0x181232b23: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7430;

    // 0x181232b2f: mov r9, qword ptr [rbp - 0x58]
    r9 = v9696;

    // 0x181232b36: mov r12, r13
    r12 = v11565;

    // 0x181232b3c: add rsi, r8
    rsi = v11972;

    // 0x181232b46: add r12, r9
    r12 = v12105;

    // 0x181232b49: mov rdx, rbx
    rdx = v12001;

    // 0x181232b50: sub r15, rbx
    r15 = t27;

    // 0x181232b53: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10890;

    // 0x181232b5e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7417;

    // 0x181232b65: sub rbx, r12
    rbx = t28;

    // 0x181232b68: imul r11, rbx
    r11 = v12178;

    // 0x181232b6c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v10727;

    // 0x181232b76: sub r10, r11
    r10 = t29;

    // 0x181232b7d: sub rsi, rdx
    rsi = t30;

    // 0x181232b80: sub rsi, r15
    rsi = v12212;

    // 0x181232b83: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10915;

    // 0x181232b8f: mov r8, qword ptr [rbp - 0x20]
    r8 = v11074;

    // 0x181232b93: or rdx, r8
    rdx = v12245;

    // 0x181232b96: mov rcx, r13
    rcx = v11565;

    // 0x181232b9c: sub rcx, r11
    rcx = t31;

    // 0x181232b9f: sub rcx, r10
    rcx = v12264;

    // 0x181232baa: add r10, r11
    r10 = v12186;

    // 0x181232bbe: mov rcx, qword ptr [rbp - 8]
    rcx = v10729;

    // 0x181232bd0: sub rdx, rsi
    rdx = v12319;

    // 0x181232bd3: mov r9, qword ptr [rbp - 0x50]
    r9 = v10928;

    // 0x181232bdf: add rdx, rsi
    rdx = v12315;

    // 0x181232be2: sub rdi, rdx
    rdi = v10829;

    // 0x181232bf2: sub rax, rdx
    rax = v11343;

    // 0x181232bf5: mov r13, r8
    r13 = v12245;

    // 0x181232c00: sub rax, r11
    rax = v12372;

    // 0x181232c26: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8026;

    // 0x181232c2a: imul rdi, rdx
    rdi = v12430;

    // 0x181232c3c: imul rdx, rax
    rdx = v12455;

    // 0x181232c51: sub rdx, rax
    rdx = v12457;

    // 0x181232c65: sub rdx, r11
    rdx = v12475;

    // 0x181232c68: mov r9, rdx
    r9 = v12497;

    // 0x181232c7c: mov rdi, r13
    rdi = v12380;

    // 0x181232c7f: sub r9, r8
    r9 = v12505;

    // 0x181232c8f: mov rcx, rbx
    rcx = v12178;

    // 0x181232c92: sub rcx, r10
    rcx = t32;

    // 0x181232c95: mov rbx, qword ptr [rbp - 0x40]
    rbx = v12280;

    // 0x181232c99: sub rcx, rbx
    rcx = v12543;

    // 0x181232c9c: mov r13, qword ptr [rbp - 0x30]
    r13 = v11285;

    // 0x181232cab: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12407;

    // 0x181232cbb: or r13, rdi
    r13 = v12521;

    // 0x181232cbe: mov rdx, qword ptr [rbp - 0x68]
    rdx = v12001;

    // 0x181232cc2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11982;

    // 0x181232cc9: sub rdi, rdx
    rdi = t33;

    // 0x181232ccc: sub rdi, r15
    rdi = v12610;

    // 0x181232ccf: mov r9, qword ptr [rbp - 0x80]
    r9 = v11955;

    // 0x181232cd3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v11875;

    // 0x181232cda: add r9, rdx
    r9 = t34;

    // 0x181232cdd: add r9, r15
    r9 = v12638;

    // 0x181232ce0: mov r15, qword ptr [rbp - 0x28]
    r15 = v12230;

    // 0x181232ce4: sub rdi, r15
    rdi = v12618;

    // 0x181232ce7: add r9, r15
    r9 = v12646;

    // 0x181232cee: add r9, rdi
    r9 = v12664;

    // 0x181232cf1: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6503;

    // 0x181232cff: add r10, r12
    r10 = t35;

    // 0x181232d02: add r10, rbx
    r10 = v12697;

    // 0x181232d05: add r10, qword ptr [rbp - 0x90]
    r10 = v12705;

    // 0x181232d13: mov r12, rdi
    r12 = v12684;

    // 0x181232d16: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v8261;

    // 0x181232d20: mov rdx, rcx
    rdx = v12628;

    // 0x181232d23: imul rbx, qword ptr [rbp - 0x100]
    rbx = v12736;

    // 0x181232d2b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11928;

    // 0x181232d32: mov rdi, qword ptr [rbp - 0x108]
    rdi = v7499;

    // 0x181232d3d: mov r10, r9
    r10 = v12762;

    // 0x181232d53: add r15, rcx
    r15 = v12752;

    // 0x181232d56: sub r15, r10
    r15 = v12776;

    // 0x181232d5e: sub r9, r10
    r9 = v12762;

    // 0x181232d61: sub r9, r15
    r9 = v12796;

    // 0x181232d6b: add rbx, r10
    rbx = v12766;

    // 0x181232d6e: add rbx, r15
    rbx = v12792;

    // 0x181232d71: add rbx, r9
    rbx = v12812;

    // 0x181232d7c: add rsi, qword ptr [rbp - 0xb0]
    rsi = v7350;

    // 0x181232d83: add rsi, qword ptr [rbp - 0x38]
    rsi = v12859;

    // 0x181232d87: add rsi, qword ptr [rbp - 0x58]
    rsi = v12867;

    // 0x181232d98: add r9, qword ptr [rbp - 0x10]
    r9 = v12885;

    // 0x181232da4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12440;

    // 0x181232daf: add rax, rcx
    rax = v12914;

    // 0x181232db2: add rax, r11
    rax = v12922;

    // 0x181232db5: add rax, r8
    rax = v12930;

    // 0x181232db8: add rax, r14
    rax = v12938;

    // 0x181232dd3: pop rbp
    rbp = v7323;

    // 0x181231cf5: mov rbp, rsp
    rbp = v12985;

    // 0x181231cff: mov rax, qword ptr [r12]
    rax = v11451;

    // 0x181231d0a: mov rax, qword ptr [r12 + 0x38]
    rax = v11755;

    // 0x181231d13: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181231d1f: mov rax, qword ptr [r12 + 0x78]
    rax = v11817;

    // 0x181231d28: mov rax, qword ptr [r12 + 0x80]
    rax = v12676;

    // 0x181231d37: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x181231d3f: mov rax, qword ptr [r12 + 0xc8]
    rax = v12713;

    // 0x181231d4e: mov r15, qword ptr [r12 + 0x198]
    r15 = v12893;

    // 0x181231d94: mov rcx, qword ptr [r12 + 0x170]
    rcx = v12840;

    // 0x181231da3: imul rdx, rdi
    rdx = v13148;

    // 0x181231dee: mov rcx, r14
    rcx = v13191;

    // 0x181231df5: mov rsi, r14
    rsi = v13191;

    // 0x181231e0d: sub rdi, r14
    rdi = v13291;

    // 0x181231e29: mov rsi, r14
    rsi = v13191;

    // 0x181231e40: mov r9, r14
    r9 = v13191;

    // 0x181231e43: xor r9, r8
    r9 = v13387;

    // 0x181231e4a: mov rcx, r9
    rcx = v13398;

    // 0x181231e51: mov rdi, r9
    rdi = v13398;

    // 0x181231e68: mov r11, r14
    r11 = v13191;

    // 0x181231e6b: xor r11, r10
    r11 = v13434;

    // 0x181231e72: mov rcx, r11
    rcx = v13445;

    // 0x181231e79: mov r9, r11
    r9 = v13445;

    // 0x181231e9b: mov r10, r14
    r10 = v13191;

    // 0x181231e9e: xor r10, r8
    r10 = v13496;

    // 0x181231ea5: mov rcx, r10
    rcx = v13507;

    // 0x181231eac: mov r11, r10
    r11 = v13507;

    // 0x181231ee7: mov r10, r14
    r10 = v13191;

    // 0x181231eea: xor r10, r9
    r10 = v13579;

    // 0x181231ef1: mov rcx, r10
    rcx = v13590;

    // 0x181231ef8: mov r11, r10
    r11 = v13590;

    // 0x181231f32: imul rdx, rcx
    rdx = v13255;

    // 0x181231f5c: imul rsi, qword ptr [rbp - 0x30]
    rsi = v13727;

    // 0x181231f76: mov rax, rdx
    rax = v13765;

    // 0x181231f90: add rcx, rdx
    rcx = v13789;

    // 0x181231f96: mov rsi, rdx
    rsi = v13765;

    // 0x181231faa: mov rcx, rsi
    rcx = v13838;

    // 0x181231fbe: mov rax, r10
    rax = v13860;

    // 0x181231fc5: mov r8, rax
    r8 = v13869;

    // 0x181231fd9: mov rdi, r11
    rdi = v13891;

    // 0x181231fdc: add rax, rax
    rax = v13869;

    // 0x181231fdf: sub r11, rax
    r11 = v13891;

    // 0x181231fe5: mov rsi, r14
    rsi = v13191;

    // 0x181231fee: mov r15, rdx
    r15 = v13920;

    // 0x181231ff5: mov r14, r15
    r14 = v13929;

    // 0x181231ff8: sub r15, rdx
    r15 = v13929;

    // 0x181231ffb: sub r15, rdx
    r15 = v13938;

    // 0x18123200c: sub rdi, r8
    rdi = v13898;

    // 0x18123200f: sub r14, rdx
    r14 = v13936;

    // 0x181232012: mov rcx, r14
    rcx = v13983;

    // 0x181232019: mov rbx, rdi
    rbx = v13975;

    // 0x181232020: mov r9, rsi
    r9 = v13918;

    // 0x181232023: mov r8, rsi
    r8 = v13918;

    // 0x181232038: mov rax, r11
    rax = v13908;

    // 0x181232043: add r11, r15
    r11 = v13946;

    // 0x181232057: mov r12, r11
    r12 = v14054;

    // 0x18123206e: mov r15, r14
    r15 = v13983;

    // 0x181232075: add r15, r11
    r15 = v14054;

    // 0x181232078: add r14, rdi
    r14 = v13975;

    // 0x18123207b: add r14, rsi
    r14 = v14084;

    // 0x18123207e: add rbx, rcx
    rbx = v13993;

    // 0x181232081: add rbx, r14
    rbx = v14130;

    // 0x181232084: add rbx, rax
    rbx = v14040;

    // 0x181232087: mov rsi, r8
    rsi = v14011;

    // 0x181232094: sub rbx, rsi
    rbx = v14154;

    // 0x18123209b: sub rbx, rax
    rbx = v14178;

    // 0x1812320d3: mov rcx, rdi
    rcx = v14230;

    // 0x1812320ef: mov r10, qword ptr [rbp - 0x10]
    r10 = v13869;

    // 0x1812320f7: or r10, rdx
    r10 = v14299;

    // 0x181232169: mov r9, rdi
    r9 = v14230;

    // 0x18123216c: xor r9, rsi
    r9 = v14518;

    // 0x181232173: mov rcx, r9
    rcx = v14529;

    // 0x18123217a: mov rax, r9
    rax = v14529;

    // 0x18123218e: mov r14, rdi
    r14 = v14230;

    // 0x181232191: xor r14, r11
    r14 = v14558;

    // 0x181232198: mov rcx, r14
    rcx = v14569;

    // 0x18123219f: mov r8, r14
    r8 = v14569;

    // 0x1812321d1: mov r9, rdi
    r9 = v14230;

    // 0x1812321d4: xor r9, rax
    r9 = v14636;

    // 0x1812321db: mov rcx, r9
    rcx = v14647;

    // 0x1812321e2: mov r11, r9
    r11 = v14647;

    // 0x181232210: xor rdi, rsi
    rdi = v14710;

    // 0x181232217: mov rcx, rdi
    rcx = v14719;

    // 0x18123221e: mov r9, rdi
    r9 = v14719;

    // 0x181232250: mov r10, qword ptr [rbp - 0x38]
    r10 = v13087;

    // 0x181232257: mov r12, qword ptr [rbp - 8]
    r12 = v13215;

    // 0x18123225b: mov rax, r12
    rax = v14795;

    // 0x18123226b: mov r13, qword ptr [rbp - 0x40]
    r13 = v13765;

    // 0x18123226f: mov r14, r13
    r14 = v14809;

    // 0x181232272: xor r14, rsi
    r14 = v14807;

    // 0x181232279: mov rcx, r14
    rcx = v14820;

    // 0x181232280: mov r11, r14
    r11 = v14820;

    // 0x1812322a8: mov rsi, r13
    rsi = v14809;

    // 0x1812322ab: xor rsi, rax
    rsi = v14870;

    // 0x1812322b2: mov rcx, rsi
    rcx = v14881;

    // 0x1812322b9: mov r15, rsi
    r15 = v14881;

    // 0x1812322e4: mov rsi, r13
    rsi = v14809;

    // 0x1812322e7: xor rsi, rax
    rsi = v14937;

    // 0x1812322ee: mov rcx, rsi
    rcx = v14948;

    // 0x1812322f5: mov r15, rsi
    r15 = v14948;

    // 0x18123232f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v13683;

    // 0x18123233d: mov r15, qword ptr [rbp - 0x20]
    r15 = v13956;

    // 0x181232341: imul r15, rax
    r15 = v15071;

    // 0x181232347: or rcx, r14
    rcx = v14930;

    // 0x181232357: mov rsi, r13
    rsi = v14809;

    // 0x18123235a: xor rsi, rdx
    rsi = v15093;

    // 0x181232361: mov rcx, rsi
    rcx = v15104;

    // 0x181232368: mov r9, rsi
    r9 = v15104;

    // 0x181232397: imul r8, rcx
    r8 = v14851;

    // 0x18123239f: mov rax, qword ptr [rbp - 0x28]
    rax = v13838;

    // 0x1812323c1: mov r9, qword ptr [rcx + rax]
    r9 = v3223;

    // 0x1812323df: mov rax, r12
    rax = v14795;

    // 0x1812323e5: imul rax, rbx
    rax = v15266;

    // 0x1812323ed: mov rcx, r13
    rcx = v14809;

    // 0x1812323fe: lea r8, [rsi + r13]
    r8 = v15298;

    // 0x181232428: mov rsi, r9
    rsi = v15243;

    // 0x18123242b: mov rax, r9
    rax = v15243;

    // 0x181232438: mov r10, r13
    r10 = v14809;

    // 0x18123243e: mov r14, rsi
    r14 = v15353;

    // 0x181232445: mov r8, r10
    r8 = v15381;

    // 0x18123247a: mov r10, r13
    r10 = v14809;

    // 0x181232483: sub r14, r13
    r14 = v15389;

    // 0x18123248d: mov rbx, r14
    rbx = v15519;

    // 0x1812324c6: mov r15, rsi
    r15 = v15616;

    // 0x1812324d0: mov rcx, r15
    rcx = v15650;

    // 0x1812324d7: mov r14, r15
    r14 = v15650;

    // 0x1812324fb: mov r15, rsi
    r15 = v15616;

    // 0x181232505: mov rcx, r15
    rcx = v15717;

    // 0x18123250c: mov r10, r15
    r10 = v15717;

    // 0x18123252a: mov r13, rsi
    r13 = v15616;

    // 0x181232534: mov rcx, r13
    rcx = v15775;

    // 0x18123253b: mov r9, r13
    r9 = v15775;

    // 0x18123256d: mov rcx, rsi
    rcx = v15840;

    // 0x181232574: mov r15, rsi
    r15 = v15840;

    // 0x1812325b8: mov rax, rbx
    rax = v15944;

    // 0x1812325bb: mov r13, qword ptr [rbp - 0x20]
    r13 = v15165;

    // 0x1812325bf: or rax, r13
    rax = v15948;

    // 0x1812325c2: imul rax, r12
    rax = v15345;

    // 0x1812325c6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v13072;

    // 0x1812325d0: mov rsi, qword ptr [rbp - 8]
    rsi = v15274;

    // 0x1812325e0: mov r15, qword ptr [rbp - 0x30]
    r15 = v13115;

    // 0x1812325f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v13918;

    // 0x1812325f9: mov rsi, rdi
    rsi = v16021;

    // 0x1812325fc: xor rsi, rax
    rsi = v16019;

    // 0x181232603: mov rcx, rsi
    rcx = v16032;

    // 0x18123260a: mov r8, rsi
    r8 = v16032;

    // 0x181232614: add r11, rdx
    r11 = v16005;

    // 0x181232628: mov rdx, rdi
    rdx = v16021;

    // 0x18123262b: mov r9, rdi
    r9 = v16021;

    // 0x18123262e: xor rdx, rax
    rdx = v16080;

    // 0x181232635: mov rcx, rdx
    rcx = v16093;

    // 0x18123263c: mov rdi, rdx
    rdi = v16093;

    // 0x181232667: mov rdx, r9
    rdx = v16084;

    // 0x18123266a: mov r10, r9
    r10 = v16084;

    // 0x18123266d: xor rdx, rax
    rdx = v16149;

    // 0x181232674: mov rcx, rdx
    rcx = v16162;

    // 0x18123267b: mov rdi, rdx
    rdi = v16162;

    // 0x1812326ae: mov r9, qword ptr [rbp - 0x60]
    r9 = v13683;

    // 0x1812326b2: imul rcx, r9
    rcx = v16222;

    // 0x1812326cc: mov rsi, r10
    rsi = v16153;

    // 0x1812326cf: xor rsi, rax
    rsi = v16263;

    // 0x1812326d6: mov rcx, rsi
    rcx = v16274;

    // 0x1812326dd: mov rdi, rsi
    rdi = v16274;

    // 0x181232703: mov rdi, rcx
    rdi = v16338;

    // 0x181232710: mov rsi, r10
    rsi = v16153;

    // 0x181232713: xor rsi, rax
    rsi = v16342;

    // 0x18123271a: mov rcx, rsi
    rcx = v16353;

    // 0x181232721: mov r14, rsi
    r14 = v16353;

    // 0x181232735: mov r12, qword ptr [rcx + r11]
    r12 = v3223;

    // 0x18123273b: mov r10, rdi
    r10 = v16386;

    // 0x181232753: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13765;

    // 0x181232757: xor rdx, rax
    rdx = v16417;

    // 0x18123275e: mov rcx, rdx
    rcx = v16428;

    // 0x181232765: mov rdi, rdx
    rdi = v16428;

    // 0x18123278e: mov r11, r9
    r11 = v16230;

    // 0x181232791: imul r11, rax
    r11 = v16493;

    // 0x1812327a9: sub r11, r8
    r11 = v16497;

    // 0x1812327b9: mov rax, qword ptr [rbp - 0x38]
    rax = v13087;

    // 0x1812327bf: mov r9, r15
    r9 = v16013;

    // 0x1812327d6: or rax, rcx
    rax = v16547;

    // 0x1812327dd: imul r10, rax
    r10 = v16533;

    // 0x1812327f2: mov r15, r12
    r15 = v16384;

    // 0x1812327fc: mov rcx, r15
    rcx = v16628;

    // 0x181232803: mov rdx, r15
    rdx = v16628;

    // 0x18123282b: mov rsi, r12
    rsi = v16384;

    // 0x181232835: mov rcx, rsi
    rcx = v16689;

    // 0x18123283c: mov r15, rsi
    r15 = v16689;

    // 0x18123284d: mov rax, r13
    rax = v15948;

    // 0x181232857: imul rbx, rax
    rbx = v16659;

    // 0x18123287a: mov rsi, r12
    rsi = v16384;

    // 0x181232884: mov rcx, rsi
    rcx = v16790;

    // 0x18123288b: mov r13, rsi
    r13 = v16790;

    // 0x1812328be: mov r9, r12
    r9 = v16384;

    // 0x1812328c8: mov rcx, r9
    rcx = v16874;

    // 0x1812328cf: mov r13, r9
    r13 = v16874;

    // 0x1812328d6: shr r13, cl
    r13 = v16889;

    // 0x18123290a: mov rsi, r12
    rsi = v16384;

    // 0x181232914: mov rcx, rsi
    rcx = v16960;

    // 0x18123291b: mov rax, rsi
    rax = v16960;

    // 0x181232945: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16232;

    // 0x181232950: add rdx, r8
    rdx = v17043;

    // 0x18123296e: add rdx, rcx
    rdx = v17092;

    // 0x181232971: mov r15, rdx
    r15 = v17100;

    // 0x181232980: mov rcx, rdx
    rcx = v17121;

    // 0x1812329b8: or rcx, r8
    rcx = v17208;

    // 0x1812329bb: mov r13, qword ptr [rbp - 0x40]
    r13 = v13765;

    // 0x1812329c2: mov rdx, r8
    rdx = v17224;

    // 0x1812329c5: or rdx, rsi
    rdx = v17123;

    // 0x1812329cb: add rdx, r8
    rdx = v17235;

    // 0x1812329d5: add r8, rsi
    r8 = v17123;

    // 0x1812329f0: or rdx, r9
    rdx = v17300;

    // 0x1812329f6: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v15038;

    // 0x1812329fd: imul rdx, rbx
    rdx = v17321;

    // 0x181232a01: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13020;

    // 0x181232a05: sub rsi, rcx
    rsi = t36;

    // 0x181232a0b: sub rsi, rdx
    rsi = t37;

    // 0x181232a0e: mov r11, qword ptr [rbp - 0x60]
    r11 = v13683;

    // 0x181232a12: or r11, qword ptr [rbp - 8]
    r11 = v17361;

    // 0x181232a16: mov rdx, r11
    rdx = v17363;

    // 0x181232a20: or rdx, qword ptr [rbp - 0x20]
    rdx = v17372;

    // 0x181232a24: or rdx, qword ptr [rbp - 0x48]
    rdx = v17379;

    // 0x181232a28: or rdx, r14
    rdx = v17386;

    // 0x181232a2b: imul rsi, rdx
    rsi = v17353;

    // 0x181232a2f: add rsi, rcx
    rsi = v17400;

    // 0x181232a32: mov r8, rsi
    r8 = v17404;

    // 0x181232a35: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13046;

    // 0x181232a40: sub rsi, r12
    rsi = t38;

    // 0x181232a43: imul rsi, rdx
    rsi = v17427;

    // 0x181232a47: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v14373;

    // 0x181232a4e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14323;

    // 0x181232a52: add rcx, rdx
    rcx = v17441;

    // 0x181232a5c: add rsi, r12
    rsi = t39;

    // 0x181232a5f: mov rdx, rsi
    rdx = v17466;

    // 0x181232a69: mov r14, qword ptr [rbp - 0xa8]
    r14 = v12732;

    // 0x181232a73: mov r9, qword ptr [rbp - 0x78]
    r9 = v14439;

    // 0x181232a83: or r9, rcx
    r9 = v17459;

    // 0x181232a86: mov r10, r9
    r10 = v17525;

    // 0x181232a89: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14467;

    // 0x181232a91: add rcx, qword ptr [rbp - 0xf8]
    rcx = v14421;

    // 0x181232a98: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v15519;

    // 0x181232ab0: mov r9, rsi
    r9 = v17563;

    // 0x181232ab7: mov r8, r10
    r8 = v17532;

    // 0x181232ac4: imul rcx, rbx
    rcx = v17604;

    // 0x181232acc: mov r10, rbx
    r10 = v17329;

    // 0x181232ad2: mov rbx, qword ptr [rbp - 0x88]
    rbx = v13059;

    // 0x181232ad9: add rbx, r8
    rbx = t40;

    // 0x181232ae3: imul rbx, r11
    rbx = v17639;

    // 0x181232ae7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v15540;

    // 0x181232af1: mov rsi, qword ptr [rbp - 0x28]
    rsi = v15590;

    // 0x181232b04: or r15, r9
    r15 = v17570;

    // 0x181232b0b: or rsi, rcx
    rsi = v17662;

    // 0x181232b23: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13087;

    // 0x181232b2f: mov r9, qword ptr [rbp - 0x58]
    r9 = v15353;

    // 0x181232b36: mov r12, r13
    r12 = v17222;

    // 0x181232b42: imul r12, r10
    r12 = v17786;

    // 0x181232b49: mov rdx, rbx
    rdx = v17658;

    // 0x181232b50: sub r15, rbx
    r15 = t41;

    // 0x181232b53: mov rcx, qword ptr [rbp - 0x98]
    rcx = v16547;

    // 0x181232b5a: imul r15, rcx
    r15 = v17819;

    // 0x181232b5e: mov rbx, qword ptr [rbp - 0x90]
    rbx = v13074;

    // 0x181232b65: sub rbx, r12
    rbx = v17833;

    // 0x181232b68: imul r11, rbx
    r11 = v17835;

    // 0x181232b6c: mov r10, qword ptr [rbp - 0xc0]
    r10 = v16384;

    // 0x181232b73: sub r10, r12
    r10 = v17847;

    // 0x181232b76: sub r10, r11
    r10 = t42;

    // 0x181232b79: imul r10, rcx
    r10 = v17857;

    // 0x181232b7d: sub rsi, rdx
    rsi = t43;

    // 0x181232b80: sub rsi, r15
    rsi = t44;

    // 0x181232b83: mov rdx, qword ptr [rbp - 0x48]
    rdx = v16572;

    // 0x181232b8f: mov r8, qword ptr [rbp - 0x20]
    r8 = v16731;

    // 0x181232b93: or rdx, r8
    rdx = v17902;

    // 0x181232b96: mov rcx, r13
    rcx = v17222;

    // 0x181232b99: sub rcx, r12
    rcx = v17911;

    // 0x181232b9c: sub rcx, r11
    rcx = t45;

    // 0x181232b9f: sub rcx, r10
    rcx = t46;

    // 0x181232ba2: imul rcx, rdx
    rcx = v17929;

    // 0x181232baa: add r10, r11
    r10 = t47;

    // 0x181232bbe: mov rcx, qword ptr [rbp - 8]
    rcx = v16386;

    // 0x181232bd0: sub rdx, rsi
    rdx = v17976;

    // 0x181232bd3: mov r9, qword ptr [rbp - 0x50]
    r9 = v16585;

    // 0x181232bd7: imul rdx, r9
    rdx = v17978;

    // 0x181232bdf: add rdx, rsi
    rdx = v17988;

    // 0x181232bf5: mov r13, r8
    r13 = v17902;

    // 0x181232bf8: imul r11, r8
    r11 = v18021;

    // 0x181232c26: mov rdx, qword ptr [rbp - 0x60]
    rdx = v13683;

    // 0x181232c2a: imul rdi, rdx
    rdi = v18087;

    // 0x181232c3c: imul rdx, rax
    rdx = v18112;

    // 0x181232c51: sub rdx, rax
    rdx = v18114;

    // 0x181232c61: imul r11, r9
    r11 = v18142;

    // 0x181232c68: mov r9, rdx
    r9 = v18154;

    // 0x181232c78: imul r8, r13
    r8 = v18166;

    // 0x181232c7c: mov rdi, r13
    rdi = v18037;

    // 0x181232c8f: mov rcx, rbx
    rcx = v17835;

    // 0x181232c92: sub rcx, r10
    rcx = t48;

    // 0x181232c95: mov rbx, qword ptr [rbp - 0x40]
    rbx = v17937;

    // 0x181232c99: sub rcx, rbx
    rcx = t49;

    // 0x181232c9c: mov r13, qword ptr [rbp - 0x30]
    r13 = v16942;

    // 0x181232cab: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18064;

    // 0x181232cbb: or r13, rdi
    r13 = v18178;

    // 0x181232cbe: mov rdx, qword ptr [rbp - 0x68]
    rdx = v17658;

    // 0x181232cc2: mov rdi, qword ptr [rbp - 0x88]
    rdi = v17639;

    // 0x181232cc9: sub rdi, rdx
    rdi = t50;

    // 0x181232ccc: sub rdi, r15
    rdi = t51;

    // 0x181232ccf: mov r9, qword ptr [rbp - 0x80]
    r9 = v17612;

    // 0x181232cd3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v17532;

    // 0x181232cda: add r9, rdx
    r9 = t52;

    // 0x181232cdd: add r9, r15
    r9 = t53;

    // 0x181232ce0: mov r15, qword ptr [rbp - 0x28]
    r15 = v17887;

    // 0x181232ce4: sub rdi, r15
    rdi = v18275;

    // 0x181232ce7: add r9, r15
    r9 = v18303;

    // 0x181232cea: imul rdi, r13
    rdi = v18313;

    // 0x181232cee: add r9, rdi
    r9 = t54;

    // 0x181232cf1: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v12732;

    // 0x181232cff: add r10, r12
    r10 = v17952;

    // 0x181232d02: add r10, rbx
    r10 = t55;

    // 0x181232d05: add r10, qword ptr [rbp - 0x90]
    r10 = v18362;

    // 0x181232d13: mov r12, rdi
    r12 = v18341;

    // 0x181232d16: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v13918;

    // 0x181232d20: mov rdx, rcx
    rdx = v18285;

    // 0x181232d23: imul rbx, qword ptr [rbp - 0x100]
    rbx = v18393;

    // 0x181232d2b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v17585;

    // 0x181232d32: mov rdi, qword ptr [rbp - 0x108]
    rdi = v13156;

    // 0x181232d3d: mov r10, r9
    r10 = v18419;

    // 0x181232d53: add r15, rcx
    r15 = v18409;

    // 0x181232d56: sub r15, r10
    r15 = v18433;

    // 0x181232d5e: sub r9, r10
    r9 = v18419;

    // 0x181232d61: sub r9, r15
    r9 = v18453;

    // 0x181232d6b: add rbx, r10
    rbx = v18423;

    // 0x181232d6e: add rbx, r15
    rbx = v18449;

    // 0x181232d71: add rbx, r9
    rbx = v18469;

    // 0x181232d7c: add rsi, qword ptr [rbp - 0xb0]
    rsi = v13007;

    // 0x181232d98: add r9, qword ptr [rbp - 0x10]
    r9 = v18542;

    // 0x181232da4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v18097;

    // 0x181232daf: add rax, rcx
    rax = v18571;

    // 0x181232db8: add rax, r14
    rax = v18595;

    // 0x181232dd3: pop rbp
    rbp = v12980;

    // 0x1806d1e87: mov rbp, rsp
    rbp = v18642;

    // 0x1806d1e8a: sub rsp, 0x1e0
    rsp = 0x7fff001fec50;

    // 0x1806d1e98: mov rax, qword ptr [r12]
    rax = v17108;

    // 0x1806d1ea3: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1806d1eac: mov r13, qword ptr [r12 + 0x198]
    r13 = v18550;

    // 0x1806d1ed8: mov rax, qword ptr [r12 + 0x38]
    rax = v17412;

    // 0x1806d1f18: mov rax, rsi
    rax = v18803;

    // 0x1806d1f1f: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1806d1f31: sub rdi, rdx
    rdi = v18822;

    // 0x1806d1f44: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x1806d1f53: add rcx, rdx
    rcx = v18869;

    // 0x1806d1f56: mov rdx, qword ptr [r12 + 0x78]
    rdx = v17474;

    // 0x1806d1f66: add rcx, rsi
    rcx = v18877;

    // 0x1806d1f69: mov rdx, qword ptr [r12 + 0x80]
    rdx = v18333;

    // 0x1806d1f78: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1806d1f87: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1806d1f96: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v18370;

    // 0x1806d1fa5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v6569;

    // 0x1806d1fb4: mov rax, qword ptr [r12 + 0xf8]
    rax = v6618;

    // 0x1806d1fc3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1806d1fd2: mov rdx, qword ptr [r12 + 0x138]
    rdx = v6792;

    // 0x1806d1fff: mov rax, qword ptr [r12 + 0x170]
    rax = v18497;

    // 0x1806d200e: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x1806d204f: mov ebx, esi
    rbx = t56;

    // 0x1806d2051: shr ebx, 6
    rbx = t57;

    // 0x1806d2059: sub bl, cl
    rbx = t58;

    // 0x1806d205b: mov rcx, rsi
    rcx = v19053;

    // 0x1806d2065: mov r8d, ecx
    r8 = t59;

    // 0x1806d2068: shr r8d, 3
    r8 = t60;

    // 0x1806d207c: mov r14d, ecx
    r14 = t61;

    // 0x1806d207f: sub r14b, dil
    r14 = t62;

    // 0x1806d2082: mov r12, rdi
    r12 = v19057;

    // 0x1806d2085: mov ecx, r14d
    rcx = t63;

    // 0x1806d2088: and cl, 7
    rcx = t64;

    // 0x1806d208e: seta r15b
    r15 = t65;

    // 0x1806d2099: add r8b, r15b
    r8 = t66;

    // 0x1806d209c: mov edi, r8d
    rdi = t67;

    // 0x1806d209f: sub dil, r9b
    rdi = t68;

    // 0x1806d20a2: sub dil, r10b
    rdi = t68;

    // 0x1806d20a5: mov r11d, edi
    r11 = t69;

    // 0x1806d20a8: and r11b, 7
    r11 = t70;

    // 0x1806d20ac: inc r14b
    r14 = t71;

    // 0x1806d20af: and r14b, 7
    r14 = t72;

    // 0x1806d20b6: mov r14d, edi
    r14 = t73;

    // 0x1806d20b9: adc r14b, 0
    r14 = t74;

    // 0x1806d20bd: and r14b, 7
    r14 = t75;

    // 0x1806d20c5: sete sil
    rsi = t76;

    // 0x1806d20c9: and sil, r15b
    rsi = t77;

    // 0x1806d20d9: seta r8b
    r8 = t78;

    // 0x1806d20dd: or r8b, sil
    r8 = t79;

    // 0x1806d20eb: add r8b, bl
    r8 = t80;

    // 0x1806d20f4: sub r8b, r9b
    r8 = t80;

    // 0x1806d20fa: mov ebx, r8d
    rbx = t81;

    // 0x1806d20fd: adc bl, 0
    rbx = t82;

    // 0x1806d2100: shl dil, 3
    rdi = t83;

    // 0x1806d2104: or dil, cl
    rdi = t84;

    // 0x1806d2107: shl r8b, 6
    r8 = t85;

    // 0x1806d210b: and dil, 0x3f
    rdi = t86;

    // 0x1806d210f: or dil, r8b
    rdi = t87;

    // 0x1806d2112: movzx edi, dil
    rdi = t88;

    // 0x1806d2120: mov r9, rdi
    r9 = v19457;

    // 0x1806d2123: xor r9, rsi
    r9 = t89;

    // 0x1806d2126: imul r9, rsi
    r9 = t90;

    // 0x1806d212a: mov rcx, r9
    rcx = v19470;

    // 0x1806d212d: shr rcx, 0x3c
    rcx = t91;

    // 0x1806d2131: mov r8, r9
    r8 = v19470;

    // 0x1806d2134: shr r8, 0x20
    r8 = t92;

    // 0x1806d2138: shr r8, cl
    r8 = t93;

    // 0x1806d213b: xor r8, r9
    r8 = t94;

    // 0x1806d213e: imul r8, rsi
    r8 = t95;

    // 0x1806d214c: mov r9, rdi
    r9 = v19457;

    // 0x1806d214f: xor r9, rsi
    r9 = t96;

    // 0x1806d2152: imul r9, rsi
    r9 = t97;

    // 0x1806d2156: mov rcx, r9
    rcx = v19521;

    // 0x1806d2159: shr rcx, 0x3c
    rcx = t98;

    // 0x1806d215d: mov r11, r9
    r11 = v19521;

    // 0x1806d2160: shr r11, 0x20
    r11 = t99;

    // 0x1806d2164: shr r11, cl
    r11 = t100;

    // 0x1806d2167: xor r11, r9
    r11 = t101;

    // 0x1806d216a: imul r11, rsi
    r11 = t102;

    // 0x1806d216e: xor r11, r8
    r11 = t103;

    // 0x1806d217b: xor r10, r11
    r10 = t104;

    // 0x1806d2188: mov r9, rdi
    r9 = v19457;

    // 0x1806d218b: xor r9, rsi
    r9 = t105;

    // 0x1806d218e: imul r9, rsi
    r9 = t106;

    // 0x1806d2192: mov rcx, r9
    rcx = v19588;

    // 0x1806d2195: shr rcx, 0x3c
    rcx = t107;

    // 0x1806d2199: mov r11, r9
    r11 = v19588;

    // 0x1806d219c: shr r11, 0x20
    r11 = t108;

    // 0x1806d21a0: shr r11, cl
    r11 = t109;

    // 0x1806d21a3: xor r11, r9
    r11 = t110;

    // 0x1806d21a6: imul r11, rsi
    r11 = t111;

    // 0x1806d21aa: xor r11, r8
    r11 = t112;

    // 0x1806d21b7: xor r9, r11
    r9 = t113;

    // 0x1806d21c4: xor rdi, rsi
    rdi = t114;

    // 0x1806d21c7: imul rdi, rsi
    rdi = t115;

    // 0x1806d21cb: mov rcx, rdi
    rcx = v19653;

    // 0x1806d21ce: shr rcx, 0x3c
    rcx = t116;

    // 0x1806d21d2: mov r11, rdi
    r11 = v19653;

    // 0x1806d21d5: shr r11, 0x20
    r11 = t117;

    // 0x1806d21d9: shr r11, cl
    r11 = t118;

    // 0x1806d21dc: or r9, r10
    r9 = t119;

    // 0x1806d21df: xor r11, rdi
    r11 = t120;

    // 0x1806d21e2: imul r11, rsi
    r11 = t121;

    // 0x1806d21e6: xor r11, r8
    r11 = t122;

    // 0x1806d21f3: xor rsi, r11
    rsi = t123;

    // 0x1806d21f6: and bl, 2
    rbx = t124;

    // 0x1806d21f9: shr bl, 1
    rbx = t125;

    // 0x1806d21fe: mov r15, r12
    r15 = v19196;

    // 0x1806d220b: mov r11, qword ptr [rbp - 0xf0]
    r11 = v19053;

    // 0x1806d2212: add cl, r11b
    rcx = t126;

    // 0x1806d2215: add cl, 0xc
    rcx = t127;

    // 0x1806d2218: mov r8d, ecx
    r8 = t128;

    // 0x1806d221b: shr r8b, 7
    r8 = t129;

    // 0x1806d221f: xor dil, r8b
    rdi = t130;

    // 0x1806d2222: mov r10d, r8d
    r10 = t131;

    // 0x1806d2225: xor r10b, bl
    r10 = t132;

    // 0x1806d2228: and r10b, dil
    r10 = t133;

    // 0x1806d222b: xor r10b, bl
    r10 = t134;

    // 0x1806d222e: or rsi, r9
    rsi = t135;

    // 0x1806d2231: setne bl
    rbx = t136;

    // 0x1806d224e: not r10b
    r10 = t137;

    // 0x1806d2251: and bl, r10b
    rbx = t138;

    // 0x1806d2254: xor r8b, bl
    r8 = t139;

    // 0x1806d2257: and r8b, dil
    r8 = t140;

    // 0x1806d225d: movzx r14d, r8b
    r14 = t141;

    // 0x1806d2261: imul rdx, r14
    rdx = t142;

    // 0x1806d226f: mov rsi, rdi
    rsi = v19877;

    // 0x1806d2272: mov r8, rdi
    r8 = v19877;

    // 0x1806d2275: sub rsi, rdx
    rsi = t143;

    // 0x1806d2278: add rdx, rax
    rdx = t144;

    // 0x1806d227b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v18729;

    // 0x1806d2294: mov rdi, qword ptr [rbp - 0x20]
    rdi = v19061;

    // 0x1806d22a8: imul rsi, r14
    rsi = t145;

    // 0x1806d22ac: mov rdx, r8
    rdx = v19887;

    // 0x1806d22af: sub rdx, rsi
    rdx = t146;

    // 0x1806d22b2: add rsi, rax
    rsi = t147;

    // 0x1806d22b9: movdqu xmm0, xmmword ptr [rdx + rsi]
    zmm0 = 0x0;

    // 0x1806d22db: imul rsi, r14
    rsi = t148;

    // 0x1806d22df: mov rdx, r8
    rdx = v19887;

    // 0x1806d22e2: sub rdx, rsi
    rdx = t149;

    // 0x1806d22e5: add rsi, rax
    rsi = t150;

    // 0x1806d22e8: mov r10, rax
    r10 = v19059;

    // 0x1806d2324: mov r9, r13
    r9 = v18701;

    // 0x1806d2337: mov rsi, r11
    rsi = v19750;

    // 0x1806d233a: and rsi, 0xffffffffffffff00
    rsi = t151;

    // 0x1806d2341: movzx eax, cl
    rax = t152;

    // 0x1806d2344: or rax, rsi
    rax = t153;

    // 0x1806d234e: imul rdx, r14
    rdx = t154;

    // 0x1806d2352: mov rcx, r8
    rcx = v19887;

    // 0x1806d2355: sub rcx, rdx
    rcx = t155;

    // 0x1806d2358: add rdx, r10
    rdx = t156;

    // 0x1806d23dc: mov r13, r15
    r13 = v19732;

    // 0x1806d23df: mov rbx, r15
    rbx = v19732;

    // 0x1806d23e2: xor rbx, rsi
    rbx = v20282;

    // 0x1806d23e9: mov rcx, rbx
    rcx = v20295;

    // 0x1806d23f0: mov r15, rbx
    r15 = v20295;

    // 0x1806d2418: mov rsi, r13
    rsi = v20284;

    // 0x1806d241b: xor rsi, rdx
    rsi = v20345;

    // 0x1806d2422: mov rcx, rsi
    rcx = v20356;

    // 0x1806d2429: mov rdi, rsi
    rdi = v20356;

    // 0x1806d243a: mov rdx, r14
    rdx = v19869;

    // 0x1806d2441: imul r12, r14
    r12 = t157;

    // 0x1806d2445: mov r14, r8
    r14 = v19887;

    // 0x1806d2448: mov rbx, r8
    rbx = v19887;

    // 0x1806d244b: sub rbx, r12
    rbx = t158;

    // 0x1806d2455: add r12, r8
    r12 = t159;

    // 0x1806d245c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v18729;

    // 0x1806d246e: imul rsi, qword ptr [rbp - 0xe8]
    rsi = t160;

    // 0x1806d247d: add rax, rsi
    rax = v20454;

    // 0x1806d2487: imul r10, rdx
    r10 = t161;

    // 0x1806d248b: mov rax, r14
    rax = v20413;

    // 0x1806d248e: sub r14, r10
    r14 = t162;

    // 0x1806d2491: mov rsi, r8
    rsi = v20425;

    // 0x1806d2494: add r10, r8
    r10 = t163;

    // 0x1806d249b: mov r8, qword ptr [rbp - 0x18]
    r8 = v20208;

    // 0x1806d249f: imul r8, rdx
    r8 = t164;

    // 0x1806d24a3: sub rax, r8
    rax = t165;

    // 0x1806d24a6: add r8, rsi
    r8 = t166;

    // 0x1806d24b1: imul r9, rdx
    r9 = t167;

    // 0x1806d24b8: mov rax, rdi
    rax = v20392;

    // 0x1806d24c8: sete r12b
    r12 = t168;

    // 0x1806d24de: mov rsi, r13
    rsi = v20284;

    // 0x1806d24e1: xor rsi, rdx
    rsi = v20582;

    // 0x1806d24e8: mov rcx, rsi
    rcx = v20604;

    // 0x1806d24ef: mov r15, rsi
    r15 = v20604;

    // 0x1806d252a: xor r13, rdi
    r13 = v20692;

    // 0x1806d2531: mov rcx, r13
    rcx = v20701;

    // 0x1806d2538: mov r15, r13
    r15 = v20701;

    // 0x1806d255e: mov rax, qword ptr [rbp - 0x50]
    rax = v20427;

    // 0x1806d258f: mov rbx, rcx
    rbx = v20808;

    // 0x1806d2596: sub r11, r9
    r11 = t169;

    // 0x1806d2599: mov rdi, qword ptr [rbp - 0x30]
    rdi = v18729;

    // 0x1806d25a8: lea rcx, [r9 + r14]
    rcx = t170;

    // 0x1806d25ac: add rcx, r11
    rcx = v20848;

    // 0x1806d25af: mov rax, qword ptr [rbp - 0xd0]
    rax = v18885;

    // 0x1806d25b6: mov rdx, rax
    rdx = v20858;

    // 0x1806d25b9: shr rdx, 0x22
    rdx = t171;

    // 0x1806d25bd: lea rsi, [rax + 0x10]
    rsi = t172;

    // 0x1806d25cb: and rsi, r10
    rsi = t173;

    // 0x1806d25d2: adc edx, 0
    rdx = t174;

    // 0x1806d25d5: shl rdx, 0x22
    rdx = t175;

    // 0x1806d25d9: sub rsi, r14
    rsi = t176;

    // 0x1806d25dc: add rsi, rdx
    rsi = t177;

    // 0x1806d25df: sub rsi, r9
    rsi = t178;

    // 0x1806d25e2: sub rsi, r11
    rsi = v20920;

    // 0x1806d25e5: mov rax, qword ptr [rbp - 0x10]
    rax = v20538;

    // 0x1806d2600: mov r8, qword ptr [rbp - 0x58]
    r8 = v20083;

    // 0x1806d2607: mov rcx, qword ptr [rbp - 0x20]
    rcx = v19061;

    // 0x1806d2642: mov r11, qword ptr [rbp - 0xc8]
    r11 = v18975;

    // 0x1806d2649: mov rax, r11
    rax = v21006;

    // 0x1806d2657: add rdx, rax
    rdx = v21010;

    // 0x1806d2661: imul r12, qword ptr [rbp - 0x28]
    r12 = t179;

    // 0x1806d266a: sub r8, r12
    r8 = t180;

    // 0x1806d2671: lea rax, [r12 + r14]
    rax = t181;

    // 0x1806d2675: add rax, r8
    rax = v21064;

    // 0x1806d2689: mov rcx, r11
    rcx = v21006;

    // 0x1806d2693: mov rdx, rax
    rdx = v21104;

    // 0x1806d26ae: mov rdx, r14
    rdx = v20846;

    // 0x1806d26bb: mov rdx, rsi
    rdx = v20944;

    // 0x1806d26be: mov r9, rsi
    r9 = v20944;

    // 0x1806d26c5: mov rax, rsi
    rax = v20944;

    // 0x1806d26ce: mov rsi, r11
    rsi = v21006;

    // 0x1806d26d1: sub rsi, rdx
    rsi = v21209;

    // 0x1806d26d4: mov r13, rdx
    r13 = v21181;

    // 0x1806d26db: mov r14, rsi
    r14 = v21211;

    // 0x1806d270b: mov rax, r11
    rax = v21006;

    // 0x1806d271e: mov rsi, r13
    rsi = v21347;

    // 0x1806d277c: mov rax, rdi
    rax = v21501;

    // 0x1806d2786: mov rcx, rax
    rcx = v21519;

    // 0x1806d278d: mov rbx, rax
    rbx = v21519;

    // 0x1806d27a1: mov rdx, rdi
    rdx = v21501;

    // 0x1806d27ab: mov rcx, rdx
    rcx = v21559;

    // 0x1806d27b2: mov r14, rdx
    r14 = v21559;

    // 0x1806d27e4: mov rsi, rdi
    rsi = v21501;

    // 0x1806d27ee: mov rcx, rsi
    rcx = v21637;

    // 0x1806d27f5: mov r10, rsi
    r10 = v21637;

    // 0x1806d282a: mov rcx, rdi
    rcx = v21709;

    // 0x1806d2831: mov rsi, rdi
    rsi = v21709;

    // 0x1806d286f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v21154;

    // 0x1806d2877: add rcx, r15
    rcx = v21173;

    // 0x1806d287a: sub rcx, r12
    rcx = t182;

    // 0x1806d287d: sub rcx, r8
    rcx = v21824;

    // 0x1806d2880: mov rbx, rcx
    rbx = v21832;

    // 0x1806d288d: mov r12, qword ptr [rbp - 0x58]
    r12 = v20083;

    // 0x1806d2894: mov rdi, qword ptr [rbp - 0x20]
    rdi = v19061;

    // 0x1806d28d5: mov r10, qword ptr [rbp - 0x28]
    r10 = v19869;

    // 0x1806d28d9: imul rax, r10
    rax = t183;

    // 0x1806d28e4: add rsi, rax
    rsi = t184;

    // 0x1806d28e7: mov r15, qword ptr [rbp - 0x18]
    r15 = v20808;

    // 0x1806d28ef: sub rdx, rax
    rdx = t185;

    // 0x1806d28f2: sub rcx, rax
    rcx = t186;

    // 0x1806d28f5: mov r11, qword ptr [rbp - 0x30]
    r11 = v18729;

    // 0x1806d28fd: add rsi, rdx
    rsi = v21925;

    // 0x1806d2904: sub rcx, rdx
    rcx = v21947;

    // 0x1806d2911: add rax, rcx
    rax = t187;

    // 0x1806d2914: mov r14, rax
    r14 = v21990;

    // 0x1806d2921: mov r9, qword ptr [rbp - 0xd8]
    r9 = v18936;

    // 0x1806d2928: mov rax, r9
    rax = v22002;

    // 0x1806d292b: xor rax, rdx
    rax = t188;

    // 0x1806d292e: imul rax, rdx
    rax = t189;

    // 0x1806d2932: mov rcx, rax
    rcx = v22013;

    // 0x1806d2935: shr rcx, 0x3c
    rcx = t190;

    // 0x1806d2939: mov rsi, rax
    rsi = v22013;

    // 0x1806d293c: shr rsi, 0x20
    rsi = t191;

    // 0x1806d2940: shr rsi, cl
    rsi = t192;

    // 0x1806d2943: xor rsi, rax
    rsi = t193;

    // 0x1806d2950: mov r8, r9
    r8 = v22002;

    // 0x1806d2953: xor r8, rdi
    r8 = t194;

    // 0x1806d2956: imul r8, rdi
    r8 = t195;

    // 0x1806d295a: mov rcx, r8
    rcx = v22060;

    // 0x1806d295d: shr rcx, 0x3c
    rcx = t196;

    // 0x1806d2961: mov rax, r8
    rax = v22060;

    // 0x1806d2964: shr rax, 0x20
    rax = t197;

    // 0x1806d2968: shr rax, cl
    rax = t198;

    // 0x1806d296b: imul rsi, rdx
    rsi = t199;

    // 0x1806d296f: xor rax, r8
    rax = t200;

    // 0x1806d2972: imul rax, rdi
    rax = t201;

    // 0x1806d2976: mov rcx, qword ptr [rbp - 0x60]
    rcx = v18803;

    // 0x1806d2994: mov rdx, r10
    rdx = v21917;

    // 0x1806d2997: imul rdx, rcx
    rdx = t202;

    // 0x1806d299f: xor rsi, rax
    rsi = t203;

    // 0x1806d29af: sete bl
    rbx = t204;

    // 0x1806d29bf: mov rsi, r9
    rsi = v22002;

    // 0x1806d29c2: xor rsi, rdx
    rsi = t205;

    // 0x1806d29c5: imul rsi, rdx
    rsi = t206;

    // 0x1806d29c9: mov rcx, rsi
    rcx = v22189;

    // 0x1806d29cc: shr rcx, 0x3c
    rcx = t207;

    // 0x1806d29d0: mov rdi, rsi
    rdi = v22189;

    // 0x1806d29d3: shr rdi, 0x20
    rdi = t208;

    // 0x1806d29d7: shr rdi, cl
    rdi = t209;

    // 0x1806d29da: xor rdi, rsi
    rdi = t210;

    // 0x1806d29dd: imul rdi, rdx
    rdi = t211;

    // 0x1806d29e1: xor rdi, rax
    rdi = t212;

    // 0x1806d29f3: sete dl
    rdx = t213;

    // 0x1806d29f6: mov r8d, edx
    r8 = t214;

    // 0x1806d2a09: mov rsi, r9
    rsi = v22002;

    // 0x1806d2a0c: xor rsi, rdx
    rsi = t215;

    // 0x1806d2a0f: imul rsi, rdx
    rsi = t216;

    // 0x1806d2a13: mov rcx, rsi
    rcx = v22276;

    // 0x1806d2a16: shr rcx, 0x3c
    rcx = t217;

    // 0x1806d2a1a: mov rdi, rsi
    rdi = v22276;

    // 0x1806d2a1d: shr rdi, 0x20
    rdi = t218;

    // 0x1806d2a21: shr rdi, cl
    rdi = t219;

    // 0x1806d2a24: xor rdi, rsi
    rdi = t220;

    // 0x1806d2a27: imul rdi, rdx
    rdi = t221;

    // 0x1806d2a2b: mov esi, r8d
    rsi = t214;

    // 0x1806d2a2e: and sil, bl
    rsi = t222;

    // 0x1806d2a31: xor rdi, rax
    rdi = t223;

    // 0x1806d2a43: sete dl
    rdx = t224;

    // 0x1806d2a46: mov ebx, edx
    rbx = t225;

    // 0x1806d2a58: mov r8, r9
    r8 = v22002;

    // 0x1806d2a5b: xor r8, rdx
    r8 = t226;

    // 0x1806d2a5e: imul r8, rdx
    r8 = t227;

    // 0x1806d2a62: mov rcx, r8
    rcx = v22372;

    // 0x1806d2a65: shr rcx, 0x3c
    rcx = t228;

    // 0x1806d2a69: mov rdi, r8
    rdi = v22372;

    // 0x1806d2a6c: shr rdi, 0x20
    rdi = t229;

    // 0x1806d2a70: shr rdi, cl
    rdi = t230;

    // 0x1806d2a73: xor rdi, r8
    rdi = t231;

    // 0x1806d2a76: imul rdi, rdx
    rdi = t232;

    // 0x1806d2a7a: xor rdi, rax
    rdi = t233;

    // 0x1806d2a87: mov r8, qword ptr [rbp - 0x48]
    r8 = v20284;

    // 0x1806d2a8b: xor r8, rdx
    r8 = v22419;

    // 0x1806d2a92: mov rcx, r8
    rcx = v22430;

    // 0x1806d2a99: mov rax, r8
    rax = v22430;

    // 0x1806d2aad: add r14, rdi
    r14 = t234;

    // 0x1806d2abb: movzx esi, sil
    rsi = t235;

    // 0x1806d2abf: and esi, ebx
    rsi = t236;

    // 0x1806d2ad7: imul rdx, r10
    rdx = t237;

    // 0x1806d2adb: add r14, rdx
    r14 = t238;

    // 0x1806d2ade: imul r14, rsi
    r14 = t239;

    // 0x1806d2aec: sub rdx, r14
    rdx = t240;

    // 0x1806d2af9: add r9, rdx
    r9 = t241;

    // 0x1806d2b00: add rax, rdx
    rax = t242;

    // 0x1806d2b03: sub rax, r9
    rax = v22580;

    // 0x1806d2b10: add r13, rax
    r13 = t243;

    // 0x1806d2b13: mov rax, r15
    rax = v21933;

    // 0x1806d2b1d: imul r13, rax
    r13 = 0x0;

    // 0x1806d2b29: mov rax, rdx
    rax = v22558;

    // 0x1806d2b2c: sub rax, rcx
    rax = v22643;

    // 0x1806d2b39: mov rdi, qword ptr [rbp - 0x88]
    rdi = v19040;

    // 0x1806d2b40: mov r15, rdi
    r15 = v22655;

    // 0x1806d2b43: xor r15, r10
    r15 = v22653;

    // 0x1806d2b4a: mov rcx, r15
    rcx = v22666;

    // 0x1806d2b51: mov rbx, r15
    rbx = v22666;

    // 0x1806d2b65: add r8, rax
    r8 = t244;

    // 0x1806d2b79: mov r15, rdi
    r15 = v22655;

    // 0x1806d2b7c: xor r15, r10
    r15 = v22716;

    // 0x1806d2b83: mov rcx, r15
    rcx = v22727;

    // 0x1806d2b8a: mov rax, r15
    rax = v22727;

    // 0x1806d2b9e: mov r11, qword ptr [rbp - 0x60]
    r11 = v18803;

    // 0x1806d2ba5: mov r10, qword ptr [rbp - 0xe0]
    r10 = v21797;

    // 0x1806d2bc5: or rcx, r15
    rcx = v22787;

    // 0x1806d2bfe: mov rbx, rdi
    rbx = v22655;

    // 0x1806d2c01: xor rbx, r10
    rbx = v22870;

    // 0x1806d2c08: mov rcx, rbx
    rcx = v22881;

    // 0x1806d2c0f: mov r12, rbx
    r12 = v22881;

    // 0x1806d2c46: mov rbx, rdi
    rbx = v22655;

    // 0x1806d2c49: xor rbx, r10
    rbx = v22954;

    // 0x1806d2c50: mov rcx, rbx
    rcx = v22965;

    // 0x1806d2c57: mov r12, rbx
    r12 = v22965;

    // 0x1806d2c83: mov rcx, qword ptr [rbp - 0x80]
    rcx = v21066;

    // 0x1806d2c87: mov r10, qword ptr [rbp - 0x10]
    r10 = v22106;

    // 0x1806d2c8f: mov rcx, qword ptr [rbp - 0x78]
    rcx = v21961;

    // 0x1806d2c93: mov r11, qword ptr [rbp - 0x70]
    r11 = v22121;

    // 0x1806d2cb3: xor rdi, r12
    rdi = v23079;

    // 0x1806d2cba: mov rcx, rdi
    rcx = v23088;

    // 0x1806d2cc1: mov rsi, rdi
    rsi = v23088;

    // 0x1806d2cdc: add rdx, rsi
    rdx = t245;

    // 0x1806d2cdf: sub rdx, r9
    rdx = v23146;

    // 0x1806d2ce2: sub rdx, r13
    rdx = v23154;

    // 0x1806d2ce5: sub rdx, r8
    rdx = v23162;

    // 0x1806d2cf2: add rax, rdx
    rax = t246;

    // 0x1806d2cf5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v22140;

    // 0x1806d2cf9: add rcx, qword ptr [rbp - 0xf8]
    rcx = t247;

    // 0x1806d2d00: add rcx, r14
    rcx = t248;

    // 0x1806d2d03: add rcx, qword ptr [rbp - 0x68]
    rcx = v23198;

    // 0x1806d2d07: add rcx, r8
    rcx = v23206;

    // 0x1806d2d0e: and r8d, r11d
    r8 = 0x0;

    // 0x1806d2d15: add rcx, rax
    rcx = v23214;

    // 0x1806d2d22: lea rax, [r11 + rcx]
    rax = t249;

    // 0x1806d2d26: add rax, 0x1e167
    rax = t250;

    // 0x1806d2d2c: mov r9, rcx
    r9 = v23235;

    // 0x1806d2d2f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v18389;

    // 0x1806d2d39: mov rcx, qword ptr [rbp - 0x38]
    rcx = v18688;

    // 0x1806d2d3d: mov rsi, qword ptr [rbp - 0x138]
    rsi = v20769;

    // 0x1806d2d44: sub rcx, rsi
    rcx = v23270;

    // 0x1806d2d47: mov rax, qword ptr [rbp - 0x48]
    rax = v22492;

    // 0x1806d2d4b: or rax, qword ptr [rbp - 0x40]
    rax = v23282;

    // 0x1806d2d53: or rax, r8
    rax = v23284;

    // 0x1806d2d56: mov rdx, qword ptr [rbp - 0x18]
    rdx = v22608;

    // 0x1806d2d5a: or rax, rdx
    rax = v23302;

    // 0x1806d2d5d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v22813;

    // 0x1806d2d64: or rax, r14
    rax = v23311;

    // 0x1806d2d67: mov rbx, rax
    rbx = v23320;

    // 0x1806d2d6e: mov rax, qword ptr [rbp - 0x28]
    rax = v19869;

    // 0x1806d2d72: not al
    rax = t251;

    // 0x1806d2d74: movzx eax, al
    rax = t252;

    // 0x1806d2d77: and eax, 1
    rax = t253;

    // 0x1806d2d7e: mov r15, rax
    r15 = v23349;

    // 0x1806d2d81: or r15, rbx
    r15 = t254;

    // 0x1806d2d88: mov rax, rcx
    rax = v23274;

    // 0x1806d2d8b: imul rax, r15
    rax = t255;

    // 0x1806d2d8f: add rax, rsi
    rax = v23389;

    // 0x1806d2d96: add r9, r11
    r9 = t256;

    // 0x1806d2d9d: mov r15, r10
    r15 = v23049;

    // 0x1806d2da0: mov rax, r10
    rax = v23049;

    // 0x1806d2da3: mov rsi, qword ptr [rbp - 0x180]
    rsi = v18742;

    // 0x1806d2daa: sub rax, rsi
    rax = t257;

    // 0x1806d2db1: add rsi, rax
    rsi = v23435;

    // 0x1806d2dbc: mov rcx, r9
    rcx = v23457;

    // 0x1806d2dbf: or rcx, rdx
    rcx = v23459;

    // 0x1806d2dc5: add rcx, r9
    rcx = v23470;

    // 0x1806d2dcf: add r9, rdx
    r9 = v23459;

    // 0x1806d2df1: sub rcx, rsi
    rcx = t258;

    // 0x1806d2df4: add rcx, rbx
    rcx = v23551;

    // 0x1806d2dff: mov r11, qword ptr [rbp - 0xc8]
    r11 = v18975;

    // 0x1806d2e09: mov r9, rbx
    r9 = v23573;

    // 0x1806d2e2c: mov rbx, rdi
    rbx = v23519;

    // 0x1806d2e3a: sub r9, rsi
    r9 = t258;

    // 0x1806d2e3d: add r9, r12
    r9 = v23665;

    // 0x1806d2e40: lea rdx, [rsi + rcx]
    rdx = v23449;

    // 0x1806d2e44: sub r9, rcx
    r9 = v23673;

    // 0x1806d2e47: add rcx, rax
    rcx = v23445;

    // 0x1806d2e4a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v22800;

    // 0x1806d2e55: add rdx, r9
    rdx = v23681;

    // 0x1806d2e58: add rcx, r9
    rcx = v23701;

    // 0x1806d2e62: add rcx, rdx
    rcx = v23705;

    // 0x1806d2e65: mov rdi, qword ptr [rbp - 0x90]
    rdi = v18389;

    // 0x1806d2e70: mov rax, qword ptr [rbp - 0x50]
    rax = v21181;

    // 0x1806d2e74: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v18885;

    // 0x1806d2e7b: sub rax, rdx
    rax = t259;

    // 0x1806d2e7e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v22608;

    // 0x1806d2e86: mov r12, qword ptr [rbp - 0x10]
    r12 = v23055;

    // 0x1806d2e8a: mov rcx, r12
    rcx = v23772;

    // 0x1806d2e8d: sub rcx, rdx
    rcx = t259;

    // 0x1806d2e90: sub rcx, rax
    rcx = v23776;

    // 0x1806d2e97: add rcx, rax
    rcx = v23768;

    // 0x1806d2e9a: add rdx, rcx
    rdx = v23756;

    // 0x1806d2ea4: add rcx, rdx
    rcx = v23804;

    // 0x1806d2eab: mov r9, qword ptr [rbp - 0x118]
    r9 = v21347;

    // 0x1806d2eb9: mov rax, r11
    rax = v23571;

    // 0x1806d2ebc: mov rbx, r11
    rbx = v23571;

    // 0x1806d2ebf: mov rcx, qword ptr [rbp - 0x188]
    rcx = v18910;

    // 0x1806d2ec6: sub rax, rcx
    rax = t260;

    // 0x1806d2ec9: imul rax, rsi
    rax = 0x0;

    // 0x1806d2ecd: mov r14, rsi
    r14 = v23766;

    // 0x1806d2ed0: add rcx, rax
    rcx = v23864;

    // 0x1806d2ed3: mov rdx, qword ptr [rbp - 0x130]
    rdx = v21368;

    // 0x1806d2edd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v21430;

    // 0x1806d2eee: sub r9, rcx
    r9 = t261;

    // 0x1806d2ef1: add r9, rsi
    r9 = t262;

    // 0x1806d2ef4: mov rsi, qword ptr [rbp - 0x140]
    rsi = v21449;

    // 0x1806d2eff: sub rdx, rcx
    rdx = t263;

    // 0x1806d2f02: add rdx, rsi
    rdx = t264;

    // 0x1806d2f05: mov r11, qword ptr [rbp - 0xc0]
    r11 = v22787;

    // 0x1806d2f0c: mov rsi, r9
    rsi = v23923;

    // 0x1806d2f13: add rcx, rsi
    rcx = v23880;

    // 0x1806d2f16: sub rdx, rsi
    rdx = v23948;

    // 0x1806d2f19: add rsi, rax
    rsi = v23874;

    // 0x1806d2f1c: imul rdx, r10
    rdx = 0x0;

    // 0x1806d2f20: add rcx, rdx
    rcx = v23964;

    // 0x1806d2f23: add rsi, rdx
    rsi = v23988;

    // 0x1803cd2df: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xd2;
    *(uint64_t*)0x7fff001fee38 = 0x1803cd2e4;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee7f = t272;
    *(uint8_t*)0x7fff001fee7e = t273;
    *(uint8_t*)0x7fff001fee7d = t274;
    *(uint8_t*)0x7fff001fee7c = t275;
    *(uint8_t*)0x7fff001fee7b = t276;
    *(uint8_t*)0x7fff001fee7a = t277;
    *(uint8_t*)0x7fff001fee79 = t278;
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
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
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
    *(uint8_t*)0x7fff001feebf = t286;
    *(uint8_t*)0x7fff001feebe = t287;
    *(uint8_t*)0x7fff001feebd = t288;
    *(uint8_t*)0x7fff001feebc = t289;
    *(uint8_t*)0x7fff001feebb = t290;
    *(uint8_t*)0x7fff001feeba = t291;
    *(uint8_t*)0x7fff001feeb9 = t292;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t293;
    *(uint8_t*)0x7fff001feec6 = t294;
    *(uint8_t*)0x7fff001feec5 = t295;
    *(uint8_t*)0x7fff001feec4 = t296;
    *(uint8_t*)0x7fff001feec3 = t297;
    *(uint8_t*)0x7fff001feec2 = t298;
    *(uint8_t*)0x7fff001feec1 = t299;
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
    *(uint8_t*)0x7fff001feee7 = t300;
    *(uint8_t*)0x7fff001feee6 = t301;
    *(uint8_t*)0x7fff001feee5 = t302;
    *(uint8_t*)0x7fff001feee4 = t303;
    *(uint8_t*)0x7fff001feee3 = t304;
    *(uint8_t*)0x7fff001feee2 = t305;
    *(uint8_t*)0x7fff001feee1 = t306;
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
    *(uint8_t*)0x7fff001feeff = t307;
    *(uint8_t*)0x7fff001feefe = t308;
    *(uint8_t*)0x7fff001feefd = t309;
    *(uint8_t*)0x7fff001feefc = t310;
    *(uint8_t*)0x7fff001feefb = t311;
    *(uint8_t*)0x7fff001feefa = t312;
    *(uint8_t*)0x7fff001feef9 = t313;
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
    *(uint8_t*)0x7fff001fef0f = t314;
    *(uint8_t*)0x7fff001fef0e = t315;
    *(uint8_t*)0x7fff001fef0d = t316;
    *(uint8_t*)0x7fff001fef0c = t317;
    *(uint8_t*)0x7fff001fef0b = t318;
    *(uint8_t*)0x7fff001fef0a = t319;
    *(uint8_t*)0x7fff001fef09 = t320;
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
    *(uint8_t*)0x7fff001fef37 = t321;
    *(uint8_t*)0x7fff001fef36 = t322;
    *(uint8_t*)0x7fff001fef35 = t323;
    *(uint8_t*)0x7fff001fef34 = t324;
    *(uint8_t*)0x7fff001fef33 = t325;
    *(uint8_t*)0x7fff001fef32 = t326;
    *(uint8_t*)0x7fff001fef31 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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
    *(uint8_t*)0x7fff001fef7f = t335;
    *(uint8_t*)0x7fff001fef7e = t336;
    *(uint8_t*)0x7fff001fef7d = t337;
    *(uint8_t*)0x7fff001fef7c = t338;
    *(uint8_t*)0x7fff001fef7b = t339;
    *(uint8_t*)0x7fff001fef7a = t340;
    *(uint8_t*)0x7fff001fef79 = t341;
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
    *(uint8_t*)0x7fff001fefbf = t342;
    *(uint8_t*)0x7fff001fefbe = t343;
    *(uint8_t*)0x7fff001fefbd = t344;
    *(uint8_t*)0x7fff001fefbc = t345;
    *(uint8_t*)0x7fff001fefbb = t346;
    *(uint8_t*)0x7fff001fefba = t347;
    *(uint8_t*)0x7fff001fefb9 = t348;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803cd2ee: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d8fa26: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d8fa37: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181144aca: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181144b07: cmp r13, rax
    *(bytes<0>*)<sym> = 0x168a2208062a98a2;

    // 0x181144bad: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2870;

    // 0x181144bd3: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2925;

    // 0x181144c26: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x871c044c8d5603;

    // 0x181144c2d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3169;

    // 0x181144c36: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t349;
    *(uint8_t*)0x7fff001fed86 = t350;
    *(uint8_t*)0x7fff001fed85 = t351;
    *(uint8_t*)0x7fff001fed84 = t352;
    *(uint8_t*)0x7fff001fed83 = t353;
    *(uint8_t*)0x7fff001fed82 = t354;
    *(uint8_t*)0x7fff001fed81 = t355;
    *(uint64_t*)0x7fff001fed80 = v3182;

    // 0x181144c47: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3199;

    // 0x181144c5e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3223;

    // 0x181144c76: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t356;
    *(uint8_t*)0x7fff001fed8e = t357;
    *(uint8_t*)0x7fff001fed8d = t358;
    *(uint8_t*)0x7fff001fed8c = t359;
    *(uint8_t*)0x7fff001fed8b = t360;
    *(uint8_t*)0x7fff001fed8a = t361;
    *(uint8_t*)0x7fff001fed89 = t362;
    *(uint64_t*)0x7fff001fed88 = v3244;

    // 0x181144c8d: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t363;
    *(uint8_t*)0x7fff001fee06 = t364;
    *(uint8_t*)0x7fff001fee05 = t365;
    *(uint8_t*)0x7fff001fee04 = t366;
    *(uint8_t*)0x7fff001fee03 = t367;
    *(uint8_t*)0x7fff001fee02 = t368;
    *(uint8_t*)0x7fff001fee01 = t369;
    *(uint64_t*)0x7fff001fee00 = v3259;

    // 0x181144c99: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t370;
    *(uint8_t*)0x7fff001fede6 = t371;
    *(uint8_t*)0x7fff001fede5 = t372;
    *(uint8_t*)0x7fff001fede4 = t373;
    *(uint8_t*)0x7fff001fede3 = t374;
    *(uint8_t*)0x7fff001fede2 = t375;
    *(uint8_t*)0x7fff001fede1 = t376;
    *(uint64_t*)0x7fff001fede0 = v3272;

    // 0x181144d76: mov qword ptr [r10 + rdi], rsi
    *(uint64_t*)0x7fff001fed60 = v3518;

    // 0x181144db4: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3592;

    // 0x181144dcf: mov qword ptr [r14 + r10], rdi
    *(uint64_t*)0x7fff001fed60 = v3612;

    // 0x181144e40: mov qword ptr [r14 + r10], rsi
    *(uint64_t*)0x7fff001fed60 = v3518;

    // 0x181144e78: mov qword ptr [r14 + r10], rdi
    *(uint64_t*)0x7fff001fed60 = v3612;

    // 0x181144ea3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3572;

    // 0x181144ef0: mov qword ptr [r14 + r10], rsi
    *(uint64_t*)0x7fff001fed60 = v3518;

    // 0x181144f28: mov qword ptr [r14 + r10], rdi
    *(uint64_t*)0x7fff001fed60 = v3612;

    // 0x181144f96: mov qword ptr [r10 + rdx], rsi
    *(uint64_t*)0x7fff001fed60 = v3518;

    // 0x181144fb1: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x536bb7c0334cc779;

    // 0x181144fc5: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x536bb7c0334cc77a;

    // 0x181144fdc: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf9f86d58fd08a8de;

    // 0x181144ff0: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xf9f86d58fd08a8dd;

    // 0x181144ff7: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v4242;

    // 0x181145021: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v4204;

    // 0x18114504b: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1811450c0: cmp r15, r14
    *(bytes<0>*)<sym> = 0xc8;

    // 0x1811450e5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v4429;

    // 0x1811450f6: mov qword ptr [rax + rdx], r11
    *(uint64_t*)0x7fff001fed60 = v4558;

    // 0x18114512e: movups xmmword ptr [rdx + rax], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x181145153: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3257;

    // 0x18114519e: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4765;

    // 0x1811452b8: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5084;

    // 0x181145305: cmp r12, rax
    *(bytes<0>*)<sym> = 0x22b642a5e2581f68;

    // 0x181145354: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5250;

    // 0x18114540c: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5477;

    // 0x18114542a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5517;

    // 0x18114542e: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x181145459: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5592;

    // 0x1811454b8: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5700;

    // 0x1811454e8: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5769;

    // 0x1811455cf: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v6043;

    // 0x18114561c: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5c09ac879e70f156;

    // 0x1811456a1: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v6195;

    // 0x181145730: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v6490;

    // 0x18114573b: mov qword ptr [r12], rdi
    *(uint64_t*)0x7fff001fee40 = v6490;

    // 0x18114573f: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t377;
    *(uint8_t*)0x7fff001feebe = t378;
    *(uint8_t*)0x7fff001feebd = t379;
    *(uint8_t*)0x7fff001feebc = t380;
    *(uint8_t*)0x7fff001feebb = t381;
    *(uint8_t*)0x7fff001feeba = t382;
    *(uint8_t*)0x7fff001feeb9 = t383;
    *(uint64_t*)0x7fff001feeb8 = v6454;

    // 0x181145744: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t384;
    *(uint8_t*)0x7fff001feec6 = t385;
    *(uint8_t*)0x7fff001feec5 = t386;
    *(uint8_t*)0x7fff001feec4 = t387;
    *(uint8_t*)0x7fff001feec3 = t388;
    *(uint8_t*)0x7fff001feec2 = t389;
    *(uint8_t*)0x7fff001feec1 = t390;
    *(uint64_t*)0x7fff001feec0 = v6432;

    // 0x181145762: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t391;
    *(uint8_t*)0x7fff001fef36 = t392;
    *(uint8_t*)0x7fff001fef35 = t393;
    *(uint8_t*)0x7fff001fef34 = t394;
    *(uint8_t*)0x7fff001fef33 = t395;
    *(uint8_t*)0x7fff001fef32 = t396;
    *(uint8_t*)0x7fff001fef31 = t397;
    *(uint64_t*)0x7fff001fef30 = v6569;

    // 0x181145793: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v6618;

    // 0x181145843: mov qword ptr [r12 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t398;
    *(uint8_t*)0x7fff001fef7e = t399;
    *(uint8_t*)0x7fff001fef7d = t400;
    *(uint8_t*)0x7fff001fef7c = t401;
    *(uint8_t*)0x7fff001fef7b = t402;
    *(uint8_t*)0x7fff001fef7a = t403;
    *(uint8_t*)0x7fff001fef79 = t404;
    *(uint64_t*)0x7fff001fef78 = v6792;

    // 0x1811458be: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v6941;

    // 0x18114595a: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7114;

    // 0x181231cf4: push rbp
    *(uint8_t*)0x7fff001fee37 = t405;
    *(uint8_t*)0x7fff001fee36 = t406;
    *(uint8_t*)0x7fff001fee35 = t407;
    *(uint8_t*)0x7fff001fee34 = t408;
    *(uint8_t*)0x7fff001fee33 = t409;
    *(uint8_t*)0x7fff001fee32 = t410;
    *(uint8_t*)0x7fff001fee31 = t411;
    *(uint64_t*)0x7fff001fee30 = v7323;

    // 0x181231d03: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v7350;

    // 0x181231d0f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t412;
    *(uint8_t*)0x7fff001fedce = t413;
    *(uint8_t*)0x7fff001fedcd = t414;
    *(uint8_t*)0x7fff001fedcc = t415;
    *(uint8_t*)0x7fff001fedcb = t416;
    *(uint8_t*)0x7fff001fedca = t417;
    *(uint8_t*)0x7fff001fedc9 = t418;
    *(uint64_t*)0x7fff001fedc8 = v7363;

    // 0x181231d18: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v7376;

    // 0x181231d24: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t419;
    *(uint8_t*)0x7fff001fedc6 = t420;
    *(uint8_t*)0x7fff001fedc5 = t421;
    *(uint8_t*)0x7fff001fedc4 = t422;
    *(uint8_t*)0x7fff001fedc3 = t423;
    *(uint8_t*)0x7fff001fedc2 = t424;
    *(uint8_t*)0x7fff001fedc1 = t425;
    *(uint64_t*)0x7fff001fedc0 = v7389;

    // 0x181231d30: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t426;
    *(uint8_t*)0x7fff001fedae = t427;
    *(uint8_t*)0x7fff001fedad = t428;
    *(uint8_t*)0x7fff001fedac = t429;
    *(uint8_t*)0x7fff001fedab = t430;
    *(uint8_t*)0x7fff001fedaa = t431;
    *(uint8_t*)0x7fff001feda9 = t432;
    *(uint64_t*)0x7fff001feda8 = v7402;

    // 0x181231d47: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t433;
    *(uint8_t*)0x7fff001feda6 = t434;
    *(uint8_t*)0x7fff001feda5 = t435;
    *(uint8_t*)0x7fff001feda4 = t436;
    *(uint8_t*)0x7fff001feda3 = t437;
    *(uint8_t*)0x7fff001feda2 = t438;
    *(uint8_t*)0x7fff001feda1 = t439;
    *(uint64_t*)0x7fff001feda0 = v7417;

    // 0x181231d6f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9d57a0a10a77e06a;

    // 0x181231d76: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v7458;

    // 0x181231d9c: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v7499;

    // 0x181231dc8: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v7430;

    // 0x181231dd6: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7558;

    // 0x181231dda: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v7415;

    // 0x181231e13: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181231e1a: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181231f2e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8026;

    // 0x181231f72: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8108;

    // 0x181231f9d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfffffffffffffff8;

    // 0x181231fad: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8181;

    // 0x181231fc8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8212;

    // 0x181232008: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8299;

    // 0x181232026: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v8261;

    // 0x181232050: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v6503;

    // 0x181232067: cmp r15, r12
    *(bytes<0>*)<sym> = v8289;

    // 0x1812320ab: cmp r15, r12
    *(bytes<0>*)<sym> = v8541;

    // 0x1812320dc: cmp rax, rcx
    *(bytes<0>*)<sym> = v8603;

    // 0x1812320fd: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v8666;

    // 0x181232109: cmp r10, rdx
    *(bytes<0>*)<sym> = v8666;

    // 0x181232115: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v8716;

    // 0x181232123: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v8736;

    // 0x181232135: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v8764;

    // 0x18123213e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8782;

    // 0x181232142: cmp rax, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x18123214b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v8810;

    // 0x181232309: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v9209;

    // 0x181232328: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v9381;

    // 0x181232336: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v9396;

    // 0x181232386: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa21c9c5139fcbbcb;

    // 0x181232393: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9508;

    // 0x1812323e9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9617;

    // 0x18123240f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xffffffe17fffb669;

    // 0x181232441: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v9696;

    // 0x18123244b: cmp r8, r9
    *(bytes<0>*)<sym> = 0xffffffe17fffb669;

    // 0x181232453: cmp r9, 1
    *(bytes<0>*)<sym> = 0x1e80004996;

    // 0x181232468: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x181232486: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v9862;

    // 0x181232493: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v9883;

    // 0x18123249a: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xffffffe17fffb669;

    // 0x1812324a0: cmp r10, 1
    *(bytes<0>*)<sym> = 0x1e80004996;

    // 0x1812324a9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9933;

    // 0x1812326b6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10575;

    // 0x1812326fd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1c131374be4f31d3;

    // 0x18123273e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v10729;

    // 0x181232772: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v10800;

    // 0x1812327c5: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v10890;

    // 0x1812327d2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v10915;

    // 0x1812327d9: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v10928;

    // 0x181232853: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11074;

    // 0x18123286a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xcde5fb383b636c37;

    // 0x1812328ae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbd263ffeccdbb6f5;

    // 0x1812328ed: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x30363e6ab851e0f9;

    // 0x18123295d: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v11285;

    // 0x181232974: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v11443;

    // 0x181232999: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x7fffb669;

    // 0x1812329a0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7fffb7ff;

    // 0x1812329db: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x7fffb669;

    // 0x1812329e2: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x7fffb7ff;

    // 0x181232a39: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v10727;

    // 0x181232a62: cmp rcx, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v11802;

    // 0x181232a70: mov qword ptr [r14], r15
    *(uint64_t*)0x7fff001fee40 = v11451;

    // 0x181232a7b: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t440;
    *(uint8_t*)0x7fff001fee7e = t441;
    *(uint8_t*)0x7fff001fee7d = t442;
    *(uint8_t*)0x7fff001fee7c = t443;
    *(uint8_t*)0x7fff001fee7b = t444;
    *(uint8_t*)0x7fff001fee7a = t445;
    *(uint8_t*)0x7fff001fee79 = t446;
    *(uint64_t*)0x7fff001fee78 = v11755;

    // 0x181232ab3: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v11875;

    // 0x181232abd: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v11928;

    // 0x181232ac8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11955;

    // 0x181232adc: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t447;
    *(uint8_t*)0x7fff001fedae = t448;
    *(uint8_t*)0x7fff001fedad = t449;
    *(uint8_t*)0x7fff001fedac = t450;
    *(uint8_t*)0x7fff001fedab = t451;
    *(uint8_t*)0x7fff001fedaa = t452;
    *(uint8_t*)0x7fff001feda9 = t453;
    *(uint64_t*)0x7fff001feda8 = v11982;

    // 0x181232aee: cmp rsi, rcx
    *(bytes<0>*)<sym> = v11906;

    // 0x181232afc: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t454;
    *(uint8_t*)0x7fff001feebe = t455;
    *(uint8_t*)0x7fff001feebd = t456;
    *(uint8_t*)0x7fff001feebc = t457;
    *(uint8_t*)0x7fff001feebb = t458;
    *(uint8_t*)0x7fff001feeba = t459;
    *(uint8_t*)0x7fff001feeb9 = t460;
    *(uint64_t*)0x7fff001feeb8 = v11817;

    // 0x181232b4c: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t461;
    *(uint8_t*)0x7fff001fedce = t462;
    *(uint8_t*)0x7fff001fedcd = t463;
    *(uint8_t*)0x7fff001fedcc = t464;
    *(uint8_t*)0x7fff001fedcb = t465;
    *(uint8_t*)0x7fff001fedca = t466;
    *(uint8_t*)0x7fff001fedc9 = t467;
    *(uint64_t*)0x7fff001fedc8 = v12001;

    // 0x181232b8b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v12230;

    // 0x181232ba6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v12280;

    // 0x181232bdb: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v12331;

    // 0x181232bfc: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v12382;

    // 0x181232c10: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v12407;

    // 0x181232c2e: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v12440;

    // 0x181232ca4: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v12563;

    // 0x181232cb3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12580;

    // 0x181232cf8: mov qword ptr [rdi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t468;
    *(uint8_t*)0x7fff001feec6 = t469;
    *(uint8_t*)0x7fff001feec5 = t470;
    *(uint8_t*)0x7fff001feec4 = t471;
    *(uint8_t*)0x7fff001feec3 = t472;
    *(uint8_t*)0x7fff001feec2 = t473;
    *(uint8_t*)0x7fff001feec1 = t474;
    *(uint64_t*)0x7fff001feec0 = v12676;

    // 0x181232d0c: mov qword ptr [rdi + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t475;
    *(uint8_t*)0x7fff001fef0e = t476;
    *(uint8_t*)0x7fff001fef0d = t477;
    *(uint8_t*)0x7fff001fef0c = t478;
    *(uint8_t*)0x7fff001fef0b = t479;
    *(uint8_t*)0x7fff001fef0a = t480;
    *(uint8_t*)0x7fff001fef09 = t481;
    *(uint64_t*)0x7fff001fef08 = v12713;

    // 0x181232d74: mov qword ptr [r12 + 0x170], rbx
    *(uint64_t*)0x7fff001fefb0 = v12840;

    // 0x181232d9c: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v12893;

    // 0x181231cf4: push rbp
    *(uint8_t*)0x7fff001fee37 = t482;
    *(uint8_t*)0x7fff001fee36 = t483;
    *(uint8_t*)0x7fff001fee35 = t484;
    *(uint8_t*)0x7fff001fee34 = t485;
    *(uint8_t*)0x7fff001fee33 = t486;
    *(uint8_t*)0x7fff001fee32 = t487;
    *(uint8_t*)0x7fff001fee31 = t488;
    *(uint64_t*)0x7fff001fee30 = v12980;

    // 0x181231d03: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v13007;

    // 0x181231d0f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t489;
    *(uint8_t*)0x7fff001fedce = t490;
    *(uint8_t*)0x7fff001fedcd = t491;
    *(uint8_t*)0x7fff001fedcc = t492;
    *(uint8_t*)0x7fff001fedcb = t493;
    *(uint8_t*)0x7fff001fedca = t494;
    *(uint8_t*)0x7fff001fedc9 = t495;
    *(uint64_t*)0x7fff001fedc8 = v13020;

    // 0x181231d18: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v13033;

    // 0x181231d24: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t496;
    *(uint8_t*)0x7fff001fedc6 = t497;
    *(uint8_t*)0x7fff001fedc5 = t498;
    *(uint8_t*)0x7fff001fedc4 = t499;
    *(uint8_t*)0x7fff001fedc3 = t500;
    *(uint8_t*)0x7fff001fedc2 = t501;
    *(uint8_t*)0x7fff001fedc1 = t502;
    *(uint64_t*)0x7fff001fedc0 = v13046;

    // 0x181231d30: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t503;
    *(uint8_t*)0x7fff001fedae = t504;
    *(uint8_t*)0x7fff001fedad = t505;
    *(uint8_t*)0x7fff001fedac = t506;
    *(uint8_t*)0x7fff001fedab = t507;
    *(uint8_t*)0x7fff001fedaa = t508;
    *(uint8_t*)0x7fff001feda9 = t509;
    *(uint64_t*)0x7fff001feda8 = v13059;

    // 0x181231d47: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t510;
    *(uint8_t*)0x7fff001feda6 = t511;
    *(uint8_t*)0x7fff001feda5 = t512;
    *(uint8_t*)0x7fff001feda4 = t513;
    *(uint8_t*)0x7fff001feda3 = t514;
    *(uint8_t*)0x7fff001feda2 = t515;
    *(uint8_t*)0x7fff001feda1 = t516;
    *(uint64_t*)0x7fff001feda0 = v13074;

    // 0x181231d6f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3d036066895730d2;

    // 0x181231d76: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v13115;

    // 0x181231d9c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v13156;

    // 0x181231dc8: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v13087;

    // 0x181231dd6: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v13215;

    // 0x181231dda: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v13072;

    // 0x181231e13: cmp rsi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181231e1a: cmp rdi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x181231f2e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v13683;

    // 0x181231f72: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v13765;

    // 0x181231f9d: cmp rcx, rax
    *(bytes<0>*)<sym> = v13799;

    // 0x181231fad: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v13838;

    // 0x181231fc8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13869;

    // 0x181232008: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13956;

    // 0x181232026: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v13918;

    // 0x181232050: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v12732;

    // 0x181232067: cmp r15, r12
    *(bytes<0>*)<sym> = v13946;

    // 0x1812320ab: cmp r15, r12
    *(bytes<0>*)<sym> = v14198;

    // 0x1812320dc: cmp rax, rcx
    *(bytes<0>*)<sym> = v14260;

    // 0x1812320fd: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v14323;

    // 0x181232109: cmp r10, rdx
    *(bytes<0>*)<sym> = v14323;

    // 0x181232115: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v14373;

    // 0x181232123: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v14393;

    // 0x181232135: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v14421;

    // 0x18123213e: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v14439;

    // 0x181232142: cmp rax, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x18123214b: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v14467;

    // 0x181232309: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v14866;

    // 0x181232328: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v15038;

    // 0x181232336: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v15053;

    // 0x181232386: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181232393: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15165;

    // 0x1812323e9: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v15274;

    // 0x18123240f: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181232441: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v15353;

    // 0x18123244b: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x181232453: cmp r9, 1
    *(bytes<0>*)<sym> = 0x1e80004996;

    // 0x181232468: cmp r10, r9
    *(bytes<0>*)<sym> = 0x1e80004997;

    // 0x181232486: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v15519;

    // 0x181232493: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v15540;

    // 0x18123249a: cmp rbx, r10
    *(bytes<0>*)<sym> = v15540;

    // 0x1812324a0: cmp r10, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812324a9: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v15590;

    // 0x1812326b6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v16232;

    // 0x1812326fd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1c131374be4f31d3;

    // 0x18123273e: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v16386;

    // 0x181232772: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v16457;

    // 0x1812327c5: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v16547;

    // 0x1812327d2: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v16572;

    // 0x1812327d9: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v16585;

    // 0x181232853: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v16731;

    // 0x18123286a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xcde5fb383b636c37;

    // 0x1812328ae: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xbd263ffeccdbb6f5;

    // 0x1812328ed: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x30363e6ab851e0f9;

    // 0x18123295d: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v16942;

    // 0x181232974: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v17100;

    // 0x181232999: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x7fffb669;

    // 0x1812329a0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7fffb7ff;

    // 0x1812329db: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812329e2: cmp r8, rdx
    *(bytes<0>*)<sym> = v17259;

    // 0x181232a39: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v16384;

    // 0x181232a62: cmp rcx, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v17459;

    // 0x181232a70: mov qword ptr [r14], r15
    *(uint64_t*)0x7fff001fee40 = v17108;

    // 0x181232a7b: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t517;
    *(uint8_t*)0x7fff001fee7e = t518;
    *(uint8_t*)0x7fff001fee7d = t519;
    *(uint8_t*)0x7fff001fee7c = t520;
    *(uint8_t*)0x7fff001fee7b = t521;
    *(uint8_t*)0x7fff001fee7a = t522;
    *(uint8_t*)0x7fff001fee79 = t523;
    *(uint64_t*)0x7fff001fee78 = v17412;

    // 0x181232ab3: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v17532;

    // 0x181232abd: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v17585;

    // 0x181232ac8: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v17612;

    // 0x181232adc: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t524;
    *(uint8_t*)0x7fff001fedae = t525;
    *(uint8_t*)0x7fff001fedad = t526;
    *(uint8_t*)0x7fff001fedac = t527;
    *(uint8_t*)0x7fff001fedab = t528;
    *(uint8_t*)0x7fff001fedaa = t529;
    *(uint8_t*)0x7fff001feda9 = t530;
    *(uint64_t*)0x7fff001feda8 = v17639;

    // 0x181232aee: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x27;

    // 0x181232afc: mov qword ptr [r14 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t531;
    *(uint8_t*)0x7fff001feebe = t532;
    *(uint8_t*)0x7fff001feebd = t533;
    *(uint8_t*)0x7fff001feebc = t534;
    *(uint8_t*)0x7fff001feebb = t535;
    *(uint8_t*)0x7fff001feeba = t536;
    *(uint8_t*)0x7fff001feeb9 = t537;
    *(uint64_t*)0x7fff001feeb8 = v17474;

    // 0x181232b4c: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t538;
    *(uint8_t*)0x7fff001fedce = t539;
    *(uint8_t*)0x7fff001fedcd = t540;
    *(uint8_t*)0x7fff001fedcc = t541;
    *(uint8_t*)0x7fff001fedcb = t542;
    *(uint8_t*)0x7fff001fedca = t543;
    *(uint8_t*)0x7fff001fedc9 = t544;
    *(uint64_t*)0x7fff001fedc8 = v17658;

    // 0x181232b8b: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v17887;

    // 0x181232ba6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t545;
    *(uint8_t*)0x7fff001fedf6 = t546;
    *(uint8_t*)0x7fff001fedf5 = t547;
    *(uint8_t*)0x7fff001fedf4 = t548;
    *(uint8_t*)0x7fff001fedf3 = t549;
    *(uint8_t*)0x7fff001fedf2 = t550;
    *(uint8_t*)0x7fff001fedf1 = t551;
    *(uint64_t*)0x7fff001fedf0 = v17937;

    // 0x181232bdb: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v17988;

    // 0x181232bfc: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v18039;

    // 0x181232c10: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v18064;

    // 0x181232c2e: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v18097;

    // 0x181232ca4: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v18220;

    // 0x181232cb3: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v18237;

    // 0x181232cf8: mov qword ptr [rdi + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t552;
    *(uint8_t*)0x7fff001feec6 = t553;
    *(uint8_t*)0x7fff001feec5 = t554;
    *(uint8_t*)0x7fff001feec4 = t555;
    *(uint8_t*)0x7fff001feec3 = t556;
    *(uint8_t*)0x7fff001feec2 = t557;
    *(uint8_t*)0x7fff001feec1 = t558;
    *(uint64_t*)0x7fff001feec0 = v18333;

    // 0x181232d0c: mov qword ptr [rdi + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t559;
    *(uint8_t*)0x7fff001fef0e = t560;
    *(uint8_t*)0x7fff001fef0d = t561;
    *(uint8_t*)0x7fff001fef0c = t562;
    *(uint8_t*)0x7fff001fef0b = t563;
    *(uint8_t*)0x7fff001fef0a = t564;
    *(uint8_t*)0x7fff001fef09 = t565;
    *(uint64_t*)0x7fff001fef08 = v18370;

    // 0x181232d74: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18497;

    // 0x181232d9c: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x82;
    *(uint8_t*)0x7fff001fefde = 0xce;
    *(uint8_t*)0x7fff001fefdd = 0xe;
    *(uint8_t*)0x7fff001fefdc = 0xd4;
    *(uint8_t*)0x7fff001fefdb = 0xe0;
    *(uint8_t*)0x7fff001fefda = 0x17;
    *(uint8_t*)0x7fff001fefd9 = 0xdb;
    *(uint64_t*)0x7fff001fefd8 = v18550;

    // 0x1806d1e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t566;
    *(uint8_t*)0x7fff001fee36 = t567;
    *(uint8_t*)0x7fff001fee35 = t568;
    *(uint8_t*)0x7fff001fee34 = t569;
    *(uint8_t*)0x7fff001fee33 = t570;
    *(uint8_t*)0x7fff001fee32 = t571;
    *(uint8_t*)0x7fff001fee31 = t572;
    *(uint64_t*)0x7fff001fee30 = v18637;

    // 0x1806d1e91: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v18389;

    // 0x1806d1e9c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x88;
    *(uint8_t*)0x7fff001fed3e = 0xf5;
    *(uint8_t*)0x7fff001fed3d = 0x61;
    *(uint8_t*)0x7fff001fed3c = 0x26;
    *(uint8_t*)0x7fff001fed3b = 0x2b;
    *(uint8_t*)0x7fff001fed3a = 0xd;
    *(uint8_t*)0x7fff001fed39 = 0xf;
    *(uint64_t*)0x7fff001fed38 = v18675;

    // 0x1806d1ea8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t573;
    *(uint8_t*)0x7fff001fedfe = t574;
    *(uint8_t*)0x7fff001fedfd = t575;
    *(uint8_t*)0x7fff001fedfc = t576;
    *(uint8_t*)0x7fff001fedfb = t577;
    *(uint8_t*)0x7fff001fedfa = t578;
    *(uint8_t*)0x7fff001fedf9 = t579;
    *(uint64_t*)0x7fff001fedf8 = v18688;

    // 0x1806d1ecd: cmp r13, rax
    *(bytes<0>*)<sym> = 0xce2949d215d3d01e;

    // 0x1806d1ed4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18729;

    // 0x1806d1edd: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t580;
    *(uint8_t*)0x7fff001fecb6 = t581;
    *(uint8_t*)0x7fff001fecb5 = t582;
    *(uint8_t*)0x7fff001fecb4 = t583;
    *(uint8_t*)0x7fff001fecb3 = t584;
    *(uint8_t*)0x7fff001fecb2 = t585;
    *(uint8_t*)0x7fff001fecb1 = t586;
    *(uint64_t*)0x7fff001fecb0 = v18742;

    // 0x1806d1f11: cmp r13, rax
    *(bytes<0>*)<sym> = 0xc630f45b73c8f096;

    // 0x1806d1f1b: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18803;

    // 0x1806d1f49: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint8_t*)0x7fff001fec6b = 0x7f;
    *(uint8_t*)0x7fff001fec6a = 0xff;
    *(uint8_t*)0x7fff001fec69 = 0xb6;
    *(uint64_t*)0x7fff001fec68 = v18856;

    // 0x1806d1f5b: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t587;
    *(uint8_t*)0x7fff001fed66 = t588;
    *(uint8_t*)0x7fff001fed65 = t589;
    *(uint8_t*)0x7fff001fed64 = t590;
    *(uint8_t*)0x7fff001fed63 = t591;
    *(uint8_t*)0x7fff001fed62 = t592;
    *(uint8_t*)0x7fff001fed61 = t593;
    *(uint64_t*)0x7fff001fed60 = v18885;

    // 0x1806d1f71: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t594;
    *(uint8_t*)0x7fff001fecae = t595;
    *(uint8_t*)0x7fff001fecad = t596;
    *(uint8_t*)0x7fff001fecac = t597;
    *(uint8_t*)0x7fff001fecab = t598;
    *(uint8_t*)0x7fff001fecaa = t599;
    *(uint8_t*)0x7fff001feca9 = t600;
    *(uint64_t*)0x7fff001feca8 = v18910;

    // 0x1806d1f80: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = t601;
    *(uint8_t*)0x7fff001feca6 = t602;
    *(uint8_t*)0x7fff001feca5 = t603;
    *(uint8_t*)0x7fff001feca4 = t604;
    *(uint8_t*)0x7fff001feca3 = t605;
    *(uint8_t*)0x7fff001feca2 = t606;
    *(uint8_t*)0x7fff001feca1 = t607;
    *(uint64_t*)0x7fff001feca0 = v18923;

    // 0x1806d1f8f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t608;
    *(uint8_t*)0x7fff001fed5e = t609;
    *(uint8_t*)0x7fff001fed5d = t610;
    *(uint8_t*)0x7fff001fed5c = t611;
    *(uint8_t*)0x7fff001fed5b = t612;
    *(uint8_t*)0x7fff001fed5a = t613;
    *(uint8_t*)0x7fff001fed59 = t614;
    *(uint64_t*)0x7fff001fed58 = v18936;

    // 0x1806d1f9e: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t615;
    *(uint8_t*)0x7fff001fec9e = t616;
    *(uint8_t*)0x7fff001fec9d = t617;
    *(uint8_t*)0x7fff001fec9c = t618;
    *(uint8_t*)0x7fff001fec9b = t619;
    *(uint8_t*)0x7fff001fec9a = t620;
    *(uint8_t*)0x7fff001fec99 = t621;
    *(uint64_t*)0x7fff001fec98 = v18949;

    // 0x1806d1fad: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = t622;
    *(uint8_t*)0x7fff001fec96 = t623;
    *(uint8_t*)0x7fff001fec95 = t624;
    *(uint8_t*)0x7fff001fec94 = t625;
    *(uint8_t*)0x7fff001fec93 = t626;
    *(uint8_t*)0x7fff001fec92 = t627;
    *(uint8_t*)0x7fff001fec91 = t628;
    *(uint64_t*)0x7fff001fec90 = v18962;

    // 0x1806d1fbc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v18975;

    // 0x1806d1fcb: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t629;
    *(uint8_t*)0x7fff001fec8e = t630;
    *(uint8_t*)0x7fff001fec8d = t631;
    *(uint8_t*)0x7fff001fec8c = t632;
    *(uint8_t*)0x7fff001fec8b = t633;
    *(uint8_t*)0x7fff001fec8a = t634;
    *(uint8_t*)0x7fff001fec89 = t635;
    *(uint64_t*)0x7fff001fec88 = v18988;

    // 0x1806d1fda: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t636;
    *(uint8_t*)0x7fff001fec86 = t637;
    *(uint8_t*)0x7fff001fec85 = t638;
    *(uint8_t*)0x7fff001fec84 = t639;
    *(uint8_t*)0x7fff001fec83 = t640;
    *(uint8_t*)0x7fff001fec82 = t641;
    *(uint8_t*)0x7fff001fec81 = t642;
    *(uint64_t*)0x7fff001fec80 = v19001;

    // 0x1806d1fe9: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v19014;

    // 0x1806d1ff8: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v19027;

    // 0x1806d2007: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v19040;

    // 0x1806d202e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v19061;

    // 0x1806d204f: mov ebx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x1806d2051: shr ebx, 6
    *(bytes<0>*)<sym> = t644;

    // 0x1806d205e: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t645;
    *(uint8_t*)0x7fff001fed46 = t646;
    *(uint8_t*)0x7fff001fed45 = t647;
    *(uint8_t*)0x7fff001fed44 = t648;
    *(uint8_t*)0x7fff001fed43 = t649;
    *(uint8_t*)0x7fff001fed42 = t650;
    *(uint8_t*)0x7fff001fed41 = t651;
    *(uint64_t*)0x7fff001fed40 = v19053;

    // 0x1806d2065: mov r8d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x1806d2068: shr r8d, 3
    *(bytes<0>*)<sym> = t653;

    // 0x1806d207c: mov r14d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x1806d2085: mov ecx, r14d
    *(bytes<0>*)<sym> = t654;

    // 0x1806d208b: cmp sil, cl
    *(bytes<0>*)<sym> = t655;

    // 0x1806d2092: test sil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d209c: mov edi, r8d
    *(bytes<0>*)<sym> = t656;

    // 0x1806d20a5: mov r11d, edi
    *(bytes<0>*)<sym> = t657;

    // 0x1806d20b3: cmp r14b, cl
    *(bytes<0>*)<sym> = t658;

    // 0x1806d20b6: mov r14d, edi
    *(bytes<0>*)<sym> = t657;

    // 0x1806d20c1: test r8b, 7
    *(bytes<0>*)<sym> = t659;

    // 0x1806d20d6: cmp r9b, r11b
    *(bytes<0>*)<sym> = t660;

    // 0x1806d20e0: test r9b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d20f7: cmp r14b, r11b
    *(bytes<0>*)<sym> = t661;

    // 0x1806d20fa: mov ebx, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x1806d2112: movzx edi, dil
    *(bytes<0>*)<sym> = t663;
    *(bytes<0>*)<sym> = t664;

    // 0x1806d2218: mov r8d, ecx
    *(bytes<0>*)<sym> = t665;

    // 0x1806d2222: mov r10d, r8d
    *(bytes<0>*)<sym> = t666;

    // 0x1806d225d: movzx r14d, r8b
    *(bytes<0>*)<sym> = t667;

    // 0x1806d2283: mov qword ptr [rsi + rdx], r9
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint64_t*)0x7fff001ff1f8 = v19829;

    // 0x1806d22f3: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v20034;

    // 0x1806d2341: movzx eax, cl
    *(bytes<0>*)<sym> = t668;
    *(bytes<0>*)<sym> = t669;

    // 0x1806d2347: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t670;
    *(uint8_t*)0x7fff001fed4e = t671;
    *(uint8_t*)0x7fff001fed4d = t672;
    *(uint8_t*)0x7fff001fed4c = t673;
    *(uint8_t*)0x7fff001fed4b = t674;
    *(uint8_t*)0x7fff001fed4a = t675;
    *(uint8_t*)0x7fff001fed49 = t676;
    *(uint64_t*)0x7fff001fed48 = v20116;

    // 0x1806d239d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v20208;

    // 0x1806d23ab: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x82;
    *(uint8_t*)0x7fff001fedde = 0xce;
    *(uint8_t*)0x7fff001feddd = 0xe;
    *(uint8_t*)0x7fff001feddc = 0xd4;
    *(uint8_t*)0x7fff001feddb = 0xe0;
    *(uint8_t*)0x7fff001fedda = 0x17;
    *(uint8_t*)0x7fff001fedd9 = 0xdb;
    *(uint64_t*)0x7fff001fedd8 = v20083;

    // 0x1806d243d: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t677;
    *(uint8_t*)0x7fff001fee0e = t678;
    *(uint8_t*)0x7fff001fee0d = t679;
    *(uint8_t*)0x7fff001fee0c = t680;
    *(uint8_t*)0x7fff001fee0b = t681;
    *(uint8_t*)0x7fff001fee0a = t682;
    *(uint8_t*)0x7fff001fee09 = t683;
    *(uint64_t*)0x7fff001fee08 = v19869;

    // 0x1806d2458: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t684;
    *(uint8_t*)0x7fff001fede6 = t685;
    *(uint8_t*)0x7fff001fede5 = t686;
    *(uint8_t*)0x7fff001fede4 = t687;
    *(uint8_t*)0x7fff001fede3 = t688;
    *(uint8_t*)0x7fff001fede2 = t689;
    *(uint8_t*)0x7fff001fede1 = t690;
    *(uint64_t*)0x7fff001fede0 = v20427;

    // 0x1806d2476: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t691;
    *(uint8_t*)0x7fff001fecc6 = t692;
    *(uint8_t*)0x7fff001fecc5 = t693;
    *(uint8_t*)0x7fff001fecc4 = t694;
    *(uint8_t*)0x7fff001fecc3 = t695;
    *(uint8_t*)0x7fff001fecc2 = t696;
    *(uint8_t*)0x7fff001fecc1 = t697;
    *(uint64_t*)0x7fff001fecc0 = v20454;

    // 0x1806d2480: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t698;
    *(uint8_t*)0x7fff001fecbe = t699;
    *(uint8_t*)0x7fff001fecbd = t700;
    *(uint8_t*)0x7fff001fecbc = t701;
    *(uint8_t*)0x7fff001fecbb = t702;
    *(uint8_t*)0x7fff001fecba = t703;
    *(uint8_t*)0x7fff001fecb9 = t704;
    *(uint64_t*)0x7fff001fecb8 = v20469;

    // 0x1806d24ad: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v20538;

    // 0x1806d24c5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7fe112621aa4bb0e;

    // 0x1806d24cc: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1806d24da: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v20284;

    // 0x1806d2503: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v20392;

    // 0x1806d2513: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf7bb386424e64535;

    // 0x1806d2519: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v20679;

    // 0x1806d255b: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x977e6af361b0c9bd;

    // 0x1806d2566: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20769;

    // 0x1806d2571: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20782;

    // 0x1806d2580: mov dword ptr [rbp - 0xa4], eax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1806d2592: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v20808;

    // 0x1806d25ce: cmp rsi, 0x10
    *(bytes<0>*)<sym> = t705;

    // 0x1806d25d2: adc edx, 0
    *(bytes<0>*)<sym> = t706;

    // 0x1806d2650: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x55;
    *(uint8_t*)0x7fff001fece6 = 0x9f;
    *(uint8_t*)0x7fff001fece5 = 0x72;
    *(uint8_t*)0x7fff001fece4 = 0x4a;
    *(uint8_t*)0x7fff001fece3 = 0xf8;
    *(uint8_t*)0x7fff001fece2 = 0xc7;
    *(uint8_t*)0x7fff001fece1 = 0xa4;
    *(uint64_t*)0x7fff001fece0 = v21010;

    // 0x1806d265a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x55;
    *(uint8_t*)0x7fff001fecee = 0x9f;
    *(uint8_t*)0x7fff001feced = 0x72;
    *(uint8_t*)0x7fff001fecec = 0x4a;
    *(uint8_t*)0x7fff001feceb = 0xf8;
    *(uint8_t*)0x7fff001fecea = 0xc7;
    *(uint8_t*)0x7fff001fece9 = 0xa4;
    *(uint64_t*)0x7fff001fece8 = v21025;

    // 0x1806d2678: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t707;
    *(uint8_t*)0x7fff001fedb6 = t708;
    *(uint8_t*)0x7fff001fedb5 = t709;
    *(uint8_t*)0x7fff001fedb4 = t710;
    *(uint8_t*)0x7fff001fedb3 = t711;
    *(uint8_t*)0x7fff001fedb2 = t712;
    *(uint8_t*)0x7fff001fedb1 = t713;
    *(uint64_t*)0x7fff001fedb0 = v21066;

    // 0x1806d269a: cmp edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x80000080;

    // 0x1806d26b4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v21154;

    // 0x1806d26d7: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v21181;

    // 0x1806d26e1: cmp r14, rax
    *(bytes<0>*)<sym> = v21234;

    // 0x1806d26e9: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1806d26fd: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x1000;

    // 0x1806d2717: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0x9f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xff;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xfc;
    *(uint64_t*)0x7fff001fed18 = v21347;

    // 0x1806d2724: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x3;
    *(uint8_t*)0x7fff001fed03 = 0xff;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xfc;
    *(uint64_t*)0x7fff001fed00 = v21368;

    // 0x1806d272d: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d2733: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21401;

    // 0x1806d273a: cmp rax, 1
    *(bytes<0>*)<sym> = 0x3fffffbff;

    // 0x1806d2745: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xe7;
    *(uint64_t*)0x7fff001fed10 = v21430;

    // 0x1806d2750: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0xff;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xe7;
    *(uint64_t*)0x7fff001fecf0 = v21449;

    // 0x1806d2868: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v21797;

    // 0x1806d2900: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t714;
    *(uint8_t*)0x7fff001fedbe = t715;
    *(uint8_t*)0x7fff001fedbd = t716;
    *(uint8_t*)0x7fff001fedbc = t717;
    *(uint8_t*)0x7fff001fedbb = t718;
    *(uint8_t*)0x7fff001fedba = t719;
    *(uint8_t*)0x7fff001fedb9 = t720;
    *(uint64_t*)0x7fff001fedb8 = v21961;

    // 0x1806d297e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v22106;

    // 0x1806d2986: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v22121;

    // 0x1806d299b: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t721;
    *(uint8_t*)0x7fff001fee16 = t722;
    *(uint8_t*)0x7fff001fee15 = t723;
    *(uint8_t*)0x7fff001fee14 = t724;
    *(uint8_t*)0x7fff001fee13 = t725;
    *(uint8_t*)0x7fff001fee12 = t726;
    *(uint8_t*)0x7fff001fee11 = t727;
    *(uint64_t*)0x7fff001fee10 = v22140;

    // 0x1806d29ac: cmp rsi, rcx
    *(bytes<0>*)<sym> = t728;

    // 0x1806d29b2: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t729;
    *(uint8_t*)0x7fff001fee2f = t729;

    // 0x1806d29f0: cmp rdi, rcx
    *(bytes<0>*)<sym> = t730;

    // 0x1806d29f6: mov r8d, edx
    *(bytes<0>*)<sym> = t731;

    // 0x1806d29f9: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = t731;

    // 0x1806d2a40: cmp rdi, rcx
    *(bytes<0>*)<sym> = t732;

    // 0x1806d2a46: mov ebx, edx
    *(bytes<0>*)<sym> = t733;

    // 0x1806d2a48: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t734;
    *(uint32_t*)0x7fff001fed94 = t733;

    // 0x1806d2abb: movzx esi, sil
    *(bytes<0>*)<sym> = t735;
    *(bytes<0>*)<sym> = t736;

    // 0x1806d2abf: and esi, ebx
    *(bytes<0>*)<sym> = t737;

    // 0x1806d2ac1: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t738;
    *(uint8_t*)0x7fff001fedee = t739;
    *(uint8_t*)0x7fff001feded = t740;
    *(uint8_t*)0x7fff001fedec = t741;
    *(uint8_t*)0x7fff001fedeb = t742;
    *(uint8_t*)0x7fff001fedea = t743;
    *(uint8_t*)0x7fff001fede9 = t744;
    *(uint64_t*)0x7fff001fede8 = v22492;

    // 0x1806d2ae8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22540;

    // 0x1806d2b19: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22608;

    // 0x1806d2b25: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v22630;

    // 0x1806d2bb3: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22787;

    // 0x1806d2bbe: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22800;

    // 0x1806d2bc8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v22813;

    // 0x1806d2be3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdbc930bf54d94dd;

    // 0x1806d2bed: mov dword ptr [rbp - 0x98], r10d
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1806d2c2f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x82e20415b7211598;

    // 0x1806d2c36: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1806d2c80: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x37119bfba99897a4;

    // 0x1806d2c9b: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23055;

    // 0x1806d2ca6: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1806d2cd5: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x9d;
    *(uint8_t*)0x7fff001fedae = 0x39;
    *(uint8_t*)0x7fff001fedad = 0xb8;
    *(uint8_t*)0x7fff001fedac = 0x6d;
    *(uint8_t*)0x7fff001fedab = 0x2e;
    *(uint8_t*)0x7fff001fedaa = 0x34;
    *(uint8_t*)0x7fff001feda9 = 0xbc;
    *(uint64_t*)0x7fff001feda8 = v23128;

    // 0x1806d2d36: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t745;
    *(uint8_t*)0x7fff001fee46 = t746;
    *(uint8_t*)0x7fff001fee45 = t747;
    *(uint8_t*)0x7fff001fee44 = t748;
    *(uint8_t*)0x7fff001fee43 = t749;
    *(uint8_t*)0x7fff001fee42 = t750;
    *(uint8_t*)0x7fff001fee41 = t751;
    *(uint64_t*)0x7fff001fee40 = v23247;

    // 0x1806d2d4f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t752;
    *(uint8_t*)0x7fff001fedc6 = t753;
    *(uint8_t*)0x7fff001fedc5 = t754;
    *(uint8_t*)0x7fff001fedc4 = t755;
    *(uint8_t*)0x7fff001fedc3 = t742;
    *(uint8_t*)0x7fff001fedc2 = t743;
    *(uint8_t*)0x7fff001fedc1 = t744;
    *(uint64_t*)0x7fff001fedc0 = v23284;

    // 0x1806d2d6a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t756;
    *(uint8_t*)0x7fff001fedfe = t757;
    *(uint8_t*)0x7fff001fedfd = t758;
    *(uint8_t*)0x7fff001fedfc = t759;
    *(uint8_t*)0x7fff001fedfb = t742;
    *(uint8_t*)0x7fff001fedfa = t743;
    *(uint8_t*)0x7fff001fedf9 = t744;
    *(uint64_t*)0x7fff001fedf8 = v23320;

    // 0x1806d2d74: movzx eax, al
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x1806d2d77: and eax, 1
    *(bytes<0>*)<sym> = t762;

    // 0x1806d2d7a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t763;
    *(uint8_t*)0x7fff001fedb6 = t764;
    *(uint8_t*)0x7fff001fedb5 = t765;
    *(uint8_t*)0x7fff001fedb4 = t766;
    *(uint8_t*)0x7fff001fedb3 = t767;
    *(uint8_t*)0x7fff001fedb2 = t768;
    *(uint8_t*)0x7fff001fedb1 = t769;
    *(uint64_t*)0x7fff001fedb0 = v23349;

    // 0x1806d2d84: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t770;
    *(uint8_t*)0x7fff001fedce = t771;
    *(uint8_t*)0x7fff001fedcd = t772;
    *(uint8_t*)0x7fff001fedcc = t773;
    *(uint8_t*)0x7fff001fedcb = t774;
    *(uint8_t*)0x7fff001fedca = t775;
    *(uint8_t*)0x7fff001fedc9 = t776;
    *(uint64_t*)0x7fff001fedc8 = v23369;

    // 0x1806d2d92: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t777;
    *(uint8_t*)0x7fff001fee4e = t778;
    *(uint8_t*)0x7fff001fee4d = t779;
    *(uint8_t*)0x7fff001fee4c = t780;
    *(uint8_t*)0x7fff001fee4b = t781;
    *(uint8_t*)0x7fff001fee4a = t782;
    *(uint8_t*)0x7fff001fee49 = t783;
    *(uint64_t*)0x7fff001fee48 = v23393;

    // 0x1806d2d99: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t784;
    *(uint8_t*)0x7fff001fee16 = t785;
    *(uint8_t*)0x7fff001fee15 = t786;
    *(uint8_t*)0x7fff001fee14 = t787;
    *(uint8_t*)0x7fff001fee13 = t788;
    *(uint8_t*)0x7fff001fee12 = t789;
    *(uint8_t*)0x7fff001fee11 = t790;
    *(uint64_t*)0x7fff001fee10 = v23412;

    // 0x1806d2dd4: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806d2de7: cmp r9, rcx
    *(bytes<0>*)<sym> = v23494;

    // 0x1806d2e22: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1806d2e2f: cmp rdx, r9
    *(bytes<0>*)<sym> = v23584;

    // 0x1806d2e6c: mov qword ptr [rdi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t791;
    *(uint8_t*)0x7fff001fee7e = t792;
    *(uint8_t*)0x7fff001fee7d = t793;
    *(uint8_t*)0x7fff001fee7c = t794;
    *(uint8_t*)0x7fff001fee7b = t795;
    *(uint8_t*)0x7fff001fee7a = t796;
    *(uint8_t*)0x7fff001fee79 = t797;
    *(uint64_t*)0x7fff001fee78 = v23733;

    // 0x1806d2ea7: mov qword ptr [rdi + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t798;
    *(uint8_t*)0x7fff001feebe = t799;
    *(uint8_t*)0x7fff001feebd = t800;
    *(uint8_t*)0x7fff001feebc = t801;
    *(uint8_t*)0x7fff001feebb = t802;
    *(uint8_t*)0x7fff001feeba = t803;
    *(uint8_t*)0x7fff001feeb9 = t804;
    *(uint64_t*)0x7fff001feeb8 = v23824;

    // 0x1806d2eda: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x27;
```
