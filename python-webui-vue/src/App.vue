<script setup>
import { ref, watch, nextTick } from 'vue'
import { useWebSocket } from '@/composables/useWebSocket'

const {
  jsonData,
  textData,
  numberData,
  imageData,
  logs,
  connected,
} = useWebSocket()

const logContainer = ref(null)

watch(logs, async () => {
  await nextTick()
  if (logContainer.value) {
    logContainer.value.scrollTop = logContainer.value.scrollHeight
  }
}, { deep: true })

</script>

<template>
  <el-container direction="vertical" style="min-height: 100vh; background: #f5f7fa;">
    <!-- Header -->
    <el-header style="background: #fff; border-bottom: 1px solid #e4e7ed; display: flex; align-items: center; justify-content: space-between;">
      <h1 style="margin: 0; font-size: 20px;">Python WebUI</h1>
      <el-tag :type="connected ? 'success' : 'danger'" effect="dark">
        {{ connected ? '已连接' : '未连接' }}
      </el-tag>
    </el-header>

    <el-main>
      <!-- Top row: JSON + Text + Image -->
      <el-row :gutter="20" style="margin-bottom: 20px;">
        <!-- JSON 数据 -->
        <el-col :span="8">
          <el-card>
            <template #header>JSON 数据</template>
            <el-table :data="jsonData ? [jsonData] : []" stripe border style="width: 100%;">
              <el-table-column prop="名称" label="名称" />
              <el-table-column prop="年龄" label="年龄" />
              <el-table-column prop="性别" label="性别" />
            </el-table>
            <p v-if="!jsonData" style="text-align: center; color: #909399;">等待数据...</p>
          </el-card>
        </el-col>

        <!-- 文本数据 -->
        <el-col :span="8">
          <el-card>
            <template #header>文本数据</template>
            <p style="font-size: 18px; text-align: center; min-height: 50px; display: flex; align-items: center; justify-content: center; margin: 0;">
              {{ textData ?? '等待数据...' }}
            </p>
          </el-card>
        </el-col>

        <!-- 图片数据 -->
        <el-col :span="8">
          <el-card>
            <template #header>图片数据</template>
            <div v-if="imageData" style="text-align: center;">
              <img
                :src="'data:image/jpeg;base64,' + imageData.base64"
                :alt="imageData.filename"
                style="max-width: 100%; max-height: 300px; object-fit: contain;"
              />
              <p style="color: #909399; font-size: 12px; margin-top: 8px;">{{ imageData.filename }}</p>
            </div>
            <p v-else style="text-align: center; color: #909399;">等待数据...</p>
          </el-card>
        </el-col>
      </el-row>

      <!-- Bottom row: Number + Logs -->
      <el-row :gutter="20">
        <!-- 数字数据 -->
        <el-col :span="6">
          <el-card>
            <template #header>数字数据</template>
            <p style="font-size: 48px; text-align: center; font-weight: bold; color: #409eff; margin: 0; min-height: 72px; display: flex; align-items: center; justify-content: center;">
              {{ numberData ?? '--' }}
            </p>
          </el-card>
        </el-col>

        <!-- 日志 -->
        <el-col :span="18">
          <el-card>
            <template #header>日志</template>
            <div
              ref="logContainer"
              style="height: 300px; overflow-y: auto; font-family: 'Consolas', 'Courier New', monospace; font-size: 13px; background: #1e1e1e; color: #d4d4d4; padding: 12px; border-radius: 4px;"
            >
              <div
                v-for="(log, index) in logs"
                :key="index"
                :style="{ color: log.level === 'ERROR' ? '#f56c6c' : log.level === 'WARNING' ? '#e6a23c' : '#d4d4d4' }"
                style="line-height: 1.6;"
              >
                {{ log.message }}
              </div>
              <p v-if="logs.length === 0" style="color: #666; margin: 0;">等待日志...</p>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </el-main>
  </el-container>
</template>

<style scoped>
h1 {
  margin: 0;
  font-size: 20px;
}
</style>
