#!/usr/bin/env python3
"""
Huginn - OSINT Data Collection Engine

Automated OSINT collection engine for pr-cybr's rav3n-n3t framework.
Gathers and structures intelligence feeds for analysis by muninn.
"""

import os
import sys
import yaml
import json
import logging
from datetime import datetime, timezone
from pathlib import Path


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('huginn')


class HuginnCollector:
    """Main OSINT data collection class."""
    
    def __init__(self, config_path='config/sources.yaml'):
        """
        Initialize the Huginn collector.
        
        Args:
            config_path: Path to the sources configuration file
        """
        self.config_path = config_path
        self.config = None
        self.output_dir = None
        
    def load_config(self):
        """Load configuration from YAML file."""
        try:
            with open(self.config_path, 'r') as f:
                self.config = yaml.safe_load(f)
            
            # Load settings
            settings = self.config.get('settings', {})
            self.output_dir = settings.get('output_directory', 'output')
            
            # Set logging level based on verbose setting
            if settings.get('verbose', True):
                logger.setLevel(logging.DEBUG)
            
            logger.info(f"Configuration loaded from {self.config_path}")
            return True
            
        except FileNotFoundError:
            logger.error(f"Configuration file not found: {self.config_path}")
            logger.info("Please copy config/sources.example.yaml to config/sources.yaml")
            return False
        except yaml.YAMLError as e:
            logger.error(f"Error parsing configuration file: {e}")
            return False
    
    def setup_output_directory(self):
        """Create output directory if it doesn't exist."""
        Path(self.output_dir).mkdir(parents=True, exist_ok=True)
        logger.debug(f"Output directory ready: {self.output_dir}")
    
    def collect_from_source(self, source):
        """
        Collect data from a single source.
        
        Args:
            source: Dictionary containing source configuration
            
        Returns:
            Dictionary containing collected data or None if collection fails
        """
        source_name = source.get('name', 'Unknown')
        source_type = source.get('type', 'unknown')
        
        logger.info(f"Collecting from source: {source_name} ({source_type})")
        
        # Placeholder for Phase 2 implementation
        # This will be implemented in Phase 2
        logger.warning(f"Collection not yet implemented for {source_type} sources")
        return None
    
    def save_results(self, source_name, source_type, data):
        """
        Save collected data to JSON file.
        
        Args:
            source_name: Name of the data source
            source_type: Type of the data source
            data: Collected data to save
        """
        # Use single timestamp for consistency
        now = datetime.now(timezone.utc)
        timestamp = now.isoformat()
        
        output_data = {
            'timestamp': timestamp,
            'source': source_name,
            'type': source_type,
            'data': data
        }
        
        # Generate filename with timestamp
        safe_name = source_name.replace(' ', '_').replace('/', '_')
        filename = f"{safe_name}_{now.strftime('%Y%m%d_%H%M%S')}.json"
        filepath = os.path.join(self.output_dir, filename)
        
        with open(filepath, 'w') as f:
            json.dump(output_data, f, indent=2)
        
        logger.info(f"Results saved to {filepath}")
    
    def run(self):
        """Main execution method."""
        logger.info("=" * 60)
        logger.info("Huginn OSINT Data Collection Engine")
        logger.info("=" * 60)
        
        # Load configuration
        if not self.load_config():
            logger.error("Failed to load configuration. Exiting.")
            return 1
        
        # Setup output directory
        self.setup_output_directory()
        
        # Get enabled sources
        sources = self.config.get('sources') or []
        enabled_sources = [s for s in sources if s.get('enabled', False)]
        
        if not enabled_sources:
            logger.warning("No enabled sources found in configuration")
            logger.info("Please configure sources in config/sources.yaml")
            return 0
        
        logger.info(f"Found {len(enabled_sources)} enabled source(s)")
        
        # Collect from each enabled source
        for source in enabled_sources:
            try:
                data = self.collect_from_source(source)
                if data:
                    self.save_results(
                        source.get('name', 'Unknown'),
                        source.get('type', 'unknown'),
                        data
                    )
            except Exception as e:
                logger.error(f"Error collecting from {source.get('name')}: {e}")
                continue
        
        logger.info("Collection complete")
        return 0


def main():
    """Main entry point."""
    # Determine config path
    if len(sys.argv) > 1:
        config_path = sys.argv[1]
    else:
        config_path = 'config/sources.yaml'
    
    # Create and run collector
    collector = HuginnCollector(config_path)
    return collector.run()


if __name__ == '__main__':
    sys.exit(main())
