import asyncio
import json
import time
from typing import Dict, Optional
from dataclasses import dataclass

@dataclass
class CloudConfig:
    name: str
    enabled: bool
    sync_interval: int = 60

class CloudSyncService:
    def __init__(self):
        self.configs = {
            "aws": CloudConfig("aws-iot-core", False),
            "azure": CloudConfig("azure-iot-hub", False),
            "gcp": CloudConfig("gcp-cloud-iot", False),
        }
        self.local_state = {}
        self.cloud_shadows = {k: {} for k in self.configs}
        self.sync_queue = []
        self.is_syncing = False
    
    def enable_provider(self, provider: str, enabled: bool = True):
        if provider in self.configs:
            self.configs[provider].enabled = enabled
    
    async def sync_to_cloud(self, provider: str, data: Dict) -> bool:
        if not self.configs.get(provider, CloudConfig("", False)).enabled:
            return False
        
        try:
            if provider == "aws":
                return await self._sync_aws(data)
            elif provider == "azure":
                return await self._sync_azure(data)
            elif provider == "gcp":
                return await self._sync_gcp(data)
        except Exception as e:
            print(f"Sync error ({provider}): {e}")
            return False
        return False
    
    async def _sync_aws(self, data: Dict) -> bool:
        await asyncio.sleep(0.1)
        self.cloud_shadows["aws"] = data.copy()
        print(f"AWS IoT shadow updated: {data.get('device_id')}")
        return True
    
    async def _sync_azure(self, data: Dict) -> bool:
        await asyncio.sleep(0.1)
        self.cloud_shadows["azure"] = data.copy()
        print(f"Azure IoT Hub updated: {data.get('device_id')}")
        return True
    
    async def _sync_gcp(self, data: Dict) -> bool:
        await asyncio.sleep(0.1)
        self.cloud_shadows["gcp"] = data.copy()
        print(f"GCP Cloud IoT updated: {data.get('device_id')}")
        return True
    
    async def sync_all(self, data: Dict) -> Dict[str, bool]:
        results = {}
        tasks = [
            (provider, self.sync_to_cloud(provider, data))
            for provider in self.configs
            if self.configs[provider].enabled
        ]
        
        if tasks:
            outcomes = await asyncio.gather(*[t[1] for t in tasks])
            results = {t[0]: outcome for t, outcome in zip(tasks, outcomes)}
        
        return results
    
    def get_shadows(self) -> Dict[str, Dict]:
        return self.cloud_shadows.copy()
    
    def resolve_conflicts(self) -> Optional[Dict]:
        timestamps = []
        for provider, shadow in self.cloud_shadows.items():
            if shadow and "timestamp" in shadow:
                timestamps.append((shadow["timestamp"], shadow))
        
        if timestamps:
            timestamps.sort(key=lambda x: x[0], reverse=True)
            return timestamps[0][1]
        return None

cloud_sync = CloudSyncService()
