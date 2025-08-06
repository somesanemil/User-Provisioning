# Quick Installation Guide

## 🚀 One-Command Setup

### For Linux/macOS:
```bash
git clone <repository-url> && cd provision && chmod +x setup.sh && ./setup.sh
```

### For Windows:
```cmd
git clone <repository-url> && cd provision && setup.bat
```

## 📋 What You Need

- **Docker Desktop** installed and running
- At least **4GB RAM** available
- **2GB free disk space**

## 🔧 What the Setup Does

1. ✅ Checks Docker installation
2. ✅ Creates environment configuration
3. ✅ Builds and starts all services
4. ✅ Waits for services to be ready
5. ✅ Verifies everything is working

## 🌐 Access Your Application

After setup completes:

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 🛠️ Useful Commands

```bash
# View logs
docker compose logs -f

# Stop services
docker compose down

# Restart services
docker compose restart

# Update to latest version
git pull && ./setup.sh --clean
```

## 🆘 Need Help?

- Check the full [README.md](README.md) for detailed instructions
- Run `./setup.sh --help` for setup options
- Check logs: `docker compose logs -f`

## 🎯 Next Steps

1. Open http://localhost:3000 in your browser
2. Click "Seed Data" to populate sample data
3. Start adding users!

---

**That's it!** Your User Provisioning System is ready to use. 